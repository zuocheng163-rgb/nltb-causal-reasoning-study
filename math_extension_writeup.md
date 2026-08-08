# Exploratory Cross-Domain Extension: Deterministic Mathematics

*Exploratory sub-study, outside the H1–H4 confirmatory family. All numbers below
are final human annotations (single rater; AI-preview agreement noted where
relevant). Supersedes the earlier M5-only draft.*

## Motivation and scope

The core benchmark is physics. This extension asks whether the same
causal-reasoning signatures appear in a second family of domains that satisfy the
methodology's precondition — an objective, deterministic, single cause→effect
ground truth per item. Five parametric families were built, each bilingual
(English/Chinese) with the same four-variant surface design as the physics
benchmark:

| family | tier | relation | causal structure probed |
|---|---|---|---|
| M1 uniform motion | 1 | `d = v·t` | speed·time → distance |
| M2 simple interest | 2 | `I = P·r·t` | principal·rate·time → interest (linear, not compounding) |
| M3 percentage chain | 3 | `final = base·(1+a)·(1−b)` | multiplicative composition (ordering) |
| M4 concentration mixing | 3 | `c_f = (V₁c₁+V₂c₂)/(V₁+V₂)` | conservation of solute |
| M5 redundant-given | 3 | `net = base+bonus−deduction` | variable parsimony (dim4) probe |

M1–M4 were run as a 20-item paired standard-vs-no-Step-3 ablation (5 items each,
3 models, balanced en/zh). M5 is a separate 5-item probe engineered so that
variable parsimony (dim4) *can* fail (see §M5). Two targeted demand controls were
run afterwards to interpret the ablation results (§Demand controls). Models:
GPT-4o, Claude Opus 4.8, DeepSeek V4-pro, temperature 0. Accuracy is scored
automatically; dimensions dim1–dim5 are human-annotated (0/1).

Throughout, **accuracy is at ceiling (100%)** — every model solves every item
correctly in every condition. The entire signal is in the causal-reasoning
dimensions.

## M1–M4: the causal-framing (dim3) collapse under scaffold removal

With the full five-step scaffold, causal-direction articulation (dim3) is near
ceiling; removing the "state the causal relationship" step collapses it, while all
other dimensions stay at ceiling (dim1, dim2, dim4, dim5 = 100% — dim4 is
structurally unfailable here, as every intermediate lies on the minimal path).

| condition | dim3 | fpf |
|---|---:|---:|
| standard (5-step) | 97% | 97% |
| no_step3 (4-step) | 37% | 37% |

By model (dim3 standard → no_step3): GPT-4o 100% → 20%, Claude 100% → 45%,
DeepSeek 90% → 45%. By family the collapse is steepest in the simplest families
and partial in the causal-trap families:

| family | dim3 standard | dim3 no_step3 |
|---|---:|---:|
| M1 uniform motion | 93% | 0% |
| M2 simple interest | 93% | 13% |
| M3 percentage chain | 100% | 67% |
| M4 concentration mixing | 100% | 67% |

The trivial families reduce to bare formulas once unprompted; the causal-trap
families (M3 ordering, M4 conservation) retain more framing because the mechanism
is naturally verbalised. This replicates the physics `no_dim3_instruction` result
(near-ceiling dim3 was "largely prompt compliance"). **Crucially, this ablation
alone cannot distinguish a capability loss from a demand effect** — in no_step3
neither the scaffold nor the question requests causation, so omitting it may simply
be answering what was asked. The demand controls (§) resolve this.

## M5: the parsimony (dim4) probe and an accuracy/parsimony dissociation

In M1–M4, dim4 cannot fail (no unnecessary-intermediate lure). M5 supplies one —
the math analogue of the physics RC/RL τ-over-derivation trap. Net pay is
`base + bonus − deduction` with all three quantities given; a bonus *rate* is also
given such that `bonus = base × rate`, but the two are stated as unlinked facts.
Re-deriving the (already given) bonus as `base × rate` is an unnecessary
computation. Because it equals the given bonus, **accuracy is unaffected either
way; only dim4 separates the behaviours.** dim4 is scored strictly: any `base ×
rate` computation, including a verification check, fails. (A first M5 version that
spelled out the relationship was too transparent — all models flagged the
redundancy; the items were revised to unlinked facts. A new error code,
`E11 — redundant/unnecessary derivation`, was added to the taxonomy; 22/30 rows
carry it. Human/AI-preview agreement on dim4 was near-complete.)

