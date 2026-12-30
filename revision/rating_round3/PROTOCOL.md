# Round 3: human ratings of the whole causal-step ablation, split by language

Fixed on 2026-12-28, before any round-3 score existed. It was written after the results of all earlier rounds were known. It replaces a design of the same day in which both raters scored the same 96 responses; that design was never used.

**Raters and responses.** The 572 ratable responses of the ablation (sheet A; sheet B is a subset of it), strict dim3 only.
- Caio César: all 286 English responses.
- Cheng Zuo (author): all 286 Chinese responses.
- Overlap: the author also scores 48 English responses that are on Caio César's page: the English part of sheet B outside the 96 responses of the earlier human ratings (8 instances, both prompts, three models). Neither rater has scored them by hand before.

Pages show new ids in random order, without model names, prompt labels, or earlier scores. Formulas are typeset; the original text can be shown.

**Parts.** Part 1 of each page is sheet B's balanced subset (96 responses each); part 2 is the other 190. Both raters do part 1 first. If the work stops early, it stops for both raters after part 1, and this is decided before any part-1 result is computed. Otherwise the analysis uses all 572.

**Prior exposure, to be reported in the paper.** The author reviewed AI-assisted sheets A and B, which contain all these responses, scored 48 of the Chinese ones by hand before, and knows the earlier results and the hypothesis. Caio César scored 24 of these English responses before (without the causal-statement step), and had not seen any other scores of them. The number of steps in a response can still reveal the prompt.

**Rules.** One set, given to the raters in English and Chinese. It keeps the examples of guide version 2 and settles wordings that version left open ("determines", labelled causal arrows, reasoning from effect back to cause). These additions came from reading how the responses are worded, without looking at which scores they would change.

**Analysis** (`analyze.py`).
1. For each rater separately: rates with and without the step (Wilson intervals), and the paired drop with a family-clustered bootstrap interval, pooled over models and per model. Then the same for both raters together. Every pair is scored by one rater, so the drop does not mix raters.
2. Language and rater are confounded: a difference between English and Chinese rates is not interpreted.
3. Agreement on the 48 overlap responses, overall and per prompt: percent, kappa (95% bootstrap over the 8 instances), and AC1. The sample is small, so the intervals will be wide.
4. Bounds on the overlap: responses on which the raters differ are scored in the least and the most favorable way.
5. Secondary: agreement with sheet A and with the earlier human scores.

**Commitments.** Results are reported whatever their direction. Earlier rounds stay in the supplement and the data release. No score is changed after the files are in. If the raters discuss disagreements afterwards, that result is labelled as reconciled and does not replace the separate scores. There is no fourth round because of the result.
