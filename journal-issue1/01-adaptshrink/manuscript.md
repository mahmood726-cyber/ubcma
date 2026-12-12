# Does a publication-bias adjustment do better than shrinking and widening the usual estimate? A simulation study of AdaptShrink and other methods

Mahmood Ahmad

Royal Free Hospital, London, United Kingdom; Tahir Heart Institute, Rabwah, Pakistan

ORCID: 0000-0001-9107-3704

Correspondence: [OWNER TO CONFIRM: corresponding author e-mail]

## Abstract

**Background:** When studies with favourable results are more likely to be published, a meta-analysis can overstate a benefit. Many methods try to correct this. A correction should at least do better than two trivial changes to the usual result: making its interval wider, and pulling its estimate towards "no effect" by a fixed amount. We tested one new method, AdaptShrink, and several established methods in this way.

**Methods:** We simulated meta-analyses in which the true effect was known, in 96 settings with 1000 repeats each. AdaptShrink combines three methods. We compared it with the usual random-effects method, with that method's interval widened, and with that estimate multiplied by 0.92, a number fixed on separate earlier simulations. The shrinking comparison was added after review of an earlier version.

**Results:** AdaptShrink's 95% intervals contained the true effect more often than the usual ones (83.9% against 59.6%), but simply widening the usual intervals to the same average width did as well (84.4%). Its typical error was a little smaller than that of the usual estimate (0.179 against 0.193), but larger than that of the shrunk estimate (0.170). The shrunk and widened usual result covered 83.4% with narrower intervals. AdaptShrink had been given perfect information on each study's risk of bias; without it, coverage fell to 78.7%. Every established method in that comparison also had a larger error than the usual estimate shrunk, by a factor chosen from the same data, to the same average value. Two of our own versions of published methods sometimes returned extreme estimates, mostly when nearly every study was statistically significant; standard software did so less often.

**Conclusions:** We found no overall advantage of AdaptShrink over shrinking and widening the usual result, and it should not be used as a default method. Shrinking can work here because any bias in these simulations pushed results upwards and true effects were small or moderate, so it is a yardstick, not a recommended correction. Evaluations of bias corrections should report both comparisons.

**Keywords:** Meta-Analysis as Topic; Publication Bias; Computer Simulation; Models, Statistical; Selection Bias; heterogeneity; model averaging

**Abbreviations:** AS, AdaptShrink; DL, DerSimonian-Laird; HKSJ, Hartung-Knapp-Sidik-Jonkman; MCSE, Monte Carlo standard error; PET-PEESE, precision-effect test and precision-effect estimate with standard error; REML, restricted maximum likelihood; RMSE, root mean squared error; UBCMA, unified bias-calibrated meta-analysis.

## Introduction

Selective publication can exaggerate treatment benefit, as comparisons of regulatory submissions with journal reports have shown [1,2]. Methods that try to adjust for it include trim-and-fill [3,4], regression on the standard error [5,6], selection models [7,8], an interval designed to be less sensitive to selection [9], methods based on P values [10,11,12] and Bayesian model averaging [13]. Trial registries have also been used to inform selection models and publication weights [14,15]. Comparisons have found that no method performs best in all conditions and that several perform poorly when true effects vary between studies [16,17,18]. A limit meta-analysis, which shrinks study results according to small-study effects, has also been proposed [19], and in a comparison with preregistered multiple-laboratory replications three corrections did not substantively improve meta-analytic estimates [20].

A difficulty in judging a new adjustment is that two changes which use no information about bias can look like success. A wider interval covers the truth more often. An estimate moved towards zero is often less variable and, when bias is upward, less biased. We therefore asked whether AdaptShrink, a weighted average of adjusted estimates developed by the author, does anything that a widened and shrunk conventional result does not, and we applied the same test to established methods.

## Methods

Reporting follows the ADEMP structure [21]; a checklist is supplied. No protocol was registered.

### AdaptShrink

Each member method gives an estimate and a standard error s, taken as its interval half-width divided by 1.96. With m the median of the member estimates, weights are 1/(s^2 + (estimate - m)^2). The variance of the weighted mean is the sum of squared weights times s^2, divided by the squared sum of weights, plus the weighted variance of the members about the combined estimate (D^2). The half-width uses the t distribution with one degree of freedom fewer than the number of members. This resembles weighting with an allowance for disagreement between models [22] but is a heuristic, not a derived sampling variance.

**AS-ensemble** combines UBCMA, PET-PEESE [6] and trim-and-fill. **AS-calibrated** adds 2D to its half-width. **AS-gated** blends the REML result (weight 1 - g) with AS-calibrated (weight g), where g = t^2/(t^2 + 4) and t is the funnel-asymmetry statistic [5]. Estimates and half-widths are blended with the same weights. **AS-auto**, the version the method's description recommends, uses AS-calibrated when the DL [23] between-study standard deviation is below 0.2 and AS-gated otherwise. The constants 2, 4 and 0.2 were chosen on development simulations. When UBCMA fails, two members remain and the t multiplier rises from 4.30 to 12.7. Two other variants are defined in the supplement.

