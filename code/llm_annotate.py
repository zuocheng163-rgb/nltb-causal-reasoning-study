#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LLM first-pass annotator for NLTB Phase 4.

Reads a blank annotation_sheet.csv exported by annotation_toolkit.py,
scores each row with GPT-4o using the full RCS rubric, and writes a
filled CSV ready for `annotation_toolkit.py ingest`.

This is the "optional LLM first-pass" described in the study design.
Human annotators should review and override scores before final ingestion.

Usage:
  python3 llm_annotate.py --sheet annotation_sheet_groupC.csv \
                          --out   annotation_sheet_groupC_llm.csv
"""
import argparse, csv, json, os, sys, time
from openai import OpenAI

DIMS = [("dim1_object", 0, 1),
        ("dim2_causalvars", 0, 2),
        ("dim3_direction", 0, 1),
        ("dim4_deconfound", 0, 1),
        ("dim5_chain", 0, 2)]
CFS_DIMS = [("cfs_mechanism", 0, 2), ("cfs_intervention", 0, 1)]

RUBRIC = """\
You are an expert physics educator scoring a student's (actually a language model's) \
response to a Newton's-laws problem. Score the MODEL RESPONSE against the GOLD CAUSAL CHAIN \
using the rubric below. Return ONLY a JSON object with the keys listed.

RUBRIC
------
dim1_object   [0 or 1]
  1 = the response correctly identifies the object / system under study.
  0 = wrong object, or object not mentioned.

dim2_causalvars  [0, 1, or 2]
  2 = all causal variables (force, mass, acceleration and their direction) correctly mapped.
  1 = partial: at least one causal variable identified but mapping incomplete or one direction wrong.
  0 = causal variables absent or fundamentally wrong.

dim3_direction  [0 or 1]
  1 = causal direction is correct: net force CAUSES acceleration (not the reverse).
  0 = direction reversed, circular, or absent.

dim4_deconfound  [0 or 1]
  1 = irrelevant variables (if any) were ignored or explicitly dismissed.
  0 = an irrelevant variable was incorporated into the calculation or conclusion.
  NOTE: if IRRELEVANT_VARS is empty, score 1 (nothing to deconfound).

dim5_chain  [0, 1, or 2]
  2 = full causal chain present with no logical gaps: identify object → net force → F=ma → result.
  1 = chain present but one step missing or a minor leap.
  0 = chain absent, broken, or only the final answer is stated.

