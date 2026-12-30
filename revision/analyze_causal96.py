#!/usr/bin/env python3
"""Agreement and paired prompt effects for the causal96 ratings (input files are read only)."""
import csv
from collections import Counter

import numpy as np
from scipy.stats import binomtest

from collect_v2 import CLIENTS, OUT, load

DIMS = ("dim3_strict", "dim3_lenient", "dim4_parsimony")


def sheet(path):
    with open(path, encoding="utf-8-sig") as f:
        return {r["blind_id"]: r for r in csv.DictReader(f)}


def agreement(x, y):
    n = len(x)
    po = sum(a == b for a, b in zip(x, y)) / n
    px, py = sum(x) / n, sum(y) / n
    pe, q = px * py + (1 - px) * (1 - py), (px + py) / 2
    kappa = (po - pe) / (1 - pe) if pe < 1 else float("nan")
    return po, kappa, (po - 2 * q * (1 - q)) / (1 - 2 * q * (1 - q))


def wilson(k, n):
    ci = binomtest(k, n).proportion_ci(method="wilson")
    return f"{k}/{n}={100 * k / n:.1f}% [{100 * ci.low:.1f},{100 * ci.high:.1f}]"


def paired(rows, scores, dim):
    """rows: key rows; returns complete (family, standard, no_step3) triples."""
    cell = {}
    for r in rows:
        if r["blind_id"] in scores:
            cell.setdefault((r["model"], r["instance_id"]), {})[r["prompt_condition"]] = int(scores[r["blind_id"]][dim])
    return [(k[1].split("_")[0], v["standard"], v["no_step3"]) for k, v in cell.items() if len(v) == 2]


def effect(t):
    b, c = sum(s > n for _, s, n in t), sum(s < n for _, s, n in t)
    fams = sorted({f for f, _, _ in t})
    m = np.array([[sum(s - n for g, s, n in t if g == f), sum(g == f for g, _, _ in t)] for f in fams], float)
    boot = m[np.random.default_rng(0).integers(0, len(fams), (5000, len(fams)))].sum(axis=1)
    lo, hi = np.percentile(100 * boot[:, 0] / boot[:, 1], [2.5, 97.5])
    p = binomtest(b, b + c).pvalue if b + c else 1.0
    return (f"std {wilson(sum(s for _, s, _ in t), len(t))} | no3 {wilson(sum(n for _, _, n in t), len(t))} | "
            f"lost {b} gained {c} p={p:.2g} | diff {100 * (b - c) / len(t):.1f}pp cluster[{lo:.1f},{hi:.1f}]")


def main():
    a, b = sheet("v2_ratings_original/v2_causal96_rater_A_annoated.csv"), sheet("v2_ratings_original/v2_causal96_rater_B_annotated.csv")
    raw = {r["run_id"]: r for r in load(OUT["causal96"])}
    key = [{**raw[k["run_id"]], "blind_id": i} for i, k in sheet("v2_causal96_KEY_do_not_open.csv").items()]
    info = {r["blind_id"]: r for r in key}
    for d in DIMS:
        x, y = [int(a[i][d]) for i in b], [int(b[i][d]) for i in b]
        po, kappa, ac1 = agreement(x, y)
        print(f"\n## {d}: agree {100 * po:.1f}% kappa {kappa:.2f} AC1 {ac1:.2f} | A1B0 {sum(p > q for p, q in zip(x, y))} A0B1 {sum(p < q for p, q in zip(x, y))}")
        dis = [i for i in b if a[i][d] != b[i][d]]
        print("  disagreements", Counter((info[i]["prompt_condition"], f"A{a[i][d]}B{b[i][d]}") for i in dis),
              Counter(info[i]["family_id"] for i in dis).most_common(8))
        for name, s in (("A all", a), ("A on B's items", {i: a[i] for i in b}), ("B", b)):
            print(" ", name)
            for m in CLIENTS:
                print(f"    {m[:8]:9}", effect(paired([r for r in key if r["model"] == m], s, d)))
    print("\n## dim3_strict, rater A, no_step3 by group")
    for g in ("domain", "difficulty_tier", "language"):
        print(" ", {str(v): "{}/{}".format(sum(int(a[r["blind_id"]]["dim3_strict"]) for r in s), len(s))
                    for v in sorted({r[g] for r in key}, key=str)
                    for s in [[r for r in key if r[g] == v and r["prompt_condition"] == "no_step3"]]})
    print("dim4=0 by family (A):", Counter(info[i]["family_id"] for i in a if a[i]["dim4_parsimony"] == "0"))
    print("lenient=0 but strict=1 (A):", [i for i in a if a[i]["dim3_lenient"] < a[i]["dim3_strict"]])


if __name__ == "__main__":
    main()