**UBCMA**, also the author's method, is a penalised likelihood model. A study's estimate follows a two-component normal mixture centred on the mean effect plus a shift for each of its risk-of-bias ratings, with between-study standard deviations tau1 and tau2 (tau2 larger). Its probability of being observed is a logistic function of its significance (a smooth step at z = 1.96), its standardised precision, the direction of its result (tanh(z/1.5)) and its ratings; the likelihood is divided by the expected value of this probability, computed by Gauss-Hermite quadrature. Normal penalties are placed on the mean (standard deviation 2.5), the rating shifts (0.75), the selection intercept and slopes (1), the rating terms in selection (0.75), tau1 (0.5), tau2 (1) and the weight of the first component (mean 0.8, standard deviation 0.2). The estimate maximises the penalised likelihood (five restarts, at most 60 iterations) and the interval is its 95% profile interval.

**What UBCMA was told.** The simulated studies carry three risk-of-bias indicators that shift their effects, and UBCMA, alone among the methods compared, receives them without error. No analyst has such ratings. After review we therefore repeated AS-auto with all ratings set to zero (all data sets) and with each rating wrong with probability 0.2 (first 100 repeats of each setting).

### Comparators

On all data sets: DL and REML [24] with HKSJ intervals [25,26] (scale factor not below 1), trim-and-fill with a fixed-effect centre and interval, PET-PEESE, Henmi-Copas, UBCMA, and our own code for a one-step selection model [8], p-curve [12] and a conditional likelihood estimator of the p-uniform* type [11]. PET-PEESE was weighted regression with inverse-variance weights and an estimated residual dispersion; the PEESE estimate was taken when the PET intercept differed from zero at two-sided P of 0.05 or less. Trim-and-fill, PET-PEESE, Henmi-Copas and the step model were checked against metafor [27] or ordinary R regression on 300 data sets; the p-uniform*-type estimator did not agree closely with the related model checked. After review we added published software on the first 100 repeats of each setting: the step selection model in metafor (selmodel, cut at one-sided P = 0.025), p-uniform* in the puniform package (maximum likelihood) [11], and trim-and-fill on a REML random-effects fit (metafor). The Copas-Shi selection model [7], as implemented in metasens with default settings [28], was run on the first 25 repeats. Robust Bayesian meta-analysis [13] was not run.

### The two yardsticks

**Widening.** The REML estimate was kept and its half-width multiplied (i) by one factor per setting so that the mean width equals that of AS-auto, (ii) to equal AS-auto's width in each data set, or (iii) by one factor over all settings. These factors come from the evaluation data, so they are benchmarks, not procedures.

**Shrinking and widening.** The REML estimate was multiplied by c = 0.924 and its half-width by f = 1.509. Both were taken only from the development simulations: c is the mean AS-auto estimate divided by the mean REML estimate and f the corresponding ratio of mean widths, with equal weight per setting. This comparator could be applied to any meta-analysis. We also examined a constant subtraction instead of a factor, a least-squares factor, and no widening. To test other methods we used one factor per method, chosen so that shrunk REML has the same average estimate as the method, with widths matched in each setting; this uses the evaluation data. Where the development simulations included the method, we repeated the test with factors fixed there. These comparisons were added after an independent review by an AI system; the rules for the constants were written down before they were computed, but after the reviewer's results on a subset had been seen.

### Data-generating mechanisms

Continuous outcomes had study standard errors uniform on 0.05 to 0.25 and normally distributed true effects with mean mu and standard deviation tau. Binary outcomes had two arms of 20 to 199 participants, control risk uniform on 0.1 to 0.5 and log odds ratios with 0.5 added to every cell. Three binary risk-of-bias indicators (probabilities 0.35, 0.28, 0.22) each added 0.10, 0.08 or 0.06 to a study's effect in settings with quality bias, and nothing otherwise. Selection was none; step (publication probability 1, 0.35 or 0.10 for one-sided P below 0.025, 0.025 to 0.05, or above); or a latent-variable rule called Copas here, in which a study is published if -0.2 + 0.12/SE + d > 0, with d equal to 0.9 times the hyperbolic tangent of the standardised residual plus independent normal noise with variance 0.19. The last is a heuristic, not the Copas-Shi likelihood. All bias was in one direction, upwards, which the one-sided methods are told.

The held-out settings used values not in development: continuous outcomes with mu 0 or 0.3, tau 0.05, 0.2 or 0.4 and 8 or 25 studies; binary outcomes with mu 0 or 0.5, tau 0.2 and 8 or 25 studies; each with three selection mechanisms, with and without quality bias (96 settings). In the main (amended) generator the number of studies is the number published: candidates are drawn until that many pass selection. In the original generator, also run, selection was often not applied to small data sets. The amended generator, the widening benchmarks, the number of repeats and the wording rules were written in a dated file before the 1000-repeat run, after a run of 11 repeats had been seen; the file has no external time stamp. The development simulations (144 settings) used the original generator. Seeds were numpy default_rng([20261209, setting, repeat]) for the main generator and 20261208 + 100000 x setting + repeat for the original generator and the settings without selection (settings and repeats numbered from 0).

