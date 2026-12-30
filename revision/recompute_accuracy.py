#!/usr/bin/env python3
"""
Re-score all three models with the corrected scorer and one completeness rule.

Input files are read only. Writes v2_accuracy_changes.csv (every changed score) and
v2_accuracy_summary.json, and prints the summary.

Rule for all models: a response without a FINAL ANSWER line scores 0. The scorer's fallback
would otherwise match numbers copied from the question.

Items: the corrected benchmark. For Claude and DeepSeek the 144 responses of the six Defect 3
families come from the re-run on the corrected wording; GPT-4o ran on the corrected items directly.
"""
import csv
import json
import math
import re

import numpy as np
from scipy.stats import binomtest, norm

from collect_v2 import CLAUDE, CORPORA, DEEPSEEK, GPT, OUT, load
from run_experiment import score

CONDITIONS = ("standard", "isomorphic", "distractor_familiar", "distractor_alien")
ANSWER_LINE = re.compile(r"(?m)^[\s*#>`_$]*FINAL\s*ANSWER", re.I)
MARGIN = 0.05


def rescore(row):
    if not ANSWER_LINE.search(row["raw_response"] or ""):
        return 0, "no final answer line"
    s = score(row["raw_response"], row["gold_targets"])
    return s["acc"], "scorer fix"


def key(r):
    return r["instance_id"], r["condition"], r["language"]


def corpora():
    """name -> (rows as collected, rows on the corrected items)"""
    gpt = load(OUT["gpt4o768"])
    out = {GPT: (gpt, gpt)}
    for model in (CLAUDE, DEEPSEEK):
        main, rerun = ([r for r in load(p) if r["model"] == model] for p in CORPORA[model])
        rows = {key(r): r for r in main}
        rows.update({key(r): r for r in rerun})
        out[model] = (main, list(rows.values()))
    return out


def wilson(k, n):
    ci = binomtest(k, n).proportion_ci(method="wilson")
    return {"k": k, "n": n, "pct": round(100 * k / n, 1), "ci95": [round(100 * float(ci.low), 1), round(100 * float(ci.high), 1)]}


def cluster_ci(rows, acc, value, weight, level=95):
    """Family-cluster bootstrap for sum(value) / sum(weight), in percent."""
    fams = sorted({r["family_id"] for r in rows})
    sums = np.array([[sum(value(r) * acc[id(r)] for r in rows if r["family_id"] == f),
                      sum(weight(r) for r in rows if r["family_id"] == f)] for f in fams], float)
    t = sums[np.random.default_rng(0).integers(0, len(fams), (5000, len(fams)))].sum(axis=1)
    return [round(float(x), 1) for x in np.percentile(100 * t[:, 0] / t[:, 1], [(100 - level) / 2, (100 + level) / 2])]


def h1(rows, acc):
    by = {c: {(r["instance_id"], r["language"]): acc[id(r)] for r in rows if r["condition"] == c} for c in CONDITIONS[:2]}
    std, iso = by["standard"], by["isomorphic"]
    b, c, n = sum(std[k] > iso[k] for k in std), sum(std[k] < iso[k] for k in std), len(std)
    d, se = (b - c) / n, math.sqrt(b + c - (b - c) ** 2 / n) / n
    pair = [r for r in rows if r["condition"] in CONDITIONS[:2]]
    return {"standard": sum(std.values()), "isomorphic": sum(iso.values()), "n": n, "b": b, "c": c,
            "mcnemar_p": round(float(binomtest(b, b + c).pvalue), 4) if b + c else 1.0,
            "diff_pp": round(100 * d, 2), "ci95": [round(100 * (d + s * 1.96 * se), 2) for s in (-1, 1)],
            "tost_p": float(f"{max(norm.sf((MARGIN - d) / se), norm.sf((d + MARGIN) / se)):.2g}") if se else 0.0,
            "cluster_ci95": cluster_ci(pair, acc, lambda r: 1 if r["condition"] == "standard" else -1, lambda r: 0.5)}


def summarize(rows, acc):
    def part(test):
        s = [r for r in rows if test(r)]
        return wilson(sum(acc[id(r)] for r in s), len(s))
    return {"overall": part(lambda r: True), "overall_cluster_ci95": cluster_ci(rows, acc, lambda r: 1, lambda r: 1),
            "without_D2R5": part(lambda r: r["family_id"] != "D2R5"),
            **{c: part(lambda r: r["condition"] == c) for c in CONDITIONS},
            **{f"tier{t}": part(lambda r: r["difficulty_tier"] == t) for t in range(1, 5)},
            **{lang: part(lambda r: r["language"] == lang) for lang in ("en", "zh")},
            "H1": h1(rows, acc), "H1_without_D2R5": h1([r for r in rows if r["family_id"] != "D2R5"], acc)}


def main():
    changes, summary = [], {}
    for model, (collected, corrected) in corpora().items():
        acc = {}
        for r in {id(r): r for r in collected + corrected}.values():
            acc[id(r)], why = rescore(r)
            if acc[id(r)] != r["acc"]:
                changes.append({"model": model, "item_id": r["item_id"], "language": r["language"], "old_acc": r["acc"],
                                "new_acc": acc[id(r)], "reason": why, "response_end": r["raw_response"][-300:]})
        assert len(corrected) == 768 and len({key(r) for r in corrected}) == 768
        summary[model] = {"stored_as_collected": sum(r["acc"] for r in collected),
                          "as_collected": summarize(collected, acc), "corrected_items": summarize(corrected, acc),
                          "remaining_errors": sorted(f"{r['item_id']} {r['language']}" for r in corrected if not acc[id(r)])}
    with open("v2_accuracy_changes.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, list(changes[0]))
        w.writeheader()
        w.writerows(changes)
    with open("v2_accuracy_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    for c in changes:
        print(c["model"], c["item_id"], c["language"], c["old_acc"], "->", c["new_acc"], c["reason"])
    for model, s in summary.items():
        print(f"\n{model}  stored {s['stored_as_collected']}")
        for version in ("as_collected", "corrected_items"):
            print(" ", version)
            for name, v in s[version].items():
                print("   ", name, v if "k" not in v else f"{v['k']}/{v['n']} = {v['pct']}% {v['ci95']}")
        print("  errors", s["remaining_errors"])


if __name__ == "__main__":
    main()
