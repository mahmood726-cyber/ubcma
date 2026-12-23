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

**Table S3.** As Table 3, original generator.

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

**Table S4.** As Table 5, original generator.

| REML estimate | RMSE | Coverage % | Interval score | AS-auto minus this: RMSE (MCSE) | Coverage, points (MCSE) | Interval score |
|---|---|---|---|---|---|---|
| (AS-auto, true ratings) | 0.178 | 89.4 | 1.06 | - | - | - |
| Multiplied by 0.92, widened (primary) | 0.167 | 92.1 | 0.82 | +0.012 (0.0002) | -2.7 (0.10) | +0.23 |
| Multiplied by 0.92, not widened | 0.167 | 77.6 | 1.06 | +0.012 (0.0002) | +11.8 (0.11) | -0.01 |
| Minus 0.033, widened | 0.170 | 92.2 | 0.83 | +0.008 (0.0002) | -2.8 (0.09) | +0.22 |
| Multiplied by 0.66 (least squares), widened | 0.114 | 96.1 | 0.68 | +0.064 (0.0004) | -6.7 (0.09) | +0.38 |
| Minus 0.162 (development bias), widened | 0.150 | 86.5 | 0.89 | +0.028 (0.0004) | +2.9 (0.12) | +0.16 |

## S5. Arm with negative and large effects: all estimators

**Table S5.** 132 settings, 150 repeats each, by true mean effect. Frozen factors. RMSE, bias and coverage as in Table 9.

| Estimator | RMSE, effect -0.5 | RMSE, effect -0.3 | RMSE, effect 0.8 | Bias, effect -0.5 | Bias, effect -0.3 | Bias, effect 0.8 | Coverage %, effect -0.5 | Coverage %, effect -0.3 | Coverage %, effect 0.8 |
|---|---|---|---|---|---|---|---|---|---|
| REML + HKSJ | 0.171 | 0.184 | 0.138 | 0.100 | 0.111 | 0.083 | 72.6 | 69.9 | 75.6 |
| DL + HKSJ | 0.171 | 0.184 | 0.138 | 0.100 | 0.111 | 0.083 | 73.1 | 70.6 | 76.0 |
| REML, widened to AS-auto width | 0.171 | 0.184 | 0.138 | 0.100 | 0.111 | 0.083 | 91.8 | 86.5 | 94.2 |
| REML, shrunk and widened | 0.183 | 0.184 | 0.103 | 0.131 | 0.125 | 0.015 | 82.6 | 83.8 | 96.8 |
| Henmi-Copas | 0.181 | 0.191 | 0.142 | 0.096 | 0.103 | 0.072 | 74.7 | 75.3 | 76.7 |
| Trim and fill (fixed effect) | 0.188 | 0.198 | 0.152 | 0.063 | 0.067 | 0.031 | 43.7 | 36.1 | 45.9 |
| PET-PEESE | 0.340 | 0.301 | 0.307 | 0.115 | 0.103 | -0.026 | 82.7 | 80.5 | 81.4 |
| UBCMA, true ratings | 0.221 | 0.249 | 0.171 | 0.064 | 0.072 | 0.046 | 80.7 | 75.1 | 82.2 |
| AS-ensemble | 0.197 | 0.208 | 0.151 | 0.069 | 0.072 | 0.033 | 83.1 | 78.3 | 85.2 |
| AS-calibrated | 0.197 | 0.208 | 0.151 | 0.069 | 0.072 | 0.033 | 88.7 | 84.5 | 90.8 |
| AS-gated | 0.174 | 0.185 | 0.136 | 0.090 | 0.097 | 0.064 | 80.2 | 77.4 | 84.3 |
| AS-auto, true ratings | 0.173 | 0.185 | 0.133 | 0.082 | 0.090 | 0.052 | 89.8 | 84.2 | 93.0 |

**Table S5b.** Each method against REML shrunk and widened by the factors fixed for it in development, by true mean effect. Positive differences favour shrunk REML for RMSE and interval score, and the method for coverage.

| True effect | Method | RMSE, method minus shrunk REML (MCSE) | Coverage difference, points (MCSE) | Interval score difference |
|---|---|---|---|---|
| -0.5 | AS-auto, true ratings | -0.009 (0.0010) | +7.2 (0.39) | +0.01 |
| -0.5 | AS-ensemble | +0.003 (0.0019) | +13.5 (0.51) | +0.15 |
| -0.5 | AS-calibrated | +0.003 (0.0019) | +7.2 (0.43) | +0.26 |
| -0.5 | UBCMA, true ratings | +0.024 (0.0033) | +17.6 (0.61) | +0.24 |
| -0.5 | Trim and fill (fixed effect) | -0.005 (0.0015) | +20.9 (0.62) | -0.66 |
| -0.5 | PET-PEESE | +0.123 (0.0058) | -14.6 (0.43) | +0.50 |
| -0.5 | Henmi-Copas | +0.007 (0.0011) | +1.4 (0.36) | +0.08 |
| -0.3 | AS-auto, true ratings | +0.001 (0.0011) | +0.4 (0.46) | +0.32 |
| -0.3 | AS-ensemble | +0.022 (0.0023) | +3.5 (0.60) | +0.65 |
| -0.3 | AS-calibrated | +0.022 (0.0023) | -0.9 (0.51) | +0.59 |
| -0.3 | UBCMA, true ratings | +0.063 (0.0049) | +6.7 (0.75) | +1.24 |
| -0.3 | Trim and fill (fixed effect) | +0.012 (0.0020) | +10.4 (0.72) | +0.41 |
| -0.3 | PET-PEESE | +0.111 (0.0055) | -18.6 (0.52) | +0.62 |
| -0.3 | Henmi-Copas | +0.008 (0.0012) | +3.3 (0.42) | -0.00 |
| 0.8 | AS-auto, true ratings | +0.030 (0.0010) | -3.8 (0.32) | +0.17 |
| 0.8 | AS-ensemble | +0.050 (0.0018) | -5.1 (0.44) | +0.43 |
| 0.8 | AS-calibrated | +0.050 (0.0018) | -3.7 (0.36) | +0.31 |
| 0.8 | UBCMA, true ratings | +0.067 (0.0025) | -3.4 (0.52) | +0.45 |
| 0.8 | Trim and fill (fixed effect) | +0.052 (0.0016) | -2.9 (0.71) | +0.98 |
| 0.8 | PET-PEESE | +0.166 (0.0067) | -14.6 (0.47) | +0.36 |
| 0.8 | Henmi-Copas | +0.020 (0.0008) | -8.7 (0.38) | +0.30 |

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
| Limit meta-analysis (metasens) | 98.3 | 0.066 (0.0022) | 0.248 (0.0027) | 84.7 (0.32) | 0.735 | 1.28 (0.016) |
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

