# NLTB data and code

Data, code, and rating sheets for *Beyond Accuracy: Separating Reasoning Competence from Default Reasoning Behavior in Large Language Models*. The study tests GPT-4o, Claude Opus 4.8, and DeepSeek-v4-pro on the Newton's Laws Triplet Benchmark (NLTB): 32 template families × 3 instances × 4 conditions × 2 languages = 768 items.

Section and table numbers refer to the current manuscript; S1–S10 are sections of its supplement.

## Reproduce the main results

`revision/` is self-contained. It needs Python 3 with `numpy` and `scipy`, makes no API calls, and must be run from inside the folder:

```bash
cd revision
shasum -c v2_ratings_original.sha256   # original rating sheets are unchanged
python3 -m unittest test_scorer_fixes  # scorer regression tests
python3 recompute_accuracy.py          # accuracy and H1 (Table 4)
python3 response_lengths.py            # response lengths (Table S12)
python3 analyze_causal96.py            # AI-assisted sheets A and B (Table 7)
python3 validate_ratings.py            # human first pass, 44/48 -> 13/48 (Table 7, S10)
python3 finalize_strict.py             # after adjudication (S10)
python3 second_rater_sheet.py          # independent second rating, 20/48 without the step (S10)
python3 bounds_strict.py               # bounds over the 30 and 34 disputed responses (S10)
python3 rating_round3/analyze.py --part 1  # stage 4, balanced subset; also the unused English file (S10)
```

`collect_v2.py` and `recollect_deepseek_incomplete.py` collected the new responses. Running them with their `--run` option calls paid APIs and needs your own keys.

## `revision/`: current data

| File | Content |
|---|---|
| `nltb_v3.0.json` | Corrected benchmark (same file as in `generator/`) |
| `v2_gpt4o_full768.jsonl` | GPT-4o accuracy corpus, same prompts and items as the other models |
| `nltb_results_claude_full768.jsonl` | Claude main corpus |
| `nltb_results_deepseek_full768_recollected.jsonl` | DeepSeek main corpus with incomplete responses re-sent |
| `nltb_results_defect3_regen_scored.jsonl`, `nltb_results_defect3_regen_scored_recollected.jsonl` | Re-run of the six Defect 3 families; the second file has DeepSeek's incomplete responses re-sent |
| `deepseek_recollect_log.jsonl` | Every re-sent DeepSeek request, including its reasoning text |
| `v2_accuracy_changes.csv` | All 12 scores changed by the corrected scorer and the completeness rule |
| `v2_accuracy_summary.json`, `v2_response_lengths.json` | Script outputs |
| `v2_causal96_ablation.jsonl` | Causal-step ablation: 96 instances × 2 prompts × 3 models |
| `v2_ratings_original/` | Rating sheets as received (A, B, human first pass, adjudication) and rating guide version 1. Do not edit |
| `second_rater_48_original/` | Independent second rating of the 48 responses without the step: the completed sheet as received and the guide the rater was given. Do not edit |
| `rating_round3/` | Stage 4: protocol, guides, rating pages, analysis, files received, and `RATING_LOG.md`. The author's 286 Chinese ratings are the main result (Table 7). The English files are not used in the main text; the log and S10 say why |
| `v2_causal96_rating_guide.md` | Rating guide version 2, used only for the adjudication |
| `v2_causal96_rater_A.csv`, `v2_causal96_rater_B.csv` | Blank sheets as sent out |
| `v2_human_only_strict.csv`, `v2_adjudication_30.csv` | Working copies of the human first pass and the adjudication, read by the scripts |
| `*_KEY_do_not_open.csv` | Keys from blind ids to responses. Raters did not use them |
| `deepseek_annotation_sample_80_recollected.csv` | DeepSeek five-dimension scores behind Table 6 |
| `deepseek_recollected_reannotation.csv` | The 24 re-scored items merged into that sheet (AI-assisted: AI pre-scoring by a model that was not recorded, then human review). The original 80-item samples were pre-scored by GPT-4o |
| `nltb_v3.0_defect3_regen_annotation_sheet*.csv`, `nltb_v3.0_defect3_regen_reconciliation_worklist.csv` | Five-dimension scores of the Defect 3 re-run (S2): main sheet (AI-assisted: language-model scores reviewed by a human), second sheet, also AI-assisted (`_double_B`), the language model's scores (`_llm`), and unresolved disagreements; see the caution below |

**How the ablation was rated.** Sheets A and B are AI-assisted: a language model pre-scored the responses (Claude for sheet A, ChatGPT for sheet B; exact versions not recorded) and a human reviewed the scores. The main result is the author's stage 4 rating of all 286 Chinese responses (`rating_round3/`). The earlier human first pass covers 96 responses in both languages. Its sheet showed no AI scores, but the rater had earlier reviewed sheets A and B, which contain the same responses, so it is not independent of them. Agreement between these sheets is not agreement between independent human raters.

