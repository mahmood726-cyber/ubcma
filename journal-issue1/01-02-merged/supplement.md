# Supplement to: Is a publication-bias adjustment more than a wider interval or a uniform shrinkage? Two simulation studies

## S1. Development of AdaptShrink and the effect of two coding errors

The first version of the code had a trim-and-fill implementation that imputed far too many studies and a PET-PEESE implementation whose standard errors ignored heterogeneity. Both are members of the ensemble. Development grids: grid 1, 54 scenarios, 80 replicates; grid 2, 54 continuous scenarios, 40 replicates; grid 3, 36 binary scenarios, 40 replicates. The composite criterion counted a scenario for a method if twice the 95th percentile of its absolute error was not significantly larger than that of any comparator and its coverage was at least 88%. Ties count in favour of the method, and the criterion uses the true value, so meeting it is not evidence of superiority.

Variants: AS-fast applies the ensemble rule to the step selection model, the p-uniform*-type estimator and PET-PEESE. AS-solo is a positive-part James-Stein blend of the DerSimonian-Laird estimate and the PET intercept with a jackknife interval.

**Table S1.** Scenarios meeting the criterion (mean coverage over scored scenarios), before and after correction.

| Method | Grid 1, first code | Grid 1, corrected | Grid 2, first code | Grid 2, corrected | Grid 3, first code | Grid 3, corrected |
|---|---|---|---|---|---|---|
| AS-auto | not scored | 23/54 (0.85) | 31/51 (0.84) | 18/51 (0.77) | 20/30 (0.93) | 18/30 (0.87) |
| AS-ensemble | 31/54 (0.90) | 13/54 (0.76) | 16/51 (0.79) | 7/51 (0.67) | 14/30 (0.96) | 17/30 (0.89) |
| AS-calibrated | not scored | 19/54 (0.87) | 19/51 (0.88) | 13/51 (0.76) | 15/30 (0.98) | 21/30 (0.95) |
| AS-gated | not scored | 6/54 (0.61) | 18/51 (0.73) | 12/51 (0.67) | 13/30 (0.79) | 10/30 (0.73) |
| AS-fast | 13/54 (0.81) | 23/54 (0.85) | 6/51 (0.84) | 13/51 (0.90) | 15/30 (0.95) | 21/30 (0.95) |
| UBCMA | 19/54 (0.81) | 21/54 (0.81) | not scored | 9/51 (0.67) | not scored | 7/30 (0.77) |
| REML + HKSJ | 3/54 (0.44) | 3/54 (0.44) | not scored | 14/51 (0.57) | not scored | 5/30 (0.57) |
| Henmi-Copas | 3/54 (0.51) | 3/54 (0.51) | not scored | 7/51 (0.64) | not scored | 4/30 (0.52) |
| Trim and fill | 0/54 (0.29) | 0/54 (0.27) | not scored | 0/51 (0.24) | not scored | 0/30 (0.44) |

## S2. Study 1: further results

**Table S2.** REML intervals against AS-auto, all 96 scenarios. Differences are first term minus second; coverage in points; negative interval-score differences favour the first term.

| Comparison | Coverage, amended | Interval score, amended | Coverage, original | Interval score, original |
|---|---|---|---|---|
| AS-auto minus REML | 24.3 | -0.679 | 19.2 | -0.345 |
| AS-auto minus width-matched | -0.5 | 0.000 | -0.5 | -0.014 |
| AS-auto minus one width factor | 2.1 | 0.111 | -0.6 | 0.124 |
| AS-auto minus REML with AS-auto width | 2.9 | -0.117 | 1.8 | -0.061 |

**Table S3.** By tau, number of studies and outcome, amended generator.