### Performance measures and computing

Measures were mean bias, RMSE, coverage of 95% intervals, mean width and the interval score (width plus 40 times the distance by which the interval misses the truth; lower is better) [29], with equal weight per setting. RMSE is the square root of the mean over settings of the mean squared error. 1000 repeats give an MCSE of coverage of at most 1.6 percentage points in one setting and about 0.1 over all settings. Differences are paired on data sets where both methods gave a result. A difference was called material if above 1.96 MCSE and at least 2 points of coverage, or 0.005 in RMSE or interval score. Failed fits were excluded method by method.

Likelihoods were compiled for speed without changing optimisers or tolerances; UBCMA's loose optimiser tolerance means that its estimates differ slightly between implementations. Python 3.13.13 (numpy 2.4.6, scipy 1.17.1, pandas 2.3.3) and R 4.6.0 (metafor 5.0.1, puniform 0.2.8, metasens) were used. Refits with other ratings regenerated each data set from its recorded seed and reproduced the saved result before changing the ratings. An AI system (Claude, Anthropic) was used to check and correct code and to run analyses, and it reviewed an earlier version; the comparisons added after that review are identified above.

## Results

Correcting two programming errors in the author's earlier code (trim-and-fill and PET-PEESE, both members) greatly weakened the development results (Supplementary Table S1). All results below use the corrected code.

### Overall

AS-auto had less error than REML (RMSE difference -0.014, MCSE 0.0002) and higher coverage, with intervals 1.7 times as wide (Table 1, Figure 1).

**Table 1.** Held-out performance, 96 settings with 1000 repeats each, main generator. The last two rows are the yardsticks.

| Estimator | Usable % | Bias (MCSE) | RMSE (MCSE) | Coverage % (MCSE) | Width | Interval score (MCSE) |
|---|---|---|---|---|---|---|
| REML + HKSJ | 100.0 | 0.133 (0.0003) | 0.193 (0.0003) | 59.6 (0.11) | 0.354 | 1.93 (0.006) |
| DL + HKSJ | 100.0 | 0.133 (0.0003) | 0.193 (0.0003) | 60.1 (0.11) | 0.361 | 1.91 (0.006) |
| Henmi-Copas | 100.0 | 0.121 (0.0003) | 0.190 (0.0003) | 63.2 (0.12) | 0.390 | 1.80 (0.006) |
| Trim and fill (fixed effect) | 100.0 | 0.081 (0.0004) | 0.185 (0.0004) | 37.7 (0.13) | 0.170 | 3.13 (0.010) |
| PET-PEESE | 100.0 | 0.036 (0.0009) | 0.311 (0.0012) | 81.9 (0.12) | 0.959 | 1.79 (0.007) |
| UBCMA, true ratings | 91.7 | 0.098 (0.0006) | 0.218 (0.0006) | 72.1 (0.14) | 0.458 | 1.85 (0.010) |
| UBCMA, no ratings | 97.8 | 0.132 (0.0005) | 0.232 (0.0014) | 62.8 (0.13) | 0.419 | 2.33 (0.016) |
| AS-ensemble | 100.0 | 0.080 (0.0004) | 0.187 (0.0004) | 78.9 (0.11) | 0.557 | 1.45 (0.007) |
| AS-calibrated | 100.0 | 0.080 (0.0004) | 0.187 (0.0004) | 85.5 (0.10) | 0.702 | 1.30 (0.006) |
| AS-gated | 100.0 | 0.113 (0.0003) | 0.184 (0.0003) | 72.3 (0.12) | 0.453 | 1.48 (0.006) |
| AS-solo | 100.0 | 0.076 (0.0007) | 0.262 (0.0012) | 81.9 (0.12) | 1.006 | 1.75 (0.007) |
| AS-auto, true ratings | 100.0 | 0.100 (0.0003) | 0.179 (0.0003) | 83.9 (0.09) | 0.604 | 1.25 (0.005) |
| AS-auto, no ratings | 100.0 | 0.105 (0.0003) | 0.181 (0.0003) | 78.7 (0.10) | 0.496 | 1.31 (0.005) |
| REML, widened to AS-auto width | 100.0 | 0.133 (0.0003) | 0.193 (0.0003) | 84.4 (0.08) | 0.604 | 1.25 (0.004) |
| REML, shrunk and widened | 100.0 | 0.110 (0.0003) | 0.170 (0.0003) | 83.4 (0.09) | 0.535 | 1.01 (0.003) |

![Dot plots of root mean squared error and coverage for the estimators in Table 1. The shrunk and widened random-effects estimate has the smallest error and coverage close to that of AdaptShrink-auto.](figures/review_figure1.png)

