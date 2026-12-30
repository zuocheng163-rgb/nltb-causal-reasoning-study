> **Superseded.** This is the earlier long report, kept as a record. Several figures and conclusions in it were corrected later (scorer errors, item defects, truncated responses, prompt differences). Use the paper and `revision/` for current results; see `generator/CHANGELOG_defects.md`.

# NLTB v3.0: Evaluating Causal Reasoning in GPT-4o, Claude Opus 4.8, and DeepSeek-v4-pro on Newton's Laws

**Newton's Laws Triplet Benchmark — Version 3.0**

---

## Abstract

We evaluated three large language models — GPT-4o, Claude Opus 4.8, and DeepSeek-v4-pro — on the Newton's Laws Triplet Benchmark v3.0 (NLTB v3.0), a structured benchmark designed to probe whether LLMs engage in genuine causal reasoning or perform numerical computation from memorized templates. The benchmark comprises 768 items per model, spanning three physics domains (linear mechanics, rotational dynamics, RC/RL circuits), four surface conditions (standard, isomorphic surface rephrasing, and two distractor variants), two languages, and four difficulty tiers.

GPT-4o achieved 96.4% accuracy on standard items and showed no measurable sensitivity to surface isomorphism (McNemar p=0.549; TOST equivalence within ±5pp, p=0.023). Accuracy degraded at Tier 4 (multi-body, multi-variable problems), reaching 75.0%. Five-dimensional causal annotation of a 192-item Chinese-language corpus — object identification, causal-variable identification, causal-direction statement, variable parsimony, and causal-chain narration — found object and variable identification at ceiling (100%), causal-direction and chain-narration at ceiling under the instructed prompt (100%), and a genuine, intrinsic variable-parsimony failure in 59/192 (30.7%) of circuit responses: the model voluntarily re-derives a redundant time constant (τ = RC or L/R) even when explicitly instructed not to, confirmed by a targeted ablation. Distractor conditions produced a causal-misattribution failure in two-body coupling problems (D2R8): the model credits a planted decoy (coupling torsional stiffness or friction coefficient) as the physical source of the coupling torque. This misattribution survives correction of two independent generator defects (the D1F8/D2R8 gold formula and the frictionless-qualifier drop) at roughly a 50% rate (6/12), driven by the torsional-stiffness decoy; the originally-reported surface-familiarity × distractor **magnitudes** (9/12 vs. 1/12) were a gold-formula artifact and are retracted, though an asymmetry favoring the familiar framing directionally reappears on the fully-corrected data at small sample and with a multiple-look history (§4.14). Removing the prompt's explicit causal-statement instruction left chain-narration intact (8/8) but collapsed the causal-direction rate specifically at Tier 4 (0/4 vs. 4/4 at Tier 1), indicating the near-ceiling causal-direction rate substantially reflects instruction compliance on complex items rather than a uniformly spontaneous capability.

Claude Opus 4.8, evaluated on the identical 768-item design, outperformed GPT-4o on every accuracy condition (standard 99.0%, isomorphic 100.0%, distractor-familiar 95.3%, distractor-alien 100.0%) and reached ceiling at Tier 4 (100%, 48/48). An 80-item five-dimensional annotation sample found causal-direction, object/variable identification, and chain-narration at ceiling (80/80) and the same variable-parsimony pattern as GPT-4o (77/80, three redundant-τ failures). A no-Step-3 ablation replicated GPT-4o's own findings: chain-narration survives instruction removal, and a genuine, question-shape-specific preference to derive an unneeded time constant holds up even without the instruction. A family-specific language asymmetry replicated across all 3 available instances: one coupling-torque family fails causal-variable identification in Chinese but not English, while a structurally similar family stays clean in both languages.

DeepSeek-v4-pro, evaluated on the same design, scored below both other models at Tier 4 (61.5%) while remaining broadly comparable to GPT-4o elsewhere (standard 92.7%, isomorphic 91.1%, distractor-familiar 75.0%, distractor-alien 83.9%; overall 85.7%). An 80-item annotation sample and a 20-item ablation set — the latter reusing Claude's own frozen no-Step-3 items verbatim, holding item, prompt, and gold target fixed and varying only the model — found DeepSeek's causal-direction rate matches Claude's exactly (20/20, 100%) under the ablated prompt. Chain-narration does not match (17/20, 85.0%): three responses, reached only via a manual completion after the model's own reasoning failed to converge through the standard API even at a high token budget, construct an entirely fabricated friction-loss submodel around a designed-in irrelevant variable (a gear-mesh friction coefficient), substitute its value directly into the final calculation, and reach a wrong answer as a direct consequence — a genuine, human-confirmed case of distractor engagement, and a qualitatively different failure from a numeric perturbation of an otherwise-correct causal chain.

Across all three models, this report does not conclude anything about relative distractor-contamination resistance from raw distractor-condition accuracy: only GPT-4o's H4 claims rest on a human-verified check of whether a planted variable's numeric value appears in the calculation (`con_human`); the same check exists for Claude and DeepSeek only on small ablation samples, not at corpus scale. A unified, paired ablation covering the benchmark's entire Tier-4 population (12/12 instances) across all three models and both prompt conditions confirms that none of the three models' causal-direction rate collapses at Tier 4 the way GPT-4o's original small-sample test suggested, while the redundant-time-constant failure does, with zero prompt sensitivity (McNemar b=c=0 for every model) — this is the report's most strongly evidenced single finding. GPT-4o was additionally run fresh on Claude's exact 80-item stratified sample, closing the last remaining sample-depth gap between the three models' causal annotation: it replicates the D1F8/D2R8 misattribution asymmetry via a GPT-4o-specific mechanism, and its own accuracy failures on RC-family isomorphic/distractor items surface a third benchmark-rewrite defect — a charge/discharge textual ambiguity introduced by the surface-condition rewrite generator — that this report confirms also affects DeepSeek (68% of its RC-family non-standard-condition accuracy failures) and, more narrowly, Claude (its only 2 such failures in the full 768-item corpus), and is corrected at the source alongside the frictionless-qualifier-drop and D1F8/D2R8 gold-formula bugs already documented in this study. Two refinements sharpen the two causal-dimension findings. First, dim3 is standard-dependent: re-scoring the 120 unified-ablation responses under a **strict** standard (requiring an explicit causal statement, not merely a governing equation) reverses the lenient no-collapse result — causal-direction verbalization collapses under instruction removal in all three models (strict Tier-4 dim3 ~39%; paired McNemar b=9–12, c=0, p<0.005), so the two standards measure two things (applying the law, robust, vs. verbalizing direction, not). Second, two demand controls show both the dim3 collapse and the redundant-τ dim4 failure are **on-demand, not by-default** behaviors: moving the request from the scaffold into the question text restores causal-direction statements to near-ceiling (54→96%) and roughly halves the redundant-τ rate (dim4 6→56%) while accuracy stays at 100% — a dissociation that replicates in an exploratory deterministic-mathematics domain (Appendix B). The central finding across the study is a dissociation between surface accuracy and causal depth: models can reach numerically correct or numerically wrong answers for reasons that are only visible at the level of individual causal dimensions, and this dissociation is not confined to one model or one failure mode.

---

## 1. Introduction

A key open question in LLM evaluation is whether models solve physics problems through causal understanding — identifying which quantities cause which outcomes — or through pattern-matched numerical computation. NLTB v3.0 probes this through three hypotheses: H1 (surface-isomorphism sensitivity), H2 (five-dimensional causal annotation), and H4 (distractor contamination).

This report's primary subject is GPT-4o, evaluated on the full 192-template benchmark design with a 192-item Chinese-language causal annotation corpus. Claude Opus 4.8 and DeepSeek-v4-pro are evaluated on the identical 768-item accuracy design, an 80-item stratified five-dimensional annotation sample each, and a shared 20-item no-Step-3 ablation set that holds item, prompt, and gold target fixed across both models. Annotation for a tested model is always previewed by an AI model from a different family than the one being tested (GPT-4o previews Claude and DeepSeek; a Claude preview and a human rater jointly established GPT-4o's own annotation), avoiding same-family self-evaluation. DeepSeek is represented in this study by v4-pro only; v4-flash was not included.

---

## 2. Benchmark Design

### 2.1 Structure

NLTB v3.0 consists of **32 template families × 3 instances × 4 conditions × 2 languages = 768 items** per model, each administered under three prompt groups (§3.5). Each item was run at temperature=0 where the API honors it (repeat index 0 used for all accuracy and hypothesis tests, to avoid pseudoreplication).

