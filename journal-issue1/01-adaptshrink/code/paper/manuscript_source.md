# Does a publication-bias adjustment do better than shrinking and widening the usual estimate? A simulation study of AdaptShrink and other methods

Mahmood Ahmad

Royal Free Hospital, London, United Kingdom; Tahir Heart Institute, Rabwah, Pakistan

ORCID: 0000-0001-9107-3704

Correspondence: [OWNER TO CONFIRM: corresponding author e-mail]

## Abstract

**Background:** When studies with favourable results are more likely to be published, a meta-analysis can overstate a benefit. Many methods try to correct this. A correction should at least do better than two trivial changes to the usual result: making its interval wider, and pulling its estimate towards "no effect" by a fixed amount. We tested one new method, AdaptShrink, and several established methods in this way.

**Methods:** We simulated meta-analyses in which the true effect was known, in 96 settings with 1000 repeats each. AdaptShrink combines three methods. We compared it with the usual random-effects method, with that method's interval widened, and with that estimate multiplied by {{f2(C("c"))}}, a number fixed on separate earlier simulations. The shrinking comparison was added after review of an earlier version.

**Results:** AdaptShrink's 95% intervals contained the true effect more often than the usual ones ({{pc(P("adaptshrink_auto","coverage"))}}% against {{pc(P("reml_hksj","coverage"))}}%), but simply widening the usual intervals to the same average width did as well ({{pc(P("reml_matched","coverage"))}}%). Its typical error was a little smaller than that of the usual estimate ({{f3(P("adaptshrink_auto","rmse"))}} against {{f3(P("reml_hksj","rmse"))}}), but larger than that of the shrunk estimate ({{f3(P("shrunk_reml_dev","rmse"))}}). The shrunk and widened usual result covered {{pc(P("shrunk_reml_dev","coverage"))}}% with narrower intervals. AdaptShrink had been given perfect information on each study's risk of bias; without it, coverage fell to {{pc(P("auto_blind","coverage"))}}%. Every established method in that comparison also had a larger error than the usual estimate shrunk, by a factor chosen from the same data, to the same average value. Two of our own versions of published methods sometimes returned extreme estimates, mostly when nearly every study was statistically significant; standard software did so less often.

**Conclusions:** We found no overall advantage of AdaptShrink over shrinking and widening the usual result, and it should not be used as a default method. Shrinking can work here because any bias in these simulations pushed results upwards and true effects were small or moderate, so it is a yardstick, not a recommended correction. Evaluations of bias corrections should report both comparisons.

**Keywords:** Meta-Analysis as Topic; Publication Bias; Computer Simulation; Models, Statistical; Selection Bias; heterogeneity; model averaging

**Abbreviations:** AS, AdaptShrink; DL, DerSimonian-Laird; HKSJ, Hartung-Knapp-Sidik-Jonkman; MCSE, Monte Carlo standard error; PET-PEESE, precision-effect test and precision-effect estimate with standard error; REML, restricted maximum likelihood; RMSE, root mean squared error; UBCMA, unified bias-calibrated meta-analysis.

## Introduction

Selective publication can exaggerate treatment benefit, as comparisons of regulatory submissions with journal reports have shown [@turner,rising]. Methods that try to adjust for it include trim-and-fill [@tfbio,tfjasa], regression on the standard error [@egger,stanley], selection models [@copas,vevea], an interval designed to be less sensitive to selection [@henmi], methods based on P values [@puni,punistar,pcurve] and Bayesian model averaging [@robma]. Trial registries have also been used to inform selection models and publication weights [@huang21,huang23]. Comparisons have found that no method performs best in all conditions and that several perform poorly when true effects vary between studies [@mcshane,carter,hong]. A limit meta-analysis, which shrinks study results according to small-study effects, has also been proposed [@limit], and in a comparison with preregistered multiple-laboratory replications three corrections did not substantively improve meta-analytic estimates [@kvarven].

A difficulty in judging a new adjustment is that two changes which use no information about bias can look like success. A wider interval covers the truth more often. An estimate moved towards zero is often less variable and, when bias is upward, less biased. We therefore asked whether AdaptShrink, a weighted average of adjusted estimates developed by the author, does anything that a widened and shrunk conventional result does not, and we applied the same test to established methods.