**Figure 1.** RMSE and coverage, main generator. The vertical lines mark AS-auto with true ratings.

### Widening

Whether AS-auto's coverage is more than width depends slightly on how REML is widened (Table 2). Matched in each setting, the widened REML interval covered as well as AS-auto with the same interval score; this was the comparison fixed in advance. With the same width in each data set, AS-auto's estimate added 2.9 points. With one factor for all settings, AS-auto covered 2.1 points more but had a worse interval score. Under the rule fixed in advance, AS-auto gets no credit for coverage beyond widening.

**Table 2.** AS-auto minus widened REML (all data sets, both generators). Negative interval score differences favour AS-auto.

| REML interval widened to | Coverage difference, points (main) | Interval score difference (main) | Coverage difference, points (original) | Interval score difference (original) |
|---|---|---|---|---|
| Same mean width in each scenario | -0.5 | +0.000 | -0.5 | -0.014 |
| Same width in each data set | +2.9 | -0.117 | +1.8 | -0.061 |
| One widening factor for all scenarios | +2.1 | +0.111 | -0.6 | +0.124 |

### Shrinking and widening

REML multiplied by 0.92 and widened had lower RMSE than AS-auto (0.170 against 0.179), about the same coverage (83.4% against 83.9%), narrower intervals (0.535 against 0.604) and a better interval score (1.01 against 1.25) (Table 3). The RMSE result held for a constant subtraction, for the original generator, and for factors from 0.60 to 0.94 (supplement; the range uses the evaluation data). AS-auto had the lower RMSE in 22 of 96 settings.

**Table 3.** AS-auto against shifted or shrunk REML, main generator. All constants were fixed on the development simulations. Positive RMSE and interval score differences favour the REML comparator.

| REML estimate | RMSE | Coverage % | Interval score | AS-auto minus this: RMSE (MCSE) | Coverage, points (MCSE) | Interval score |
|---|---|---|---|---|---|---|
| (AS-auto, true ratings) | 0.179 | 83.9 | 1.25 | - | - | - |
| Multiplied by 0.92, widened (primary) | 0.170 | 83.4 | 1.01 | +0.009 (0.0002) | +0.6 (0.11) | +0.24 |
| Multiplied by 0.92, not widened | 0.170 | 67.0 | 1.48 | +0.009 (0.0002) | +16.9 (0.11) | -0.23 |
| Minus 0.033, widened | 0.172 | 83.8 | 1.01 | +0.007 (0.0002) | +0.1 (0.11) | +0.24 |
| Multiplied by 0.66 (least squares), widened | 0.118 | 91.7 | 0.67 | +0.061 (0.0003) | -7.8 (0.11) | +0.59 |
| Minus 0.162 (development bias), widened | 0.142 | 84.1 | 0.86 | +0.037 (0.0003) | -0.2 (0.12) | +0.40 |

### Risk-of-bias ratings

With no ratings, AS-auto's coverage fell from 83.9% to 78.7% (from 80.2% to 72.3% where quality bias was present), its mean width fell from 0.604 to 0.496, and its RMSE rose slightly, to 0.181. A REML interval of the same width covered 78.2%. Against the shrunk and widened REML result, AS-auto without ratings had +0.010 RMSE, -4.6 points of coverage and +0.296 interval score. Ratings that were wrong one time in five gave coverage and RMSE between those with true and no ratings, but wider intervals than true ratings (mean width 0.630 against 0.601) (Table 4).

**Table 4.** Effect of the ratings given to UBCMA, first 100 repeats of each setting.

| Estimator | Usable % | Bias (MCSE) | RMSE (MCSE) | Coverage % (MCSE) | Width | Interval score (MCSE) |
|---|---|---|---|---|---|---|
| AS-auto, true ratings | 100.0 | 0.099 (0.0011) | 0.178 (0.0011) | 84.3 (0.29) | 0.601 | 1.25 (0.015) |
| AS-auto, ratings 20% wrong | 100.0 | 0.100 (0.0011) | 0.179 (0.0011) | 84.2 (0.29) | 0.630 | 1.27 (0.015) |
| AS-auto, no ratings | 100.0 | 0.104 (0.0011) | 0.181 (0.0011) | 79.0 (0.33) | 0.497 | 1.31 (0.016) |
| UBCMA, true ratings | 91.7 | 0.097 (0.0018) | 0.215 (0.0018) | 72.6 (0.43) | 0.457 | 1.84 (0.031) |
| UBCMA, ratings 20% wrong | 90.2 | 0.109 (0.0020) | 0.235 (0.0021) | 72.6 (0.44) | 0.509 | 2.00 (0.034) |
| UBCMA, no ratings | 97.8 | 0.134 (0.0017) | 0.232 (0.0045) | 63.2 (0.41) | 0.421 | 2.35 (0.052) |

### The same test for other methods