| Subset | Scenarios | REML coverage % | Width-matched coverage % | AS-auto coverage % | REML RMSE | AS-auto RMSE |
|---|---|---|---|---|---|---|
| tau: 0.05 | 24 | 63.9 | 95.3 | 95.7 | 0.093 | 0.078 |
| tau: 0.2 | 48 | 57.6 | 87.6 | 86.4 | 0.201 | 0.182 |
| tau: 0.4 | 24 | 59.4 | 66.9 | 67.3 | 0.245 | 0.236 |
| k: 8 | 48 | 74.2 | 90.5 | 90.0 | 0.203 | 0.194 |
| k: 25 | 48 | 45.1 | 78.3 | 77.8 | 0.182 | 0.163 |
| outcome: continuous | 72 | 61.1 | 81.6 | 81.5 | 0.174 | 0.164 |
| outcome: log odds ratio | 24 | 55.2 | 92.9 | 91.2 | 0.241 | 0.218 |

**Table S4.** Original generator (selection often absent for small k), 1000 replicates per scenario.

| Method | Usable fits % | Bias | RMSE | Coverage % | Mean width | Interval score |
|---|---|---|---|---|---|---|
| DL + HKSJ | 100.0 | 0.122 | 0.189 | 70.7 | 0.421 | 1.38 |
| REML + HKSJ | 100.0 | 0.122 | 0.189 | 70.2 | 0.413 | 1.40 |
| Trim and fill | 100.0 | 0.073 | 0.186 | 43.7 | 0.195 | 2.83 |
| PET-PEESE | 100.0 | 0.026 | 0.356 | 85.1 | 1.192 | 1.87 |
| Henmi-Copas | 100.0 | 0.111 | 0.188 | 71.6 | 0.445 | 1.41 |
| Step selection model | 95.4 | 0.047 | 0.665 | 79.7 | 0.691 | 1.36 |
| p-curve | 74.3 | 0.243 | 0.330 | 58.8 | 0.745 | 3.43 |
| p-uniform*-type | 80.3 | -0.941 | 18.900 | 83.1 | 1.831 | 44.49 |
| UBCMA | 92.8 | 0.090 | 0.226 | 76.0 | 0.512 | 1.82 |
| AS-solo | 100.0 | 0.068 | 0.289 | 86.3 | 1.225 | 1.78 |
| AS-ensemble | 100.0 | 0.072 | 0.190 | 82.8 | 0.606 | 1.35 |
| AS-fast | 100.0 | 0.059 | 0.416 | 95.4 | 1.924 | 2.07 |
| AS-calibrated | 100.0 | 0.072 | 0.190 | 88.7 | 0.764 | 1.25 |
| AS-gated | 100.0 | 0.103 | 0.182 | 79.9 | 0.511 | 1.17 |
| AS-auto | 100.0 | 0.091 | 0.178 | 89.4 | 0.675 | 1.06 |
| REML, width-matched | - | 0.122 | 0.189 | 89.9 | 0.675 | 1.07 |
| REML, AS-auto width per data set | - | 0.122 | 0.189 | 87.6 | 0.675 | 1.12 |
| REML, one width factor | - | 0.122 | 0.189 | 90.0 | 0.675 | 0.93 |

**Table S5.** Copas-Shi minus comparator, paired on the same data sets, mean over scenarios (MCSE).

| Comparator | Coverage, points | Mean squared error | Interval score |
|---|---|---|---|
| REML + HKSJ | -6.9 (0.7) | -0.0006 (0.0004) | 0.274 (0.026) |
| REML, width-matched | -31.4 (0.9) | -0.0006 (0.0004) | 0.946 (0.036) |
| AS-auto | -31.1 (0.9) | 0.0043 (0.0004) | 0.983 (0.040) |

![Two panels of coverage and error for eight estimators by quality bias and selection rule.](figures/figureS1_heldout_strata.png)

**Figure S1.** Study 1, amended generator: coverage and RMSE by condition.

## S3. Magnesium illustration

Outcome death, log odds ratios with 0.5 added to every cell, signed so that benefit is in the favoured direction for one-sided methods. The 20 trials other than ISIS-4 and MAGIC included 8213 participants; "smaller" is relative, as two of them enrolled more than 2000. The two large trials pooled by inverse variance gave 0.05 (SE 0.029). This is one example, not a test of accuracy; small-study differences need not be due to publication bias. Study-level data are not reproduced here.

