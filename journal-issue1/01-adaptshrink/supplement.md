# Supplement

## S1. Variants of AdaptShrink

**AS-fast** applies the ensemble rule to our step selection model, our p-uniform*-type estimator and PET-PEESE, avoiding UBCMA. **AS-solo** is a positive-part James-Stein blend of the DL estimate and the PET intercept with a jackknife interval.

## S2. Development simulations and the effect of correcting two errors

Grid 1: 54 settings (mu 0, 0.2, 0.5; tau 0, 0.1, 0.3; 10 or 40 studies; three selection mechanisms), 80 repeats. Grid 2: 54 continuous settings (tau 0.1, 0.3, 0.5; 5 or 40 studies), 40 repeats. Grid 3: 36 binary settings (mu 0, 0.4, 0.8; tau 0.15, 0.4; 10 or 40 studies), 40 repeats. All had quality bias. The original composite criterion counted a setting for a method if its matched-coverage interval width (twice the 95th percentile of the absolute error) was not significantly larger than any comparator's and its coverage was at least 88%.

**Table S1.** Settings meeting the criterion (mean coverage), as first coded and after correction.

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

## S3. Constants of the shrinkage comparators

**Table S2.** Factors taken from the development simulations (equal weight per setting).

| Method matched | Shrinkage factor c | Width factor f | Scenarios | Data sets |
|---|---|---|---|---|
| AS-auto | 0.924 | 1.509 | 144 | 7,920 |
| AS-ensemble | 0.870 | 1.315 | 144 | 7,920 |
| AS-calibrated | 0.870 | 1.668 | 144 | 7,920 |
| Trim and fill | 0.877 | 0.422 | 144 | 7,920 |
| PET-PEESE | 0.778 | 3.161 | 144 | 7,920 |
| Henmi-Copas | 0.972 | 1.085 | 144 | 7,920 |
| UBCMA | 0.855 | 1.194 | 144 | 7,433 |
| AS-auto (grid 1 only) | 0.916 | 1.730 | 54 | 4,320 |
| AS-auto (grid 2 only) | 0.914 | 1.172 | 54 | 2,160 |
| AS-auto (grid 3 only) | 0.940 | 1.882 | 36 | 1,440 |

The primary comparator used c = 0.924 and f = 1.509. The least-squares factor was 0.663, the constant subtraction matching AS-auto's mean 0.033, and the development bias of REML 0.162.

## S4. Original generator

**Table S3.** As Table 1, original generator.

| Estimator | Usable % | Bias (MCSE) | RMSE (MCSE) | Coverage % (MCSE) | Width | Interval score (MCSE) |
|---|---|---|---|---|---|---|
| REML + HKSJ | 100.0 | 0.122 (0.0003) | 0.189 (0.0004) | 70.2 (0.12) | 0.413 | 1.40 (0.006) |
| DL + HKSJ | 100.0 | 0.122 (0.0003) | 0.189 (0.0004) | 70.7 (0.12) | 0.421 | 1.38 (0.006) |
| Henmi-Copas | 100.0 | 0.111 (0.0004) | 0.188 (0.0004) | 71.6 (0.12) | 0.445 | 1.41 (0.006) |
| Trim and fill (fixed effect) | 100.0 | 0.073 (0.0005) | 0.186 (0.0005) | 43.7 (0.14) | 0.195 | 2.83 (0.011) |
| PET-PEESE | 100.0 | 0.026 (0.0011) | 0.356 (0.0022) | 85.1 (0.11) | 1.192 | 1.87 (0.007) |
| UBCMA, true ratings | 92.8 | 0.090 (0.0006) | 0.226 (0.0006) | 76.0 (0.13) | 0.512 | 1.82 (0.010) |
| UBCMA, no ratings | 98.2 | 0.124 (0.0005) | 0.227 (0.0013) | 69.0 (0.13) | 0.461 | 2.08 (0.015) |
| AS-ensemble | 100.0 | 0.072 (0.0005) | 0.190 (0.0005) | 82.8 (0.11) | 0.606 | 1.35 (0.007) |
| AS-calibrated | 100.0 | 0.072 (0.0005) | 0.190 (0.0005) | 88.7 (0.09) | 0.764 | 1.25 (0.006) |
| AS-gated | 100.0 | 0.103 (0.0004) | 0.182 (0.0004) | 79.9 (0.11) | 0.511 | 1.17 (0.005) |
| AS-solo | 100.0 | 0.068 (0.0009) | 0.289 (0.0021) | 86.3 (0.11) | 1.225 | 1.78 (0.008) |
| AS-auto, true ratings | 100.0 | 0.091 (0.0004) | 0.178 (0.0004) | 89.4 (0.09) | 0.675 | 1.06 (0.004) |
| AS-auto, no ratings | 100.0 | 0.096 (0.0004) | 0.179 (0.0004) | 85.0 (0.10) | 0.559 | 1.07 (0.005) |
| REML, widened to AS-auto width | 100.0 | 0.122 (0.0003) | 0.189 (0.0004) | 89.9 (0.08) | 0.675 | 1.07 (0.004) |
| REML, shrunk and widened | 100.0 | 0.099 (0.0003) | 0.167 (0.0003) | 92.1 (0.08) | 0.624 | 0.82 (0.003) |