Every method had a larger RMSE than REML shrunk to the same average estimate (Table 5). This includes published software for selection models, p-uniform* and Copas-Shi on the subsets. Factors fixed on the development simulations gave the same direction of result wherever they could be applied (Supplementary Table S5). The test is one-sided in an important sense: it shows that these methods did not use information about bias efficiently enough to beat a suitably chosen constant, not that a particular constant is known in practice.

**Table 5.** Each method (M) against REML shrunk by one factor to the same average estimate and widened to the same width in each setting, main generator. Positive differences favour shrunk REML. The factors use the evaluation data.

| Method (M) | Data sets | Shrinkage factor | RMSE, M | RMSE, shrunk REML | Difference (MCSE) | Coverage %, M | Coverage %, shrunk REML | Interval score, M | Interval score, shrunk REML |
|---|---|---|---|---|---|---|---|---|---|
| AS-auto, true ratings | 96,000 | 0.89 | 0.179 | 0.162 | +0.017 (0.0002) | 83.9 | 88.9 | 1.25 | 1.02 |
| AS-auto, no ratings | 96,000 | 0.91 | 0.181 | 0.166 | +0.014 (0.0002) | 78.7 | 83.9 | 1.31 | 1.13 |
| AS-ensemble | 96,000 | 0.83 | 0.187 | 0.145 | +0.042 (0.0004) | 78.9 | 91.1 | 1.45 | 0.84 |
| AS-calibrated | 96,000 | 0.83 | 0.187 | 0.145 | +0.042 (0.0004) | 85.5 | 94.9 | 1.30 | 0.86 |
| UBCMA, true ratings | 88,024 | 0.88 | 0.218 | 0.160 | +0.058 (0.0006) | 72.1 | 83.4 | 1.85 | 1.04 |
| UBCMA, no ratings | 93,856 | 1.00 | 0.232 | 0.192 | +0.040 (0.0015) | 62.8 | 66.9 | 2.33 | 1.75 |
| Trim and fill (fixed effect) | 96,000 | 0.83 | 0.185 | 0.146 | +0.038 (0.0004) | 37.7 | 46.4 | 3.13 | 2.17 |
| PET-PEESE | 96,000 | 0.68 | 0.311 | 0.120 | +0.192 (0.0017) | 81.9 | 94.2 | 1.79 | 1.05 |
| Henmi-Copas | 96,000 | 0.96 | 0.190 | 0.181 | +0.009 (0.0002) | 63.2 | 66.3 | 1.80 | 1.58 |
| Step selection model (metafor) | 9,259 | 0.83 | 0.258 | 0.145 | +0.114 (0.0469) | 77.6 | 88.3 | 1.26 | 0.88 |
| p-uniform* (puniform) | 9,061 | 0.85 | 0.184 | 0.149 | +0.035 (0.0017) | 81.7 | 91.5 | 1.14 | 0.82 |
| Trim and fill (REML, metafor) | 9,595 | 0.94 | 0.184 | 0.174 | +0.010 (0.0006) | 58.5 | 60.2 | 1.92 | 1.74 |
| Copas-Shi (metasens) | 2,347 | 0.97 | 0.189 | 0.182 | +0.008 (0.0011) | 53.6 | 55.4 | 2.19 | 2.01 |
| AS-auto, ratings 20% wrong | 9,600 | 0.89 | 0.179 | 0.161 | +0.018 (0.0008) | 84.2 | 89.5 | 1.27 | 1.02 |

### By condition

AS-auto's RMSE was below that of the shrunk REML estimate only at tau 0.05 (0.078 against 0.080) (Table 6). Its coverage was higher in some conditions, most clearly at a true effect of 0.5 (96.6% against 85.6%) and for binary outcomes (91.2% against 82.7%), and lower in others, notably at tau 0.4 (67.3% against 79.9%). These subgroup comparisons were not planned. With neither selection nor quality bias, AS-auto was worse than REML (RMSE 0.111 against 0.092).

**Table 6.** RMSE and coverage by condition, main generator.