**Table S6.** Log odds ratio and 95% interval from the smaller trials.

| Method | Log odds ratio | 95% interval |
|---|---|---|
| DL + HKSJ | -0.50 | -0.67 to -0.32 |
| REML + HKSJ | -0.62 | -0.89 to -0.35 |
| Trim and fill | -0.41 | -0.57 to -0.25 |
| PET-PEESE | -0.44 | -0.64 to -0.25 |
| Henmi-Copas | -0.50 | -0.65 to -0.35 |
| Step selection model | -0.39 | -0.59 to -0.16 |
| p-curve | -0.04 | -0.59 to 1.53 |
| p-uniform*-type | -0.36 | -0.57 to -0.10 |
| UBCMA | -0.45 | -0.66 to -0.25 |
| AS-solo | -0.35 | -0.65 to -0.06 |
| AS-ensemble | -0.43 | -0.68 to -0.19 |
| AS-calibrated | -0.43 | -0.72 to -0.15 |
| AS-fast | -0.40 | -0.71 to -0.09 |
| AS-gated | -0.52 | -0.80 to -0.24 |
| AS-auto | -0.43 | -0.72 to -0.15 |

## S4. Study 2: network estimates

**Table S7.** Random-effects estimates against placebo (HbA1c percentage points) and the value after multiplying by 1 - 0.158(1 - λ). This shows the size of the adjustment; it is not a corrected estimate of any drug's effect. tau 0.33; I² 81%; inconsistency between designs Q = 22.5 on 7 degrees of freedom, P = 0.002.

| Treatment | Network estimate (95% CI) | λ | Adjusted |
|---|---|---|---|
| Rosiglitazone | -1.23 (-1.48 to -0.98) | 0.42 | -1.12 |
| Pioglitazone | -1.13 (-1.56 to -0.70) | 0.42 | -1.03 |
| Metformin | -1.13 (-1.43 to -0.82) | 0.40 | -1.02 |
| Miglitol | -0.95 (-1.40 to -0.50) | 0.20 | -0.83 |
| Acarbose | -0.84 (-1.32 to -0.36) | 0.20 | -0.74 |
| Benfluorex | -0.73 (-1.29 to -0.17) | no class | -0.73 |
| Vildagliptin | -0.70 (-1.39 to -0.01) | 0.48 | -0.64 |
| Sitagliptin | -0.57 (-1.26 to 0.12) | 0.48 | -0.52 |
| Sulfonylurea | -0.42 (-0.89 to 0.06) | 0.47 | -0.38 |

## S5. Study 2: supporting experiments with imposed inflation

In these experiments effects were multiplied by 1 + b and no study was removed, so selection was not simulated. In the first set, b = B(1 - λ) for all studies of a treatment (pattern A) or in proportion to study standard error (pattern B), 400 replicates, no heterogeneity; the internal funnel methods use each treatment's own placebo-controlled studies and could be applied to only some treatments. The measure is twice the 95th percentile of the absolute error, chosen without a protocol. These runs used two of the three contrasts of the single three-arm study.

**Table S8.** Change from unadjusted in twice the 95th percentile of absolute error (negative is better).

| Method | A, B=0 | A, B=0.15 | A, B=0.30 | B, B=0.15 | B, B=0.30 |
|---|---|---|---|---|---|
| True size (benchmark) | 0.000 | -0.118 | -0.306 | -0.097 | -0.222 |
| Registry, κ = 0.158 | 0.053 | -0.119 | -0.231 | -0.098 | -0.202 |
| Fixed κ = 0.5 | 0.416 | 0.200 | -0.096 | 0.241 | 0.017 |
| PET | 0.680 | 0.641 | 0.577 | 0.604 | 0.480 |
| Trim and fill | 0.035 | 0.021 | 0.024 | 0.015 | -0.002 |
| Henmi-Copas point estimate | 0.020 | 0.002 | -0.004 | 0.003 | -0.008 |

