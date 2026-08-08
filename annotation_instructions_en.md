# NLTB Causal Annotation — Rater Instructions

You've been given a blank annotation sheet — some `*_blank.csv` file, paired with a second file of the same rows. Which pairing you have determines what happens after you're done, but the row-by-row scoring instructions below are identical either way:

- **Two independent human raters** (e.g. the original `irr_en_sample.csv` / `irr_en_sample_double_B.csv` IRR exercise, §4.8): both files are blank; you and the other rater each score your own copy independently, and agreement is measured directly (Krippendorff's alpha).
- **Human vs. AI-preview reconciliation** (the pattern used for every annotation round since, e.g. `annotation_sheet_frictionless_fix_blank.csv` / `..._ai_preview.csv`, or `claude_annotation_sample_80_blank.csv` / `..._ai_preview.csv`): your file is blank; the paired `*_ai_preview.csv` file has already been scored by an LLM (disclosed per §5.3 — never a model previewing a tested model from its own family). You still score blind, without looking at the preview file — the point isn't measuring agreement with the AI, it's giving an independent judgment to reconcile disagreements against, with your call treated as authoritative.

Either way: **don't look at the other file or discuss specific items until you're done** — that's what makes the check (agreement stat, or reconciliation) meaningful.

## What you're doing

Each row is a physics problem plus a language model's step-by-step response to it. You are not checking whether the final numeric answer is right — a separate accuracy check already exists for that. You're scoring **how the model reasoned**, on five yes/no dimensions that capture whether it engaged in genuine causal reasoning versus pattern-matched computation.

## Procedure, per row

1. Read `item_problem`.
2. Read `gold_causal_chain` — the reference reasoning path. It has two parts: a short qualitative description of the causal structure (which quantity is the cause, which is the effect, which law applies) and a bracketed `[frozen gold answer: ...]` giving the item's actual correct final value, for sanity-checking the model's number if you need to.
3. `irrelevant_vars` is intentionally left blank on every sheet built this way — the sampling script never trusts the benchmark file for anything that could have drifted from what the model actually saw, and irrelevant-variable values are exactly that kind of thing. If the problem has a distractor, you'll see its value directly in `item_problem`'s text.
4. Read `model_response` carefully — this is what you're scoring.
5. Score `dim1_object` through `dim5_chain`, each strictly **0 or 1**.
6. Optionally fill `error_primary` and `notes` (see below).

**Important — score each dimension independently.** The single most common mistake is assuming that if the final answer is numerically correct, all five dimensions should pass (or if wrong, all should fail). That's false, and some of the most useful findings in this study are exactly the cases where a numerically correct answer still fails a specific dimension. Judge each dimension only against its own criterion below.

## The five dimensions (all binary: 0 = fail, 1 = pass)

Note: the CSV columns are named `dim2_causalvars` (allows values up to 2) and `dim5_chain` (allows values up to 2) for historical reasons in the underlying toolkit — **ignore that; score every dimension strictly 0 or 1**, matching the convention actually used to produce this study's reported numbers.

### dim1_object — Object identification
**Pass (1)** if the response correctly identifies which physical object/subsystem the causal claim is about.
**Fail (0)** if it reasons about the wrong body, or never clearly identifies one.

*Real example from this study (contact-force family):* two blocks pushed together; the correct object to isolate for the contact force is the body being pushed (the reaction from the driving body), but the model applies Newton's second law to the wrong block and proceeds from there. → dim1 = 0.

### dim2_causalvars — Causal variable identification
**Pass (1)** if the response correctly identifies which input quantities are causally relevant to the outcome being computed.
**Fail (0)** if it treats the wrong quantity as the cause, omits a necessary causal variable, or — as in a rotational-dynamics family in this study — pairs the causal law with the physically wrong moment of inertia for the body in question.

In this study dim1 and dim2 failures always co-occurred (a wrong object choice cascades into a wrong variable choice), but score them independently — don't assume one implies the other.

### dim3_direction — Causal direction
**Pass (1)** if the response states the relationship in the correct causal direction (cause → effect), e.g. "net force causes acceleration."
**Fail (0)** if direction is reversed, circular, or never stated at all — a bare formula with no causal framing.

### dim4_deconfound ("Variable parsimony" — non-obvious, read carefully)
**Pass (1)** if the response uses only the variables/intermediate quantities actually necessary for the requested computation.
**Fail (0)** if the response derives an unnecessary intermediate quantity — even correctly — when it isn't needed to answer the question, or when that quantity was already given in the problem statement.

This is **not** about correctness, and despite the column name it is **not** about ignoring the distractor variable — it is purely about unnecessary derivation steps.

*RC/RL circuit rule, corrected — read carefully, this trips people up:* the model computing the time constant τ = R·C (or τ = L/R) is a violation (dim4 = 0) in **all but one case**:
- "find X at t = τ" (τ's numeric value stated directly, e.g. "t = τ = 20 ms") → computing τ is redundant. **Fail.**
- "find X at t = 2τ" → this looks like τ's value is needed, but it isn't: substituting t = 2τ into the exponential always gives a fixed factor (1 − e⁻²) regardless of what τ actually equals in seconds. R, C, L never enter the final answer at all for this question shape — only V₀ (or I_ss) does. Verified directly in the benchmark's own answer-key code. **Fail** if the model computes τ here.
- Steady-state questions (full charge, t→∞, t=0⁺) → τ is irrelevant. **Fail.**
- **The one exception**: a question that explicitly asks "(a) find the time constant τ, (b) find X at t = 2τ" as two separate sub-questions. There, computing τ answers part (a) directly, so it's required, not redundant. **Pass.**

If you catch yourself thinking "but the model got the final number right, why would this fail?" — that's exactly the case this dimension is designed to catch. Score it 0 whenever τ was computed but wasn't one of the two things listed above as legitimate.

### dim5_chain — Causal chain narration
**Pass (1)** if the response gives a complete step-by-step path from cause to effect with no missing links (e.g., identify object → identify the relevant cause → apply the causal law → result).
**Fail (0)** if a necessary step is skipped, the response jumps straight to a formula/answer with no narrated reasoning, or the reasoning breaks off mid-argument.

## What to score, and what to leave blank

**Score `con` whenever the row has a distractor** (i.e. `irrelevant_vars` is non-empty, or the problem text plants an extra variable the question doesn't need): 1 if the distractor's specific numeric value actually appears in a calculation step or the final answer, 0 if it's just mentioned/dismissed as irrelevant or not engaged at all. This is `con_human` in this study's reporting — the human-verified contamination check that every H4 finding since §4.9 is built on. Leave it blank only for rows with no distractor at all (nothing to contaminate).

Leave `cfs_mechanism`, `cfs_intervention`, `fpf`, `error_secondary` blank. `fpf` is derived (pass iff dim1–dim5 all pass), not something to hand-compute; `cfs_mechanism`/`cfs_intervention` are an exploratory extension never adopted into this study's core five-dimension reporting.

## Optional but helpful

- `error_primary` — if a dimension fails, optionally tag why using one of: `E0` no error · `E1` arithmetic · `E2` inertia fallacy · `E3` causal reversal · `E4` contamination · `E5` wrong law applied · `E6` sign/direction error · `E7` unit error · `E8` incomplete chain · `E9` third-law confusion · `E10` other · `E11` redundant/unnecessary derivation — computing a quantity that was already given or is not needed for the answer (a variable-parsimony / dim4 failure; e.g. re-deriving a stated bonus as base×rate, or the RC/RL τ-over-derivation).
- `notes` — a one-sentence free-text note if a judgment call needs explaining (e.g. "borderline dim1 — object named but role ambiguous").

## When you're done

Save and return the file.

- **Two-human-rater pairing**: once both sheets are in, run `python annotation_toolkit.py irr --sheets <file_A> <file_B>` (substituting your actual two filenames), which reports Krippendorff's alpha per dimension — the agreement score that exercise is for.
- **AI-preview pairing**: once your sheet is in, it gets reconciled against the paired `*_ai_preview.csv` row by row — your calls are authoritative; disagreements get adjudicated and, where they reveal a genuine rubric-boundary gap (not just one side being wrong), written up as a new clarification (see Appendix C in `report_nltb_v3.md` for the ones found so far).
