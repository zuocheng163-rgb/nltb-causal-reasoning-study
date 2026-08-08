#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Verification C — dim3/dim5 prompt-independence test.

Why: the standard Group-C prompt's Step 3 explicitly instructs "state the
causal relationship (which quantity causes which)" for every item, and the
five-numbered-step structure itself scaffolds a complete step-by-step chain.
This means dim3 (causal direction) and dim5 (chain narration) near-ceiling
rates in the main corpus (99.0%, 99.5%) may partly reflect instruction
compliance rather than spontaneous causal reasoning -- flagged as an
unresolved confound in report_nltb_v3.md Section 5.3 / Appendix C, and
analogous to the dim4/Step-2 confound that Verification A (Section 4.7)
already tested and ruled out.

This script mirrors Verification A's method exactly, applied to Step 3
instead of Step 2: a single, minimal edit removing ONLY the causal-statement
step (renumbering the remaining four), with everything else about the prompt
(lead-in, answer format, problem text, gold targets) held fixed. If the model
still spontaneously states a causal direction and narrates a complete chain
without being told to, dim3/dim5 measure genuine spontaneous behavior; if the
rates collapse, the original near-ceiling numbers were largely prompt
compliance.

Sample: 8 items, one per domain x tier extreme (T1 and T4), standard
condition, ZH, all currently scored dim3=1 and dim5=1 in annotation_sheet_final.csv
under the original 5-step prompt -- so any drop is directly attributable to
removing Step 3, not to picking items that were already borderline.
D1F8_001/D2R8_001 are pulled from the POST-FIX corrected-gold-formula rerun
(nltb_results_d1f8_d2r8_corrected.jsonl) rather than the original buggy
version, to keep this experiment on the current corrected benchmark state --
the D1F8/D2R8 gold-formula bug concerned which body to isolate, not causal
direction/chain narration, so it does not bear on dim3/dim5 either way, but
there is no reason to re-introduce a known-buggy item into a fresh test.

The underlying problem text and gold_targets are UNCHANGED -- pulled from the
frozen `prompt`/`gold_targets` fields in the source results files, not
regenerated from the benchmark file (see irr_en_stratified_sample.py for why
that would be unsafe).

Output: nltb_results_no_dim3_instruction.jsonl (8 rows) plus a ready-to-fill
annotation CSV (dim1-5/con/error/notes blank) for human scoring.
"""
import argparse
import json
import os

from run_experiment import OpenAIClient, ANSWER_FORMAT, PROBLEM_LABEL, call_with_retry, score, run_id_for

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


# (source_file, run_id) -- 8 items: T1+T4 per domain, standard/ZH, currently
# dim3=1 and dim5=1 in annotation_sheet_final.csv under the original prompt.
TARGETS = [
    ("nltb_results_n3_scored.jsonl", "83ef61baecd6364b"),                # D1F1_001 T1
    ("nltb_results_d1f8_d2r8_corrected.jsonl", "a77f5163b49fcba7"),      # D1F8_001 T4 (corrected gold)
    ("nltb_results_n3_scored.jsonl", "e76bc7b3e648e523"),                # D2R1_001 T1
    ("nltb_results_d1f8_d2r8_corrected.jsonl", "e1b88b205c3faa92"),      # D2R8_001 T4 (corrected gold)
    ("nltb_results_n3_scored.jsonl", "3aaf0e87be1118ad"),                # D3RC1_001 T1
    ("nltb_results_n3_scored.jsonl", "87d140bcd803e36c"),                # D3RC8_001 T4
    ("nltb_results_n3_scored.jsonl", "def35c6dde1404bf"),                # D3RL1_001 T1
    ("nltb_results_n3_scored.jsonl", "e8365d99808416f2"),                # D3RL8_001 T4
]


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
    ap.add_argument("--out", default=os.path.join(_here, "nltb_results_no_dim3_instruction.jsonl"))
    ap.add_argument("--annotation-out", default=os.path.join(_here, "annotation_sheet_no_dim3_instruction_blank.csv"))
    ap.add_argument("--model", default="gpt-4o")
    ap.add_argument("--temperature", type=float, default=0.0)
    ap.add_argument("--max-tokens", type=int, default=1500)
    args = ap.parse_args()

    if not os.environ.get("OPENAI_API_KEY"):
        raise SystemExit("OPENAI_API_KEY not set -- export it before running this script.")

    lookup = {}
    for fname, rid in TARGETS:
        with open(os.path.join(_here, fname), encoding="utf-8") as f:
            for line in f:
                d = json.loads(line)
                if d["run_id"] == rid:
                    lookup[rid] = d
                    break
    missing = [rid for _, rid in TARGETS if rid not in lookup]
    if missing:
        raise SystemExit(f"could not find run_ids in their source files: {missing}")

    done = load_done(args.out)
    client = OpenAIClient(args.model)
    out = open(args.out, "a", encoding="utf-8")
    n_new = 0
    rows_for_annotation = []
    for _, old_rid in TARGETS:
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
            "temperature": args.temperature, "prompt": prompt, "raw_response": resp,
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
