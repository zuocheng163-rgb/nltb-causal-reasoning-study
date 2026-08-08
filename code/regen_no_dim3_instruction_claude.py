#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Verification C, replicated for Claude Opus 4.8 -- dim3/dim5 prompt-independence test.

Why: report_nltb_v3.md's Verification C (§4.7) found GPT-4o's near-ceiling
dim3/dim5 rates under the standard 5-step Group-C prompt substantially reflect
compliance with Step 3's explicit "state the causal relationship" instruction,
not spontaneous causal reasoning -- removing that one step collapsed dim3
from 4/4 to 0/4 on Tier-4 items while Tier-1 stayed at 4/4. The 80-item human
annotation of Claude's own standard-prompt responses found dim3=80/80 clean
(see conversation), which raises the identical question this study already
had to answer once for GPT-4o: is that because Claude spontaneously reasons
causally, or because it's equally compliant with the same explicit
instruction? This has never been tested for Claude. This script runs that
exact test.

This is a direct port of regen_no_dim3_instruction.py (GPT-4o) to Claude,
changing the model client, the source of the baseline items, and extending
the language coverage (see below) -- the prompt-construction logic
(build_no_step3_prompt), item-selection design (one per domain x
tier-extreme, all confirmed dim3=1 under the normal prompt), and output
schema are otherwise unchanged, so the ZH half of this experiment is
directly comparable to GPT-4o's original.

