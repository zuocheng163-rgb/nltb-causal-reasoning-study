#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
IRR stratified sampling — English-only annotation sample for inter-rater reliability.

Why stratified, not random: dim1/dim2 failures are rare (4.2% in the ZH main
sheet, all concentrated in Tier-4) and Cohen's-kappa-style agreement statistics
become unstable/paradoxical when a random sample happens to contain few or no
cases of the minority class. This script forces full inclusion of the rare,
high-signal stratum (Tier-4, all conditions) and pads with a proportionally
stratified random sample from Tiers 1-3 to reach the target sample size.

Output: two identical blank annotation sheets (same schema as
annotation_sheet_final.csv / annotation_toolkit.py's SHEET_COLS), one per
annotator, both restricted to language=en, ready for two people to
independently fill in blind. Feed the completed sheets straight into
`annotation_toolkit.py irr --sheets <A> <B>` to get Krippendorff's alpha.

IMPORTANT data-integrity notes (found while building this):
1. The benchmark JSON files on disk (nltb_v3.0_n3.json, nltb_v3.0.json) have
   been regenerated with new random parameter draws since some results were
   produced, while item IDs stayed the same. Looking up item_problem via the
   benchmark file's item registry (as annotation_toolkit.cmd_export does) can
   therefore return a DIFFERENT problem than the one actually shown to the
   model. The only authoritative source for "what was this run answering" is
   the `prompt` field frozen inside each results row — this script parses
   item_problem out of that field instead of trusting the benchmark file.
2. ~25% of rows in nltb_results_n3_scored.jsonl share a run_id with a second,
   DIFFERENT row (same hash, different prompt content). Verified root cause:
   distractor_familiar and distractor_alien variants of the same instance
   were assigned the same item_id in the benchmark generator, so every one
   of the 1,728 affected run_ids is exactly a familiar/alien pair with all
   other identifying fields (family, instance, tier, language, repeat)
   identical — confirmed with no exceptions across the full file. Each row
   is individually self-consistent (its own condition field matches its own
   prompt), so either one is a valid, uncorrupted item; the only real risk
   is the two coexisting under the same run_id in one sheet, which breaks
   tools that key by run_id (e.g. annotation_toolkit.py's `irr` command).
   This script resolves each pair by picking one uniformly at random
   (seeded, reproducible) rather than excluding both, so distractor-condition
   coverage isn't lost. This is a workaround, not a fix — the underlying
   item_id collision still exists in the benchmark generator's output and
   should be fixed at the source if the benchmark is regenerated again.
3. gold_causal_chain is still read from the benchmark file and may quote a
   stale worked numeric example for the same reason as (1) — the causal
   *structure* (which quantity is described as cause vs effect, which law
   applies) is invariant across parameter draws, but a specific number in the
   chain text may not match this item's actual parameters. The frozen,
   authoritative final answer (gold_targets) is appended alongside it so
   annotators have a numerically-correct anchor. irrelevant_vars is left
   blank for the same reason (it can quote a stale distractor value) — the
   actual distractor, if any, is visible directly in item_problem's text.

Usage:
    python irr_en_stratified_sample.py \
        --results nltb_results_n3_scored.jsonl \
        --benchmark nltb_v3.0_n3.json \
        --out irr_en_sample.csv \
        --target-n 80
"""
import argparse
import csv
import json
import os
import random
from collections import defaultdict

from annotation_toolkit import SHEET_COLS, DIMS, CFS_DIMS, EXTRA, load_results

PROBLEM_MARKER = {"en": "\n\nProblem: ", "zh": "\n\n题目: "}


def extract_problem_text(r):
    """Pull the actual problem statement out of the frozen `prompt` field —
    the only field guaranteed to match what the model actually saw."""
    marker = PROBLEM_MARKER[r["language"]]
    prompt = r["prompt"]
    idx = prompt.find(marker)
    if idx == -1:
        raise ValueError(f"{r['run_id']}: problem marker not found in frozen prompt")
    return prompt[idx + len(marker):].strip()


def format_gold_targets(r):
    return "; ".join(
        f"{t.get('key', 'answer')} = {t['value']:g} {t.get('unit', '')}".strip()
        + (f" ({t['direction']})" if t.get("direction") else "")
        for t in r.get("gold_targets", [])
    )


def load_concept_index(benchmark_path):
    """instance_id -> {concept, concept_zh, physics_skeleton}.

    Deliberately NOT gold_causal_chain / gold_causal_chain_zh: those embed a
    worked numeric example computed from THIS instance's parameter draw, and
    the benchmark file has been shown to drift from what a given historical
    run actually used (see module docstring, note 1) — showing a stale
    worked example is actively misleading, not just imprecise (confirmed by
    a real case: prose showing R=500Ω/C=5μF/V0=15V for an item whose actual
    problem was R=100Ω/C=20μF/V0=6V). concept and physics_skeleton are
    family-level and purely symbolic/qualitative — no drawn numbers — so
    they can't go stale the same way.
    """
    b = json.load(open(benchmark_path, encoding="utf-8"))
    idx = {}
    for inst in b["families"]:
        idx[inst["instance_id"]] = {
            "concept": inst.get("concept", ""),
            "concept_zh": inst.get("concept_zh", ""),
            "physics_skeleton": inst.get("physics_skeleton", ""),
        }
    return idx


def make_row(r, concept_index, annotator):
    lang = r["language"]
    c = concept_index.get(r["instance_id"], {})
    concept_text = c.get("concept_zh") if lang == "zh" else c.get("concept")
    skeleton = c.get("physics_skeleton")
    gold_line = format_gold_targets(r)
    structural = " | ".join(p for p in [concept_text, skeleton] if p)
    gold_causal_chain = (f"{structural}  [frozen gold answer: {gold_line}]" if structural
                          else f"[frozen gold answer: {gold_line}]")
    return {
        "annotator": annotator,
        "run_id": r["run_id"],
        "language": lang,
        "item_problem": extract_problem_text(r),
        "gold_causal_chain": gold_causal_chain,
        "irrelevant_vars": "",  # see module docstring note (3) — left blank, drift risk
        "model_response": r["cot_text"],
        **{d[0]: "" for d in DIMS},
        **{d[0]: "" for d in CFS_DIMS},
        **{k: "" for k in EXTRA},
    }


def stratified_fill(pool, target_n, key_fn, rng):
    """Proportionally stratified sample of `pool` sized to target_n, keyed by key_fn."""
    groups = defaultdict(list)
    for item in pool:
        groups[key_fn(item)].append(item)
    total = len(pool)
    if total == 0 or target_n <= 0:
        return []
    quotas = {k: len(v) / total * target_n for k, v in groups.items()}
    base = {k: int(q) for k, q in quotas.items()}
    remainder = target_n - sum(base.values())
    fracs = sorted(quotas.items(), key=lambda kv: -(kv[1] - int(kv[1])))
    for i in range(remainder):
        base[fracs[i % len(fracs)][0]] += 1
    sample = []
    for k, n in base.items():
        bucket = groups[k][:]
        rng.shuffle(bucket)
        sample.extend(bucket[:min(n, len(bucket))])
    return sample


def main():
    _here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description="Stratified EN sample for IRR")
    ap.add_argument("--results", default=os.path.join(_here, "nltb_results_n3_scored.jsonl"))
    ap.add_argument("--benchmark", default=os.path.join(_here, "nltb_v3.0_n3.json"))
    ap.add_argument("--out", default=os.path.join(_here, "irr_en_sample.csv"))
    ap.add_argument("--model", default="gpt-4o")
    ap.add_argument("--group", default="C")
    ap.add_argument("--repeat", type=int, default=0)
    ap.add_argument("--tier4-tier", type=int, default=4, help="difficulty_tier forced to full inclusion")
    ap.add_argument("--target-n", type=int, default=80, help="total sample size, including the forced tier")
    ap.add_argument("--seed", type=int, default=13)
    args = ap.parse_args()

    rows = load_results(args.results)
    concept_index = load_concept_index(args.benchmark)

    dedupe_rng = random.Random(args.seed)
    by_run_id = defaultdict(list)
    for r in rows:
        by_run_id[r["run_id"]].append(r)

    resolved = {}
    for rid, occs in by_run_id.items():
        if len(occs) == 1:
            resolved[rid] = occs[0]
            continue
        # Verified collision pattern (see script docstring, note 2): every
        # duplicated run_id in this file is exactly a distractor_familiar /
        # distractor_alien pair sharing one item_id, with all other
        # identifying fields identical. Resolve by picking one uniformly at
        # random (seeded, reproducible) rather than excluding both — either
        # choice is an equally valid, self-consistent row; the collision only
        # means the two can't coexist in one sheet under the same run_id.
        conds = sorted(o["condition"] for o in occs)
        if len(occs) != 2 or conds != ["distractor_alien", "distractor_familiar"]:
            raise ValueError(
                f"{rid}: unexpected duplicate pattern {conds} — "
                "does not match the verified familiar/alien collision; "
                "investigate before sampling from this run_id")
        resolved[rid] = dedupe_rng.choice(occs)

    pool = [
        r for r in resolved.values()
        if r.get("language") == "en"
        and r.get("repeat_index") == args.repeat
        and r.get("model") == args.model
        and r.get("prompt_group") == args.group
    ]

    forced = [r for r in pool if r["difficulty_tier"] == args.tier4_tier]
    remainder_pool = [r for r in pool if r["difficulty_tier"] != args.tier4_tier]
    pad_n = max(0, args.target_n - len(forced))

    rng = random.Random(args.seed)
    padded = stratified_fill(
        remainder_pool, pad_n,
        key_fn=lambda r: (r["difficulty_tier"], r["condition"]),
        rng=rng,
    )

    sample = forced + padded
    rng.shuffle(sample)  # de-correlate presentation order from tier/condition

    for label, annotator in [(args.out, "A"),
                              (os.path.splitext(args.out)[0] + "_double_B.csv", "B")]:
        with open(label, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=SHEET_COLS)
            w.writeheader()
            for r in sample:
                w.writerow(make_row(r, concept_index, annotator))

    from collections import Counter
    print(f"IRR EN stratified sample: {len(sample)} items "
          f"({len(forced)} forced Tier-{args.tier4_tier}, {len(padded)} stratified pad)")
    print("  tier dist:", dict(Counter(r["difficulty_tier"] for r in sample)))
    print("  condition dist:", dict(Counter(r["condition"] for r in sample)))
    print("  family dist:", dict(Counter(r["family_id"] for r in sample)))
    print(f"  -> {args.out}")
    print(f"  -> {os.path.splitext(args.out)[0] + '_double_B.csv'}")
    print("Both files are blank (annotator column differs) — assign one to each rater, "
          "fill blind, then run: python annotation_toolkit.py irr --sheets <A> <B>")


if __name__ == "__main__":
    main()
