# Benchmark Generator — Defect Changelog

> Chronological log. Entries are kept as written, so section and table numbers refer to the manuscript at that date, and later entries supersede earlier ones. File names without a folder are listed in `README.md`.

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
| 2026-12-26 | Defect 3 remediated: 6 affected families (D3RC4/6/8, D3RL4/6/8; 18 instances) regenerated from the patched generator; all three models re-run and re-annotated | fixed | fixed | **fixed (regenerated + re-run)** |

Key consequence: Claude and DeepSeek corpora were generated after Defects 1–2 (so they natively carry the corrected gold formula and the frictionless qualifier) but **before** Defect 3 was found, so all three models' original full corpora carry the charge/discharge ambiguity. This is now remediated for the 6 affected families (below); the original full-corpus rows for these families remain as a pre-fix historical record used in the before/after comparison.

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
- **Fixed at source:** `generate_benchmark.py`, with a regression guard added to `validate_pipeline.py` (`check_charge_discharge_disambiguation`: RC families must retain "uncharged"/"未充电" in every condition).
- **Remediated 2026-12-26:** the canonical `nltb_v3.0.json` was regenerated (`--domains D1 D2 D3 --instances 3 --seed 13`, matching the original corpus exactly); a full diff confirmed only the 6 affected families (D3RC4/D3RC6/D3RC8, D3RL4/D3RL6/D3RL8; 18 instances) changed, byte-for-byte identical elsewhere. A scoped 18-instance subset (`nltb_v3.0_defect3_regen_subset.json`) was built, and all three models re-run on it under the standard Group-C scaffold (`nltb_results_defect3_regen_{gpt4o,claude,deepseek}.jsonl`, 144 items/model, 432 total), human-annotated for dim1–5 (primary annotator, 20%-double-coded by a second annotator for IRR: `nltb_v3.0_defect3_regen_annotation_sheet*.csv`), and merged via `annotation_toolkit.py ingest` (`nltb_results_defect3_regen_scored.jsonl`). Unlike the headline 80-item IRR sample (§sec:irr, post-reconciliation α=1.000), this batch's raw pre-reconciliation IRR showed two dimensions with genuine disagreement (dim5_chain 48.8% raw agreement, cfs_mechanism 46.5%) pending reconciliation between the two annotators (`nltb_v3.0_defect3_regen_reconciliation_worklist.csv`); dim1–4, con, and fpf all showed ≥98.8% raw agreement.
- **Effect on results:** pre-fix, this accounted for 68% (19/28) of DeepSeek's, both of Claude's, and 5/11 of GPT-4o's (shared-pool) RC-family non-standard-condition accuracy failures — a benchmark artifact, not a reasoning failure. Diagnostic error codes were corrected (no dim1–5/accuracy figure changes). Post-fix re-run confirms this directly: as a noise-floor check, DeepSeek flips 1/18 answers on byte-identical `standard`-condition items at temperature 0 (~1-in-6 non-determinism). Against that floor, **Claude's 2 artifact-attributable failures resolve cleanly (97.2%→100%, 72 items)**; **GPT-4o has no valid pre-fix baseline under the current 4-condition item-naming scheme** (its only prior data on these families used an incompatible 3-condition scheme) and scores 100% as a first-time result; **DeepSeek's RC-family accuracy rises from 58.3% to 68.1%** (+9.7 pts), concentrated in `distractor_familiar` exactly as diagnosed, while **RL-family accuracy is flat within the noise floor** (63.9%→61.1%, −2.8 pts), confirming the "zero confirmed confusion" RL finding. DeepSeek's post-fix accuracy on these families (61–68%) remains 32–39 points below Claude/GPT-4o (100%), confirming a genuine residual DeepSeek-specific RC/RL reasoning gap not attributable to this defect. See §4.12 (updated), §5.3 Limitations (updated).

---

## Regression guards now in `validate_pipeline.py`

- Frictionless-clause parity across all four conditions of D1F5/D2R5/D2R6/D2R8 (EN + ZH).
- Charge/discharge disambiguation: `check_charge_discharge_disambiguation` requires "uncharged"/"未充电" in every RC-family condition.
- These run alongside the study's pre-existing generation-time checks (`audit_collision` etc.).

## Standing methodological note

