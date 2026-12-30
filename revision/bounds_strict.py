#!/usr/bin/env python3
"""How far can the strict dim3 result move if the disputed responses are scored either way?

Disputed: the 30 on which sheets A, B and the first pass were not unanimous, plus those the
independent second rating scores differently from a unanimous score (4, giving 34).
"""
import contextlib
import io

from analyze_causal96 import CLIENTS, OUT, effect, load, paired, sheet
from finalize_strict import DIM, main as final_labels
from second_rater_sheet import second_scores
from validate_ratings import read

with contextlib.redirect_stdout(io.StringIO()):
    final = {i: int(v[DIM]) for i, v in final_labels().items()}
raw = {r["run_id"]: r for r in load(OUT["causal96"])}
full = [{**raw[k["run_id"]], "blind_id": i} for i, k in sheet("v2_causal96_KEY_do_not_open.csv").items()]
no3 = {r["blind_id"] for r in full if r["prompt_condition"] == "no_step3"}
disputed = {r["blind_id"] for r in read("v2_adjudication_KEY_do_not_open.csv")}
wider = disputed | {i for i, v in second_scores().items() if i not in disputed and v != final[i]}


def show(name, labels):
    s = {i: {DIM: v} for i, v in labels.items()}
    t = {m: paired([r for r in full if r["model"] == m], s, DIM) for m in CLIENTS}
    for m, x in t.items():
        print(f"{name:34}{m[:8]:9}", effect(x))
    print(f"{name:34}pooled   ", effect([y for x in t.values() for y in x]))


show("adjudicated", final)
show("smallest drop (no3=1, std=0)", {i: (int(i in no3) if i in disputed else v) for i, v in final.items()})
for name, no3_score in (("smallest", 1), ("largest", 0)):
    show(f"{name} drop, {len(wider)} disputed",
         {i: ((no3_score if i in no3 else 1 - no3_score) if i in wider else v) for i, v in final.items()})
show("disputed no3=1, std as adjudicated", {i: (1 if i in disputed & no3 else v) for i, v in final.items()})
show("largest drop (no3=0, std=1)", {i: (int(i not in no3) if i in disputed else v) for i, v in final.items()})
