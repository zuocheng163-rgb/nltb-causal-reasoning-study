# Bug Report: RC-Family Charge/Discharge Rewrite Ambiguity (D3RC4 / D3RC6 / D3RC8)

**Status:** patched at source in `generate_benchmark.py` (2026-07-19) with a regression guard in `validate_pipeline.py`. **The canonical `nltb_v3.0.json` was NOT regenerated and no model was re-run** — unlike the gold-formula and frictionless defects, this one is *disclosed* in the reported figures rather than remediated. Third and last of the three generator defects (companion to `bug_report_d1f8_d2r8.md`, `bug_report_frictionless_qualifier.md`). Paper: §4.12, §5.3, §6.

## 1. The defect

The RC-family `standard` condition specifies an **uncharged** capacitor **connected … at t = 0** — an unambiguous charging scenario. The surface rewrites degrade this:

- the **isomorphic** rewrite drops "uncharged" (retaining only "at t = 0");
- both **distractor** rewrites drop the connection-time framing entirely.

Nothing in the resulting isomorphic/distractor text rules out reading the problem as an already-charged capacitor **discharging** — the scenario this same benchmark tests elsewhere via the (unrelated, correctly-worded) D3RC5/D3RL5 families. A model that adopts the discharging reading applies `V_C = V₀·e^(−t/τ)` instead of the intended `V_C = V₀(1 − e^(−t/τ))`, producing a wrong answer for a benchmark-text reason, not a reasoning failure.

This is the same *class* of defect as the frictionless-qualifier drop and the D1F8/D2R8 gold-formula error: a surface-rewrite step silently removed a disambiguating clause.

## 2. Discovery and verification methodology

Discovered 2026-07-19 during the fresh GPT-4o run on Claude's 80-item pool (§4.11), when several RC-family accuracy failures shared a signature the annotation rubric had been written to route around (applying the wrong formula variant is scored under dim2/error-code, not dim3) without identifying the cause.

Following the study's standing practice — check whether a benchmark ambiguity, not model reasoning, explains an observed failure — **every RC/RL-family (D3RC4/6/8, D3RL4/6/8) isomorphic/distractor response in all three models' full 768-item corpora was read directly (raw response text, not annotation labels)** and classified as *confirmed scenario-confusion* (the response explicitly commits to a discharging premise) vs. *genuine reasoning failure*.

## 3. Findings

**Empirically confined to the RC family.** The RL analogue (D3RL4/D3RL6/D3RL8) has the identical textual gap but produced **zero** confirmed confusion in the models checked — every RL response defaults to the correct zero-initial-current/current-buildup assumption regardless of condition.

**DeepSeek — 19 of 28 (68%)** RC-family isomorphic/distractor accuracy failures are confirmed direction-confusion (explicit commitment to a discharging premise where the intended scenario is charging from zero). Concentrated in `distractor_familiar` (13/16) and `distractor_alien` (6/10), absent in `isomorphic` (0/2), consistent with `isomorphic` retaining the "at t = 0" cue. One response is explicitly self-aware and still resolves it wrongly (D3RC8_003, `distractor_familiar`, zh): *"若不放电而是充电，结果会不同，这里采用标准放电假设"* ("if not discharging but charging, the result would differ; here we adopt the standard discharging assumption").

**GPT-4o — 5 of 11** accuracy failures on the shared 80-item pool trace to this defect (D3RC8_003 isomorphic; D3RC4_003, D3RC6_002, D3RC8_001, D3RC8_003 in distractor conditions). The resolution is unstable *within* a family, not a stable model bias: D3RC8_002 — textually ambiguous the same way — is answered correctly in all four conditions, while the other two instances each fail in different, non-overlapping conditions.

**Claude — 2 total** accuracy failures across all 108 RC+RL isomorphic/distractor rows in the full 768-item corpus, and **both are this defect** (Tier-4 D3RC8, Chinese, `distractor_familiar`), both showing Claude explicitly computing both interpretations before committing to the wrong one: *"（注：若题意为充电过程，则 V_C = V₀(1 − e⁻²) ≈ 7.78 V。本解采用标准放电模型。）"*.

## 4. Effect on reported figures and annotation

- **Accuracy:** measurably inflates the apparent distractor-condition reasoning-failure rate for DeepSeek specifically (a majority of its RC-family non-standard-condition accuracy failures are this artifact, not a reasoning weakness); for Claude and GPT-4o it accounts for a small number of otherwise-anomalous failures.
- **Diagnostic error codes corrected (no dim/accuracy figure change):** four confirmed cases fall inside DeepSeek's already-published 80-item annotation sample —
  run_ids `90bf73924e7a00aa`, `835571ea8bd1458d`, `59823822dcd28630`, `00185514c8f004e5`
  — all four correctly retain `dim3 = 1` under the rubric (wrong-law-for-scenario is not a dim3 issue) but had been mislabeled `error_primary` E1 ("arithmetic error", ×3) or E0 ("no error", ×1). These were corrected to **E5 ("wrong law applied")** with notes identifying the benchmark ambiguity as root cause. The `error_primary` field is diagnostic only, so no reported dim1–5/accuracy figure changes.
- **Claude's published 80-item sample is unaffected** (neither of its 2 failures falls inside it); only 2 items in its raw full-corpus accuracy figure are.

## 5. Remediation and residual disclosure

- **Fixed at source** in `generate_benchmark.py`: the RC-family rewrites now retain "uncharged"/"未充电" in every condition.
- **Regression guard** added to `validate_pipeline.py` (`check_charge_discharge_disambiguation`, families `D3RC4/D3RC6/D3RC8`).
- **Not regenerated:** the canonical `nltb_v3.0.json` used for every reported figure was not rebuilt, and no model was re-run. **Any accuracy figure touching D3RC4/D3RC6/D3RC8 isomorphic or distractor conditions, for any of the three models, should be read with the pre-fix ambiguity in mind** until the corpus is regenerated and the affected items re-run. This is the one open remediation item among the three defects.

## Appendix — reproducing the raw-read classification

The confirmed-confusion counts above come from a direct human reading of the raw `raw_response` text for every RC/RL isomorphic/distractor row in `nltb_results_claude_full768.jsonl`, `nltb_results_deepseek_full768_backfilled.jsonl`, and `gpt4o_on_claude_80item_pool_results.jsonl` (GPT-4o). An item-level `run_id → {confirmed_confusion, genuine_failure}` CSV can be generated from those files filtered to families D3RC4/6/8 + D3RL4/6/8 and conditions isomorphic/distractor_*; the four DeepSeek run_ids above are the subset that also lie inside the published annotation sample.
