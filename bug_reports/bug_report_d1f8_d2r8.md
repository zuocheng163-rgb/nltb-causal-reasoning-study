# Bug Report: D1F8 / D2R8 Gold-Formula Error (contact force / coupling torque on the wrong body)

**Status:** fixed at source in `generate_benchmark.py`; GPT-4o re-run on corrected items (`nltb_results_d1f8_d2r8_corrected.jsonl`). Claude and DeepSeek corpora were generated *after* the fix and are unaffected (verified below).

## 1. The defect

`_compute_D1F8` (two-body contact force) and `_compute_D2R8` (rotational coupling torque) computed the requested inter-body quantity using the **wrong body** — `m2 / I2` instead of `m1 / I1`.

- **Wrong (old) gold:** `F_contact = m2 · a` (D1F8); `τ_coupling` derived from `I2` (D2R8).
- **Correct gold:** `F_contact = m1 · a` (D1F8); coupling torque from `I1 · α` (D2R8).

The error was compounded by an **ambiguous question text** that never stated which body received the applied force (e.g. old D1F8: *"Two boxes are pushed together … Box 1 (front, 6 kg) is in contact with Box 2 (rear, 3 kg)"* — no force target). The fix makes the text explicit (*"a force is applied to Box 2 (rear) from behind, pushing it into Box 1 (front)"*) **and** corrects the gold to the front body.

Discovered by cross-referencing (a) an explicit hand derivation of "force on the front box/disc", (b) the human annotator's recorded reasoning on the 8 flagged Tier-4 failures, and (c) the fact that the original text under-specified the setup.

## 2. Magnitude of change (GPT-4o, Group C, repeat 0)

Example: `D1F8_001` gold `F_contact` 12 N (buggy) → 6 N (correct) — a factor-of-2 change.

Before/after accuracy on the 48-item matrix (2 families × 3 instances × 4 conditions × 2 languages):

| family × condition | OLD (buggy) | CORRECTED |
|---|---|---|
| D1F8 standard | 5/6 | 6/6 |
| D1F8 isomorphic | 1/6 | 6/6 |
| D1F8 distractor_familiar | 3/6 | 6/6 |
| D1F8 distractor_alien | 4/6 | 4/6 |
| D2R8 standard | 3/6 | 6/6 |
| D2R8 isomorphic | 1/6 | 6/6 |
| D2R8 distractor_familiar | 0/6 | 3/6 |
| D2R8 distractor_alien | 0/6 | 2/6 |

**17 of the 48 items** had the model's answer matching the *buggy* gold (scored acc=1 on a physically-wrong value); old accuracy on these families was corrupted in both directions.

## 3. Affected scope (what used the buggy items)

| Corpus | D1F8/D2R8 status | Evidence |
|---|---|---|
| **GPT-4o original main corpus** (H1 accuracy; §4.3 48-item matrix) | **BUGGY** | ambiguous text + `m2/I2` gold |
| GPT-4o corrected re-run (regen, Group C, 48 items) | corrected | this bug report |
| GPT-4o on Claude's 80-item pool (§4.12) | corrected | pool drawn from Claude's post-fix corpus |
| **Claude** full-768 corpus | **corrected** | problem text is the explicit version ("applied to Box 2 (rear) … into Box 1 (front)") |
| **DeepSeek** full-768 corpus | **corrected** | identical explicit text |

**Only GPT-4o's original corpus was affected.** Claude and DeepSeek were generated on 2026-07-11 / 07-12, after the 07-03 fix, so no model re-run is required for them.

## 4. Effect on the §4.3 causal-misattribution finding (verified on corrected GPT-4o data, both languages)

Corrected dim2 is human-annotated in both languages: Chinese via the `clean_control` sheet, English via `annotation_sheet_en_d2r8_distractor_blank.csv` (2026-07-10). Full corrected D2R8-distractor picture:

| language | misattribute (dim2=0) | correct answer (acc=1) | **misattribute AND correct** |
|---|---|---|---|
| English | 6/6 | 5/6 | **5/6** |
| Chinese | 5/6 | 0/6 | 0/6 |

- **Core misattribution SURVIVES** on corrected gold in both languages (11/12). Genuine model reasoning, not a gold-formula artifact.
- **The "reaches the numerically correct answer despite a wrong causal narrative" dissociation SURVIVES — in English (5/6).** The model credits the decoy (`k_t` / friction) as the causal source of the coupling torque while solving correctly via I·α and reaching the exact gold answer. This is the intact "accuracy cannot substitute for causal annotation" case. *(An earlier Chinese-only reading suggested this dissociation was a buggy-gold artifact; the English annotation corrects that.)*
- **Language asymmetry (new, corrected-data finding):** in Chinese the same misattribution also corrupts the number (0/6 correct), whereas in English it stays narrative-only (5/6 correct).
- **PARTIALLY RETRACTED — the "familiar-schema (9/12) vs abstract (1/12)" interaction:** the specific *magnitudes* were a gold-formula artifact and are retracted. The gold-fix-only corpus (qualifier absent) showed familiar 6/6 vs alien 5/6 (no asymmetry) — but that abstract cell was inflated by the still-missing frictionless qualifier. On the **fully-corrected** data (frictionless_fix, all three fixes) the familiar>abstract asymmetry **directionally reappears: familiar 5/6 vs abstract 1/6** (Fisher p=0.08, n=6/cell) — a small-sample directional signal, neither cleanly retracted nor established. Mechanism: `k_t` torsional-stiffness-schema capture (the familiar "coupled discs on a shaft" evokes a torsional-spring model; the abstract "orbital rings" framing does not), qualifier-independent.
- **D1F8 sub-finding vanishes:** the old "2/12 English-specific no-relative-motion fallacy" does not appear on corrected data (dim2 0/12).

## 4b. Cross-contamination with the frictionless-qualifier defect (D2R8 is in both)

D2R8 is one of the four families affected by the *separate* frictionless-qualifier defect (dropped qualifier in distractor text; D1F5/D2R5/D2R6/D2R8). The gold-fix regen (`nltb_results_d1f8_d2r8_corrected.jsonl`) fixed **only** the gold formula + explicit body text; its D2R8 distractor text still reads "common shaft," **not** "common frictionless shaft." So the **11/12** figure above is on gold-corrected-but-qualifier-absent text.

The fully-corrected D2R8 data (gold + text + frictionless qualifier) comes from a different re-run, `nltb_results_frictionless_fix.jsonl` ("common frictionless shaft"), where GPT-4o's D2R8 misattribution is **6/12 (~50%)**. §4.14 leads with 6/12 for this reason.

Crucially, the surviving 6/12 misattribution on qualifier-present text is driven by the **`k_t` torsional-stiffness decoy** (rigid coupling modeled as a torsional spring → τ=0 or a fabricated `k_t` equilibrium equation), **not** the friction decoy `μ_k`. The frictionless qualifier neutralizes `μ_k` but not `k_t`, so the misattribution is genuine independent of the qualifier. The friction-crediting cases — the ones the missing qualifier would confound — are concentrated in the qualifier-absent 11/12 corpus, which is a second reason not to lean on that figure.

## 5. Annotation-standard note (the hinge of the finding)

On these 6 English items the human annotation (dim2=0 for all 6) and the AI-preview (dim2=1 for 5 of 6) disagree. The disagreement is exactly the rubric call the finding rests on: does crediting a decoy as the causal *source* while using the correct equations fail dim2? The human reading (yes — dim2 evaluates causal-variable identification, not numeric execution) is authoritative here and is what makes the dissociation hold; it should be stated and defended explicitly in §4.3/§4.14, since a reviewer adopting the AI-preview's stricter-on-numerics reading would score these as clean and the dissociation would weaken.