**Independent second rating.** A second person, who had seen no scores, rated the 48 responses without the causal-statement step and scored 20 of them 1 (first pass: 13). The responses with the step have no independent rating. Most quotations given as evidence contain only formulas, substituted numbers, or setup text, which the guide scores 0, so the count is not an exact rate. Four responses that the first three sources all scored 0 received 1; counting them as disputed lowers the smallest pooled drop from 27.1 to 18.8 pp.

**Caution on the Defect 3 re-run scores.** Both sheets are AI-assisted, so their agreement is not agreement between independent human raters. Before reconciliation, the two sheets gave the same dim5 score for 42 of 86 double-coded responses on the 0–2 scale (85 of 86 as pass/fail) and the same mechanism score for 40 of 86. The disagreements were not reconciled. The labels of 99 DeepSeek rows also describe responses that were later replaced.

## Other folders

| Folder | Content |
|---|---|
| `generator/` | Benchmark and mathematics-extension generators, validators, item files, and the defect changelog |
| `code/` | Collection, annotation, and analysis scripts of the first study phase, with the corrected scorer in `run_experiment.py` |
| `responses/` | Responses of the first phase: earlier GPT-4o corpus (S8), corpora as first collected, pilots, demand controls, mathematics extension |
| `annotations/` | Rating sheets of the first phase |
| `bug_reports/` | Reports on the three generator defects (Table S13, S1–S3) |
| `metadata/` | Models, dates, and decoding settings (Table 3) |
| `analysis/analysis_final/` | Output of `code/analyze_results.py` on the earlier GPT-4o corpus. Superseded for accuracy and H1 |

Scripts in `code/` open their inputs by file name in the current directory or next to the script. Copy the files they need into one folder before running them.

### Rating sheets in `annotations/`

`_blank` in a file name means that the sheet was handed out blank; most of these files **contain the final human-reviewed scores**. `_ai_preview` files hold scores proposed by a language model, and `_for_gpt4o_preview` files are unscored input.

| File | Supports |
|---|---|
| `irr_en_sample.csv`, `irr_en_sample_double_B_rater1.csv` | GPT-4o 80-item sample (Table 6) and pre-reconciliation agreement (Table S11). The first is rater A's reconciled sheet; the second is rater B's sheet from the day before reconciliation |
| `irr_en_sample_double_B.csv` | Rater B's sheet after reconciliation |
| `claude_annotation_sample_80_blank.csv` | Claude five-dimension scores (Table 6) |
| `deepseek_annotation_sample_80_blank.csv` | DeepSeek scores before re-collection (77 of 80 scored); superseded by the sheet in `revision/` |
| `h4_annotation_sheet.csv` | 144-item distractor-contamination sample (H3, Section 4.6). The file name uses the older hypothesis number |
| `annotation_sheet_d1f8_d2r8_clean_control_blank.csv`, `annotation_sheet_en_d2r8_distractor_blank.csv`, `annotation_sheet_frictionless_fix_blank.csv` | Later contamination samples and the D2R8 misattribution (Section 4.6). The 3 of 12 D2R8 count combines 2 of 6 Chinese responses (`con` column) with 1 of 6 English ones, which the human sheet records only in its notes (D2R8_002, alien); its `con` column is empty |
| `physics_dim3_demand_probe_blank.csv`, `physics_dim4_demand_probe_blank.csv` | Requests placed in the question (Section 4.5) |
| `annotation_sheet_final.csv` | 192 Chinese responses of the earlier GPT-4o corpus (S8) |
| `unified_20item_ablation_scored.csv`, `strict_dim3_unified120_firstpass.csv`, `strict_dim3_unified120_blank.csv` | First 20-item ablation, lenient and strict (S5) |
| `annotation_sheet_claude_no_dim3_replication_blank.csv`, `deepseek_no_dim3_replication_sheet_blank.csv` | Pilot ablations (S4) |
| `gpt4o_on_claude_80item_pool_ai_preview.csv` | Language-model scores behind S6. No completed human sheet exists for that analysis |
| `math_*.csv` | Mathematics extension (Appendix A) |

## Known problems

- Families **D1F6** (fuel mass ambiguous) and **D2R5** (gear radii missing) are suspected to be defective and are **not corrected**.
- Files in `responses/` predate some corrections. `generator/CHANGELOG_defects.md` states which corpus carries which defect.
- `report_nltb_v3_final.md` is an earlier report. Several of its figures and conclusions were later corrected.

## Licence and citation

Program code (`*.py`): MIT (`LICENSE`). Data and documentation: CC BY 4.0 (`LICENSE-DATA.md`). To cite this release, see `CITATION.cff`.
