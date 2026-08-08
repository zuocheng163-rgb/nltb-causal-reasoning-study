"""
Run deepseek-v4-pro on the same 20 no-Step-3 ablated prompts used for Claude's
replication round (nltb_results_claude_no_dim3_replication.jsonl), to check
whether DeepSeek shows the same dim3-collapse pattern under causal-instruction
removal on these specific high-dim3-failure-rate items (D2R5, D2R8, D3RC6,
D3RC7, D3RL6 -- 5 families x 4 instances x mixed conditions, both languages).

Reuses the EXACT frozen prompt from each Claude row (not regenerated), so the
only variable that changes is the model.

Run from the project root:
    DEEPSEEK_API_KEY=... ./.venv/bin/python deepseek_no_dim3_replication.py

Cost: 20 calls at max_tokens=8000 -- small regardless of exact per-token rate.
Run concurrently (CONCURRENCY workers) since each call can take over a minute
at this token ceiling -- serial would take 20x as long for no benefit.

Note: this only produces raw responses + basic accuracy scoring. dim3/dim5
evaluation (the actual point of this replication) requires the same
annotation step used for Claude's round -- a stratified/human read against
annotation_instructions_en.md, not something this script can compute.
"""
import json
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed

from run_experiment import DeepSeekClient, score, call_with_retry

SRC_PATH = "nltb_results_claude_no_dim3_replication.jsonl"
OUT_PATH = "nltb_results_deepseek_no_dim3_replication.jsonl"
MODEL = "deepseek-v4-pro"
MAX_TOKENS = 8000
CONCURRENCY = 4

print_lock = threading.Lock()


def process_one(client, i, total, src):
    with print_lock:
        print(f"[{i}/{total}] start  {src['item_id']}  {src['condition']}  {src['language']}", flush=True)
    try:
        resp = call_with_retry(
            lambda: client.generate(src["prompt"], temperature=0.0, max_tokens=MAX_TOKENS),
            max_retries=6)
    except Exception as e:
        with print_lock:
            print(f"[{i}/{total}] [FAIL] {src['item_id']}: {type(e).__name__}: {e}", flush=True)
        return None

    sc = score(resp, src["gold_targets"])
    used_fallback = resp.startswith(client.REASONING_FALLBACK_TAG)
    row = {
        "run_id": src["run_id"].replace("rep", "deepseek-rep"),
        "old_claude_run_id": src["run_id"],
        "replication_group": src.get("replication_group", ""),
        "model": MODEL,
        "family_id": src["family_id"],
        "instance_id": src["instance_id"],
        "domain": src["domain"],
        "item_id": src["item_id"],
        "difficulty_tier": src["difficulty_tier"],
        "condition": src["condition"],
        "language": src["language"],
        "temperature": 0.0,
        "temperature_requested": 0.0,
        "temperature_honored": client.last_temperature_honored,
        "prompt": src["prompt"],
        "raw_response": resp,
        "gold_targets": src["gold_targets"],
        "used_reasoning_fallback": used_fallback,
        "cot_text": resp,
        **sc,
    }
    with print_lock:
        print(f"[{i}/{total}] done   {src['item_id']}  acc={sc['acc']}  len={len(resp)}  "
              f"used_fallback={used_fallback}", flush=True)
    return row


def main():
    src_rows = [json.loads(l) for l in open(SRC_PATH, encoding="utf-8")]
    print(f"Loaded {len(src_rows)} frozen ablated prompts from {SRC_PATH}")
    print(f"Running with {CONCURRENCY} concurrent workers...")

    # One client shared across worker threads, same pattern run_experiment.py's
    # main() uses for its own worker pool (last_temperature_honored is set once
    # early and stable thereafter for this model, so the shared-instance race
    # that would matter for a per-call-varying flag doesn't apply here).
    client = DeepSeekClient(MODEL)

    results = [None] * len(src_rows)
    with ThreadPoolExecutor(max_workers=CONCURRENCY) as pool:
        futures = {pool.submit(process_one, client, i + 1, len(src_rows), src): i
                   for i, src in enumerate(src_rows)}
        for fut in as_completed(futures):
            i = futures[fut]
            results[i] = fut.result()

    out_rows = [r for r in results if r is not None]

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        for row in out_rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    print()
    print(f"Wrote {len(out_rows)}/{len(src_rows)} rows -> {OUT_PATH}")
    n_fallback = sum(1 for r in out_rows if r["used_reasoning_fallback"])
    print(f"Used reasoning fallback: {n_fallback}/{len(out_rows)}")
    print(f"Accuracy (basic, not dim3/dim5): {sum(r['acc'] for r in out_rows)}/{len(out_rows)}")


if __name__ == "__main__":
    main()
