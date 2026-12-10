# AdaptShrink, a weighted average of publication-bias corrections for meta-analysis: a simulation evaluation

Mahmood Ahmad

Royal Free Hospital, London, United Kingdom; Tahir Heart Institute, Rabwah, Pakistan

ORCID: 0000-0001-9107-3704 [OWNER TO CONFIRM: a second ORCID iD, 0009-0003-7781-4478, appears on a related article]

Correspondence: [OWNER TO CONFIRM: corresponding author e-mail]

## Abstract

**Background:** Methods that adjust a meta-analysis for publication bias rest on different assumptions and often disagree. AdaptShrink combines several of them into one estimate. We evaluated whether it is better than conventional random-effects meta-analysis, than its components and than simply widening a random-effects interval.

**Methods:** Simulation study. AdaptShrink averages a joint bias model (UBCMA), PET-PEESE and trim-and-fill, giving less weight to imprecise and outlying members; its "auto" version switches rule according to estimated heterogeneity. Its three constants were chosen on development grids, which we report after correcting two programming errors in the member estimators. We then evaluated it with the constants fixed in 96 new scenarios, 1000 replicates each, against 14 estimators and three random-effects (REML) intervals widened to AdaptShrink's width. An amended generator, in which selection is always applied, was specified before the run, and the original generator was also run. Measures were bias, root mean squared error (RMSE), coverage, width and interval score of 95% confidence intervals (CIs), with Monte Carlo standard errors (MCSEs).

**Results:** Correcting the errors reduced the number of development scenarios in which AdaptShrink-auto met our composite criterion from 31 to 18 of 51 (continuous outcomes) and from 20 to 18 of 30 (odds ratios). In the new scenarios (amended generator), AdaptShrink-auto and REML had RMSE 0.179 and 0.193 (difference -0.014, MCSE 0.0002), bias 0.100 and 0.133, and coverage 83.9% and 59.6% (MCSE 0.1); AdaptShrink intervals were 1.7 times as wide. A REML interval widened to the same mean width in each scenario covered 84.4% with the same interval score, so the coverage gain was explained by width. AdaptShrink-auto covered more than the widened interval only with step selection and study-quality bias (+4.9 points) and 1 to 3 points less in most other conditions. Its coverage was 59.5% and 72.2% in the two step-selection conditions and 67% at between-study SD 0.4. With neither selection nor quality bias, REML was better (RMSE 0.092 against 0.111). With the original generator the overall picture was the same. In trials of magnesium after myocardial infarction it moved the estimate little towards the later large trials.

**Conclusions:** AdaptShrink-auto reduced RMSE by about 7% relative to random effects, but its coverage gain is what widening a random-effects interval gives, and coverage stayed well below nominal where selection was strong. These simulations do not justify using it as a default estimator. It has not been compared with Bayesian model averaging or validated by an independent group.

**Keywords:** Meta-Analysis as Topic; Publication Bias; Computer Simulation; Models, Statistical; Selection Bias; heterogeneity; model averaging

**Abbreviations:** AS, AdaptShrink; CI, confidence interval; DL, DerSimonian-Laird; HKSJ, Hartung-Knapp-Sidik-Jonkman; MCIW0, matched-coverage interval width of fixed half-width; MCSE, Monte Carlo standard error; PET-PEESE, precision-effect test and precision-effect estimate with standard error; REML, restricted maximum likelihood; RMSE, root mean squared error; UBCMA, unified bias-calibrated meta-analysis.

## Introduction

Random-effects meta-analysis, with the DL [1] or REML [2] estimate of between-study variance and, often, the HKSJ interval [3,4], allows for heterogeneity but assumes that the available studies are not a selected sample. Methods intended to relax that assumption include trim-and-fill [5,6], regression on the standard error such as PET-PEESE [7], which builds on tests of funnel-plot asymmetry [8], selection models [9,10], the Henmi-Copas interval, which is designed to be less sensitive to selection [11], and methods based on the distribution of P values [12,13,14]. Comparisons have found that no method performs best across conditions [15,16,17] and that several perform poorly when heterogeneity is present [16,17]. One response is to combine methods, for example by Bayesian model averaging [18] or by weighting estimates with an allowance for disagreement between them [19].

AdaptShrink is a simple, non-Bayesian combination of this kind. We asked whether it improves on conventional random effects and on its own components, and where it fails.

## Methods

Reporting follows the ADEMP structure [20]; a completed checklist is supplied. No protocol was registered.

### The AdaptShrink estimators

Each member j supplies an estimate and a standard error s(j), taken as its CI half-width divided by 1.96. With m the median of the member estimates, member weights are 1 / (s(j)^2 + (estimate j - m)^2). The combined estimate is the weighted mean; its variance is the sum of squared weights times s(j)^2, divided by the squared sum of weights, plus the weighted variance of the members about the combined estimate (the between-member variance, D^2). The CI half-width is the square root of that variance times the t quantile with one degree of freedom fewer than the number of members. This is a heuristic: the members use the same data, so the formula is not a derived sampling variance.

