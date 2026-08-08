#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Phase 4 — Annotation toolkit for the Newton's-Laws Triplet Benchmark.

Turns the Phase-3 results (one row per model run, with cot_text) into the human
reasoning labels RCS / CFS / CON / FPF and an error-mode code, and reports
inter-rater reliability.

Subcommands:
  export   results.jsonl + benchmark.json  ->  blinded annotation_sheet.csv
           (+ a 20% double-coding subset for a second annotator)
  ingest   completed sheet(s)              ->  merged_scores.jsonl (+ results enriched)
  irr      two+ annotators' sheets         ->  Krippendorff's alpha per measure
  simulate (testing aid) fill a sheet with plausible scores for two annotators
  selftest run unit checks on alpha + scoring

Scoring (rubric):
  dim1_object   0/1   object/system identification
  dim2_causalvars 0/1/2 causal variable mapping
  dim3_direction 0/1   causal directionality (force -> acceleration, not reversed)
  dim4_deconfound 0/1  ignored irrelevant variables (1 by default on clean items)
  dim5_chain    0/1/2  chain continuity (no gaps/leaps)
  RCS = dim1+dim2+dim3+dim4+dim5            (0..7)
  CFS = dim2+dim3                           (0..3)   causal-fidelity subscore
  con  0/1  contamination (distractor items)         fpf 0/1  fatal physical fallacy