The 20 trials other than ISIS-4 and MAGIC (8,213 participants) in a Cochrane review of intravenous magnesium [30], with 0.5 added to every cell, were analysed; no risk-of-bias ratings were available to UBCMA. The review's trial data are used with Cochrane's permission; the author works for Cochrane (see Competing interests). ISIS-4 [31] and MAGIC [32] together gave a log odds ratio of 0.05 (standard error 0.029). AS-auto moved the REML estimate from -0.62 to -0.43, still far from the large trials. This is one example, not a test of accuracy.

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

- Plan for the arm with negative and large effects, RoBMA and published software on all repeats (17 December 2026; file `RULES_17dec.md`; departures from it in `RULES_17dec_NOTES.md`): `a8c2744b3246a60cd3a305dae27ed9244da201366cc15437cd1db983f744a297`

These hashes identify the files; they do not prove when they were written.

## S12. Order of analyses

The development simulations came first. The held-out settings, the amended generator, the widening of REML to AdaptShrink's width and the wording rules followed on 9 December 2026. After a review of the then draft by an AI system, the shrunk comparators, the analyses of ratings and the published software on subsets were added under rules dated 12 December 2026, written after the reviewer's results on a subset had been seen. On 17 December 2026 limit meta-analysis, then the arm with negative and large effects and the widening check for every method were added, again after review by AI. No estimator or development constant was changed by any of these additions.

The amended generator, the widening of REML to AdaptShrink's width, the number of repeats and the wording rules were written in a dated, unregistered file before the 1000-repeat run, after a run of 11 repeats had been seen. That file named the widening matched in each setting as the comparison that decides whether coverage is more than width. Correcting two programming errors in the author's earlier code (trim-and-fill and PET-PEESE, both members of AdaptShrink) greatly weakened the development results (Table S1); all reported results use the corrected code. The arm with negative and large effects was planned with 250 repeats per setting; it was stopped on the clock, before any result was read, when 150 were complete.

**Stopped runs of published software (17 December 2026).** The plan of that date (`RULES_17dec.md`) also included two runs that were not completed. Neither was scored and neither contributes to any result; departures from the plan are recorded in `RULES_17dec_NOTES.md`.

- RoBMA 4.0.0 with package defaults, planned for up to the first 100 repeats of each setting, was started as one process and stopped after about nine minutes. Its saved output holds 10 data sets (the first repeat of 10 of the 96 settings).
- The extension of metafor selmodel, puniform, metafor trim-and-fill (REML) and metasens limit meta-analysis from 100 to all 1000 repeats was started and stopped after about three minutes, to free the processors for the other runs. The first three had saved 321 further data sets (repeats 101 to 103 of all 96 settings and 33 data sets of repeat 104); limit meta-analysis had saved none. Published software therefore stays on the first 100 repeats (Copas-Shi on the first 25).

## S13. Median absolute error, and AS-auto on the same data sets

**Table S11.** Added after review (17 December 2026), main settings. Each row uses the data sets on which the method and AS-auto both gave a result. Median absolute error is taken over all those data sets together; shrunk REML uses the method's matched factor of Table 1. RMSE as in the main text.

| Method (M) | Data sets | Median absolute error: M | Median absolute error: shrunk REML | Median absolute error: AS-auto | RMSE: M | RMSE: AS-auto |
|---|---|---|---|---|---|---|
| Trim and fill (fixed effect) | 96,000 | 0.107 | 0.082 | 0.102 | 0.185 | 0.179 |
| Trim and fill (REML, metafor) | 9,595 | 0.110 | 0.106 | 0.102 | 0.184 | 0.178 |
| PET-PEESE | 96,000 | 0.151 | 0.070 | 0.102 | 0.311 | 0.179 |
| Henmi-Copas | 96,000 | 0.113 | 0.110 | 0.102 | 0.190 | 0.179 |
| Step selection model (metafor) | 9,259 | 0.104 | 0.082 | 0.101 | 0.258 | 0.178 |
| p-uniform* (puniform) | 9,061 | 0.105 | 0.085 | 0.101 | 0.184 | 0.178 |
| Limit meta-analysis (metasens) | 9,440 | 0.121 | 0.076 | 0.103 | 0.248 | 0.178 |
| Copas-Shi (metasens) | 2,347 | 0.112 | 0.113 | 0.102 | 0.189 | 0.178 |
