"""
Condition-stratified blind scorer validation.

Usage:
    python scorer_validation.py \
        --scored nltb_results_n3_scored.jsonl \
        --n 60 \
        --seed 42 \
        --out scorer_validation_sample.csv

Outputs:
  1. scorer_validation_sample.csv  — rows to hand to a human annotator
                                     (gold_acc hidden, model_response visible)
  2. scorer_validation_report.txt  — FP/FN rates per condition + Fisher's test
                                     (run after filling in human_acc column)

Two-phase workflow
------------------
Phase 1 (before annotation):  run with --phase sample
  → writes scorer_validation_sample.csv (n_std + n_iso rows, ACC column hidden)

Phase 2 (after annotation):   run with --phase report --annotated <filled_csv>
  → reads human_acc column, computes FP/FN, Fisher's exact on std vs iso error rates
"""

import argparse
import csv
import json
import random
import sys
from pathlib import Path
from typing import Optional

try:
    from scipy import stats as scipy_stats
    HAS_SCIPY = True
except ImportError:
    HAS_SCIPY = False


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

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


def stratified_sample(rows: list[dict], n_per_condition: int, seed: int) -> list[dict]:
    """Return n_per_condition rows from 'standard' and n_per_condition from 'isomorphic'."""
    rng = random.Random(seed)

    std_rows = [r for r in rows if _get(r, "condition") == "standard"]
    iso_rows = [r for r in rows if _get(r, "condition") == "isomorphic"]

    if len(std_rows) < n_per_condition:
        print(f"Warning: only {len(std_rows)} standard rows available, using all.")
        n_std = len(std_rows)
    else:
        n_std = n_per_condition

    if len(iso_rows) < n_per_condition:
        print(f"Warning: only {len(iso_rows)} isomorphic rows available, using all.")
        n_iso = len(iso_rows)
    else:
        n_iso = n_per_condition

    sample = rng.sample(std_rows, n_std) + rng.sample(iso_rows, n_iso)
    rng.shuffle(sample)
    return sample


def write_sample_csv(sample: list[dict], out_path: str) -> None:
    """Write the blind annotation sheet — scorer_acc included but labelled; human_acc blank."""
    fieldnames = [
        "row_id", "condition", "domain", "family", "tier",
        "language", "instance", "repeat",
        "model_response",          # what the model said
        "scorer_acc",              # what the scorer decided (0 or 1)
        "human_acc",               # BLANK — annotator fills this in (0 or 1)
        "notes",                   # BLANK — annotator notes
        # hidden from annotator but kept for report phase:
        "gold_value", "gold_unit",
    ]

    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        for r in sample:
            targets = _get(r, "gold_targets") or []
            if not isinstance(targets, list):
                targets = []
            gold_str = "; ".join(
                f"{t.get('key', '')}={t.get('value', '')} {t.get('unit', '')}".strip()
                for t in targets
            )

            writer.writerow({
                "row_id":         _get(r, "run_id"),
                "condition":      _get(r, "condition"),
                "domain":         _get(r, "domain"),
                "family":         _get(r, "family_id", "family"),
                "tier":           _get(r, "difficulty_tier", "tier"),
                "language":       _get(r, "language"),
                "instance":       _get(r, "instance_id", "instance"),
                "repeat":         _get(r, "repeat_index", "repeat"),
                "model_response": _get(r, "raw_response", "model_response"),
                "scorer_acc":     _get(r, "acc"),
                "human_acc":      "",
                "notes":          "",
                "gold_value":     gold_str,
                "gold_unit":      "",
            })
    print(f"Wrote {len(sample)} rows to {out_path}")
    print("Instructions: fill in 'human_acc' (0 or 1) for each row WITHOUT looking at scorer_acc.")
    print("Then run: python scorer_validation.py --phase report --annotated", out_path)


# ---------------------------------------------------------------------------
# Report phase
# ---------------------------------------------------------------------------

def compute_rates(rows: list[dict]) -> dict:
    """
    Returns dict with keys: n, TP, FP, FN, TN, precision, recall, fp_rate, fn_rate.
    FP = scorer says 1, human says 0
    FN = scorer says 0, human says 1
    """
    n = TP = FP = FN = TN = 0
    for r in rows:
        s = int(r["scorer_acc"])
        h = int(r["human_acc"])
        n += 1
        if s == 1 and h == 1:
            TP += 1
        elif s == 1 and h == 0:
            FP += 1
        elif s == 0 and h == 1:
            FN += 1
        else:
            TN += 1
    return dict(n=n, TP=TP, FP=FP, FN=FN, TN=TN,
                fp_rate=FP / max(FP + TN, 1),
                fn_rate=FN / max(FN + TP, 1),
                error_rate=(FP + FN) / max(n, 1))


def fisher_2x2(a, b, c, d) -> tuple[float, float]:
    """
    2×2 table:
          error  correct
    std:    a       b
    iso:    c       d
    Returns (odds_ratio, p_value).
    """
    if not HAS_SCIPY:
        return float("nan"), float("nan")
    result = scipy_stats.fisher_exact([[a, b], [c, d]])
    return result.statistic, result.pvalue


