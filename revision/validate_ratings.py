#!/usr/bin/env python3
"""Check both AI-assisted causal96 sheets against the unaided human ratings of strict dim3."""
import csv
import glob
import sys
from collections import Counter

import numpy as np

from analyze_causal96 import CLIENTS, OUT, agreement, effect, load, paired, sheet

DIM = "dim3_strict"


def read(path):
    raw = open(path, "rb").read()
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = raw.decode("gb18030")
    sep = ";" if text.split("\n")[0].count(";") > text.split("\n")[0].count(",") else ","
    return list(csv.DictReader(text.splitlines(keepends=True), delimiter=sep))


def main():
    key = {r["human_id"]: r["blind_id"] for r in read("v2_human_only_KEY_do_not_open.csv")}
    files = [f for f in glob.glob("v2_human_only*.csv") if "KEY" not in f and any(r[DIM].strip() for r in read(f))]
    if len(files) != 1:
        sys.exit(f"expected one completed sheet, found {files}")
    rows, source = read(files[0]), sheet("v2_causal96_rater_B.csv")
    print(files[0], len(rows), Counter(r[DIM].strip() for r in rows), "ids ok", {r["human_id"] for r in rows} == set(key),
          "text same", sum(r["model_response"].split() == source[key[r["human_id"]]]["model_response"].split() for r in rows))
    for r in rows:
        if r["notes"].strip():
            print("  note", r["human_id"], r[DIM], r["notes"][:200])
    human = {key[r["human_id"]]: {**r, DIM: r[DIM].strip()} for r in rows if r[DIM].strip() in ("0", "1")}
    a = sheet("v2_ratings_original/v2_causal96_rater_A_annoated.csv")
    b = sheet("v2_ratings_original/v2_causal96_rater_B_annotated.csv")
    raw = {r["run_id"]: r for r in load(OUT["causal96"])}
    full = [{**raw[k["run_id"]], "blind_id": i} for i, k in sheet("v2_causal96_KEY_do_not_open.csv").items()]
    info = {r["blind_id"]: r for r in full}
    ids = list(human)
    for name, s in (("A", a), ("B", b)):
        for part in ("all", "standard", "no_step3"):
            sub = [i for i in ids if part in ("all", info[i]["prompt_condition"])]
            x, y = (np.array([int(t[i][DIM]) for i in sub]) for t in (human, s))
            po, kappa, ac1 = agreement(list(x), list(y))
            rng = np.random.default_rng(0)
            inst = np.array([info[i]["instance_id"] for i in sub])
            groups = [np.flatnonzero(inst == g) for g in sorted(set(inst))]
            boot = []
            for _ in range(2000):
                j = np.concatenate([groups[g] for g in rng.integers(0, len(groups), len(groups))])
                boot.append(agreement(list(x[j]), list(y[j]))[1])
            lo, hi = np.nanpercentile(boot, [2.5, 97.5])
            print(f"{name} {part:9} n={len(sub)} agree {100 * po:.1f}% kappa {kappa:.2f} [{lo:.2f},{hi:.2f}] AC1 {ac1:.2f}"
                  f" human1/sheet0 {sum(x > y)} human0/sheet1 {sum(x < y)}")
    split = [i for i in ids if a[i][DIM] != b[i][DIM]]
    print("A/B split", len(split), "human sides with A", sum(human[i][DIM] == a[i][DIM] for i in split))
    hid = {v: k for k, v in key.items()}
    print("A=B but human differs", [(hid[i], info[i]["family_id"], info[i]["prompt_condition"], f"H{human[i][DIM]}") for i in ids
                                    if a[i][DIM] == b[i][DIM] != human[i][DIM]])
    for name, s in (("human", human), ("A", {i: a[i] for i in ids}), ("B", {i: b[i] for i in ids})):
        triples = {m: paired([r for r in full if r["model"] == m], s, DIM) for m in CLIENTS}
        for m, t in triples.items():
            print(f"{name:6}{m[:8]:9}", effect(t))
        print(f"{name:6}pooled   ", effect([x for t in triples.values() for x in t]))


if __name__ == "__main__":
    main()