## Methods

Reporting follows the ADEMP structure [@morris]; a checklist is supplied. No protocol was registered.

### AdaptShrink

Each member method gives an estimate and a standard error s, taken as its interval half-width divided by 1.96. With m the median of the member estimates, weights are 1/(s^2 + (estimate - m)^2). The variance of the weighted mean is the sum of squared weights times s^2, divided by the squared sum of weights, plus the weighted variance of the members about the combined estimate (D^2). The half-width uses the t distribution with one degree of freedom fewer than the number of members. This resembles weighting with an allowance for disagreement between models [@buckland] but is a heuristic, not a derived sampling variance.

**AS-ensemble** combines UBCMA, PET-PEESE [@stanley] and trim-and-fill. **AS-calibrated** adds 2D to its half-width. **AS-gated** blends the REML result (weight 1 - g) with AS-calibrated (weight g), where g = t^2/(t^2 + 4) and t is the funnel-asymmetry statistic [@egger]. Estimates and half-widths are blended with the same weights. **AS-auto**, the version the method's description recommends, uses AS-calibrated when the DL [@dl] between-study standard deviation is below 0.2 and AS-gated otherwise. The constants 2, 4 and 0.2 were chosen on development simulations. When UBCMA fails, two members remain and the t multiplier rises from 4.30 to 12.7. Two other variants are defined in the supplement.

**UBCMA**, also the author's method, is a penalised likelihood model. A study's estimate follows a two-component normal mixture centred on the mean effect plus a shift for each of its risk-of-bias ratings, with between-study standard deviations tau1 and tau2 (tau2 larger). Its probability of being observed is a logistic function of its significance (a smooth step at z = 1.96), its standardised precision, the direction of its result (tanh(z/1.5)) and its ratings; the likelihood is divided by the expected value of this probability, computed by Gauss-Hermite quadrature. Normal penalties are placed on the mean (standard deviation 2.5), the rating shifts (0.75), the selection intercept and slopes (1), the rating terms in selection (0.75), tau1 (0.5), tau2 (1) and the weight of the first component (mean 0.8, standard deviation 0.2). The estimate maximises the penalised likelihood (five restarts, at most 60 iterations) and the interval is its 95% profile interval.

**What UBCMA was told.** The simulated studies carry three risk-of-bias indicators that shift their effects, and UBCMA, alone among the methods compared, receives them without error. No analyst has such ratings. After review we therefore repeated AS-auto with all ratings set to zero (all data sets) and with each rating wrong with probability 0.2 (first 100 repeats of each setting).

### Comparators

On all data sets: DL and REML [@reml] with HKSJ intervals [@hk,inthout] (scale factor not below 1), trim-and-fill with a fixed-effect centre and interval, PET-PEESE, Henmi-Copas, UBCMA, and our own code for a one-step selection model [@vevea], p-curve [@pcurve] and a conditional likelihood estimator of the p-uniform* type [@punistar]. PET-PEESE was weighted regression with inverse-variance weights and an estimated residual dispersion; the PEESE estimate was taken when the PET intercept differed from zero at two-sided P of 0.05 or less. Trim-and-fill, PET-PEESE, Henmi-Copas and the step model were checked against metafor [@metafor] or ordinary R regression on 300 data sets; the p-uniform*-type estimator did not agree closely with the related model checked. After review we added published software on the first 100 repeats of each setting: the step selection model in metafor (selmodel, cut at one-sided P = 0.025), p-uniform* in the puniform package (maximum likelihood) [@punistar], and trim-and-fill on a REML random-effects fit (metafor). The Copas-Shi selection model [@copas], as implemented in metasens with default settings [@schwarzer], was run on the first 25 repeats. Robust Bayesian meta-analysis [@robma] was not run.

### The two yardsticks

**Widening.** The REML estimate was kept and its half-width multiplied (i) by one factor per setting so that the mean width equals that of AS-auto, (ii) to equal AS-auto's width in each data set, or (iii) by one factor over all settings. These factors come from the evaluation data, so they are benchmarks, not procedures.

