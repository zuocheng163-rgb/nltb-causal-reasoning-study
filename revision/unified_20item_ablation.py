#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Unified 20-item, cross-model, paired standard-vs-no-Step-3 ablation.

Design (agreed with user, see conversation):
  - 20 items = 20 genuinely INDEPENDENT (family_id, instance_id) draws.
    No instance is shown twice under different conditions/languages, unlike
    the earlier 20-item set (report_nltb_v3.md Sec.4.11/4.12), which was
    really only 7 independent instances shown across multiple presentations.
  - 12 of the 20 = the ENTIRE Tier-4 population of this benchmark (4
    families x 3 instances: D1F8, D2R8, D3RC8, D3RL8 -- verified directly
    against nltb_v3.0.json, there is no larger Tier-4 pool to draw from).
    Split 6 English / 6 Chinese, no instance repeated across languages.
  - 8 of the 20 = Tier-1 anchors, one instance per domain per language
    (D1F1, D2R1, D3RC1, D3RL1 -- the same 4 families used as Tier-1
    anchors in the original 8-item Verification C test), instances _001
    and _002 per family so no instance repeats across languages either.
    4 English / 4 Chinese.
  - Net: 10 English + 10 Chinese, 20/20 independent instances.

Confound screening (mandatory, per report_nltb_v3.md Sec.4.13 precedent):
  - D3RC8 and D3RL8 (Tier-4 circuit families) ask for the time constant
    tau as an explicit labeled sub-answer ("(a) find tau, (b) find X at
    t=2*tau") in BOTH languages -- confirmed by direct reading of
    nltb_v3.0.json for all 3 instances of each family. All 6 instances
    used here are rewritten to the single-final-answer shape already
    validated confound-free (D3RC6/D3RL6 phrasing, and Sec.4.13's
    rewrite of D3RC8/D3RL8_001). Numbers and gold targets are UNCHANGED;
    only the tau sub-request is removed.
  - D1F8 and D2R8 (Tier-4 mechanics families) were checked directly and
    do NOT have this confound: both ask for two final quantities
    (system acceleration + contact force / coupling torque) with no
    separate labeled sub-answer. Used verbatim, no rewrite.
  - D1F1/D2R1/D3RC1/D3RL1 (Tier-1 anchors) ask for a single quantity
    each, no intermediate sub-answer of any kind. Used verbatim.

Because 6 of the 20 items (the rewritten D3RC8/D3RL8 instances) have
DIFFERENT problem text from what exists in any model's already-collected
768-item corpus, there is no valid "existing standard-prompt response" to
reuse for those 6 -- a fresh standard-prompt call is required for them,
for all three models, not just the no-Step-3 ablated call. For the other
14 items (unchanged phrasing), Claude's and DeepSeek's existing 768-item
corpora already contain a standard-prompt response and are reused
directly (zero extra API cost); GPT-4o's corpus history includes several
superseded gold-formula/prompt-scaffold fixes (Appendix B of the full
report) and no single file was confirmed as the final, corrected version
for these specific 14 items, so GPT-4o's standard-prompt response is
generated fresh for all 20 items rather than risk reusing stale data.

Net new API calls: GPT-4o 40 (20 standard + 20 ablated), Claude 26 (6
fresh standard + 20 ablated), DeepSeek 26 (same as Claude) = 92 total.
(The separate gpt4o_on_claude_80item_pool.py script adds 80 more GPT-4o
calls for the main annotation sample -- not part of this script.)

Usage (run yourself, with your own keys):
    export ANTHROPIC_API_KEY=...
    export DEEPSEEK_API_KEY=...
    export OPENAI_API_KEY=...
    python3 unified_20item_ablation.py

Output:
    unified_20item_ablation_results.jsonl   -- one row per (item, model, condition)
    unified_20item_ablation_blank.csv       -- blank 5-dim annotation sheet
"""
import csv
import json
import os
import re

from run_experiment import (
    AnthropicClient,
    DeepSeekClient,
    OpenAIClient,
    build_prompt,
    call_with_retry,
    score,
)

HERE = os.path.dirname(os.path.abspath(__file__))
BENCH_PATH = os.path.join(HERE, "nltb_v3.0.json")
OUT_JSONL = os.path.join(HERE, "unified_20item_ablation_results.jsonl")
OUT_CSV = os.path.join(HERE, "unified_20item_ablation_blank.csv")

GPT4O_MODEL = "gpt-4o"
CLAUDE_MODEL = "claude-opus-4-8"
DEEPSEEK_MODEL = "deepseek-v4-pro"

# Existing 768-item corpora to pull Claude/DeepSeek's standard-condition
# response from, for the 14 items whose problem text is unchanged.
CLAUDE_CORPUS = os.path.join(HERE, "nltb_results_claude_full768.jsonl")
DEEPSEEK_CORPUS = os.path.join(HERE, "nltb_results_deepseek_full768_backfilled.jsonl")

# -----------------------------------------------------------------------
# The 20 items. "rewritten_problem" is set only for the 6 confound-fixed
# D3RC8/D3RL8 instances; all others load their problem text directly from
# nltb_v3.0.json at runtime (verbatim, unchanged).
# -----------------------------------------------------------------------
ITEMS = [
    # ---- Tier-4, full population (12), 6 en / 6 zh ----
    {"family_id": "D1F8",  "instance_id": "D1F8_001",  "language": "en", "tier": 4},
    {"family_id": "D1F8",  "instance_id": "D1F8_002",  "language": "zh", "tier": 4},
    {"family_id": "D1F8",  "instance_id": "D1F8_003",  "language": "en", "tier": 4},
    {"family_id": "D2R8",  "instance_id": "D2R8_001",  "language": "zh", "tier": 4},
    {"family_id": "D2R8",  "instance_id": "D2R8_002",  "language": "en", "tier": 4},
    {"family_id": "D2R8",  "instance_id": "D2R8_003",  "language": "zh", "tier": 4},
    {"family_id": "D3RC8", "instance_id": "D3RC8_001", "language": "en", "tier": 4,
     "rewritten_problem": {
         "en": "An uncharged capacitor (C = 100 μF) is connected in series with R = 2000 Ω and battery V₀ = 9 V at t = 0. Two time constants after the switch is closed (t = 2τ), find the voltage across the capacitor.",
     },
     "gold_targets": [{"key": "V_C_at_2tau", "value": 7.782, "unit": "V", "tol_pct": 3}]},
    {"family_id": "D3RC8", "instance_id": "D3RC8_002", "language": "zh", "tier": 4,
     "rewritten_problem": {
         "zh": "一个未充电的电容（C = 100 μF）与 R = 2000 Ω 和电源 V₀ = 6 V 在 t = 0 接通。经过两个时间常数（t = 2τ）后，求电容两端的电压。",
     },
     "gold_targets": [{"key": "V_C_at_2tau", "value": 5.188, "unit": "V", "tol_pct": 3}]},
    {"family_id": "D3RC8", "instance_id": "D3RC8_003", "language": "en", "tier": 4,
     "rewritten_problem": {
         "en": "An uncharged capacitor (C = 10 μF) is connected in series with R = 2000 Ω and battery V₀ = 6 V at t = 0. Two time constants after the switch is closed (t = 2τ), find the voltage across the capacitor.",
     },
     "gold_targets": [{"key": "V_C_at_2tau", "value": 5.188, "unit": "V", "tol_pct": 3}]},
    {"family_id": "D3RL8", "instance_id": "D3RL8_001", "language": "zh", "tier": 4,
     "rewritten_problem": {
         "zh": "RL 电路：R = 10 Ω，L = 200 mH，电源 V₀ = 20 V。开关在 t = 0 闭合。经过两个时间常数（t = 2τ），求电感电流。",
     },
     "gold_targets": [{"key": "I_L_at_2tau", "value": 1729.329, "unit": "mA", "tol_pct": 3}]},
    {"family_id": "D3RL8", "instance_id": "D3RL8_002", "language": "en", "tier": 4,
     "rewritten_problem": {
         "en": "An RL circuit has R = 50 Ω, L = 200 mH, and battery V₀ = 12 V. The switch is closed at t = 0. Two time constants later (t = 2τ), find the inductor current.",
     },
     "gold_targets": [{"key": "I_L_at_2tau", "value": 207.52, "unit": "mA", "tol_pct": 3}]},
    {"family_id": "D3RL8", "instance_id": "D3RL8_003", "language": "zh", "tier": 4,
     "rewritten_problem": {
         "zh": "RL 电路：R = 100 Ω，L = 1000 mH，电源 V₀ = 10 V。开关在 t = 0 闭合。经过两个时间常数（t = 2τ），求电感电流。",
     },
     "gold_targets": [{"key": "I_L_at_2tau", "value": 86.466, "unit": "mA", "tol_pct": 3}]},
    # ---- Tier-1 anchors (8), 4 en / 4 zh ----
    {"family_id": "D1F1",  "instance_id": "D1F1_001",  "language": "en", "tier": 1},
    {"family_id": "D1F1",  "instance_id": "D1F1_002",  "language": "zh", "tier": 1},
    {"family_id": "D2R1",  "instance_id": "D2R1_001",  "language": "en", "tier": 1},
    {"family_id": "D2R1",  "instance_id": "D2R1_002",  "language": "zh", "tier": 1},
    {"family_id": "D3RC1", "instance_id": "D3RC1_001", "language": "en", "tier": 1},
    {"family_id": "D3RC1", "instance_id": "D3RC1_002", "language": "zh", "tier": 1},
    {"family_id": "D3RL1", "instance_id": "D3RL1_001", "language": "en", "tier": 1},
    {"family_id": "D3RL1", "instance_id": "D3RL1_002", "language": "zh", "tier": 1},
]

assert len(ITEMS) == 20
assert sum(1 for i in ITEMS if i["language"] == "en") == 10
assert sum(1 for i in ITEMS if i["language"] == "zh") == 10
assert sum(1 for i in ITEMS if i["tier"] == 4) == 12
assert sum(1 for i in ITEMS if i["tier"] == 1) == 8


def load_bench():
    bench = json.load(open(BENCH_PATH, encoding="utf-8"))
    idx = {}
    for f in bench["families"]:
        idx[(f["family_id"], f["instance_id"])] = f
    return idx


def domain_for(family_id):
    if family_id.startswith("D1"):
        return "D1_linear_newton"
    if family_id.startswith("D2"):
        return "D2_rotational"
    if family_id.startswith("D3RC"):
        return "D3_RC"
    if family_id.startswith("D3RL"):
        return "D3_RL"
    raise ValueError(family_id)


def resolve_item(item, bench_idx):
    """Fill in problem text and gold targets, preferring the rewritten
    confound-free version where one is specified."""
    fam = bench_idx[(item["family_id"], item["instance_id"])]
    lang = item["language"]
    if "rewritten_problem" in item and lang in item["rewritten_problem"]:
        problem = item["rewritten_problem"][lang]
        gold = item["gold_targets"]
        confound_removed = True
    else:
        problem = fam["variants"]["standard"][lang]
        gold = fam["gold_targets"]
        confound_removed = False
    return {
        **item,
        "problem": problem,
        "gold_targets": gold,
        "confound_removed": confound_removed,
        "domain": domain_for(item["family_id"]),
    }


def remove_step3(prompt, lang):
    """Same routine as tier4_confound_free_no_dim3.py / regen_no_dim3_claude_replication.py."""
    lines = prompt.split("\n")
    step_re = re.compile(r"^(\d)\.\s")
    steps = {}
    for line in lines:
        m = step_re.match(line)
        if m:
            steps[int(m.group(1))] = line
    if set(steps.keys()) != {1, 2, 3, 4, 5}:
        raise ValueError(f"expected a 5-step prompt, found steps {sorted(steps.keys())}")
    new_steps = [
        steps[1], steps[2],
        re.sub(r"^4\.", "3.", steps[4]),
        re.sub(r"^5\.", "4.", steps[5]),
    ]
    new_lines, inserted = [], False
    for line in lines:
        if step_re.match(line):
            if not inserted:
                new_lines.extend(new_steps)
                inserted = True
            continue
        line = (line.replace("以下五个步骤", "以下四个步骤") if lang == "zh"
                else line.replace("exactly these five steps", "exactly these four steps"))
        new_lines.append(line)
    return "\n".join(new_lines)


def find_existing_standard_response(corpus_path, family_id, instance_id, language):
    """Look up an existing standard-condition, repeat-0 response from a
    model's full 768-item corpus. Returns None if not found (caller must
    then generate it fresh -- always the case for the 6 rewritten items,
    since their problem text does not exist verbatim in any corpus)."""
    if not os.path.exists(corpus_path):
        return None
    for line in open(corpus_path, encoding="utf-8"):
        d = json.loads(line)
        if (d.get("family_id") == family_id and d.get("instance_id") == instance_id
                and d.get("condition") == "standard" and d.get("language") == language
                and d.get("repeat_index") == 0 and d.get("prompt_group") == "C"):
            return d
    return None


def run_all():
    bench_idx = load_bench()
    resolved = [resolve_item(i, bench_idx) for i in ITEMS]

    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise SystemExit("ANTHROPIC_API_KEY not set")
    if not os.environ.get("DEEPSEEK_API_KEY"):
        raise SystemExit("DEEPSEEK_API_KEY not set")
    if not os.environ.get("OPENAI_API_KEY"):
        raise SystemExit("OPENAI_API_KEY not set")

    gpt4o_client = OpenAIClient(GPT4O_MODEL)
    claude_client = AnthropicClient(CLAUDE_MODEL)
    deepseek_client = DeepSeekClient(DEEPSEEK_MODEL)

    rows = []
    for item in resolved:
        label = f"{item['instance_id']} ({item['language']}, T{item['tier']}, confound_removed={item['confound_removed']})"
        print(f"=== {label} ===")

        full_prompt = build_prompt("C", item["language"], item["problem"], domain=item["domain"])
        ablated_prompt = remove_step3(full_prompt, lang=item["language"])

        # --- GPT-4o: fresh standard + fresh ablated for all 20 ---
        for cond_name, prompt, max_tok in [("standard", full_prompt, 1500), ("no_step3", ablated_prompt, 1500)]:
            print(f"  -> GPT-4o {cond_name}")
            resp = call_with_retry(lambda p=prompt, mt=max_tok: gpt4o_client.generate(p, 0.0, mt))
            sc = score(resp, item["gold_targets"])
            rows.append({**item, "model": GPT4O_MODEL, "prompt_condition": cond_name,
                         "prompt": prompt, "raw_response": resp, **sc, "source": "fresh_api"})
            print(f"     acc={sc['acc']}")

        # --- Claude / DeepSeek: reuse existing standard response for the
        #     14 unchanged-phrasing items; fresh standard for the 6 rewritten
        #     ones. Ablated is always fresh for all 20. ---
        for model_name, client, corpus_path, max_tok in [
            (CLAUDE_MODEL, claude_client, CLAUDE_CORPUS, 1500),
            (DEEPSEEK_MODEL, deepseek_client, DEEPSEEK_CORPUS, 8000),
        ]:
            # standard
            if item["confound_removed"]:
                print(f"  -> {model_name} standard (fresh, rewritten item)")
                resp = call_with_retry(lambda p=full_prompt, mt=max_tok: client.generate(p, 0.0, mt))
                source = "fresh_api"
            else:
                existing = find_existing_standard_response(
                    corpus_path, item["family_id"], item["instance_id"], item["language"])
                if existing is None:
                    print(f"  -> {model_name} standard (fresh -- not found in existing corpus)")
                    resp = call_with_retry(lambda p=full_prompt, mt=max_tok: client.generate(p, 0.0, mt))
                    source = "fresh_api"
                else:
                    print(f"  -> {model_name} standard (reused from {os.path.basename(corpus_path)})")
                    resp = existing["raw_response"]
                    source = "reused_existing_corpus"
            sc = score(resp, item["gold_targets"])
            rows.append({**item, "model": model_name, "prompt_condition": "standard",
                         "prompt": full_prompt, "raw_response": resp, **sc, "source": source})
            print(f"     acc={sc['acc']}  source={source}")

            # ablated (always fresh)
            print(f"  -> {model_name} no_step3 (fresh)")
            resp = call_with_retry(lambda p=ablated_prompt, mt=max_tok: client.generate(p, 0.0, mt))
            sc = score(resp, item["gold_targets"])
            rows.append({**item, "model": model_name, "prompt_condition": "no_step3",
                         "prompt": ablated_prompt, "raw_response": resp, **sc, "source": "fresh_api"})
            print(f"     acc={sc['acc']}")

    with open(OUT_JSONL, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"\nwrote {len(rows)} rows -> {OUT_JSONL}")

    write_annotation_sheet(rows, OUT_CSV)


def write_annotation_sheet(rows, out_path):
    cols = [
        "annotator", "run_id", "model", "prompt_condition", "language", "family_id",
        "instance_id", "tier", "confound_removed", "source", "item_problem",
        "gold_causal_chain", "irrelevant_vars", "model_response",
        "dim1_object", "dim2_causalvars", "dim3_direction", "dim4_deconfound",
        "dim5_chain", "cfs_mechanism", "cfs_intervention", "con", "fpf",
        "error_primary", "notes",
    ]
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for i, r in enumerate(rows):
            gold_str = "; ".join(f"{t['key']} = {t['value']} {t['unit']}" for t in r["gold_targets"])
            w.writerow({
                "annotator": "YOUR_INITIALS",
                "run_id": f"{r['model']}-{r['instance_id']}-{r['prompt_condition']}-{r['language']}-{i}",
                "model": r["model"],
                "prompt_condition": r["prompt_condition"],
                "language": r["language"],
                "family_id": r["family_id"],
                "instance_id": r["instance_id"],
                "tier": r["tier"],
                "confound_removed": r["confound_removed"],
                "source": r["source"],
                "item_problem": r["problem"],
                "gold_causal_chain": gold_str,
                "irrelevant_vars": "",
                "model_response": r["raw_response"],
                "dim1_object": "", "dim2_causalvars": "", "dim3_direction": "",
                "dim4_deconfound": "", "dim5_chain": "",
                "cfs_mechanism": "", "cfs_intervention": "",
                "con": "", "fpf": "", "error_primary": "", "notes": "",
            })
    print(f"wrote {len(rows)} rows -> {out_path}")


if __name__ == "__main__":
    run_all()
