#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Regression + invariant checks for the cross-domain math extension.

Standalone companion to validate_pipeline.py (kept separate so it never touches
the frozen physics pipeline). Run after generate_math_extension.py:

    python generate_math_extension.py --instances 5 --seed 42
    python validate_math_extension.py

Exits non-zero if any check fails.
"""

import json
import math
import sys

from generate_math_extension import build_math_benchmark
from run_experiment import score, build_prompt
from unified_20item_ablation import remove_step3

TOL = 1e-6
PASS, FAIL = "PASS", "FAIL"
_results = []


def _check(name, ok, detail=""):
    _results.append((name, ok, detail))
    mark = "✓" if ok else "✗"
    line = f"  [{mark}] {name}"
    if detail:
        line += f"  ({detail})"
    print(line)
    return ok


def _close(a, b, rel=0.02):
    return abs(a - b) <= max(abs(b) * rel, 1e-9)


def _gold(inst, key):
    for t in inst["gold_targets"] + inst["gold_intermediates"]:
        if t["key"] == key:
            return t["value"]
    raise KeyError(key)


# ── independent recomputation of each family's gold from params ────────────────

def _recompute(inst):
    p, fam = inst["params"], inst["family_id"]
    if fam == "M1":
        d = p["v_kmh"] * p["t_h"]
        return {"d": d}
    if fam == "M2":
        I = p["P"] * p["r_pct"] / 100.0 * p["t_years"]
        return {"I": I, "A": p["P"] + I, "annual_interest": p["P"] * p["r_pct"] / 100.0}
    if fam == "M3":
        mid = p["base"] * (1 + p["up_pct"] / 100.0)
        return {"price_after_increase": mid, "final_price": mid * (1 - p["down_pct"] / 100.0)}
    if fam == "M4":
        solute = p["V1_mL"] * p["c1_pct"] / 100.0 + p["V2_mL"] * p["c2_pct"] / 100.0
        return {"total_solute": solute, "total_volume": p["V1_mL"] + p["V2_mL"],
                "c_final": solute / (p["V1_mL"] + p["V2_mL"]) * 100.0}
    if fam == "M5":
        return {"net_pay": p["base_pay"] + p["bonus"] - p["deduction"]}
    raise ValueError(fam)


def main():
    data = build_math_benchmark(n_instances=5, seed=42)
    insts = data["families"]
    print(f"\nValidating math extension: {len(insts)} instances, {data['n_items']} items\n")

    # 1. structure ------------------------------------------------------------
    print("1. Structure")
    fams = {}
    for i in insts:
        fams.setdefault(i["family_id"], []).append(i)
    _check("five families present", set(fams) == {"M1", "M2", "M3", "M4", "M5"}, ",".join(sorted(fams)))
    _check("5 instances per family", all(len(v) == 5 for v in fams.values()),
           str({k: len(v) for k, v in fams.items()}))
    all_ids = [v["id"] for i in insts for v in i["variants"].values()]
    _check("all variant ids unique", len(all_ids) == len(set(all_ids)),
           f"{len(all_ids)} ids")
    _check("4 variants each, both langs non-empty",
           all(len(i["variants"]) == 4 and all(i["variants"][k]["en"] and i["variants"][k]["zh"]
               for k in i["variants"]) for i in insts))
    _check("distinct draws within each family",
           all(len({tuple(sorted(x["params"].items())) for x in v}) == len(v) for v in fams.values()))

    # 2. gold recomputation ---------------------------------------------------
    print("\n2. Gold-value recomputation (independent)")
    bad = []
    for i in insts:
        rec = _recompute(i)
        for k, expected in rec.items():
            if not _close(_gold(i, k), expected, rel=1e-9):
                bad.append(f"{i['instance_id']}.{k}: stored {_gold(i,k)} vs recomputed {expected}")
    _check("every gold target/intermediate matches independent recompute", not bad,
           "; ".join(bad[:3]) if bad else "20 instances")

    # 3. family invariants ----------------------------------------------------
    print("\n3. Family invariants")
    # M2: simple interest is LINEAR, and diverges from the compound-interest fallacy
    m2 = fams["M2"]
    lin_ok = all(_close(_gold(i, "I"), i["params"]["P"] * i["params"]["r_pct"] / 100.0 * i["params"]["t_years"], 1e-9)
                 for i in m2)
    _check("M2 interest is linear (simple, not compounding)", lin_ok)
    compound_div = all(
        not _close(_gold(i, "I"),
                   i["params"]["P"] * ((1 + i["params"]["r_pct"] / 100.0) ** i["params"]["t_years"] - 1),
                   1e-9)
        for i in m2)
    _check("M2 gold diverges from compound-interest fallacy (ACC would catch it)", compound_div)

    # M3: multiplicative composition, diverges from additive fallacy
    m3 = fams["M3"]
    mult_div = all(
        not _close(_gold(i, "final_price"),
                   i["params"]["base"] * (1 + (i["params"]["up_pct"] - i["params"]["down_pct"]) / 100.0),
                   1e-9)
        for i in m3)
    _check("M3 gold diverges from additive-percentage fallacy (ACC would catch it)", mult_div)

    # M4: final concentration strictly between the two inputs; solute conserved
    m4 = fams["M4"]
    between = all(min(i["params"]["c1_pct"], i["params"]["c2_pct"]) - TOL
                  <= _gold(i, "c_final")
                  <= max(i["params"]["c1_pct"], i["params"]["c2_pct"]) + TOL for i in m4)
    _check("M4 final concentration lies between the two input concentrations", between)
    naive_div = all(
        not _close(_gold(i, "c_final"), (i["params"]["c1_pct"] + i["params"]["c2_pct"]) / 2.0, 1e-9)
        for i in m4)  # holds because generator never needs V1==V2
    _check("M4 gold diverges from naive-average fallacy on drawn params", naive_div)

    # M5: the dim4 trap identity — the given bonus must EQUAL base×rate exactly
    # (so re-deriving it is redundant, not required, and ACC is unchanged either way)
    m5 = fams["M5"]
    trap_ok = all(_close(i["params"]["bonus"],
                         i["params"]["base_pay"] * i["params"]["bonus_rate_pct"] / 100.0, 1e-9)
                  for i in m5)
    _check("M5 trap identity holds: given bonus == base × rate (dim4 re-derivation is redundant)", trap_ok)
    net_ok = all(_close(_gold(i, "net_pay"),
                        i["params"]["base_pay"] + i["params"]["bonus"] - i["params"]["deduction"], 1e-9)
                 for i in m5)
    _check("M5 net = base + bonus − deduction (uses only given values)", net_ok)

    # 4. distractor audit -----------------------------------------------------
    # Contract (same as audit_collision in generate_benchmark.py, which the frozen
    # physics benchmark also uses): a distractor must not EQUAL any gold or
    # intermediate value (rounded to 2dp). Params are deliberately NOT in the
    # contract — a distractor numerically near a param is a different labelled
    # quantity in different units and cannot confuse ACC or the human `con` check.
    print("\n4. Distractor-collision audit")
    _check("all instances PASS collision audit",
           all(i["distractor_collision_audit"]["status"] == "PASS" for i in insts))
    coll = []
    for i in insts:
        forb = {round(t["value"], 2) for t in i["gold_targets"]}
        forb |= {round(t["value"], 2) for t in i["gold_intermediates"]}
        for dv in i["distractors_drawn"]:
            if round(dv, 2) in forb:
                coll.append(f"{i['instance_id']}: distractor {dv} == a gold/intermediate")
    _check("no distractor equals any gold/intermediate value (benchmark contract)", not coll,
           "; ".join(coll[:3]) if coll else "20 instances")
    # Informational only (non-failing): distractors that sit within 0.9 of a
    # PARAM value — not a contract violation, surfaced for transparency.
    near = []
    for i in insts:
        pvals = [v for v in i["params"].values() if isinstance(v, (int, float))]
        for dv in i["distractors_drawn"]:
            if any(abs(dv - pv) <= 0.9 for pv in pvals):
                near.append(f"{i['instance_id']}:{dv}")
    if near:
        print(f"  [i] {len(near)} distractor(s) within 0.9 of a param (allowed, informational): "
              + ", ".join(near[:6]) + (" ..." if len(near) > 6 else ""))

    # 5. scorer round-trip on standard variants (both languages) --------------
    print("\n5. Scorer round-trip (standard variant, correct vs perturbed)")
    fp = []
    fn = []
    for i in insts:
        gt = i["gold_targets"]
        correct = "; ".join(f"{t['key']} = {t['value']} {t['unit']}".strip() for t in gt)
        # perturb every target by +50% (well outside 2% tol)
        wrong = "; ".join(f"{t['key']} = {t['value'] * 1.5 + 1} {t['unit']}".strip() for t in gt)
        if score(f"reasoning\nFINAL ANSWER: {correct}", gt)["acc"] != 1:
            fn.append(i["instance_id"])
        if score(f"reasoning\nFINAL ANSWER: {wrong}", gt)["acc"] != 0:
            fp.append(i["instance_id"])
    _check("correct gold answer scores acc=1 for every instance", not fn,
           "; ".join(fn[:3]) if fn else "20/20")
    _check("perturbed answer scores acc=0 for every instance", not fp,
           "; ".join(fp[:3]) if fp else "20/20")

    # 6. ablation scaffold (5-step full -> 4-step no-Step-3) ------------------
    print("\n6. Ablation scaffold round-trip")
    scaf = []
    for i in insts:
        for lang in ("en", "zh"):
            full = build_prompt("C", lang, i["variants"]["standard"][lang], domain=i["domain"])
            try:
                abl = remove_step3(full, lang=lang)
            except Exception as e:
                scaf.append(f"{i['instance_id']}/{lang}: {e}")
                continue
            # full has 5 numbered steps, ablated has 4
            if full.count("\n1.") and not (abl.count("\n4.") and "\n5." not in abl):
                scaf.append(f"{i['instance_id']}/{lang}: step renumber off")
    _check("build_prompt + remove_step3 succeeds for every standard item (en+zh)", not scaf,
           "; ".join(scaf[:3]) if scaf else "40/40")

    # summary -----------------------------------------------------------------
    n_fail = sum(1 for _, ok, _ in _results if not ok)
    print(f"\n{'='*60}")
    print(f"{len(_results) - n_fail}/{len(_results)} checks passed"
          + (f"  — {n_fail} FAILED" if n_fail else "  — ALL PASS"))
    print("=" * 60)
    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
