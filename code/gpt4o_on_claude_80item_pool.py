#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Run GPT-4o fresh on the exact 80-item English-language stratified sample
Claude Opus 4.8 (and, largely overlapping, DeepSeek-v4-pro) was already
annotated on -- full Tier-4 population forced-included (48/80), stratified
Tiers 1-3 (32/80), all 4 conditions, English only. Verified directly: all
80 rows in claude_annotation_sample_80_blank.csv match by run_id into
nltb_results_claude_full768.jsonl, which is where the exact
(family_id, instance_id, condition, language) identifiers are pulled from.

GPT-4o's own existing 192-item main corpus and separate 80-item IRR sample
are BOTH kept as-is and untouched by this script -- this produces a THIRD,
new GPT-4o annotation sample, giving GPT-4o a like-for-like item set to
Claude/DeepSeek for the first time (closing the "GPT-4o was never tested
on the shared cross-model 80-item pool" gap).

Usage (run yourself, with your own key):
    export OPENAI_API_KEY=...
    python3 gpt4o_on_claude_80item_pool.py

Output:
    gpt4o_on_claude_80item_pool_results.jsonl
    gpt4o_on_claude_80item_pool_blank.csv   -- blank 5-dim annotation sheet
"""
import csv
import json
import os

from run_experiment import OpenAIClient, build_prompt, call_with_retry, score

HERE = os.path.dirname(os.path.abspath(__file__))
BENCH_PATH = os.path.join(HERE, "nltb_v3.0.json")
CLAUDE_SAMPLE_CSV = os.path.join(HERE, "claude_annotation_sample_80_blank.csv")
CLAUDE_CORPUS = os.path.join(HERE, "nltb_results_claude_full768.jsonl")
OUT_JSONL = os.path.join(HERE, "gpt4o_on_claude_80item_pool_results.jsonl")
OUT_CSV = os.path.join(HERE, "gpt4o_on_claude_80item_pool_blank.csv")

GPT4O_MODEL = "gpt-4o"


def domain_for(family_id):
    if family_id.startswith("D1"):
        return "D1_linear_newton"
    if family_id.startswith("D2"):
        return "D2_rotational"
    if family_id.startswith("D3RC"):
        return "D3_RC"
    if family_id.startswith("D3RL"):
        return "D3_RL"
    raise ValueError(family_id)


def get_80_item_keys():
    """Recover the exact (family_id, instance_id, condition, language) for
    all 80 items Claude was annotated on, via run_id cross-reference into
    Claude's full 768-item corpus (verified 80/80 match)."""
    rows = list(csv.DictReader(open(CLAUDE_SAMPLE_CSV, encoding="utf-8")))
    corpus = {}
    for line in open(CLAUDE_CORPUS, encoding="utf-8"):
        d = json.loads(line)
        corpus[d["run_id"]] = d
    keys = []
    for r in rows:
        d = corpus.get(r["run_id"])
        if d is None:
            raise SystemExit(f"run_id {r['run_id']} not found in {CLAUDE_CORPUS} -- aborting")
        keys.append({
            "family_id": d["family_id"], "instance_id": d["instance_id"],
            "condition": d["condition"], "language": d["language"],
            "difficulty_tier": d["difficulty_tier"],
        })
    assert len(keys) == 80
    return keys


def load_bench():
    bench = json.load(open(BENCH_PATH, encoding="utf-8"))
    idx = {}
    for f in bench["families"]:
        idx[(f["family_id"], f["instance_id"])] = f
    return idx


def run_all():
    if not os.environ.get("OPENAI_API_KEY"):
        raise SystemExit("OPENAI_API_KEY not set")

    keys = get_80_item_keys()
    bench_idx = load_bench()
    client = OpenAIClient(GPT4O_MODEL)

    rows = []
    for i, k in enumerate(keys, 1):
        fam = bench_idx[(k["family_id"], k["instance_id"])]
        lang = k["language"]
        problem = fam["variants"][k["condition"]][lang]
        domain = domain_for(k["family_id"])
        prompt = build_prompt("C", lang, problem, domain=domain)
        label = f"[{i}/80] {k['family_id']}/{k['instance_id']} {k['condition']} {lang} (T{k['difficulty_tier']})"
        print(label)
        resp = call_with_retry(lambda p=prompt: client.generate(p, 0.0, 1500))
        sc = score(resp, fam["gold_targets"])
        rows.append({
            **k, "domain": domain, "problem": problem, "prompt": prompt,
            "raw_response": resp, "gold_targets": fam["gold_targets"], **sc,
        })
        print(f"   acc={sc['acc']}")

    with open(OUT_JSONL, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"\nwrote {len(rows)} rows -> {OUT_JSONL}")

    write_annotation_sheet(rows, OUT_CSV)

    n_correct = sum(r["acc"] for r in rows)
    print(f"GPT-4o accuracy on this 80-item pool: {n_correct}/80 = {100*n_correct/80:.1f}%")


def write_annotation_sheet(rows, out_path):
    cols = [
        "annotator", "run_id", "model", "language", "family_id", "instance_id",
        "condition", "difficulty_tier", "item_problem", "gold_causal_chain",
        "irrelevant_vars", "model_response", "dim1_object", "dim2_causalvars",
        "dim3_direction", "dim4_deconfound", "dim5_chain", "cfs_mechanism",
        "cfs_intervention", "con", "fpf", "error_primary", "notes",
    ]
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for i, r in enumerate(rows):
            gold_str = "; ".join(f"{t['key']} = {t['value']} {t['unit']}" for t in r["gold_targets"])
            w.writerow({
                "annotator": "YOUR_INITIALS",
                "run_id": f"gpt-4o-{r['instance_id']}-{r['condition']}-{r['language']}-{i}",
                "model": "gpt-4o",
                "language": r["language"],
                "family_id": r["family_id"],
                "instance_id": r["instance_id"],
                "condition": r["condition"],
                "difficulty_tier": r["difficulty_tier"],
                "item_problem": r["problem"],
                "gold_causal_chain": gold_str,
                "irrelevant_vars": "",
                "model_response": r["raw_response"],
                "dim1_object": "", "dim2_causalvars": "", "dim3_direction": "",
                "dim4_deconfound": "", "dim5_chain": "",
                "cfs_mechanism": "", "cfs_intervention": "",
                "con": "", "fpf": "", "error_primary": "", "notes": "",
            })
    print(f"wrote {len(rows)} rows -> {out_path}")


if __name__ == "__main__":
    run_all()
