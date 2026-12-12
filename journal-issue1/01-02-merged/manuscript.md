# Is a publication-bias adjustment more than a wider interval or a uniform shrinkage? Two simulation studies

Mahmood Ahmad

Royal Free Hospital, London, United Kingdom; Tahir Heart Institute, Rabwah, Pakistan [OWNER TO CONFIRM: affiliations]

ORCID: [OWNER TO CONFIRM: ORCID iD; the author's files hold two different iDs]

Correspondence: [OWNER TO CONFIRM: corresponding author and e-mail]

## Abstract

**Background:** An adjustment for publication bias can look successful merely because it widens a confidence interval or moves every estimate towards no effect. We compared two adjustments with these simpler operations.

**Methods:** Study 1 evaluated AdaptShrink-auto, a weighted average of bias-adjusted estimators, in 96 simulated scenarios of 1000 replicates, against 14 estimators and random-effects (REML) intervals widened to the same average width. The Copas-Shi selection model was added on 2400 of the data sets. Study 2 evaluated a network meta-analysis adjustment that shrinks each drug class according to how often its trials post results on ClinicalTrials.gov, scaled by the gap in treatment effect between trials with and without a linked publication. It was compared with equal shrinkage of all classes, on a 26-study diabetes network in 18 scenarios of 2000 replicates, with and without selective publication. Neither study was registered, and several comparisons were added after earlier results were known.

**Results:** AdaptShrink-auto had a lower root mean squared error (RMSE) than REML (0.179 v 0.193) and higher 95% interval coverage (83.9% v 59.6%). A REML interval of the same average width covered 84.4%, with the same interval score. On the same data sets, Copas-Shi at default settings covered 53.6% and AdaptShrink-auto 84.7%. The registry gap was 0.158 counting every posted analysis and 0.044 counting each trial once. Class-specific shrinkage differed from equal shrinkage by at most 0.002 HbA1c percentage points in RMSE. Against no adjustment, either kind of shrinkage lowered RMSE materially in 10 of 12 scenarios with selection, but also in 4 of 6 without it.

**Conclusions:** AdaptShrink-auto's gain in coverage was what widening gives, although it kept a small gain in RMSE. Registry class weights added nothing material to uniform shrinkage. Neither method should be used to adjust clinical estimates. Evaluations of bias adjustments should include a comparator that matches the size of the change without its information.

**Keywords:** Meta-Analysis as Topic; Network Meta-Analysis; Publication Bias; Computer Simulation; Registries; Selection Bias

## 1. Introduction

Selective publication can exaggerate treatment benefit, as comparisons of regulatory submissions with journal reports have shown [1,2]. Methods that try to adjust a meta-analysis for it include trim-and-fill [3,4], regression on the standard error [5,6], selection models [7,8], an interval designed to be less sensitive to selection [9], methods based on P values [10,11,12], and Bayesian model averaging [13]. Comparisons have found that no method performs best in all conditions, and that several perform poorly when true effects vary between studies [14,15,16]. In network meta-analysis, approaches include regression on study precision [17], Copas-type selection models [18,19], other adjustment models [20] and structured risk-of-bias assessment [21]. Trial registries have been used to inform selection models and publication weights in pairwise meta-analysis [22,23].

An adjustment changes an estimate, its interval, or both. Part of any improvement may come from the size of the change alone: a wider interval covers more often, and an estimate shrunk towards zero is often less variable. A comparator that makes a change of the same size without using the method's information separates the two. For intervals it is a conventional interval widened to the same width; for point estimates it is the same average shrinkage applied to every treatment.

We applied this test to two adjustments. Study 1 concerns AdaptShrink, which combines several corrections in a pairwise meta-analysis. Study 2 concerns a network meta-analysis adjustment sized from registry records. The two were developed separately; bringing them under one question was decided after both had been analysed.

## 2. Methods

Simulation methods are reported using the aims, data-generating mechanisms, estimands, methods and performance measures (ADEMP) structure [24]; a checklist is in the supplement.

### 2.1 What was fixed in advance

Neither study had a registered protocol. In Study 1, the constants of the method were tuned on development simulations (Supplementary Table S1). The final generator, the width-matched comparators, the number of replicates and the wording rules were written in a dated file before the 1000-replicate run, but after a run of 11 replicates had been seen. Study 2's registry analysis had no protocol, and its trial-level and estimated-size analyses were added after earlier results. The Copas-Shi comparison, the network selection simulation and the count of failed fits as failures were specified in a further file written before their results existed, after all other results were known. None of these files has an external time stamp.

### 2.2 Study 1: AdaptShrink

**Estimators.** Each member estimator j gives an estimate and a standard error s(j), taken as its interval half-width divided by 1.96. With m the median of the member estimates, weights are 1/(s(j)^2 + (estimate j - m)^2). The combined variance is the sum of squared weights times s(j)^2, divided by the squared sum of weights, plus the weighted variance of the members about the combined estimate (D^2). The half-width uses the t distribution with one degree of freedom fewer than the number of members. It resembles weighting with an allowance for disagreement between models [25] but is a heuristic, not a derived sampling variance. AS-ensemble combines UBCMA (below), PET-PEESE [6] and trim-and-fill. AS-calibrated adds 2D to its half-width. AS-gated blends REML (weight 1 - g) with AS-calibrated (weight g), where g = t^2/(t^2 + 4) and t is the funnel-asymmetry statistic [5]. AS-auto uses AS-calibrated when the DerSimonian-Laird [26] between-study standard deviation is below 0.2 and AS-gated otherwise. Two variants, AS-fast and AS-solo, are defined in the supplement. UBCMA is a likelihood model developed by the present author with a two-component heterogeneity distribution, a selection function and shifts for risk-of-bias indicators [OWNER TO CONFIRM: citation and DOI of the UBCMA article, and whether it needs correction]. When UBCMA fails, two members remain and the t multiplier rises from 4.30 to 12.7.

**Comparators.** DerSimonian-Laird and REML [27] with Hartung-Knapp-Sidik-Jonkman intervals [28,29] (scale factor not below 1), trim-and-fill, PET-PEESE, Henmi-Copas, a one-step selection model [8], p-curve [12], a conditional-likelihood estimator modelled on p-uniform* (not the published software) [11], and UBCMA. Three further intervals keep the REML estimate and change only its width: matched to AS-auto's mean width in each scenario (width-matched), set to AS-auto's width in each data set, and multiplied by one factor over all scenarios. The factors come from the simulation results, so they are benchmarks and not usable methods. Trim-and-fill, PET-PEESE, Henmi-Copas and the step model were checked against metafor [30] or ordinary R regression on 300 data sets.

**Data.** Continuous outcomes had study standard errors from 0.05 to 0.25 and normally distributed true effects. Binary outcomes had two arms of 20 to 199 participants, control risk from 0.1 to 0.5 and log odds ratios with 0.5 added to every cell. Where study-quality bias was present, three indicators each shifted a study's effect (by about 0.07 on average in total). Selection was none; step (publication probability 1, 0.35 or 0.10 for one-sided P below 0.025, 0.025 to 0.05, or above); or a latent-variable rule called Copas here, in which a study is published if -0.2 + 0.12/SE + d > 0, with d equal to 0.9 times the hyperbolic tangent of the standardised residual plus independent normal noise with variance 0.19. The last is a heuristic, not the Copas-Shi likelihood. In the primary (amended) generator, k is the number of published studies: candidates are drawn until k pass selection. The original generator, in which small data sets could escape selection, is reported in the supplement.

**Scenarios.** Parameter values were ones not used in development: continuous outcomes with mean effect 0 or 0.3, between-study standard deviation (tau) 0.05, 0.2 or 0.4, and k 8 or 25; binary outcomes with mean log odds ratio 0 or 0.5 and tau 0.2; each with three selection rules, with and without quality bias (96 scenarios, 1000 replicates each). The generator family was the same as in development, so this is a test on new settings, not an independent validation.

**Measures.** Bias, RMSE, coverage, width and the interval score (width plus 40 times the distance by which the interval misses the truth; lower is better) [31], with equal weight per scenario and Monte Carlo standard errors (MCSEs); differences involving width-matched intervals used a grouped jackknife. A difference was material if it exceeded 1.96 MCSE and was at least 2 points of coverage, or 0.005 in RMSE or interval score.

**Copas-Shi.** The model [7] as implemented in the R package metasens with default settings [32] was fitted to the first 25 replicates of each scenario (2400 data sets) and compared on the same data.

### 2.3 Study 2: registry-sized adjustment in a network

**Network.** Twenty-six studies of glucose-lowering drugs (dat.senn2013 in the R package metadat), ten treatments, outcome change in glycated haemoglobin (HbA1c, %) [33], analysed by the graph-theoretical random-effects method [34] in netmeta [35].

**Registry quantities.** From the Aggregate Analysis of ClinicalTrials.gov (AACT) [36], snapshot of 12 April 2026, trials of type 2 diabetes were assigned to a drug class by intervention name. For each class, λ was the share of registered trials with posted results. λ counts ongoing, withdrawn and exempt trials as not posting, so it is not a reporting rate [37,38]. Posted HbA1c mean differences were labelled published if the record listed a linked PubMed identifier and unlinked otherwise. A class's gap was the mean absolute difference in published records divided by that in unlinked records, minus 1. The pooled gap κ was the mean over classes with at least 8 records in each group, weighted by the smaller group, with negative gaps set to zero. It was computed counting every posted analysis and, post hoc, with one value per trial and class, with intervals from resampling whole trials.

**Adjustment.** Each placebo-relative estimate was multiplied by 1 - κ(1 - λ). Its comparator, equal shrinkage, multiplied every classed treatment by 1 - κ times the mean of (1 - λ). One treatment (benfluorex) had no class and was not adjusted.

**Selection simulation.** Arm means were simulated from each study's arm sizes and standard deviations. True effects were the fitted placebo-relative estimates multiplied by 1, 0.5 or 0.25, with tau 0 or 0.33 (the fitted value). Placebo-controlled studies were redrawn until published under no selection, the step rule or the Copas rule of Study 1, applied to the study's most favourable active-placebo contrast; all 26 studies were therefore always present, and active-controlled studies were always published. The adjustment used κ at both registry values. Measures were mean bias towards benefit and RMSE over nine treatments (2000 replicates per scenario). A difference in RMSE was material if above 1.96 MCSE and at least 0.005 percentage points.

**Supporting simulations.** Earlier experiments inflated true effects by a factor instead of removing studies, with the correction size either known or drawn from the registry bootstrap distribution; they are reported in the supplement.

### 2.4 Software

Python 3.13 with NumPy 2.4, SciPy 1.17 and pandas 2.3; R 4.6.0 with metafor 5.0, netmeta 3.5.0 and metasens 1.5.3. Seeds are recorded in the code.

## 3. Results

### 3.1 Study 1: the coverage gain was explained by width

AS-auto had the smallest overall RMSE of the estimators, 0.179 against 0.193 for REML (difference -0.014, MCSE 0.0002), and less bias than REML (0.100 v 0.133), though more than PET-PEESE (0.036) (Table 1, Figure 1). Its mean squared error was materially lower than that of REML in 55 of 96 scenarios and materially higher in 26. Its coverage was 83.9% against 59.6%, with intervals 1.7 times as wide. UBCMA failed in 8.3% of data sets; the mean width of AS-auto was then 0.98 instead of 0.57.

**Table 1.** Study 1, 96 scenarios of 1000 replicates, amended generator. Failed fits are excluded. The last three rows keep the REML estimate and change only the width. AS, AdaptShrink.

| Method | Usable fits % | Bias | RMSE | Coverage % | Mean width | Interval score |
|---|---|---|---|---|---|---|
| DL + HKSJ | 100.0 | 0.133 | 0.193 | 60.1 | 0.361 | 1.91 |
| REML + HKSJ | 100.0 | 0.133 | 0.193 | 59.6 | 0.354 | 1.93 |
| Trim and fill | 100.0 | 0.081 | 0.185 | 37.7 | 0.170 | 3.13 |
| PET-PEESE | 100.0 | 0.036 | 0.311 | 81.9 | 0.959 | 1.79 |
| Henmi-Copas | 100.0 | 0.121 | 0.190 | 63.2 | 0.390 | 1.80 |
| Step selection model | 96.9 | 0.065 | 0.505 | 77.5 | 0.571 | 1.26 |
| p-curve | 80.6 | 0.236 | 0.318 | 55.2 | 0.671 | 3.64 |
| p-uniform*-type | 82.5 | -0.390 | 12.960 | 80.4 | 1.413 | 22.07 |
| UBCMA | 91.7 | 0.098 | 0.218 | 72.1 | 0.458 | 1.85 |
| AS-solo | 100.0 | 0.076 | 0.262 | 81.9 | 1.006 | 1.75 |
| AS-ensemble | 100.0 | 0.080 | 0.187 | 78.9 | 0.557 | 1.45 |
| AS-fast | 100.0 | 0.070 | 0.336 | 94.9 | 1.528 | 1.67 |
| AS-calibrated | 100.0 | 0.080 | 0.187 | 85.5 | 0.702 | 1.30 |
| AS-gated | 100.0 | 0.113 | 0.184 | 72.3 | 0.453 | 1.48 |
| AS-auto | 100.0 | 0.100 | 0.179 | 83.9 | 0.604 | 1.25 |
| REML, width-matched | - | 0.133 | 0.193 | 84.4 | 0.604 | 1.25 |
| REML, AS-auto width per data set | - | 0.133 | 0.193 | 81.1 | 0.604 | 1.37 |
| REML, one width factor | - | 0.133 | 0.193 | 81.8 | 0.604 | 1.14 |

![Three dot plots of mean bias, root mean squared error and coverage for each estimator. AdaptShrink variants have less bias than random effects and similar or slightly lower error; the width-matched random-effects interval has coverage close to that of AdaptShrink-auto.](figures/figure1_heldout_overall.png)

**Figure 1.** Study 1, amended generator: mean bias, RMSE and coverage of 95% intervals. AdaptShrink variants in blue, width-matched REML interval in red.

Over all scenarios the width-matched REML interval covered 84.4%, against 83.9% for AS-auto (difference, AS-auto minus matched, -0.5 points, MCSE 0.1), and had the same mean interval score (1.25 v 1.25). By the rule fixed before the run, AS-auto therefore gets no credit for coverage beyond widening. Giving REML the same width data set by data set produced 81.1% coverage, so the AdaptShrink estimate added 2.9 points at equal width, while its data-dependent widths lost that advantage. One constant widening factor (1.70) gave a better interval score than AS-auto (1.14 v 1.25).

AS-auto's advantage over the width-matched interval appeared only with step selection and quality bias (+4.9 points), where its coverage was still 59.5% (Table 2). With neither selection nor quality bias, REML was better (RMSE 0.092 v 0.111). At tau 0.4, AS-auto covered 67.3%. Counting failed fits as not covering left AS-auto unchanged (it always returned a result) and reduced p-curve to 39.9%, the p-uniform*-type estimator to 66.2% and UBCMA to 66.7%.

**Table 2.** Study 1 by quality bias and selection rule (16 scenarios each). Difference is AS-auto minus width-matched REML coverage, in points.

| Quality bias | Selection | REML coverage % | Width-matched coverage % | AS-auto coverage % | Difference | REML RMSE | AS-auto RMSE |
|---|---|---|---|---|---|---|---|
| absent | none | 95.9 | 99.3 | 97.2 | -2.0 | 0.092 | 0.111 |
| absent | step | 43.2 | 71.6 | 72.2 | +0.6 | 0.233 | 0.214 |
| absent | Copas | 72.6 | 95.8 | 93.7 | -2.1 | 0.152 | 0.142 |
| present | none | 81.2 | 97.6 | 94.8 | -2.8 | 0.118 | 0.125 |
| present | step | 20.1 | 54.6 | 59.5 | +4.9 | 0.292 | 0.262 |
| present | Copas | 44.8 | 87.5 | 86.2 | -1.3 | 0.195 | 0.173 |

Copas-Shi at default settings returned no result in 53 of 2400 data sets. On the others it had RMSE 0.189 and coverage 53.6%, below REML (60.5%), the width-matched interval (85.0%) and AS-auto (84.7%) (Table 3).

**Table 3.** Study 1, Copas-Shi comparison on the same data sets (first 25 replicates of each scenario).

| Selection | Method | Data sets | Bias | RMSE | Coverage % | Mean width | Interval score |
|---|---|---|---|---|---|---|---|
| All | REML + HKSJ | 2347 | 0.132 | 0.191 | 60.5 | 0.354 | 1.92 |
| All | REML, width-matched | 2347 | 0.132 | 0.191 | 85.0 | 0.604 | 1.24 |
| All | AS-auto | 2347 | 0.101 | 0.178 | 84.7 | 0.599 | 1.21 |
| All | Copas-Shi | 2347 | 0.123 | 0.189 | 53.6 | 0.290 | 2.19 |
| No selection | REML + HKSJ | 785 | 0.034 | 0.105 | 88.9 | 0.381 | 0.54 |
| No selection | REML, width-matched | 785 | 0.034 | 0.105 | 98.6 | 0.615 | 0.65 |
| No selection | AS-auto | 785 | 0.021 | 0.115 | 97.7 | 0.613 | 0.65 |
| No selection | Copas-Shi | 785 | 0.034 | 0.113 | 80.5 | 0.309 | 0.70 |
| Step | REML + HKSJ | 784 | 0.227 | 0.262 | 33.4 | 0.345 | 3.76 |
| Step | REML, width-matched | 784 | 0.227 | 0.262 | 65.0 | 0.579 | 2.28 |
| Step | AS-auto | 784 | 0.193 | 0.241 | 66.5 | 0.565 | 2.12 |
| Step | Copas-Shi | 784 | 0.216 | 0.259 | 26.3 | 0.282 | 4.23 |
| Copas rule | REML + HKSJ | 778 | 0.135 | 0.172 | 59.1 | 0.336 | 1.45 |
| Copas rule | REML, width-matched | 778 | 0.135 | 0.172 | 91.4 | 0.616 | 0.80 |
| Copas rule | AS-auto | 778 | 0.090 | 0.153 | 89.9 | 0.619 | 0.84 |
| Copas rule | Copas-Shi | 778 | 0.118 | 0.167 | 54.0 | 0.279 | 1.64 |

In a single illustration with 20 smaller trials of intravenous magnesium after myocardial infarction, taken from a Cochrane review [39], AS-auto moved the log odds ratio only from -0.50 to -0.43, far from the 0.05 of the two large later trials [40,41].

### 3.2 Study 2: class weights added nothing to equal shrinkage

The saved extraction held 771 class-level records from 168 trials; 84 trials appeared in two or more classes and one contributed up to 48 records to a class. Counting every analysis, κ was 0.158; with one value per trial and class it was 0.044 (signed 0.011) (Table 4, Figure 2). Trial-resampling 95% intervals were 0.03 to 0.45 and 0.00 to 0.40: the data cannot tell a gap near zero from one near 0.4. λ ranged from 0.20 to 0.48 across classes.

**Table 4.** Published/unlinked gap in mean absolute HbA1c difference by class. n is published/unlinked. Sulfonylurea was excluded from the pooled value because it had fewer than 8 unlinked records.

| Class | λ | Records n | Means | Gap | Trials n | Means | Gap |
|---|---|---|---|---|---|---|---|
| Metformin | 0.40 | 101/21 | 0.45/0.42 | 0.08 | 41/10 | 0.42/0.40 | 0.06 |
| SGLT2 inhibitor | 0.34 | 66/24 | 0.62/0.48 | 0.29 | 28/9 | 0.58/0.52 | 0.11 |
| DPP-4 inhibitor | 0.48 | 98/79 | 0.46/0.38 | 0.21 | 37/15 | 0.50/0.48 | 0.05 |
| GLP-1 agonist | 0.36 | 135/18 | 0.87/0.87 | 0.00 | 47/9 | 0.68/0.76 | -0.11 |
| Thiazolidinedione | 0.42 | 34/16 | 0.53/0.53 | -0.01 | 11/7 | 0.58/0.56 | 0.04 |
| Insulin | 0.36 | 69/14 | 0.39/0.39 | 0.00 | 41/11 | 0.33/0.36 | -0.08 |
| Alpha-glucosidase inhibitor | 0.20 | 10/48 | 0.47/0.35 | 0.35 | 2/1 | 0.31/0.35 | -0.12 |
| Sulfonylurea | 0.47 | 35/3 | 0.41/1.16 | -0.64 | 15/2 | 0.41/0.88 | -0.54 |

![Two scatter plots of the gap between published and unlinked trials against the share of trials without posted results. Counting every analysis the fitted line rises; counting each trial once it is flat.](figures/figure2_registry_gap.png)

**Figure 2.** Relative gap by drug class against 1 - λ: A, every analysis counted; B, one value per trial and class. Lines are weighted fits through the origin.

In the selection simulation, class weights and equal shrinkage gave almost the same error in all 18 scenarios: the largest RMSE difference was 0.002 percentage points, below the 0.005 threshold (Table 5, Figure 3). This follows from the data: λ differs little between most classes.

Shrinkage itself often helped. With κ = 0.158, RMSE was materially lower than unadjusted in 10 of 12 selection scenarios and materially higher in 1; without selection it was lower in 4 of 6 and higher in 1; equal shrinkage gave the same counts. Part of the reduction is therefore the ordinary gain from shrinking noisy estimates rather than removal of selection bias. Without selection and heterogeneity, at full effect size, shrinkage raised RMSE from 0.105 to 0.130. At full effect size and no heterogeneity the step rule removed almost nothing (1.04 candidates per published study), because the effects are large relative to their standard errors. Where selection bias was largest (effects multiplied by 0.25, tau 0.33, step rule), shrinkage reduced it only from 0.264 to 0.222, because a proportional correction removes little when true effects are small.

**Table 5.** Study 2 selection simulation: mean bias towards benefit and RMSE (HbA1c percentage points) with κ = 0.158; 2000 replicates; MCSE of RMSE at most 0.002.

| Effect multiple | tau | Selection | Bias, unadjusted | Bias, class weights | RMSE, unadjusted | RMSE, class weights | RMSE, equal shrinkage | Class minus equal |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | none | -0.002 | -0.078 | 0.105 | 0.130 | 0.128 | 0.0015 |
| 1 | 0 | step | 0.006 | -0.071 | 0.102 | 0.126 | 0.124 | 0.0017 |
| 1 | 0 | Copas | 0.043 | -0.038 | 0.106 | 0.104 | 0.104 | -0.0002 |
| 1 | 0.33 | none | -0.002 | -0.078 | 0.258 | 0.253 | 0.251 | 0.0017 |
| 1 | 0.33 | step | 0.056 | -0.025 | 0.238 | 0.223 | 0.222 | 0.0013 |
| 1 | 0.33 | Copas | 0.142 | 0.053 | 0.271 | 0.223 | 0.223 | -0.0002 |
| 0.5 | 0 | none | 0.001 | -0.037 | 0.103 | 0.104 | 0.104 | 0.0004 |
| 0.5 | 0 | step | 0.045 | 0.003 | 0.106 | 0.093 | 0.094 | -0.0011 |
| 0.5 | 0 | Copas | 0.042 | 0.000 | 0.105 | 0.090 | 0.091 | -0.0009 |
| 0.5 | 0.33 | none | 0.000 | -0.038 | 0.258 | 0.241 | 0.240 | 0.0011 |
| 0.5 | 0.33 | step | 0.176 | 0.123 | 0.280 | 0.239 | 0.239 | -0.0003 |
| 0.5 | 0.33 | Copas | 0.141 | 0.091 | 0.272 | 0.233 | 0.234 | -0.0003 |
| 0.25 | 0 | none | 0.000 | -0.019 | 0.105 | 0.099 | 0.099 | 0.0001 |
| 0.25 | 0 | step | 0.101 | 0.073 | 0.145 | 0.122 | 0.123 | -0.0013 |
| 0.25 | 0 | Copas | 0.042 | 0.019 | 0.106 | 0.091 | 0.092 | -0.0007 |
| 0.25 | 0.33 | none | 0.002 | -0.018 | 0.257 | 0.237 | 0.237 | 0.0009 |
| 0.25 | 0.33 | step | 0.264 | 0.222 | 0.343 | 0.302 | 0.302 | -0.0004 |
| 0.25 | 0.33 | Copas | 0.143 | 0.112 | 0.275 | 0.243 | 0.243 | 0.0001 |

![Two dot plots over 18 scenarios. Registry class weights and equal shrinkage coincide in every row. Both lower bias and often error when studies are selected, and both introduce bias when there is no selection.](figures/figure3_network_selection.png)

**Figure 3.** Study 2 selection simulation: A, mean bias towards benefit; B, root mean squared error.

With the trial-level κ (0.044) every change was smaller: materially lower RMSE in 10 of 12 selection scenarios and in 2 of 6 without selection. In the supporting experiments, where the size of an imposed inflation was known, shrinkage reduced error as expected. When the size was instead drawn from the registry's own sampling distribution, much of that benefit was lost, and error rose where there was no inflation (Supplementary Table S9).

## 4. Discussion

In both studies part or all of an apparent gain could be had without the method's special ingredient. For AdaptShrink-auto, the rise in coverage from about 60% to 84% was matched by widening a conventional interval. A small gain in RMSE remained, which widening cannot give, but it came with worse accuracy when there was no bias to remove, and coverage stayed far below 95% where selection was strong. For the registry adjustment, the class-specific information made no material difference; any effect was that of uniform shrinkage, whose size the registry did not determine reliably.

These results do not show that publication-bias adjustment cannot work, or that registry information is useless. Methods that use the number and size of unpublished registered trials in a selection model [22,23] were not tested. Nor do they show that widening is a remedy: the width-matched intervals used factors that no analyst could know.

For methods research we suggest reporting, beside each new adjustment, a comparator matched to the size of its change: a widened conventional interval for coverage claims, and uniform shrinkage for claims that targeted information improves point estimates. Checking that comparators agree with reference software and that a selection scenario removes studies also mattered here: two coding errors in familiar estimators had made AdaptShrink-auto look better on the development grids (Supplementary Table S1), and a generator that left small data sets unselected gave every method higher coverage (Supplementary Table S4).

### Limitations

The author designed AdaptShrink and UBCMA, one of its members, and no independent group has repeated either study. The pairing of the two studies and several analyses are post hoc; dated design files have no external time stamp. Study 1 used one generator family and one direction of selection; its constants were tuned on related simulations; Robust Bayesian meta-analysis [13] could not be run because a security policy on the analysis computer blocked its library, and the published p-uniform* software was not included. Copas-Shi was run on a subset at default settings, without the case-by-case checking an analyst would do. UBCMA's optimiser stops at a loose tolerance and compiled likelihoods were used; agreement with the original code was close but not exact. In Study 2 the AACT snapshot was not available for re-extraction, the extraction skipped unreadable lines without counting them, class assignment used keywords, a missing PubMed link is a poor marker of non-publication, and only one network and outcome were studied, itself heterogeneous (tau 0.33, I² 81%) and inconsistent. The selection simulation kept every study slot and selected only placebo-controlled studies; its truths are multiples of the observed estimates. Network selection models and network meta-regression were not compared.

## 5. Conclusions

AdaptShrink-auto did not improve coverage beyond what widening gives, and class weights taken from a trial registry did not improve on equal shrinkage. Neither should be used to adjust clinical estimates.

## Statements

**Author contributions (CRediT) [OWNER TO CONFIRM]:** Mahmood Ahmad: conceptualisation, methodology, software, formal analysis, data curation, writing (original draft), writing (review and editing).

**Funding:** [OWNER TO CONFIRM]

**Competing interests (draft) [OWNER TO CONFIRM exact wording]:** The author is an editor of the journal to which this article is submitted [an earlier draft words this as honorary member of the editorial board of Synthēsis and former Editor-in-Chief]. The author must have no role in the handling, peer review or editorial decision for this manuscript, which requires an independent handling editor [OWNER TO CONFIRM: name]. The author developed UBCMA and AdaptShrink.

**Ethics approval:** Not sought: simulated data, published network data and aggregate public registry records; no individual participant data [OWNER TO CONFIRM].

**Data availability:** Aggregate results, the registry-derived records and the network data are in the files that accompany this article; the network data are also in the R package metadat. The magnesium trials are available as dat.li2007 in metadat and are not redistributed here. The per-replicate simulation output of Study 1 (more than 300 MB) and the AACT snapshot are not included; the snapshot was not archived. [OWNER TO CONFIRM: repository and DOI]

**Code availability:** All analysis code accompanies this article [OWNER TO CONFIRM: repository URL, licence and archived DOI].

**Use of artificial intelligence [OWNER TO CONFIRM]:** An AI system (Claude, Anthropic) checked the earlier code and drafts, corrected errors, wrote and ran the added analyses, checked references and wrote this text. AI review of the source drafts was not independent peer review. The author is responsible for the content.

**Reporting guidelines:** ADEMP for the simulations [24]; items of STROBE [42] for the registry analysis (supplement).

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
14. McShane BB, Böckenholt U, Hansen KT. Adjusting for Publication Bias in Meta-Analysis. Perspectives on Psychological Science. 2016;11(5):730-749. doi:10.1177/1745691616662243. PMID: 27694467.
15. Carter EC, Schönbrodt FD, Gervais WM, Hilgard J. Correcting for Bias in Psychology: A Comparison of Meta-Analytic Methods. Advances in Methods and Practices in Psychological Science. 2019;2(2):115-144. doi:10.1177/2515245919847196.
16. Hong S, Reed WR. Using Monte Carlo experiments to select meta-analytic estimators. Research Synthesis Methods. 2021;12(2):192-215. doi:10.1002/jrsm.1467. PMID: 33150663.
17. Chaimani A, Salanti G. Using network meta-analysis to evaluate the existence of small-study effects in a network of interventions. Research Synthesis Methods. 2012;3(2):161-176. doi:10.1002/jrsm.57. PMID: 26062088.
18. Mavridis D, Sutton A, Cipriani A, Salanti G. A fully Bayesian application of the Copas selection model for publication bias extended to network meta-analysis. Statistics in Medicine. 2013;32(1):51-66. doi:10.1002/sim.5494. PMID: 22806991.
19. Mavridis D, Welton NJ, Sutton A, Salanti G. A selection model for accounting for publication bias in a full network meta-analysis. Statistics in Medicine. 2014;33(30):5399-5412. doi:10.1002/sim.6321. PMID: 25316006.
20. Trinquart L, Chatellier G, Ravaud P. Adjustment for reporting bias in network meta-analysis of antidepressant trials. BMC Medical Research Methodology. 2012;12(1):150. doi:10.1186/1471-2288-12-150. PMID: 23016799.
21. Chiocchia V, Nikolakopoulou A, Higgins JPT, Page MJ, Papakonstantinou T, Cipriani A, et al. ROB-MEN: a tool to assess risk of bias due to missing evidence in network meta-analysis. BMC Medicine. 2021;19(1):304. doi:10.1186/s12916-021-02166-3. PMID: 34809639.
22. Huang A, Komukai S, Friede T, Hattori S. Using clinical trial registries to inform Copas selection model for publication bias in meta-analysis. Research Synthesis Methods. 2021;12(5):658-673. doi:10.1002/jrsm.1506. PMID: 34169657.
23. Huang A, Morikawa K, Friede T, Hattori S. Adjusting for publication bias in meta-analysis via inverse probability weighting using clinical trial registries. Biometrics. 2023;79(3):2089-2102. doi:10.1111/biom.13822. PMID: 36602873.
24. Morris TP, White IR, Crowther MJ. Using simulation studies to evaluate statistical methods. Statistics in Medicine. 2019;38(11):2074-2102. doi:10.1002/sim.8086. PMID: 30652356.
25. Buckland ST, Burnham KP, Augustin NH. Model Selection: An Integral Part of Inference. Biometrics. 1997;53(2):603. doi:10.2307/2533961.
26. DerSimonian R, Laird N. Meta-analysis in clinical trials. Controlled Clinical Trials. 1986;7(3):177-188. doi:10.1016/0197-2456(86)90046-2. PMID: 3802833.
27. Viechtbauer W. Bias and Efficiency of Meta-Analytic Variance Estimators in the Random-Effects Model. Journal of Educational and Behavioral Statistics. 2005;30(3):261-293. doi:10.3102/10769986030003261.
28. Hartung J, Knapp G. A refined method for the meta-analysis of controlled clinical trials with binary outcome. Statistics in Medicine. 2001;20(24):3875-3889. doi:10.1002/sim.1009. PMID: 11782040.
29. IntHout J, Ioannidis JP, Borm GF. The Hartung-Knapp-Sidik-Jonkman method for random effects meta-analysis is straightforward and considerably outperforms the standard DerSimonian-Laird method. BMC Medical Research Methodology. 2014;14(1):25. doi:10.1186/1471-2288-14-25. PMID: 24548571.
30. Viechtbauer W. Conducting Meta-Analyses in R with the metafor Package. Journal of Statistical Software. 2010;36(3). doi:10.18637/jss.v036.i03.
31. Gneiting T, Raftery AE. Strictly Proper Scoring Rules, Prediction, and Estimation. Journal of the American Statistical Association. 2007;102(477):359-378. doi:10.1198/016214506000001437.
32. Schwarzer G, Carpenter J, Rücker G. Empirical evaluation suggests Copas selection model preferable to trim-and-fill method for selection bias in meta-analysis. Journal of Clinical Epidemiology. 2010;63(3):282-288. doi:10.1016/j.jclinepi.2009.05.008. PMID: 19836925.
33. Senn S, Gavini F, Magrez D, Scheen A. Issues in performing a network meta-analysis. Statistical Methods in Medical Research. 2013;22(2):169-189. doi:10.1177/0962280211432220. PMID: 22218368.
34. Rücker G. Network meta-analysis, electrical networks and graph theory. Research Synthesis Methods. 2012;3(4):312-324. doi:10.1002/jrsm.1058. PMID: 26053424.
35. Balduzzi S, Rücker G, Nikolakopoulou A, Papakonstantinou T, Salanti G, Efthimiou O, et al. netmeta: An R Package for Network Meta-Analysis Using Frequentist Methods. Journal of Statistical Software. 2023;106(2). doi:10.18637/jss.v106.i02.
36. Tasneem A, Aberle L, Ananth H, Chakraborty S, Chiswell K, McCourt BJ, et al. The Database for Aggregate Analysis of ClinicalTrials.gov (AACT) and Subsequent Regrouping by Clinical Specialty. PLoS ONE. 2012;7(3):e33677. doi:10.1371/journal.pone.0033677. PMID: 22438982.
37. Zarin DA, Tse T, Williams RJ, Carr S. Trial Reporting in ClinicalTrials.gov: The Final Rule. New England Journal of Medicine. 2016;375(20):1998-2004. doi:10.1056/nejmsr1611785. PMID: 27635471.
38. Anderson ML, Chiswell K, Peterson ED, Tasneem A, Topping J, Califf RM. Compliance with Results Reporting at ClinicalTrials.gov. New England Journal of Medicine. 2015;372(11):1031-1039. doi:10.1056/nejmsa1409364. PMID: 25760355.
39. Li J, Zhang Q, Zhang M, Egger M. Intravenous magnesium for acute myocardial infarction. Cochrane Database of Systematic Reviews. 2007;2007(2):CD002755. doi:10.1002/14651858.cd002755.pub2. PMID: 17443517.
40. ISIS-4 (Fourth International Study of Infarct Survival) Collaborative Group. ISIS-4: A randomised factorial trial assessing early oral captopril, oral mononitrate, and intravenous magnesium sulphate in 58 050 patients with suspected acute myocardial infarction. The Lancet. 1995;345(8951):669-685. doi:10.1016/s0140-6736(95)90865-x. PMID: 7661937.
41. Magnesium in Coronaries (MAGIC) Trial Investigators. Early administration of intravenous magnesium to high-risk patients with acute myocardial infarction in the Magnesium in Coronaries (MAGIC) Trial: a randomised controlled trial. The Lancet. 2002;360(9341):1189-1196. doi:10.1016/s0140-6736(02)11278-5. PMID: 12401244.
42. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP, et al. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) Statement: Guidelines for Reporting Observational Studies. PLoS Medicine. 2007;4(10):e296. doi:10.1371/journal.pmed.0040296. PMID: 17941714.