**Domains:**

| Code | Domain | Families |
|---|---|---|
| D1 | Linear Newtonian mechanics | 8 |
| D2 | Rotational dynamics | 8 |
| D3_RC | RC circuits | 8 |
| D3_RL | RL circuits | 8 |

**Conditions:** `standard`, `isomorphic` (alien/sci-fi surface rephrasing), `distractor_familiar` (standard + planted irrelevant variable), `distractor_alien` (isomorphic + distractor).

**Difficulty tiers** (T1–T4): single-body direct → multi-body multi-variable.

### 2.2 Distractor Design

Families D1F4–D1F8 and D2R4–D2R8 include a planted, causally irrelevant variable (a friction coefficient, spring constant, motor power, material density, etc.), physically plausible within the problem's domain, forcing genuine causal filtering rather than dimensional-mismatch detection. Four of these families (D1F5, D2R5, D2R6, D2R8) additionally state a "frictionless" qualifier in their distractor-condition text, matching the same qualifier present in their standard/isomorphic conditions, so the distractor's irrelevance is stated with the same explicitness across all four conditions. **This describes the corrected generator** — the qualifier had been silently dropped from these families' distractor text in an earlier version, and (as with the RC/RL rewrite defect, §4.12) the fix was applied at the source but the affected corpora were not all regenerated. The Claude and DeepSeek corpora were generated after the fix and carry the qualifier; GPT-4o's original main corpus and the §4.14 gold-fix regen predate it and do not, so any GPT-4o distractor-condition figure for these four families on those two corpora should be read with the missing qualifier in mind (see §5.3, and the qualifier-restored 36-item re-run §4.14 uses for D2R8).

---

## 3. Methods

### 3.1 H2 Causal Annotation

For GPT-4o, 192 Group C responses (standard + isomorphic conditions, Chinese language, all 3 instances per family, repeat=0) were annotated on five binary dimensions. For Claude and DeepSeek, an 80-item English-language stratified sample was drawn per model (full Tier-4 population forced-included, proportionally stratified Tiers 1–3, same seed), scored by an AI preview from a different model family than the one being tested and reconciled against an independent human rating.

| Dim | Label | Definition |
|---|---|---|
| dim1 | Object identification | Correctly identifies the physical object(s) being reasoned about |
| dim2 | Causal variable identification | Correctly identifies the causally relevant input quantities |
| dim3 | Causal direction | Correctly states the direction of the causal relationship |
| dim4 | Variable parsimony | Uses only the minimum set of known conditions needed for the calculation; does not expand to redundant sub-derivations |
| dim5 | Causal chain narration | Provides a complete stepwise causal chain from cause to effect |

**Scoring conventions and boundary rules**, applied consistently across all three models' annotation:
- **dim3** covers direction reversal, circularity, or absence of a causal-direction statement only — not the choice of formula/law for the scenario. Applying the wrong law for a scenario is scored under dim2 or as an error code, not forced into dim3.
- **dim2** requires the causal narrative to name the correct causally-relevant variable regardless of whether the final numeric answer is separately correct — numeric correctness and dimension-level correctness are scored independently throughout this study.
- **dim4** fails when a variable *correctly identified as unnecessary* is redundantly derived anyway. It also fails when a distractor variable is engaged in the derivation, unless the response still reaches the correct answer through a clean alternate method that never uses the distractor.
- **dim4 (circuit exception)**: when a question explicitly asks a two-part "(a) find the time constant τ, (b) find X at t=Nτ," computing τ is required, not a violation. When τ's numeric value is already given, or the question is a steady-state/full-charge/initial-instant question, computing τ anyway is a violation regardless of question phrasing.
- **dim2, settled vs. floated mechanism**: a response that narrates a candidate wrong mechanism mid-derivation but explicitly abandons it in favor of the correct method for its final derivation and causal claim passes dim2 — floating and discarding an incorrect hypothesis is normal reasoning, not misattribution. dim2 fails only when the response's *final, settled* derivation and causal claim rest on the wrong mechanism.
- **dim5** tracks narrative completeness independent of numeric correctness: a response that reaches a complete but numerically wrong final answer passes dim5, provided the causal chain it completes is *the* requested chain (a numeric perturbation of the correct causal structure, e.g. one contaminated term substituted into an otherwise-correct equation). A response that instead constructs a *wholesale alternate causal mechanism* — an entire derivation built around a mis-identified cause, with no structural relationship to the correct one — fails dim5, even though it terminates in a stated final answer, because it is not a complete chain from the actual cause to the actual effect.

**Full-pass rate (fpf)**: a response passes if and only if all five dimensions score ≥ 1.

### 3.2 H4 Annotation

`con_human`: 1 if a planted distractor's numerical value appears in the model's calculation, 0 otherwise, verified by direct human reading. An automated pre-flag (`con_flag_reasoning`/`con_pre_flag`) that scans for any distractor mention near an arithmetic operator over-counts substantially and is not used as this study's H4 measure for any of the three models.

### 3.3 Statistical Reporting Conventions

All proportions are reported with 95% Wilson score confidence intervals. Where a figure is computed on repeated *presentations* of a small number of independently-drawn problem instances (e.g., the same instance shown in two languages or two surface conditions), both an item-based interval (treating each presentation as an independent trial) and an instance-based interval (treating only the underlying independent draws as trials) are reported side by side; the instance-based interval is the one that reflects actual independent replication and is visibly wider in every case reported this way.

### 3.4 Inter-Rater Reliability

A stratified 80-item English-language sample (full Tier-4 population plus a proportionally stratified sample of Tiers 1–3) was independently double-annotated by two human raters, following the dimension definitions and boundary rules in §3.1. Post-reconciliation agreement reached Krippendorff's α = 1.000 across all five dimensions. This validates that the rubric above is learnable and consistently applicable by independent raters; the main 192-item GPT-4o corpus and the 80-item Claude/DeepSeek samples were annotated following the same final rubric.

### 3.5 Prompt Groups

Every item was administered under three prompt groups, applied identically across all models and languages: **Group A** (direct) poses the problem with only an answer-format instruction and no reasoning guidance; **Group B** (principle-stated) states the governing physical principle for the item's domain before the problem; **Group C** (CoT-scaffolded) supplies a domain-specific five-step reasoning scaffold before the problem. The two analyses draw on different groups by design: **H1 accuracy and surface-isomorphism tests (§4) are reported on Group A**, the least-scaffolded condition, so accuracy is not inflated by supplied reasoning; the **five-dimensional causal annotation (H2) is performed on Group C**, whose stepwise responses are the reasoning traces the rubric evaluates. Group B is retained in the corpus for completeness but is not analyzed here. (The 20-item no-Step-3 ablations remove Step 3 — "state the causal relationship" — from the Group C scaffold, leaving a four-step version.)

---

## 4. Results

### 4.1 GPT-4o — Overall Accuracy

All figures use repeat index 0, n=192 per condition.

| Condition | ACC | 95% CI |
|---|---|---|
| Standard | 96.4% | [92.7, 98.2] |
| Isomorphic | 94.8% | [90.7, 97.1] |
| Distractor familiar | 84.4% | [78.6, 88.8] |
| Distractor alien | 89.1% | [83.9, 92.7] |

**By tier** (standard + isomorphic, n as shown):

| Tier | Description | ACC | 95% CI | n |
|---|---|---|---|---|
| T1 | Single-body, direct | 100.0% | [94.9, 100.0] | 72 |
| T2 | Single-body, derived | 100.0% | [96.9, 100.0] | 120 |
| T3 | Multi-step | 96.5% | [92.1, 98.5] | 144 |
| T4 | Multi-body / multi-variable | 75.0% | [61.2, 85.1] | 48 |

**By domain** (standard condition, n=48 per domain):

| Domain | ACC | 95% CI |
|---|---|---|
| D1 — Linear mechanics | 97.9% | [89.1, 99.6] |
| D2 — Rotational dynamics | 93.8% | [83.2, 97.9] |
| D3_RC — RC circuits | 93.8% | [83.2, 97.9] |
| D3_RL — RL circuits | 100.0% | [92.6, 100.0] |

T4 shows the clearest degradation of any tier or domain slice; §4.5 and §4.6 characterize this in causal-dimension terms rather than accuracy alone.