| Condition | RMSE: REML | RMSE: shrunk REML | RMSE: AS-auto | RMSE: AS-auto, no ratings | Coverage %: REML | Coverage %: shrunk REML | Coverage %: AS-auto | Coverage %: AS-auto, no ratings |
|---|---|---|---|---|---|---|---|---|
| Quality bias: absent | 0.169 | 0.150 | 0.161 | 0.161 | 70.6 | 89.9 | 87.7 | 85.2 |
| Quality bias: present | 0.214 | 0.189 | 0.195 | 0.199 | 48.7 | 76.9 | 80.2 | 72.3 |
| Selection: none | 0.106 | 0.096 | 0.118 | 0.117 | 88.5 | 98.6 | 96.0 | 93.8 |
| Selection: step | 0.264 | 0.235 | 0.239 | 0.242 | 31.6 | 63.2 | 65.8 | 57.1 |
| Selection: Copas | 0.175 | 0.151 | 0.158 | 0.161 | 58.7 | 88.3 | 89.9 | 85.3 |
| True mean effect: 0.0 | 0.211 | 0.195 | 0.199 | 0.201 | 58.3 | 77.9 | 79.8 | 74.1 |
| True mean effect: 0.3 | 0.153 | 0.127 | 0.143 | 0.143 | 63.5 | 90.0 | 85.1 | 80.2 |
| True mean effect: 0.5 | 0.225 | 0.180 | 0.190 | 0.196 | 53.4 | 85.6 | 96.6 | 92.9 |
| tau: 0.05 | 0.093 | 0.080 | 0.078 | 0.083 | 63.9 | 87.5 | 95.7 | 86.8 |
| tau: 0.2 | 0.201 | 0.175 | 0.182 | 0.185 | 57.6 | 83.0 | 86.4 | 81.7 |
| tau: 0.4 | 0.245 | 0.220 | 0.236 | 0.236 | 59.4 | 79.9 | 67.3 | 64.8 |
| Studies: 8 | 0.203 | 0.180 | 0.194 | 0.195 | 74.2 | 93.4 | 90.0 | 85.2 |
| Studies: 25 | 0.182 | 0.160 | 0.163 | 0.165 | 45.1 | 73.4 | 77.8 | 72.3 |
| Outcome: continuous | 0.174 | 0.155 | 0.164 | 0.165 | 61.1 | 83.6 | 81.5 | 75.8 |
| Outcome: log odds ratio | 0.241 | 0.211 | 0.218 | 0.222 | 55.2 | 82.7 | 91.2 | 87.6 |

### Comparators that failed

Our p-uniform*-type estimator had an RMSE of 12.96, although its median absolute error was 0.106: 276 estimates were wrong by more than 5 (largest 653). Our step selection model had 188 such estimates. Among data sets with errors above 1, 63.2% (p-uniform* type) and 76.8% (step model) had at most one non-significant study, against 12.8% of a random sample. Most of the others had at most one significant study. With one of the two kinds of study almost absent, the data carry little information about selection, the likelihood is nearly flat, and an unrestricted optimiser can run far from the data. These two estimators are therefore left out of Table 1, as is a variant of AdaptShrink built on them; their results are in the supplement and should not be read as results for the published methods. On the same data sets the puniform package had RMSE 0.184 and the metafor selection model 0.258, the latter still with some extreme estimates. p-curve gave no estimate in 19.4% of data sets, having few or no usable significant studies, and it assumes no heterogeneity. Its RMSE where it did give one was 0.318, and it is also left out of Tables 1 and 5. Trim-and-fill's low coverage in Table 1 partly reflects its fixed-effect interval: the REML version covered 58.5% against 37.4%.

On the same 9,061 data sets, p-uniform* (puniform) had a better interval score than AS-auto (1.14 against 1.25) with a slightly larger RMSE.

As a single worked example, Supplementary Table S10 applies several of the methods to the smaller trials of intravenous magnesium after myocardial infarction [30], for comparison with two large trials [31,32]; it is not a test of accuracy.

## Discussion

AS-auto looked better than conventional random-effects meta-analysis: less error and much higher coverage. Neither advantage is clear once the yardsticks are applied. Its average coverage can be matched by widening alone, although at the same width in each data set its estimate added 2.9 points of coverage (Table 2), and its smaller error is less than a fixed shrinkage of the conventional estimate gives. Over all settings we found no material respect, as defined above, in which AS-auto did better than REML shrunk and widened by two numbers chosen on other simulations.

This does not make shrinkage a correction for publication bias. It helps here because any bias pushed estimates upwards and the true effects were between 0 and 0.5. With negative bias, or with large true effects, the same factor would do harm, and an analyst does not know which case applies. The point is narrower: a simulation in which a constant beats a method has not shown that the method learns from the data how much to correct. We suggest that evaluations of bias adjustments report a width-matched and a shrinkage-matched conventional estimate alongside the usual comparators. A limited PubMed search found comparisons of adjustment methods [16,18] and model averaging across them [13] but no study requiring these two comparisons; this was not a systematic search and we do not claim priority.

The second lesson concerns information. AS-auto's coverage depended substantially on risk-of-bias ratings that were exactly right, which its comparators did not receive. The third concerns software: two of our own implementations produced extreme estimates that dominated their mean squared error, and two errors in familiar estimators had earlier made the combined method look much better than it was.

For practice, AdaptShrink should not be used as a default estimator. These simulations give no reason to prefer it, as a sensitivity analysis, to established methods run with tested software.

### Limitations

The author designed AdaptShrink and UBCMA, so this is not a neutral comparison, and no independent group has repeated it. The shrinkage yardstick, the analyses of ratings and the published-software comparators are post hoc. The constants of AdaptShrink and of the yardsticks come from simulations related to the evaluation. One generator family, two effect measures and one direction of bias were studied; true effects did not exceed 0.5 in the evaluation. The interval formulae are heuristic. Published software was run on subsets, with near-default settings and without the case-by-case checking an analyst would do. Robust Bayesian meta-analysis, a close relative of AdaptShrink, and limit meta-analysis were not included. Failed fits were excluded, so methods with failures were assessed on somewhat different data (common-set results are in the supplement). The dated design files have no external time stamp.