"""
import argparse, csv, json, os, random, sys
from collections import Counter, defaultdict

DIMS = [("dim1_object", 0, 1), ("dim2_causalvars", 0, 2), ("dim3_direction", 0, 1),
        ("dim4_deconfound", 0, 1), ("dim5_chain", 0, 2)]
# CFS uses two unscaffolded dimensions — NOT elicited by the Group C prompt —
# targeting Pearl's causal ladder rung 2 (intervention/mechanism).
CFS_DIMS = [("cfs_mechanism", 0, 2), ("cfs_intervention", 0, 1)]
EXTRA = ["con", "fpf", "error_primary", "error_secondary", "notes"]
SHEET_COLS = (["annotator", "run_id", "language", "item_problem", "gold_causal_chain",
               "irrelevant_vars", "model_response"]
              + [d[0] for d in DIMS] + [d[0] for d in CFS_DIMS] + EXTRA)

def rcs_of(d):   return sum(int(d[k]) for k, _, _ in DIMS)
def cfs_of(d):
    if any(str(d.get(k, "")).strip() == "" for k, _, _ in CFS_DIMS):
        return None
    return sum(int(d[k]) for k, _, _ in CFS_DIMS)

# ---------------------------------------------------------------------------
def load_results(path):
    return [json.loads(l) for l in open(path, encoding="utf-8")]

def benchmark_index(path):
    """Build lookup dicts from benchmark JSON.

    Supports both v2.x (family-level gold_causal_chain) and v3.0
    (instance-level gold_causal_chain, flat instance list under 'families').
    Returns:
        items: variant_id -> variant metadata dict
        fams:  family_id  -> gold chain / fallacy_guard dict
    """
    b = json.load(open(path, encoding="utf-8"))
    items, fams = {}, {}
    for inst in b["families"]:
        fid = inst["family_id"]
        iid = inst.get("instance_id", fid)   # unique per parametric draw
        # Key by instance_id so each parametric draw keeps its own gold chain
        fams[iid] = {
            "gold_en":      inst.get("gold_causal_chain", ""),
            "gold_zh":      inst.get("gold_causal_chain_zh", ""),
            "fallacy_guard": inst.get("fallacy_guard"),
            "domain":       inst.get("domain", "D1_linear_newton"),
            "family_id":    fid,
            "instance_id":  iid,
        }
        for cond, v in inst["variants"].items():
            items[v["id"]] = {
                "en":          v["en"],
                "zh":          v["zh"],
                "family_id":   fid,
                "instance_id": iid,
                "noise":       v["factors"]["noise"],
                "irr_en":      v.get("irrelevant_vars", []),
                "irr_zh":      v.get("irrelevant_vars_zh", []),
            }
    return items, fams

# ---------------------------------------------------------------------------
def cmd_export(args):
    rows = load_results(args.results)
    items, fams = benchmark_index(args.benchmark)
    sel = []
    skipped_ids = set()
    for r in rows:
        if args.repeat >= 0 and r["repeat_index"] != args.repeat:      # default: one repeat per cell
            continue
        if args.models and r["model"] not in args.models: continue
        if args.groups and r["prompt_group"] not in args.groups: continue
        if args.langs and r["language"] not in args.langs: continue
        if args.conditions and r["condition"] not in args.conditions: continue
        if r["item_id"] not in items:          # stale v2.x row not in current benchmark
            skipped_ids.add(r["item_id"])
            continue
        sel.append(r)
    if skipped_ids:
        print(f"  warning: skipped {len(skipped_ids)} rows with item_ids not in benchmark "
              f"(likely v2.x rows): {sorted(skipped_ids)[:5]}{'…' if len(skipped_ids)>5 else ''}")
    def make_row(r, annotator):
        it = items[r["item_id"]]; fm = fams[it["instance_id"]]
        lang = r["language"]
        return {"annotator": annotator, "run_id": r["run_id"], "language": lang,
                "item_problem": it[lang],
                "gold_causal_chain": fm["gold_en"] if lang == "en" else fm["gold_zh"],
                "irrelevant_vars": "; ".join(it["irr_en"] if lang == "en" else it["irr_zh"]),
                "model_response": r["cot_text"],
                **{d[0]: "" for d in DIMS}, **{d[0]: "" for d in CFS_DIMS},
                **{k: "" for k in EXTRA}}
    # primary sheet (annotator A) — blinded: no model id, no condition, opaque run_id
    with open(args.out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=SHEET_COLS); w.writeheader()
        for r in sel: w.writerow(make_row(r, "A"))
    # 20% double-coding subset (annotator B)
    rng = random.Random(args.seed)
    dbl = rng.sample(sel, max(1, int(round(args.double_frac * len(sel)))))
    sub = os.path.splitext(args.out)[0] + "_double_B.csv"
    with open(sub, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=SHEET_COLS); w.writeheader()
        for r in dbl: w.writerow(make_row(r, "B"))
    print(f"export: {len(sel)} rows -> {args.out} | double-coded {len(dbl)} ({args.double_frac:.0%}) -> {sub}")

# ---------------------------------------------------------------------------
def read_sheets(paths):
    rows = []
    for p in paths:
        with open(p, encoding="utf-8") as f:
            for d in csv.DictReader(f):
                if all(str(d.get(k, "")).strip() != "" for k, _, _ in DIMS):
                    rows.append(d)
    return rows

def validate(d):
    for k, lo, hi in DIMS + CFS_DIMS:
        raw = str(d.get(k, "")).strip()
        if raw == "":
            raise ValueError(f"{d['run_id']}: column '{k}' is empty — fill all score columns before ingesting")
        v = int(raw)
        if not (lo <= v <= hi):
            raise ValueError(f"{d['run_id']}: {k}={v} out of [{lo},{hi}]")

def cmd_ingest(args):
    sheets = read_sheets(args.sheets)
    for d in sheets: validate(d)
    scores = {}  # (run_id, annotator) -> dict
    for d in sheets:
        rec = {"run_id": d["run_id"], "annotator": d["annotator"],
               **{k: int(d[k]) for k, _, _ in DIMS},
               **{k: int(d[k]) for k, _, _ in CFS_DIMS},
               "rcs": rcs_of(d), "cfs": cfs_of(d),
               "con": (int(d["con"]) if str(d.get("con", "")).strip() != "" else None),
               "fpf": (int(d["fpf"]) if str(d.get("fpf", "")).strip() != "" else None),
               "error_primary": d.get("error_primary", ""), "notes": d.get("notes", "")}
        scores[(d["run_id"], d["annotator"])] = rec
    # merge primary annotator into results
    primary = {rid: rec for (rid, ann), rec in scores.items() if ann == args.primary}
    results = load_results(args.results)
    n = 0
    for r in results:
        s = primary.get(r["run_id"])
        if s:
            for k in ("rcs", "cfs", "con", "fpf"): r[k] = s[k]
            r["error_primary"] = s["error_primary"]; n += 1
    with open(args.out, "w", encoding="utf-8") as f:
        for r in results: f.write(json.dumps(r, ensure_ascii=False) + "\n")
    sc_out = os.path.splitext(args.out)[0] + "_scores.csv"
    with open(sc_out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=(["run_id", "annotator"]
                           + [d[0] for d in DIMS] + [d[0] for d in CFS_DIMS]
                           + ["rcs", "cfs", "con", "fpf", "error_primary"]))
        w.writeheader()
        for rec in scores.values():
            w.writerow({k: rec.get(k, "") for k in w.fieldnames})
    print(f"ingest: {len(scores)} score records; merged {n} primary('{args.primary}') into {args.out}; "
          f"all scores -> {sc_out}")

# ---------------------------------------------------------------------------
def krippendorff_alpha(units, level="nominal"):
    """units: {unit_id: [values]} ; returns alpha or None."""
    upu = {u: [v for v in vs if v is not None] for u, vs in units.items()}
    upu = {u: vs for u, vs in upu.items() if len(vs) >= 2}
    if not upu:
        return None
    coinc = Counter()
    for u, vs in upu.items():
        m = len(vs); w = 1.0 / (m - 1)
        for i in range(m):
            for j in range(m):
                if i != j:
                    coinc[(vs[i], vs[j])] += w
    n_c = Counter()
    for (c, _k), o in coinc.items():
        n_c[c] += o
    n = sum(n_c.values())
    vals = sorted(n_c)
    def d2(a, b):
        if level == "nominal": return 0.0 if a == b else 1.0
        if level == "interval": return float((a - b) ** 2)
        lo, hi = min(a, b), max(a, b)                       # ordinal
        s = sum(n_c[g] for g in vals if lo <= g <= hi) - (n_c[a] + n_c[b]) / 2.0
        return s * s
    Do = sum(o * d2(c, k) for (c, k), o in coinc.items()) / n
    De = sum(n_c[c] * n_c[k] * d2(c, k) for c in vals for k in vals) / (n * (n - 1))
    return 1.0 if De == 0 else 1 - Do / De

def cmd_irr(args):
    sheets = read_sheets(args.sheets)
    by = defaultdict(dict)  # run_id -> {annotator: dict}
    for d in sheets:
        by[d["run_id"]][d["annotator"]] = d
    measures = {"rcs": ("ordinal", rcs_of), "cfs": ("ordinal", cfs_of)}
    for k, _, _ in DIMS + CFS_DIMS:
        measures[k] = ("ordinal", (lambda kk: (lambda dd: int(dd[kk]) if str(dd.get(kk, "")).strip() != "" else None))(k))
    measures["con"] = ("nominal", lambda dd: (int(dd["con"]) if str(dd.get("con", "")).strip() != "" else None))
    print(f"{'measure':16} {'level':9} {'units':>6} {'alpha':>7}")
    for name, (level, fn) in measures.items():
        units = {rid: [fn(d) for d in anns.values()] for rid, anns in by.items() if len(anns) >= 2}
        a = krippendorff_alpha(units, level)
        nu = sum(1 for vs in units.values() if len([v for v in vs if v is not None]) >= 2)
        print(f"{name:16} {level:9} {nu:>6} {('n/a' if a is None else f'{a:.3f}'):>7}")

# ---------------------------------------------------------------------------
def cmd_simulate(args):
    """Testing aid: fill a blank sheet with plausible scores. Both annotators are drawn
    from one shared latent score per row (seeded by run_id) plus small annotator-specific
    noise — the realistic 'calibrated team' case, so alpha comes out high."""
    import hashlib
    rows = list(csv.DictReader(open(args.sheet, encoding="utf-8")))
    def stable(s):
        return int(hashlib.sha1(s.encode()).hexdigest()[:8], 16)
    def base_for(d):
        rng = random.Random(stable(d["run_id"]))            # shared across annotators
        good = rng.random() > 0.25
        distractor = str(d["irrelevant_vars"]).strip() != ""
        b = {"dim1_object": 1,
             "dim2_causalvars": 2 if good else rng.choice([0, 1]),
             "dim3_direction": 1 if good else rng.choice([0, 1]),
             "dim4_deconfound": (0 if (distractor and rng.random() < 0.35) else 1),
             "dim5_chain": 2 if good else rng.choice([1, 2]),
             # CFS dims: mechanism quality and interventional reasoning
             "cfs_mechanism": 2 if good else rng.choice([0, 1]),
             "cfs_intervention": 1 if good else rng.choice([0, 1])}
        return b, good, distractor
    def annot(d, ann):
        b, good, distractor = base_for(d)
        rng = random.Random(stable(d["run_id"]) ^ (1 if ann == "B" else 0))
        out = dict(d); out.update(b); out["annotator"] = ann
        if ann == "B" and rng.random() < 0.2:               # B disagrees a little 20% of the time
            k = rng.choice([x[0] for x in DIMS]); lo, hi = next((l, h) for n, l, h in DIMS if n == k)
            out[k] = min(hi, max(lo, b[k] + rng.choice([-1, 1])))
        out["con"] = (int(out["dim4_deconfound"]) == 0) * 1 if distractor else ""
        out["fpf"] = 1 if (not good and rng.random() < 0.2) else 0
        out["error_primary"] = "E0" if good else rng.choice(["E3", "E4", "E5", "E6", "E2"])
        return out
    outA = os.path.splitext(args.sheet)[0] + "_filled_A.csv"
    outB = os.path.splitext(args.sheet)[0] + "_filled_B.csv"
    for path, ann in [(outA, "A"), (outB, "B")]:
        with open(path, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=SHEET_COLS); w.writeheader()
            for d in rows:
                w.writerow({k: annot(d, ann).get(k, "") for k in SHEET_COLS})
    print(f"simulate: wrote {outA} and {outB}")

# ---------------------------------------------------------------------------
def cmd_selftest(_args):
    a = krippendorff_alpha({1: [1, 1], 2: [1, 2]}, "nominal")
    assert abs(a - 0.0) < 1e-9, a
    a1 = krippendorff_alpha({1: [2, 2], 2: [3, 3]}, "nominal")
    assert abs(a1 - 1.0) < 1e-9, a1
    d = {"dim1_object": 1, "dim2_causalvars": 2, "dim3_direction": 0, "dim4_deconfound": 1, "dim5_chain": 2,
         "cfs_mechanism": 2, "cfs_intervention": 1}
    assert rcs_of(d) == 6 and cfs_of(d) == 3
    print("selftest: PASS (alpha hand-case=0.0, perfect=1.0, rcs/cfs sums correct)")

# ---------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser(description="NLTB Phase-4 annotation toolkit")
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("export"); e.set_defaults(fn=cmd_export)
    _here = os.path.dirname(os.path.abspath(__file__))
    e.add_argument("--results", default=os.path.join(_here, "nltb_results.jsonl"))
    e.add_argument("--benchmark", default=os.path.join(_here, "nltb_v3.0.json"))
    e.add_argument("--out", default=os.path.join(_here, "annotation_sheet.csv"))
    e.add_argument("--repeat", type=int, default=0, help="annotate this repeat only; -1 = all")
    e.add_argument("--models", nargs="+", default=None, help="restrict to these model names; omit for all")
    e.add_argument("--groups", nargs="+", default=None)
    e.add_argument("--langs", nargs="+", default=None)
    e.add_argument("--conditions", nargs="+", default=None)
    e.add_argument("--double-frac", type=float, default=0.2)
    e.add_argument("--seed", type=int, default=7)
    g = sub.add_parser("ingest"); g.set_defaults(fn=cmd_ingest)
    g.add_argument("--sheets", nargs="+", required=True)
    g.add_argument("--results", default=os.path.join(_here, "nltb_results.jsonl"))
    g.add_argument("--out", default=os.path.join(_here, "nltb_results_scored.jsonl"))
    g.add_argument("--primary", default="A")
    i = sub.add_parser("irr"); i.set_defaults(fn=cmd_irr)
    i.add_argument("--sheets", nargs="+", required=True)
    s = sub.add_parser("simulate"); s.set_defaults(fn=cmd_simulate)
    s.add_argument("--sheet", required=True); s.add_argument("--seed", type=int, default=11)
    t = sub.add_parser("selftest"); t.set_defaults(fn=cmd_selftest)
    args = ap.parse_args(); args.fn(args)

if __name__ == "__main__":
    main()