| dimension | pass (n=30) |
|---|---:|
| dim1 | 100% |
| dim2 | 63% |
| dim3 | 70% |
| **dim4** | **27%** |
| dim5 | 100% |
| accuracy | 100% |

**22 of 30 responses recompute the given bonus** — a clean accuracy = 100% /
dim4 = 27% dissociation: models reach the right number while performing a
derivation the problem did not require. Per-model profiles differ qualitatively:

| model | dim2 | dim4 | behaviour |
|---|---:|---:|---|
| GPT-4o | 10% | 10% | lists the rate as a *required variable* and recomputes it — consistent non-parsimony |
| Claude Opus 4.8 | 100% | 20% | *correctly excludes* the rate as redundant, then computes it anyway as a "verification" |
| DeepSeek V4-pro | 80% | 50% | most parsimonious — usually excludes and skips the recomputation |

Claude's pattern is the sharpest: it explicitly states the rate is redundant
(dim2 = 100%) yet still computes it, a within-model comprehension/behaviour
dissociation ("knows it is unnecessary, does it anyway").

## Demand controls: both deficits are on-demand, not capability

Two controls move the relevant demand from the scaffold into the **question text**,
holding the reduced scaffold fixed, to test whether the ablation collapses reflect
inability or merely default behaviour.

**dim3 demand control (Condition C).** Six items that scored dim3 = 0 under
no_step3 were re-run with the 4-step (no-Step-3) scaffold but an explicit
in-question request to "state the causal relationship — which quantity causes
which." dim3 recovered from **17% to 100%** (human, 18/18; zero disagreement with
AI-preview) — every response stated the correct causal *direction*, including
M3's subtle multiplicative ordering ("the second percentage acts on the new price,
not the original") and M2's non-compounding nuance.

**dim4 demand control.** The five M5 items were re-run, on both scaffolds, with a
general in-question parsimony instruction ("use only the variables necessary to
answer, and do not perform any calculation that is not required"). dim4 recovered
substantially:

| scaffold | baseline (no instruction) | + parsimony instruction |
|---|---:|---:|
| standard | 40% | 80% |
| no_step3 | 13% | 93% |

By model, Claude complied fully (100%/100%), DeepSeek 80%/100%, and GPT-4o was the
most instruction-resistant (60%/80%) — a small residual reflex.

**Unified conclusion.** Accuracy is 100% throughout, and both causal-reasoning
behaviours recover to near-ceiling when explicitly demanded — by the scaffold *or*
by the question:

| behaviour | default (no demand) | on explicit demand |
|---|---:|---:|
| dim3 — state causal direction | 17–37% | 100% |
| dim4 — avoid redundant computation | 13–40% | 80–93% |

The ablation collapses therefore reflect **removal of the demand, not a loss of
capability.** Current LLMs neither spontaneously narrate causal structure nor
spontaneously compute parsimoniously, but they do both reliably on request. The
one residual asymmetry is a matter of degree: dim3 recovered fully (18/18) whereas
dim4 recovered to ~90% with a small GPT-4o residual that recomputes even when told
not to.

## Limitations

- **Exploratory and small.** Five items per family, five cells per model×condition;
  all model/condition and demand-control contrasts are directional, not
  statistically inferential. Outside the H1–H4 confirmatory family.
- **Single trap / single rater.** M5 probes one redundancy structure; dimensions
  were annotated by one rater (agreement reported against an automated first-pass,
  not a second human).
- **Strict-rule dependence for dim4.** Most baseline dim4 failures are
  verification-style recomputations; the strict rule (fixed in advance,
  MATH_RUBRIC_NOTES.md §6) counts them, and a lenient rule would largely invert the
  baseline dim4 numbers. The demand-control *recovery* is robust to this choice.
- **On-demand ≠ spontaneous.** The controls establish that models *can* produce
  these behaviours on request; they do not show the behaviours are engaged
  spontaneously, and by default they largely are not.
