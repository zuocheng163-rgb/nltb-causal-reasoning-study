# NLTB Results Summary

Rows: 6912 | models: ['gpt-4o'] | annotated rows: 192

> All confirmatory p-values are **Benjamini–Hochberg FDR-adjusted** (q = 0.05) across the family of H1–H4 tests, including the per-tier H1 sub-group tests.

## Domain overview

| domain | n | ACC (standard) | ACC (isomorphic) | Δ (pp) | note |
|---|---|---|---|---|---|
| D1_linear_newton | 1728 | 0.891 | 0.891 | +0.0 |  |
| D2_rotational | 1728 | 0.861 | 0.838 | +2.3 |  |
| D3_RC | 1728 | 0.856 | 0.861 | -0.5 |  |
| D3_RL | 1728 | 0.988 | 0.986 | +0.2 | ⚠ pre-designated exploratory |

> **Confirmatory scope**: 1728 rows from exploratory domains (D3_RL) excluded from H1–H4 below. See domain overview for their descriptive results.

## H1 — Baseline discrepancy (ACC standard vs isomorphic, Group A)
- Pairs 144 | ACC std=0.875, iso=0.875 | risk diff (S−I)=0.0 pp | discordant b=5, c=5 | McNemar raw p=1.0000
- MEI 15 pp: not met

### H1 by difficulty tier
| tier | n pairs | ACC std | ACC iso | Δ (pp) | disc b | disc c | disc total | raw p |
|---|---|---|---|---|---|---|---|---|
| 1 | 24 | 1.00 | 0.96 | 4.2 | 1 | 0 | 1 | 1.000 |
| 2 | 42 | 1.00 | 0.98 | 2.4 | 1 | 0 | 1 | 1.000 |
| 3 | 60 | 0.82 | 0.87 | -5.0 | 2 | 5 | 7 | 0.453 |
| 4 | 18 | 0.61 | 0.56 | 5.6 | 1 | 0 | 1 | 1.000 |

### H1 by domain (confirmatory domains only)
| domain | n | ACC std | ACC iso | Δ (pp) | raw p |
|---|---|---|---|---|---|
| D1_linear_newton | 48 | 0.88 | 0.88 | 0.0 | 1.000 |
| D2_rotational | 48 | 0.83 | 0.90 | -6.2 | 0.250 |
| D3_RC | 48 | 0.92 | 0.85 | 6.2 | 0.375 |

## H1 Equivalence test (TOST, MEI = ±15 pp)
- 90% CI on risk difference: [-26.0, +26.0] pp
- p_lower=0.6230, p_upper=0.6230
- **INCONCLUSIVE — CI [-26.0, +26.0] pp does not fit inside ±15 pp**
> *Note*: A TOST null (inconclusive) means the data cannot distinguish 'practically equivalent' from 'underpowered'. Do not interpret as positive evidence of equivalence.

## Tier-4 replication power analysis
Observed Tier-4 signal: 1/1 discordant pairs in std>iso direction (18 total pairs). p_alt = 1.00 assumed for power calc.

| target n discordant | approx power (α=0.05) | required pairs (est.) |
|---|---|---|
| 10 | 0.38 | ~180 |
| 20 | 0.80 | ~360 |
| 30 | 0.94 | ~540 |
| 40 | 0.98 | ~720 |
| 50 | 0.99 | ~900 |
> Current Tier-4: 18 pairs, 1 discordant. Minimum achievable p with 1 discordants = 1.0000 (> 0.05 — cannot reach significance at α=0.05). 80% power (assuming p_alt=0.8) requires ~20 discordant pairs → ~360 total Tier-4 pairs.

## Language factor (EN vs ZH, Group A, standard + isomorphic)
| language | ACC std | ACC iso | Δ (pp) |
|---|---|---|---|
| en | 0.875 | 0.852 | +2.3 |
| zh | 0.870 | 0.898 | -2.8 |
- EN vs ZH (standard+iso pooled): Mann-Whitney U raw p = 0.3568
> Language factor is *not* entered in the confirmatory FDR family (pre-designated exploratory axis).

## H2 — Causal-chain fidelity (RCS/CFS standard vs isomorphic, Group C)
- RCS: std=4.67, iso=4.71, median Δ=0.00, Wilcoxon raw p=0.3340 (n=72)
- CFS: std=1.00, iso=1.00, median Δ=0.00, Wilcoxon raw p=nan (n=72) ⚠ **DEAD INSTRUMENT** — zero variance across all annotated pairs; the intervention dimension never triggered. CFS cannot support inference in this run; revise the rubric or items before a confirmatory test.

## H3 — Intervention efficacy (lift A→B, standard vs isomorphic)
- Lift std=-0.7 pp, iso=-1.6 pp, DiD (S−I)=0.9 pp, bootstrap raw p=0.7108
- MEI 10 pp: not met

## H4 — Deconfounding vulnerability (CON familiar vs alien distractor)
- No annotated distractor rows.

## Multiple-comparisons correction (Benjamini–Hochberg, q = 0.05)
| test | raw p | FDR-adjusted p | significant |
|---|---|---|---|
| H1_main | 1.0000 | 1.0000 | no |
| H1_tier1 | 1.0000 | 1.0000 | no |
| H1_tier2 | 1.0000 | 1.0000 | no |
| H1_tier3 | 0.4531 | 1.0000 | no |
| H1_tier4 | 1.0000 | 1.0000 | no |
| H2_rcs | 0.3340 | 1.0000 | no |
| H2_cfs | n/a | n/a | — |
| H3_did | 0.7108 | 1.0000 | no |

*p-values adjusted for false discovery rate (Benjamini–Hochberg).*