### Conclusions

In these simulations AdaptShrink did not do better than shrinking and widening the conventional estimate, and neither did the established methods tested in their RMSE against a matched shrinkage. Claims that an adjustment for publication bias improves on conventional meta-analysis should be tested against both yardsticks.

## Statements

**Reporting guideline:** ADEMP [21]; checklist supplied. PRISMA and CONSORT do not apply.

**Related publication:** UBCMA has been described before by the author [OWNER TO CONFIRM: citation, DOI and whether that article has been or needs to be corrected].

**Author contributions (CRediT):** Mahmood Ahmad: Conceptualization, Methodology, Software, Formal analysis, Writing - original draft, Writing - review and editing. [OWNER TO CONFIRM]

**Funding:** [OWNER TO CONFIRM]

**Competing interests:** The author is an editor of the journal to which this article is submitted and developed AdaptShrink and UBCMA. The author must have no role in its handling, peer review or editorial decision. [OWNER TO CONFIRM: exact editorial role and name of the independent handling editor]

**Ethics approval:** Not required: computer-generated data and published aggregate trial results only. [OWNER TO CONFIRM]

**Data and code availability:** Code, per-repeat results and the scripts that produce every table are supplied with the submission. The magnesium trial data used in the supplement come from the R package metadat and are exported by a supplied script. [OWNER TO CONFIRM: repository, DOI and licence]

**Use of artificial intelligence:** An AI system (Claude, Anthropic) was used to check and correct code, run analyses, review an earlier version and draft and revise the manuscript. [OWNER TO CONFIRM: that the author has reviewed the results and text and takes responsibility for them]

## References

