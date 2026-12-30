#!/usr/bin/env python3
"""Response length per model from the stored data (no API calls).

Visible length = characters of the response text the scorer saw, by language, because token counts
use different tokenizers. Output tokens as reported by each API exist for all three models only in
the causal-step ablation; DeepSeek's count includes its separate reasoning text.
Writes v2_response_lengths.json.
"""
import json
import statistics as st

from collect_v2 import OUT, load
from recompute_accuracy import corpora

TAG = "[DEEPSEEK_REASONING_FALLBACK"


def q(v):
    v = sorted(v)
    a, m, b = st.quantiles(v, n=4, method="inclusive")
    return {"n": len(v), "median": m, "q1": a, "q3": b, "min": v[0], "max": v[-1]}


def main():
    out = {"accuracy_corpus_chars": {}, "ablation": {}}
    for model, (_, rows) in corpora().items():
        texts = [(r["language"], r["raw_response"] or "") for r in rows]
        shown = [(l, t) for l, t in texts if t.strip() and not t.startswith(TAG)]
        out["accuracy_corpus_chars"][model] = {
            "rows": len(rows), "no_visible_answer_text": len(texts) - len(shown),
            **{l: q([len(t) for x, t in shown if x == l]) for l in ("en", "zh")}}
    abl = load(OUT["causal96"])
    for model in sorted({r["model"] for r in abl}):
        for cond in sorted({r["prompt_condition"] for r in abl}):
            rs = [r for r in abl if r["model"] == model and r["prompt_condition"] == cond]
            full = [r for r in rs if (r["raw_response"] or "").strip()]
            out["ablation"][f"{model}|{cond}"] = {
                "empty": len(rs) - len(full), "tokens": q([r["output_tokens"] for r in rs]),
                "tokens_nonempty": q([r["output_tokens"] for r in full]),
                "over_1500_tokens": sum(r["output_tokens"] > 1500 for r in rs),
                **{l: q([len(r["raw_response"]) for r in full if r["language"] == l]) for l in ("en", "zh")},
                "tokens_per_visible_char_en": round(sum(r["output_tokens"] for r in full if r["language"] == "en") / sum(len(r["raw_response"]) for r in full if r["language"] == "en"), 3)}
        rs = [r for r in abl if r["model"] == model]
        out["ablation"][f"{model}|both"] = {"tokens": q([r["output_tokens"] for r in rs]),
                                            "over_1500_tokens": sum(r["output_tokens"] > 1500 for r in rs)}
    json.dump(out, open("v2_response_lengths.json", "w"), indent=1)
    print(json.dumps(out, indent=None).replace('}, "', '},\n "'))


if __name__ == "__main__":
    main()
