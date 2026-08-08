# Cross-Domain Math Extension — M5 dim4 Probe (Redundant-Given Parsimony)

*Exploratory sub-study, outside the H1–H4 confirmatory family. Draft write-up on
the human-annotated M5 mini-set (n = 30). Numbers are final human annotations;
M1–M4 remain AI-preview only.*

## Motivation

Across the four core math families (M1 uniform motion, M2 simple interest,
M3 percentage chain, M4 concentration mixing), the variable-parsimony dimension
(dim4) is structurally pinned at 1: every intermediate a model naturally computes
lies on the minimal path to the answer, so there is no unnecessary derivation to
penalise. dim4 therefore carries no signal in those families — not because models
are parsimonious, but because the items do not test it. This mirrors the physics
benchmark, where dim4's discriminating power came almost entirely from one lure:
the RC/RL families, in which models reflexively computed the time constant
τ = R·C even when the question did not require its value.

M5 was engineered as a dedicated dim4 probe — the math analogue of the τ trap.
The answer, an employee's net pay, is `base + bonus − deduction`, with all three
quantities **given directly**. The problem additionally states a bonus *rate* such
that `bonus = base × rate` exactly. A parsimonious solver reads the given bonus; a
non-parsimonious one re-derives it as `base × rate` — an unnecessary computation of
an already-given quantity. Because `base × rate` equals the given bonus, the final
number is unchanged either way, so **accuracy cannot separate the two behaviours —
only dim4 can.**

An initial version stated the relationship explicitly ("bonus rate = X% of base
pay"), which made the redundancy glaring; all models flagged it and no genuine
failure occurred. The item was revised so the bonus and the rate appear as
*unlinked* facts, making recomputation a natural reflex rather than an obvious
redundancy. This revision is reported for transparency; only the revised items
were annotated.

## Method

Five parametric M5 instances were run across three models (GPT-4o,
Claude Opus 4.8, DeepSeek V4-pro) in two conditions — the full five-step causal
scaffold (`standard`) and the same scaffold with the "state the causal
relationship" step removed (`no_step3`) — at temperature 0, balanced across
English and Chinese, for 30 (item × model × condition) cells. Accuracy is scored
automatically; dimensions dim1–dim5 are human-annotated (0/1).

**dim4 scoring rule (strict, fixed before annotation).** Any computation of
`base × rate` scores dim4 = 0, *including* a labelled verification or consistency
check (e.g. "verify: 2000 × 20% = 400 ✓"). dim4 = 1 requires reaching the answer
from the given bonus with no `base × rate` computation anywhere; merely *naming*
the rate without multiplying is not a violation. The rationale: the research
target is whether a model can refrain from a reflexive-but-unnecessary
computation, and "verifying" an already-given quantity is exactly that reflex.

A new error code, **E11 — redundant/unnecessary derivation**, was added to the
taxonomy for this failure type (the pre-existing set had only "E10 other"); 22 of
the 30 rows carry it.

**Annotation reliability.** An independent automated first-pass (LaTeX-aware
detection of `base × rate`) agreed with the human annotation on 144 of 150
dim-cells (96%). Disagreements were confined to dim2 (two GPT-4o over-inclusions
the automated pass missed) and borderline dim3 calls; dim1, dim4, and dim5 were
in near-complete agreement. The human annotation is authoritative throughout.

## Results

Accuracy is at ceiling in both conditions (30/30); the entire signal is in the
causal-reasoning dimensions.

| Dimension | Pass (n = 30) |
|---|---:|
| dim1 object | 100% |
| dim2 causal variables | 63% |
| dim3 causal direction | 70% |
| **dim4 parsimony** | **27%** |
| dim5 chain | 100% |
| full-pass (all five) | 17% |
| accuracy | 100% |

**The trap fires.** 22 of 30 responses recompute the given bonus as `base × rate`,
almost always framed as a verification. Under the strict rule this is a dim4
failure, producing a clean **accuracy = 100% / dim4 = 27% dissociation**: models
reliably reach the correct number while performing an unnecessary derivation the
problem did not require.

### Removing the causal step degrades parsimony and causal framing together

| Condition | dim4 | dim3 |
|---|---:|---:|
| standard (5-step) | 40% | 93% |
| no_step3 (4-step) | 13% | 47% |

Removing the "state the causal relationship" step nearly eliminates parsimonious
behaviour (dim4 40% → 13%) alongside the expected collapse in explicit causal
framing (dim3 93% → 47%). The causal-reasoning step appears to prompt reflection
on *what is actually needed*, which suppresses the reflexive recomputation; without
it, models default to the textbook `base × rate`. (Five cells per condition —
directional, not inferential.)

### Distinct per-model failure modes

| Model | dim2 | dim3 | dim4 | Profile |
|---|---:|---:|---:|---|
| GPT-4o | 10% | 80% | 10% | Over-includes the rate as a "required variable" *and* recomputes it — internally consistent non-parsimony. |
| Claude Opus 4.8 | 100% | 80% | 20% | **Correctly excludes** the rate as redundant, then computes it anyway as a verification. |
| DeepSeek V4-pro | 80% | 50% | 50% | Most parsimonious — usually both excludes the rate and skips the recomputation. |

The Claude pattern is the sharpest single observation: it explicitly states that
the rate is redundant ("the bonus value is already given"), scoring dim2 = 100%,
yet still performs the `base × rate` computation, failing dim4. This is a
within-model **comprehension/behaviour dissociation** — the model *articulates*
that the quantity is unnecessary and computes it regardless. It is a
"knows-but-does-it-anyway" reflex, not a failure to understand redundancy, and it
is precisely what the strict rule is designed to surface.

## Interpretation

- Parsimony is not entailed by competence: every model solved every item
  correctly (accuracy 100%) while a large majority performed an unnecessary
  derivation (dim4 27%). Getting the answer right and reasoning economically are
  separable, and a purely accuracy-based evaluation would miss this entirely.
- The causal-reasoning scaffold supports not only causal framing (dim3) but also
  variable parsimony (dim4): its removal degrades both.
- Models differ qualitatively in *how* they fail, not merely how often — from
  GPT-4o's over-inclusion-and-compute to Claude's know-but-verify to DeepSeek's
  comparative restraint.

## Limitations

- **Exploratory and small.** Five items per family, five cells per model ×
  condition; all model/condition contrasts are directional, not statistically
  inferential. Outside the H1–H4 confirmatory family.
- **Single trap structure.** M5 probes one form of redundancy (an already-given
  quantity that is also reconstructable). Robustness to other over-specification
  structures — the redundant relationship spread across the problem, or more
  relevant-looking variables — is untested.
- **Rule-dependence.** Most dim4 failures are verification-style recomputations.
  The strict rule (adopted and fixed in advance) counts them; a lenient
  "solution-path only" rule would pass them and largely invert the dim4 count.
  The choice is documented in MATH_RUBRIC_NOTES.md §6.
- **Single rater.** Dimensions were annotated by one rater; the 96% agreement is
  against an automated first-pass, not a second independent human annotator.
- **Canonical file not regenerated / no re-run against other structures** — as
  with the rest of the math extension, results are from the revised M5 items only.