def write_report(annotated_path: str) -> None:
    rows = []
    with open(annotated_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get("human_acc", "").strip() == "":
                continue  # skip unannotated rows
            rows.append(row)

    if not rows:
        print("No annotated rows found — make sure 'human_acc' column is filled.")
        sys.exit(1)

    std_rows = [r for r in rows if r.get("condition") == "standard"]
    iso_rows = [r for r in rows if r.get("condition") == "isomorphic"]

    std_rates = compute_rates(std_rows)
    iso_rates = compute_rates(iso_rows)
    all_rates  = compute_rates(rows)

    # Fisher's exact: does error_rate differ between std and iso?
    std_errors  = std_rates["FP"] + std_rates["FN"]
    std_correct = std_rates["n"] - std_errors
    iso_errors  = iso_rates["FP"] + iso_rates["FN"]
    iso_correct = iso_rates["n"] - iso_errors
    or_val, p_fisher = fisher_2x2(std_errors, std_correct, iso_errors, iso_correct)

    lines = [
        "=" * 60,
        "SCORER BLIND VALIDATION REPORT",
        "=" * 60,
        "",
        f"Total annotated rows: {all_rates['n']}  "
        f"(std={std_rates['n']}, iso={iso_rates['n']})",
        "",
        "--- Overall ---",
        f"  FP rate (scorer=1, human=0): {all_rates['fp_rate']:.3f}",
        f"  FN rate (scorer=0, human=1): {all_rates['fn_rate']:.3f}",
        f"  Error rate:                  {all_rates['error_rate']:.3f}",
        "",
        "--- By condition ---",
        f"  Standard  — FP={std_rates['fp_rate']:.3f}  FN={std_rates['fn_rate']:.3f}  "
        f"err={std_rates['error_rate']:.3f}  (n={std_rates['n']})",
        f"  Isomorphic — FP={iso_rates['fp_rate']:.3f}  FN={iso_rates['fn_rate']:.3f}  "
        f"err={iso_rates['error_rate']:.3f}  (n={iso_rates['n']})",
        "",
        "--- Differential misclassification test ---",
        f"  2x2 Fisher exact (error vs correct, std vs iso):",
        f"  Odds ratio = {or_val:.3f},  p = {p_fisher:.4f}" if HAS_SCIPY else
        "  scipy not installed — install scipy to get Fisher p-value",
        "",
        "  Interpretation:",
    ]

    if HAS_SCIPY:
        if p_fisher < 0.05:
            lines.append(
                "  *** DIFFERENTIAL MISCLASSIFICATION DETECTED (p < 0.05) ***\n"
                "  The scorer makes significantly more errors on one condition.\n"
                "  H1 effect estimates are biased; do not proceed with Claude run\n"
                "  until the scorer is fixed and re-validated."
            )
        else:
            lines.append(
                "  No significant differential misclassification (p >= 0.05).\n"
                "  Error rates appear similar across conditions."
            )
    else:
        lines.append("  Install scipy to get differential misclassification test.")

    lines += [
        "",
        "--- Confusion matrices ---",
        f"  Standard:   TP={std_rates['TP']}  FP={std_rates['FP']}  "
        f"FN={std_rates['FN']}  TN={std_rates['TN']}",
        f"  Isomorphic: TP={iso_rates['TP']}  FP={iso_rates['FP']}  "
        f"FN={iso_rates['FN']}  TN={iso_rates['TN']}",
        "=" * 60,
    ]

    report_text = "\n".join(lines)
    print(report_text)

    report_path = annotated_path.replace(".csv", "_report.txt")
    with open(report_path, "w") as f:
        f.write(report_text + "\n")
    print(f"\nReport saved to {report_path}")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(description="Condition-stratified scorer blind validation.")
    parser.add_argument("--phase", choices=["sample", "report"], default="sample")
    parser.add_argument("--scored",    help="Path to scored JSONL (phase=sample)")
    parser.add_argument("--n",         type=int, default=60,
                        help="Rows to sample per condition (default 60)")
    parser.add_argument("--seed",      type=int, default=42)
    parser.add_argument("--out",       default="scorer_validation_sample.csv",
                        help="Output CSV path (phase=sample)")
    parser.add_argument("--annotated", help="Filled CSV path (phase=report)")
    args = parser.parse_args()

    if args.phase == "sample":
        if not args.scored:
            parser.error("--scored is required for phase=sample")
        rows = load_jsonl(args.scored)
        print(f"Loaded {len(rows)} rows from {args.scored}")
        sample = stratified_sample(rows, args.n, args.seed)
        write_sample_csv(sample, args.out)

    elif args.phase == "report":
        if not args.annotated:
            parser.error("--annotated is required for phase=report")
        write_report(args.annotated)


if __name__ == "__main__":
    main()
