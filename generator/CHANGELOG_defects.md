# Benchmark Generator — Defect Changelog

Chronological record of the three benchmark-generator defects found in this study, each fix, and — critically — **whether the corpus each fix touched was regenerated or only patched at source**. This distinction determines which reported figures a reviewer should read with a pre-fix caveat.

*This project is not under version control, so dates below are anchored to the modification timestamps of the fix artifacts (regen scripts, corrected result files, and `generate_benchmark.py` / `validate_pipeline.py`), not to commit hashes. Where a date is inferred rather than certain it is marked "(approx)".*

Corresponding paper material: §2.2 (frictionless), §4.3 & §4.14 (gold formula), §4.12 (charge/discharge), §5.3 Limitations (the meta-limitation bullet), §6.

---

## Corpus-generation timeline (which corpus carries which defect)

| Date | Event | Gold formula | Frictionless qualifier | Charge/discharge |
|---|---|---|---|---|
| ≤ 2026-07-02 | GPT-4o original main corpus collected | **buggy** | **buggy** | buggy |
| 2026-07-03 | Defect 1 fixed; GPT-4o D1F8/D2R8 re-run | fixed | still buggy | buggy |
| 2026-07-10 | Defect 2 fixed; GPT-4o 36 affected cells re-run | fixed | fixed | buggy |
| 2026-07-11 | **Claude** full-768 generated | fixed | fixed | **buggy** |
| 2026-07-12 | **DeepSeek** full-768 generated | fixed | fixed | **buggy** |
| 2026-07-19 | Defect 3 found (GPT-4o-on-Claude-pool run); patched at source + regression guard | fixed | fixed | patched (source only) |

Key consequence: Claude and DeepSeek corpora were generated after Defects 1–2 (so they natively carry the corrected gold formula and the frictionless qualifier) but **before** Defect 3 was found, so all three models' full corpora carry the charge/discharge ambiguity.

---

## Defect 1 — D1F8/D2R8 gold-formula error (contact force / coupling torque on the wrong body)

- **Fixed:** 2026-07-03. Full technical report: `bug_report_d1f8_d2r8.md`.
- **Mechanism:** `_compute_D1F8` / `_compute_D2R8` computed the requested inter-body quantity on the wrong body (`m2/I2` instead of `m1/I1`); the question text also failed to state which body received the force. Both the gold formula and the text were corrected in `generate_benchmark.py`.
- **Remediation:** GPT-4o re-run on the corrected 48-item matrix (`regen_d1f8_d2r8.py` → `nltb_results_d1f8_d2r8_corrected.jsonl`); annotated 2026-07-06. Claude/DeepSeek generated later, so natively post-fix.
- **Effect on results:** retracted the original surface-familiarity × distractor *magnitudes* (9/12 vs 1/12); the D2R8 misattribution itself survives (~50% on fully-corrected data). See §4.3, §4.14.
- **Scope note:** the original GPT-4o main corpus and the gold-fix regen still lacked the frictionless qualifier (Defect 2) — see cross-contamination in `bug_report_frictionless_qualifier.md` §5.

## Defect 2 — Frictionless-qualifier drop in distractor-condition text (D1F5/D2R5/D2R6/D2R8)

- **Fixed:** 2026-07-10. Full technical report: `bug_report_frictionless_qualifier.md`.
- **Mechanism:** the "frictionless" qualifier present in the `standard`/`isomorphic` conditions was silently omitted from the distractor-condition text of four friction-decoy families, leaving the decoy's irrelevance unstated in those conditions only.
- **Remediation:** GPT-4o re-run on the 36 actually-affected cells (`regen_frictionless_fix.py` → `nltb_results_frictionless_fix.jsonl`; composition D1F5 6 / D2R5 12 / D2R6 6 / D2R8 12). Claude/DeepSeek natively post-fix. Regression guard added to `validate_pipeline.py` (checks each family's four conditions all retain the frictionless clause, EN + ZH).
- **Effect on results:** verified *not* to explain the D2R5 gear-mesh contamination (persists on qualifier-present text, con = 3/12) → genuine model defect; and it is the reason the gold-fix-only D2R8 figure (11/12) was inflated versus the fully-corrected 6/12. See §2.2, §4.14, §5.3, §6.

## Defect 3 — RC-family charge/discharge rewrite ambiguity (D3RC4/D3RC6/D3RC8)

- **Found:** 2026-07-19, during the fresh GPT-4o run on Claude's 80-item pool (§4.11/§4.12). Patched at source the same day.
- **Mechanism:** the `standard` condition specifies an *uncharged* capacitor *connected at t=0* (unambiguous charging); the isomorphic rewrite dropped "uncharged" and the distractor rewrites dropped the connection-time framing, leaving the text compatible with a discharging reading. The RL analogue (D3RL4/6/8) has the identical textual gap but produced zero confirmed confusion.
- **Remediation:** fixed at source in `generate_benchmark.py`, with a regression guard added to `validate_pipeline.py` (`check_charge_discharge_disambiguation`: RC families must retain "uncharged"/"未充电" in every condition). **The canonical `nltb_v3.0.json` was *not* regenerated**, and no model was re-run against corrected text — so, unlike Defects 1–2, this defect is disclosed rather than remediated in the reported figures. Any accuracy figure touching D3RC4/D3RC6/D3RC8 isomorphic/distractor rows, for any of the three models, should be read with the pre-fix ambiguity in mind.
- **Effect on results:** accounts for 68% (19/28) of DeepSeek's, both of Claude's, and 5/11 of GPT-4o's (shared-pool) RC-family non-standard-condition accuracy failures — a benchmark artifact, not a reasoning failure. Diagnostic error codes were corrected (no dim1–5/accuracy figure changes). See §4.12.

---

## Regression guards now in `validate_pipeline.py`

- Frictionless-clause parity across all four conditions of D1F5/D2R5/D2R6/D2R8 (EN + ZH).
- Charge/discharge disambiguation: `check_charge_discharge_disambiguation` requires "uncharged"/"未充电" in every RC-family condition.
- These run alongside the study's pre-existing generation-time checks (`audit_collision` etc.).

## Standing methodological note

All three defects were discovered only *after* the data they affected had been collected and scored, and each was initially mistakable for a model reasoning failure. Two were remediated by regeneration (Defects 1–2, GPT-4o; native for Claude/DeepSeek); one is patched-at-source-but-disclosed (Defect 3). One (Defect 1) required retracting a previously reported sub-finding. Because they surfaced late and by different routes, further undetected defects cannot be ruled out; any single accuracy figure carries an unquantified benchmark-generator noise floor (paper §5.3).
