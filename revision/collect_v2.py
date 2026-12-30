#!/usr/bin/env python3
"""
Two collections for the revised study.

  gpt4o768  GPT-4o on the corrected 768-item benchmark, with the same unified
            Group C prompt that Claude and DeepSeek received.
  causal96  All 96 instances (standard surface; 48 en, 48 zh), with and without the
            causal-statement step, for three models: 96 x 2 x 3 = 576 calls.

  python collect_v2.py                               check the plan, no API calls
  python collect_v2.py --run gpt4o768 --limit 3      trial calls
  python collect_v2.py --run gpt4o768                all; safe to re-run after an interruption
  python collect_v2.py --run causal96 --model gpt-4o one model at a time (optional)
  python collect_v2.py --sheets                      blinded rating sheets for causal96

Keys are read from OPENAI_API_KEY, ANTHROPIC_API_KEY and DEEPSEEK_API_KEY; only those
for the selected models are needed. All calls use MAX_TOKENS, so no model has a smaller limit.
"""
import argparse
import csv
import json
import os
import random
import re
import threading
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed

from run_experiment import (AnthropicClient, DeepSeekClient, OpenAIClient, build_prompt, call_with_retry,
                            contamination_flags, run_id_for, score)
from unified_20item_ablation import remove_step3

BENCH = "nltb_v3.0.json"
GPT, CLAUDE, DEEPSEEK = "gpt-4o", "claude-opus-4-8", "deepseek-v4-pro"
CLIENTS = {GPT: OpenAIClient, CLAUDE: AnthropicClient, DEEPSEEK: DeepSeekClient}
MAX_TOKENS = 16000
OUT = {"gpt4o768": "v2_gpt4o_full768.jsonl", "causal96": "v2_causal96_ablation.jsonl"}
CORPORA = {
    CLAUDE: ("nltb_results_claude_full768.jsonl", "nltb_results_defect3_regen_scored.jsonl"),
    DEEPSEEK: ("nltb_results_deepseek_full768_recollected.jsonl", "nltb_results_defect3_regen_scored_recollected.jsonl"),
}

# The causal96 question must not itself ask for the behavior being measured.
REWRITES = {
    "D1F3": {"en": (", and state explicitly which quantity is the cause and which is the effect.", "."),
             "zh": ("，并明确指出哪个量是原因、哪个量是结果。", "。")},
    "D2R3": {"en": (", and state which quantity is the cause and which is the effect.", "."),
             "zh": ("，并指出哪个量是原因、哪个量是结果。", "。")},
    "D3RC8": {"en": ("(a) Find the time constant τ. (b) Find the capacitor voltage two time constants after the switch is closed (t = 2τ).",
                     "Two time constants after the switch is closed (t = 2τ), find the voltage across the capacitor."),
              "zh": ("(a) 求时间常数 τ。(b) 求电路接通后经过两个时间常数（t = 2τ）时电容两端的电压。",
                     "经过两个时间常数（t = 2τ）后，求电容两端的电压。")},
    "D3RL8": {"en": ("(a) Find the time constant τ. (b) Find the inductor current two time constants after the switch is closed (t = 2τ).",
                     "Two time constants later (t = 2τ), find the inductor current."),
              "zh": ("(a) 求时间常数 τ。(b) 求开关闭合后两个时间常数（t = 2τ）时的电感电流。",
                     "经过两个时间常数（t = 2τ），求电感电流。")},
}
FLAGS = {"D2R5": "gear radii not given", "D1F6": "fuel mass ambiguous (distractor items)",
         "D1F7": "question hints at causation", "D2R7": "question hints at causation"}
SHEET_FIELDS = ["blind_id", "language", "item_problem", "model_response", "dim3_lenient", "dim3_strict",
                "dim4_parsimony", "notes"]


