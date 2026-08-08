# NLTB Supplementary Materials — Reproducibility Manifest

**Paper:** *Do Large Language Models Understand Newton's Laws, or Do They Just Know Them? A Cross-Model Causal Annotation Study Using the Newton's Laws Triplet Benchmark*
**Venue:** TMLR (OpenReview supplementary material, anonymous double-blind submission)

This manifest indexes every file in this repository against the specific table, figure, or claim in the paper it supports. Paths are relative to the repository root. Items marked **[REQUIRED]** are referenced by name or number in the paper text and must be present for a reviewer to verify a specific reported figure. Items marked **[SUPPORTING]** provide reproducibility context but are not individually named in the paper.

---

## 0. How to use this manifest

Each section below corresponds to a manifest category. Within each file entry:
- **Path** — where the file lives in this repository
- **Supports** — which paper section(s), table(s), or figure(s) the file substantiates
- **Note** — anything a reviewer should know before opening it (e.g., which rows are affected by a since-corrected defect)

A reviewer wanting to spot-check a single reported number (e.g., Table 9's Claude strict dim3 = 55%) can search this manifest for the table number and go directly to the underlying annotation file rather than the raw response logs.

---

## 1. Benchmark Definition and Generator

| File | Supports | Note |
|---|---|---|
| `generator/generate_benchmark.py` **[REQUIRED]** | §2 (Benchmark Design); referenced throughout as "fixed at source" | This is the **current, fully-patched** version, including the D1F8/D2R8 gold-formula fix, the frictionless-qualifier fix, and the RC/RL charge/discharge regression guard (§4.13). |
| `generator/CHANGELOG_defects.md` **[REQUIRED]** | Bug reports (Section 5), §4.13, §4.14, §6 (generator-defect Limitations bullet) | Chronological record of the three generator defects, each fix commit/diff, and the date each was applied at source. |
| `generator/diffs/` **[SUPPORTING]** | Same as above | Raw diff patches for each of the three fixes, if version control is available. Preferred over prose description alone. |
| `generator/family_definitions/` **[REQUIRED]** | Table 2, §2.1 (32 families × 3 instances × 4 conditions × 2 languages = 768) | Full definitions for all 32 template families (D1F1–D1F8, D2R1–D2R8, D3RC1–D3RC8, D3RL1–D3RL8). |
| `generator/prompt_templates/group_A.txt` | §3.1 | Direct-answer prompt, no reasoning scaffold. |
| `generator/prompt_templates/group_B.txt` | §3.1 | Principle-stated prompt (retained in corpus, not analyzed). |
| `generator/prompt_templates/group_C.txt` | §3.1, §3.2 | CoT-scaffolded prompt used for all five-dimensional annotation (H2). |
| `generator/prompt_templates/no_step3_variant.txt` | §4.5, §4.6, §4.7, §4.8, §4.9 | The four-step (no-Step-3 / no-causal-statement) ablation prompt used across all cross-model ablations. |

---

## 2. Corpora (Items), by Version

### 2.1 GPT-4o

| File | Supports | Note |
|---|---|---|
| `corpora/gpt4o/main_768_buggy/` **[REQUIRED]** | Table 5, Table 6, §4.1–4.3 (original reported figures) | Original 768-item corpus **as collected**, i.e. containing the uncorrected D1F8/D2R8 gold formula and the frictionless-qualifier-dropped distractor text for D1F5/D2R5/D2R6/D2R8. This is the corpus all originally-reported (later partially retracted) figures are drawn from. |
| `corpora/gpt4o/d1f8_d2r8_48item_buggy/` **[REQUIRED]** | Table 10 ("Buggy gold" column), §4.3, §4.14 | The 48-item D1F8/D2R8 matrix (2 families × 3 instances × 2 languages × 4 conditions) on the pre-fix gold formula and pre-fix (ambiguous) body text. |
| `corpora/gpt4o/d1f8_d2r8_48item_goldfix_only/` **[REQUIRED]** | §4.14 ("gold-fix-only corpus", the intermediate 11/12 figure) | Gold formula and explicit body text corrected; **frictionless qualifier still absent**. This is the corpus that produced the now-superseded 11/12 misattribution figure and the 6/6-vs-5/6 non-asymmetry — both since re-attributed to the missing qualifier. |
| `corpora/gpt4o/frictionless_restored_36item/` **[REQUIRED]** | §2.2, §4.14 (the "fully-corrected" 6/12 figure), §5.2, §7 | The 36 regenerated cells (not 48 — see `generator/CHANGELOG_defects.md` for which family–condition–language cells were actually affected: D1F5 6 items, D2R5 12 items, D2R6 6 items, D2R8 12 items). This is the corpus underlying every "fully-corrected" figure reported for D1F8/D2R8 in §4.14, §5.2, and §7. |
| `corpora/gpt4o/shared_80item_pool/` **[REQUIRED]** | §4.12, Figure 2 (partial) | The 80 items recovered from Claude's original stratified sample via `run_id` cross-reference (see §2.2 below), on which GPT-4o was freshly run. Already post-fix on all three defects since it derives from Claude's post-fix corpus. |

### 2.2 Claude Opus 4.8

| File | Supports | Note |
|---|---|---|
| `corpora/claude/main_768/` **[REQUIRED]** | Table 4, §4.6 | Full 768-item corpus, generated 2026-07-11, after all three generator fixes. Problem text already contains the explicit D1F8/D2R8 body-force framing and the frictionless qualifier. |
| `corpora/claude/stratified_80item/` **[REQUIRED]** | §3.2, §3.5 (IRR), §4.6, §4.11, §4.12 | The exact 80-item stratified English-language sample (full Tier-4 population + proportional Tiers 1–3) referenced by `run_id` in §4.12. This is the sample GPT-4o was later run on for the cross-model pool comparison. |
| `corpora/claude/no_step3_20item/` **[REQUIRED]** | §4.6, Table 8 | The 20-item (7 independently-drawn instances) no-Step-3 ablation set, originated with Claude and reused verbatim for DeepSeek. |
| `corpora/claude/tier4_confound_free_2item_pilot/` **[SUPPORTING]** | §4.6 (small-sample pilot, superseded by §4.8) | The rewritten τ-trap Tier-4 items used in the small-sample pilot. |

### 2.3 DeepSeek-v4-pro

| File | Supports | Note |
|---|---|---|
| `corpora/deepseek/main_768/` **[REQUIRED]** | Table 4, §4.7 | Full 768-item corpus, generated 2026-07-12, after all three generator fixes. |
| `corpora/deepseek/stratified_80item/` **[REQUIRED]** | §4.7 | 80-item stratified sample (77/80 scored — see annotation section for the 3 unscored items and the data-handling incident). |
| `corpora/deepseek/no_step3_20item/` **[SUPPORTING]** | §4.7, Table 8 | Same 20 items as Claude's set (`corpora/claude/no_step3_20item/`), re-run on DeepSeek. |

### 2.4 Unified Cross-Model Ablation (§4.8)

| File | Supports | Note |
|---|---|---|
| `corpora/unified_tier4_ablation_20item/` **[REQUIRED]** | §4.8, Table 9 | The 20 genuinely-independent (family, instance) draws — 12 full Tier-4 population + 8 Tier-1 anchors — run under both standard and no-Step-3 prompts, all three models. |

---

## 3. Raw Model Responses

Organize as `responses/{model}/{corpus_version}/{prompt_group}/{condition}/`. Recommended minimum set:

| Directory | Supports | Note |
|---|---|---|
| `responses/gpt4o/main_768_buggy/group_A/` **[REQUIRED]** | Table 5, §4.1 (H1 accuracy) | |
| `responses/gpt4o/main_768_buggy/group_C/` **[REQUIRED]** | Table 6, §4.2 (H2 annotation) | |
| `responses/gpt4o/d1f8_d2r8_48item_buggy/group_C/` **[REQUIRED]** | Table 10 buggy column, §4.3 | |
| `responses/gpt4o/d1f8_d2r8_48item_goldfix_only/group_C/` **[REQUIRED]** | §4.14 intermediate figures | |
| `responses/gpt4o/frictionless_restored_36item/group_C/` **[REQUIRED]** | §4.14 fully-corrected figures, §5.2, §7 | |
| `responses/gpt4o/shared_80item_pool/group_C/` **[REQUIRED]** | §4.12 | |
| `responses/claude/main_768/group_A/` **[REQUIRED]** | §4.6 accuracy figures | |
| `responses/claude/main_768/group_C/` **[REQUIRED]** | §4.6 five-dim annotation | |
| `responses/claude/no_step3_20item/` **[REQUIRED]** | Table 8, §4.6 | |
| `responses/deepseek/main_768/group_A/` **[REQUIRED]** | §4.7 accuracy figures | |
| `responses/deepseek/main_768/group_C/` **[REQUIRED]** | §4.7 five-dim annotation | |
| `responses/deepseek/no_step3_20item/` **[REQUIRED]** | Table 8, §4.7 | |
| `responses/unified_tier4_ablation_20item/{model}/{std,no_step3}/` **[REQUIRED]** | §4.8, Table 9 | |
| `responses/demand_controls/dim3_8item/{model}/{baseline,in_question}/` **[REQUIRED]** | §4.9 | |
| `responses/demand_controls/dim4_6item/{model}/{baseline,in_question}/` **[REQUIRED]** | §4.9 | |
| `responses/appendix_a_math/` **[SUPPORTING]** | Appendix A | M1–M5, all conditions, all three models. |

**Note on scope:** Group A responses for the full 768-item corpora (used only for accuracy/H1/H4) may be included in full or, if repository size is a constraint, restricted to the human-verified subsets explicitly named in the paper (e.g., the 144-item H4 sample in §4.4) plus a representative sample. Group C responses (used for all five-dimensional annotation) should be included in full, since every annotation figure in the paper traces back to them.

---

## 4. Annotation Sheets

This is the section most likely to be scrutinized directly by reviewers, since it underlies every dim1–dim5 figure and the reliability claims (Krippendorff's α).

| File | Supports | Note |
|---|---|---|
| `annotations/gpt4o_192item_main.csv` **[REQUIRED]** | Table 6, §4.2 | dim1–dim5 + fpf, single annotator, Chinese-language main corpus. |
| `annotations/gpt4o_80item_IRR_rater1.csv` **[REQUIRED]** | §3.5, §4.2 (Krippendorff's α = 1.000) | Rater 1's independent raw scores, **pre-reconciliation**. |
| `annotations/gpt4o_80item_IRR_rater2.csv` **[REQUIRED]** | §3.5, §4.2 | Rater 2's independent raw scores, **pre-reconciliation**. Both files are necessary to recompute α independently; the reconciled table alone does not permit this. |
| `annotations/gpt4o_80item_IRR_reconciled.csv` **[REQUIRED]** | Table 6 (80-item IRR figures), §4.2 | Post-reconciliation agreed scores. |
| `annotations/claude_80item_human.csv` **[REQUIRED]** | §4.6 | Independent human rating. |
| `annotations/claude_80item_AIpreview.csv` **[REQUIRED]** | §4.6, §4.14 (annotation hinge) | AI-preview scores prior to reconciliation. |
| `annotations/claude_80item_reconciled.csv` **[REQUIRED]** | §4.6, Figure 2 | Final reconciled scores used in reported figures. |
| `annotations/deepseek_80item_human.csv` **[REQUIRED]** | §4.7 | 77/80 scored; note the 3 unscored items and the data-handling incident (long-response handling failure) in an accompanying note file. |
| `annotations/deepseek_80item_AIpreview.csv` **[REQUIRED]** | §4.7 | |
| `annotations/deepseek_80item_reconciled.csv` **[REQUIRED]** | §4.7, Figure 2 | |
| `annotations/d1f8_d2r8_dim2_clean_control.csv` **[REQUIRED]** | §4.14, bug report §4 | Chinese-language dim2 scoring, gold-fix-only stage. Named directly in the bug report. |
| `annotations/d1f8_d2r8_dim2_annotation_sheet_en_distractor.csv` **[REQUIRED]** | §4.14, bug report §4 | English-language dim2 scoring (`annotation_sheet_en_d2r8_distractor_blank.csv` in the bug report). |
| `annotations/d1f8_d2r8_hinge_item_level.csv` **[REQUIRED]** | §4.14 ("annotation call the misattribution rests on") | **Item-by-item** comparison of human dim2 vs. AI-preview dim2 on the fully-corrected D2R8 distractor items — not just the aggregate 6/12 vs. AI-preview count. This is the file a reviewer needs to independently check the annotation-standard dispute the paper's central surviving finding rests on. |
| `annotations/no_step3_20item_claude.csv` **[REQUIRED]** | Table 8 | |
| `annotations/no_step3_20item_deepseek.csv` **[REQUIRED]** | Table 8 | |
| `annotations/unified_tier4_ablation_120response_lenient.csv` **[REQUIRED]** | Table 9 (lenient columns) | |
| `annotations/unified_tier4_ablation_120response_strict_lexical_pass.csv` **[REQUIRED]** | Table 9 (strict columns), §4.8 | The automated lexical first-pass output, **before** human reconciliation. |
| `annotations/unified_tier4_ablation_120response_strict_reconciled.csv` **[REQUIRED]** | Table 9 (strict columns, final) | Post-human-reconciliation strict-standard scores. |
| `annotations/demand_control_dim3_8item.csv` **[REQUIRED]** | §4.9 | |
| `annotations/demand_control_dim4_6item.csv` **[REQUIRED]** | §4.9 | |
| `annotations/appendix_a_math_all.csv` **[SUPPORTING]** | Appendix A | M1–M5, all cells. |

---

## 5. Bug Reports and Defect Records

| File | Supports | Note |
|---|---|---|
| `bug_reports/bug_report_d1f8_d2r8.md` **[REQUIRED]** | §4.14, §6 | Already prepared; documents the gold-formula defect mechanism, scope, and pre/post-fix comparison. |
| `bug_reports/bug_report_frictionless_qualifier.md` **[REQUIRED — TO BE PREPARED]** | §2.2, §4.14, §6 | Should follow the same format as the D1F8/D2R8 report: defect mechanism (qualifier silently dropped from distractor-condition text in an earlier generator version), the exact list of 36 affected cells, before/after comparison data, and verification that this defect does not explain the D2R5 gear-mesh contamination (already stated in §6, but the underlying comparison data should be included here). |
| `bug_reports/rc_rl_charge_discharge_defect.md` **[REQUIRED]** | §4.13, §6 | Discovery record: description of the textual ambiguity, confirmation that the RL analogue produced zero confirmed confusion, and the raw-text reading methodology ("read directly, raw text, not annotation labels") applied to all three models' full 768-item corpora. |
| `bug_reports/rc_family_raw_read_deepseek.csv` **[REQUIRED]** | §4.13 (19/28 confirmed direction-confusion) | Item-level record of which RC-family isomorphic/distractor responses were read and classified as confirmed scenario-confusion vs. genuine reasoning failure. |
| `bug_reports/rc_family_raw_read_claude.csv` **[REQUIRED]** | §4.13 (2/108 confirmed cases) | Same, for Claude's 2 confirmed cases. |
| `bug_reports/rc_family_raw_read_gpt4o.csv` **[SUPPORTING]** | §4.12 (5 of 11 accuracy failures on shared pool) | |

---

## 6. Statistical Analysis Scripts

| File | Supports | Note |
|---|---|---|
| `analysis/mcnemar_tost.py` **[REQUIRED]** | §3.4, all McNemar/TOST results (H1 for all three models, Table 9's paired tests) | Should reproduce every reported McNemar b/c count and TOST CI directly from the annotation/response files above. |
| `analysis/wilson_ci.py` **[REQUIRED]** | §3.4, all reported 95% CIs | |
| `analysis/fisher_exact.py` **[REQUIRED]** | §4.14 (familiar-vs-abstract p = 0.08) | |
| `analysis/generate_table6.py` … `analysis/generate_table10.py` **[SUPPORTING]** | Tables 6–10 | One script per table, taking the relevant annotation CSV(s) as input, is preferable to a single monolithic script — makes it easier for a reviewer to check one table in isolation. |
| `analysis/generate_figure1.py` **[SUPPORTING]** | Figure 1 | Note in the script header that this figure is schematic/illustrative and not derived from study data (per the figure caption) — the script should not attempt to draw from experimental results. |
| `analysis/generate_figure2.py` **[REQUIRED]** | Figure 2 | |

---

## 7. Metadata and Reproducibility Records

| File | Supports | Note |
|---|---|---|
| `metadata/api_call_logs/` **[REQUIRED]** | Table 4, §3.6 | Timestamped call logs or equivalent record substantiating the data-collection date ranges (GPT-4o: 2026-06-25–07-17; Claude: 2026-07-11; DeepSeek: 2026-07-12). |
| `metadata/decoding_config.json` **[REQUIRED]** | Table 4 | Full decoding parameters per model, including the DeepSeek `max_tokens` change from 1500 → 8000 and the date/reason (12.1% empty-response rate at the lower ceiling). |
| `metadata/deepseek_data_handling_incident.md` **[SUPPORTING]** | §4.7 (3/80 unscored) | Brief note on the incident affecting unusually long responses. |

---

## 8. Cross-Reference Index (by Paper Element)

For convenience, a reverse index — paper element → file(s) — is maintained separately at `INDEX_by_paper_section.csv`, with columns `paper_section, table_or_figure, claim_summary, file_path(s)`. This is generated from the tables above and should be regenerated if any file is renamed or moved.

---

## Notes for Reviewers

- Figures that were **originally reported and later retracted or revised** (the 9/12 vs. 1/12 familiar/abstract interaction; the 11/12 pooled misattribution rate; the English/Chinese narrative-vs-number dissociation) are preserved here in their original form, alongside the corrected versions, specifically so the retraction can be independently verified rather than taken on trust. See `bug_reports/bug_report_d1f8_d2r8.md` and §4.14 of the paper for the full account.
- The familiar-vs-abstract asymmetry has been tested across **three successive corpus versions** as each generator defect was identified and fixed (buggy gold → gold-fix-only → fully-corrected). All three sets of results are included (§2.1 above) so reviewers can assess this multiple-look history directly, consistent with the paper's own caution on this point (§4.14, §6).
- No model alias used in this study is a pinned, dated snapshot (Table 4); the metadata in Section 7 is provided so a reviewer attempting exact reproduction understands the boundaries of what can be guaranteed to match.
