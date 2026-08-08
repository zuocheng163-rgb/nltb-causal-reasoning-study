#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PHYSICS replication of the dim3 DEMAND control (mirrors math_dim3_demand_probe.py).

Question: does the physics no_step3 dim3 collapse survive when the QUESTION itself
asks for the causal relationship? Two conditions per item, run fresh for a clean
internal paired comparison:

  no_step3              -> 4-step scaffold, nothing asks for causation  (baseline)
  no_step3_causal_asked -> 4-step scaffold + in-question causal request  (condition C)

If C recovers dim3 to ~standard, the physics collapse is a DEMAND artifact too
(models articulate causation on request, whether from scaffold or question), not a
capability loss — matching the math result (17%->100%).

8 canonical items: one Tier-1 + one Tier-4 per domain (D1 linear, D2 rotational,
D3-RC, D3-RL), balanced 4 en / 4 zh. Three models, temperature 0. Uses the
domain-aware physics scaffold (run_experiment.build_prompt) and remove_step3 from
the physics ablation — nltb_v3.0.json is read-only.

RESILIENCE: appends+flushes per cell, auto-resumes, tolerates per-model failure,
--models runs a subset. Live API calls — run BY THE USER with the keys set.

    python physics_dim3_demand_probe.py
    python physics_dim3_demand_probe.py --models gpt-4o,deepseek-v4-pro

Outputs: physics_dim3_demand_probe_results.jsonl / _blank.csv
"""

import argparse, json, os
from run_experiment import (
    AnthropicClient, DeepSeekClient, OpenAIClient, build_prompt, call_with_retry, score,
)
from unified_20item_ablation import (
    GPT4O_MODEL, CLAUDE_MODEL, DEEPSEEK_MODEL, load_bench, resolve_item, remove_step3,
)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_JSONL = os.path.join(HERE, "physics_dim3_demand_probe_results.jsonl")
OUT_CSV = os.path.join(HERE, "physics_dim3_demand_probe_blank.csv")

CAUSAL_REQUEST = {
    "en": (" In addition to the numerical answer, explicitly state the causal "
           "relationship — which quantity causes which."),
    "zh": "除数值答案外，请明确说明其中的因果关系——哪个量导致哪个量。",
}

# One Tier-1 + one Tier-4 per domain, balanced 4 en / 4 zh.
ITEMS = [
    {"family_id": "D1F1",  "instance_id": "D1F1_001",  "language": "en", "tier": 1},
    {"family_id": "D1F8",  "instance_id": "D1F8_001",  "language": "zh", "tier": 4},
    {"family_id": "D2R1",  "instance_id": "D2R1_001",  "language": "en", "tier": 1},
    {"family_id": "D2R8",  "instance_id": "D2R8_001",  "language": "zh", "tier": 4},
    {"family_id": "D3RC1", "instance_id": "D3RC1_001", "language": "en", "tier": 1},
    {"family_id": "D3RC8", "instance_id": "D3RC8_001", "language": "zh", "tier": 4},
    {"family_id": "D3RL1", "instance_id": "D3RL1_001", "language": "en", "tier": 1},
    {"family_id": "D3RL8", "instance_id": "D3RL8_001", "language": "zh", "tier": 4},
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
    """Return {condition: prompt}. Physics 5-step scaffold, then Step 3 removed;
    condition C additionally appends the causal request to the problem text."""
    lang, dom = item["language"], item["domain"]
    base5 = build_prompt("C", lang, item["problem"], domain=dom)
    c5 = build_prompt("C", lang, item["problem"] + CAUSAL_REQUEST[lang], domain=dom)
    return {
        "no_step3": remove_step3(base5, lang=lang),
        "no_step3_causal_asked": remove_step3(c5, lang=lang),
    }


def _write_sheet(rows, path):
    import csv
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
                        "item_problem": r["problem"],
                        "gold_causal_chain": r.get("gold_causal_chain", "") + f"  [gold: {gold}]",
                        "model_response": r["raw_response"],
                        "dim1_object": "", "dim2_causalvars": "", "dim3_direction": "",
                        "dim4_deconfound": "", "dim5_chain": "", "con": "", "fpf": "",
                        "error_primary": "", "notes": ""})
    print(f"wrote {len(rows)} rows -> {path}")


def run_all(models):
    bench_idx = load_bench()
    resolved = []
    for it in ITEMS:
        r = resolve_item(it, bench_idx)
        r["gold_causal_chain"] = bench_idx[(it["family_id"], it["instance_id"])].get(
            "gold_causal_chain" if it["language"] == "en" else "gold_causal_chain_zh", "")
        resolved.append(r)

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