def load(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def job(exp, model, inst, item_id, condition, prompt_condition, lang, problem, prompt, gold, irrelevant):
    return {"experiment": exp, "run_id": run_id_for(model, f"v2|{exp}|{item_id}|{condition}", prompt_condition, lang, 0),
            "model": model, "family_id": inst["family_id"], "instance_id": inst["instance_id"],
            "domain": inst["domain"], "difficulty_tier": inst["difficulty_tier"], "item_id": item_id,
            "condition": condition, "language": lang, "prompt_group": "C", "prompt_condition": prompt_condition,
            "repeat_index": 0, "problem": problem, "prompt": prompt, "gold_targets": gold,
            "irrelevant_vars": irrelevant, "item_flag": FLAGS.get(inst["family_id"])}


def plan_gpt4o768(bench):
    return [job("gpt4o768", GPT, i, v["id"], cond, "standard", lang, v[lang],
                build_prompt("C", lang, v[lang], i["domain"]), i["gold_targets"], v.get("irrelevant_vars", []))
            for i in bench for cond, v in i["variants"].items() for lang in ("en", "zh")]


def causal_item(inst, lang):
    text, gold = inst["variants"]["standard"][lang], inst["gold_targets"]
    if inst["family_id"] in REWRITES:
        old, new = REWRITES[inst["family_id"]][lang]
        if text.count(old) != 1:
            raise ValueError(f"rewrite does not match {inst['instance_id']} {lang}")
        text = text.replace(old, new)
        gold = [{k: v for k, v in g.items() if k != "causal_requirement"} for g in gold]
    return text, gold


def plan_causal96(bench):
    families = sorted({i["family_id"] for i in bench})
    jobs = []
    for i in bench:
        n = families.index(i["family_id"]) + int(i["instance_id"].rsplit("_", 1)[1])
        lang = "en" if n % 2 else "zh"
        text, gold = causal_item(i, lang)
        full = build_prompt("C", lang, text, i["domain"])
        for name, prompt in (("standard", full), ("no_step3", remove_step3(full, lang))):
            jobs += [job("causal96", m, i, i["variants"]["standard"]["id"], "standard", name, lang, text, prompt, gold, [])
                     for m in CLIENTS]
    return jobs


def request(client, model, prompt):
    """Return (text, stop reason, output tokens, model name reported by the API)."""
    messages = [{"role": "user", "content": prompt}]
    if model == CLAUDE:
        r = client.messages.create(model=model, max_tokens=MAX_TOKENS, messages=messages)
        text = "".join(b.text for b in r.content if getattr(b, "type", "") == "text")
        return text, r.stop_reason, r.usage.output_tokens, r.model
    r = client.chat.completions.create(model=model, max_tokens=MAX_TOKENS, temperature=0.0, messages=messages)
    return r.choices[0].message.content or "", r.choices[0].finish_reason, r.usage.completion_tokens, r.model


def collect(client, j):
    text, stop, tokens, reported = call_with_retry(lambda: request(client, j["model"], j["prompt"]))
    row = {**j, "ts": time.time(), "model_returned": reported, "stop_reason": stop, "output_tokens": tokens,
           "max_tokens": MAX_TOKENS, "temperature": None if j["model"] == CLAUDE else 0.0,
           "complete": stop in ("stop", "end_turn") and bool(re.search(r"FINAL\s*ANSWER", text, re.I)),
           "raw_response": text, **score(text, j["gold_targets"])}
    if j["condition"].startswith("distractor"):
        row["con_flag_answer"], row["con_flag_reasoning"], row["con_pre_flag"] = contamination_flags(text, j["irrelevant_vars"])
    return row


def run(exp, jobs, args, clients=None):
    done = {r["run_id"] for r in load(OUT[exp])}
    todo = [j for j in jobs if j["run_id"] not in done and (not args.model or j["model"] == args.model)]
    if args.limit:
        todo = todo[:args.limit]
    print(f"{exp}: {len(done)} done, {len(todo)} to call")
    clients = clients or {m: CLIENTS[m](m)._c for m in {j["model"] for j in todo}}
    tally, lock = Counter(), threading.Lock()
    with ThreadPoolExecutor(args.concurrency) as pool, open(OUT[exp], "a", encoding="utf-8") as out:
        futures = {pool.submit(collect, clients[j["model"]], j): j for j in todo}
        for n, fut in enumerate(as_completed(futures), 1):
            j = futures[fut]
            label = f"[{n}/{len(todo)}] {j['model']} {j['item_id']} {j['language']} {j['prompt_condition']}"
            try:
                row = fut.result()
            except Exception as e:
                tally["failed"] += 1
                print(f"{label} FAILED {type(e).__name__}", flush=True)
                continue
            with lock:
                out.write(json.dumps(row, ensure_ascii=False) + "\n")
                out.flush()
            tally["complete" if row["complete"] else "incomplete"] += 1
            tally["output_tokens"] += row["output_tokens"]
            print(f"{label} acc={row['acc']} stop={row['stop_reason']} tokens={row['output_tokens']}", flush=True)
    print(dict(tally))


def check(plans):
    gpt, causal = plans["gpt4o768"], plans["causal96"]
    print(f"gpt4o768: {len(gpt)} calls, {len({j['run_id'] for j in gpt})} unique")
    key = lambda r: (r["instance_id"], r["condition"], r["language"])
    want = {key(j): j["prompt"] for j in gpt}
    for model, paths in CORPORA.items():
        have = {}
        for path in paths:
            have.update({key(r): r["prompt"] for r in load(path) if r["model"] == model})
        print(f"  prompts identical to {model} (main corpus + Defect 3 re-run): "
              f"{sum(have.get(k) == p for k, p in want.items())}/{len(want)}")
    print(f"causal96: {len(causal)} calls, {len({j['run_id'] for j in causal})} unique")
    one = [j for j in causal if j["model"] == GPT and j["prompt_condition"] == "standard"]
    print("  languages", dict(Counter(j["language"] for j in one)),
          "| domain x language", dict(Counter((j["domain"], j["language"]) for j in one)))
    leaks = [j["instance_id"] for j in one if re.search(r"\bcause|effect\b|原因|结果|\(a\)", j["problem"])]
    print("  questions still asking for causation or a separate time constant:", leaks or "none")


def sheets(second_fraction):
    rows = load(OUT["causal96"])
    if len(rows) != 576:
        raise SystemExit(f"causal96 has {len(rows)}/576 responses; finish the collection first")
    names = {"A": "v2_causal96_rater_A.csv", "B": "v2_causal96_rater_B.csv", "key": "v2_causal96_KEY_do_not_open.csv"}
    if any(os.path.exists(p) for p in names.values()):
        raise SystemExit("rating sheets already exist; move them first so that ratings are not overwritten")
    blank = [r for r in rows if not r["raw_response"].strip()]
    for r in blank:
        print(f"left out, empty response: {r['model']} {r['instance_id']} {r['prompt_condition']} ({r['stop_reason']})")
    incomplete = {r["instance_id"] for r in blank}
    rows = [r for r in rows if r["raw_response"].strip()]
    rng = random.Random(20261227)
    rng.shuffle(rows)
    for n, r in enumerate(rows, 1):
        r["blind_id"] = f"R{n:03d}"
    # Rater B gets whole instances, so both prompts and all models stay paired.
    strata = {}
    for r in rows:
        strata.setdefault((r["domain"], r["language"]), set()).add(r["instance_id"])
    chosen = set()
    for ids in (sorted(strata[k]) for k in sorted(strata)):
        chosen.update(rng.sample([i for i in ids if i not in incomplete], round(len(ids) * second_fraction)))
    second = [r for r in rows if r["instance_id"] in chosen]
    rng.shuffle(second)
    for name, subset in (("A", rows), ("B", second)):
        with open(names[name], "x", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, SHEET_FIELDS)
            w.writeheader()
            w.writerows({"blind_id": r["blind_id"], "language": r["language"], "item_problem": r["problem"],
                         "model_response": r["raw_response"]} for r in subset)
        print(f"{names[name]}: {len(subset)} rows")
    with open(names["key"], "x", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, ["blind_id", "run_id", "model", "prompt_condition", "instance_id"], extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--run", choices=list(OUT))
    p.add_argument("--model", choices=list(CLIENTS))
    p.add_argument("--limit", type=int, default=0)
    p.add_argument("--concurrency", type=int, default=8)
    p.add_argument("--sheets", action="store_true")
    p.add_argument("--second-fraction", type=float, default=1 / 3)
    args = p.parse_args()
    if args.sheets:
        return sheets(args.second_fraction)
    with open(BENCH, encoding="utf-8") as f:
        bench = json.load(f)["families"]
    plans = {"gpt4o768": plan_gpt4o768(bench), "causal96": plan_causal96(bench)}
    if args.run:
        return run(args.run, plans[args.run], args)
    check(plans)


if __name__ == "__main__":
    main()