**Table S9.** Correction size drawn from the registry trial bootstrap (post hoc; 1000 replicates); bias proportional to 1 - λ. RMSE, HbA1c percentage points. "True size" is an unattainable benchmark. These runs used two of the three contrasts of the three-arm study.

| tau | B | Unadjusted | True size | Registry, record draws | Registry, trial draws |
|---|---|---|---|---|---|
| 0.00 | 0 | 0.107 | 0.107 | 0.161 | 0.139 |
| 0.00 | 0.15 | 0.133 | 0.098 | 0.125 | 0.116 |
| 0.00 | 0.3 | 0.195 | 0.097 | 0.123 | 0.141 |
| 0.33 | 0 | 0.261 | 0.261 | 0.266 | 0.262 |
| 0.33 | 0.15 | 0.270 | 0.238 | 0.245 | 0.249 |
| 0.33 | 0.3 | 0.308 | 0.223 | 0.248 | 0.264 |

**Table S10.** Known-size experiments under three bias patterns (2000 replicates), registry class weights and equal shrinkage, κ = 0.158. These runs used two of the three contrasts of the three-arm study.

| Bias pattern | B | tau 0: unadjusted | tau 0: class | tau 0: equal | tau 0.33: unadjusted | tau 0.33: class | tau 0.33: equal |
|---|---|---|---|---|---|---|---|
| none | 0 | 0.105 | 0.130 | 0.128 | 0.261 | 0.254 | 0.253 |
| proportional to 1-λ | 0.15 | 0.133 | 0.097 | 0.098 | 0.274 | 0.240 | 0.240 |
| proportional to 1-λ | 0.3 | 0.194 | 0.114 | 0.117 | 0.309 | 0.248 | 0.249 |
| equal for all classes | 0.15 | 0.131 | 0.099 | 0.098 | 0.273 | 0.241 | 0.240 |
| equal for all classes | 0.3 | 0.190 | 0.113 | 0.113 | 0.307 | 0.248 | 0.247 |
| proportional to λ | 0.15 | 0.132 | 0.103 | 0.100 | 0.274 | 0.243 | 0.240 |
| proportional to λ | 0.3 | 0.190 | 0.122 | 0.117 | 0.307 | 0.252 | 0.249 |

In a scrambled-weight control restricted to the eight classed treatments, the true assignment of λ beat the average permuted assignment by 0.005 (B = 0.15) and 0.028 (B = 0.30) on the Table S8 measure; a margin is expected because the same λ generated the bias.

## S6. Study 2: sensitivity of the registry gap

Applying the minimum of 8 per group to the trial-level data left five classes (κ 0.045, signed 0.009). Adding sulfonylurea gave 0.155 counting every analysis and 0.043 by trial. Counting every analysis, the slope of the gap on 1 - λ was 0.263 and the correlation 0.50 (permutation P = 0.15; class bootstrap 95% interval -0.91 to 0.96). By trial over the same seven classes they were 0.013 and -0.57.

## S7. Study 2 selection simulation with the trial-level κ

**Table S11.** As Table 5 of the article with κ = 0.044.

