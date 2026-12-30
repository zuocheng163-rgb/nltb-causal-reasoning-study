# Data collection and reproducibility

Supports Section 3.9 and Tables 5 and 6 of the paper. Machine-readable settings: `decoding_config.json`.

| Model | API alias | Accuracy corpus collected | Decoding |
|---|---|---|---|
| GPT-4o | `gpt-4o` (returned `gpt-4o-2024-08-06`) | 2026-12-27 | temperature 0; `max_tokens` 16000 |
| Claude Opus 4.8 | `claude-opus-4-8` | 2026-07-11 | temperature not accepted by the API; `max_tokens` 1500 |
| DeepSeek-v4-pro | `deepseek-v4-pro` | 2026-07-12; incomplete responses re-sent 2026-12-27 | temperature 0 requested but **ignored** in reasoning mode; `max_tokens` 1500, then 8000 and 20000 for re-sent prompts |

- **Correction.** Earlier versions of this note said that temperature 0 was honored by DeepSeek. The API accepts the parameter without an error but ignores it in reasoning mode. The `temperature` and `temperature_honored` fields in the DeepSeek rows show only that the request was accepted.
- **Reasoning modes.** No request set a reasoning parameter. DeepSeek reasons by default, Claude Opus 4.8 does not, and GPT-4o has no such mode.
- **DeepSeek output limit.** Reasoning text counts toward `max_tokens`, so many responses were cut off at the first limits. They were re-sent at 20000 tokens (`revision/deepseek_recollect_log.jsonl`). Four main-corpus responses still did not finish; they keep the original incomplete response and score 0.
- **GPT-4o corpora.** The accuracy corpus uses the same prompts and items as the other two models. The earlier corpus (2026-06-25 to 2026-07-17) used an older scaffold and is kept for the analyses that the paper labels as such.
- **Repeats.** The earlier GPT-4o corpus has three repeats; reported figures use repeat 0. All other corpora have one response per prompt.
- **No pinned models.** Providers can change the model behind an alias, so later runs may query a different model.
- DeepSeek-v4-flash was tried during exploration, is not evaluated in the paper, and is not included.
