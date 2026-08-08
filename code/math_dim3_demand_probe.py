#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
dim3 DEMAND control — does the causal-framing collapse under no_step3 survive
when the QUESTION itself asks for the causal relationship?

Confound addressed: in the no_step3 condition, neither the scaffold (Step 3
removed) nor the question asks for causation, so a model omitting the causal
relationship may simply be answering what was asked — not evidence that removing
the scaffold impaired causal reasoning. This probe moves the causal request from
the SCAFFOLD into the QUESTION TEXT, keeping the 4-step (no-Step-3) scaffold.

  Condition C  =  no_step3 scaffold  +  in-question causal request
  (paired against the existing Condition B = no_step3, no request, in
   math_20item_ablation_results.jsonl — same items, so dim3 differences are
   attributable to the in-question demand.)

Interpretation:
  - C's dim3 recovers to ~standard  -> the collapse was a DEMAND artifact
    (models state causation only when asked; scaffold vs question doesn't matter).
  - C's dim3 stays low             -> removing the structured scaffold genuinely
    impairs causal articulation, even when the task explicitly requires it.

6 paired items (all scored dim3=0 under no_step3), 3 en / 3 zh, weighted to the
hardest-collapse families (M1, M2). Three models, temperature 0.

RESILIENCE: appends+flushes per cell, auto-resumes (skips cells already in the
JSONL), tolerates a per-model failure, and --models runs a subset. (Same pattern
as math_dim4_probe_ablation.py, after the earlier mid-run credit crash.)

IMPORTANT: live API calls — run BY THE USER with the relevant keys set.

    python math_dim3_demand_probe.py
    python math_dim3_demand_probe.py --models gpt-4o,deepseek-v4-pro   # subset

Outputs:
    math_dim3_demand_probe_results.jsonl
    math_dim3_demand_probe_blank.csv
"""

import argparse
import json
import os

from run_experiment import (
    AnthropicClient, DeepSeekClient, OpenAIClient, call_with_retry, score,
)
from math_20item_ablation import (
    GPT4O_MODEL, CLAUDE_MODEL, DEEPSEEK_MODEL,
    build_math_prompt, remove_step3, load_bench, resolve_item, write_annotation_sheet,
)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_JSONL = os.path.join(HERE, "math_dim3_demand_probe_results.jsonl")
OUT_CSV = os.path.join(HERE, "math_dim3_demand_probe_blank.csv")

# In-question causal request (moved OUT of the scaffold, INTO the problem text).
CAUSAL_REQUEST = {
    "en": (" In addition to the numerical answer, explicitly state the causal "
           "relationship — which quantity causes which."),
    "zh": "除数值答案外，请明确说明其中的因果关系——哪个量导致哪个量。",
}

# 6 paired items: family, instance, language (all dim3=0 under no_step3).
ITEMS = [
    {"family_id": "M1", "instance_id": "M1_001", "language": "en", "tier": 1},
    {"family_id": "M1", "instance_id": "M1_002", "language": "zh", "tier": 1},
    {"family_id": "M2", "instance_id": "M2_001", "language": "zh", "tier": 2},
    {"family_id": "M2", "instance_id": "M2_002", "language": "en", "tier": 2},
    {"family_id": "M3", "instance_id": "M3_002", "language": "zh", "tier": 3},
    {"family_id": "M4", "instance_id": "M4_002", "language": "en", "tier": 3},
]

MODEL_SPECS = {
    GPT4O_MODEL:    (lambda: OpenAIClient(GPT4O_MODEL),    1500, "OPENAI_API_KEY"),
    CLAUDE_MODEL:   (lambda: AnthropicClient(CLAUDE_MODEL), 1500, "ANTHROPIC_API_KEY"),
    DEEPSEEK_MODEL: (lambda: DeepSeekClient(DEEPSEEK_MODEL), 8000, "DEEPSEEK_API_KEY"),
}


def _load_done(path):
    done = set()
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            if line.strip():
                r = json.loads(line)
                done.add((r["instance_id"], r["model"], r["prompt_condition"]))
    return done


def build_condition_c(lang, problem_text):
    """no_step3 (4-step) scaffold, with the causal request appended to the problem."""
    problem_with_request = problem_text + CAUSAL_REQUEST[lang]
    full5 = build_math_prompt(lang, problem_with_request)   # 5-step scaffold + augmented problem
    return remove_step3(full5, lang=lang)                   # drop Step 3 -> 4-step scaffold


def run_all(models):
    bench_idx = load_bench()
    resolved = [resolve_item(i, bench_idx) for i in ITEMS]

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
        print(f"[resume] {len(done)} cell(s) already recorded — skipping them\n")

    completed, failed = 0, []
    out = open(OUT_JSONL, "a", encoding="utf-8")
    try:
        for item in resolved:
            print(f"=== {item['instance_id']} ({item['language']}, {item['domain']}) ===")
            prompt = build_condition_c(item["language"], item["problem"])
            for model_name, (client, max_tok) in clients.items():
                key = (item["instance_id"], model_name, "no_step3_causal_asked")
                if key in done:
                    print(f"  -- {model_name}: already done, skip"); continue
                print(f"  -> {model_name} no_step3_causal_asked")
                try:
                    resp = call_with_retry(lambda p=prompt, mt=max_tok: client.generate(p, 0.0, mt))
                except Exception as e:
                    print(f"     !! FAILED ({type(e).__name__}): {str(e)[:120]} — skip")
                    failed.append((key, f"{type(e).__name__}: {str(e)[:160]}")); continue
                sc = score(resp, item["gold_targets"])
                row = {**item, "model": model_name, "prompt_condition": "no_step3_causal_asked",
                       "prompt": prompt, "raw_response": resp, **sc, "source": "fresh_api"}
                out.write(json.dumps(row, ensure_ascii=False) + "\n"); out.flush()
                done.add(key); completed += 1
                print(f"     acc={sc['acc']}  (written)")
    finally:
        out.close()

    if os.path.exists(OUT_JSONL):
        rows = [json.loads(l) for l in open(OUT_JSONL, encoding="utf-8") if l.strip()]
        write_annotation_sheet(rows, OUT_CSV)

    print(f"\n{'='*60}")
    print(f"completed this run: {completed}   failed: {len(failed)}")
    print(f"JSONL now holds {len(_load_done(OUT_JSONL))} / {len(resolved)*len(MODEL_SPECS)} cells "
          f"(6 items × 3 models)")
    if failed:
        print("\nFAILED cells (re-run to fill — nothing re-billed):")
        for key, err in failed:
            print(f"  {key}  <- {err}")
    print("=" * 60)


def main():
    ap = argparse.ArgumentParser(description="dim3 demand control (no_step3 + in-question causal request)")
    ap.add_argument("--models", default=",".join(MODEL_SPECS))
    args = ap.parse_args()
    requested = [m.strip() for m in args.models.split(",") if m.strip()]
    unknown = [m for m in requested if m not in MODEL_SPECS]
    if unknown:
        raise SystemExit(f"unknown model(s): {unknown}. Known: {list(MODEL_SPECS)}")
    run_all(requested)


if __name__ == "__main__":
    main()
