"""
Tier-4 discordant-pair family/domain breakdown.

Reads the comparable-subset JSONL and prints every Tier-4 discordant pair
(std != iso for the same family × language × instance triplet) with its
family, domain, pre-fix and post-fix acc, and whether it is in D2.

Usage:
    python tier4_breakdown.py \
        --scored nltb_gpt4o_comparable_subset.jsonl

Outputs a table to stdout and writes tier4_discordants.csv.
"""

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path


def load_jsonl(path: str) -> list[dict]:
    rows = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def _get(row: dict, *keys, default=""):
    for k in keys:
        if k in row:
            return row[k]
    return default


def build_pair_key(row: dict) -> tuple:
    """Key that uniquely identifies a (family, language, instance, repeat) cell."""
    return (
        _get(row, "family_id", "family"),
        _get(row, "language"),
        _get(row, "instance_id", "instance"),
        _get(row, "repeat_index", "repeat"),
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scored", default="nltb_gpt4o_comparable_subset.jsonl")
    args = parser.parse_args()

    rows = load_jsonl(args.scored)
    print(f"Loaded {len(rows)} rows from {args.scored}")

    # Keep only Tier-4 rows, Group A only (H1 McNemar uses Group A)
    tier4 = [r for r in rows
             if str(_get(r, "difficulty_tier", "tier")) == "4"
             and _get(r, "prompt_group") == "A"]
    print(f"Tier-4 rows: {len(tier4)}")

    # Group by pair key, split by condition
    by_key: dict[tuple, dict] = defaultdict(dict)
    for r in tier4:
        key = build_pair_key(r)
        cond = r.get("condition", "")
        by_key[key][cond] = r

    # Find pairs that have both std and iso
    pairs = {k: v for k, v in by_key.items() if "standard" in v and "isomorphic" in v}
    print(f"Tier-4 paired cells (std + iso): {len(pairs)}")

    discordant = []
    concordant = []

    for key, conds in sorted(pairs.items()):
        std_acc = int(conds["standard"].get("acc", 0))
        iso_acc = int(conds["isomorphic"].get("acc", 0))
        row_std = conds["standard"]

        record = {
            "family":   _get(row_std, "family_id", "family"),
            "domain":   _get(row_std, "domain"),
            "tier":     _get(row_std, "difficulty_tier", "tier"),
            "language": key[1],
            "instance": key[2],
            "repeat":   key[3],
            "std_acc":  std_acc,
            "iso_acc":  iso_acc,
            "type":     "b (std>iso)" if std_acc > iso_acc else
                        "c (iso>std)" if iso_acc > std_acc else
                        "concordant",
            "in_D2":    "YES" if _get(row_std, "domain").startswith("D2") else "",
            "std_response_snippet": str(_get(row_std, "raw_response", "model_response"))[:80],
            "iso_response_snippet": str(_get(conds["isomorphic"], "raw_response", "model_response"))[:80],
        }

        if std_acc != iso_acc:
            discordant.append(record)
        else:
            concordant.append(record)

    # Print summary
    b_pairs = [r for r in discordant if "b" in r["type"]]
    c_pairs = [r for r in discordant if "c" in r["type"]]

    print(f"\nTier-4 discordant pairs: {len(discordant)}  "
          f"(b={len(b_pairs)}, c={len(c_pairs)})")
    print(f"Tier-4 concordant pairs: {len(concordant)}")
    print()

    # Per-family discordant count
    family_counts: dict[str, dict] = defaultdict(lambda: {"b": 0, "c": 0, "conc": 0, "domain": ""})
    for r in discordant:
        t = "b" if "b" in r["type"] else "c"
        family_counts[r["family"]][t] += 1
        family_counts[r["family"]]["domain"] = r["domain"]
    for r in concordant:
        family_counts[r["family"]]["conc"] += 1
        if r["family"] not in family_counts or not family_counts[r["family"]]["domain"]:
            family_counts[r["family"]]["domain"] = r["domain"]

    print("=" * 70)
    print(f"{'Family':<12} {'Domain':<20} {'b':>4} {'c':>4} {'conc':>6}  {'D2 flag'}")
    print("-" * 70)
    for fam in sorted(family_counts):
        fc = family_counts[fam]
        d2_flag = "*** D2" if fc["domain"].startswith("D2") else ""
        print(f"{fam:<12} {fc['domain']:<20} {fc['b']:>4} {fc['c']:>4} {fc['conc']:>6}  {d2_flag}")
    print("=" * 70)

    print("\nDetailed discordant pair list:")
    print("-" * 70)
    for r in discordant:
        print(f"  [{r['type']}]  {r['family']}  {r['domain']}  "
              f"lang={r['language']}  inst={r['instance']}  "
              f"std_acc={r['std_acc']} iso_acc={r['iso_acc']}"
              + (f"  *** D2" if r["in_D2"] else ""))
        print(f"    std: {r['std_response_snippet']}")
        print(f"    iso: {r['iso_response_snippet']}")
    print()

    # Write CSV
    out_path = "tier4_discordants.csv"
    fieldnames = ["family", "domain", "tier", "language", "instance", "repeat",
                  "std_acc", "iso_acc", "type", "in_D2",
                  "std_response_snippet", "iso_response_snippet"]
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(discordant + concordant)
    print(f"Wrote {len(discordant + concordant)} rows to {out_path}")

    # D2 concentration warning
    d2_b = sum(1 for r in b_pairs if r["in_D2"])
    if d2_b > 0:
        print(f"\n⚠  WARNING: {d2_b} of {len(b_pairs)} b-type discordants are in D2 domain.")
        print("   D2 already has two known problematic families (D2R5, D2R8).")
        print("   Investigate whether these pairs are residual artefacts before")
        print("   treating the Tier-4 signal as domain-general.")

    if len(discordant) > 0:
        n_families_with_disc = len({r["family"] for r in discordant})
        print(f"\n   Discordant pairs span {n_families_with_disc} distinct "
              f"{'family' if n_families_with_disc == 1 else 'families'}.")
        if n_families_with_disc == 1:
            print("   *** All discordants come from a single family — "
                  "signal is not domain-general. ***")


if __name__ == "__main__":
    main()
