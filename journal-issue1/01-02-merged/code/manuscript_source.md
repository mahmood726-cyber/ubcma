# Is a publication-bias adjustment more than a wider interval or a uniform shrinkage? Two simulation studies

Mahmood Ahmad

Royal Free Hospital, London, United Kingdom; Tahir Heart Institute, Rabwah, Pakistan [OWNER TO CONFIRM: affiliations]

ORCID: [OWNER TO CONFIRM: ORCID iD; the author's files hold two different iDs]

Correspondence: [OWNER TO CONFIRM: corresponding author and e-mail]

## Abstract

**Background:** An adjustment for publication bias can look successful merely because it widens a confidence interval or moves every estimate towards no effect. We compared two adjustments with these simpler operations.

**Methods:** Study 1 evaluated AdaptShrink-auto, a weighted average of bias-adjusted estimators, in 96 simulated scenarios of 1000 replicates, against 14 estimators and random-effects (REML) intervals widened to the same average width. The Copas-Shi selection model was added on {{n(CPF('datasets'))}} of the data sets. Study 2 evaluated a network meta-analysis adjustment that shrinks each drug class according to how often its trials post results on ClinicalTrials.gov, scaled by the gap in treatment effect between trials with and without a linked publication. It was compared with equal shrinkage of all classes, on a 26-study diabetes network in 18 scenarios of 2000 replicates, with and without selective publication. Neither study was registered, and several comparisons were added after earlier results were known.

**Results:** AdaptShrink-auto had a lower root mean squared error (RMSE) than REML ({{f3(P('adaptshrink_auto','rmse'))}} v {{f3(P('reml_hksj','rmse'))}}) and higher 95% interval coverage ({{pc(P('adaptshrink_auto','cov'))}}% v {{pc(P('reml_hksj','cov'))}}%). A REML interval of the same average width covered {{pc(P('re_matched','cov'))}}%, with the same interval score. On the same data sets, Copas-Shi at default settings covered {{pc(CP('copas_shi','cov'))}}% and AdaptShrink-auto {{pc(CP('adaptshrink_auto','cov'))}}%. The registry gap was {{f3(REC('per_analysis','summary','pooled_clamped'))}} counting every posted analysis and {{f3(REC('per_trial_same_seven','pooled_clamped'))}} counting each trial once. Class-specific shrinkage differed from equal shrinkage by at most {{f3(maxabs_class_equal())}} HbA1c percentage points in RMSE. Against no adjustment, either kind of shrinkage lowered RMSE materially in {{n(count_vs_unadj('record',True,'lower'))}} of 12 scenarios with selection, but also in {{n(count_vs_unadj('record',False,'lower'))}} of 6 without it.

**Conclusions:** AdaptShrink-auto's gain in coverage was what widening gives, although it kept a small gain in RMSE. Registry class weights added nothing material to uniform shrinkage. Neither method should be used to adjust clinical estimates. Evaluations of bias adjustments should include a comparator that matches the size of the change without its information.

**Keywords:** Meta-Analysis as Topic; Network Meta-Analysis; Publication Bias; Computer Simulation; Registries; Selection Bias

## 1. Introduction

Selective publication can exaggerate treatment benefit, as comparisons of regulatory submissions with journal reports have shown [@turner,rising]. Methods that try to adjust a meta-analysis for it include trim-and-fill [@tfbio,tfjasa], regression on the standard error [@egger,stanley], selection models [@copas,vevea], an interval designed to be less sensitive to selection [@henmi], methods based on P values [@puni,punistar,pcurve], and Bayesian model averaging [@robma]. Comparisons have found that no method performs best in all conditions, and that several perform poorly when true effects vary between studies [@mcshane,carter,hong]. In network meta-analysis, approaches include regression on study precision [@chaimani], Copas-type selection models [@mav13,mav14], other adjustment models [@trinquart] and structured risk-of-bias assessment [@robmen]. Trial registries have been used to inform selection models and publication weights in pairwise meta-analysis [@huang21,huang23].

An adjustment changes an estimate, its interval, or both. Part of any improvement may come from the size of the change alone: a wider interval covers more often, and an estimate shrunk towards zero is often less variable. A comparator that makes a change of the same size without using the method's information separates the two. For intervals it is a conventional interval widened to the same width; for point estimates it is the same average shrinkage applied to every treatment.

We applied this test to two adjustments. Study 1 concerns AdaptShrink, which combines several corrections in a pairwise meta-analysis. Study 2 concerns a network meta-analysis adjustment sized from registry records. The two were developed separately; bringing them under one question was decided after both had been analysed.

## 2. Methods

Simulation methods are reported using the aims, data-generating mechanisms, estimands, methods and performance measures (ADEMP) structure [@morris]; a checklist is in the supplement.

### 2.1 What was fixed in advance

Neither study had a registered protocol. In Study 1, the constants of the method were tuned on development simulations (Supplementary Table S1). The final generator, the width-matched comparators, the number of replicates and the wording rules were written in a dated file before the 1000-replicate run, but after a run of 11 replicates had been seen. Study 2's registry analysis had no protocol, and its trial-level and estimated-size analyses were added after earlier results. The Copas-Shi comparison, the network selection simulation and the count of failed fits as failures were specified in a further file written before their results existed, after all other results were known. None of these files has an external time stamp.

### 2.2 Study 1: AdaptShrink

**Estimators.** Each member estimator j gives an estimate and a standard error s(j), taken as its interval half-width divided by 1.96. With m the median of the member estimates, weights are 1/(s(j)^2 + (estimate j - m)^2). The combined variance is the sum of squared weights times s(j)^2, divided by the squared sum of weights, plus the weighted variance of the members about the combined estimate (D^2). The half-width uses the t distribution with one degree of freedom fewer than the number of members. It resembles weighting with an allowance for disagreement between models [@buckland] but is a heuristic, not a derived sampling variance. AS-ensemble combines UBCMA (below), PET-PEESE [@stanley] and trim-and-fill. AS-calibrated adds 2D to its half-width. AS-gated blends REML (weight 1 - g) with AS-calibrated (weight g), where g = t^2/(t^2 + 4) and t is the funnel-asymmetry statistic [@egger]. AS-auto uses AS-calibrated when the DerSimonian-Laird [@dl] between-study standard deviation is below 0.2 and AS-gated otherwise. Two variants, AS-fast and AS-solo, are defined in the supplement. UBCMA is a likelihood model developed by the present author with a two-component heterogeneity distribution, a selection function and shifts for risk-of-bias indicators [OWNER TO CONFIRM: citation and DOI of the UBCMA article, and whether it needs correction]. When UBCMA fails, two members remain and the t multiplier rises from 4.30 to 12.7.

**Comparators.** DerSimonian-Laird and REML [@reml] with Hartung-Knapp-Sidik-Jonkman intervals [@hk,inthout] (scale factor not below 1), trim-and-fill, PET-PEESE, Henmi-Copas, a one-step selection model [@vevea], p-curve [@pcurve], a conditional-likelihood estimator modelled on p-uniform* (not the published software) [@punistar], and UBCMA. Three further intervals keep the REML estimate and change only its width: matched to AS-auto's mean width in each scenario (width-matched), set to AS-auto's width in each data set, and multiplied by one factor over all scenarios. The factors come from the simulation results, so they are benchmarks and not usable methods. Trim-and-fill, PET-PEESE, Henmi-Copas and the step model were checked against metafor [@metafor] or ordinary R regression on 300 data sets.

**Data.** Continuous outcomes had study standard errors from 0.05 to 0.25 and normally distributed true effects. Binary outcomes had two arms of 20 to 199 participants, control risk from 0.1 to 0.5 and log odds ratios with 0.5 added to every cell. Where study-quality bias was present, three indicators each shifted a study's effect (by about 0.07 on average in total). Selection was none; step (publication probability 1, 0.35 or 0.10 for one-sided P below 0.025, 0.025 to 0.05, or above); or a latent-variable rule called Copas here, in which a study is published if -0.2 + 0.12/SE + d > 0, with d equal to 0.9 times the hyperbolic tangent of the standardised residual plus independent normal noise with variance 0.19. The last is a heuristic, not the Copas-Shi likelihood. In the primary (amended) generator, k is the number of published studies: candidates are drawn until k pass selection. The original generator, in which small data sets could escape selection, is reported in the supplement.

**Scenarios.** Parameter values were ones not used in development: continuous outcomes with mean effect 0 or 0.3, between-study standard deviation (tau) 0.05, 0.2 or 0.4, and k 8 or 25; binary outcomes with mean log odds ratio 0 or 0.5 and tau 0.2; each with three selection rules, with and without quality bias (96 scenarios, 1000 replicates each). The generator family was the same as in development, so this is a test on new settings, not an independent validation.

**Measures.** Bias, RMSE, coverage, width and the interval score (width plus 40 times the distance by which the interval misses the truth; lower is better) [@gneiting], with equal weight per scenario and Monte Carlo standard errors (MCSEs); differences involving width-matched intervals used a grouped jackknife. A difference was material if it exceeded 1.96 MCSE and was at least 2 points of coverage, or 0.005 in RMSE or interval score.

**Copas-Shi.** The model [@copas] as implemented in the R package metasens with default settings [@schwarzer] was fitted to the first 25 replicates of each scenario ({{n(CPF('datasets'))}} data sets) and compared on the same data.

### 2.3 Study 2: registry-sized adjustment in a network

**Network.** Twenty-six studies of glucose-lowering drugs (dat.senn2013 in the R package metadat), ten treatments, outcome change in glycated haemoglobin (HbA1c, %) [@senn], analysed by the graph-theoretical random-effects method [@rucker] in netmeta [@netmeta].

**Registry quantities.** From the Aggregate Analysis of ClinicalTrials.gov (AACT) [@aact], snapshot of 12 April 2026, trials of type 2 diabetes were assigned to a drug class by intervention name. For each class, λ was the share of registered trials with posted results. λ counts ongoing, withdrawn and exempt trials as not posting, so it is not a reporting rate [@zarin,anderson]. Posted HbA1c mean differences were labelled published if the record listed a linked PubMed identifier and unlinked otherwise. A class's gap was the mean absolute difference in published records divided by that in unlinked records, minus 1. The pooled gap κ was the mean over classes with at least 8 records in each group, weighted by the smaller group, with negative gaps set to zero. It was computed counting every posted analysis and, post hoc, with one value per trial and class, with intervals from resampling whole trials.

**Adjustment.** Each placebo-relative estimate was multiplied by 1 - κ(1 - λ). Its comparator, equal shrinkage, multiplied every classed treatment by 1 - κ times the mean of (1 - λ). One treatment (benfluorex) had no class and was not adjusted.

**Selection simulation.** Arm means were simulated from each study's arm sizes and standard deviations. True effects were the fitted placebo-relative estimates multiplied by 1, 0.5 or 0.25, with tau 0 or 0.33 (the fitted value). Placebo-controlled studies were redrawn until published under no selection, the step rule or the Copas rule of Study 1, applied to the study's most favourable active-placebo contrast; all 26 studies were therefore always present, and active-controlled studies were always published. The adjustment used κ at both registry values. Measures were mean bias towards benefit and RMSE over nine treatments (2000 replicates per scenario). A difference in RMSE was material if above 1.96 MCSE and at least 0.005 percentage points.

**Supporting simulations.** Earlier experiments inflated true effects by a factor instead of removing studies, with the correction size either known or drawn from the registry bootstrap distribution; they are reported in the supplement.

### 2.4 Software

Python 3.13 with NumPy 2.4, SciPy 1.17 and pandas 2.3; R 4.6.0 with metafor 5.0, netmeta 3.5.0 and metasens 1.5.3. Seeds are recorded in the code.

## 3. Results

### 3.1 Study 1: the coverage gain was explained by width

AS-auto had the smallest overall RMSE of the estimators, {{f3(P('adaptshrink_auto','rmse'))}} against {{f3(P('reml_hksj','rmse'))}} for REML (difference {{f3(PR('reml_hksj','d_rmse'))}}, MCSE {{f4(PR('reml_hksj','d_rmse_mcse'))}}), and less bias than REML ({{f3(P('adaptshrink_auto','bias'))}} v {{f3(P('reml_hksj','bias'))}}), though more than PET-PEESE ({{f3(P('pet_peese','bias'))}}) (Table 1, Figure 1). Its mean squared error was materially lower than that of REML in {{n(SC('reml_hksj','sq','ref_materially_lower'))}} of 96 scenarios and materially higher in {{n(SC('reml_hksj','sq','ref_materially_higher'))}}. Its coverage was {{pc(P('adaptshrink_auto','cov'))}}% against {{pc(P('reml_hksj','cov'))}}%, with intervals {{f1(P('adaptshrink_auto','width')/P('reml_hksj','width'))}} times as wide. UBCMA failed in {{pc(INFO('ubcma_member_lost'))}}% of data sets; the mean width of AS-auto was then {{f2(INFO('auto_mean_width_member_lost'))}} instead of {{f2(INFO('auto_mean_width_member_kept'))}}.

**Table 1.** Study 1, 96 scenarios of 1000 replicates, amended generator. Failed fits are excluded. The last three rows keep the REML estimate and change only the width. AS, AdaptShrink.

{{T_overall('amended')}}

![Three dot plots of mean bias, root mean squared error and coverage for each estimator. AdaptShrink variants have less bias than random effects and similar or slightly lower error; the width-matched random-effects interval has coverage close to that of AdaptShrink-auto.](figures/figure1_heldout_overall.png)

**Figure 1.** Study 1, amended generator: mean bias, RMSE and coverage of 95% intervals. AdaptShrink variants in blue, width-matched REML interval in red.

Over all scenarios the width-matched REML interval covered {{pc(P('re_matched','cov'))}}%, against {{pc(P('adaptshrink_auto','cov'))}}% for AS-auto (difference, AS-auto minus matched, {{f1(100*PR('re_matched','d_cov'))}} points, MCSE {{f1(100*JK('re_matched','cov'))}}), and had the same mean interval score ({{f2(P('re_matched','score'))}} v {{f2(P('adaptshrink_auto','score'))}}). By the rule fixed before the run, AS-auto therefore gets no credit for coverage beyond widening. Giving REML the same width data set by data set produced {{pc(P('re_same_width','cov'))}}% coverage, so the AdaptShrink estimate added {{f1(100*PR('re_same_width','d_cov'))}} points at equal width, while its data-dependent widths lost that advantage. One constant widening factor ({{f2(INFO('width_factor_one'))}}) gave a better interval score than AS-auto ({{f2(P('re_one_factor','score'))}} v {{f2(P('adaptshrink_auto','score'))}}).

AS-auto's advantage over the width-matched interval appeared only with step selection and quality bias ({{signed1(100*PR('re_matched','d_cov',stratum='quality_mechanism',level='moderate|step'))}} points), where its coverage was still {{pc(P('adaptshrink_auto','cov',stratum='quality_mechanism',level='moderate|step'))}}% (Table 2). With neither selection nor quality bias, REML was better (RMSE {{f3(P('reml_hksj','rmse',stratum='quality_mechanism',level='none|none'))}} v {{f3(P('adaptshrink_auto','rmse',stratum='quality_mechanism',level='none|none'))}}). At tau 0.4, AS-auto covered {{pc(P('adaptshrink_auto','cov',stratum='tau',level='0.4'))}}%. Counting failed fits as not covering left AS-auto unchanged (it always returned a result) and reduced p-curve to {{pc(FF('p_curve'))}}%, the p-uniform*-type estimator to {{pc(FF('p_uniform_star'))}}% and UBCMA to {{pc(FF('ubcma'))}}%.

**Table 2.** Study 1 by quality bias and selection rule (16 scenarios each). Difference is AS-auto minus width-matched REML coverage, in points.

{{T_condition()}}

Copas-Shi at default settings returned no result in {{n(CPF('failed'))}} of {{n(CPF('datasets'))}} data sets. On the others it had RMSE {{f3(CP('copas_shi','rmse'))}} and coverage {{pc(CP('copas_shi','cov'))}}%, below REML ({{pc(CP('reml_hksj','cov'))}}%), the width-matched interval ({{pc(CP('re_matched','cov'))}}%) and AS-auto ({{pc(CP('adaptshrink_auto','cov'))}}%) (Table 3).

**Table 3.** Study 1, Copas-Shi comparison on the same data sets (first 25 replicates of each scenario).

{{T_copas()}}

In a single illustration with 20 smaller trials of intravenous magnesium after myocardial infarction, taken from a Cochrane review [@li], AS-auto moved the log odds ratio only from {{f2(MG('dl_hksj','logor'))}} to {{f2(MG('adaptshrink_auto','logor'))}}, far from the {{f2(MGM('mega_logor'))}} of the two large later trials [@isis4,magic].

### 3.2 Study 2: class weights added nothing to equal shrinkage

The saved extraction held {{n(REC('records'))}} class-level records from {{n(REC('unique_trials'))}} trials; {{n(REC('trials_in_2plus_classes'))}} trials appeared in two or more classes and one contributed up to {{n(REC('max_records_one_trial_class'))}} records to a class. Counting every analysis, κ was {{f3(REC('per_analysis','summary','pooled_clamped'))}}; with one value per trial and class it was {{f3(REC('per_trial_same_seven','pooled_clamped'))}} (signed {{f3(REC('per_trial_same_seven','pooled_signed'))}}) (Table 4, Figure 2). Trial-resampling 95% intervals were {{f2(R2('record_clamped_ci',0))}} to {{f2(R2('record_clamped_ci',1))}} and {{f2(R2('trial_clamped_ci',0))}} to {{f2(R2('trial_clamped_ci',1))}}: the data cannot tell a gap near zero from one near 0.4. λ ranged from {{f2(min(LAM().values()))}} to {{f2(max(LAM().values()))}} across classes.

**Table 4.** Published/unlinked gap in mean absolute HbA1c difference by class. n is published/unlinked. Sulfonylurea was excluded from the pooled value because it had fewer than 8 unlinked records.

{{T_gap()}}

![Two scatter plots of the gap between published and unlinked trials against the share of trials without posted results. Counting every analysis the fitted line rises; counting each trial once it is flat.](figures/figure2_registry_gap.png)

**Figure 2.** Relative gap by drug class against 1 - λ: A, every analysis counted; B, one value per trial and class. Lines are weighted fits through the origin.

In the selection simulation, class weights and equal shrinkage gave almost the same error in all 18 scenarios: the largest RMSE difference was {{f3(maxabs_class_equal())}} percentage points, below the 0.005 threshold (Table 5, Figure 3). This follows from the data: λ differs little between most classes.

Shrinkage itself often helped. With κ = 0.158, RMSE was materially lower than unadjusted in {{n(count_vs_unadj('record',True,'lower'))}} of 12 selection scenarios and materially higher in {{n(count_vs_unadj('record',True,'higher'))}}; without selection it was lower in {{n(count_vs_unadj('record',False,'lower'))}} of 6 and higher in {{n(count_vs_unadj('record',False,'higher'))}}; {{equal_counts_phrase()}}. Part of the reduction is therefore the ordinary gain from shrinking noisy estimates rather than removal of selection bias. Without selection and heterogeneity, at full effect size, shrinkage raised RMSE from {{f3(NS(1.0,0,'none','unadjusted','rmse'))}} to {{f3(NS(1.0,0,'none','registry, record-level kappa','rmse'))}}. At full effect size and no heterogeneity the step rule removed almost nothing ({{f2(NS(1.0,0,'step','unadjusted','candidates_per_study'))}} candidates per published study), because the effects are large relative to their standard errors. Where selection bias was largest (effects multiplied by 0.25, tau 0.33, step rule), shrinkage reduced it only from {{f3(NS(0.25,0.33,'step','unadjusted','bias_toward_benefit'))}} to {{f3(NS(0.25,0.33,'step','registry, record-level kappa','bias_toward_benefit'))}}, because a proportional correction removes little when true effects are small.

**Table 5.** Study 2 selection simulation: mean bias towards benefit and RMSE (HbA1c percentage points) with κ = 0.158; 2000 replicates; MCSE of RMSE at most {{f3(max_ns('rmse_mcse'))}}.

{{T_selection('record')}}

![Two dot plots over 18 scenarios. Registry class weights and equal shrinkage coincide in every row. Both lower bias and often error when studies are selected, and both introduce bias when there is no selection.](figures/figure3_network_selection.png)

**Figure 3.** Study 2 selection simulation: A, mean bias towards benefit; B, root mean squared error.

With the trial-level κ ({{f3(REC('per_trial_same_seven','pooled_clamped'))}}) every change was smaller: materially lower RMSE in {{n(count_vs_unadj('trial',True,'lower'))}} of 12 selection scenarios and in {{n(count_vs_unadj('trial',False,'lower'))}} of 6 without selection. In the supporting experiments, where the size of an imposed inflation was known, shrinkage reduced error as expected. When the size was instead drawn from the registry's own sampling distribution, much of that benefit was lost, and error rose where there was no inflation (Supplementary Table S9).

## 4. Discussion

In both studies part or all of an apparent gain could be had without the method's special ingredient. For AdaptShrink-auto, the rise in coverage from about 60% to 84% was matched by widening a conventional interval. A small gain in RMSE remained, which widening cannot give, but it came with worse accuracy when there was no bias to remove, and coverage stayed far below 95% where selection was strong. For the registry adjustment, the class-specific information made no material difference; any effect was that of uniform shrinkage, whose size the registry did not determine reliably.

These results do not show that publication-bias adjustment cannot work, or that registry information is useless. Methods that use the number and size of unpublished registered trials in a selection model [@huang21,huang23] were not tested. Nor do they show that widening is a remedy: the width-matched intervals used factors that no analyst could know.

For methods research we suggest reporting, beside each new adjustment, a comparator matched to the size of its change: a widened conventional interval for coverage claims, and uniform shrinkage for claims that targeted information improves point estimates. Checking that comparators agree with reference software and that a selection scenario removes studies also mattered here: two coding errors in familiar estimators had made AdaptShrink-auto look better on the development grids (Supplementary Table S1), and a generator that left small data sets unselected gave every method higher coverage (Supplementary Table S4).

### Limitations

The author designed AdaptShrink and UBCMA, one of its members, and no independent group has repeated either study. The pairing of the two studies and several analyses are post hoc; dated design files have no external time stamp. Study 1 used one generator family and one direction of selection; its constants were tuned on related simulations; Robust Bayesian meta-analysis [@robma] could not be run because a security policy on the analysis computer blocked its library, and the published p-uniform* software was not included. Copas-Shi was run on a subset at default settings, without the case-by-case checking an analyst would do. UBCMA's optimiser stops at a loose tolerance and compiled likelihoods were used; agreement with the original code was close but not exact. In Study 2 the AACT snapshot was not available for re-extraction, the extraction skipped unreadable lines without counting them, class assignment used keywords, a missing PubMed link is a poor marker of non-publication, and only one network and outcome were studied, itself heterogeneous (tau {{f2(NET('tau'))}}, I² {{n(100*NET('I2'))}}%) and inconsistent. The selection simulation kept every study slot and selected only placebo-controlled studies; its truths are multiples of the observed estimates. Network selection models and network meta-regression were not compared.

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

**Reporting guidelines:** ADEMP for the simulations [@morris]; items of STROBE [@strobe] for the registry analysis (supplement).

## References

{{REFERENCES}}