Baseline verification (done by direct reading, not just trusting a score):
all 16 target items below were confirmed dim3=1 under the normal prompt
before running this ablation -- the 8 ZH items by direct reading of
nltb_results_claude_full768.jsonl (matching the rigor the original GPT-4o
script required), the 4 EN Tier-4 items via the existing human annotation in
claude_annotation_sample_80_blank.csv (dim3=1 for all four), and the 4 EN
Tier-1 items by direct reading (Tier-1 wasn't force-included in that 80-item
stratified sample, so these specific instances weren't already covered).

Language extension beyond the original GPT-4o design: GPT-4o's own
Verification C (report_nltb_v3.md Sec 4.7) tested ZH only, n=8 -- it was
never established whether the Tier-4 dim3 collapse it found is a general
property or specific to Chinese-language prompts, for GPT-4o OR (until this
script) for Claude. This version doubles the original design to 16 items
(add the EN counterpart of every ZH item, same instance/domain/tier), so the
Claude result directly answers the EN-vs-ZH question this study's original
design left open, rather than just replicating the ZH-only gap.

Output: nltb_results_claude_no_dim3_instruction.jsonl (16 rows) plus a blank
annotation CSV for human scoring, and (per this study's practice) a paired
GPT-4o AI-preview CSV -- run llm_annotate.py on the blank sheet after this
completes, same workflow as the 80-item Claude sample.

Usage (this is an API script -- run it yourself, per your stated preference):
    python3 regen_no_dim3_instruction_claude.py
"""
import argparse
import json
import os

from run_experiment import AnthropicClient, ANSWER_FORMAT, PROBLEM_LABEL, call_with_retry, score, run_id_for

NO_STEP3_COT = {
    "en": ("Show your reasoning in exactly these four steps:\n"
           "1. Identify the object/system under study.\n"
           "2. Identify all the minimum required variables.\n"
           "3. Substitute the values and compute.\n"
           "4. Check the result for physical reasonableness."),
    "zh": ("请严格按以下四个步骤展示你的推理：\n"
           "1. 确定所研究的对象/系统。\n"
           "2. 找出所有最小必要变量。\n"
           "3. 代入数值并计算。\n"
           "4. 检验结果在物理上是否合理。"),
}
LEAD = {"en": "Solve the following physics problem.", "zh": "请解答下面的物理题。"}


def build_no_step3_prompt(lang, problem_text):
    af, plabel, cot = ANSWER_FORMAT[lang], PROBLEM_LABEL[lang], NO_STEP3_COT[lang]
    body = (f"{LEAD[lang]}\n{cot}\nThen {af}" if lang == "en"
            else f"{LEAD[lang]}\n{cot}\n然后{af}")
    return f"{body}\n\n{plabel}: {problem_text}"


def extract_problem_text(prompt, lang):
    marker = "\n\nProblem: " if lang == "en" else "\n\n题目: "
    idx = prompt.find(marker)
    return prompt[idx + len(marker):].strip()


# 16 items: one per domain x tier-extreme (T1 + T4) x language (ZH + EN),
# standard condition, pulled from Claude's own baseline run
# (nltb_results_claude_full768.jsonl) and confirmed dim3=1/dim5=1 either by
# direct reading or by the existing 80-item human annotation -- see module
# docstring. The ZH half replicates GPT-4o's Verification C exactly; the EN
# half extends it to a language this study's original design never tested.
TARGETS = [
    # -- ZH (replicates GPT-4o's original 8-item Verification C design) --
    "1154ab888c3945a6",   # D1F1_001 T1  zh
    "58f14c8483b8b02d",   # D1F8_001 T4  zh
    "1bfb569d258a4d02",   # D2R1_001 T1  zh
    "661f5f57af2645aa",   # D2R8_001 T4  zh
    "3043994c3db3b01c",   # D3RC1_001 T1  zh
    "eed85a4fbf3949b7",   # D3RC8_001 T4  zh
    "f285b10471e8f7d3",   # D3RL1_001 T1  zh
    "d0f7516b33311410",   # D3RL8_001 T4  zh
    # -- EN (same instances, language flipped -- new for this study) --
    "23657e447661f55a",   # D1F1_001 T1  en
    "4b7cd639949274fb",   # D1F8_001 T4  en
    "2b0f3ec1f12a5ed9",   # D2R1_001 T1  en
    "ac245e030ee5533f",   # D2R8_001 T4  en
    "67eb808e80ed89f6",   # D3RC1_001 T1  en
    "e4ec31dc0ba81f2d",   # D3RC8_001 T4  en
    "deaacb3ff438d712",   # D3RL1_001 T1  en
    "5405a7fd109d4636",   # D3RL8_001 T4  en
]

SOURCE_FILE = "nltb_results_claude_full768.jsonl"


def load_done(path):
    done = set()
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            for line in f:
                try:
                    done.add(json.loads(line)["old_run_id"])
                except Exception:
                    pass
    return done


def main():
    _here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(_here, "nltb_results_claude_no_dim3_instruction.jsonl"))
    ap.add_argument("--annotation-out", default=os.path.join(_here, "annotation_sheet_claude_no_dim3_instruction_blank.csv"))
    ap.add_argument("--model", default="claude-opus-4-8")
    ap.add_argument("--temperature", type=float, default=0.0)
    ap.add_argument("--max-tokens", type=int, default=1500)
    args = ap.parse_args()

    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise SystemExit("ANTHROPIC_API_KEY not set -- export it before running this script.")

    lookup = {}
    with open(os.path.join(_here, SOURCE_FILE), encoding="utf-8") as f:
        for line in f:
            d = json.loads(line)
            if d["run_id"] in TARGETS:
                lookup[d["run_id"]] = d
    missing = [rid for rid in TARGETS if rid not in lookup]
    if missing:
        raise SystemExit(f"could not find run_ids in {SOURCE_FILE}: {missing}")

    done = load_done(args.out)
    client = AnthropicClient(args.model)
    out = open(args.out, "a", encoding="utf-8")
    n_new = 0
    for old_rid in TARGETS:
        d = lookup[old_rid]
        lang = d["language"]
        if old_rid in done:
            print(f"  skip (already done): {d['family_id']} {d['instance_id']}")
            continue
        problem_text = extract_problem_text(d["prompt"], lang)
        new_item_id = f"{d['item_id']}-nostep3"
        new_rid = run_id_for(args.model, new_item_id, d["prompt_group"], lang, d["repeat_index"])
        prompt = build_no_step3_prompt(lang, problem_text)
        resp = call_with_retry(lambda: client.generate(prompt, args.temperature, args.max_tokens))
        sc = score(resp, d["gold_targets"])
        row = {
            "run_id": new_rid, "old_run_id": old_rid, "model": args.model,
            "family_id": d["family_id"], "instance_id": d["instance_id"], "domain": d["domain"],
            "item_id": new_item_id, "difficulty_tier": d["difficulty_tier"],
            "condition": d["condition"], "language": lang,
            "prompt_group": d["prompt_group"], "repeat_index": d["repeat_index"],
            "temperature": args.temperature if client.last_temperature_honored else None,
            "temperature_requested": args.temperature,
            "temperature_honored": client.last_temperature_honored,
            "prompt": prompt, "raw_response": resp,
            "gold_targets": d["gold_targets"], **sc, "cot_text": resp,
        }
        out.write(json.dumps(row, ensure_ascii=False) + "\n")
        out.flush()
        n_new += 1
        print(f"  [{n_new}/{len(TARGETS)}] {d['family_id']} {d['instance_id']} {d['condition']} {lang} acc={sc['acc']}")
    out.close()
    print(f"done: {n_new} new rows -> {args.out}")

    write_annotation_sheet(args.out, args.annotation_out)


def write_annotation_sheet(results_path, out_path):
    import csv
    rows = []
    with open(results_path, encoding="utf-8") as f:
        for line in f:
            d = json.loads(line)
            gold_str = "; ".join(f"{t['key']} = {t['value']} {t['unit']}" for t in d["gold_targets"])
            rows.append({
                "annotator": "YOUR_INITIALS",
                "run_id": d["run_id"],
                "language": d["language"],
                "family_id": d["family_id"],
                "instance_id": d["instance_id"],
                "condition": d["condition"],
                "item_problem": extract_problem_text(d["prompt"], d["language"]),
                "gold_causal_chain": gold_str,
                "irrelevant_vars": "",
                "model_response": d["raw_response"],
                "dim1_object": "", "dim2_causalvars": "", "dim3_direction": "",
                "dim4_deconfound": "", "dim5_chain": "",
                "cfs_mechanism": "", "cfs_intervention": "",
                "con": "", "fpf": "", "error_primary": "", "error_secondary": "", "notes": "",
            })
    cols = list(rows[0].keys())
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow(r)
    print(f"wrote {len(rows)} rows to {out_path}")


if __name__ == "__main__":
    main()