**Shrinking and widening.** The REML estimate was multiplied by c = {{f3(C("c"))}} and its half-width by f = {{f3(C("f"))}}. Both were taken only from the development simulations: c is the mean AS-auto estimate divided by the mean REML estimate and f the corresponding ratio of mean widths, with equal weight per setting. This comparator could be applied to any meta-analysis. We also examined a constant subtraction instead of a factor, a least-squares factor, and no widening. To test other methods we used one factor per method, chosen so that shrunk REML has the same average estimate as the method, with widths matched in each setting; this uses the evaluation data. Where the development simulations included the method, we repeated the test with factors fixed there. These comparisons were added after an independent review by an AI system; the rules for the constants were written down before they were computed, but after the reviewer's results on a subset had been seen.

### Data-generating mechanisms

Continuous outcomes had study standard errors uniform on 0.05 to 0.25 and normally distributed true effects with mean mu and standard deviation tau. Binary outcomes had two arms of 20 to 199 participants, control risk uniform on 0.1 to 0.5 and log odds ratios with 0.5 added to every cell. Three binary risk-of-bias indicators (probabilities 0.35, 0.28, 0.22) each added 0.10, 0.08 or 0.06 to a study's effect in settings with quality bias, and nothing otherwise. Selection was none; step (publication probability 1, 0.35 or 0.10 for one-sided P below 0.025, 0.025 to 0.05, or above); or a latent-variable rule called Copas here, in which a study is published if -0.2 + 0.12/SE + d > 0, with d equal to 0.9 times the hyperbolic tangent of the standardised residual plus independent normal noise with variance 0.19. The last is a heuristic, not the Copas-Shi likelihood. All bias was in one direction, upwards, which the one-sided methods are told.

The held-out settings used values not in development: continuous outcomes with mu 0 or 0.3, tau 0.05, 0.2 or 0.4 and 8 or 25 studies; binary outcomes with mu 0 or 0.5, tau 0.2 and 8 or 25 studies; each with three selection mechanisms, with and without quality bias (96 settings). In the main (amended) generator the number of studies is the number published: candidates are drawn until that many pass selection. In the original generator, also run, selection was often not applied to small data sets. The amended generator, the widening benchmarks, the number of repeats and the wording rules were written in a dated file before the 1000-repeat run, after a run of 11 repeats had been seen; the file has no external time stamp. The development simulations (144 settings) used the original generator. Seeds were numpy default_rng([{{SEED("main")}}, setting, repeat]) for the main generator and {{SEED("original")}} + {{SEED("step")}} x setting + repeat for the original generator and the settings without selection (settings and repeats numbered from 0).

### Performance measures and computing

Measures were mean bias, RMSE, coverage of 95% intervals, mean width and the interval score (width plus 40 times the distance by which the interval misses the truth; lower is better) [@gneiting], with equal weight per setting. RMSE is the square root of the mean over settings of the mean squared error. 1000 repeats give an MCSE of coverage of at most 1.6 percentage points in one setting and about 0.1 over all settings. Differences are paired on data sets where both methods gave a result. A difference was called material if above 1.96 MCSE and at least 2 points of coverage, or 0.005 in RMSE or interval score. Failed fits were excluded method by method.

Likelihoods were compiled for speed without changing optimisers or tolerances; UBCMA's loose optimiser tolerance means that its estimates differ slightly between implementations. Python 3.13.13 (numpy 2.4.6, scipy 1.17.1, pandas 2.3.3) and R 4.6.0 (metafor 5.0.1, puniform 0.2.8, metasens) were used. Refits with other ratings regenerated each data set from its recorded seed and reproduced the saved result before changing the ratings. An AI system (Claude, Anthropic) was used to check and correct code and to run analyses, and it reviewed an earlier version; the comparisons added after that review are identified above.

## Results

Correcting two programming errors in the author's earlier code (trim-and-fill and PET-PEESE, both members) greatly weakened the development results (Supplementary Table S1). All results below use the corrected code.

### Overall

AS-auto had less error than REML (RMSE difference {{f3(PR("adaptshrink_auto","reml_hksj","d_rmse"))}}, MCSE {{f4(PR("adaptshrink_auto","reml_hksj","d_rmse_mcse"))}}) and higher coverage, with intervals {{f1(P("adaptshrink_auto","width")/P("reml_hksj","width"))}} times as wide (Table 1, Figure 1).

