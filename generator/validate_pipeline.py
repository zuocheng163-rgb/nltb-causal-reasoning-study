#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Automated pipeline consistency checks.

Why this exists: three separate data/report desync bugs were found in this
study, each only by manual audit (documented in report_nltb_v3.md Appendix A
and C): an item-id collision, an fpf column that silently drifted out of sync
with its own dim1-5 inputs, and a dim3 summary-table cell that was never
recomputed after a downstream annotation correction. Each of these is a
mechanical invariant that a script can check in seconds. This file exists so
the next version of this benchmark (or the next annotation round) fails loudly
at generation/annotation time instead of silently at report-writing time.

Usage:
    python3 validate_pipeline.py                          # runs all checks
    python3 validate_pipeline.py --sheet FILE.csv          # also check one annotation sheet

Exit code is 0 if every check passes, 1 otherwise. Intended to be run after
any change to generate_benchmark.py or any annotation sheet, and wired into
CI if/when this project gets one.
"""
import argparse
import csv
import os
import sys

FAILURES = []


def check(condition, message):
    if not condition:
        FAILURES.append(message)
        print(f"FAIL: {message}")
    else:
        print(f"ok:   {message}")


def check_benchmark_item_id_uniqueness():
    """Item-id collision check (Appendix C bug #1).

    distractor_familiar/distractor_alien variants of the same instance once
    shared an id because both truncated to the same 2-char suffix. This
    generates the full benchmark and asserts every item id is unique.
    """
    from generate_benchmark import build_benchmark, FAMILY_REGISTRY

    domains = sorted({f["domain"] for f in FAMILY_REGISTRY})
    bench = build_benchmark(domains, n_instances=3, seed=13)

    all_ids = []
    for fam in bench["families"]:
        for variant in fam["variants"].values():
            all_ids.append(variant["id"])

    check(len(all_ids) == len(set(all_ids)),
          f"benchmark item ids unique across {len(all_ids)} generated items "
          f"({len(all_ids) - len(set(all_ids))} duplicate(s) if this fails)")

    audit = bench["design"]["distractor_collision_audit"]
    check(audit == "PASS", f"build_benchmark's own distractor_collision_audit reports PASS (got: {audit})")


def check_annotation_sheet_fpf(path):
    """fpf-vs-dims consistency check (Appendix A bug #2).

    The fpf column must equal the logical AND of dim1-5. Found stored as `0`
    for all 192 rows in annotation_sheet_final.csv despite the report
    describing a corrected recomputation — the recomputation had never been
    written back to the file.
    """
    if not os.path.exists(path):
        check(False, f"{path}: file not found, skipping fpf check")
        return
    with open(path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    dim_cols = ["dim1_object", "dim2_causalvars", "dim3_direction", "dim4_deconfound", "dim5_chain"]
    if not rows or not all(c in rows[0] for c in dim_cols + ["fpf"]):
        check(False, f"{path}: missing expected dim/fpf columns, skipping")
        return
    mismatches = []
    for r in rows:
        # rows with blank dims (unannotated) are skipped, not failed
        if any(r[c] == "" for c in dim_cols) or r["fpf"] == "":
            continue
        computed = 1 if all(r[c] == "1" for c in dim_cols) else 0
        if int(r["fpf"]) != computed:
            mismatches.append(r["run_id"])
    check(len(mismatches) == 0,
          f"{path}: fpf == AND(dim1..dim5) for all {len(rows)} annotated rows "
          f"({len(mismatches)} mismatch(es) if this fails)")


def check_dim4_tau_exception(path):
    """Spot-check the Appendix C tau-necessity exception (bug #3: D3RL8).

    Any item whose problem text has the explicit "(a) find tau, (b) find X at
    t=2tau" two-part structure should score dim4=1, not 0 -- this is not a
    general claim (dim4=0 is still correct for the general tau-recomputation
    pattern), just a check that the two structurally-identical families
    (D3RC8, D3RL8) that use this exact template are NOT scored inconsistently
    with each other.
    """
    import json
    import re

    results_path = os.path.join(os.path.dirname(os.path.abspath(path)), "nltb_results_n3_scored.jsonl")
    if not os.path.exists(results_path) or not os.path.exists(path):
        check(False, "D3RC8/D3RL8 tau-exception check: source files not found, skipping")
        return
    meta = {}
    with open(results_path, encoding="utf-8") as f:
        for line in f:
            d = json.loads(line)
            meta[d["run_id"]] = d
    with open(path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    by_family = {"D3RC8": [], "D3RL8": []}
    for r in rows:
        m = meta.get(r["run_id"])
        if m and m["family_id"] in by_family and r["dim4_deconfound"] != "":
            has_two_part = bool(re.search(r"\(a\).{0,80}τ", r["item_problem"]))
            if has_two_part:
                by_family[m["family_id"]].append(r["dim4_deconfound"])

    for fam, scores in by_family.items():
        check(all(s == "1" for s in scores),
              f"{fam}: all {len(scores)} two-part '(a) find tau' items score dim4=1 "
              f"(scores seen: {scores})")


# Physics-critical qualifier phrases that, if present in a family's clean
# (standard/isomorphic) conditions, must also appear in its noisy
# (distractor_familiar/distractor_alien) conditions in the SAME language.
# Found via: D1F5's ZH distractor variants silently dropped "两人都在无摩擦..."
# while the EN distractor variants (and both languages' clean conditions)
# kept the equivalent "frictionless" clause -- a real cross-lingual content
# bug, not just a translation-wording difference, that made the ZH and EN
# versions of the same item physically ambiguous in different ways.
_QUALIFIER_PATTERNS = [
    (r"frictionless", r"无摩擦"),
]


def check_qualifier_dropped_in_distractor_conditions():
    """Generation-time check for the D1F5 class of bug: a clean-condition
    physics qualifier silently missing from the distractor conditions of the
    same family/language.

    Runs across all 32 families and all 3 instances (not just instance 1) --
    the qualifier clause is static per family/condition/language (it doesn't
    depend on the drawn numbers), so checking instance 1 alone was already
    representative, but checking all 3 is cheap and removes that assumption.
    """
    import re
    from generate_benchmark import FAMILY_REGISTRY, build_instance
    import random as _random

    rng = _random.Random(13)
    dropped = []
    for fam in FAMILY_REGISTRY:
        for idx in range(1, 4):
            inst = build_instance(fam, rng, idx)
            v = inst["variants"]
            for en_pat, zh_pat in _QUALIFIER_PATTERNS:
                for lang, pat, clean_conds, noisy_conds in [
                    ("en", en_pat, ["standard", "isomorphic"], ["distractor_familiar", "distractor_alien"]),
                    ("zh", zh_pat, ["standard", "isomorphic"], ["distractor_familiar", "distractor_alien"]),
                ]:
                    clean_has = any(re.search(pat, v[c][lang], re.IGNORECASE) for c in clean_conds if c in v)
                    if not clean_has:
                        continue
                    for nc in noisy_conds:
                        if nc in v and not re.search(pat, v[nc][lang], re.IGNORECASE):
                            dropped.append((fam["family_id"], idx, lang, nc, pat))

    check(len(dropped) == 0,
          f"no clean-condition qualifier phrase ({[p for _, p in _QUALIFIER_PATTERNS]}) "
          f"silently dropped in any family's distractor conditions, across all 32 families "
          f"x 3 instances ({len(dropped)} instance(s) if this fails: {dropped})")


# The RC-family "charging" families (D3RC4/D3RC6/D3RC8) once had their
# isomorphic condition silently drop "uncharged" (retaining only "at t = 0")
# and their distractor conditions drop the connection-time framing entirely,
# leaving the scenario genuinely ambiguous with the benchmark's own, unrelated
# D3RC5/D3RL5 discharging family. Confirmed (report_nltb_v3.md Sec 4.16) to
# drive 68% of DeepSeek's and both of Claude's RC-family non-standard-condition
# accuracy failures, via direct inspection of raw model responses committing
# to the wrong (discharging) formula. Fixed at the source; this is the
# regression guard. The RL analogue (D3RL4/D3RL6/D3RL8) has the identical
# textual gap but produced zero confirmed model confusion in the same audit --
# checked here anyway for consistency, since the ambiguity is real even where
# it happened not to fool the models tested.
_CHARGE_DISCHARGE_RC_FAMILIES = ["D3RC4", "D3RC6", "D3RC8"]
_CHARGE_DISCHARGE_RL_FAMILIES = ["D3RL4", "D3RL6", "D3RL8"]
_ALL_CONDITIONS = ["standard", "isomorphic", "distractor_familiar", "distractor_alien"]


def check_charge_discharge_disambiguation():
    """Generation-time check for the D3RC4/D3RC6/D3RC8 (Sec 4.16) class of
    bug: every condition of every "charging" RC/RL family must retain an
    explicit initial-state/connection-time disambiguator, not just the
    standard condition.

    RC families must say "uncharged"/"未充电" in every condition (this is
    what was missing). RL families must retain an explicit "t = 0" reference
    time in every condition -- RL's standard condition never says "zero
    initial current" outright, so "t = 0" (a switch/connection event) is the
    weaker but real cue that was silently dropped from distractor conditions.
    """
    import re
    from generate_benchmark import FAMILY_REGISTRY, build_instance
    import random as _random

    fam_by_id = {f["family_id"]: f for f in FAMILY_REGISTRY}
    rng = _random.Random(13)
    missing = []

    for fid in _CHARGE_DISCHARGE_RC_FAMILIES:
        fam = fam_by_id.get(fid)
        if fam is None:
            continue
        for idx in range(1, 4):
            inst = build_instance(fam, rng, idx)
            v = inst["variants"]
            for cond in _ALL_CONDITIONS:
                if cond not in v:
                    continue
                if not re.search(r"uncharged", v[cond]["en"], re.IGNORECASE):
                    missing.append((fid, idx, "en", cond, "uncharged"))
                if not re.search(r"未充电", v[cond]["zh"]):
                    missing.append((fid, idx, "zh", cond, "未充电"))

    for fid in _CHARGE_DISCHARGE_RL_FAMILIES:
        fam = fam_by_id.get(fid)
        if fam is None:
            continue
        for idx in range(1, 4):
            inst = build_instance(fam, rng, idx)
            v = inst["variants"]
            for cond in _ALL_CONDITIONS:
                if cond not in v:
                    continue
                if not re.search(r"t\s*=\s*0", v[cond]["en"]):
                    missing.append((fid, idx, "en", cond, "t = 0"))
                if not re.search(r"t\s*=\s*0", v[cond]["zh"]):
                    missing.append((fid, idx, "zh", cond, "t = 0"))

    check(len(missing) == 0,
          f"every condition of D3RC4/D3RC6/D3RC8 retains an explicit 'uncharged' cue and "
          f"every condition of D3RL4/D3RL6/D3RL8 retains an explicit 't = 0' reference time, "
          f"across all 3 instances each ({len(missing)} instance(s) if this fails: {missing})")


# Families whose distractor pool is a physically-plausible, formula-adjacent
# decoy (friction coefficient, spring constant, motor power, cross-section,
# etc. -- see report_nltb_v3.md Sec 2.2) rather than the default
# dimensionally-obvious {temperature, years} pool. This is the *entire*
# population at risk of the qualifier-drop bug class above: a distractor
# that is dimensionally irrelevant on its face (a temperature, a duration in
# years) needs no supporting "frictionless"-style clause to be understood as
# irrelevant, so families on the default pool structurally cannot exhibit
# this bug. Verified by direct source review (not just running the regex
# check above) that every family below either (a) relies on the
# frictionless/无摩擦 clause and retains it in all conditions, or (b) needs no
# such clause because its decoy is irrelevant via an already-given competing
# quantity (D1F4, D2R4's bearing/static-friction decoys vs. an already-stated
# kinetic friction force). D1F5/D2R5/D2R6/D2R8 were found dropping the clause
# and are now fixed (report Appendix C); the rest were already clean.
_AUDITED_CUSTOM_POOL_FAMILIES = {
    "D1F4", "D1F5", "D1F6", "D1F7", "D1F8",
    "D2R4", "D2R5", "D2R6", "D2R7", "D2R8",
}


def check_custom_distractor_pool_coverage():
    """Every family using a non-default (physically-plausible) distractor
    pool must be in the audited set above. This is the enforcement mechanism
    for the audit itself: if a future family is added with a new custom pool
    and nobody updates this set, this check fails loudly instead of the
    family silently going unreviewed -- which is exactly how D1F5/D2R5/D2R6/
    D2R8's qualifier-drop bug went unnoticed for as long as it did.
    """
    from generate_benchmark import FAMILY_REGISTRY, _TEMP_C, _YEARS

    default_pool = [_TEMP_C, _YEARS]
    custom_families = {f["family_id"] for f in FAMILY_REGISTRY
                        if f.get("distractor_pools") != default_pool}
    unaudited = custom_families - _AUDITED_CUSTOM_POOL_FAMILIES
    stale = _AUDITED_CUSTOM_POOL_FAMILIES - custom_families

    check(len(unaudited) == 0,
          f"every custom-distractor-pool family has been audited for the qualifier-drop bug class "
          f"({len(unaudited)} unaudited if this fails: {sorted(unaudited)} -- "
          f"add to _AUDITED_CUSTOM_POOL_FAMILIES only after reviewing its _q_<FID> function)")
    check(len(stale) == 0,
          f"_AUDITED_CUSTOM_POOL_FAMILIES has no stale entries no longer using a custom pool "
          f"({len(stale)} stale if this fails: {sorted(stale)})")


# The 4 families where a single physical action (a force or torque) is
# applied by one of two named bodies to the other, and the original D1F8/
# D2R8 bug (Appendix C) was precisely that the problem text never specified
# which body was the actor -- the gold formula then silently picked the
# wrong one. This is a regression guard for that specific ambiguity class,
# not a general NLP-quality check: it looks for an explicit actor->target
# cue near the two body labels in the "standard" EN condition.
_MULTIBODY_FORCE_FAMILIES = ["D1F5", "D1F8", "D2R5", "D2R8"]
_ATTRIBUTION_CUES = [r"\bpushes\b", r"\bapplies\b.*\bto\b", r"\bapplied to\b",
                     r"\bexerts?\b.*\bon\b", r"\bdrives\b", r"\bfires\b.*\bagainst\b"]


def check_multibody_force_attribution():
    """Regression guard for the D1F8/D2R8 class of bug: the standard EN
    condition of every two-body force/torque family must explicitly say
    which body is the actor, via one of the cue phrases above."""
    import re
    from generate_benchmark import FAMILY_REGISTRY, build_instance
    import random as _random

    fam_by_id = {f["family_id"]: f for f in FAMILY_REGISTRY}
    rng = _random.Random(13)
    missing_attribution = []
    for fid in _MULTIBODY_FORCE_FAMILIES:
        fam = fam_by_id.get(fid)
        if fam is None:
            continue
        inst = build_instance(fam, rng, 1)
        text = inst["variants"]["standard"]["en"]
        if not any(re.search(pat, text, re.IGNORECASE) for pat in _ATTRIBUTION_CUES):
            missing_attribution.append(fid)

    check(len(missing_attribution) == 0,
          f"all {len(_MULTIBODY_FORCE_FAMILIES)} two-body force/torque families explicitly "
          f"attribute the action to one named body in their standard EN text "
          f"({len(missing_attribution)} missing if this fails: {missing_attribution})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sheet", default=None,
                    help="annotation CSV to check (default: annotation_sheet_final.csv in this dir)")
    args = ap.parse_args()

    _here = os.path.dirname(os.path.abspath(__file__))
    sheet_path = args.sheet or os.path.join(_here, "annotation_sheet_final.csv")

    print("== benchmark generation checks ==")
    check_benchmark_item_id_uniqueness()
    check_qualifier_dropped_in_distractor_conditions()
    check_charge_discharge_disambiguation()
    check_custom_distractor_pool_coverage()
    check_multibody_force_attribution()
    print("\n== annotation sheet checks ==")
    check_annotation_sheet_fpf(sheet_path)
    check_dim4_tau_exception(sheet_path)

    print()
    if FAILURES:
        print(f"{len(FAILURES)} check(s) FAILED:")
        for f in FAILURES:
            print(f"  - {f}")
        sys.exit(1)
    else:
        print("All checks passed.")
        sys.exit(0)


if __name__ == "__main__":
    main()
