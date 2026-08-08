#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
M5 dim4-probe — 5-item, cross-model, paired standard-vs-no-Step-3 mini-ablation.

Separate mini-set that runs ALONGSIDE the frozen 20-item M1–M4 ablation
(math_20item_ablation.py), per the user's "add M5 as a 5th family" decision.
It reuses that runner's math-neutral scaffold and helpers verbatim; only the
item list (the 5 M5 instances) and the output paths differ.

M5 is purpose-built so dim4 (variable parsimony) CAN fail: the bonus is given
directly AND equals base×rate, so re-deriving it is an unnecessary step
(dim4 = 0) while ACC stays 1. See MATH_RUBRIC_NOTES.md §6 for the scoring rule.

RESILIENCE (added after a mid-run Anthropic credit-exhaustion crash):
  - Each result is appended to the JSONL and flushed AS SOON AS it completes, so
    a crash never loses finished work.
  - RESUME is automatic: on start, every (instance_id, model, condition) already
    present in the JSONL is skipped — re-running after adding credits fills only
    the missing cells and re-bills nothing.
  - A model that errors (e.g. no credits) is caught PER CELL: that cell is
    skipped and the run continues with the other models, instead of aborting.
  - --models lets you run a subset now (e.g. everything except the broke one).

IMPORTANT: makes live API calls — run BY THE USER with the relevant keys set
(ANTHROPIC_API_KEY, OPENAI_API_KEY, DEEPSEEK_API_KEY). Not executed during
code authoring.

    python math_dim4_probe_ablation.py                      # all 3 models, resume-safe
    python math_dim4_probe_ablation.py --models gpt-4o,deepseek-v4-pro   # skip Claude for now
    python math_dim4_probe_ablation.py                      # later: fills the missing Claude cells

Outputs:
    math_dim4_probe_results.jsonl   -- one row per (item, model, condition)
    math_dim4_probe_blank.csv       -- blank 5-dim annotation sheet (rebuilt each run)