| Effect multiple | tau | Selection | Bias, unadjusted | Bias, class weights | RMSE, unadjusted | RMSE, class weights | RMSE, equal shrinkage | Class minus equal |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | none | -0.002 | -0.023 | 0.105 | 0.105 | 0.105 | 0.0001 |
| 1 | 0 | step | 0.006 | -0.015 | 0.102 | 0.102 | 0.102 | 0.0001 |
| 1 | 0 | Copas | 0.043 | 0.020 | 0.106 | 0.097 | 0.098 | -0.0007 |
| 1 | 0.33 | none | -0.002 | -0.023 | 0.258 | 0.254 | 0.253 | 0.0003 |
| 1 | 0.33 | step | 0.056 | 0.033 | 0.238 | 0.231 | 0.230 | 0.0001 |
| 1 | 0.33 | Copas | 0.142 | 0.117 | 0.271 | 0.254 | 0.255 | -0.0003 |
| 0.5 | 0 | none | 0.001 | -0.010 | 0.103 | 0.102 | 0.102 | 0.0000 |
| 0.5 | 0 | step | 0.045 | 0.033 | 0.106 | 0.100 | 0.101 | -0.0005 |
| 0.5 | 0 | Copas | 0.042 | 0.030 | 0.105 | 0.099 | 0.099 | -0.0004 |
| 0.5 | 0.33 | none | 0.000 | -0.010 | 0.258 | 0.253 | 0.252 | 0.0002 |
| 0.5 | 0.33 | step | 0.176 | 0.161 | 0.280 | 0.268 | 0.268 | -0.0002 |
| 0.5 | 0.33 | Copas | 0.141 | 0.127 | 0.272 | 0.260 | 0.261 | -0.0002 |
| 0.25 | 0 | none | 0.000 | -0.005 | 0.105 | 0.103 | 0.103 | 0.0000 |
| 0.25 | 0 | step | 0.101 | 0.093 | 0.145 | 0.138 | 0.139 | -0.0004 |
| 0.25 | 0 | Copas | 0.042 | 0.036 | 0.106 | 0.101 | 0.101 | -0.0003 |
| 0.25 | 0.33 | none | 0.002 | -0.004 | 0.257 | 0.251 | 0.251 | 0.0002 |
| 0.25 | 0.33 | step | 0.264 | 0.252 | 0.343 | 0.332 | 0.332 | -0.0001 |
| 0.25 | 0.33 | Copas | 0.143 | 0.134 | 0.275 | 0.265 | 0.265 | 0.0000 |

## S8. What was re-run for this article

All from saved inputs. Study 1: the summary tables were recomputed from the per-replicate files and were identical; 2400 data sets were regenerated from their seeds with REML results matching to rounding error; every estimator was refitted on one replicate of all 96 scenarios and matched the saved values to rounding error; the development-grid summaries and the magnesium analysis were recomputed and were identical. The 160,000-data-set simulation itself was not repeated. Study 2: the record summaries, the netmeta fit and all the simulations in the supplement were re-run and were identical. The AACT extraction and λ could not be re-run.

## S9. ADEMP checklist (Morris and colleagues)

| Item | Study 1 | Study 2 selection simulation |
|---|---|---|
| Aims | Does AS-auto improve on random effects, its members and widening? | Do registry class weights improve on equal shrinkage under selection? |
| Data-generating mechanisms | Methods 2.2 | Methods 2.3 |
| Estimand | Mean true effect | Nine placebo-relative mean differences |
| Methods | Methods 2.2 | Unadjusted, class-weighted and equal shrinkage at two κ values |
| Performance measures | Bias, RMSE, coverage, width, interval score, MCSEs | Bias, RMSE, MCSEs |
| Replicates | 1000 per scenario; coverage MCSE 0.1 points overall | 2000 per scenario |
| Failures | Excluded by method, proportions reported; also counted as non-coverage | None |
| Pre-specification | Partly (dated file, after an 11-replicate run) | Dated file written after all other results |
| Neutral comparison | No: the author designed the method | No: the author's own adjustment |

## S10. STROBE items for the registry analysis

| Item | Where |
|---|---|
| Design, setting, dates | Methods 2.3 (cross-sectional; AACT snapshot of 12 April 2026) |
| Participants (records) and eligibility | Methods 2.3; no flow diagram is possible because the snapshot was not available |
| Variables | Methods 2.3 |
| Bias | Limitations |
| Study size | All eligible records in the saved extraction |
| Statistical methods, sensitivity analyses | Methods 2.3; Section S6 |
| Main results, uncertainty | Results 3.2 |
| Limitations, generalisability | Discussion |
| Funding | Statements |