- **AS-ensemble:** members UBCMA, PET-PEESE and trim-and-fill.
- **AS-calibrated:** the same estimate, with 2D added to the half-width.
- **AS-gated:** a blend of REML-HKSJ (weight 1 - g) and AS-calibrated (weight g), for both estimate and half-width, where g = t^2 / (t^2 + 4) and t is the PET asymmetry statistic.
- **AS-auto:** AS-calibrated if the DL between-study SD is below 0.2, otherwise AS-gated.
- **AS-fast:** the ensemble rule applied to a step selection model, a p-uniform*-type estimator and PET-PEESE, avoiding UBCMA.
- **AS-solo:** a positive-part James-Stein blend of the DL estimate and the PET intercept, with a jackknife interval.

When UBCMA fails to converge or returns an infinite interval, the ensemble has two members and the t quantile has one degree of freedom (12.7), so the interval is very wide; this is part of the method as defined here, not an implementation choice made for the study. Even with all three members the multiplier is t with 2 degrees of freedom, 4.30 against 1.96 for a normal interval, which is the main source of the width of the AdaptShrink intervals.

UBCMA is a likelihood model developed by the present author that jointly includes a two-component normal heterogeneity distribution, a logistic selection function (of significance, precision, direction and study quality) and additive shifts for risk-of-bias indicators, with a profile-likelihood interval. [OWNER TO CONFIRM: citation and DOI of the UBCMA article, and whether it needs correction; see the supplementary checks.] The three constants (2 in AS-calibrated, 4 in the gate and 0.2 in the switch) were chosen by looking at results on the development grids.

### Comparators

DL-HKSJ, REML-HKSJ (HKSJ scale factor not allowed below 1), trim-and-fill (L0 estimator, fixed-effect centre) [6], PET-PEESE (weighted least squares with estimated dispersion) [7], Henmi-Copas [11], a selection model with one step at one-sided P = 0.025 [10], p-curve [14], a conditional-likelihood estimator modelled on p-uniform* [13], and UBCMA. All were implemented in Python. To separate the effect of interval width from the effect of the combination rule, three further intervals kept the REML estimate and changed only the half-width: (i) multiplied by one constant in each scenario so that the mean width equals that of AdaptShrink-auto in that scenario (called width-matched); (ii) set in each data set to the half-width of AdaptShrink-auto in that data set; (iii) multiplied by one constant over all scenarios, matching the overall mean width. The constants come from the simulation results, so (i) and (iii) are not procedures an analyst could apply, and (i) and (iii) are matched on mean, not on distribution of width. On 300 simulated data sets, trim-and-fill and PET-PEESE agreed with metafor [21] and ordinary R regression to machine precision, Henmi-Copas with metafor within 0.00003 and the step selection model within 0.0002. The p-uniform*-type estimator did not agree closely with the related model in metafor (median absolute difference 0.010, maximum 0.12) and should not be read as an evaluation of the published p-uniform* software. The step selection model and the p-uniform*-type estimator use Wald intervals, not profile-likelihood intervals.

### Data-generating mechanisms

Continuous outcomes: study standard errors uniform on 0.05 to 0.25; true effects normal with mean mu and SD tau. Binary outcomes: two groups of 20 to 199 participants, control risk uniform on 0.1 to 0.5, and log odds ratios computed with 0.5 added to every cell. Each study had three binary risk-of-bias indicators (probabilities 0.35, 0.28, 0.22). Where quality bias was present, each indicator added 0.10, 0.08 or 0.06 to the study's effect (about 0.07 on average).

Selection favoured positive effects. "None": all studies observed. "Step": inclusion probability 1 for one-sided P below 0.025, 0.35 for 0.025 to 0.05 and 0.10 otherwise. "Copas": a latent-variable rule in which a study is observed if -0.2 + 0.12/SE + d > 0, where d is 0.9 times the hyperbolic tangent of the standardised residual (measured from the overall mean mu, so ignoring the quality shift) plus an independent standard normal variable scaled by the square root of 0.19; d is therefore not unit-variance and this is a heuristic rule, not the Copas-Shi likelihood.

Two generators were used. In the original generator, k is the number of studies before selection; if fewer than six studies survived (four when k was 5), the data were redrawn, and after repeated failures all studies were kept. This rule, inherited from the original code, often applies no selection when k is small: in 21 of the 64 held-out selection scenarios more than 10% of data sets kept every study. In the amended generator (specified before the final run, see below), k is the number of published studies: candidate studies are drawn one at a time from the same distributions and published or not by the same rule, until k are published. Selection is always applied, and a published data set of 8 studies needed on average 22.6 candidates under step selection with continuous outcomes (Copas 10.1). With the amended generator "k = 25" therefore describes more studies conducted than with the original one, and results are not like-for-like between generators. The development grids used the original generator.

### Development grids

Grid 1: 54 scenarios (mu 0, 0.2, 0.5; tau 0, 0.1, 0.3; k 10, 40; three selection mechanisms), 80 replicates. Grid 2: 54 continuous scenarios (tau 0.1, 0.3, 0.5; k 5, 40), 40 replicates. Grid 3: 36 binary scenarios (mu 0, 0.4, 0.8; tau 0.15, 0.4; k 10, 40), 40 replicates. All had quality bias. A further focused grid (mu 0.2, tau 0.1, k 40, 300 replicates) included smooth logistic selection.

