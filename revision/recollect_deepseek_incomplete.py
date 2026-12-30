#!/usr/bin/env python3
"""
Re-collect DeepSeek responses that never reached a committed final answer.

  python recollect_deepseek_incomplete.py                 list targets, no API calls
  python recollect_deepseek_incomplete.py --run --limit 3 trial calls
  python recollect_deepseek_incomplete.py --run           all targets; safe to re-run after an interruption
  python recollect_deepseek_incomplete.py --merge         write *_recollected.jsonl; source files stay untouched

--run needs DEEPSEEK_API_KEY in the environment.
--include-dangling also targets answer lines cut off right after "=".
"""
import argparse
import json
import os
import re
import threading
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed

from run_experiment import DeepSeekClient, call_with_retry, contamination_flags, iter_items, score

MODEL = "deepseek-v4-pro"
SOURCES = {
    "main": ("nltb_results_deepseek_full768_backfilled.jsonl", "nltb_results_deepseek_full768_recollected.jsonl"),
    "defect3": ("nltb_results_defect3_regen_scored.jsonl", "nltb_results_defect3_regen_scored_recollected.jsonl"),
}
LOG_PATH = "deepseek_recollect_log.jsonl"
BENCHMARK_PATH = "nltb_v3.0.json"
ANSWER_LINE = re.compile(r"(?m)^[\s*#>`_$]*FINAL\s*ANSWER\**\s*[:：]\s*\**\s*\S.*", re.I)
HUMAN_FIELDS = ("rcs", "cfs", "con", "fpf", "error_primary")
OVERRIDE_FIELDS = ("acc_human_override", "acc_auto", "acc_override_reason")


def is_complete(text, strict_dangling=False):
    text = (text or "").rstrip()
    matches = list(ANSWER_LINE.finditer(text))
    if not matches or len(text) - matches[-1].start() > 400 or text[matches[-1].end():].strip(" *`$\n"):
        return False
    return not (strict_dangling and matches[-1].group().rstrip(" *`$").endswith("="))


def load(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def find_targets(include_dangling):
    return [(corpus, row) for corpus, (src, _) in SOURCES.items() for row in load(src)
            if row["model"] == MODEL and not is_complete(row["raw_response"], include_dangling)]


def collect(client, corpus, row, max_tokens):
    resp = call_with_retry(lambda: client.chat.completions.create(
        model=MODEL, max_tokens=max_tokens, temperature=0.0,
        messages=[{"role": "user", "content": row["prompt"]}]))
    choice = resp.choices[0]
    content = choice.message.content or ""
    return {
        "corpus": corpus, "run_id": row["run_id"], "item_id": row["item_id"], "language": row["language"],
        "ts": time.time(), "model_returned": resp.model, "finish_reason": choice.finish_reason,
        "max_tokens": max_tokens, "completion_tokens": resp.usage.completion_tokens if resp.usage else None,
        "content": content, "reasoning_content": getattr(choice.message, "reasoning_content", None) or "",
        "complete": is_complete(content, strict_dangling=True),
    }


def run(args, client=None):
    done = {(r["corpus"], r["run_id"]) for r in load(LOG_PATH) if r["complete"]}
    todo = [(c, r) for c, r in find_targets(args.include_dangling) if (c, r["run_id"]) not in done]
    if args.limit:
        todo = todo[:args.limit]
    print(f"{len(done)} already complete, {len(todo)} to call")
    client = client or DeepSeekClient(MODEL)._c
    lock, tally = threading.Lock(), Counter()
    with ThreadPoolExecutor(args.concurrency) as pool, open(LOG_PATH, "a", encoding="utf-8") as log:
        futures = {pool.submit(collect, client, c, r, args.max_tokens): r for c, r in todo}
        for n, fut in enumerate(as_completed(futures), 1):
            row = futures[fut]
            try:
                rec = fut.result()
            except Exception as e:
                tally["failed"] += 1
                print(f"[{n}/{len(todo)}] {row['item_id']} {row['language']} FAILED {type(e).__name__}", flush=True)
                continue
            with lock:
                log.write(json.dumps(rec, ensure_ascii=False) + "\n")
                log.flush()
            tally["complete" if rec["complete"] else "incomplete"] += 1
            tally["completion_tokens"] += rec["completion_tokens"] or 0
            print(f"[{n}/{len(todo)}] {row['item_id']} {row['language']} finish={rec['finish_reason']} "
                  f"complete={rec['complete']} tokens={rec['completion_tokens']}", flush=True)
    print(dict(tally))


def merge():
    with open(BENCHMARK_PATH, encoding="utf-8") as f:
        irrelevant = {v["id"]: v.get("irrelevant_vars", []) for _, _, v in iter_items(json.load(f))}
    latest = {(r["corpus"], r["run_id"]): r for r in load(LOG_PATH) if r["complete"]}
    for corpus, (src, out) in SOURCES.items():
        rows, replaced, flips = load(src), 0, Counter()
        for row in rows:
            rec = latest.get((corpus, row["run_id"])) if row["model"] == MODEL else None
            if rec is None:
                continue
            old_acc, text = row["acc"], rec["content"]
            row.update(raw_response=text, cot_text=text, ts=rec["ts"], **score(text, row["gold_targets"]))
            flags = contamination_flags(text, irrelevant[row["item_id"]]) if row["noise"] == "distractor" else (None,) * 3
            row["con_flag_answer"], row["con_flag_reasoning"], row["con_pre_flag"] = flags
            # Human scores and overrides describe the replaced response, so they cannot carry over.
            row.update({k: None for k in HUMAN_FIELDS if k in row})
            for k in OVERRIDE_FIELDS:
                row.pop(k, None)
            row.update(recollected=True, recollect_max_tokens=rec["max_tokens"], recollect_acc_before=old_acc)
            replaced += 1
            flips[f"{old_acc}->{row['acc']}"] += 1
        with open(out, "w", encoding="utf-8") as f:
            f.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
        ds = [r for r in rows if r["model"] == MODEL]
        left = sum(not is_complete(r["raw_response"]) for r in ds)
        print(f"{corpus}: replaced {replaced}, acc {dict(flips)}, still incomplete {left}, "
              f"accuracy {sum(r['acc'] for r in ds)}/{len(ds)} -> {out}")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--run", action="store_true")
    p.add_argument("--merge", action="store_true")
    p.add_argument("--limit", type=int, default=0)
    p.add_argument("--concurrency", type=int, default=4)
    p.add_argument("--max-tokens", type=int, default=20000)
    p.add_argument("--include-dangling", action="store_true")
    args = p.parse_args()
    if args.run:
        run(args)
    if args.merge:
        merge()
    if not (args.run or args.merge):
        targets = find_targets(args.include_dangling)
        print(f"{len(targets)} targets: {dict(Counter(c for c, _ in targets))} (no API calls made)")


if __name__ == "__main__":
    main()