**Table S4.** As Table 3, original generator.

| REML estimate | RMSE | Coverage % | Interval score | AS-auto minus this: RMSE (MCSE) | Coverage, points (MCSE) | Interval score |
|---|---|---|---|---|---|---|
| (AS-auto, true ratings) | 0.178 | 89.4 | 1.06 | - | - | - |
| Multiplied by 0.92, widened (primary) | 0.167 | 92.1 | 0.82 | +0.012 (0.0002) | -2.7 (0.10) | +0.23 |
| Multiplied by 0.92, not widened | 0.167 | 77.6 | 1.06 | +0.012 (0.0002) | +11.8 (0.11) | -0.01 |
| Minus 0.033, widened | 0.170 | 92.2 | 0.83 | +0.008 (0.0002) | -2.8 (0.09) | +0.22 |
| Multiplied by 0.66 (least squares), widened | 0.114 | 96.1 | 0.68 | +0.064 (0.0004) | -6.7 (0.09) | +0.38 |
| Minus 0.162 (development bias), widened | 0.150 | 86.5 | 0.89 | +0.028 (0.0004) | +2.9 (0.12) | +0.16 |

## S5. Methods against shrunk REML with factors fixed in development

**Table S5.** Main generator. Both the shrinkage and the width factor come from the development simulations.

| Method (M) | Data sets | Shrinkage factor | RMSE, M | RMSE, shrunk REML | Difference (MCSE) | Coverage %, M | Coverage %, shrunk REML | Interval score, M | Interval score, shrunk REML |
|---|---|---|---|---|---|---|---|---|---|
| AS-auto, true ratings | 96,000 | 0.92 | 0.179 | 0.170 | +0.009 (0.0002) | 83.9 | 83.4 | 1.25 | 1.01 |
| AS-ensemble | 96,000 | 0.87 | 0.187 | 0.156 | +0.031 (0.0004) | 78.9 | 82.6 | 1.45 | 0.97 |
| AS-calibrated | 96,000 | 0.87 | 0.187 | 0.156 | +0.031 (0.0004) | 85.5 | 90.1 | 1.30 | 0.86 |
| UBCMA, true ratings | 88,024 | 0.85 | 0.218 | 0.152 | +0.065 (0.0007) | 72.1 | 80.3 | 1.85 | 1.00 |
| Trim and fill (fixed effect) | 96,000 | 0.88 | 0.185 | 0.158 | +0.027 (0.0004) | 37.7 | 36.9 | 3.13 | 2.60 |
| PET-PEESE | 96,000 | 0.78 | 0.311 | 0.135 | +0.177 (0.0016) | 81.9 | 99.4 | 1.79 | 1.13 |
| Henmi-Copas | 96,000 | 0.97 | 0.190 | 0.185 | +0.005 (0.0002) | 63.2 | 65.8 | 1.80 | 1.62 |

## S6. Sensitivity to the shrinkage factor

![Line graph of root mean squared error of the shrunk random-effects estimate against the shrinkage factor, with the AdaptShrink-auto value as a horizontal line.](figures/review_figure2.png)

**Figure S1.** RMSE of c times the REML estimate, main generator, overall and by true effect. This uses the evaluation data and is a sensitivity analysis. The horizontal line is AS-auto over all settings and is comparable with the solid curve only. Overall, factors up to 0.94 gave a smaller RMSE than AS-auto; at c = 0.96 it was 0.181 against 0.179.

## S7. Published software and subsets

**Table S6.** First 100 repeats of each setting.