The original composite criterion counted a scenario for a method if (i) its MCIW0 was not significantly larger than that of any comparator, by paired bootstrap, and (ii) its coverage was at least 88%. MCIW0 is twice the 95th percentile of the absolute error; it uses the true value and so cannot be computed in practice. Ties count in favour of the method, so meeting the criterion is not evidence of superiority. Scenarios without enough converged results were not scored.

### Held-out evaluation

With all constants fixed, we used parameter values not in the development grids: continuous outcomes with mu 0 or 0.3, tau 0.05, 0.2 or 0.4, k 8 or 25; binary outcomes with mu 0 or 0.5, tau 0.2, k 8 or 25; each with three selection mechanisms and with and without quality bias (96 scenarios). An earlier version of this study ran 11 replicates per scenario with the original generator. Before any further replicate was computed, the amended generator, the width-matched comparators, the interval score, the number of replicates and the wording rules below were fixed in a dated file (`DESIGN_AMENDMENT.md`, 9 December 2026, 00:05). The 32 scenarios without selection are identical in both generators and were run once. The target was 1000 replicates per scenario for each generator, run in blocks of 10 replicates over all scenarios, and was reached for both.

Measures were mean bias, RMSE, coverage, mean CI width and the interval score (width plus 40 times the distance by which the interval misses the truth; lower is better [22]), with equal weight per scenario. MCSEs were computed from replicate-to-replicate variation within scenarios; those of differences between estimators are paired, on data sets where both gave a usable fit. For differences involving a width-matched interval, which depends on the data through the constants, a jackknife over 50 groups of replicates (re-estimating the constants) was used. Failed fits were excluded method by method, so methods with failures were assessed on slightly different data. The wording rules were: a difference is called material only if it exceeds 1.96 MCSE and is at least 2 percentage points of coverage, or 0.005 in RMSE or interval score; AdaptShrink-auto is credited with a coverage gain beyond widening only if its coverage minus that of the width-matched interval (i) is material and positive over all scenarios and its interval score is not materially worse. The generator family is the same as in development, so this is a test on new settings, not an independent validation.

### Computing