**Table 1.** Held-out performance, 96 settings with 1000 repeats each, main generator. The last two rows are the yardsticks.

{{T_perf(["reml_hksj","dl_hksj","henmi_copas","trim_and_fill","pet_peese","ubcma","ubcma_blind","adaptshrink_ens","adaptshrink_ens_calib","adaptshrink_petgate","adaptshrink_solo","adaptshrink_auto","auto_blind","reml_matched","shrunk_reml_dev"])}}

![Dot plots of root mean squared error and coverage for the estimators in Table 1. The shrunk and widened random-effects estimate has the smallest error and coverage close to that of AdaptShrink-auto.](figures/review_figure1.png)

**Figure 1.** RMSE and coverage, main generator. The vertical lines mark AS-auto with true ratings.

### Widening

Whether AS-auto's coverage is more than width depends slightly on how REML is widened (Table 2). Matched in each setting, the widened REML interval covered as well as AS-auto with the same interval score; this was the comparison fixed in advance. With the same width in each data set, AS-auto's estimate added {{f1(100*W("re_same_width","d_cov"))}} points. With one factor for all settings, AS-auto covered {{f1(100*W("re_one_factor","d_cov"))}} points more but had a worse interval score. Under the rule fixed in advance, AS-auto gets no credit for coverage beyond widening.

**Table 2.** AS-auto minus widened REML (all data sets, both generators). Negative interval score differences favour AS-auto.

{{T_width()}}

### Shrinking and widening

REML multiplied by {{f2(C("c"))}} and widened had lower RMSE than AS-auto ({{f3(P("shrunk_reml_dev","rmse"))}} against {{f3(P("adaptshrink_auto","rmse"))}}), about the same coverage ({{pc(P("shrunk_reml_dev","coverage"))}}% against {{pc(P("adaptshrink_auto","coverage"))}}%), narrower intervals ({{f3(P("shrunk_reml_dev","width"))}} against {{f3(P("adaptshrink_auto","width"))}}) and a better interval score ({{f2(P("shrunk_reml_dev","score"))}} against {{f2(P("adaptshrink_auto","score"))}}) (Table 3). The RMSE result held for a constant subtraction, for the original generator, and for factors from 0.60 to 0.94 (supplement; the range uses the evaluation data). AS-auto had the lower RMSE in {{n(PR("adaptshrink_auto","shrunk_reml_dev","scenarios_a_lower_rmse"))}} of 96 settings.

**Table 3.** AS-auto against shifted or shrunk REML, main generator. All constants were fixed on the development simulations. Positive RMSE and interval score differences favour the REML comparator.

{{T_shrink()}}

### Risk-of-bias ratings

With no ratings, AS-auto's coverage fell from {{pc(P("adaptshrink_auto","coverage"))}}% to {{pc(P("auto_blind","coverage"))}}% (from {{pc(S("quality","moderate","adaptshrink_auto","coverage"))}}% to {{pc(S("quality","moderate","auto_blind","coverage"))}}% where quality bias was present), its mean width fell from {{f3(P("adaptshrink_auto","width"))}} to {{f3(P("auto_blind","width"))}}, and its RMSE rose slightly, to {{f3(P("auto_blind","rmse"))}}. A REML interval of the same width covered {{pc(P("reml_matched_blind","coverage"))}}%. Against the shrunk and widened REML result, AS-auto without ratings had {{sg3(PR("auto_blind","shrunk_reml_dev","d_rmse"))}} RMSE, {{sg1(100*PR("auto_blind","shrunk_reml_dev","d_cov"))}} points of coverage and {{sg3(PR("auto_blind","shrunk_reml_dev","d_score"))}} interval score. Ratings that were wrong one time in five gave coverage and RMSE between those with true and no ratings, but wider intervals than true ratings (mean width {{f3(P("auto_noisy","width",set="first100"))}} against {{f3(P("adaptshrink_auto","width",set="first100"))}}) (Table 4).

**Table 4.** Effect of the ratings given to UBCMA, first 100 repeats of each setting.

