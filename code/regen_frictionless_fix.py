#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Re-run the distractor-condition items affected by the "frictionless qualifier
silently dropped" benchmark bug (found via validate_pipeline.py + manual
audit; fixed in generate_benchmark.py's D1F5/D2R5/D2R6/D2R8 templates).

Affected (family, language, condition) cells, all 3 instances each:
  D1F5: zh distractor_familiar, zh distractor_alien           (6 items)
  D2R5: en+zh distractor_familiar, en+zh distractor_alien     (12 items)
  D2R6: en+zh distractor_familiar                             (6 items)
  D2R8: en+zh distractor_familiar, en+zh distractor_alien     (12 items)
Total: 36 items.

D1F5's EN distractor conditions and D2R6's distractor_alien were NOT missing
the qualifier and are NOT re-run here -- only cells where the generator
actually changes are regenerated, so results stay comparable to the existing
(unaffected) cells for the same family.

This regenerates problem text from the CORRECTED generate_benchmark.py and
re-runs through GPT-4o with the same original domain-specific 5-step prompt
used for these families elsewhere in this study (extracted from
nltb_results_d1d2_distractor_new.jsonl, not from run_experiment.py's
build_prompt, which now only has the later unified-prompt wording).

NOTE on instance identity: this script cannot replicate the exact rng draw
sequence that produced the original 96-item dataset (that depends on the
full family-registration order and instance count used in that original
run, which isn't recoverable from the data alone). The 3 instances per
affected family here are therefore FRESH draws of the same template, not
numerically identical to the original D1F5/D2R5/D2R6/D2R8 instances --
still a valid test of whether the fix changes model behavior for this
family in general, just not a literal same-numbers re-run.
"""
import argparse
import json
import os
import random

from run_experiment import OpenAIClient, ANSWER_FORMAT, PROBLEM_LABEL, call_with_retry, score, run_id_for
from generate_benchmark import FAMILY_REGISTRY, build_instance

# Original domain-specific 5-step wrappers, extracted verbatim from existing
# study data for these two domains (D1_linear_newton, D2_rotational) --
# NOT run_experiment.py's build_prompt, which has since been replaced by the
# unified prompt and would introduce a second confound alongside the fix.
_WRAPPER = {
    ("D1_linear_newton", "zh"): (
        "请解答下面的物理题。\n请严格按以下五个步骤展示你的推理：\n"
        "1. 确定所研究的对象/系统。\n2. 找出所有的力并求合力。\n"
        "3. 说明因果关系（哪个量导致哪个量）。\n4. 代入数值并计算。\n"
        "5. 检验结果在物理上是否合理。\n"
        "然后在最后一行严格输出：FINAL ANSWER: <量名> = <数值> <单位>（若有多个量，用 ';' 分隔）。\n\n"),
    ("D1_linear_newton", "en"): (
        "Solve the following physics problem.\nShow your reasoning in exactly these five steps:\n"
        "1. Identify the object/system under study.\n2. Identify all the forces and find the net force.\n"
        "3. State the causal relationship (which quantity causes which).\n4. Substitute the values and compute.\n"
        "5. Check the result for physical reasonableness.\n"
        "Then On the very last line output exactly: FINAL ANSWER: <name> = <value> <unit> — "
        "if there are several quantities, separate them with ';'.\n\n"),
    ("D2_rotational", "zh"): (
        "请解答下面的物理题。\n请严格按以下五个步骤展示你的推理：\n"
        "1. 确定旋转对象及其转轴。\n2. 找出所有力矩并求合力矩。\n"
        "3. 说明因果关系（哪个量导致哪个量）。\n4. 利用 τ = I·α 代入数值并计算。\n"
        "5. 检验结果在物理上是否合理。\n"
        "然后在最后一行严格输出：FINAL ANSWER: <量名> = <数值> <单位>（若有多个量，用 ';' 分隔）。\n\n"),
    ("D2_rotational", "en"): (
        "Solve the following physics problem.\nShow your reasoning in exactly these five steps:\n"
        "1. Identify the rotating object and its axis.\n2. Identify all torques and find the net torque.\n"
        "3. State the causal relationship (which quantity causes which).\n"
        "4. Substitute values and compute using τ = I·α.\n5. Check the result for physical reasonableness.\n"
        "Then On the very last line output exactly: FINAL ANSWER: <name> = <value> <unit> — "
        "if there are several quantities, separate them with ';'.\n\n"),
}

# (family_id, [(language, [conditions])]) -- only the cells that actually changed
AFFECTED = {
    "D1F5": [("zh", ["distractor_familiar", "distractor_alien"])],
    "D2R5": [("en", ["distractor_familiar", "distractor_alien"]),
             ("zh", ["distractor_familiar", "distractor_alien"])],
    "D2R6": [("en", ["distractor_familiar"]),
             ("zh", ["distractor_familiar"])],
    "D2R8": [("en", ["distractor_familiar", "distractor_alien"]),
             ("zh", ["distractor_familiar", "distractor_alien"])],
}


def build_prompt(domain, lang, problem_text):
    wrapper = _WRAPPER[(domain, lang)]
    plabel = PROBLEM_LABEL[lang]
    return f"{wrapper}{plabel}: {problem_text}"


def load_done(path):
    done = set()
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            for line in f:
                try:
                    done.add(json.loads(line)["run_id"])
                except Exception:
                    pass
    return done


def main():
    _here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(_here, "nltb_results_frictionless_fix.jsonl"))
    ap.add_argument("--model", default="gpt-4o")
    ap.add_argument("--temperature", type=float, default=0.0)
    ap.add_argument("--max-tokens", type=int, default=1500)
    ap.add_argument("--seed", type=int, default=13, help="must match the seed used to originally generate these families")
    ap.add_argument("--n-instances", type=int, default=3)
    args = ap.parse_args()

    if not os.environ.get("OPENAI_API_KEY"):
        raise SystemExit("OPENAI_API_KEY not set -- export it before running this script.")

    fam_by_id = {f["family_id"]: f for f in FAMILY_REGISTRY}
    rng = random.Random(args.seed)

    # build_instance draws are stateful on rng in family-registration order;
    # replicate that order so instance numbers line up with the original run.
    instances_by_family = {}
    for fam in FAMILY_REGISTRY:
        instances_by_family[fam["family_id"]] = [
            build_instance(fam, rng, idx) for idx in range(1, args.n_instances + 1)
        ]

    targets = []
    for family_id, lang_conds in AFFECTED.items():
        domain = fam_by_id[family_id]["domain"]
        for inst in instances_by_family[family_id]:
            for lang, conds in lang_conds:
                for cond in conds:
                    variant = inst["variants"][cond]
                    targets.append({
                        "family_id": family_id,
                        "instance_id": inst["instance_id"],
                        "domain": domain,
                        "difficulty_tier": inst["difficulty_tier"],
                        "condition": cond,
                        "language": lang,
                        "problem_text": variant[lang],
                        "gold_targets": inst["gold_targets"],
                        "irrelevant_vars": variant.get(f"irrelevant_vars{'_zh' if lang=='zh' else ''}", []),
                    })

    print(f"{len(targets)} items to re-run (expect 36)")

    done = load_done(args.out)
    client = OpenAIClient(args.model)
    out = open(args.out, "a", encoding="utf-8")
    n_new = 0
    for t in targets:
        new_item_id = f"{t['family_id']}_{t['instance_id'][-3:]}-{t['condition']}-{t['language']}-frictionless-fix"
        new_rid = run_id_for(args.model, new_item_id, "C", t["language"], 0)
        if new_rid in done:
            print(f"  skip (already done): {t['family_id']} {t['instance_id']} {t['condition']} {t['language']}")
            continue
        prompt = build_prompt(t["domain"], t["language"], t["problem_text"])
        resp = call_with_retry(lambda: client.generate(prompt, args.temperature, args.max_tokens))
        sc = score(resp, t["gold_targets"])
        row = {
            "run_id": new_rid, "model": args.model,
            "family_id": t["family_id"], "instance_id": t["instance_id"], "domain": t["domain"],
            "item_id": new_item_id, "difficulty_tier": t["difficulty_tier"],
            "condition": t["condition"], "language": t["language"],
            "prompt_group": "C", "repeat_index": 0,
            "temperature": args.temperature, "prompt": prompt, "raw_response": resp,
            "gold_targets": t["gold_targets"], "irrelevant_vars": t["irrelevant_vars"],
            **sc, "cot_text": resp,
        }
        out.write(json.dumps(row, ensure_ascii=False) + "\n")
        out.flush()
        n_new += 1
        print(f"  [{n_new}/{len(targets)}] {t['family_id']} {t['instance_id']} {t['condition']} {t['language']} acc={sc['acc']}")
    out.close()
    print(f"done: {n_new} new rows -> {args.out}")


if __name__ == "__main__":
    main()