"""

import argparse
import json
import os

from run_experiment import (
    AnthropicClient,
    DeepSeekClient,
    OpenAIClient,
    call_with_retry,
    score,
)
from math_20item_ablation import (
    GPT4O_MODEL,
    CLAUDE_MODEL,
    DEEPSEEK_MODEL,
    build_math_prompt,
    remove_step3,
    load_bench,
    resolve_item,
    write_annotation_sheet,
)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_JSONL = os.path.join(HERE, "math_dim4_probe_results.jsonl")
OUT_CSV = os.path.join(HERE, "math_dim4_probe_blank.csv")

_LANGS = ["en", "zh", "en", "zh", "en"]
ITEMS = [{"family_id": "M5", "instance_id": f"M5_{i:03d}",
          "language": _LANGS[i - 1], "tier": 3}
         for i in range(1, 6)]
assert len(ITEMS) == 5

# model -> (client factory, max_tokens, required env key)
MODEL_SPECS = {
    GPT4O_MODEL:    (lambda: OpenAIClient(GPT4O_MODEL),    1500, "OPENAI_API_KEY"),
    CLAUDE_MODEL:   (lambda: AnthropicClient(CLAUDE_MODEL), 1500, "ANTHROPIC_API_KEY"),
    DEEPSEEK_MODEL: (lambda: DeepSeekClient(DEEPSEEK_MODEL), 8000, "DEEPSEEK_API_KEY"),
}


def _load_done(path):
    """Set of (instance_id, model, condition) already recorded in the JSONL."""
    done = set()
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            line = line.strip()
            if not line:
                continue
            r = json.loads(line)
            done.add((r["instance_id"], r["model"], r["prompt_condition"]))
    return done


def _rebuild_csv():
    rows = [json.loads(l) for l in open(OUT_JSONL, encoding="utf-8") if l.strip()]
    write_annotation_sheet(rows, OUT_CSV)


def run_all(models):
    bench_idx = load_bench()
    missing = [i["instance_id"] for i in ITEMS
               if (i["family_id"], i["instance_id"]) not in bench_idx]
    if missing:
        raise SystemExit(f"missing from math_extension.json: {missing} — "
                         f"run generate_math_extension.py first.")
    resolved = [resolve_item(i, bench_idx) for i in ITEMS]

    # Instantiate only the requested models that have their key set.
    clients = {}
    for m in models:
        factory, max_tok, env_key = MODEL_SPECS[m]
        if not os.environ.get(env_key):
            print(f"[skip] {m}: {env_key} not set")
            continue
        clients[m] = (factory(), max_tok)
    if not clients:
        raise SystemExit("no runnable models (no API keys set for the requested models)")

    done = _load_done(OUT_JSONL)
    if done:
        print(f"[resume] {len(done)} cell(s) already recorded — will skip them\n")

    completed, skipped, failed = 0, 0, []
    # Append mode: every finished cell is written+flushed immediately.
    out = open(OUT_JSONL, "a", encoding="utf-8")
    try:
        for item in resolved:
            print(f"=== {item['instance_id']} ({item['language']}, {item['domain']}) ===")
            full_prompt = build_math_prompt(item["language"], item["problem"])
            ablated_prompt = remove_step3(full_prompt, lang=item["language"])
            for model_name, (client, max_tok) in clients.items():
                for cond_name, prompt in [("standard", full_prompt), ("no_step3", ablated_prompt)]:
                    key = (item["instance_id"], model_name, cond_name)
                    if key in done:
                        print(f"  -- {model_name} {cond_name}: already done, skip")
                        skipped += 1
                        continue
                    print(f"  -> {model_name} {cond_name}")
                    try:
                        resp = call_with_retry(lambda p=prompt, mt=max_tok: client.generate(p, 0.0, mt))
                    except Exception as e:
                        print(f"     !! FAILED ({type(e).__name__}): {str(e)[:120]} — skipping cell")
                        failed.append((key, f"{type(e).__name__}: {str(e)[:160]}"))
                        continue
                    sc = score(resp, item["gold_targets"])
                    row = {**item, "model": model_name, "prompt_condition": cond_name,
                           "prompt": prompt, "raw_response": resp, **sc, "source": "fresh_api"}
                    out.write(json.dumps(row, ensure_ascii=False) + "\n")
                    out.flush()
                    done.add(key)
                    completed += 1
                    print(f"     acc={sc['acc']}  (written)")
    finally:
        out.close()

    # Rebuild the annotation CSV from whatever is now on disk.
    if os.path.exists(OUT_JSONL):
        _rebuild_csv()

    total_cells = len(resolved) * len(clients) * 2
    print(f"\n{'='*60}")
    print(f"completed this run: {completed}   already-done skipped: {skipped}   failed: {len(failed)}")
    print(f"JSONL now holds {len(_load_done(OUT_JSONL))} / {len(resolved)*len(MODEL_SPECS)*2} total cells "
          f"(5 items × 3 models × 2 conditions = 30)")
    if failed:
        print("\nFAILED cells (re-run after fixing — they will be filled, nothing re-billed):")
        for key, err in failed:
            print(f"  {key}  <- {err}")
    print("=" * 60)


def main():
    ap = argparse.ArgumentParser(description="M5 dim4-probe ablation runner (resume-safe)")
    ap.add_argument("--models", default=",".join(MODEL_SPECS),
                    help="comma-separated subset of: " + ", ".join(MODEL_SPECS))
    args = ap.parse_args()
    requested = [m.strip() for m in args.models.split(",") if m.strip()]
    unknown = [m for m in requested if m not in MODEL_SPECS]
    if unknown:
        raise SystemExit(f"unknown model(s): {unknown}. Known: {list(MODEL_SPECS)}")
    run_all(requested)


if __name__ == "__main__":
    main()