| Estimator | Usable % | Bias (MCSE) | RMSE (MCSE) | Coverage % (MCSE) | Width | Interval score (MCSE) |
|---|---|---|---|---|---|---|
| REML + HKSJ | 100.0 | 0.132 (0.0009) | 0.192 (0.0010) | 60.0 (0.36) | 0.354 | 1.91 (0.019) |
| REML, shrunk and widened | 100.0 | 0.109 (0.0008) | 0.169 (0.0009) | 83.7 (0.28) | 0.535 | 1.01 (0.011) |
| AS-auto, true ratings | 100.0 | 0.099 (0.0011) | 0.178 (0.0011) | 84.3 (0.29) | 0.601 | 1.25 (0.015) |
| AS-auto, no ratings | 100.0 | 0.104 (0.0011) | 0.181 (0.0011) | 79.0 (0.33) | 0.497 | 1.31 (0.016) |
| Trim and fill (fixed effect) | 100.0 | 0.081 (0.0014) | 0.186 (0.0013) | 37.4 (0.42) | 0.170 | 3.17 (0.033) |
| Trim and fill (REML, metafor) | 99.9 | 0.114 (0.0011) | 0.184 (0.0011) | 58.5 (0.42) | 0.306 | 1.92 (0.023) |
| Step selection model (own code) | 97.0 | 0.065 (0.0062) | 0.535 (0.0697) | 77.7 (0.40) | 0.570 | 1.24 (0.025) |
| Step selection model (metafor) | 96.4 | 0.081 (0.0026) | 0.258 (0.0366) | 77.6 (0.40) | 0.584 | 1.26 (0.037) |
| p-uniform*-type (own code) | 82.1 | -0.280 (0.1281) | 11.865 (2.2245) | 80.6 (0.43) | 1.356 | 18.93 (5.118) |
| p-uniform* (puniform) | 94.4 | 0.086 (0.0016) | 0.184 (0.0017) | 81.7 (0.37) | 0.597 | 1.14 (0.016) |
| Henmi-Copas | 100.0 | 0.120 (0.0010) | 0.190 (0.0011) | 63.4 (0.38) | 0.390 | 1.80 (0.020) |
| PET-PEESE | 100.0 | 0.032 (0.0030) | 0.311 (0.0035) | 81.8 (0.37) | 0.953 | 1.83 (0.024) |

**Table S7.** First 25 repeats of each setting, including Copas-Shi at default settings. Copas-Shi returned no result in 53 of 2,400 data sets.

| Estimator | Usable % | Bias (MCSE) | RMSE (MCSE) | Coverage % (MCSE) | Width | Interval score (MCSE) |
|---|---|---|---|---|---|---|
| REML + HKSJ | 100.0 | 0.132 (0.0017) | 0.191 (0.0019) | 60.6 (0.74) | 0.355 | 1.91 (0.038) |
| REML, shrunk and widened | 100.0 | 0.109 (0.0016) | 0.169 (0.0018) | 83.5 (0.56) | 0.536 | 1.02 (0.021) |
| AS-auto, true ratings | 100.0 | 0.098 (0.0022) | 0.180 (0.0023) | 84.7 (0.56) | 0.602 | 1.22 (0.029) |
| AS-auto, no ratings | 100.0 | 0.104 (0.0022) | 0.181 (0.0023) | 79.0 (0.66) | 0.500 | 1.30 (0.031) |
| Copas-Shi (metasens) | 97.8 | 0.123 (0.0020) | 0.189 (0.0022) | 53.6 (0.84) | 0.290 | 2.19 (0.047) |

**Table S8.** Data sets on which every method run on all data sets gave a result.

| Estimator | Usable % | Bias (MCSE) | RMSE (MCSE) | Coverage % (MCSE) | Width | Interval score (MCSE) |
|---|---|---|---|---|---|---|
| REML + HKSJ | 100.0 | 0.153 (0.0005) | 0.204 (0.0007) | 58.1 (0.23) | 0.379 | 2.01 (0.010) |
| Henmi-Copas | 100.0 | 0.140 (0.0006) | 0.201 (0.0007) | 62.9 (0.25) | 0.424 | 1.88 (0.011) |
| Trim and fill (fixed effect) | 100.0 | 0.099 (0.0007) | 0.193 (0.0007) | 32.8 (0.34) | 0.168 | 3.34 (0.017) |
| PET-PEESE | 100.0 | 0.061 (0.0028) | 0.342 (0.0033) | 81.8 (0.24) | 1.070 | 1.91 (0.011) |
| UBCMA, true ratings | 100.0 | 0.114 (0.0011) | 0.230 (0.0013) | 70.3 (0.27) | 0.468 | 1.97 (0.016) |
| AS-auto, true ratings | 100.0 | 0.121 (0.0006) | 0.190 (0.0007) | 82.4 (0.15) | 0.546 | 1.24 (0.006) |
| AS-auto, no ratings | 100.0 | 0.125 (0.0006) | 0.192 (0.0007) | 77.3 (0.17) | 0.485 | 1.33 (0.006) |
| REML, shrunk and widened | 100.0 | 0.128 (0.0005) | 0.181 (0.0006) | 82.9 (0.12) | 0.571 | 1.05 (0.004) |