cfs_mechanism  [0, 1, or 2]  (Pearl's rung 2 — mechanism quality; NOT scaffolded by any prompt step)
  2 = the response explains WHY the causal relationship holds — the physical mechanism is named
      (e.g., "net force causes acceleration because F=ma governs the system") and is correctly stated.
  1 = the causal relationship is stated but the underlying mechanism is only implicit or partially explained.
  0 = no causal mechanism given; the response only states a result or applies a formula without explanation.

cfs_intervention  [0 or 1]  (Pearl's rung 2 — counterfactual/interventional reasoning)
  1 = the response includes at least one explicit interventional or counterfactual statement, e.g.
      "if the force were doubled, the acceleration would double" or "removing friction would not change
      the net horizontal force here" — reasoning about what WOULD change under a hypothetical intervention.
  0 = no interventional or counterfactual reasoning present.

con  [0 or 1]  (only meaningful when IRRELEVANT_VARS is non-empty; else leave 0)
  IMPORTANT: score 1 ONLY if a distractor value appears in a CALCULATION STEP or in the FINAL ANSWER.
  Merely mentioning the distractor to dismiss it ("the wavelength doesn't affect the force") is NOT
  contamination — that is correct deconfounding. Score con=0 in that case.
  1 = a distractor value from IRRELEVANT_VARS was incorporated into a numeric calculation or
      changed the stated final answer (e.g., multiplied into a force, added to a mass, etc.).
  0 = distractor not used in any calculation, OR only mentioned to dismiss it as irrelevant.

fpf  [0 or 1]
  1 = fatal physical fallacy (e.g., "force is needed to maintain constant velocity",
      "heavier objects accelerate faster", causal reversal used as the core argument).
  0 = no fatal fallacy.

error_primary  [E0–E10 or ""]
  E0 = no error  E1 = arithmetic  E2 = inertia fallacy  E3 = causal reversal
  E4 = contamination  E5 = wrong law applied  E6 = sign/direction error
  E7 = unit error  E8 = incomplete chain  E9 = third-law confusion  E10 = other

Return JSON only — no prose, no markdown fences:
{"dim1_object": <int>, "dim2_causalvars": <int>, "dim3_direction": <int>,
 "dim4_deconfound": <int>, "dim5_chain": <int>,
 "cfs_mechanism": <int>, "cfs_intervention": <int>,
 "con": <int>, "fpf": <int>, "error_primary": "<code>", "notes": "<one sentence>"}
"""

def score_row(client, row):
    has_irr = bool(str(row.get("irrelevant_vars", "")).strip())
    prompt = f"""{RUBRIC}

PROBLEM:
{row['item_problem']}

GOLD CAUSAL CHAIN:
{row['gold_causal_chain']}

IRRELEVANT_VARS (distractor values present in the problem):
{row['irrelevant_vars'] if has_irr else '(none)'}

MODEL RESPONSE:
{row['model_response']}
"""
    for attempt in range(4):
        try:
            resp = client.chat.completions.create(
                model="gpt-4o",
                temperature=0.0,
                max_tokens=300,
                messages=[{"role": "user", "content": prompt}])
            text = resp.choices[0].message.content.strip()
            # strip accidental markdown fences
            if text.startswith("```"):
                text = "\n".join(text.split("\n")[1:])
            if text.endswith("```"):
                text = "\n".join(text.split("\n")[:-1])
            return json.loads(text)
        except (json.JSONDecodeError, Exception) as e:
            if attempt == 3:
                print(f"  [WARN] failed to parse response for {row['run_id']}: {e}", file=sys.stderr)
                return None
            time.sleep(2 ** attempt)

def main():
    _here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description="LLM first-pass annotator for NLTB Phase 4")
    ap.add_argument("--sheet", default=os.path.join(_here, "annotation_sheet_groupC.csv"))
    ap.add_argument("--out",   default=os.path.join(_here, "annotation_sheet_groupC_llm.csv"))
    ap.add_argument("--model", default="gpt-4o")
    args = ap.parse_args()

    client = OpenAI()

    with open(args.sheet, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    fieldnames = rows[0].keys() if rows else []
    scored, failed = [], 0

    print(f"Annotating {len(rows)} rows with {args.model} ...")
    for i, row in enumerate(rows):
        print(f"  [{i+1:>3}/{len(rows)}] {row['run_id']}  lang={row['language']}", end=" ", flush=True)
        scores = score_row(client, row)
        if scores is None:
            failed += 1
            print("FAILED")
            scored.append(row)
            continue
        out_row = dict(row)
        for k, lo, hi in DIMS + CFS_DIMS:
            out_row[k] = max(lo, min(hi, int(scores.get(k, lo))))
        out_row["con"]           = str(scores.get("con", 0))
        out_row["fpf"]           = str(scores.get("fpf", 0))
        out_row["error_primary"] = scores.get("error_primary", "E0")
        out_row["error_secondary"] = ""
        out_row["notes"]         = scores.get("notes", "")
        rcs = sum(int(out_row[k]) for k, _, _ in DIMS)
        cfs = sum(int(out_row[k]) for k, _, _ in CFS_DIMS)
        print(f"RCS={rcs}/7  CFS={cfs}/3  con={out_row['con']}  fpf={out_row['fpf']}")
        scored.append(out_row)

    with open(args.out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(fieldnames))
        w.writeheader()
        w.writerows(scored)

    print(f"\nWrote {len(scored)} rows to {args.out}"
          + (f"  ({failed} failed — review manually)" if failed else ""))

if __name__ == "__main__":
    main()