{{T_perf(["adaptshrink_auto","auto_noisy","auto_blind","ubcma","ubcma_noisy","ubcma_blind"], set="first100")}}

### The same test for other methods

Every method had a larger RMSE than REML shrunk to the same average estimate (Table 5). This includes published software for selection models, p-uniform* and Copas-Shi on the subsets. Factors fixed on the development simulations gave the same direction of result wherever they could be applied (Supplementary Table S5). The test is one-sided in an important sense: it shows that these methods did not use information about bias efficiently enough to beat a suitably chosen constant, not that a particular constant is known in practice.

**Table 5.** Each method (M) against REML shrunk by one factor to the same average estimate and widened to the same width in each setting, main generator. Positive differences favour shrunk REML. The factors use the evaluation data.

{{T_bench()}}

### By condition

AS-auto's RMSE was below that of the shrunk REML estimate only at tau 0.05 ({{f3(S("tau","0.05","adaptshrink_auto","rmse"))}} against {{f3(S("tau","0.05","shrunk_reml_dev","rmse"))}}) (Table 6). Its coverage was higher in some conditions, most clearly at a true effect of 0.5 ({{pc(S("mu","0.5","adaptshrink_auto","coverage"))}}% against {{pc(S("mu","0.5","shrunk_reml_dev","coverage"))}}%) and for binary outcomes ({{pc(S("outcome","logor","adaptshrink_auto","coverage"))}}% against {{pc(S("outcome","logor","shrunk_reml_dev","coverage"))}}%), and lower in others, notably at tau 0.4 ({{pc(S("tau","0.4","adaptshrink_auto","coverage"))}}% against {{pc(S("tau","0.4","shrunk_reml_dev","coverage"))}}%). These subgroup comparisons were not planned. With neither selection nor quality bias, AS-auto was worse than REML (RMSE {{f3(S("quality_mechanism","none|none","adaptshrink_auto","rmse"))}} against {{f3(S("quality_mechanism","none|none","reml_hksj","rmse"))}}).

**Table 6.** RMSE and coverage by condition, main generator.

{{T_strata()}}

### Comparators that failed

Our p-uniform*-type estimator had an RMSE of {{f2(BR("p_uniform_star","rmse"))}}, although its median absolute error was {{f3(BR("p_uniform_star","median_abs_error"))}}: {{n(BR("p_uniform_star","over_5"))}} estimates were wrong by more than 5 (largest {{n(BR("p_uniform_star","max_abs_error"))}}). Our step selection model had {{n(BR("vevea_hedges","over_5"))}} such estimates. Among data sets with errors above 1, {{pc(DG("p_uniform_star error over 1","share_at_most_1_nonsignificant"))}}% (p-uniform* type) and {{pc(DG("vevea_hedges error over 1","share_at_most_1_nonsignificant"))}}% (step model) had at most one non-significant study, against {{pc(DG("random sample","share_at_most_1_nonsignificant"))}}% of a random sample. Most of the others had at most one significant study. With one of the two kinds of study almost absent, the data carry little information about selection, the likelihood is nearly flat, and an unrestricted optimiser can run far from the data. These two estimators are therefore left out of Table 1, as is a variant of AdaptShrink built on them; their results are in the supplement and should not be read as results for the published methods. On the same data sets the puniform package had RMSE {{f3(P("puni_star","rmse",set="first100"))}} and the metafor selection model {{f3(P("selmodel","rmse",set="first100"))}}, the latter still with some extreme estimates. p-curve gave no estimate in {{pc(BR("p_curve","no_estimate"))}}% of data sets, having few or no usable significant studies, and it assumes no heterogeneity. Its RMSE where it did give one was {{f3(BR("p_curve","rmse"))}}, and it is also left out of Tables 1 and 5. Trim-and-fill's low coverage in Table 1 partly reflects its fixed-effect interval: the REML version covered {{pc(P("trimfill_re","coverage",set="first100"))}}% against {{pc(P("trim_and_fill","coverage",set="first100"))}}%.

On the same {{n(P("puni_star","data_sets",set="first100"))}} data sets, p-uniform* (puniform) had a better interval score than AS-auto ({{f2(P("puni_star","score",set="first100"))}} against {{f2(P("adaptshrink_auto","score",set="first100"))}}) with a slightly larger RMSE.

