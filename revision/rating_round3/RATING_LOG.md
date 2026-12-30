# Round 3: log of received files and deviations

Written on 2026-12-29, before Caio César's file arrived and before any rate, drop, or agreement was computed.

**Files received (SHA-256).**
- `round3_cheng_COMPLETE.json` (286 Chinese): 9c15bd1973c29352b0e0c676eec3ebd50313e070d03114aa9da17c46ee0f3282
- `round3_cheng_overlap_COMPLETE.json` (48 English): 51e47e19e29facbc4d75b82c2fa969b9b84ff323bd5c59c20a611e5ae0953a65

**AI assistance during the author's rating, to be reported in the paper.** Both files answer "no" to the question about AI tools. The files are kept as received; this log adds what they leave out.
- The author asked an AI assistant (Claude) whether a causal statement in the final checking step counts. The assistant answered yes, as the guide says, with general examples.
- While the overlap page was being rated, the author asked the assistant whether one sentence about a charging capacitor counts as a causal statement. The assistant answered that the sentence alone scores 0 and that the whole answer decides. The sentence occurs in one overlap response, item `V036`.

**Added check.** Overlap agreement is also reported without item `V036` (n = 47). The main figure keeps all 48, as fixed in PROTOCOL.md.

## 2026-12-30: Caio César's file, before any result was computed

- `round3_caio_COMPLETE.json` (286 English), SHA-256: 6f5c878f8d31b213195aef4021ac297f02d5eb652f12fd351bff5258d9e87fe9. Complete and valid in format.
- The file answers "yes" to "Did you use an AI tool to score or interpret any answer?". The comment does not say which tool or how it was used. The guide does not allow AI tools for this.
- The file records 19 minutes between start (20:50 UTC) and save (21:09 UTC) for 286 responses.
- The analysis is on hold. How this file is used will be decided before any rate, drop, or agreement is computed.

## 2026-12-30: Caio César's second file (part 1)

- Because of the declared AI use, the first file is not used as human ratings, and Caio César was asked to score part 1 again without AI. If this is accepted, both raters' main results use part 1 only. This was decided before any result was computed.
- `round3_caio_PART1.json`, SHA-256: 4ec76470b458880f20bdd20e72c3aef686da58177724ffd4ce2ccd9d43bb1fde. It answers "no" to AI use. Recorded time: 34 minutes for 112 scored responses.
- **Problem found in the validity check.** All 96 part-1 scores are 0. At least 14 of these responses contain the guide's own score-1 example almost word for word ("net force causes acceleration", "net torque causes angular acceleration"), and none has a note about a reversed statement. In part 2, 16 responses are scored: 10 are 0, and 6 are 1 without the required quotation. The page's code was read: a chosen 1 does not turn into 0 by itself, but part 1 cannot be finished while a 1 has no quotation.
- **What was seen.** This check showed the score counts of both of Caio César's files for part 1 (first file: 46 ones, 50 zeros; second file: 0 ones), and that the two files agree on 50 of 96. No rate per prompt and no drop was computed, and the author's scores were not counted.
- All-zero scores would give a drop of 0 for the English responses, against the hypothesis. The file therefore may not be set aside silently: whatever is decided, it is kept and reported in the supplement with the reason.
- The analysis stays on hold until Caio César has explained the file.

## 2026-12-30: third file under Caio César's name (part 1)

- `round3_caio_PART1.json`, SHA-256: 3da3ee973992797bfe0f392cc548d7cf052c3557bf900a9d8756ec19a6b60730. Valid in format: 96 part-1 scores, every 1 has a valid quotation, and it answers "no" to AI use.
- It replaced the second file of the same name (SHA-256 4ec76470...), which is no longer in `received/`.
- **Open question about who scored it and where.** The file was created by Chrome on the author's computer at 17:13:54 local time, the same second as the save time recorded inside it (16:13:54 UTC). Its recorded start is 2026-12-28 10:26 UTC (11:26 local), two minutes after the rating page was built on that computer. The first file under this name was created on the computer about 14 hours after its recorded save time.
- What was seen: 59 ones and 37 zeros in part 1; same score as the first file on 73 of 96. No rate per prompt, drop, or agreement with the author was computed.
- The analysis stays on hold until the origin of the file is clear.

## 2026-12-30: decision, before any result was computed

- The author states that Caio César scored the third file on the author's computer. The analysis relies on this statement. Whether the author was present is not recorded. The file answers "no" to AI use and to having seen or discussed scores.
- Main analysis: part 1 only, for both raters (96 English by Caio César, third file; 96 Chinese by the author), plus the 48-response overlap. The author's other 190 Chinese scores are not in the main result.
- Not used as human ratings: the first file (AI use declared), kept as `received/not_used/round3_caio_first_file_AI_used.json`; and the second file (all zeros, against the guide's own examples), which was overwritten by the third and is no longer available.
- `analyze.py` is unchanged and is run with `--part 1`.

## 2026-12-30: results of the fixed analysis, and a problem with independence

Output: `results_part1.txt`. Third English file: 48/48 with the step, 11/48 without (77.1 pp). Author, Chinese part 1: 48/48 and 24/48 (50.0 pp [35.6, 62.5]). Author, all 286 Chinese: 143/143 and 52/143 (63.6 pp [53.6, 72.7]). Overlap agreement 47/48 (47 items without V036: 46/47).

**The third English file and the author's overlap file do not look independent.** This check was made after the results were seen, because the agreement was unusually high.
- 47 of 48 scores are the same. On the 24 responses that Caio César had also scored in the earlier round, the new scores match the earlier ones on 16 (66.7%, kappa 0.08).
- Of 33 responses that both files score 1, 18 have exactly the same evidence quotation, and in 29 one quotation contains the other. Many responses offer more than one sentence to quote. Against the first (AI) file, 10 of 41 part-1 quotations are exactly the same.
- Both files give a 1, with the same quotation, where the guide's examples point to 0 (blind id R335: "no applied torque is needed to maintain constant angular velocity on a frictionless axle").
- The file was saved on the author's computer (see above).
These facts do not show how the similarity arose. They do mean that the 97.9% cannot be reported as agreement between independent raters.

## 2026-12-30: decision on the paper, after the results

- The author decided to use the author's own Chinese ratings (subset of 96 and all 286) together with Caio César's earlier independent rating of 48 responses. None of the three English files is used in the main text; the supplement (S10) explains why and gives the third file's counts.
- The paper leads with the subset (50.0 pp), the smaller of the two drops. This choice was made after both were known.
- Quotation check (with an AI assistant, after the results): of the author's 52 positive scores without the step, about 19 quotations state a direction, 10 are borderline, 23 do not. No score was changed.
