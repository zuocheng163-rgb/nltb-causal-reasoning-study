#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tier-4 confound-free dim3/dim5 no-Step-3 ablation, for Claude Opus 4.8 and
DeepSeek-v4-pro (report_nltb_v3_final.md §5.3's open item).

Background: the original 8-item §4.6 ablation (GPT-4o) used one Tier-1 +
one Tier-4 item per domain. Its two Tier-4 circuit items (D3RC8, D3RL8)
are worded as an explicit two-part question -- "(a) find the time constant
tau, (b) find X at t=2*tau" -- which asks the model to report tau directly.
That confounds the test: you can no longer tell whether causal-direction
language around tau is spontaneous or just compliance with the item's own
explicit request to state it. This blocked reusing those two items (or
running an equivalent) for Claude/DeepSeek.

Fix: D3RC8/D3RL8 are rewritten below to the SAME single-final-answer shape
already used by D3RC6/D3RL6 (confirmed confound-free by direct reading of
their problem text) -- "...at t=2*tau, find <quantity>" with no separate
request to state tau. Numbers and gold targets are UNCHANGED from the
original D3RC8/D3RL8 (only the phrasing of the tau sub-request is
removed), so no new gold-chain computation was needed. D3RC1/D3RL1 (Tier 1)
are reused verbatim as the anchor items, exactly as in the original test.

This produces the 4-item, zh-only, no-Step-3 ablation set:
    D3RC1  (T1, unchanged)
    D3RC8  (T4, confound removed)
    D3RL1  (T1, unchanged)
    D3RL8  (T4, confound removed)
run against both models, mirroring the original 8-item GPT-4o test's design
(one T1 + one T4 per circuit domain) so the two model's results are
directly comparable to GPT-4o's §4.6 table.

Usage (run from the project root, in your own terminal, with your own keys):
    export ANTHROPIC_API_KEY=...
    export DEEPSEEK_API_KEY=...
    pip install anthropic openai   # if not already installed
    python3 tier4_confound_free_no_dim3.py

Cost: 4 items x 2 models = 8 calls total. DeepSeek gets max_tokens=8000
(matching deepseek_no_dim3_replication.py -- deepseek-v4-pro can burn a
large token budget on reasoning before reaching a final answer); Claude
gets max_tokens=1500 (matching regen_no_dim3_claude_replication.py).

Output:
    tier4_confound_free_no_dim3_results.jsonl   -- raw responses + auto ACC
    tier4_confound_free_no_dim3_blank.csv       -- blank 5-dim annotation sheet
                                                    (same columns as the
                                                    original no_dim3_instruction
                                                    sheet) for the actual
                                                    dim3/dim5 scoring pass
"""
import csv
import json
import os

from run_experiment import (
    AnthropicClient,
    DeepSeekClient,
    build_prompt,
    call_with_retry,
    score,
)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_JSONL = os.path.join(HERE, "tier4_confound_free_no_dim3_results.jsonl")
OUT_CSV = os.path.join(HERE, "tier4_confound_free_no_dim3_blank.csv")

CLAUDE_MODEL = "claude-opus-4-8"
DEEPSEEK_MODEL = "deepseek-v4-pro"

# -----------------------------------------------------------------------
# The 4 items. zh only, standard condition only -- same scope as the
# original 8-item §4.6 test (which was also zh-only, 1 instance each).
# -----------------------------------------------------------------------
ITEMS = [
    {
        "family_id": "D3RC1", "instance_id": "D3RC1_001", "domain": "D3_RC",
        "difficulty_tier": 1, "confound_removed": False,
        "problem_zh": (
            "一个未充电的电容 C = 5 μF 与电阻 R = 100 Ω 和电源 V₀ = 12 V 串联。"
            "求电路刚接通瞬间（t = 0⁺）流过电路的电流。"
        ),
        "gold_targets": [{"key": "I_0", "value": 120.0, "unit": "mA", "tol_pct": 2}],
    },
    {
        "family_id": "D3RC8", "instance_id": "D3RC8_001", "domain": "D3_RC",
        "difficulty_tier": 4, "confound_removed": True,
        "problem_zh": (
            "一个未充电的电容（C = 10 μF）与 R = 2000 Ω 和电源 V₀ = 6 V 在 t = 0 接通。"
            "经过两个时间常数（t = 2τ）后，求电容两端的电压。"
        ),
        "gold_targets": [{"key": "V_C_at_2tau", "value": 5.188, "unit": "V", "tol_pct": 3}],
    },
    {
        "family_id": "D3RL1", "instance_id": "D3RL1_001", "domain": "D3_RL",
        "difficulty_tier": 1, "confound_removed": False,
        "problem_zh": (
            "一个串联 RL 电路，R = 100 Ω，电感 L = 2000 mH，电源 V₀ = 12 V。"
            "求稳态电流（开关接通很长时间后）。"
        ),
        "gold_targets": [{"key": "I_ss", "value": 120.0, "unit": "mA", "tol_pct": 2}],
    },
    {
        "family_id": "D3RL8", "instance_id": "D3RL8_001", "domain": "D3_RL",
        "difficulty_tier": 4, "confound_removed": True,
        "problem_zh": (
            "RL 电路：R = 100 Ω，L = 1000 mH，电源 V₀ = 10 V。开关在 t = 0 闭合。"
            "经过两个时间常数（t = 2τ），求电感电流。"
        ),
        "gold_targets": [{"key": "I_L_at_2tau", "value": 86.466, "unit": "mA", "tol_pct": 3}],
    },
]


def remove_step3(prompt, lang="zh"):
    """Same routine used by regen_no_dim3_claude_replication.py -- parses the
    numbered 1-5 step block out of a freshly built prompt, drops step 3
    (causal statement), renumbers 4->3 and 5->4."""
    import re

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
        steps[1],
        steps[2],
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
        line = line.replace("以下五个步骤", "以下四个步骤") if lang == "zh" else \
            line.replace("exactly these five steps", "exactly these four steps")
        new_lines.append(line)
    return "\n".join(new_lines)


def run_model(model_name, client, max_tokens):
    rows = []
    for item in ITEMS:
        full_prompt = build_prompt("C", "zh", item["problem_zh"], domain=item["domain"])
        ablated_prompt = remove_step3(full_prompt, lang="zh")
        print(f"  -> {model_name}  {item['family_id']}  (T{item['difficulty_tier']}, "
              f"confound_removed={item['confound_removed']})")
        resp = call_with_retry(
            lambda: client.generate(ablated_prompt, temperature=0.0, max_tokens=max_tokens)
        )
        sc = score(resp, item["gold_targets"])
        rows.append({
            "model": model_name,
            "family_id": item["family_id"],
            "instance_id": item["instance_id"],
            "domain": item["domain"],
            "difficulty_tier": item["difficulty_tier"],
            "confound_removed": item["confound_removed"],
            "condition": "standard",
            "language": "zh",
            "prompt": ablated_prompt,
            "raw_response": resp,
            "gold_targets": item["gold_targets"],
            **sc,
        })
        print(f"     acc={sc['acc']}  len(resp)={len(resp)}")
    return rows


def write_annotation_sheet(all_rows, out_path):
    cols = [
        "annotator", "run_id", "model", "language", "family_id", "instance_id",
        "condition", "difficulty_tier", "confound_removed", "item_problem",
        "gold_causal_chain", "irrelevant_vars", "model_response",
        "dim1_object", "dim2_causalvars", "dim3_direction", "dim4_deconfound",
        "dim5_chain", "cfs_mechanism", "cfs_intervention", "con", "fpf",
        "error_primary", "notes",
    ]
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for i, r in enumerate(all_rows):
            gold_str = "; ".join(f"{t['key']} = {t['value']} {t['unit']}" for t in r["gold_targets"])
            marker = "\n\n题目: "
            idx = r["prompt"].find(marker)
            problem = r["prompt"][idx + len(marker):].strip() if idx != -1 else r["prompt"]
            w.writerow({
                "annotator": "YOUR_INITIALS",
                "run_id": f"{r['model']}-{r['instance_id']}-nostep3-{i}",
                "model": r["model"],
                "language": r["language"],
                "family_id": r["family_id"],
                "instance_id": r["instance_id"],
                "condition": r["condition"],
                "difficulty_tier": r["difficulty_tier"],
                "confound_removed": r["confound_removed"],
                "item_problem": problem,
                "gold_causal_chain": gold_str,
                "irrelevant_vars": "",
                "model_response": r["raw_response"],
                "dim1_object": "", "dim2_causalvars": "", "dim3_direction": "",
                "dim4_deconfound": "", "dim5_chain": "",
                "cfs_mechanism": "", "cfs_intervention": "",
                "con": "", "fpf": "", "error_primary": "", "notes": "",
            })
    print(f"wrote {len(all_rows)} rows -> {out_path}")


def main():
    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise SystemExit("ANTHROPIC_API_KEY not set -- export it before running this script.")
    if not os.environ.get("DEEPSEEK_API_KEY"):
        raise SystemExit("DEEPSEEK_API_KEY not set -- export it before running this script.")

    print(f"Running {len(ITEMS)} items x 2 models (Claude Opus 4.8, DeepSeek-v4-pro)...")

    claude_client = AnthropicClient(CLAUDE_MODEL)
    print(f"\n[Claude: {CLAUDE_MODEL}]")
    claude_rows = run_model(CLAUDE_MODEL, claude_client, max_tokens=1500)

    deepseek_client = DeepSeekClient(DEEPSEEK_MODEL)
    print(f"\n[DeepSeek: {DEEPSEEK_MODEL}]")
    deepseek_rows = run_model(DEEPSEEK_MODEL, deepseek_client, max_tokens=8000)

    all_rows = claude_rows + deepseek_rows
    with open(OUT_JSONL, "w", encoding="utf-8") as f:
        for r in all_rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"\nwrote {len(all_rows)} rows -> {OUT_JSONL}")

    write_annotation_sheet(all_rows, OUT_CSV)

    print("\nSummary (auto ACC only -- dim3/dim5 need the annotation pass):")
    for r in all_rows:
        print(f"  {r['model']:<20} {r['family_id']}  T{r['difficulty_tier']}  acc={r['acc']}")


if __name__ == "__main__":
    main()
