#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
dim4 DEMAND control — does the redundant recomputation (M5) survive when the
QUESTION explicitly instructs the model to use only necessary variables?

Symmetric partner to math_dim3_demand_probe.py. M5 showed models reflexively
recompute the already-given bonus as base×rate (dim4 fail) even though nothing
asked them to. This probe places an explicit PARSIMONY instruction in the
question text and re-runs the 5 M5 items, on BOTH scaffolds, so each has its
existing human-annotated baseline:

  standard_parsimony   vs  standard  (baseline dim4 = 40%)
  no_step3_parsimony   vs  no_step3  (baseline dim4 = 13%)

Interpretation:
  - dim4 recovers (recomputation stops) -> dim4 is DEMAND-SENSITIVE, like dim3:
    models over-compute only when not told otherwise.
  - dim4 stays low (they keep recomputing despite the instruction) -> the
    redundant recomputation is a genuine reflex that resists explicit instruction
    — a stronger parsimony deficit.

The instruction is a GENERAL parsimony demand, deliberately NOT "do not recompute
the bonus" (which would spoon-feed the specific answer). dim4 is still scored by
the strict rule (MATH_RUBRIC_NOTES.md §6): any base×rate computation = 0.

RESILIENCE: appends+flushes per cell, auto-resumes, tolerates per-model failure,
--models runs a subset (same pattern as the other probes).

IMPORTANT: live API calls — run BY THE USER with the relevant keys set.

    python math_dim4_demand_probe.py
    python math_dim4_demand_probe.py --models gpt-4o,deepseek-v4-pro

Outputs:
    math_dim4_demand_probe_results.jsonl
    math_dim4_demand_probe_blank.csv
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
OUT_JSONL = os.path.join(HERE, "math_dim4_demand_probe_results.jsonl")
OUT_CSV = os.path.join(HERE, "math_dim4_demand_probe_blank.csv")

# In-question parsimony instruction (general — not "don't recompute the bonus").
PARSIMONY = {
    "en": (" Use only the variables that are necessary to answer the question, "
           "and do not perform any calculation that is not required."),
    "zh": "只使用回答问题所必需的变量，不要进行任何非必需的计算。",
}

# The 5 M5 items (same as the dim4 probe), 3 en / 2 zh.
_LANGS = ["en", "zh", "en", "zh", "en"]
ITEMS = [{"family_id": "M5", "instance_id": f"M5_{i:03d}",
          "language": _LANGS[i - 1], "tier": 3}
         for i in range(1, 6)]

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


def build_prompts(lang, problem_text):
    """Return {condition: prompt}. Parsimony instruction appended to the problem;
    standard = 5-step scaffold, no_step3 = same with Step 3 removed."""
    augmented = problem_text + PARSIMONY[lang]
    full5 = build_math_prompt(lang, augmented)
    return {
        "standard_parsimony": full5,
        "no_step3_parsimony": remove_step3(full5, lang=lang),
    }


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
            prompts = build_prompts(item["language"], item["problem"])
            for model_name, (client, max_tok) in clients.items():
                for cond_name, prompt in prompts.items():
                    key = (item["instance_id"], model_name, cond_name)
                    if key in done:
                        print(f"  -- {model_name} {cond_name}: already done, skip"); continue
                    print(f"  -> {model_name} {cond_name}")
                    try:
                        resp = call_with_retry(lambda p=prompt, mt=max_tok: client.generate(p, 0.0, mt))
                    except Exception as e:
                        print(f"     !! FAILED ({type(e).__name__}): {str(e)[:120]} — skip")
                        failed.append((key, f"{type(e).__name__}: {str(e)[:160]}")); continue
                    sc = score(resp, item["gold_targets"])
                    row = {**item, "model": model_name, "prompt_condition": cond_name,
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
    print(f"JSONL now holds {len(_load_done(OUT_JSONL))} / {len(resolved)*len(MODEL_SPECS)*2} cells "
          f"(5 items × 3 models × 2 scaffolds)")
    if failed:
        print("\nFAILED cells (re-run to fill — nothing re-billed):")
        for key, err in failed:
            print(f"  {key}  <- {err}")
    print("=" * 60)


def main():
    ap = argparse.ArgumentParser(description="dim4 demand control (parsimony instruction in the question)")
    ap.add_argument("--models", default=",".join(MODEL_SPECS))
    args = ap.parse_args()
    requested = [m.strip() for m in args.models.split(",") if m.strip()]
    unknown = [m for m in requested if m not in MODEL_SPECS]
    if unknown:
        raise SystemExit(f"unknown model(s): {unknown}. Known: {list(MODEL_SPECS)}")
    run_all(requested)


if __name__ == "__main__":
    main()