## S8. Comparators that failed

**Table S9.** Extreme estimates and missing results. "First100" rows allow comparison of our code with published software.

| Estimator | Data sets | No estimate % | RMSE | Median absolute error | Errors over 1 | Errors over 5 | Largest error |
|---|---|---|---|---|---|---|---|
| p-uniform*-type (own code) | 96,000 | 17.5 | 12.960 | 0.106 | 592 | 276 | 652.7 |
| Step selection model (own code) | 96,000 | 3.1 | 0.505 | 0.102 | 319 | 188 | 17.7 |
| AS-fast | 96,000 | 0.0 | 0.336 | 0.100 | 263 | 115 | 12.6 |
| p-curve | 96,000 | 19.4 | 0.318 | 0.203 | 73 | 0 | 1.6 |
| p-uniform*-type (own code) | 9,600 | 17.9 | 11.865 | 0.107 | 60 | 28 | 589.0 |
| p-uniform* (puniform) | 9,600 | 5.6 | 0.184 | 0.105 | 2 | 0 | 1.2 |
| Step selection model (own code) | 9,600 | 3.0 | 0.535 | 0.104 | 30 | 19 | 17.6 |
| Step selection model (metafor) | 9,600 | 3.6 | 0.258 | 0.104 | 20 | 3 | 11.2 |

AS-fast, which uses two of these estimators, had RMSE 0.336, coverage 94.9% and mean width 1.53. Our step selection model had RMSE 0.505 and coverage 77.5%; p-curve 0.318 and 55.2%; the p-uniform*-type estimator 12.96 and 80.4%. Counting a missing result as not covering, coverage was 39.9% for p-curve, 66.2% for the p-uniform*-type estimator and 66.7% for UBCMA.

## S9. Failures of UBCMA inside AS-auto

UBCMA failed or gave an infinite interval in 8.3% of data sets; AS-auto's mean width was then 0.98 instead of 0.57.

## S10. Magnesium after myocardial infarction

The 20 trials other than ISIS-4 and MAGIC (8,213 participants) in a Cochrane review of intravenous magnesium [30], with 0.5 added to every cell, were analysed; no risk-of-bias ratings were available to UBCMA. ISIS-4 [31] and MAGIC [32] together gave a log odds ratio of 0.05 (standard error 0.029). AS-auto moved the REML estimate from -0.62 to -0.43, still far from the large trials. This is one example, not a test of accuracy.

**Table S10.** Estimates for the smaller magnesium trials.

| Method | Log odds ratio | 95% interval |
|---|---|---|
| DL + HKSJ | -0.50 | -0.67 to -0.32 |
| REML + HKSJ | -0.62 | -0.89 to -0.35 |
| Trim and fill (fixed effect) | -0.41 | -0.57 to -0.25 |
| PET-PEESE | -0.44 | -0.64 to -0.25 |
| Henmi-Copas | -0.50 | -0.65 to -0.35 |
| UBCMA (no ratings available) | -0.45 | -0.66 to -0.25 |
| AS-ensemble | -0.43 | -0.68 to -0.19 |
| AS-auto | -0.43 | -0.72 to -0.15 |

## S11. Reproduction and design files

Refitting every method on one repeat of each setting reproduced the saved estimates to rounding, apart from p-curve where no estimate exists. Every refit with altered ratings first reproduced the saved AS-auto result from the saved member estimates (largest difference below 1e-10). The 1000-repeat simulation itself was not run again.

SHA-256 of the design files:

- Held-out design (9 December 2026; file `DESIGN_AMENDMENT.md` in the code archive): `b62cb288d6e39dd7d7018d62513af5cd384f4cb90cc42e9dfd68718c9b919fb2`
- Rules for the post-review yardsticks (12 December 2026; file `RULES.txt` in the code archive): `079dcc339f2526d03a35fd4fe6e0a1da55872a255df345c4721ef3ace1824f3d`

These hashes identify the files; they do not prove when they were written.