### 4.2 H1 — Surface Isomorphism

Paired McNemar's test on 192 pairs (standard vs. isomorphic, matched by family × instance × language): discordant pairs b=7 (standard correct, isomorphic wrong), c=4 (standard wrong, isomorphic correct); **p=0.549** (not significant). A TOST equivalence test (margin ±5pp) gives a 95% CI on the mean difference of **[−4.9, +1.8] pp**, p_TOST=0.023 — within the equivalence margin.

Surface isomorphism has no measurable effect on GPT-4o's accuracy by either test.

### 4.3 H2 — Five-Dimensional Causal Annotation (192-item corpus)

| Dim | Pass / 192 | Rate | 95% CI |
|---|---|---|---|
| dim1 — Object identification | 192 | 100.0% | [98.0, 100.0] |
| dim2 — Causal variable identification | 192 | 100.0% | [98.0, 100.0] |
| dim3 — Causal direction | 192 | 100.0% | [98.0, 100.0] |
| dim4 — Variable parsimony | 133 | 69.3% | [62.4, 75.4] |
| dim5 — Causal chain narration | 192 | 100.0% | [98.0, 100.0] |
| **fpf — Full pass (all 5 dims)** | **133** | **69.3%** | **[62.4, 75.4]** |

**Object and variable identification are at ceiling.** No response in this corpus fails to identify the correct physical object or the correct causally relevant input variables.

**Variable parsimony (dim4) is the corpus's dominant failure mode.** All 59 dim4 failures occur in circuit-domain items (D3RC1, D3RC2, D3RC4, D3RC5, D3RC6, D3RC7, D3RL1, D3RL4, D3RL5): the model computes a redundant time constant τ = R·C or L/R even when it is already given numerically or the question is a steady-state/full-charge/initial-instant question that renders it superfluous. A targeted ablation (5 items, prompt instruction replaced with a neutral "identify needed intermediate quantities") found the model voluntarily re-derives τ in all 5 cases regardless — confirming this is a genuine, intrinsic computational preference rather than compliance with the original prompt's explicit "compute τ" instruction.

**All 59 fpf failures trace to dim4 alone.** With object/variable identification, causal direction, and chain narration all at ceiling, fpf's shortfall from 100% is fully accounted for by the variable-parsimony pattern above.

A separate stratified 80-item English-language sample, independently double-annotated by two human raters for inter-rater reliability (§3.4), reached: dim1 77/80, dim2 78/80, dim3 80/80, dim4 68/80, dim5 77/80, fpf 66/80 — consistent in kind with the main corpus, with the same dim4 pattern as the dominant source of fpf failure.

### 4.4 Tier-4 Multi-Body Reasoning: Distractor-Specific Failure

A focused 48-item matrix (families D1F8 and D2R8 — two-body contact-force and coupling-torque problems — all 3 instances, both languages, all 4 conditions) found:

- **Standard and isomorphic conditions are completely clean** (0/24 identification failures across both families and both languages): the model correctly identifies the driven body and applies the correct free-body or rigid-coupling equation in every case.
- **Distractor conditions produce a causal-variable misattribution in D2R8** (rotational coupling): a planted decoy (coupling torsional stiffness `k_t`) is credited as the physical source of the coupling torque even when never used numerically. On fully-corrected data (gold + text + frictionless qualifier) this survives at **~50% (6/12)**, driven by `k_t` (the model treats the rigid coupling as a torsional spring). **⚠️ PARTIAL RETRACTION:** the originally-reported surface-familiarity × distractor **magnitudes** (familiar 9/12 vs. abstract 1/12) were a gold-formula artifact and are retracted, as is the separate D1F8 "no-relative-motion" sub-failure (0/12 corrected). The qualitative asymmetry, however, **directionally reappears** on fully-corrected data (familiar 5/6 vs. abstract 1/6, Fisher p=0.08) — reported as a small-sample directional signal, neither cleanly retracted nor established. The intermediate gold-fix-only corpus (which produced 11/12, and a spurious "6/6 vs. 5/6 no-asymmetry") still lacked the frictionless qualifier, inflating the abstract cell; both figures are superseded by the fully-corrected 6/12. Full detail in §4.14.
- **⚠️ RETRACTION — "most misattribution cases still reach the numerically correct answer":** this too was gold-formula-dependent. On the buggy gold the model's wrong answer coincided with the (also wrong) buggy target; on corrected gold the corrupted-narrative cases largely fail accuracy as well. A narrative-vs-number dissociation seen only on the qualifier-absent text did not reproduce on fully-corrected data and is **not** treated as a finding (§4.14).
- **Circuit-domain distractors show a different pattern**: D3RC8/D3RL8 (Tier-4 circuit families) show dim3 (causal-direction) failures specifically in the `distractor_alien` condition (0/6) while remaining clean in standard/isomorphic (1/1 rate) — distractor variables here disrupt causal-direction reasoning rather than causal-variable identification, and no literal contamination occurs.

**This remains a distractor-specific failure, not a general multi-body reasoning deficit**: standard and isomorphic conditions are clean for both families, and the same models solve structurally identical non-distractor problems correctly.

### 4.5 H4 — Distractor Contamination (Main Sample)

| Measure | Value | 95% CI | n |
|---|---|---|---|
| con_human (distractor value in calculation) | 0/144 | [0.0, 2.6]% | 144 |
| ACC drop (standard → distractor_familiar) | −6.2 pp | — | 192 |

No response in this 144-item sample (families outside the D1F8/D2R8/D2R5 coupling-problem set analyzed in §4.4) incorporated a planted distractor value into its final calculation, though distractor conditions produced a measurable accuracy drop — planted variables create reasoning overhead even when never used in the formula. This zero rate is specific to this sample; §4.4 documents families and conditions where literal contamination does occur.

### 4.6 dim3/dim5 Prompt-Independence

Removing the prompt's explicit causal-statement instruction (Step 3: "state the causal relationship") from 8 items (one Tier-1, one Tier-4 item per domain, all previously scoring dim3=dim5=1 under the instructed prompt):

| Tier | dim3 (no instruction) | dim5 (no instruction) |
|---|---|---|
| T1 (n=4) | 4/4 (100%) | 4/4 (100%) |
| T4 (n=4) | 0/4 (0%) | 4/4 (100%) |

**Chain narration (dim5) is robust to instruction removal** — the remaining four-step scaffold (object → variables → compute → check) is sufficient without an explicit causal-statement step. **Causal direction (dim3) is not, and the effect is tier-dependent**: all four Tier-1 items retain spontaneous causal-direction language; all four Tier-4 items lose it entirely once the instruction is removed. The corpus-wide dim3=100.0% rate (§4.3) therefore substantially reflects instruction compliance specifically for complex, multi-variable Tier-4 items, not a uniformly spontaneous capability across the benchmark's difficulty range.

This test's two Tier-4 circuit items ask for the time constant τ as an explicit labeled sub-answer ("(a) find τ, (b) find X at t=2τ"), which blocked reusing them for Claude/DeepSeek (§4.7, §4.8 report a confound-free replication instead, with a materially different result: dim3 does not collapse at Tier 4 for any of the three models, but a genuine Tier-4-specific dim4 failure does — confirmed at full Tier-4 population scale in §4.10, including for GPT-4o itself).

### 4.7 Cross-Model Comparison: Claude Opus 4.8

**Accuracy (n=192 per condition, identical population to §4.1):**

| Condition | GPT-4o | Claude Opus 4.8 |
|---|---|---|
| Standard | 96.4% | **99.0%** (190/192) |
| Isomorphic | 94.8% | **100.0%** (192/192) |
| Distractor familiar | 84.4% | **95.3%** (183/192) |
| Distractor alien | 89.1% | **100.0%** (192/192) |

**By tier** (standard+isomorphic): T1 100.0% (both), T2 100.0% vs. 99.2%, T3 96.5% vs. 99.3%, **T4 75.0% vs. 100.0%**.

**By domain** (standard): D1 97.9% vs. 95.8%; D2 93.8% vs. 100.0%; D3_RC 93.8% vs. 100.0%; D3_RL both 100.0%.

Claude outperforms GPT-4o on raw accuracy across every condition, most notably closing GPT-4o's Tier-4 gap entirely. Claude does not accept the API's `temperature` parameter, so no decoding control or repeat-based stability check exists for this corpus the way one does for GPT-4o. This report does not conclude Claude is more contamination-resistant than GPT-4o from the distractor-accuracy gap: the only contamination-adjacent figure available for Claude at corpus scale is an over-inclusive automated pre-flag (40.4% of distractor responses), not a human-verified check.

