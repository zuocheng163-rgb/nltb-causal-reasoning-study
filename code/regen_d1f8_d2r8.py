#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Regenerate D1F8 and D2R8 items with the corrected contact-force / coupling-
torque formula, and re-run them against GPT-4o.

Background: _compute_D1F8 and _compute_D2R8 computed the contact
force / coupling torque using the wrong body (m2/I2 instead of m1/I1) — a
bug found by cross-referencing (a) an explicit physical derivation of "force
applied to the rear box/disc", (b) the human annotator's own independently-
recorded reasoning on the 8 flagged T4 failures, and (c) the fact that the
original question text never stated which body received the force at all.
Both the question text and the gold formula have been fixed in
generate_benchmark.py. This script:

  1. Reuses the EXACT existing parameter draws (m1/m2/F, I1/I2/tau) and
     distractor draws for every D1F8/D2R8 instance from nltb_v3.0_n3.json —
     nothing is re-randomized, so results stay comparable to the rest of the
     dataset. Only the question wording (now explicit) and the gold answer
     (now m1·a / I1·α) change.
  2. Builds fresh Group-C prompts (same 5-step scaffold as everything else)
     for all 4 conditions x 2 languages x 3 instances x 2 families = 48 items,
     repeat_index=0 only (matches what annotation actually uses).
  3. Calls GPT-4o fresh on each corrected prompt (the old responses were to
     the old, ambiguous problem text — they can't be reused).
  4. Scores each response against the corrected gold_targets using the same
     scorer as the main experiment harness.
  5. Writes results to nltb_results_d1f8_d2r8_corrected.jsonl and a blank
     annotation sheet (annotation_sheet_d1f8_d2r8_corrected.csv /
     _double_B.csv) in the same schema as the rest of the study, ready for
     manual dim1-5 annotation.

Requires OPENAI_API_KEY in the environment. Idempotent: reruns skip any
run_id already present in the output jsonl.
"""
import argparse
import csv
import json
import os

import generate_benchmark as gb
from generate_benchmark import _VARIANT_ID_SUFFIX
from run_experiment import OpenAIClient, build_prompt, call_with_retry, score, run_id_for
from annotation_toolkit import SHEET_COLS, DIMS, CFS_DIMS, EXTRA

FAMILIES = ["D1F8", "D2R8"]
CONDITIONS = ["standard", "isomorphic", "distractor_familiar", "distractor_alien"]
LANGS = ["en", "zh"]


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


def corrected_items(benchmark_path):
    """Yield (instance_id, condition, item_id, en_text, zh_text, irr_en, irr_zh,
    domain, difficulty_tier, gold_targets) using the FIXED generator functions
    but the EXISTING param/distractor draws — no new randomness introduced."""
    b = json.load(open(benchmark_path, encoding="utf-8"))
    fn = {
        "D1F8": (gb._compute_D1F8, gb._q_D1F8),
        "D2R8": (gb._compute_D2R8, gb._q_D2R8),
    }
    for inst in b["families"]:
        fid = inst["family_id"]
        if fid not in FAMILIES:
            continue
        compute, questions = fn[fid]
        gold_targets, _gi, _cen, _czh, _fg, _prot = compute(inst["params"])
        variants = questions(inst["params"], inst["distractors_drawn"])
        for cond in CONDITIONS:
            v = variants[cond]
            yield {
                "family_id": fid,
                "instance_id": inst["instance_id"],
                "domain": inst["domain"],
                "difficulty_tier": inst["difficulty_tier"],
                "condition": cond,
                "en": v["en"],
                "zh": v["zh"],
                "irrelevant_vars": v.get("irrelevant_vars", []),
                "irrelevant_vars_zh": v.get("irrelevant_vars_zh", []),
                "gold_targets": gold_targets,
            }


def main():
    _here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--benchmark", default=os.path.join(_here, "nltb_v3.0_n3.json"))
    ap.add_argument("--out", default=os.path.join(_here, "nltb_results_d1f8_d2r8_corrected.jsonl"))
    ap.add_argument("--sheet-out", default=os.path.join(_here, "annotation_sheet_d1f8_d2r8_corrected.csv"))
    ap.add_argument("--model", default="gpt-4o")
    ap.add_argument("--temperature", type=float, default=0.0)
    ap.add_argument("--max-tokens", type=int, default=1500)
    args = ap.parse_args()

    if not os.environ.get("OPENAI_API_KEY"):
        raise SystemExit("OPENAI_API_KEY not set — export it before running this script.")

    items = list(corrected_items(args.benchmark))
    print(f"{len(items)} items to run (expect {len(FAMILIES)}x{len(CONDITIONS)}x{len(LANGS)}x3 instances "
          f"= {len(FAMILIES)*len(CONDITIONS)*len(LANGS)*3})")

    done = load_done(args.out)
    client = OpenAIClient(args.model)
    out = open(args.out, "a", encoding="utf-8")
    n_new = 0
    for it in items:
        for lang in LANGS:
            # NOTE: do not truncate condition to 2 chars here — "distractor_familiar"
            # and "distractor_alien" collide on their first two letters ("di"),
            # which is the exact bug this whole correction effort started from.
            # Use the same collision-free suffix map as generate_benchmark.py.
            item_id = f"{it['instance_id']}-{_VARIANT_ID_SUFFIX[it['condition']]}-{lang}-corrected"
            rid = run_id_for(args.model, item_id, "C", lang, 0)
            if rid in done:
                continue
            prompt = build_prompt("C", lang, it[lang], domain=it["domain"])
            resp = call_with_retry(lambda: client.generate(prompt, args.temperature, args.max_tokens))
            sc = score(resp, it["gold_targets"])
            row = {
                "run_id": rid, "model": args.model, "family_id": it["family_id"],
                "instance_id": it["instance_id"], "domain": it["domain"],
                "item_id": item_id, "difficulty_tier": it["difficulty_tier"],
                "condition": it["condition"], "language": lang,
                "prompt_group": "C", "repeat_index": 0, "temperature": args.temperature,
                "prompt": prompt, "raw_response": resp,
                "gold_targets": it["gold_targets"], **sc,
                "irrelevant_vars": it["irrelevant_vars"] if lang == "en" else it["irrelevant_vars_zh"],
                "cot_text": resp,
            }
            out.write(json.dumps(row, ensure_ascii=False) + "\n")
            out.flush()
            n_new += 1
            print(f"  [{n_new}] {it['family_id']} {it['instance_id']} {it['condition']} {lang} "
                  f"acc={sc['acc']}")
    out.close()
    print(f"done: {n_new} new rows -> {args.out}")

    build_sheet(args.out, args.sheet_out)


def build_sheet(results_path, sheet_out):
    rows = [json.loads(l) for l in open(results_path, encoding="utf-8")]

    def make_row(r, annotator):
        return {
            "annotator": annotator,
            "run_id": r["run_id"],
            "language": r["language"],
            "item_problem": r["prompt"].split("Problem: " if r["language"] == "en" else "题目: ")[-1].strip(),
            "gold_causal_chain": "; ".join(
                f"{t.get('key','answer')} = {t['value']:g} {t.get('unit','')}".strip()
                for t in r.get("gold_targets", [])),
            "irrelevant_vars": "; ".join(r.get("irrelevant_vars", []) or []),
            "model_response": r["cot_text"],
            **{d[0]: "" for d in DIMS}, **{d[0]: "" for d in CFS_DIMS}, **{k: "" for k in EXTRA},
        }

    for label, annotator in [(sheet_out, "A"),
                              (os.path.splitext(sheet_out)[0] + "_double_B.csv", "B")]:
        with open(label, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=SHEET_COLS)
            w.writeheader()
            for r in rows:
                w.writerow(make_row(r, annotator))
    print(f"annotation sheets -> {sheet_out} / {os.path.splitext(sheet_out)[0]}_double_B.csv")


if __name__ == "__main__":
    main()
