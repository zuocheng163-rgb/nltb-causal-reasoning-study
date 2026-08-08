# Bug Report: Frictionless-Qualifier Drop in Distractor-Condition Text (D1F5 / D2R5 / D2R6 / D2R8)

**Status:** fixed at source in `generate_benchmark.py`; GPT-4o re-run on the affected cells (`nltb_results_frictionless_fix.jsonl`). Claude and DeepSeek corpora were generated *after* the fix and are unaffected (verified below). This is the companion to `bug_report_d1f8_d2r8.md`; D2R8 is affected by **both** defects, and the interaction between them is documented in §4 below.

## 1. The defect

Four distractor families (D1F5, D2R5, D2R6, D2R8) plant a friction coefficient (or, for D2R8, a coupling stiffness alongside a friction coefficient) as a causally irrelevant decoy. Their `standard` and `isomorphic` conditions state a "frictionless" qualifier that makes the friction decoy's irrelevance explicit. In an earlier generator version the qualifier was **silently dropped from the distractor-condition text only**, so the distractor conditions presented the friction decoy *without* stating that the system is frictionless.

- **Wrong (old) distractor text:** e.g. D2R8 — "Two discs … are coupled on a **common shaft**." (no "frictionless")
- **Correct (fixed) distractor text:** "Two discs … are coupled on a **common frictionless shaft**."

Consequence: on the buggy text a model that treats the friction coefficient as relevant is responding to an under-specified scenario (friction not excluded), which is not cleanly a causal-misattribution. The fix restores the qualifier so the decoy's irrelevance is stated with equal explicitness across all four conditions (matching the paper's §2.2 description).

Found via `validate_pipeline.py` plus manual audit. Both the generator and the regression guard were updated.

## 2. Affected scope (only GPT-4o's original corpus)

| Corpus | frictionless qualifier in D2R5/D2R8 distractor text | Evidence |
|---|---|---|
| **GPT-4o original main corpus** | **absent** | "common shaft", "coupling friction coefficient μ_k" with no frictionless statement |
| GPT-4o D1F8/D2R8 gold-fix regen (`nltb_results_d1f8_d2r8_corrected.jsonl`) | **absent** | fixed gold + explicit body text, but qualifier not restored |
| GPT-4o frictionless re-run (`nltb_results_frictionless_fix.jsonl`) | present | "common frictionless shaft" |
| **Claude** full-768 corpus | **present** | generated 2026-07-11, post-fix |
| **DeepSeek** full-768 corpus | **present** | generated 2026-07-12, post-fix |

Because Claude and DeepSeek were generated after the fix, **no re-run is required for them.** Only GPT-4o's original corpus carried the defect, and GPT-4o was re-run on the affected cells.

## 3. Re-run composition (36 cells, not 48)

Only the family–condition–language cells where the qualifier had actually been dropped were regenerated (some cells were never affected):

| Family | Cells re-run | Count |
|---|---|---|
| D1F5 | zh distractor_familiar + zh distractor_alien (3 instances each) | 6 |
| D2R5 | en+zh distractor_familiar + en+zh distractor_alien | 12 |
| D2R6 | en+zh distractor_familiar | 6 |
| D2R8 | en+zh distractor_familiar + en+zh distractor_alien | 12 |
| **Total** | | **36** |

D1F5's English distractor conditions and D2R6's `distractor_alien` were not missing the qualifier and were not regenerated. The re-run uses fresh parameter draws (the original rng sequence is not recoverable), so it is a valid test of *whether the fix changes model behavior for these families*, not a literal same-numbers paired re-run.

## 4. Effect on reported findings (verified on the qualifier-present re-run)

GPT-4o accuracy on the re-run (qualifier present), human-annotated dim2/con:

| Family | Accuracy | dim2 fail (misattribution) | con=1 (literal contamination) |
|---|---|---|---|
| D1F5 | 3/6 | 1/6 | 0/6 |
| D2R5 | 1/12 | 4/12 | **3/12** |
| D2R6 | 6/6 | 0/6 | 0/6 |
| D2R8 | 7/12 | 6/12 | 1/12 |

Two consequences for the paper:

- **The D2R5 gear-mesh contamination is a genuine model defect, not a qualifier artifact.** On qualifier-present text GPT-4o still fabricates a friction submodel and substitutes the decoy's numeric value (con = 3/12) *despite the explicitly stated frictionless condition*. This confirms §4.7's and §4.12's D2R5 findings, which are on qualifier-present pool text, and is stated as a verification in the paper's Limitations (§5.3 / §6). DeepSeek's and GPT-4o's D2R5 cases in the main text are likewise all on qualifier-present text.
- **The D2R8 misattribution (§4.14) survives, at a lower rate.** On the fully-corrected data (gold + text + frictionless qualifier all fixed) GPT-4o misattributes on 6/12 D2R8 distractor items (~50%), driven by the torsional-stiffness decoy `k_t`, which the frictionless qualifier does not neutralize. This is the figure §4.14 leads with; the gold-fix-only corpus's higher 11/12 was inflated by *this* still-missing qualifier.

## 5. Cross-contamination with the gold-formula defect (D2R8 surface-familiarity interaction)

D2R8 sits in both defect sets, and the two defects distorted the surface-familiarity × distractor interaction in **opposite directions** across corpus versions:

| Corpus version | D2R8 familiar (distractor_familiar) | D2R8 abstract (distractor_alien) |
|---|---|---|
| buggy gold (original) | 9/12 *(pooled with D1F8)* | 1/12 *(pooled)* |
| gold-fix only (qualifier still absent) | 6/6 | 5/6 |
| fully corrected (this fix applied) | 5/6 | 1/6 |

The gold-fix-only corpus showed *no* familiar/abstract asymmetry (6/6 vs 5/6) only because its missing frictionless qualifier inflated the abstract cell (unexcluded friction engaged as a decoy). With the qualifier restored, the abstract cell drops to 1/6 and a familiar-over-abstract asymmetry directionally reappears (5/6 vs 1/6, Fisher exact p = 0.08, n = 6/cell) — the same direction as the original claim. The paper (§4.14, §5.2, §6) reports this as a small-sample directional signal carrying a multiple-look history (tested across all three corpus versions), retracts only the specific magnitudes, and does not treat the reappearance as an established interaction.

## 6. Residual disclosure

The canonical benchmark file used for the main-corpus figures was not itself regenerated; the qualifier fix is verified via the 36-cell GPT-4o re-run and the natively-post-fix Claude/DeepSeek corpora. Any GPT-4o distractor-condition figure for D1F5/D2R5/D2R6/D2R8 drawn from the original main corpus should be read with the missing qualifier in mind (paper §2.2, §5.3).