As a single worked example, Supplementary Table S10 applies several of the methods to the smaller trials of intravenous magnesium after myocardial infarction [@li], for comparison with two large trials [@isis4,magic]; it is not a test of accuracy.

## Discussion

AS-auto looked better than conventional random-effects meta-analysis: less error and much higher coverage. Neither advantage is clear once the yardsticks are applied. Its average coverage can be matched by widening alone, although at the same width in each data set its estimate added {{f1(100*W("re_same_width","d_cov"))}} points of coverage (Table 2), and its smaller error is less than a fixed shrinkage of the conventional estimate gives. Over all settings we found no material respect, as defined above, in which AS-auto did better than REML shrunk and widened by two numbers chosen on other simulations.

This does not make shrinkage a correction for publication bias. It helps here because any bias pushed estimates upwards and the true effects were between 0 and 0.5. With negative bias, or with large true effects, the same factor would do harm, and an analyst does not know which case applies. The point is narrower: a simulation in which a constant beats a method has not shown that the method learns from the data how much to correct. We suggest that evaluations of bias adjustments report a width-matched and a shrinkage-matched conventional estimate alongside the usual comparators. A limited PubMed search found comparisons of adjustment methods [@mcshane,hong] and model averaging across them [@robma] but no study requiring these two comparisons; this was not a systematic search and we do not claim priority.

The second lesson concerns information. AS-auto's coverage depended substantially on risk-of-bias ratings that were exactly right, which its comparators did not receive. The third concerns software: two of our own implementations produced extreme estimates that dominated their mean squared error, and two errors in familiar estimators had earlier made the combined method look much better than it was.

For practice, AdaptShrink should not be used as a default estimator. These simulations give no reason to prefer it, as a sensitivity analysis, to established methods run with tested software.

### Limitations

The author designed AdaptShrink and UBCMA, so this is not a neutral comparison, and no independent group has repeated it. The shrinkage yardstick, the analyses of ratings and the published-software comparators are post hoc. The constants of AdaptShrink and of the yardsticks come from simulations related to the evaluation. One generator family, two effect measures and one direction of bias were studied; true effects did not exceed 0.5 in the evaluation. The interval formulae are heuristic. Published software was run on subsets, with near-default settings and without the case-by-case checking an analyst would do. Robust Bayesian meta-analysis, a close relative of AdaptShrink, and limit meta-analysis were not included. Failed fits were excluded, so methods with failures were assessed on somewhat different data (common-set results are in the supplement). The dated design files have no external time stamp.

### Conclusions

In these simulations AdaptShrink did not do better than shrinking and widening the conventional estimate, and neither did the established methods tested in their RMSE against a matched shrinkage. Claims that an adjustment for publication bias improves on conventional meta-analysis should be tested against both yardsticks.

## Statements

**Reporting guideline:** ADEMP [@morris]; checklist supplied. PRISMA and CONSORT do not apply.

**Related publication:** UBCMA has been described before by the author [OWNER TO CONFIRM: citation, DOI and whether that article has been or needs to be corrected].

**Author contributions (CRediT):** Mahmood Ahmad: Conceptualization, Methodology, Software, Formal analysis, Writing - original draft, Writing - review and editing. [OWNER TO CONFIRM]

**Funding:** [OWNER TO CONFIRM]

**Competing interests:** The author is an editor of the journal to which this article is submitted and developed AdaptShrink and UBCMA. The author must have no role in its handling, peer review or editorial decision. [OWNER TO CONFIRM: exact editorial role and name of the independent handling editor]

**Ethics approval:** Not required: computer-generated data and published aggregate trial results only. [OWNER TO CONFIRM]

**Data and code availability:** Code, per-repeat results and the scripts that produce every table are supplied with the submission. The magnesium trial data used in the supplement come from the R package metadat and are exported by a supplied script. [OWNER TO CONFIRM: repository, DOI and licence]

**Use of artificial intelligence:** An AI system (Claude, Anthropic) was used to check and correct code, run analyses, review an earlier version and draft and revise the manuscript. [OWNER TO CONFIRM: that the author has reviewed the results and text and takes responsibility for them]

## References

{{REFERENCES}}
