# Data Collection & Reproducibility Note

Substantiates Table 4 (§3.6 Models and Reproducibility) and the reproducibility caveats in §5.3. Machine-readable decoding parameters are in `decoding_config.json` alongside this file.

## Collection dates and model aliases

| Model | API alias | Provider | Collected | Decoding |
|---|---|---|---|---|
| GPT-4o | `gpt-4o` | OpenAI | 2026-06-25 – 2026-07-17 | temperature = 0 (honored); `max_tokens` = 1500 |
| Claude Opus 4.8 | `claude-opus-4-8` | Anthropic | 2026-07-11 | temperature **rejected by API** (no decoding control) |
| DeepSeek-v4-pro | `deepseek-v4-pro` | DeepSeek AI | 2026-07-12 | temperature = 0 (honored); `max_tokens` = 8000 |

- **All reported figures use repeat index 0** (temperature = 0 where honored), to avoid pseudoreplication.
- **GPT-4o's range is wide because the corpus was corrected iteratively**, not collected in one run — see `CHANGELOG_defects.md` for the three generator-defect fixes applied across this window. The gold-formula fix (07-03) and frictionless fix (07-10) both precede the Claude (07-11) and DeepSeek (07-12) runs, which is why those two corpora are natively post-fix on Defects 1–2; the charge/discharge defect was found later (07-19) and affects all three corpora.
- **Claude has no decoding control or repeat-based stability check** (the model does not honor a `temperature` parameter); its rows record `temperature = null`. This is a genuine reproducibility limitation stated in §5.3, not an omission.
- **DeepSeek `max_tokens` was raised 1500 → 8000** after 12.1% of responses returned empty at the lower ceiling; reported figures use the 8000-ceiling (backfilled) corpus. A small number of unusually long DeepSeek responses were affected by a separate data-handling incident (3/80 unscored in its annotation sample; see the paper §4.7 and the corresponding annotation note).

## Model-alias reproducibility caveat (§3.6, §5.3)

None of the three API aliases used here is a pinned, dated snapshot. All three providers can update the weights behind an alias server-side without a name change. A reader attempting to reproduce these results at a later date may be querying a *different* underlying model than the one that produced the figures reported here, even under an identical alias. The dates above are provided precisely so that the boundaries of exact reproducibility are explicit rather than assumed.

## v4-flash exclusion

DeepSeek-v4-flash was collected during exploration but is **not evaluated in the paper**. All `deepseek_flash_*` files are out of scope and are excluded from this supplement.
