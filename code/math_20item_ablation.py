#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cross-domain MATH extension — 20-item, cross-model, paired standard-vs-no-Step-3
ablation. Sibling of unified_20item_ablation.py, for the exploratory math families.

Design (mirrors the physics ablation, per the user's 5/5/5/5 decision):
  - 20 items = 5 draws each from M1 uniform motion, M2 simple interest,
    M3 percentage chain, M4 concentration mixing (from math_extension.json).
  - Balanced 10 en / 10 zh (starting language alternates per family).
  - Two conditions per item: `standard` (full 5-step causal scaffold) and
    `no_step3` (the causal-relationship step removed, renumbered to 4 steps).
  - Three models: GPT-4o, Claude, DeepSeek. Temperature 0.0.
  - The score drop is expected to come from the no_step3 condition across the
    T1–T3 range, exactly parallel to the physics finding — not from item
    difficulty alone.

Scaffold note: the math items use a MATH-NEUTRAL 5-step scaffold defined locally
here (LEAD = "Solve the following problem.", step 5 = "Check the result for
reasonableness."), NOT run_experiment.build_prompt's physics wording. It keeps the
exact "five steps"/"五个步骤" phrasing that remove_step3 keys on, so the ablation
mechanics are identical. run_experiment / nltb_v3.0.json are never touched.

Unlike the physics ablation, EVERY response here is a fresh API call — none of
these problems exist in any prior corpus.

IMPORTANT: this script makes live API calls and must be run BY THE USER with their
own credentials (ANTHROPIC_API_KEY, OPENAI_API_KEY, DEEPSEEK_API_KEY set in the
environment). It is intentionally not executed during code authoring. No results
are fabricated — the output files do not exist until the user runs this.

    python math_20item_ablation.py

Outputs:
    math_20item_ablation_results.jsonl   -- one row per (item, model, condition)
    math_20item_ablation_blank.csv       -- blank 5-dim annotation sheet
"""

import csv
import json
import os
import re

from run_experiment import (
    AnthropicClient,
    DeepSeekClient,
    OpenAIClient,
    ANSWER_FORMAT,
    PROBLEM_LABEL,
    call_with_retry,
    score,
)

HERE = os.path.dirname(os.path.abspath(__file__))
BENCH_PATH = os.path.join(HERE, "math_extension.json")
OUT_JSONL = os.path.join(HERE, "math_20item_ablation_results.jsonl")
OUT_CSV = os.path.join(HERE, "math_20item_ablation_blank.csv")

GPT4O_MODEL = "gpt-4o"
CLAUDE_MODEL = "claude-opus-4-8"
DEEPSEEK_MODEL = "deepseek-v4-pro"

# ── Math-neutral 5-step causal scaffold (kept structurally identical to the
#    physics _UNIFIED_COT_STEPS so remove_step3 works; only "physics"/"physical"
#    wording is removed). ────────────────────────────────────────────────────
MATH_LEAD = {"en": "Solve the following problem.", "zh": "请解答下面的问题。"}
MATH_COT = {
    "en": ("Show your reasoning in exactly these five steps:\n"
           "1. Identify the system or quantity under study.\n"
           "2. Identify all the minimum required variables.\n"
           "3. State the causal relationship (which quantity causes which).\n"
           "4. Substitute the values and compute.\n"
           "5. Check the result for reasonableness."),
    "zh": ("请严格按以下五个步骤展示你的推理：\n"
           "1. 确定所研究的对象或量。\n"
           "2. 找出所有最小必要变量。\n"
           "3. 说明因果关系（哪个量导致哪个量）。\n"
           "4. 代入数值并计算。\n"
           "5. 检验结果是否合理。"),
}


def build_math_prompt(lang, problem_text):
    af, plabel = ANSWER_FORMAT[lang], PROBLEM_LABEL[lang]
    cot = MATH_COT[lang]
    body = (f"{MATH_LEAD[lang]}\n{cot}\nThen {af}" if lang == "en"
            else f"{MATH_LEAD[lang]}\n{cot}\n然后{af}")
    return f"{body}\n\n{plabel}: {problem_text}"


def remove_step3(prompt, lang):
    """Drop the causal-relationship step (3) and renumber 4→3, 5→4.
    Same routine as unified_20item_ablation.remove_step3, kept local so this
    runner has no cross-dependency on the physics ablation module."""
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


# ── The 20 items: 5 per family, balanced 10 en / 10 zh. Starting language
#    alternates per family so the totals come out 10/10. ───────────────────────
def _family_items(fam, tier, start_en):
    langs = (["en", "zh", "en", "zh", "en"] if start_en
             else ["zh", "en", "zh", "en", "zh"])
    return [{"family_id": fam, "instance_id": f"{fam}_{i:03d}",
             "language": langs[i - 1], "tier": tier}
            for i in range(1, 6)]


ITEMS = (
    _family_items("M1", 1, start_en=True)    # 3 en / 2 zh
    + _family_items("M2", 2, start_en=False)  # 2 en / 3 zh
    + _family_items("M3", 3, start_en=True)   # 3 en / 2 zh
    + _family_items("M4", 3, start_en=False)  # 2 en / 3 zh
)

assert len(ITEMS) == 20
assert sum(1 for i in ITEMS if i["language"] == "en") == 10
assert sum(1 for i in ITEMS if i["language"] == "zh") == 10
assert len({i["instance_id"] for i in ITEMS}) == 20


def load_bench():
    bench = json.load(open(BENCH_PATH, encoding="utf-8"))
    return {(f["family_id"], f["instance_id"]): f for f in bench["families"]}


def resolve_item(item, bench_idx):
    fam = bench_idx[(item["family_id"], item["instance_id"])]
    lang = item["language"]
    return {
        **item,
        "problem": fam["variants"]["standard"][lang],
        "gold_targets": fam["gold_targets"],
        "gold_causal_chain": fam["gold_causal_chain"] if lang == "en" else fam["gold_causal_chain_zh"],
        "domain": fam["domain"],
        "concept": fam["concept"],
    }


def run_all():
    if not os.path.exists(BENCH_PATH):
        raise SystemExit(f"{BENCH_PATH} not found — run generate_math_extension.py first.")
    bench_idx = load_bench()
    resolved = [resolve_item(i, bench_idx) for i in ITEMS]

    for key in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "DEEPSEEK_API_KEY"):
        if not os.environ.get(key):
            raise SystemExit(f"{key} not set")

    gpt4o_client = OpenAIClient(GPT4O_MODEL)
    claude_client = AnthropicClient(CLAUDE_MODEL)
    deepseek_client = DeepSeekClient(DEEPSEEK_MODEL)

    clients = [
        (GPT4O_MODEL, gpt4o_client, 1500),
        (CLAUDE_MODEL, claude_client, 1500),
        (DEEPSEEK_MODEL, deepseek_client, 8000),
    ]

    rows = []
    for item in resolved:
        label = f"{item['instance_id']} ({item['language']}, T{item['tier']}, {item['domain']})"
        print(f"=== {label} ===")

        full_prompt = build_math_prompt(item["language"], item["problem"])
        ablated_prompt = remove_step3(full_prompt, lang=item["language"])

        for model_name, client, max_tok in clients:
            for cond_name, prompt in [("standard", full_prompt), ("no_step3", ablated_prompt)]:
                print(f"  -> {model_name} {cond_name}")
                resp = call_with_retry(lambda p=prompt, mt=max_tok: client.generate(p, 0.0, mt))
                sc = score(resp, item["gold_targets"])
                rows.append({**item, "model": model_name, "prompt_condition": cond_name,
                             "prompt": prompt, "raw_response": resp, **sc, "source": "fresh_api"})
                print(f"     acc={sc['acc']}")

    with open(OUT_JSONL, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"\nwrote {len(rows)} rows -> {OUT_JSONL}")
    write_annotation_sheet(rows, OUT_CSV)


def write_annotation_sheet(rows, out_path):
    cols = [
        "annotator", "run_id", "model", "prompt_condition", "language", "family_id",
        "instance_id", "tier", "domain", "concept", "source", "item_problem",
        "gold_causal_chain", "irrelevant_vars", "model_response",
        "dim1_object", "dim2_causalvars", "dim3_direction", "dim4_deconfound",
        "dim5_chain", "cfs_mechanism", "cfs_intervention", "con", "fpf",
        "error_primary", "notes",
    ]
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for i, r in enumerate(rows):
            gold_str = "; ".join(f"{t['key']} = {t['value']} {t['unit']}".strip()
                                 for t in r["gold_targets"])
            w.writerow({
                "annotator": "YOUR_INITIALS",
                "run_id": f"{r['model']}-{r['instance_id']}-{r['prompt_condition']}-{r['language']}-{i}",
                "model": r["model"], "prompt_condition": r["prompt_condition"],
                "language": r["language"], "family_id": r["family_id"],
                "instance_id": r["instance_id"], "tier": r["tier"],
                "domain": r["domain"], "concept": r["concept"], "source": r["source"],
                "item_problem": r["problem"],
                "gold_causal_chain": r.get("gold_causal_chain", "") + f"  [gold: {gold_str}]",
                "irrelevant_vars": "", "model_response": r["raw_response"],
                "dim1_object": "", "dim2_causalvars": "", "dim3_direction": "",
                "dim4_deconfound": "", "dim5_chain": "",
                "cfs_mechanism": "", "cfs_intervention": "",
                "con": "", "fpf": "", "error_primary": "", "notes": "",
            })
    print(f"wrote {len(rows)} rows -> {out_path}")


if __name__ == "__main__":
    run_all()
