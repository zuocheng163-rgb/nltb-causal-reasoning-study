#!/usr/bin/env python3
"""
Independent second rating of strict dim3 for the 48 responses without the causal-statement step.

  python3 second_rater_sheet.py --make     write the blank sheet and the key (refuses to overwrite)
  python3 second_rater_sheet.py            analyse the completed sheet kept in second_rater_48_original/

Analysis fixed on 2026-12-28, before any second rating existed:
  1. Main: responses scored 1, of 48, with a Wilson interval, next to the author's 13/48.
  2. Agreement with the author's first pass and with AI-assisted sheets A and B: percent, kappa
     (95% bootstrap over the 16 instances), and AC1.
  3. Secondary: paired drop from the author's with-step scores (44/48). It mixes two raters,
     because the second rater does not see the with-step responses.
Per-model counts are descriptive. All results are reported whatever their direction.

Added after the sheet came back: in S48 the score and the quotation are in one cell; load() separates them.
"""
import argparse
import csv
import random
import sys

import numpy as np

from analyze_causal96 import CLIENTS, agreement, effect, sheet, wilson
from validate_ratings import DIM, read

SHEET, KEY = "second_rater_48/second_rater_48.csv", "second_rater_48_KEY_do_not_open.csv"
RECEIVED = "second_rater_48_original/second_rater_48_completed.csv"
FIELDS = ["item", "language", "item_problem", "model_response", DIM, "evidence_quote", "notes"]


def first_pass():
    """blind_id -> the author's first-pass row"""
    ids = {r["human_id"]: r["blind_id"] for r in read("v2_human_only_KEY_do_not_open.csv")}
    return {ids[r["human_id"]]: r for r in read("v2_ratings_original/v2_human_only_strict.csv")}


def load(path=RECEIVED):
    """Rows of a completed sheet; a quotation typed after the score in the same cell is moved to its own column."""
    rows = read(path)
    for r in rows:
        cell = r[DIM].strip()
        if len(cell) > 1 and cell[0] in "01" and not cell[1].isdigit() and not r["evidence_quote"].strip():
            r[DIM], r["evidence_quote"] = cell[0], cell[1:]
            print("score and quotation separated:", r["item"])
    return rows


def second_scores(path=RECEIVED):
    """blind_id -> the second rater's score"""
    key = {r["item"]: r["blind_id"] for r in read(KEY)}
    return {key[r["item"]]: int(r[DIM]) for r in load(path)}


def make():
    info, source = sheet("v2_causal96_KEY_do_not_open.csv"), sheet("v2_causal96_rater_B.csv")
    ids = sorted(i for i in first_pass() if info[i]["prompt_condition"] == "no_step3")
    random.Random(20261228).shuffle(ids)
    with open(SHEET, "x", encoding="utf-8-sig", newline="") as f, open(KEY, "x", encoding="utf-8-sig", newline="") as g:
        out, key = csv.DictWriter(f, FIELDS, restval=""), csv.writer(g)
        out.writeheader()
        key.writerow(["item", "blind_id"])
        for n, i in enumerate(ids, 1):
            out.writerow({"item": f"S{n:02}", **{k: source[i][k] for k in FIELDS[1:4]}})
            key.writerow([f"S{n:02}", i])
    print("wrote", len(ids), "rows")


def analyse(path):
    key, info = {r["item"]: r["blind_id"] for r in read(KEY)}, sheet("v2_causal96_KEY_do_not_open.csv")
    source, rows = sheet("v2_causal96_rater_B.csv"), load(path)
    if {r["item"] for r in rows} != set(key) or len(rows) != len(key):
        sys.exit("item ids do not match the key")
    changed = [r["item"] for r in rows if r["model_response"].split() != source[key[r["item"]]]["model_response"].split()]
    bad = [r["item"] for r in rows if r[DIM].strip() not in ("0", "1")]
    if changed or bad:
        sys.exit(f"response text changed: {changed}; score missing or not 0/1: {bad}")
    squash = lambda s: "".join(s.split())
    print("1 without a quote found in the response:", [r["item"] for r in rows if r[DIM].strip() == "1" and not (
        squash(r["evidence_quote"]) and squash(r["evidence_quote"]) in squash(r["model_response"]))])
    second = {key[r["item"]]: int(r[DIM]) for r in rows}
    author = {i: int(r[DIM]) for i, r in first_pass().items()}
    ids = sorted(second)
    print("second rater", wilson(sum(second.values()), len(ids)), "| author", wilson(sum(author[i] for i in ids), len(ids)))
    for m in CLIENTS:
        sub = [i for i in ids if info[i]["model"] == m]
        print(f"  {m}: second {sum(second[i] for i in sub)}/{len(sub)}, author {sum(author[i] for i in sub)}/{len(sub)}")
    inst = np.array([info[i]["instance_id"] for i in ids])
    groups = [np.flatnonzero(inst == g) for g in sorted(set(inst))]
    x = np.array([second[i] for i in ids])
    for name, path_ in (("author", None), ("A", "v2_ratings_original/v2_causal96_rater_A_annoated.csv"),
                        ("B", "v2_ratings_original/v2_causal96_rater_B_annotated.csv")):
        other = author if path_ is None else {i: int(r[DIM]) for i, r in sheet(path_).items()}
        y, rng = np.array([other[i] for i in ids]), np.random.default_rng(0)
        po, kappa, ac1 = agreement(list(x), list(y))
        boot = []
        for _ in range(2000):
            j = np.concatenate([groups[g] for g in rng.integers(0, len(groups), len(groups))])
            boot.append(agreement(list(x[j]), list(y[j]))[1])
        lo, hi = np.nanpercentile(boot, [2.5, 97.5])
        print(f"vs {name:6} agree {100 * po:.1f}% kappa {kappa:.2f} [{lo:.2f},{hi:.2f}] AC1 {ac1:.2f}"
              f" second1/other0 {sum(x > y)} second0/other1 {sum(x < y)}")
    std = {(info[i]["model"], info[i]["instance_id"]): v for i, v in author.items() if info[i]["prompt_condition"] == "standard"}
    print("drop, author with step -> second rater without:",
          effect([(info[i]["instance_id"].split("_")[0], std[info[i]["model"], info[i]["instance_id"]], second[i]) for i in ids]))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--make", action="store_true")
    p.add_argument("--sheet", default=RECEIVED)
    a = p.parse_args()
    make() if a.make else analyse(a.sheet)