All three defects were discovered only *after* the data they affected had been collected and scored, and each was initially mistakable for a model reasoning failure. All three are now remediated by regeneration and re-run (Defects 1–2, GPT-4o only, Claude/DeepSeek native post-fix; Defect 3, all three models, remediated 2026-12-26 — see above). One (Defect 1) required retracting a previously reported sub-finding. Because they surfaced late and by different routes, further undetected defects cannot be ruled out; any single accuracy figure carries an unquantified benchmark-generator noise floor (paper §5.3). One figure remains explicitly outside this remediation: the GPT-4o-on-Claude's-80-item-pool comparison (§4.11) was drawn from the original pre-fix corpus via `run_id` cross-reference and was not part of the Defect 3 regeneration; it should still be read with the pre-fix ambiguity in mind.

---

## 2026-12-27 — Paper-prose editorial pass (Category A revision-log cleanup; no data or figures changed)

As part of a reviewer-requested editorial pass on `main.tex` (removing "revision-log" narrative style from the main Results prose), the following passages describing Defects 1 and 3 were reworded for readability. In every case the underlying data, figures, dates, and files documented above are unchanged — only the inline narration in the main text was tightened, with the full correction history left in its dedicated section:

- The Tier-4 multi-body-reasoning subsection (Defect 1, D1F8/D2R8) no longer re-narrates "an earlier version of this subsection reported ... and is retracted" inline; it now states the corrected finding directly and points to §4.14 (Gold-Formula Fix Verification: D1F8/D2R8) for the full before/after history (same section, unchanged otherwise).
- The DeepSeek RC-family subsection (Defect 3) no longer says the 4 pre-identified cases "had been mislabeled ... and have been corrected accordingly"; it now says they "had used a non-specific error-type code, now corrected to reflect this cause" — same fact, shorter phrasing.
- The Defect 3 remediation paragraph (§4.12) no longer closes with "resolving the disclose-but-do-not-remediate status this defect carried in the first version of this manuscript" (a reference to the manuscript's own drafting history, flagged as out of place in the submitted text); the sentence now ends after "the affected items re-run on the corrected text."

Separately in this same pass: the Figure 1 (`fig2_dim_radar`) caption's claim that "all plotted values are $\geq 85\%$" was corrected — the figure's own underlying data (`make_fig2_dims.py`) has DeepSeek's dim5 at 77.9% (60/77), not $\geq 85\%$; the caption now states this value explicitly instead of a wrong lower bound. This is a caption-accuracy fix, not a benchmark-generator defect: the plotted data itself was already correct.

---

## 2026-12-27 — Prompt-group correction and robustness analyses (`main.tex`)

- **Prompt group mislabelled in the paper.** GPT-4o's published H1 figures (185/192 = 96.4%, 182/192 = 94.8%, b=7, c=4) reproduce exactly from `nltb_results_n3_scored.jsonl` with `prompt_group == "C"`, `repeat_index == 0`. The table caption and Prompt Groups section said Group A; both now say Group C. No H1 accuracy figure changed. Claude and DeepSeek were only ever run on Group C.
- **DeepSeek H1 interval sign corrected:** [-6.0, +2.9] was isomorphic - standard; now [-2.9, +6.0], matching the stated standard - isomorphic = +1.6 pp.
- **Added** family-clustered bootstrap intervals and a defect-affected (11 families) vs. defect-free (21 families) split for all three models.
- **Re-run overlay for the split** (matched on family, instance, language, condition): GPT-4o = `nltb_results_d1f8_d2r8_corrected.jsonl` (48), then `nltb_results_frictionless_fix.jsonl` (36, supersedes the D2R8 distractor cells), then its 144 rows in `nltb_results_defect3_regen_scored.jsonl`; Claude and DeepSeek = their 144 rows in the latter. Affected-family accuracy: GPT-4o 208 -> 239, Claude 260 -> 262, DeepSeek 171 -> 176, each of 264.
- **Open:** 11 of GPT-4o's 25 remaining affected-family failures are sign flips in distractor conditions that have not had the human sign-convention review.

---

## 2026-12-27 — Reviewer wording fixes, pre-reconciliation IRR, and DeepSeek incomplete output (`main.tex`)

- **Wording:** abstract no longer says demand controls "recover both behaviors" and now states the main limitations; "near-floor/near-ceiling" replaced by the actual rates; "intrinsic computational preference" removed.
- **IRR:** alpha = 1.000 (post-reconciliation) replaced as reliability evidence by approximate pre-reconciliation agreement: `irr_en_sample.csv` (A, reconciled) vs `irr_en_sample_double_B_rater1.csv` (B, saved the day before).
- **DeepSeek dim1-5 figures added** (77 items: 77/77/77/73/60).
- **DeepSeek incomplete output (not a generator defect; NOT remediated).** 122/768 responses in `nltb_results_deepseek_full768_backfilled.jsonl` do not end in a committed `FINAL ANSWER:` line; they hold 89 of 110 errors. The 8000-token backfill covered only the 93 fully empty rows. In `nltb_results_defect3_regen_scored.jsonl`, 98/144 DeepSeek rows are incomplete and 45 of the 46 complete ones are correct.
- **Claims withdrawn as a result:** a "genuine" DeepSeek RC/RL reasoning gap (this supersedes the matching statement under Defect 3 above), and the attribution of DeepSeek's low dim5 to single-family contamination (all 17 failures are incomplete responses across four families).

---

## 2026-12-27 — DeepSeek re-collection merged; accuracy, H1 and clustered intervals updated (`main.tex`)

Supersedes the "NOT remediated" status in the previous section.

- **Collection:** `recollect_deepseek_incomplete.py --run --include-dangling` (max_tokens 20000, temperature 0, `deepseek-v4-pro`); raw log `deepseek_recollect_log.jsonl`. Targets: 125 main-corpus responses (122 without a committed answer + 3 cut off inside the answer line) and 99 Defect-3 re-run responses.
- **Result:** 121/125 and 99/99 completed. Four main items used the full limit on every attempt and keep their original incomplete response, scored as errors: D1F6_002-DF en, D2R5_001-St en, D2R5_002-St en, D2R5_002-DF zh.
- **Merged files (originals untouched):** `nltb_results_deepseek_full768_recollected.jsonl`, `nltb_results_defect3_regen_scored_recollected.jsonl`. Human scores were cleared on replaced rows.
- **Accuracy:** 658/768 (85.7%) -> 743/768 (96.7%); clustered 95% CI [93.9, 99.1]. Defect-3 re-run items: 144/144.
- **H1:** b=1, c=3, McNemar p=.625; TOST p<.001 (was inconclusive).
- **BH family recomputed:** all three McNemar q=.625; TOST q: GPT-4o .046 (was .069), Claude <.001, DeepSeek <.001. GPT-4o's verdict moves from "suggestive" to "borderline" only because DeepSeek's p-value changed.
- **Withdrawn:** the 1-in-6 DeepSeek "noise floor" and the 58.3% -> 68.1% RC-family figures. RC is now 54/72 -> 72/72; RL 72/72 -> 72/72.
- **Claude Tier 4 denominator clarified:** 48/48 was standard + isomorphic only; all four conditions give 94/96.
- **Open:** (1) human dim1-5 scoring of `deepseek_recollected_reannotation_blank.csv` (24 items), then Figure 1 and the DeepSeek dim figures; (2) dim1-5 labels of 99 DeepSeek Defect-3 re-run rows describe replaced responses; (3) possible fourth item defect: D1F6 "fuel load" wording does not say whether the car's mass includes fuel (affects Claude and DeepSeek).

---

## 2026-12-27 — DeepSeek re-annotation, Figure 1, and manuscript condensed

- **Re-annotation:** `deepseek_recollected_reannotation.csv` (24 items) merged into `deepseek_annotation_sample_80_recollected.csv`, normalised to pass/fail (score >= 1). DeepSeek n=80: dim1/2/3/5 80/80, dim4 76/80, full pass 76/80 (was 77 scored: dim5 60/77). `full_pass` is computed from dim1-5; the sheet's own `fpf` column was 0 in every row and was not used.
- **Figure 1** regenerated (`paper/figures/make_fig2_dims.py`); legend moved below the plot.
- **Condensed:** `main.tex` cut from 70 to about 37 pages. Full defect history, superseded pilots, the shared-pool analysis and the sample-composition note moved to `paper/Array/supplement.tex` (S1-S7).
- **New candidate item defect (not corrected):** D2R5 gives no gear radii, yet its gold answer assigns equal and opposite torques together with unequal angular accelerations.

---

## 2026-12-27 — GPT-4o re-collected on matched items and prompt; causal ablation extended; scorer corrected

NOT yet in `main.tex`; the numbers there are still the earlier ones.

- **Collection (`collect_v2.py`):** `v2_gpt4o_full768.jsonl` (768, `gpt-4o-2024-08-06`) uses exactly the prompts Claude and DeepSeek received (main corpus + Defect 3 re-run). `v2_causal96_ablation.jsonl` has 96 instances x 2 prompts x 3 models = 576. The earlier GPT-4o main corpus used an older domain-specific scaffold and different item numbers, so it is not comparable with the other two models.
- **Scorer (`run_experiment.py`; tests in `test_scorer_fixes.py`):** (1) the constant-velocity check misread denials and restated questions ("no forward force is needed") as the fallacy; (2) the causal-reversal check misread "acceleration does not cause the force" and matched across clauses; (3) `m/s\(^2\)` was not parsed. `code/run_experiment.py` here is the corrected version.
- **Completeness rule, all models:** no FINAL ANSWER line scores 0. Changes one Claude row (D2R5_002-DF zh, truncated, wrong working, previously credited from numbers in the question).
- **Re-scored (`recompute_accuracy.py`; 12 changed rows in `v2_accuracy_changes.csv`):** as collected: GPT-4o 750 -> 755, Claude 757 -> 761, DeepSeek 743 -> 744. On corrected items: GPT-4o 755/768 (98.3%), Claude 763/768 (99.3%), DeepSeek 762/768 (99.2%). Tier 4: 88/96, 96/96, 96/96.
- **H1 on corrected items (standard vs isomorphic, n=192):** GPT-4o 191 vs 192, Claude 192 vs 192, DeepSeek 190 vs 192; TOST p<.001 for all three.
- **Remaining errors:** all 5 Claude and all 6 DeepSeek errors are in D1F6 (fuel mass ambiguous) and D2R5 (gear radii missing), both suspected item defects. GPT-4o: 5 in D2R5, 8 elsewhere (D1F8 3, D2R8 4, D3RC8 1).
- **Limits of the scorer:** the causal and constant-velocity checks are English only and accuracy is mostly numeric. DeepSeek D2R7_002-DF zh has the right value but also says a torque is needed, citing air resistance.
- **Rating sheets:** `v2_causal96_rater_A.csv` (572), `v2_causal96_rater_B.csv` (192), guide `v2_causal96_rating_guide.md`. Four empty DeepSeek D2R5 responses are left out.

---

## 2026-12-27 — causal96 ratings received (not yet reconciled, not in `main.tex`)

- Original sheets preserved read-only in `v2_ratings_original/` with checksums; analysis in `analyze_causal96.py`.
- Agreement on the 192 shared responses: strict dim3 83.3% (kappa .62), lenient dim3 100% (kappa 1.00), dim4 95.8% (kappa .90). Rater A is more lenient on strict dim3 (28 of 32 disagreements).
- Strict dim3, standard -> without the causal step. Rater A (all): GPT-4o 92/96 -> 45/96, Claude 93/96 -> 64/96, DeepSeek 92/93 -> 55/93. Rater B (32 instances): 25 -> 11, 31 -> 14, 32 -> 7. The drop is significant for every model under either rater; the order of the models is not stable across raters.
- **Provenance (stated by the author):** both sheets were AI-assisted and human-reviewed. The agreement figures therefore compare two AI-assisted sheets; they are not agreement between independent human raters.
- `v2_human_only_strict.csv`: 96 of the shared responses (16 instances x 2 prompts x 3 models) for strict dim3 rating by a person without AI, to validate both sheets.
- Open: which AI model pre-scored each sheet, whether the reviewers were different people, the unaided ratings, then reconciliation.

---

## 2026-12-27 — Human-only ratings (96) against the two AI-assisted sheets

- Raw sheet preserved in `v2_ratings_original/`; analysis in `validate_ratings.py`. The author discussed one item with the AI assistant while rating (H020, scored 1); it should be disclosed or excluded in a sensitivity check.
- Agreement with the human: A 76.0% (kappa .48 [.32,.62]), B 77.1% (kappa .52 [.34,.69]). With the causal step: 95.8% for both. **Without it: A 56.2% (kappa .12), B 58.3% (kappa -.05), i.e. near chance per item.**
- Human strict dim3, with -> without the step (16 instances per model): GPT-4o 14 -> 6 (p=.008), Claude 15 -> 4 (p=.003), DeepSeek 15 -> 3 (p<.001); pooled 44/48 -> 13/48. Pooled on the same items: A 46 -> 24, B 46 -> 13.
- Conclusion: the direction and size class of the drop hold under all three ratings; item-level labels and per-model percentages without the step are not reliable, and the AI-assisted sheets are not validated as item-level labels.
- **Rules settled (guide version 2):** seven cases approved by the author, written after the disagreements were seen; version 1 is kept in `v2_ratings_original/`.
- `v2_adjudication_30.csv`: the 30 responses without a unanimous rating, new ids, no earlier scores shown. The other 66 keep their unanimous version-1 score. Pre-adjudication agreement stays the reported reliability figure.
- **Adjudication received (30/30 scored; 14 ones, 16 zeros).** The evidence quotes were left empty, so the scores could not be checked against quotes. Reading the text shows scores that do not follow guide version 2: e.g. J07, J10, J12 are 0 although a covered statement is present; J18, J26, J27 are 1 on statements the guide scores 0; J20, J22 are 1 with formula use only; near-identical pairs J16/J17 and J23/J28 have opposite scores. No score was changed.
- Adjudicated strict dim3, with -> without the step: GPT-4o 14 -> 5, Claude 16 -> 7, DeepSeek 16 -> 3 (of 16); pooled 46/48 -> 15/48. First human pass: 44/48 -> 13/48.
- **Bounds over every possible scoring of the 30 (`bounds_strict.py`):** pooled drop between 27.1 pp (family-clustered 95% CI [14.0, 43.6]) and 89.6 pp. The pooled drop does not depend on the adjudication. Per-model significance does for GPT-4o and Claude in the least favourable case.
- Recommended reporting: first human pass as the main result, with these bounds and raters A and B as robustness; no ranking of models; no precise per-model rates.

## 2026-12-27: main.tex and supplement.tex rewritten around measurement artifacts

- **Main line:** how an evaluation can turn a measurement problem into an apparent reasoning deficit. Title, H1-H3 and Appendix A unchanged. New: Table "analysis map", Table "apparent deficits", recommendations, Appendix B (exact English prompts, one item in four conditions).
- **Accuracy and H1** now use the corrected items and corrected scorer (`v2_accuracy_summary.json`): 755 / 763 / 762 of 768. BH q-values recomputed over the six H1 tests (McNemar q = 1.00, 1.00, 0.75; all TOST q < 0.001).
- **Causal-step ablation:** the human first pass (96 responses) is primary, 44/48 -> 13/48; adjudication, sheets A/B and bounds (27.1 to 89.6 pp) are secondary.
- **Withdrawn or corrected:** "prompt held constant across models" (false for the old GPT-4o corpus); the 69.3% dim4 result as a default tendency (the prompt asked for tau); the description of the 5-item check; the statement that the 144-item H3 sample excluded D1F8 and D2R8 (it includes both); the statement in S2 that GPT-4o's earlier corpus had three conditions (it has four, with other wording and values); H3 zero contamination is now reported beside 3/12 and 4/36.
- **Supplement:** S5 is labelled a pilot; new S8 (earlier GPT-4o corpus, original-data H1, clustering, defect split, 192-item annotation), S9 (Chinese prompts), S10 (rating rules, agreement, adjudication, bounds).

## 2026-12-27: literature added to main.tex

- Seven references added for the four topics named by Reviewer 2: step-level evaluation (ROSCOE, ProcessBench), prompt sensitivity (Sclar et al.), overthinking (Chen et al.), benchmark label errors (Northcutt et al., Gema et al., Vendrow et al.). Text in Sections 1.1, 1.2, 4.3, and 5.2; reference list now 20 entries. Records checked against arXiv, the ACL Anthology, and PMLR. No data or conclusions changed.

## 2026-12-27: response lengths and reasoning settings; DeepSeek temperature corrected

- `response_lengths.py` (stored data only, no API calls) writes `v2_response_lengths.json`; reported in the new Table 6 of `main.tex` (later tables move up by one).
- No collection script set a reasoning parameter. API defaults: Claude Opus 4.8 without extended thinking, DeepSeek-v4-pro with reasoning on (all 240 rows of `deepseek_recollect_log.jsonl` contain reasoning text).
- **Correction:** DeepSeek's API ignores `temperature` in reasoning mode (api-docs.deepseek.com, thinking mode guide), so "temperature 0" had no effect for DeepSeek. Fields `temperature` and `temperature_honored` in the DeepSeek rows record only that the request was accepted. Table 5, Sections 2.1, 3.9, and 6 corrected.
- No scores or conclusions changed.

## 2026-12-27: source and reliability of scores stated in S2 and S6

- **S2:** no longer calls the Defect 3 re-run scores "human-annotated". It reports that a language model also scored all 432 responses, the overlap with sheet A, and the unreconciled agreement of sheets A and B (dim5 42/86 on the 0-2 scale, 85/86 as pass/fail; mechanism 40/86). GPT-4o's 7/7 on all 144 items is attributed to sheet A only.
- **S6:** dim1-dim5 scores come from a language model only; no completed human sheet exists. Accuracy is automatic (69/80, unchanged).
- Table 2 (S6 row), one sentence in Section 6, and the response letter (R2.5) adjusted to match. No data, figures, or main conclusions changed.
- **Confirmed by the author:** sheet A of the Defect 3 re-run was pre-scored by a language model and then reviewed by a human. S2 now says so. This supersedes "human-annotated" in the Defect 3 entry above. Sheet B (86 responses) was produced in the same way, so the reported agreement compares two AI-assisted sheets, not independent human raters.
- **Confirmed by the author:** the 24 DeepSeek responses re-scored after re-collection (`deepseek_recollected_reannotation.csv`) were pre-scored by AI and then reviewed by a human. Stated in Section 3.2. This settles the "human dim1-5 scoring" item listed as open above.
- **Confirmed by the author:** the 96 first-pass ratings of the causal-step ablation were made by the author, who had earlier reviewed sheets A and B (both contain all 96 responses). The sheet showed no AI scores, but the ratings are not independent of A and B. "Human-only" in earlier entries means only that no AI scores were shown. Stated in the abstract, Table 2, Sections 3.3, 5.3, and 6, S10, the cover letter, and the response letter. No scores changed.

## 2026-12-28: independent second rating added; lower bound changed

- A second person, who had not seen any scores of these responses, rated the 48 responses without the causal-statement step (guide version 1): 20/48 = 41.7% [28.8, 55.7], against 13/48 in the first pass. Agreement with the first pass 81.2% (kappa .59), with sheet A 54.2% (.08), with sheet B 47.9% (-.13).
- The sheet first came back with one score missing (S47), which the rater completed. In S48 the score and the quotation are in one cell; `second_rater_sheet.py` separates them when reading. No score was changed.
- 16 of the 20 positive scores rest on quotations without a verbal causal statement, and the first pass has similar departures. Neither human count is an exact rate.
- **Bounds:** four responses scored 0 by the first three sources received 1. With them, 34 responses are disputed and the smallest pooled drop is 18.8 pp [0.0, 38.9] instead of 27.1 pp [14.0, 43.6]; the largest stays 89.6 pp. No single model's drop is significant in the least favorable case.
- The responses with the step were not rated a second time, so 44/48 has no independent check.
- **Confirmed by the author:** ablation sheet A was pre-scored by Claude and sheet B by ChatGPT; exact versions are not recorded. Both providers have an evaluated model in the study. No scores changed.
- **Pre-scoring of the 80-item samples:** the first-phase report and `llm_annotate.py` show that GPT-4o pre-scored the Claude and DeepSeek samples. No record names the model that pre-scored the 24 DeepSeek responses re-scored later. Stated in Section 3.2. No scores changed.
- **Confirmed by the author:** the author set the scope of the items; Claude wrote the English and Chinese templates, and the generator draws the values at random. There was no independent back-translation. Stated in Sections 2.1 and 6 and in the declaration on AI use. No items changed.

## 2026-12-28: main text shortened

- Table and section numbers changed. Rater agreement, response lengths, and the defect overview are now Tables S11-S13; scaffold D5 is in S9; the radar figure was removed because it repeated the table. No data, scores, or conclusions changed.

## 2026-12-30: stage 4 rating of the causal-step ablation

- The author scored all 286 Chinese responses by hand: 143/143 with the step, 52/143 without (63.6 pp [53.6, 72.7]); balanced subset 48/48 and 24/48 (50.0 pp [35.6, 62.5]). This is now the main result; the earlier 44/48 -> 13/48 and the independent 20/48 are unchanged and still reported.
- The planned second rating of the English responses is not used in the main text. See `rating_round3/RATING_LOG.md` and supplement S10.
- No earlier score was changed.