To make 160,000 data sets possible, the likelihoods of UBCMA, the step selection model and the p-uniform*-type estimator were compiled (`code/run/fast.py`) without changing the optimiser, start values, tolerances or interval construction, and scipy distribution objects in Henmi-Copas and p-curve were replaced by the functions they call. On 288 data sets already computed with the original code, the estimates of DL, REML, trim-and-fill, PET-PEESE, Henmi-Copas, p-curve and AS-solo were identical, and those of the step model and the p-uniform*-type estimator agreed to 7e-8 (the latter's convergence flag differed in 3 data sets). For UBCMA the optimiser stops at a loose tolerance and its path is sensitive to rounding: estimates differed by a median of 6e-5 (99th percentile 0.007, maximum 0.03) and the convergence flag in 17 of 288 data sets (5.9%, in both directions). Because UBCMA is an ensemble member, the AdaptShrink estimates inherit this: median differences were 2e-6 to 5e-6, 99th percentile up to 0.05 and maximum 0.29. The original code changed its own flag after a relative perturbation of 1e-12 in 13 of those 17 data sets. The fast code is therefore equivalent to the original within this instability, not identical to it; the instability itself affects which members enter AdaptShrink.

### Illustration

The 20 trials other than ISIS-4 and MAGIC (called "smaller" below, although two of them, Zhu and Woods, enrolled 3,179 and 2,300 participants) of intravenous magnesium (log odds ratios with 0.5 added to every cell) after myocardial infarction, from a Cochrane review [23] as distributed with the R package metadat, were analysed with the outcome signed so that benefit was in the favoured direction. Results are compared with the two large trials, ISIS-4 [24] and MAGIC [25], pooled by inverse variance. This is one example, not a test of accuracy: small-study differences in these trials need not be due to publication bias.

### Software and seeds

Python 3.13.13, numpy 2.4.6, scipy 1.17.1, pandas 2.3.3, matplotlib 3.10.9; R 4.6.0 with metafor 5.0.1 and metadat 1.6.0 for validation. Development grids used base seed 20260613 plus 100000 times the scenario index plus the replicate number; the original generator in the held-out grid used 20261208 in the same way, and the amended generator used numpy's SeedSequence from (20261209, scenario, replicate). UBCMA used five optimiser restarts and at most 60 iterations.

## Results

### Effect of correcting the member estimators

The first version of the code had a trim-and-fill implementation that imputed far too many studies and a PET-PEESE implementation whose standard errors ignored heterogeneity. Both are members of the ensemble. Correcting them changed the development results substantially (Table 1). In grid 2, AS-auto met the criterion in 18 of 51 scenarios instead of 31, against 14 for REML-HKSJ, and its mean coverage was 77%. In the focused grid with strong selection, AS-ensemble coverage was 64%, 59% and 71% under smooth, step and Copas selection, and its MCIW0 was 7%, 12% and 6% smaller than that of Henmi-Copas. UBCMA had a smaller MCIW0 than AS-ensemble in all three.

**Table 1. Development grids before and after correction.** Number of scored scenarios meeting the composite criterion, with mean coverage over scored scenarios in parentheses. Grid 1, 54 scenarios; grid 2, continuous; grid 3, binary. "As first coded" contained the two errors; the constants of AS-calibrated, AS-gated and AS-auto were chosen on these grids. REML, Henmi-Copas and trim-and-fill were not scored as candidates in grids 2 and 3 in the original analysis.

| Method | Grid 1, as first coded | Grid 1, corrected | Grid 2, as first coded | Grid 2, corrected | Grid 3, as first coded | Grid 3, corrected |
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

### Held-out evaluation, amended generator

Each scenario had 1000 replicates. AS-auto had the smallest overall RMSE, 0.179, against 0.184 for AS-gated, 0.185 for trim-and-fill, 0.190 for Henmi-Copas and 0.193 for REML-HKSJ (Table 2, Figure 1). The paired difference from REML-HKSJ was -0.014 (MCSE 0.0002), and AS-auto had a materially lower mean squared error in 55 of 96 scenarios and a materially higher one in 26. Its bias was lower than that of REML (0.100 against 0.133) but higher than those of AS-ensemble (0.080) and PET-PEESE (0.036); PET-PEESE was much more variable. Coverage was 83.9% for AS-auto with mean width 0.604, against 59.6% with width 0.354 for REML-HKSJ. AS-fast reached 94.9% coverage with very wide intervals and large errors, and the step selection model and the p-uniform*-type estimator sometimes returned extreme estimates. UBCMA failed or gave an infinite interval in 8.3% of data sets; where it did, AS-auto had two members and a mean width of 0.98, against 0.57 where it did not.

**Table 2. Held-out performance over 96 scenarios, amended generator.** 1000 replicates per scenario; each scenario weighted equally. MCSE, Monte Carlo standard error. Failed fits are excluded. Interval score: lower is better. The last three rows keep the REML estimate and change only the width (see Methods).

| Method | Usable fits (%) | Bias (MCSE) | RMSE (MCSE) | Coverage % (MCSE) | Mean width | Interval score (MCSE) |
|---|---|---|---|---|---|---|
| DL + HKSJ | 100.0 | 0.133 (0.0003) | 0.193 (0.0003) | 60.1 (0.1) | 0.361 | 1.91 (0.01) |
| REML + HKSJ | 100.0 | 0.133 (0.0003) | 0.193 (0.0003) | 59.6 (0.1) | 0.354 | 1.93 (0.01) |
| Trim and fill | 100.0 | 0.081 (0.0004) | 0.185 (0.0004) | 37.7 (0.1) | 0.170 | 3.13 (0.01) |
| PET-PEESE | 100.0 | 0.036 (0.0009) | 0.311 (0.0012) | 81.9 (0.1) | 0.959 | 1.79 (0.01) |
| Henmi-Copas | 100.0 | 0.121 (0.0003) | 0.190 (0.0003) | 63.2 (0.1) | 0.390 | 1.80 (0.01) |
| Step selection model | 96.9 | 0.065 (0.0018) | 0.505 (0.0186) | 77.5 (0.1) | 0.571 | 1.26 (0.01) |
| p-curve | 80.6 | 0.236 (0.0011) | 0.318 (0.0016) | 55.2 (0.2) | 0.671 | 3.64 (0.02) |
| p-uniform*-type | 82.5 | -0.390 (0.0454) | 12.960 (0.7040) | 80.4 (0.1) | 1.413 | 22.07 (1.81) |
| UBCMA | 91.7 | 0.098 (0.0006) | 0.218 (0.0006) | 72.1 (0.1) | 0.458 | 1.85 (0.01) |
| AS-solo | 100.0 | 0.076 (0.0007) | 0.262 (0.0012) | 81.9 (0.1) | 1.006 | 1.75 (0.01) |
| AS-ensemble | 100.0 | 0.080 (0.0004) | 0.187 (0.0004) | 78.9 (0.1) | 0.557 | 1.45 (0.01) |
| AS-fast | 100.0 | 0.070 (0.0010) | 0.336 (0.0104) | 94.9 (0.1) | 1.528 | 1.67 (0.01) |
| AS-calibrated | 100.0 | 0.080 (0.0004) | 0.187 (0.0004) | 85.5 (0.1) | 0.702 | 1.30 (0.01) |
| AS-gated | 100.0 | 0.113 (0.0003) | 0.184 (0.0003) | 72.3 (0.1) | 0.453 | 1.48 (0.01) |
| AS-auto | 100.0 | 0.100 (0.0003) | 0.179 (0.0003) | 83.9 (0.1) | 0.604 | 1.25 (0.00) |
| REML, width-matched (scenario) | 100.0 | 0.133 (0.0003) | 0.193 (0.0003) | 84.4 (0.1) | 0.604 | 1.25 (0.00) |
| REML centre, AS-auto width (same data set) | 100.0 | 0.133 (0.0003) | 0.193 (0.0003) | 81.1 (0.1) | 0.604 | 1.37 (0.00) |
| REML, one width factor | 100.0 | 0.133 (0.0003) | 0.193 (0.0003) | 81.8 (0.1) | 0.604 | 1.14 (0.00) |

![Three dot plots comparing the estimators on mean bias, root mean squared error and coverage. AdaptShrink variants have bias between 0.07 and 0.11, RMSE similar to or slightly below random effects for most variants, and coverage between 72% and 95%, mostly below 95%. The width-matched random-effects interval, in red, has coverage close to AS-auto.](figures/figure1_heldout_overall.png)

**Figure 1. Held-out performance, amended generator.** Mean bias, RMSE and 95% CI coverage with 1.96 Monte Carlo standard error bars. AdaptShrink variants (AS) in blue, the width-matched REML interval in red. Values outside an axis are printed.

**Is the coverage gain more than width?** Over all scenarios, the width-matched REML interval covered 84.4%, against 83.9% for AS-auto (difference -0.5 points, jackknife MCSE 0.1), with the same interval score (Table 3). By the rule fixed in advance, AS-auto therefore gets no credit for coverage beyond widening: the gain over REML (+24.3 points) is accounted for by its width. The data-set-level comparison separates the parts. A REML estimate with AS-auto's width in each data set covered 81.1%, so AS-auto's estimate adds 2.9 points of coverage and 0.117 of interval score over that, whereas AS-auto's widths, which vary from data set to data set, cover less (by 3.3 points) than the same average width spread evenly. One constant factor (1.70) over all scenarios gave 81.8% coverage and a better interval score than AS-auto (1.14 against 1.25). In 16 of 96 scenarios AS-auto covered materially more than the width-matched interval, in 35 materially less; its interval score was materially worse in 43 scenarios and better in 15, with no net difference overall (0.000).

**Table 3. Coverage and interval score differences, REML-HKSJ intervals and AS-auto.** Over all 96 scenarios, equal weight. Differences in coverage in percentage points; negative interval score differences favour the first term. Where a width-matched interval is involved the MCSE is from a jackknife.

| Comparison | Coverage difference, points (MCSE) amended | Interval score difference (MCSE) amended | Coverage difference, points (MCSE) original | Interval score difference (MCSE) original |
|---|---|---|---|---|
| Width effect: REML width-matched minus REML | +24.8 (not computed) | -0.679 (not computed) | +19.7 (not computed) | -0.331 (not computed) |
| AS-auto minus REML (total) | +24.3 (0.1) | -0.679 (0.005) | +19.2 (0.1) | -0.345 (0.005) |
| AS-auto minus REML width-matched (scenario) | -0.5 (0.1) | +0.000 (0.005) | -0.5 (0.1) | -0.014 (0.005) |
| AS-auto minus REML with one width factor | +2.1 (0.1) | +0.111 (0.004) | -0.6 (0.1) | +0.124 (0.004) |
| AS-auto minus REML centre with AS-auto width | +2.9 (0.1) | -0.117 (0.002) | +1.8 (0.1) | -0.061 (0.002) |

Performance depended on the data-generating conditions (Table 4, Figure 2). With neither selection nor quality bias, REML-HKSJ was best (RMSE 0.092, coverage 96%) and AS-auto paid a price (RMSE 0.111). Under step selection AS-auto covered 65.8% (59.5 to 72.2% by condition); only estimators with large errors did better on average (AS-fast 92%, p-uniform*-type 79%, step selection model 78%), with PET-PEESE at 75%. AS-auto's coverage minus that of the width-matched interval was +0.6 points (negligible) without and +4.9 points (MCSE 0.3) with quality bias, the only condition in which it did materially better in coverage and interval score. In all other conditions it covered 1.3 to 2.8 points less than the width-matched interval. At tau = 0.4 coverage of AS-auto was 67%, below that of Henmi-Copas (72%), and with k = 25 it was 78% against 45% for REML (Table 5). At tau = 0.05 it was 96%.

**Table 4. Held-out RMSE and coverage by quality bias and selection mechanism, amended generator.** 16 scenarios each, 1000 replicates per scenario.

| Quality bias | Selection | REML coverage % | REML RMSE | Width-matched REML coverage % | AS-auto coverage % | AS-auto minus width-matched, points (MCSE) | AS-auto RMSE | Henmi-Copas RMSE | Trim-and-fill RMSE |
|---|---|---|---|---|---|---|---|---|---|
| absent | none | 95.9 | 0.092 | 99.3 | 97.2 | -2.0 (0.1) | 0.111 | 0.107 | 0.138 |
| absent | step | 43.2 | 0.233 | 71.6 | 72.2 | +0.6 (0.3) | 0.214 | 0.225 | 0.202 |
| absent | copas | 72.6 | 0.152 | 95.8 | 93.7 | -2.1 (0.2) | 0.142 | 0.151 | 0.162 |
| present | none | 81.2 | 0.118 | 97.6 | 94.8 | -2.8 (0.2) | 0.125 | 0.131 | 0.145 |
| present | step | 20.1 | 0.292 | 54.6 | 59.5 | +4.9 (0.3) | 0.262 | 0.281 | 0.253 |
| present | copas | 44.8 | 0.195 | 87.5 | 86.2 | -1.3 (0.3) | 0.173 | 0.188 | 0.183 |

**Table 5. Coverage and RMSE by tau, k and outcome, amended generator.**

| Subset | Scenarios | REML coverage % | Width-matched REML coverage % | AS-auto coverage % | AS-auto minus width-matched, points (MCSE) | REML RMSE | AS-auto RMSE |
|---|---|---|---|---|---|---|---|
| tau = 0.05 | 24 | 63.9 | 95.3 | 95.7 | +0.3 (0.1) | 0.093 | 0.078 |
| tau = 0.2 | 48 | 57.6 | 87.6 | 86.4 | -1.3 (0.1) | 0.201 | 0.182 |
| tau = 0.4 | 24 | 59.4 | 66.9 | 67.3 | +0.4 (0.2) | 0.245 | 0.236 |
| k = 8 | 48 | 74.2 | 90.5 | 90.0 | -0.5 (0.1) | 0.203 | 0.194 |
| k = 25 | 48 | 45.1 | 78.3 | 77.8 | -0.5 (0.1) | 0.182 | 0.163 |
| Outcome = continuous | 72 | 61.1 | 81.6 | 81.5 | -0.1 (0.1) | 0.174 | 0.164 |
| Outcome = logor | 24 | 55.2 | 92.9 | 91.2 | -1.6 (0.1) | 0.241 | 0.218 |

![Two panels showing coverage and RMSE for eight estimators in six conditions. Random effects is accurate with no selection or quality bias, and the width-matched random-effects interval has coverage as high or higher than AS-auto in four of six conditions; all methods lose coverage under step selection.](figures/figure2_heldout_strata.png)

**Figure 2. Held-out performance by condition, amended generator.** Coverage (upper) and RMSE (lower) for eight estimators, with and without quality bias, under no selection, step selection and Copas selection.

### Held-out evaluation, original generator

With the original generator, whose selection is often absent for small k, the results had the same pattern with higher coverage (Table 6, secondary analysis): AS-auto had RMSE 0.178 and coverage 89.4%, REML-HKSJ 0.189 and 70.2%, and the width-matched REML interval 89.9% (AS-auto minus width-matched, -0.5 points, MCSE 0.1; Table 3). The 11-replicate run reported in an earlier version gave RMSE 0.181 and 0.191 and coverage 89.1% and 70.2%, close to these values.

**Table 6. Held-out performance, original generator (selected estimators).** 1000 replicates per scenario, as Table 2.

| Method | Usable fits (%) | Bias (MCSE) | RMSE (MCSE) | Coverage % (MCSE) | Mean width | Interval score (MCSE) |
|---|---|---|---|---|---|---|
| REML + HKSJ | 100.0 | 0.122 (0.0003) | 0.189 (0.0004) | 70.2 (0.1) | 0.413 | 1.40 (0.01) |
| REML, width-matched (scenario) | 100.0 | 0.122 (0.0003) | 0.189 (0.0004) | 89.9 (0.1) | 0.675 | 1.07 (0.00) |
| Trim and fill | 100.0 | 0.073 (0.0005) | 0.186 (0.0005) | 43.7 (0.1) | 0.195 | 2.83 (0.01) |
| PET-PEESE | 100.0 | 0.026 (0.0011) | 0.356 (0.0022) | 85.1 (0.1) | 1.192 | 1.87 (0.01) |
| Henmi-Copas | 100.0 | 0.111 (0.0004) | 0.188 (0.0004) | 71.6 (0.1) | 0.445 | 1.41 (0.01) |
| UBCMA | 92.8 | 0.090 (0.0006) | 0.226 (0.0006) | 76.0 (0.1) | 0.512 | 1.82 (0.01) |
| AS-ensemble | 100.0 | 0.072 (0.0005) | 0.190 (0.0005) | 82.8 (0.1) | 0.606 | 1.35 (0.01) |
| AS-auto | 100.0 | 0.091 (0.0004) | 0.178 (0.0004) | 89.4 (0.1) | 0.675 | 1.06 (0.00) |

### Magnesium after myocardial infarction

The 20 smaller trials (8,213 participants) gave a DL-HKSJ log odds ratio for death of -0.50 (95% CI -0.67 to -0.32), whereas ISIS-4 and MAGIC together gave 0.05 (standard error 0.029). AS-auto gave -0.43 (95% CI -0.72 to -0.15); the other estimates are shown in Figure 3. Apart from p-curve, whose interval was very wide, every method kept an interval entirely on the side of benefit, far from the large trials. Adding 0.5 only to trials with a zero cell instead (a metafor recomputation, `code/run/magnesium_addrule_check.R`, log in `code/results/magnesium_addrule_check.log`) gives a DL-HKSJ estimate of -0.57 (95% CI -0.79 to -0.34).

![Forest plot of fifteen estimates of the log odds ratio from twenty small magnesium trials. All lie well to the benefit side of the large-trial result near zero, except p-curve, which has a very wide interval.](figures/figure3_magnesium.png)

**Figure 3. Magnesium after myocardial infarction.** Estimates and 95% CIs from 20 smaller trials; solid line, no effect; dashed line, pooled ISIS-4 and MAGIC result. The p-curve interval extends beyond the axis.

## Discussion

AdaptShrink-auto had lower bias than conventional random effects (though PET-PEESE had less still) and, by a small margin, lower RMSE (by 7%, with narrow MCSEs but a difference of 0.014 on a scale where errors are 0.18), and raised coverage from 60% to 84%. Once the REML interval is widened to the same average width, however, it covers as well (84.4%) with the same interval score, and a single constant factor over all scenarios did better on the interval score. The coverage gain therefore comes from the width of the interval, not from where the combination rule puts it. Its estimate adds a little (2.9 points at equal width in each data set), but the data-dependent widths do not: they are very wide when UBCMA is lost from the average, which happens in about 8% of data sets, and not otherwise tied to the size of the error (within scenarios the mean rank correlation between AS-auto's width and the absolute error was -0.03, against 0.02 for REML). Only with step selection and quality bias, the hardest condition, did AdaptShrink-auto do better than widening, by 4.9 points, and its coverage there was 59.5%. Coverage stayed far below 95% when selection followed a step function or heterogeneity was large, and was too high with neither selection nor bias. Because the generator adds study-quality bias as a second, separate source of error, REML coverage was 81% even without selection (Table 4).

The results also show how much a comparison of correction methods can depend on implementation and on the data generator. Two errors in familiar estimators had made the combined method look considerably better than it is, and a generator that silently omitted selection in small data sets made all methods look better. Checking every comparator against reference software, and checking that a selection scenario selects, should precede any claim about a new method. A numerical point: the UBCMA fit stops at a loose tolerance, and its convergence flag changed in about 6% of data sets after a perturbation of 1e-12, which in turn changes the AdaptShrink interval.

For practice, we suggest treating AdaptShrink, at most, as one sensitivity analysis reported beside the conventional estimate and established methods, not as a replacement. The magnesium example shows that agreement among corrections does not mean the correction is sufficient.

### Limitations

The author designed both the method and UBCMA, one of its members, so this is not a neutral comparison. The interval formulae are heuristic. The constants were tuned on related simulations. The dated design file has no external timestamp or version-control record (file times are consistent with the stated order, but an independent reader cannot verify them). The amended generator and the width-matched comparators were specified after the 11-replicate run had been seen, though before any further replicate; the wording rules were set at the same time. Width-matched intervals use constants taken from the simulation results and match mean width only. One generator family, effect measures limited to a continuous scale and log odds ratios, and a one-sided selection direction known to the methods limit generality; and the amended generator, by publishing k studies, changes what k means. The speed-ups to UBCMA and the selection models are equivalent to the original code within the instability described in Methods, not identical. Robust Bayesian meta-analysis [18], the Copas-Shi selection model [9] and the published p-uniform* software were not included. Failed fits were excluded; the p-curve and p-uniform*-type estimators failed in 19% and 18% of data sets. Replicates 0 to 10 of the original-generator run reuse seeds seen in the 11-replicate run. Several results (the width-matched intervals, the Table 3 differences) depend on one summary of width per scenario. The simulations cannot show how often the assumed forms of selection occur in medical research.

## Statements

**Reporting guideline:** ADEMP structure for simulation studies [20]; the completed checklist is `CHECKLIST_ADEMP.md`. PRISMA and CONSORT do not apply (no systematic review or trial). The magnesium illustration uses published aggregate data only.

**Traceability:** every number in Tables 2 to 6, the magnesium paragraph and the main Abstract figures (RMSE, coverage, width factors, scenario counts) is checked against the saved result files by `code/run/verify_numbers.py` (281 checks, log in `code/results/verify_numbers.log`).

**Author contributions (CRediT, OWNER TO CONFIRM):** Mahmood Ahmad: Conceptualization, Methodology, Software, Formal analysis, Writing - original draft, Writing - review and editing.

**Funding:** None. [OWNER TO CONFIRM]

**Competing interests (draft, OWNER TO CONFIRM):** The author is an editor of this journal [source wording: honorary member of the editorial board of Synthēsis and former Editor-in-Chief]. The author had no role, and must have no role, in the handling, peer review or editorial decision for this manuscript, which must be managed by an independent editor. The author also developed UBCMA, a component of the method evaluated.

**Ethics approval:** Not required: computer-generated data and published aggregate trial results only. [OWNER TO CONFIRM]

**Data availability:** Simulation outputs (per-replicate results, about 350 MB) and the magnesium data (also available as dat.li2007 in the R package metadat) are provided as supplementary files. [OWNER TO CONFIRM: repository and DOI]

**Code availability:** All code, including the corrected estimators, the scripts that produce each table and figure and the checks against R, is provided as supplementary files. [OWNER TO CONFIRM: repository URL and licence]

**Use of artificial intelligence (draft, OWNER TO CONFIRM):** An AI system (Claude, Anthropic) was used to check the code and earlier results, correct errors, run the new analyses and revise the manuscript. The author reviewed the results and text and takes responsibility for them.

## References

1. DerSimonian R, Laird N. Meta-analysis in clinical trials. Controlled Clinical Trials. 1986;7(3):177-188. doi:10.1016/0197-2456(86)90046-2. PMID: 3802833.
2. Viechtbauer W. Bias and Efficiency of Meta-Analytic Variance Estimators in the Random-Effects Model. Journal of Educational and Behavioral Statistics. 2005;30(3):261-293. doi:10.3102/10769986030003261.
3. Hartung J, Knapp G. A refined method for the meta-analysis of controlled clinical trials with binary outcome. Statistics in Medicine. 2001;20(24):3875-3889. doi:10.1002/sim.1009. PMID: 11782040.
4. IntHout J, Ioannidis JP, Borm GF. The Hartung-Knapp-Sidik-Jonkman method for random effects meta-analysis is straightforward and considerably outperforms the standard DerSimonian-Laird method. BMC Medical Research Methodology. 2014;14(1):25. doi:10.1186/1471-2288-14-25. PMID: 24548571.
5. Duval S, Tweedie R. Trim and Fill: A Simple Funnel-Plot–Based Method of Testing and Adjusting for Publication Bias in Meta-Analysis. Biometrics. 2000;56(2):455-463. doi:10.1111/j.0006-341x.2000.00455.x. PMID: 10877304.
6. Duval S, Tweedie R. A Nonparametric “Trim and Fill” Method of Accounting for Publication Bias in Meta-Analysis. Journal of the American Statistical Association. 2000;95(449):89-98. doi:10.1080/01621459.2000.10473905.
7. Stanley TD, Doucouliagos H. Meta-regression approximations to reduce publication selection bias. Research Synthesis Methods. 2014;5(1):60-78. doi:10.1002/jrsm.1095. PMID: 26054026.
8. Egger M, Davey Smith G, Schneider M, Minder C. Bias in meta-analysis detected by a simple, graphical test. BMJ. 1997;315(7109):629-634. doi:10.1136/bmj.315.7109.629. PMID: 9310563.
9. Copas J, Shi JQ. Meta-analysis, funnel plots and sensitivity analysis. Biostatistics. 2000;1(3):247-262. doi:10.1093/biostatistics/1.3.247. PMID: 12933507.
10. Vevea JL, Hedges LV. A General Linear Model for Estimating Effect Size in the Presence of Publication Bias. Psychometrika. 1995;60(3):419-435. doi:10.1007/bf02294384.
11. Henmi M, Copas JB. Confidence intervals for random effects meta-analysis and robustness to publication bias. Statistics in Medicine. 2010;29(29):2969-2983. doi:10.1002/sim.4029. PMID: 20963748.
12. van Assen MALM, van Aert RCM, Wicherts JM. Meta-analysis using effect size distributions of only statistically significant studies. Psychological Methods. 2015;20(3):293-309. doi:10.1037/met0000025. PMID: 25401773.
13. van Aert RCM, van Assen MALM. Correcting for publication bias in a meta-analysis with the p-uniform* method. Psychonomic Bulletin & Review. 2026;33(3):102. doi:10.3758/s13423-025-02812-4. PMID: 41760983.
14. Simonsohn U, Nelson LD, Simmons JP. p-Curve and Effect Size. Perspectives on Psychological Science. 2014;9(6):666-681. doi:10.1177/1745691614553988. PMID: 26186117.
15. McShane BB, Böckenholt U, Hansen KT. Adjusting for Publication Bias in Meta-Analysis. Perspectives on Psychological Science. 2016;11(5):730-749. doi:10.1177/1745691616662243. PMID: 27694467.
16. Carter EC, Schönbrodt FD, Gervais WM, Hilgard J. Correcting for Bias in Psychology: A Comparison of Meta-Analytic Methods. Advances in Methods and Practices in Psychological Science. 2019;2(2):115-144. doi:10.1177/2515245919847196.
17. Hong S, Reed WR. Using Monte Carlo experiments to select meta-analytic estimators. Research Synthesis Methods. 2021;12(2):192-215. doi:10.1002/jrsm.1467. PMID: 33150663.
18. Bartoš F, Maier M, Wagenmakers E, Doucouliagos H, Stanley TD. Robust Bayesian meta-analysis: Model-averaging across complementary publication bias adjustment methods. Research Synthesis Methods. 2023;14(1):99-116. doi:10.1002/jrsm.1594. PMID: 35869696.
19. Buckland ST, Burnham KP, Augustin NH. Model Selection: An Integral Part of Inference. Biometrics. 1997;53(2):603. doi:10.2307/2533961.
20. Morris TP, White IR, Crowther MJ. Using simulation studies to evaluate statistical methods. Statistics in Medicine. 2019;38(11):2074-2102. doi:10.1002/sim.8086. PMID: 30652356.
21. Viechtbauer W. Conducting Meta-Analyses in R with the metafor Package. Journal of Statistical Software. 2010;36(3). doi:10.18637/jss.v036.i03.
22. Gneiting T, Raftery AE. Strictly Proper Scoring Rules, Prediction, and Estimation. Journal of the American Statistical Association. 2007;102(477):359-378. doi:10.1198/016214506000001437.
23. Li J, Zhang Q, Zhang M, Egger M. Intravenous magnesium for acute myocardial infarction. Cochrane Database of Systematic Reviews. 2007;2007(2):CD002755. doi:10.1002/14651858.cd002755.pub2. PMID: 17443517.
24. ISIS-4 (Fourth International Study of Infarct Survival) Collaborative Group. ISIS-4: A randomised factorial trial assessing early oral captopril, oral mononitrate, and intravenous magnesium sulphate in 58 050 patients with suspected acute myocardial infarction. The Lancet. 1995;345(8951):669-685. doi:10.1016/s0140-6736(95)90865-x. PMID: 7661937.
25. Magnesium in Coronaries (MAGIC) Trial Investigators. Early administration of intravenous magnesium to high-risk patients with acute myocardial infarction in the Magnesium in Coronaries (MAGIC) Trial: a randomised controlled trial. The Lancet. 2002;360(9341):1189-1196. doi:10.1016/s0140-6736(02)11278-5. PMID: 12401244.