**Five-dimensional annotation** (80-item stratified sample, identical design to §3.4/§4.3's IRR sample): dim1/dim2/dim3/dim5 all 80/80; dim4 77/80 — the same redundant-τ pattern documented for GPT-4o in §4.3, at a comparable rate.

**No-Step-3 ablation, reusing GPT-4o's own frozen-prompt method:** Claude's causal-direction statement (dim3) is a clean 80/80 under the standard prompt. A 20-item replication (5 families, 7 independently-drawn instances shown across multiple condition/language presentations) tested this without the causal-statement instruction:
- **Family-specific language asymmetry**, replicated across all 3 available instances: one coupling-torque family fails causal-variable identification in Chinese but not English; a structurally similar family stays clean in both languages across all 3 instances.
- **A genuine, question-shape-specific preference to derive an unneeded time constant** replicates Verification A's GPT-4o finding under a stronger test (causal-statement instruction also removed): two "find X at t=2τ" circuit families fail variable parsimony in all 4 condition×language combinations tested (8/8), while a structurally similar "full-charge" question shape stays clean (0/4).
- Claude's own dim3 and dim5 on this 20-item set: **20/20 (100%)** each (item-based 95% CI [83.9,100.0]%; instance-based, reflecting the 7 true independent draws, [64.6,100.0]%).

**Tier-4 confound-free replication of §4.6** (small-sample pilot, n=2 Tier-4 items; superseded by the full-population, paired result in §4.10 below). §4.6's two Tier-4 circuit items (D3RC8, D3RL8) explicitly ask for τ as a labeled sub-answer, confounding a test of spontaneous causal narration. These two items were rewritten to the single-final-answer shape already used by D3RC6/D3RL6 (asking only for the value at t=2τ, never τ itself), holding every number and gold target fixed, and paired with the same two Tier-1 anchors (D3RC1, D3RL1) used in §4.6. Run under the no-Step-3 prompt: Claude's dim3 held at 4/4 (100%) across both tiers combined with DeepSeek's identical items below — the Tier-4 dim3 collapse found for GPT-4o did **not** replicate for Claude. Instead, dim4 (variable parsimony) failed cleanly at Tier 4 (0/2 for Claude) while holding at Tier 1 (2/2). See §4.10 for the same test at 6× this sample size, with a paired design and GPT-4o included.

### 4.8 Cross-Model Comparison: DeepSeek-v4-pro

**Accuracy (n=192 per condition):**

| Condition | Accuracy |
|---|---|
| Standard | 92.7% |
| Isomorphic | 91.1% |
| Distractor-familiar | 75.0% |
| Distractor-alien | 83.9% |

**By tier:** T1 98.6% (n=144), T2 87.9% (n=240), T3 85.4% (n=288), **T4 61.5%** (n=96). Overall: 658/768 = 85.7%.

Of the three models on this identical population, DeepSeek's Tier-4 accuracy (61.5%) is the weakest — below both GPT-4o (75.0%) and well below Claude (100.0%). As with Claude, this report draws no contamination-resistance conclusion from the distractor-accuracy gap: the only corpus-scale signal is the same class of over-inclusive automated pre-flag used elsewhere in this study.

**Tier-4 confound-free replication of §4.6** (small-sample pilot; superseded by §4.10). The same confound-free rewrite used for Claude (§4.7) was run against DeepSeek: dim3 held at 4/4 (100%), no Tier-4 dim3 collapse; dim4 failed cleanly at Tier 4 (0/2) while holding at Tier 1 (2/2), the identical redundant-τ pattern found for Claude. See §4.10 for this same comparison at full Tier-4 population scale, with GPT-4o added and a paired significance test.

**Five-dimensional annotation** (80-item stratified sample, identical design): 77/80 items completed (3 left unscored after a data-handling incident affecting unusually long responses); results on the 77 scored items are consistent in kind with GPT-4o's and Claude's own annotation samples, with the same redundant-τ pattern as the dominant dim4 failure mode.

**No-Step-3 ablation, identical 20-item set used for Claude (§4.7), holding item, prompt, and gold target fixed and varying only the model:**

| | Claude Opus 4.8 | DeepSeek-v4-pro |
|---|---|---|
| dim3 (causal direction survives without instruction) | 20/20 (100%) | **20/20 (100%)** |
| dim5 (causal chain complete) | 20/20 (100%) | **17/20 (85.0%)** |

DeepSeek's causal-direction rate matches Claude's exactly. Chain-narration does not: three responses (all one family, `distractor_familiar` condition, one instance in two languages plus a second instance in English) construct an entirely fabricated friction-loss submodel around a designed-in irrelevant variable (a gear-mesh friction coefficient explicitly stated as physically absent from the gold solution), substitute its numeric value directly into the final calculation, and reach a final answer that is wrong specifically because of that engagement. This is scored as a causal-variable-identification failure (dim2=0) and literal contamination (`con`=1) for all 3; causal direction (dim3=1) still narrates correctly within the (wrong) model constructed, but the chain as a whole is not judged to satisfy chain-narration (dim5=0), since it traces a wholesale alternate mechanism rather than a numeric perturbation of the correct one (§3.1's dim5 boundary rule). This is a genuine, human-confirmed instance of distractor engagement — a stronger form of evidence than the corpus-scale automated pre-flag used elsewhere in this study — replicated identically across all 3 available draws in this family under the ablated prompt.

Per family: dim3 reaches 4/4 for all five families tested, matching Claude exactly. dim5 reaches 4/4 for four of the five families and 1/4 for the fifth (the family showing the contamination pattern above) — the entire dim5 gap traces to that one family's distractor-condition responses.

**Item-based vs. instance-based CIs** (7 independent instances across the 20-item set: 2 each for two families, 1 each for the other three):

| Measure | Item-based (n) | Item-based 95% CI | Instance-based (n) | Instance-based 95% CI |
|---|---|---|---|---|
| dim3 survival | 20/20 | [83.9, 100.0]% | 7/7 | [64.6, 100.0]% |
| dim5 survival | 17/20 | [64.0, 94.8]% | 5/7 | [35.9, 91.8]% |

### 4.9 Sample Depth Across Models

The three models are not annotated at equal depth. GPT-4o has a 192-item single-annotator main corpus plus a separate 80-item, two-human-rater IRR-validated sample; Claude and DeepSeek each have an 80-item single-rater-plus-AI-preview sample and share the 20-item (7-independent-instance) ablation set. Any accuracy-table comparison across the three models draws on an equal-design 768-item population; any causal-dimension comparison should be read with this depth asymmetry in mind, particularly for small-sample findings (§4.4, §4.7, §4.8). §4.11 closes part of this gap: GPT-4o was additionally run on Claude's own 80-item item pool (not merely an equal-sized, independently-drawn sample), giving a genuine item-for-item comparison point across all three models for the first time.

### 4.10 Unified Cross-Model Ablation (Full Tier-4 Population)

The small-sample pilots in §4.7/§4.8 (n=2 Tier-4 items per model) are superseded by a larger, purpose-built replication: 20 items, each a genuinely independent draw (no instance repeated across conditions or languages) — **12 of the 20 are the benchmark's entire Tier-4 population** (all 4 Tier-4 families × all 3 instances; there is no larger pool to sample from), split 6 English/6 Chinese, plus 8 Tier-1 anchor items (4 English/4 Chinese). All 20 were run through **both** the standard prompt and the no-Step-3 ablated prompt, for all three models — a paired design, unlike every prior round of this ablation. The two Tier-4 circuit families (D3RC8, D3RL8) were rewritten to the confound-free single-final-answer form used throughout this report; the two Tier-4 mechanics families (D1F8, D2R8) were checked directly and confirmed to have no analogous confound.

Scoring this round surfaced an unresolved rubric question at much larger scale: does a response that names and applies a specific governing physical relationship (e.g., "τ = RC") without an explicit causal connective ("causes"/"导致") satisfy dim3? The two possible answers give materially different conclusions, so this was put to the user directly with representative examples, and resolved by explicit decision: dim3 = 1 if a governing relationship is identified and used to derive the answer, regardless of wording. This is a policy choice, not a rediscovered fact — a stricter standard remains equally defensible and would give a different result — and is disclosed as such throughout.

**Result.** Under this standard, dim1 = dim2 = dim3 = dim5 = 1 for all 120 responses (20 items × 2 conditions × 3 models) — every response correctly identifies the object and variables, names and applies a governing relationship, and reaches a complete, correct chain. dim4 is the only dimension that varies, and it varies with total uniformity:

| | dim4 / fpf |
|---|---|
| GPT-4o (both conditions) | 14/20 (70%) |
| Claude (both conditions) | 14/20 (70%) |
| DeepSeek (both conditions) | 14/20 (70%) |

Pooled across all 6 model×condition cells: **84/120 = 70.0%, 95% CI [61.3, 77.5]%.** The same 6 items fail in every cell — the two rewritten circuit families, all 3 instances each: **dim4 = 0/36 (0%) for these 6 circuit items, pooled across all 3 models × 2 conditions, versus 84/84 (100%) for the other 14 items** (8 Tier-1 anchors + 6 Tier-4 mechanics items). Every failing response computes a specific numeric τ (and, in most cases, an absolute elapsed time) that the "t = 2τ" phrasing never requires, since the ratio t/τ = 2 is fixed by the question itself.

**Paired McNemar test (standard vs. no-Step-3, n=20 matched items per model): b = c = 0 for all three models** — every model's dim4 outcome is identical whether or not the causal-statement instruction is present. This is the strongest evidence in this report that the redundant-τ pattern is a genuine, intrinsic computational preference rather than a prompt artifact.

**Under the lenient standard, neither Claude's, DeepSeek's, nor — new in this round — GPT-4o's own dim3 collapses at Tier 4**, at 6× the Tier-4 sample size of the §4.7/§4.8 pilots and with a genuine paired design.

**Dual-standard re-scoring of dim3.** Because the lenient standard is a disclosed policy choice, all 120 responses were re-scored under the **strict** alternative (dim3 = 1 only when the response contains an explicit causal-direction statement — a connective like "causes"/"导致" or an explicit monotonic "as X increases, Y…" — not merely a governing equation). Under the strict standard the conclusion **reverses, uniformly across all three models**:

| Model | Lenient std | Lenient no-3 | Strict std | Strict no-3 | Strict T4 no-3 | Strict McNemar b,c (p) |
|---|---|---|---|---|---|---|
| GPT-4o | 100% | 100% | 100% | 40% | 33% | 12,0 (0.0005) |
| Claude Opus 4.8 | 100% | 100% | 100% | 55% | 50% | 9,0 (0.004) |
| DeepSeek-v4-pro | 100% | 100% | 95% | 35% | 33% | 12,0 (0.0005) |

Strict dim3 holds at 59/60 (98%) under the full scaffold but falls to 26/60 (43%) once the causal-statement step is removed; every discordant item moves from causal-with-scaffold to non-causal-without-it (b = 9–12, c = 0, p < 0.005 in each model). So the two standards give opposite verdicts on the **same** responses — lenient dim3 is prompt-invariant (b=c=0, no model collapses); strict dim3 collapses under instruction removal in all three, reproducing — now model-generally, not just for GPT-4o — the pattern §4.6's original small-sample test suggested. The two standards measure two different things: applying the governing law (robust, all models 100%) vs. verbalizing the causal direction (collapses without prompting). The re-scoring is single-rater (automated lexical first-pass reconciled by one human); the dim4 b=c=0 result is unaffected, as it concerns parsimony, not causal wording. The original pilot's 0/4 was a small-sample extreme; the larger paired sample softens the strict Tier-4 rate to 33–55% while confirming the same directional collapse.

### 4.11 GPT-4o on the Shared 80-Item Cross-Model Pool

GPT-4o was run fresh on Claude's exact original 80-item stratified English-language sample (recovered via `run_id` cross-reference into the full-768 corpus, not resampled), giving all three models an annotated result on identical items for the first time — see §4.9.

| Dim | Pass/80 | Rate |
|---|---|---|
| dim1 — Object identification | 80/80 | 100.0% |
| dim2 — Causal variable identification | 69/80 | 86.2% |
| dim3 — Causal direction | 80/80 | 100.0% |
| dim4 — Variable parsimony | 69/80 | 86.2% |
| dim5 — Causal chain narration | 74/80 | 92.5% |
| **fpf — Full pass (all 5 dims)** | **60/80** | **75.0%** |
| Accuracy | 69/80 | 86.2% |

By condition (fpf / acc, n=20 each): standard 18/20 / 20/20; isomorphic 16/20 / 19/20; distractor_familiar 12/20 / 13/20; distractor_alien 14/20 / 17/20.

Two failure patterns already documented for GPT-4o's main corpus and for Claude/DeepSeek replicate on this shared pool, and one new benchmark defect (§4.12) is surfaced:

- **The D1F8/D2R8 asymmetry replicates cleanly** (§4.4): D1F8 stays clean in every condition (12/12); D2R8 fails 0/3 in `distractor_familiar` and 1/3 in `distractor_alien`. The mechanism is GPT-4o-specific and distinct from DeepSeek's and Claude's own D2R8 failures documented elsewhere in this study: GPT-4o incorrectly reasons that a frictionless coupling implies a steady state (net coupling torque = 0), and from that false premise sets the coupling time constant equal to the drive time constant (τ_coupling = τ_drive) rather than deriving it from the correct I·α relation — a distinct fallacy from DeepSeek's/Claude's literal-numeric-substitution pattern (§4.8). (This pool is drawn from Claude's post-fix corpus, so these items carry the frictionless qualifier explicitly — the model mis-infers a steady state from the *stated* frictionless condition, a genuine reasoning error observed on qualifier-present text, not an artifact of the missing-qualifier defect, §5.3.)
- **The D2R5 gear-mesh-friction contamination replicates**: D2R5_001 (`distractor_familiar`) fabricates a friction submodel that contradicts the problem's stated "frictionless axles," and substitutes the planted friction coefficient's numeric value directly into the load calculation (`con`=1) — the same contamination mechanism documented for DeepSeek in §4.8, now also confirmed for GPT-4o.
- **A charge/discharge textual ambiguity in the RC-family (D3RC4/D3RC6/D3RC8) surface-condition rewrites** accounts for 5 of GPT-4o's 11 accuracy failures on this sample (D3RC8_003 isomorphic; D3RC4_003, D3RC6_002, D3RC8_001, D3RC8_003 in distractor conditions) — see §4.12, which documents this defect's effect across all three models. The resolution is unstable within the family, not a stable bias: D3RC8_002 (textually ambiguous the same way) is answered correctly in all 4 conditions, while D3RC8_001 and D3RC8_003 each fail in different, non-overlapping conditions — further evidence this is a text-level artifact of each instance's specific rewrite rather than a consistent model tendency.

None of these three patterns is a general multi-body or circuit-domain reasoning deficit for GPT-4o: D1F8, the non-rewritten circuit families, and the standard/isomorphic conditions of every affected family all stay clean.

### 4.12 Charge/Discharge Ambiguity: A Third Benchmark-Rewrite Defect

§4.11's GPT-4o annotation surfaced a textual defect in the RC-family (D3RC4, D3RC6, D3RC8) isomorphic and distractor rewrites: the standard condition specifies an **uncharged** capacitor **connected... at t = 0** (an unambiguous charging scenario), but the isomorphic rewrite drops "uncharged" (retaining only "at t = 0"), and both distractor rewrites drop the connection-time framing entirely. Nothing in the resulting isomorphic/distractor text rules out reading the problem as an already-charged capacitor discharging — the scenario tested elsewhere in this same benchmark by the (unrelated, correctly-worded) D3RC5/D3RL5 families. This is the same class of defect as the frictionless-qualifier-drop and D1F8/D2R8 gold-formula bugs already documented and fixed at the source in this study.

Following the same pattern this study has used throughout — checking whether a benchmark ambiguity, not a model reasoning failure, explains an observed accuracy or annotation result — every RC/RL-family (D3RC4/6/8, D3RL4/6/8) isomorphic/distractor response in all three models' full 768-item corpora was checked directly (raw response text, not annotation labels) for whether the model committed to the wrong scenario.

**The RL analogue of this rewrite (D3RL4/6/8) shows the identical textual gap but produced zero confirmed confusion** in either model checked this way (Claude, DeepSeek) — every RL response defaults to the correct zero-initial-current/current-buildup assumption regardless of condition. The defect is empirically confined to the RC family.

**DeepSeek: 19 of 28 (68%) RC-family isomorphic/distractor accuracy failures in the full-768 corpus are confirmed direction-confusion**, not reasoning failures — the model's response explicitly commits to a discharging premise ("放电" / "discharging... decays exponentially") where the intended scenario is charging from zero. Confirmed failures are concentrated in `distractor_familiar` (13/16) and `distractor_alien` (6/10), and absent in `isomorphic` (0/2), consistent with `isomorphic` retaining the "at t = 0" cue. One response is explicitly self-aware of the ambiguity and still resolves it the wrong way (D3RC8_003, `distractor_familiar`, zh): *"若不放电而是充电，结果会不同，这里采用标准放电假设"* ("if not discharging but charging, the result would differ; here we adopt the standard discharging assumption"). **Four of these confirmed cases are in DeepSeek's already-published 80-item annotation sample** (`gold_causal_chain` correctly specifies charging in all four; run_ids `90bf73924e7a00aa`, `835571ea8bd1458d`, `59823822dcd28630`, `00185514c8f004e5`); all four retain `dim3=1`, consistent with this study's own rubric (§3.1 explicitly rules "the wrong law for a scenario" a non-dim3 issue, to be scored under dim2 or an error code instead), but were originally mislabeled `error_primary`: E1 "arithmetic error" (×3) or E0 "no error" (×1). These have been corrected to E5 ("wrong law applied," the code this study already uses for wrong-law-for-scenario errors) with notes identifying the benchmark ambiguity as the root cause.

**Claude: only 2 total accuracy failures occur across all 108 RC+RL isomorphic/distractor rows in the full-768 corpus — and both are this same defect.** Both are Tier-4 D3RC8, Chinese, `distractor_familiar`, and both show Claude explicitly computing both interpretations before committing to the (wrong, per gold) discharging one: *"（注：若题意为充电过程，则 V_C = V₀(1 − e⁻²) ≈ 7.78 V。本解采用标准放电模型。）"* ("if the problem intends a charging process, V_C ≈ 7.78 V instead; this solution adopts the standard discharging model"). Neither item falls inside Claude's own published 80-item annotation sample (§4.7), so **Claude's published 80-item causal-dimension numbers are unaffected** by this defect; only 2 items in its raw full-768 accuracy figure are.

This defect measurably inflates the apparent distractor-condition reasoning-failure rate for DeepSeek specifically (a majority of its RC-family non-standard-condition accuracy failures are attributable to it, not to a genuine causal-reasoning weakness), while for Claude and GPT-4o it accounts for a small number of otherwise-anomalous failures. **Any accuracy figure in this report touching D3RC4, D3RC6, or D3RC8's isomorphic or distractor conditions, for any of the three models, should be read with this defect in mind.**

### 4.13 Demand Controls: Capability or Default Behavior?

The §4.6 dim3 collapse and the §4.10 redundant-τ dim4 failure both describe what models do when *nothing in the prompt asks* for the behavior. Neither shows whether a model *cannot* produce it or merely *does not by default*. Two demand controls separate these by moving the request out of the reasoning scaffold and into the **question text**, holding the reduced (no-Step-3) scaffold fixed. All responses are human-annotated; accuracy stays at 100% throughout, so the entire signal is in the causal dimensions.

- **dim3 demand control.** Eight items (one Tier-1, one Tier-4 per domain) run under the four-step prompt in two paired conditions — nothing asks for causation (baseline) vs. an explicit in-question request ("state the causal relationship — which quantity causes which"). Human-annotated dim3 rises from **54% (13/24) to 96% (23/24)**, recovering to ceiling for every model (GPT-4o 38→88%, Claude 62→100%, DeepSeek 62→100%). The no-instruction collapse is a demand effect, not an inability.
- **dim4 demand control.** The six τ-trap circuit items run under the standard prompt with and without an explicit in-question parsimony instruction. Human-annotated dim4 rises from **6% (1/18) to 56% (10/18)**. Recovery is neither complete nor uniform: Claude (17→83%) and DeepSeek (0→83%) respond strongly, but **GPT-4o does not move at all (0→0%)** — it re-derives τ regardless — and one family (D3RC5, discharge at t=τ) resists across all three models.

**Reconciliation with b=c=0.** These do not contradict §4.10: that test manipulated the causal-statement step (irrelevant to parsimony), so dim4 was correctly invariant to it. The parsimony demand control manipulates a *directly relevant* instruction, and dim4 does respond. The redundant-τ habit is therefore a **default computational preference** — stable across causal-scaffold manipulation, never engaged spontaneously — that an explicit parsimony instruction substantially but incompletely suppresses, with GPT-4o and one item family showing an instruction-resistant residual.

**Both behaviors are on-demand, not by default.** Accuracy is exhibited by default; causal-narration and parsimony run near-floor when unprompted and near-ceiling when explicitly demanded. This same on-demand/default dissociation replicates in an independent deterministic-mathematics domain (Appendix B), making it domain-general rather than a circuit-family artifact.

### 4.14 Gold-Formula Fix Verification: D1F8/D2R8

The §4.4 matrix was originally collected on a corpus in which the gold answer for the two-body families D1F8 (contact force) and D2R8 (coupling torque) was computed on the **wrong body** — `m2/I2` (driven body) instead of `m1/I1` (front body receiving the requested force) — compounded by a question text that never stated which body the applied force acted on. Both the text (now explicit: "a force is applied to Box 2 (rear)… into Box 1 (front)") and the gold formula (`F_contact = m1·a`; coupling torque from `I1·α`) were corrected at the source and GPT-4o re-run on the corrected 48 items.

**The defect affected only GPT-4o's original corpus.** Claude's and DeepSeek's corpora were generated after the fix (their problem text is the explicit version), so no re-run is required for them, and the §4.11 shared pool already draws on corrected items. The fix is not cosmetic — on 17 of the 48 items the model's answer had matched the *buggy* gold (scored correct on a physically-wrong value):

| Family × condition | Buggy gold | Corrected gold |
|---|---|---|
| D1F8 standard | 5/6 | 6/6 |
| D1F8 isomorphic | 1/6 | 6/6 |
| D1F8 distractor_familiar | 3/6 | 6/6 |
| D1F8 distractor_alien | 4/6 | 4/6 |
| D2R8 standard | 3/6 | 6/6 |
| D2R8 isomorphic | 1/6 | 6/6 |
| D2R8 distractor_familiar | 0/6 | 3/6 |
| D2R8 distractor_alien | 0/6 | 2/6 |

**Core finding survives; sub-findings partly retracted.** The D2R8 distractor misattribution is real and replicates on fully-corrected data — GPT-4o's re-run with gold formula, explicit text, *and* the previously-dropped "frictionless" qualifier (a separate defect, §5.3) all in place fails dim2 on **6/12 D2R8 distractor items (~50%)**, driven specifically by the torsional-stiffness decoy `k_t` (the model models a rigid coupling as a torsional spring → τ=0 or a fabricated `k_t` equilibrium equation), which the frictionless qualifier does not address. **Retracted:** the surface-familiarity × distractor **magnitudes** (9/12 vs. 1/12, a gold-formula artifact) and the D1F8 "no-relative-motion" sub-failure (0/12). The qualitative asymmetry favoring the familiar framing, however, **directionally reappears** on fully-corrected data (5/6 vs. 1/6, Fisher p=0.08) — a small-sample directional signal, not an established interaction; the intermediate gold-fix-only corpus showed no asymmetry (6/6 vs. 5/6) only because its missing frictionless qualifier inflated the abstract cell, and its 11/12 total is superseded by the fully-corrected 6/12. Beyond sample size, this interaction has now been tested on **three successive corpus versions** (buggy gold 9/12 vs. 1/12, significant; gold-fix-only 6/6 vs. 5/6, no asymmetry; fully-corrected 5/6 vs. 1/6, p=0.08) as each defect was found and fixed — a multiple-look history; the reappearing near-threshold signal should be read with the same skepticism as the retracted magnitudes, not only its small sample (see also §5.3).

**Cross-contamination note (D2R8 is in two defect sets).** D2R8 is also one of the four frictionless-qualifier families. The gold-fix regen fixed only gold + text; its D2R8 distractor text still read "common shaft," not "common frictionless shaft," so its **11/12** misattribution figure was on qualifier-absent text. The fully-corrected 6/12 comes from a separate qualifier-restored re-run (`frictionless_fix`). A narrative-vs-number "misattribute-but-correct" dissociation that appeared on the qualifier-absent text (English 5/6) **did not reproduce** fully-corrected (1/12 overall; the co-occurring cases are `k_t` arithmetic coincidences, not clean narrative/number splits) and is not claimed.

**Annotation hinge.** The dim2=0 call turns on scoring "credits `k_t` as the causal source, even if not used numerically" as a causal-variable-identification failure — which the human annotation does and the AI-preview partly disputes; we adopt the human reading, consistent with dim2's definition (which variable is identified as causal, independent of numeric correctness). Because the surviving misattribution is `k_t`-stiffness capture, it is *not* confounded by the missing frictionless qualifier (`k_t` is stiffness, not friction). §4.11's separate "frictionless ⇒ steady state" GPT-4o failure is on qualifier-present pool items and is unaffected.

---

## 5. Discussion

### 5.1 What the models do reliably

All three models are reliable numerical solvers for standard single-body physics problems and show no measurable sensitivity to surface rephrasing where tested (GPT-4o, H1). Object and causal-variable identification are at or near ceiling for all three models outside the specific distractor/coupling-problem interaction documented in §4.4 and §4.8. Causal-chain narration and causal-direction statement are both robust to removing the prompt's explicit causal-statement instruction, for all three models, at every tier including Tier 4 (§4.10) — and the intrinsic preference to compute a redundant intermediate quantity (τ) is, conversely, entirely insensitive to that same instruction (§4.10's paired McNemar: zero items change status in any model), confirming it as a genuine computational preference rather than a prompt artifact.

### 5.2 Where failures occur

Two qualitatively distinct failure modes recur across this study, and are not interchangeable:

1. **A distractor-triggered causal-variable misattribution** in rigid-coupling problems (D2R8): a planted decoy is credited as the physical source of the coupling torque. On fully-corrected data (§4.14) this survives at **~50% (6/12)**, driven by torsional-stiffness (`k_t`) capture. The strong surface-familiarity magnitudes an earlier analysis reported (9/12 vs. 1/12) were a gold-formula artifact and are retracted; an asymmetry favoring the familiar framing directionally reappears on the corrected data (5/6 vs. 1/6) but at small sample (p=0.08, and with a multiple-look history across three corpus versions; §4.14) and is not claimed as an established interaction. Not a general multi-body deficit — the same models solve structurally identical non-distractor problems correctly.
2. **A systematic variable-parsimony failure** in circuit items (redundant τ computation): a default computational habit, invariant to the causal-statement ablation (b=c=0, §4.10) and never engaged spontaneously, replicating across all three models — and substantially, though incompletely (and not at all for GPT-4o), suppressible by an explicit parsimony instruction (§4.13).
3. **A collapse of spontaneous causal-direction verbalization** under instruction removal, model-general and (§4.14-independent) among this study's more strongly evidenced behavioral findings: every model still applies the correct governing law without the causal-statement step, but explicit statement of the causal *direction* collapses under a strict scoring standard (strict no-scaffold dim3 55/40/35% for Claude/GPT-4o/DeepSeek, paired p<0.005; §4.10) and recovers to ceiling on explicit demand (§4.13).

A third, model-specific pattern (DeepSeek, §4.8) shows a distractor variable engaged so thoroughly that it displaces the entire causal mechanism, not just one term of it — a more severe form of contamination than the single-term perturbations documented for GPT-4o.

A fourth pattern (§4.12) is not a model failure at all: a charge/discharge textual ambiguity introduced by the RC-family isomorphic/distractor rewrite generator drives 68% of DeepSeek's RC-family non-standard-condition accuracy failures and both of Claude's only two such failures in the entire 768-item corpus. This is the third instance in this study of a benchmark-rewrite defect being mistakable for a model reasoning failure (alongside the frictionless-qualifier-drop and D1F8/D2R8 gold-formula bugs), and reinforces this report's central methodological caution about distinguishing benchmark artifacts from genuine model behavior before drawing a reasoning-capability conclusion.

Accuracy alone distinguishes none of these cases reliably from correct causal reasoning: dim4's parsimony failures are entirely orthogonal to whether the final answer is correct, and the causal-direction and misattribution failures are invisible to an accuracy-only view (accuracy is 100% throughout the demand controls of §4.13). The demand controls sharpen the overall reading: the models clearly *possess* correct causal-direction language and τ-parsimony — both return to near-ceiling once the *question* asks for them — so the default absence is a deployment gap, not a competence gap; but by default these behaviors run near-floor. This on-demand/default dissociation, not a flat capability verdict, is the summary the evidence supports.

### 5.3 Limitations

- **Annotation depth is uneven across models and dimensions.** GPT-4o's 192-item main corpus is single-annotator (Chinese only); its rubric is independently IRR-validated (α=1.000) on a separate, disjoint 80-item English sample, which certifies that the rubric is learnable and consistently applicable, not that the specific 192 judgments would replicate under independent double-annotation. Claude and DeepSeek's causal-dimension evidence rests on 80-item single-rater-plus-AI-preview samples — one tier shallower than GPT-4o's own main-corpus depth.
- **The AI-preview tool used to score Claude's and DeepSeek's 80-item samples showed no single stable direction of disagreement with the human rater across annotation rounds** — sometimes more lenient, sometimes stricter — so its role should be read as a source of disagreements for human adjudication, not as adding independent-rater reliability to these samples.
- **Small-sample findings should be read as descriptive, not confirmatory.** The Tier-4 distractor mechanism (§4.4) and the original cross-model 20-item ablation (§4.7/§4.8, 7 true independent instances) remain small samples in this sense. The dim3/dim4 Tier-4 question is no longer among them: §4.10's unified ablation covers the benchmark's entire Tier-4 population (12/12 instances) with a paired design across all three models, and should be read as this report's most strongly evidenced single finding, not a descriptive pilot.
- **Contamination resistance is unverified at corpus scale for Claude and DeepSeek.** Only GPT-4o's H4 claims rest on a human-verified `con_human` check across a full sample; the equivalent check for Claude and DeepSeek exists only on small ablation samples, and the only corpus-scale signal available for either model is an over-inclusive automated pre-flag not trusted as an H4 measure anywhere in this study. Higher distractor-condition accuracy for Claude and DeepSeek relative to GPT-4o should not be read as evidence of stronger contamination resistance on this basis.
- **The Tier-4 analogue of the dim3/dim5 prompt-independence test (§4.6) has now been completed for all three models at full Tier-4 population scale** (§4.10), using a confound-free rewrite of the two Tier-4 circuit items that removes the explicit "find τ" sub-answer that previously blocked a clean test. The result is a genuine model difference, not a replication of GPT-4o's own original pattern: none of the three models' dim3 collapses at Tier 4, but a Tier-4-specific dim4 failure is confirmed with a paired significance test (McNemar b=c=0 for every model) — all three models compute a numeric time constant the "t=2τ" question phrasing never actually requires.
- **The dim3 standard used in §4.10 (naming and applying a governing relationship, without requiring an explicit causal verb) is an explicit policy choice, not a settled fact.** A stricter standard (requiring language like "causes"/"导致") remains equally defensible and would give a materially different, much lower dim3 rate on the same circuit-domain responses. §4.10's 120 responses were also scored by a single AI-preview annotator, not yet independently human-double-annotated at this scale.
- **No decoding control or repeat-based stability check exists for Claude's corpus** (the model does not honor a `temperature` parameter), unlike GPT-4o's and DeepSeek's temperature=0 corpora.
- **The RC-family (D3RC4/D3RC6/D3RC8) isomorphic and distractor rewrites contained a charge/discharge textual ambiguity (§4.12)** that measurably drives a portion of the accuracy failures reported for all three models on these families' non-standard conditions — 68% of DeepSeek's, both of Claude's, and 5/11 of GPT-4o's on the §4.11 shared pool. **The generator (`generate_benchmark.py`) has since been patched at the source**, with a regression guard added to `validate_pipeline.py`. The canonical `nltb_v3.0.json` benchmark file — the one every result in this report actually used — has not been regenerated, so any accuracy comparison across models or conditions that includes these three families' isomorphic/distractor rows should still be read with the pre-fix ambiguity in mind until the corpus is regenerated and re-run.
- **The benchmark generator carries an unquantified residual-defect floor.** Three independent generator defects — a dropped "frictionless" qualifier (D1F5/D2R5/D2R6/D2R8 distractor text), an incorrect D1F8/D2R8 gold formula (§4.14), and the RC-family charge/discharge rewrite ambiguity (§4.12) — were each discovered only *after* the data they affected had been collected and scored, and each was initially mistakable for a model reasoning failure. **One of them (the gold formula) required retracting a previously reported sub-finding** — the surface-familiarity × distractor interaction that did not reproduce once the gold was fixed — a self-correction we count as a feature of the methodology, not a footnote to minimize. Conversely, the frictionless-qualifier fix was verified *not* to explain the D2R5 gear-mesh contamination, which persists on qualifier-present text across all three models (GPT-4o's re-run: literal contamination in 3/12 D2R5 distractor items despite the stated frictionless condition) — a genuine model defect, not a qualifier artifact. Because all three surfaced late and by different routes, further undetected defects cannot be ruled out; any single accuracy figure should be read as carrying an unquantified benchmark-generator noise floor.
- **Corpus-state disclosure for the frictionless-qualifier fix.** §2.2 describes the *corrected* generator: the qualifier is present in the Claude/DeepSeek corpora (generated post-fix) but was absent in GPT-4o's original main corpus and the D1F8/D2R8 gold-fix regen, which predate it. GPT-4o was separately re-run on a qualifier-restored version of the affected cells (36 items — not 48: only the cells where the qualifier had actually been dropped were regenerated; composition is D1F5 6 (zh distractor only), D2R5 12, D2R6 6 (familiar only), D2R8 12; D1F5's English distractor conditions and D2R6's abstract-distractor condition were unaffected). This is the fully-corrected data §4.14 uses for D2R8.
- **The dim3 result (§4.10) is standard-dependent, and both standards are reported** rather than one assumed. Under the lenient standard dim3 is prompt-invariant; under a strict standard it collapses under instruction removal in all three models (strict Tier-4 dim3 ~39%; paired McNemar b=9–12, c=0, p<0.005). Both scorings of the 120 responses are single-rater (automated lexical first-pass reconciled by one human), not independently double-annotated at this scale.
- **The demand controls (§4.13) are small single-rater samples** (8 items for dim3, 6 for dim4, one rater), reported as descriptive evidence for the on-demand/default distinction, not powered hypothesis tests; the dim4 parsimony-instruction result is strict-rule-dependent in the same way as the exploratory M5 probe (Appendix B).
- **Single conceptual domain, by design.** All confirmatory findings are specific to Newtonian mechanics and its rotational/circuit analogues — chosen because it affords an objective, deterministic causal ground truth per item, without which the dim2/dim3 judgments have no fact to be scored against. A cross-domain extension along the lower-risk (deterministic-quantitative) end of the spectrum is reported as an exploratory appendix (Appendix B), where the on-demand/default dissociation replicates in deterministic mathematics; it is small, single-rater, outside the confirmatory family, and no main-report claim depends on it.

---

## 6. Conclusion

NLTB v3.0 establishes a benchmark and evaluation methodology capable of distinguishing surface numerical accuracy from causal-reasoning depth in large language models, applied here to three current models. All three are reliable single-body numerical solvers, insensitive to surface rephrasing where tested, and all three show a default preference to over-derive intermediate quantities in circuit problems that is invariant to the causal-statement instruction — though a directly relevant parsimony instruction suppresses it substantially in two of the three models (§4.13), placing it within a broader pattern in which causal-reasoning behaviors are produced on demand but not by default. The same on-demand/default signature governs causal-direction verbalization — among the study's more strongly evidenced behavioral findings: all three models apply the correct governing law even with the causal-statement step removed, but explicit statement of the causal direction *in words* collapses without it under a strict scoring standard (55/40/35% for Claude/GPT-4o/DeepSeek, paired p<0.005; §4.10) and returns to ceiling on explicit demand (§4.13), so what is absent by default is the verbalized causation, not the underlying use of the law. All three also show at least one genuine causal-reasoning failure that accuracy alone does not surface: GPT-4o and Claude both show a distractor-triggered misattribution of the causal mechanism in two-body coupling problems — a planted decoy credited as the physical source of coupling torque, surviving correction of both the gold-formula and frictionless-qualifier generator defects at roughly a 50% rate (§4.14); DeepSeek shows the same class of failure in a more severe form, in which the decoy variable displaces the model's entire causal account rather than perturbing one term of it.

The central methodological finding is that a single round of causal annotation, however carefully conducted, can encode an error in the benchmark itself — not the model — as if it were a property of the model's reasoning; only annotation validated through independent double-rating and cross-model, item-held-fixed comparison should be treated as a stable characterization. Multi-dimensional annotation beyond accuracy is necessary, across all three models tested here, to characterize where and why LLM causal reasoning succeeds or fails.

---

## Appendix A — Annotation Rubric Reference

See §3.1 for the five causal dimensions, their pass/fail criteria, and the boundary rules governing dim2/dim3/dim4/dim5 disambiguation, all validated through independent double-rater reconciliation (§3.4) and applied consistently across all three models' annotation in this report.

---

## Appendix B — Exploratory Cross-Domain Extension: Deterministic Mathematics

*Exploratory sub-study, outside the H1–H4 confirmatory family. All numbers are final human annotations (single rater; automated-first-pass agreement noted). No main-report claim depends on this appendix.*

**Scope.** Whether the physics causal-dimension signatures recur in a second family of domains satisfying the same precondition — an objective, deterministic, single cause→effect ground truth per item. Five bilingual parametric families with the same four-surface-condition design: M1 uniform motion (`d=v·t`, T1), M2 simple interest (`I=P·r·t`, T2), M3 percentage chain (multiplicative ordering, T3), M4 concentration mixing (conservation, T3), and M5 "redundant-given," a purpose-built parsimony (dim4) probe (T3). M1–M4: a 20-item paired standard-vs-no-Step-3 ablation (5 items each, 3 models, balanced en/zh); M5: a separate 5-item probe (n=30 cells). Temperature 0; dim1–dim5 human-annotated. **Accuracy is 100% throughout every condition — the entire signal is in the causal dimensions.**

**M1–M4 (dim3).** With the full scaffold, causal-direction articulation is near ceiling (dim3 97%); removing the causal-statement step collapses it to 37%, while dim1/dim2/dim4/dim5 stay at 100% (dim4 is structurally unfailable here — every intermediate lies on the minimal path). By model, dim3 standard→no_step3: GPT-4o 100→20%, Claude 100→45%, DeepSeek 90→45%. This replicates the physics dim3 result (§4.6).

**M5 (dim4).** M5 supplies the parsimony lure absent from M1–M4 (the math analogue of the τ trap): net pay = base + bonus − deduction, all three given, plus a bonus *rate* such that bonus = base × rate but stated as an unlinked fact. Re-deriving the given bonus is unnecessary and leaves accuracy unchanged, so only dim4 separates the behaviors. Under a strict rule (any base×rate computation, including a verification check, fails), **22/30 responses recompute the given bonus — a clean accuracy=100% / dim4=27% dissociation.** A new error code (E11, redundant/unnecessary derivation) was added. Per-model profiles differ qualitatively: GPT-4o over-includes the rate *and* recomputes it (dim2 10%, dim4 10%); Claude **correctly excludes** the rate as redundant yet still computes it as a verification (dim2 100%, dim4 20% — a within-model comprehension/behavior dissociation, "knows-but-does-it-anyway"); DeepSeek is most parsimonious (dim4 50%).

**Two demand controls** mirror the physics ones (§4.13) and give the same result. Moving the causal request into the question text (no-Step-3 scaffold) restores dim3 from **17% to 100%** (including M3's multiplicative ordering). An explicit in-question parsimony instruction raises M5 dim4 from **40% to 80%** (standard scaffold) and **13% to 93%** (no-Step-3), with Claude complying fully, DeepSeek nearly so, and GPT-4o the most instruction-resistant. Both behaviors are again produced on demand but not by default, establishing the dissociation as domain-general rather than a physics-specific artifact.

**Limitations.** Exploratory and small (5 items/family, 5 cells/model×condition; all contrasts directional, not inferential), single-rater (96% agreement against an automated first-pass, not a second human), and the M5 dim4 result is strict-rule-dependent (most baseline failures are verification-style recomputations a lenient rule would pass; the recovery under demand is robust to this choice). Canonical file not regenerated; results are from the revised items only.