1. Turner EH, Matthews AM, Linardatos E, Tell RA, Rosenthal R. Selective Publication of Antidepressant Trials and Its Influence on Apparent Efficacy. New England Journal of Medicine. 2008;358(3):252-260. doi:10.1056/nejmsa065779. PMID: 18199864.
2. Rising K, Bacchetti P, Bero L. Reporting Bias in Drug Trials Submitted to the Food and Drug Administration: Review of Publication and Presentation. PLoS Medicine. 2008;5(11):e217. doi:10.1371/journal.pmed.0050217. PMID: 19067477.
3. Duval S, Tweedie R. Trim and Fill: A Simple Funnel-Plot-Based Method of Testing and Adjusting for Publication Bias in Meta-Analysis. Biometrics. 2000;56(2):455-463. doi:10.1111/j.0006-341x.2000.00455.x. PMID: 10877304.
4. Duval S, Tweedie R. A Nonparametric "Trim and Fill" Method of Accounting for Publication Bias in Meta-Analysis. Journal of the American Statistical Association. 2000;95(449):89-98. doi:10.1080/01621459.2000.10473905.
5. Egger M, Davey Smith G, Schneider M, Minder C. Bias in meta-analysis detected by a simple, graphical test. BMJ. 1997;315(7109):629-634. doi:10.1136/bmj.315.7109.629. PMID: 9310563.
6. Stanley TD, Doucouliagos H. Meta-regression approximations to reduce publication selection bias. Research Synthesis Methods. 2014;5(1):60-78. doi:10.1002/jrsm.1095. PMID: 26054026.
7. Copas J, Shi JQ. Meta-analysis, funnel plots and sensitivity analysis. Biostatistics. 2000;1(3):247-262. doi:10.1093/biostatistics/1.3.247. PMID: 12933507.
8. Vevea JL, Hedges LV. A General Linear Model for Estimating Effect Size in the Presence of Publication Bias. Psychometrika. 1995;60(3):419-435. doi:10.1007/bf02294384.
9. Henmi M, Copas JB. Confidence intervals for random effects meta-analysis and robustness to publication bias. Statistics in Medicine. 2010;29(29):2969-2983. doi:10.1002/sim.4029. PMID: 20963748.
10. van Assen MALM, van Aert RCM, Wicherts JM. Meta-analysis using effect size distributions of only statistically significant studies. Psychological Methods. 2015;20(3):293-309. doi:10.1037/met0000025. PMID: 25401773.
11. van Aert RCM, van Assen MALM. Correcting for publication bias in a meta-analysis with the p-uniform* method. Psychonomic Bulletin & Review. 2026;33(3):102. doi:10.3758/s13423-025-02812-4. PMID: 41760983.
12. Simonsohn U, Nelson LD, Simmons JP. p-Curve and Effect Size: Correcting for Publication Bias Using Only Significant Results. Perspectives on Psychological Science. 2014;9(6):666-681. doi:10.1177/1745691614553988. PMID: 26186117.
13. Bartoš F, Maier M, Wagenmakers EJ, Doucouliagos H, Stanley TD. Robust Bayesian meta-analysis: Model-averaging across complementary publication bias adjustment methods. Research Synthesis Methods. 2023;14(1):99-116. doi:10.1002/jrsm.1594. PMID: 35869696.
14. Huang A, Komukai S, Friede T, Hattori S. Using clinical trial registries to inform Copas selection model for publication bias in meta-analysis. Research Synthesis Methods. 2021;12(5):658-673. doi:10.1002/jrsm.1506. PMID: 34169657.
15. Huang A, Morikawa K, Friede T, Hattori S. Adjusting for publication bias in meta-analysis via inverse probability weighting using clinical trial registries. Biometrics. 2023;79(3):2089-2102. doi:10.1111/biom.13822. PMID: 36602873.
16. McShane BB, Böckenholt U, Hansen KT. Adjusting for Publication Bias in Meta-Analysis. Perspectives on Psychological Science. 2016;11(5):730-749. doi:10.1177/1745691616662243. PMID: 27694467.
17. Carter EC, Schönbrodt FD, Gervais WM, Hilgard J. Correcting for Bias in Psychology: A Comparison of Meta-Analytic Methods. Advances in Methods and Practices in Psychological Science. 2019;2(2):115-144. doi:10.1177/2515245919847196.
18. Hong S, Reed WR. Using Monte Carlo experiments to select meta-analytic estimators. Research Synthesis Methods. 2021;12(2):192-215. doi:10.1002/jrsm.1467. PMID: 33150663.
19. Rücker G, Schwarzer G, Carpenter JR, Binder H, Schumacher M. Treatment-effect estimates adjusted for small-study effects via a limit meta-analysis. Biostatistics. 2011;12(1):122-142. doi:10.1093/biostatistics/kxq046. PMID: 20656692.
20. Kvarven A, Strømland E, Johannesson M. Comparing meta-analyses and preregistered multiple-laboratory replication projects. Nature Human Behaviour. 2020;4(4):423-434 (correction: 2020;4(6):659-663). doi:10.1038/s41562-019-0787-z. PMID: 31873200.
21. Morris TP, White IR, Crowther MJ. Using simulation studies to evaluate statistical methods. Statistics in Medicine. 2019;38(11):2074-2102. doi:10.1002/sim.8086. PMID: 30652356.
22. Buckland ST, Burnham KP, Augustin NH. Model Selection: An Integral Part of Inference. Biometrics. 1997;53(2):603. doi:10.2307/2533961.
23. DerSimonian R, Laird N. Meta-analysis in clinical trials. Controlled Clinical Trials. 1986;7(3):177-188. doi:10.1016/0197-2456(86)90046-2. PMID: 3802833.
24. Viechtbauer W. Bias and Efficiency of Meta-Analytic Variance Estimators in the Random-Effects Model. Journal of Educational and Behavioral Statistics. 2005;30(3):261-293. doi:10.3102/10769986030003261.
25. Hartung J, Knapp G. A refined method for the meta-analysis of controlled clinical trials with binary outcome. Statistics in Medicine. 2001;20(24):3875-3889. doi:10.1002/sim.1009. PMID: 11782040.
26. IntHout J, Ioannidis JP, Borm GF. The Hartung-Knapp-Sidik-Jonkman method for random effects meta-analysis is straightforward and considerably outperforms the standard DerSimonian-Laird method. BMC Medical Research Methodology. 2014;14(1):25. doi:10.1186/1471-2288-14-25. PMID: 24548571.
27. Viechtbauer W. Conducting Meta-Analyses in R with the metafor Package. Journal of Statistical Software. 2010;36(3). doi:10.18637/jss.v036.i03.
28. Schwarzer G, Carpenter J, Rücker G. Empirical evaluation suggests Copas selection model preferable to trim-and-fill method for selection bias in meta-analysis. Journal of Clinical Epidemiology. 2010;63(3):282-288. doi:10.1016/j.jclinepi.2009.05.008. PMID: 19836925.
29. Gneiting T, Raftery AE. Strictly Proper Scoring Rules, Prediction, and Estimation. Journal of the American Statistical Association. 2007;102(477):359-378. doi:10.1198/016214506000001437.
30. Li J, Zhang Q, Zhang M, Egger M. Intravenous magnesium for acute myocardial infarction. Cochrane Database of Systematic Reviews. 2007;2007(2):CD002755. doi:10.1002/14651858.cd002755.pub2. PMID: 17443517.
31. ISIS-4 (Fourth International Study of Infarct Survival) Collaborative Group. ISIS-4: A randomised factorial trial assessing early oral captopril, oral mononitrate, and intravenous magnesium sulphate in 58 050 patients with suspected acute myocardial infarction. The Lancet. 1995;345(8951):669-685. doi:10.1016/s0140-6736(95)90865-x. PMID: 7661937.
32. Magnesium in Coronaries (MAGIC) Trial Investigators. Early administration of intravenous magnesium to high-risk patients with acute myocardial infarction in the Magnesium in Coronaries (MAGIC) Trial: a randomised controlled trial. The Lancet. 2002;360(9341):1189-1196. doi:10.1016/s0140-6736(02)11278-5. PMID: 12401244.
