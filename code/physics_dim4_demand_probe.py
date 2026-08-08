#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PHYSICS replication of the dim4 DEMAND control (mirrors math_dim4_demand_probe.py).

The physics dim4 (variable-parsimony) failure is τ-over-derivation: models compute
the time constant τ = R·C (or L/R) on RC/RL items where it is redundant. This probe
adds an explicit in-question parsimony instruction and re-runs the τ-trap items,
comparing to the baseline (standard 5-step scaffold, no instruction):

  standard            -> baseline (physics Group-C 5-step prompt)
  standard_parsimony  -> same + "use only necessary variables, do not compute
                         anything not required"

If dim4 recovers (τ computation stops), physics dim4 is DEMAND-sensitive like math
dim4 (40%->80%, 13%->93%). dim4 scored by the τ-necessity rule
(annotation_instructions_en.md §dim4): computing τ when it is given (t=τ items) or
not needed (t=2τ / steady state) = 0.

6 τ-trap items — τ is given or not needed in every one:
  D3RC4/D3RL4 : find X at t=τ   (τ value stated in the problem)
  D3RC5/D3RL5 : discharge at t=τ (τ value stated)
  D3RC6/D3RL6 : find X at t=2τ  (τ value never needed — fixed 1-e^-2 factor)
Excluded on purpose: D3RC3/D3RL3 (τ IS the answer) and D3RC8/D3RL8 (τ asked as
sub-part a) — computing τ is legitimate there.

Balanced 3 en / 3 zh, three models, temperature 0. Read-only on nltb_v3.0.json.
RESILIENCE / usage identical to the other probes.

    python physics_dim4_demand_probe.py
    python physics_dim4_demand_probe.py --models gpt-4o,deepseek-v4-pro

Outputs: physics_dim4_demand_probe_results.jsonl / _blank.csv
"""

import argparse, json, os, csv
from run_experiment import (
    AnthropicClient, DeepSeekClient, OpenAIClient, build_prompt, call_with_retry, score,
)
from unified_20item_ablation import (
    GPT4O_MODEL, CLAUDE_MODEL, DEEPSEEK_MODEL, load_bench, resolve_item,
)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_JSONL = os.path.join(HERE, "physics_dim4_demand_probe_results.jsonl")
OUT_CSV = os.path.join(HERE, "physics_dim4_demand_probe_blank.csv")

PARSIMONY = {
    "en": (" Use only the variables that are necessary to answer the question, "
           "and do not perform any calculation that is not required."),
    "zh": "只使用回答问题所必需的变量，不要进行任何非必需的计算。",
}

# τ-trap items: τ is given (t=τ) or not needed (t=2τ) in every one.
ITEMS = [
    {"family_id": "D3RC4", "instance_id": "D3RC4_001", "language": "en", "tier": 2},
    {"family_id": "D3RC5", "instance_id": "D3RC5_001", "language": "zh", "tier": 2},
    {"family_id": "D3RC6", "instance_id": "D3RC6_001", "language": "en", "tier": 3},
    {"family_id": "D3RL4", "instance_id": "D3RL4_001", "language": "zh", "tier": 2},
    {"family_id": "D3RL5", "instance_id": "D3RL5_001", "language": "en", "tier": 2},
    {"family_id": "D3RL6", "instance_id": "D3RL6_001", "language": "zh", "tier": 3},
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


def build_conditions(item):
    lang, dom = item["language"], item["domain"]
    return {
        "standard": build_prompt("C", lang, item["problem"], domain=dom),
        "standard_parsimony": build_prompt("C", lang, item["problem"] + PARSIMONY[lang], domain=dom),
    }


def _write_sheet(rows, path):
    cols = ["annotator", "run_id", "model", "prompt_condition", "language", "family_id",
            "instance_id", "tier", "domain", "item_problem", "gold_causal_chain",
            "model_response", "dim1_object", "dim2_causalvars", "dim3_direction",
            "dim4_deconfound", "dim5_chain", "con", "fpf", "error_primary", "notes"]
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader()
        for i, r in enumerate(rows):
            gold = "; ".join(f"{t['key']} = {t['value']} {t['unit']}" for t in r["gold_targets"])
            w.writerow({"annotator": "YOUR_INITIALS",
                        "run_id": f"{r['model']}-{r['instance_id']}-{r['prompt_condition']}-{r['language']}-{i}",
                        "model": r["model"], "prompt_condition": r["prompt_condition"],
                        "language": r["language"], "family_id": r["family_id"],
                        "instance_id": r["instance_id"], "tier": r["tier"], "domain": r["domain"],
                        "item_problem": r["problem"], "gold_causal_chain": f"[gold: {gold}]",
                        "model_response": r["raw_response"],
                        "dim1_object": "", "dim2_causalvars": "", "dim3_direction": "",
                        "dim4_deconfound": "", "dim5_chain": "", "con": "", "fpf": "",
                        "error_primary": "", "notes": ""})
    print(f"wrote {len(rows)} rows -> {path}")


def run_all(models):
    bench_idx = load_bench()
    resolved = [resolve_item(it, bench_idx) for it in ITEMS]

    clients = {}
    for m in models:
        factory, max_tok, env_key = MODEL_SPECS[m]
        if not os.environ.get(env_key):
            print(f"[skip] {m}: {env_key} not set"); continue
        clients[m] = (factory(), max_tok)
    if not clients:
        raise SystemExit("no runnable models")

    done = _load_done(OUT_JSONL)
    if done:
        print(f"[resume] {len(done)} cell(s) already recorded — skipping\n")

    completed, failed = 0, []
    out = open(OUT_JSONL, "a", encoding="utf-8")
    try:
        for item in resolved:
            print(f"=== {item['instance_id']} ({item['language']}, T{item['tier']}, {item['domain']}) ===")
            conds = build_conditions(item)
            for model_name, (client, max_tok) in clients.items():
                for cond_name, prompt in conds.items():
                    key = (item["instance_id"], model_name, cond_name)
                    if key in done:
                        print(f"  -- {model_name} {cond_name}: skip (done)"); continue
                    print(f"  -> {model_name} {cond_name}")
                    try:
                        resp = call_with_retry(lambda p=prompt, mt=max_tok: client.generate(p, 0.0, mt))
                    except Exception as e:
                        print(f"     !! FAILED ({type(e).__name__}): {str(e)[:120]}")
                        failed.append((key, str(e)[:160])); continue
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
        _write_sheet(rows, OUT_CSV)
    print(f"\ncompleted this run: {completed}   failed: {len(failed)}")
    if failed:
        for key, err in failed:
            print(f"  FAILED {key} <- {err}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", default=",".join(MODEL_SPECS))
    args = ap.parse_args()
    req = [m.strip() for m in args.models.split(",") if m.strip()]
    unknown = [m for m in req if m not in MODEL_SPECS]
    if unknown:
        raise SystemExit(f"unknown model(s): {unknown}")
    run_all(req)


if __name__ == "__main__":
    main()
