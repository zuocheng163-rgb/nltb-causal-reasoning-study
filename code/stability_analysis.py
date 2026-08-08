"""
Repeat-to-repeat ACC stability analysis.

Uses all three repeat indices (0, 1, 2) in nltb_results_n3_scored.jsonl
to estimate scorer + model determinism at temperature=0.

Outputs:
  - Per-condition agreement rates (repeat0 vs repeat1, repeat0 vs repeat2)
  - Overall Fleiss' kappa across 3 repeats
  - Per-domain and per-tier stability breakdown
  - stability_report.txt

Usage:
    python3 stability_analysis.py --scored nltb_results_n3_scored.jsonl
"""

import argparse
import json
from collections import defaultdict
from pathlib import Path


def load_jsonl(path):
    return [json.loads(l) for l in open(path) if l.strip()]


def fleiss_kappa(ratings):
    """
    ratings: list of lists, each inner list has k rater scores (0 or 1).
    Returns Fleiss' kappa for binary outcomes across k=3 raters.
    """
    n = len(ratings)       # items
    k = len(ratings[0])    # raters
    if n == 0 or k < 2:
        return float("nan")

    # proportion agreeing for each item
    p_j = [0.0, 0.0]  # for categories 0 and 1
    P_i_list = []
    for row in ratings:
        n1 = sum(row)
        n0 = k - n1
        p_j[1] += n1
        p_j[0] += n0
        if k == 1:
            P_i_list.append(1.0)
        else:
            P_i = (n1*(n1-1) + n0*(n0-1)) / (k*(k-1))
            P_i_list.append(P_i)

    total = n * k
    p_j = [x / total for x in p_j]
    P_bar = sum(P_i_list) / n
    P_e = sum(pj**2 for pj in p_j)

    if P_e == 1.0:
        return 1.0
    return (P_bar - P_e) / (1 - P_e)


def agreement_rate(a, b):
    """Proportion of items where acc matches between two repeat lists."""
    if not a:
        return float("nan")
    return sum(x == y for x, y in zip(a, b)) / len(a)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--scored", default="nltb_results_n3_scored.jsonl")
    parser.add_argument("--out", default="stability_report.txt")
    args = parser.parse_args()

    rows = load_jsonl(args.scored)
    print(f"Loaded {len(rows)} rows")

    # Index by (family_id, instance_id, condition, language) -> {repeat: acc}
    idx = defaultdict(dict)
    for r in rows:
        key = (
            r.get("family_id", r.get("family", "")),
            r.get("instance_id", r.get("instance", "")),
            r.get("condition", ""),
            r.get("language", ""),
            r.get("difficulty_tier", r.get("tier", "")),
            r.get("domain", ""),
        )
        rep = r.get("repeat_index", r.get("repeat", 0))
        idx[key][rep] = int(r.get("acc", 0))

    # Keep only items that have all 3 repeats
    complete = {k: v for k, v in idx.items() if 0 in v and 1 in v and 2 in v}
    print(f"Items with all 3 repeats: {len(complete)}")

    if not complete:
        print("No items found with all 3 repeats — check field names.")
        return

    lines = ["=" * 60, "REPEAT-TO-REPEAT ACC STABILITY REPORT", "=" * 60, ""]

    def analyse_subset(items, label):
        keys = list(items.keys())
        r0 = [items[k][0] for k in keys]
        r1 = [items[k][1] for k in keys]
        r2 = [items[k][2] for k in keys]
        ratings = [[items[k][0], items[k][1], items[k][2]] for k in keys]

        a01 = agreement_rate(r0, r1)
        a02 = agreement_rate(r0, r2)
        a12 = agreement_rate(r1, r2)
        kappa = fleiss_kappa(ratings)

        always_same = sum(1 for k in keys if len(set(items[k].values())) == 1)
        pct_stable = always_same / len(keys) if keys else 0

        return [
            f"  {label}  (n={len(keys)})",
            f"    Agree(r0,r1)={a01:.3f}  Agree(r0,r2)={a02:.3f}  Agree(r1,r2)={a12:.3f}",
            f"    Fleiss kappa (3 raters): {kappa:.3f}",
            f"    Always same across all 3 repeats: {always_same}/{len(keys)} = {pct_stable:.1%}",
        ]

    lines += analyse_subset(complete, "OVERALL")
    lines.append("")

    # By condition
    lines.append("--- By condition ---")
    for cond in ["standard", "isomorphic", "distractor_familiar", "distractor_alien"]:
        subset = {k: v for k, v in complete.items() if k[2] == cond}
        if subset:
            lines += analyse_subset(subset, cond)
    lines.append("")

    # By domain
    lines.append("--- By domain ---")
    domains = sorted(set(k[5] for k in complete))
    for dom in domains:
        subset = {k: v for k, v in complete.items() if k[5] == dom}
        if subset:
            lines += analyse_subset(subset, dom)
    lines.append("")

    # By tier
    lines.append("--- By difficulty tier ---")
    tiers = sorted(set(str(k[4]) for k in complete))
    for tier in tiers:
        subset = {k: v for k, v in complete.items() if str(k[4]) == tier}
        if subset:
            lines += analyse_subset(subset, f"Tier {tier}")
    lines.append("")

    # Instability details: items that flipped between repeats
    flips = [(k, v) for k, v in complete.items() if len(set(v.values())) > 1]
    lines.append(f"--- Unstable items (acc changed across repeats): {len(flips)} of {len(complete)} ---")
    by_cond = defaultdict(int)
    for k, v in flips:
        by_cond[k[2]] += 1
    for cond, n in sorted(by_cond.items()):
        total_cond = sum(1 for k in complete if k[2] == cond)
        lines.append(f"  {cond}: {n}/{total_cond} items unstable ({n/total_cond:.1%})")
    lines.append("")

    # Differential instability: is iso more unstable than std?
    std_flips = sum(1 for k, v in complete.items() if k[2]=="standard" and len(set(v.values()))>1)
    iso_flips = sum(1 for k, v in complete.items() if k[2]=="isomorphic" and len(set(v.values()))>1)
    std_total = sum(1 for k in complete if k[2]=="standard")
    iso_total = sum(1 for k in complete if k[2]=="isomorphic")

    if std_total and iso_total:
        try:
            from scipy.stats import fisher_exact
            OR, p = fisher_exact(
                [[std_flips, std_total - std_flips],
                 [iso_flips, iso_total - iso_flips]]
            )
            lines.append(f"Differential instability (std vs iso) Fisher exact:")
            lines.append(f"  std unstable: {std_flips}/{std_total}  iso unstable: {iso_flips}/{iso_total}")
            lines.append(f"  OR={OR:.3f}  p={p:.4f}")
            if p < 0.05:
                lines.append("  *** SIGNIFICANT — iso items are systematically less stable ***")
            else:
                lines.append("  Not significant — no differential instability detected")
        except ImportError:
            lines.append("(install scipy for differential instability Fisher test)")

    lines.append("")
    lines.append("=" * 60)

    report = "\n".join(lines)
    print(report)
    Path(args.out).write_text(report + "\n")
    print(f"\nReport saved to {args.out}")


if __name__ == "__main__":
    main()
