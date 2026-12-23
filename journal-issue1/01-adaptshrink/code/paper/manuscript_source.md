# Two checks for publication-bias adjustments: does a method do better than widening, or shrinking, the usual estimate? A simulation study, with AdaptShrink as a worked case

Mahmood Ahmad

Royal Free Hospital, London, United Kingdom; Tahir Heart Institute, Rabwah, Pakistan

ORCID: 0000-0001-9107-3704

Correspondence: [OWNER TO CONFIRM: corresponding author e-mail]

## Abstract

**Background:** Publication bias can make a meta-analysis overstate a benefit. A method that corrects for it should do better than two trivial changes to the usual result: widening its interval, and pulling its estimate towards "no effect". We applied both checks to established methods and to one new method, AdaptShrink, as a worked case.

**Methods:** We simulated meta-analyses with a known true effect in 96 settings, 1000 repeats each. Each method was compared with the usual random-effects estimate widened to the method's interval width, and also multiplied by one number so that its average matched the method's. Published software was run on 100 repeats of each setting (Copas-Shi on 25); robust Bayesian meta-analysis was not evaluated. These numbers came from the same data, so they are yardsticks, not procedures; where possible the checks were repeated with numbers from separate simulations. In 132 further settings the true effect was negative or large. The checks are post hoc.

**Results:** In the main settings, no established method had a smaller root mean squared error (RMSE) than the shrunk usual estimate, with shrinkage matched on the evaluation data. Only the two forms of trim-and-fill covered the true effect at least 2 points more often than the widened usual interval, from a low level. AdaptShrink covered {{pc(P("adaptshrink_auto","coverage"))}}% against {{pc(P("reml_hksj","coverage"))}}% for the usual interval, but the widened interval covered {{pc(P("reml_matched","coverage"))}}%. Its RMSE, {{f3(P("adaptshrink_auto","rmse"))}}, was below the usual {{f3(P("reml_hksj","rmse"))}} and above the {{f3(P("shrunk_reml_dev","rmse"))}} of a shrunk estimate with factors taken from separate simulations (lower in {{n(PR("adaptshrink_auto","shrunk_reml_dev","scenarios_a_lower_rmse"))}} of 96 settings). With a true effect of -0.5, where bias pulled towards zero, its RMSE was below the shrunk estimate's ({{f3(RV("-0.5","adaptshrink_auto","rmse"))}} against {{f3(RV("-0.5","shrunk_reml_dev","rmse"))}}) but not below the usual one's ({{f3(RV("-0.5","reml_hksj","rmse"))}}). Without the perfect risk-of-bias information that only it was given, its main-setting coverage fell to {{pc(P("auto_blind","coverage"))}}%.

**Conclusions:** In the main settings, AdaptShrink showed no overall advantage over a shrunk and widened usual result, and should not be used as a default. The shrinkage check depends on the direction of bias: it is a yardstick, not a correction, and should be reported alongside settings where bias does not inflate the effect.

**Keywords:** Meta-Analysis as Topic; Publication Bias; Computer Simulation; Models, Statistical; Selection Bias; heterogeneity; model averaging

**Abbreviations:** AS, AdaptShrink; DL, DerSimonian-Laird; HKSJ, Hartung-Knapp-Sidik-Jonkman; MCSE, Monte Carlo standard error; PET-PEESE, precision-effect test and precision-effect estimate with standard error; REML, restricted maximum likelihood; RMSE, root mean squared error; UBCMA, unified bias-calibrated meta-analysis.

## Introduction

Selective publication can exaggerate treatment benefit, as comparisons of regulatory submissions with journal reports have shown [@turner,rising]. Methods that try to adjust for it include trim-and-fill [@tfbio,tfjasa], regression on the standard error [@egger,stanley], selection models [@copas,vevea], an interval designed to be less sensitive to selection [@henmi], methods based on P values [@puni,punistar,pcurve] and Bayesian model averaging [@robma]. Trial registries have also been used to inform selection models and publication weights [@huang21,huang23]. Comparisons have found that no method performs best in all conditions and that several perform poorly when true effects vary between studies [@mcshane,carter,hong]. A limit meta-analysis, which shrinks study results according to small-study effects, has also been proposed [@limit], and in a comparison with preregistered multiple-laboratory replications three corrections did not substantively improve meta-analytic estimates [@kvarven].

A difficulty in judging an adjustment is that two changes which use no information about bias can look like success. A wider interval covers the truth more often. An estimate moved towards zero is often less variable and, when bias is upward, less biased. We therefore asked, for established methods, whether each does anything that a widened and shrunk conventional result does not. We then asked the same of AdaptShrink, a weighted average of adjusted estimates developed by the author.

## Methods

Reporting follows the ADEMP structure [@morris]; a checklist is supplied. No protocol was registered.

All the comparisons with widened or shrunk estimates reported for established methods, the arm with negative and large effects, and the analyses of ratings are post hoc: they were specified after results on the main settings were known, in dated files with no external time stamp. Supplement S12 gives the order of all analyses.

### The two checks

**Widening.** The estimate from a random-effects meta-analysis (restricted maximum likelihood [@reml] with a Hartung-Knapp-Sidik-Jonkman interval [@hk,inthout], scale factor not below 1; called REML below) was kept, and its half-width was multiplied by one factor per setting so that the mean width equals that of the method being checked.

**Shrinking and widening.** In addition, the REML estimate was multiplied by one factor per method, chosen so that over all settings it has the same average estimate as the method. These factors and widths come from the evaluation data: they are benchmarks for the method, not procedures an analyst could use. Where the development simulations of AdaptShrink also ran the method, the check was repeated with a factor and a width factor fixed on those simulations.

### Methods checked

On all data sets we ran three methods in our own code: trim-and-fill [@tfbio,tfjasa] with a fixed-effect centre and interval, PET-PEESE [@stanley] and Henmi-Copas [@henmi]. Four methods in published software were run on the first 100 repeats of each setting only: the step selection model of metafor [@vevea,metafor] (selmodel, cut at one-sided P = 0.025), p-uniform* in the puniform package (maximum likelihood) [@punistar], trim-and-fill on a REML random-effects fit (metafor) and limit meta-analysis [@limit] (metasens, default settings). The Copas-Shi selection model [@copas], as implemented in metasens with default settings [@schwarzer], was too slow even for that and was run on the first 25 repeats of each setting. An extension of those four to all 1000 repeats was started and stopped early and is not used. {{ROBMA("methods")}} PET-PEESE was weighted regression with inverse-variance weights and an estimated residual dispersion; the PEESE estimate was taken when the PET intercept differed from zero at two-sided P of 0.05 or less. Trim-and-fill, PET-PEESE and Henmi-Copas were our code, checked against metafor or ordinary R regression on 300 data sets. We also wrote our own versions of a one-step selection model [@vevea], p-curve [@pcurve] and an estimator of the p-uniform* type [@punistar]; because these proved unreliable they are reported separately. DL [@dl] with an HKSJ interval was also run.

### The worked case: AdaptShrink and UBCMA

Each member method gives an estimate and a standard error s, taken as its interval half-width divided by 1.96. With m the median of the member estimates, weights are 1/(s^2 + (estimate - m)^2). The variance of the weighted mean is the sum of squared weights times s^2, divided by the squared sum of weights, plus the weighted variance of the members about the combined estimate (D^2). The half-width uses the t distribution with one degree of freedom fewer than the number of members. This resembles weighting with an allowance for disagreement between models [@buckland] but is a heuristic, not a derived sampling variance.

**AS-ensemble** combines UBCMA, PET-PEESE [@stanley] and trim-and-fill. **AS-calibrated** adds 2D to its half-width. **AS-gated** blends the REML result (weight 1 - g) with AS-calibrated (weight g), where g = t^2/(t^2 + 4) and t is the funnel-asymmetry statistic [@egger]. Estimates and half-widths are blended with the same weights. **AS-auto**, the version the method's description recommends, uses AS-calibrated when the DL [@dl] between-study standard deviation is below 0.2 and AS-gated otherwise. The constants 2, 4 and 0.2 were chosen on development simulations. When UBCMA fails, two members remain and the t multiplier rises from 4.30 to 12.7. Two other variants are defined in the supplement.

**UBCMA**, also the author's method, is a penalised likelihood model. A study's estimate follows a two-component normal mixture centred on the mean effect plus a shift for each of its risk-of-bias ratings, with between-study standard deviations tau1 and tau2 (tau2 larger). Its probability of being observed is a logistic function of its significance (a smooth step at z = 1.96), its standardised precision, the direction of its result (tanh(z/1.5)) and its ratings; the likelihood is divided by the expected value of this probability, computed by Gauss-Hermite quadrature. Normal penalties are placed on the mean (standard deviation 2.5), the rating shifts (0.75), the selection intercept and slopes (1), the rating terms in selection (0.75), tau1 (0.5), tau2 (1) and the weight of the first component (mean 0.8, standard deviation 0.2). The estimate maximises the penalised likelihood (five restarts, at most 60 iterations) and the interval is its 95% profile interval.

**What UBCMA was told.** The simulated studies carry three risk-of-bias indicators that shift their effects, and UBCMA, alone among the methods compared, receives them without error. No analyst has such ratings. We therefore also repeated AS-auto with all ratings set to zero (all data sets) and with each rating wrong with probability 0.2 (first 100 repeats of each setting).

### Data-generating mechanisms

Continuous outcomes had study standard errors uniform on 0.05 to 0.25 and normally distributed true effects with mean mu and standard deviation tau. Binary outcomes had two arms of 20 to 199 participants, control risk uniform on 0.1 to 0.5 and log odds ratios with 0.5 added to every cell. Three binary risk-of-bias indicators (probabilities 0.35, 0.28, 0.22) each added 0.10, 0.08 or 0.06 to a study's effect in settings with quality bias, and nothing otherwise. Selection was none; step (publication probability 1, 0.35 or 0.10 for one-sided P below 0.025, 0.025 to 0.05, or above); or a latent-variable rule called Copas here, in which a study is published if -0.2 + 0.12/SE + d > 0, with d equal to 0.9 times the hyperbolic tangent of the standardised residual plus independent normal noise with variance 0.19. The last is a heuristic, not the Copas-Shi likelihood. All bias was in one direction, upwards, which the one-sided methods are told.

The held-out settings used values not in development: continuous outcomes with mu 0 or 0.3, tau 0.05, 0.2 or 0.4 and 8 or 25 studies; binary outcomes with mu 0 or 0.5, tau 0.2 and 8 or 25 studies; each with three selection mechanisms, with and without quality bias (96 settings). In the main (amended) generator the number of studies is the number published: candidates are drawn until that many pass selection. In the original generator, also run, selection was often not applied to small data sets. The development simulations (144 settings) used the original generator. Seeds were numpy default_rng([{{SEED("main")}}, setting, repeat]) for the main generator and {{SEED("original")}} + {{SEED("step")}} x setting + repeat for the original generator and the settings without selection (settings and repeats numbered from 0).

**Arm with negative and large effects.** In the main settings every bias pushed estimates upwards and true effects were between 0 and 0.5. To see where the yardsticks fail, a further 132 settings kept the same selection and quality bias, favouring positive results, but used true mean effects of -0.5 and -0.3, so that bias pulled estimates towards zero, and 0.8 (continuous outcomes: -0.5, -0.3 or 0.8; binary outcomes: -0.5 or 0.8), with 150 repeats each (250 planned; the run was stopped on the clock when 150 repeats were complete, before any result was read, so stopping did not depend on results; Supplement S12). The shrinkage and width factors were the frozen ones from the development simulations.


### Performance measures and computing

Measures were mean bias, RMSE, coverage of 95% intervals, mean width and the interval score (width plus 40 times the distance by which the interval misses the truth; lower is better) [@gneiting], with equal weight per setting. RMSE is the square root of the mean over settings of the mean squared error. 1000 repeats give an MCSE of coverage of at most 1.6 percentage points in one setting and about 0.1 over all settings. The arm with negative and large effects had 150 repeats per setting. Differences are paired on data sets where both methods gave a result. A difference was called material if above 1.96 MCSE and at least 2 points of coverage, or 0.005 in RMSE or interval score. Failed fits were excluded method by method.

Likelihoods were compiled for speed without changing optimisers or tolerances; UBCMA's loose optimiser tolerance means that its estimates differ slightly between implementations. Python 3.13.13 (numpy 2.4.6, scipy 1.17.1, pandas 2.3.3) and R 4.6.0 (metafor 5.0.1, puniform 0.2.8, metasens{{ROBMA("version")}}) were used. Refits with other ratings regenerated each data set from its recorded seed and reproduced the saved result before changing the ratings. An AI system (Claude, Anthropic) was used to check and correct code and to run analyses, and to review an earlier version.

## Results

### Established methods against widened and shrunk REML

No established method had a smaller RMSE than REML shrunk to the same average estimate (Table 1). Against REML widened to the same width, {{JOIN(NM(lambda g: g("d_cov","widen_only") >= 0.02))}} covered at least 2 points more often, {{JOIN(NM(lambda g: g("d_cov","widen_only") <= -0.02))}} at least 2 points less often, and {{JOIN(NM(lambda g: -0.02 < g("d_cov","widen_only") < 0.02))}} within 2 points. The two that did better still covered only {{pc(B("trim_and_fill","method_coverage","widen_only"))}}% (fixed effect) and {{pc(B("trimfill_re","method_coverage","widen_only"))}}% (REML). None covered at least 2 points more often than REML both shrunk and widened. The step selection model's RMSE was inflated by a few extreme fits, but its median absolute error was also larger than that of its shrunk REML ({{f3(MD("selmodel","medae"))}} against {{f3(MD("selmodel","medae_shrunk"))}}). By median absolute error only Copas-Shi was below its shrunk REML, and only by {{f4(MD("copas_shi","medae_shrunk")-MD("copas_shi","medae"))}} (Supplementary Table S11). Published software was run on the first 100 repeats of each setting (Copas-Shi on the first 25); Table 1 gives the number of data sets used. The shrinkage check is one-sided: it shows that a method did not beat a suitably chosen constant, not that the method failed to use information about bias (the data do not test that mechanism) and not that any constant is known in practice.

**Table 1.** Each method (M) against REML widened to the same width in each setting, and against REML also shrunk to the same average estimate, main settings. Each row uses the data sets on which the method gave a result. The data sets differ between rows (our own code on all data sets, published software on the first 100 repeats of each setting, Copas-Shi on the first 25, each only where it gave a result), so coverage and RMSE are not directly comparable across rows; results on common data sets are in Supplementary Tables S6, S8 and S11. Positive RMSE differences favour shrunk REML. The factors use the evaluation data. REML widened has the RMSE of REML.

{{T_checks()}}

**Factors taken from separate simulations.** The development simulations had run AS-auto and its variants, UBCMA, trim-and-fill (fixed effect), PET-PEESE and Henmi-Copas. With both factors taken from those simulations, each of these again had a larger RMSE than shrunk REML, and none covered at least 2 points more often (Table 2). The published software had not been run in development, so for it only the matched check is available.

**Table 2.** Methods against shrunk and widened REML with both factors taken from the development simulations, main settings.

{{T_bench("dev_fixed")}}

### The worked case: AdaptShrink

All results use corrected code for trim-and-fill and PET-PEESE, both members (Supplement S12 and Table S1).

AS-auto had less error than REML (RMSE difference {{f3(PR("adaptshrink_auto","reml_hksj","d_rmse"))}}, MCSE {{f4(PR("adaptshrink_auto","reml_hksj","d_rmse_mcse"))}}) and higher coverage, with intervals {{f1(P("adaptshrink_auto","width")/P("reml_hksj","width"))}} times as wide (Table 3, Figure 1).

**Table 3.** Held-out performance, 96 settings with 1000 repeats each, main generator. The last two rows are the yardsticks.

{{T_perf(["reml_hksj","dl_hksj","henmi_copas","trim_and_fill","pet_peese","ubcma","ubcma_blind","adaptshrink_ens","adaptshrink_ens_calib","adaptshrink_petgate","adaptshrink_solo","adaptshrink_auto","auto_blind","reml_matched","shrunk_reml_dev"])}}

![Dot plots of root mean squared error and coverage for the estimators in Table 3. The shrunk and widened random-effects estimate has the smallest error and coverage close to that of AdaptShrink-auto.](figures/review_figure1.png)

**Figure 1.** RMSE and coverage, main generator. The vertical lines mark AS-auto with true ratings.

Whether AS-auto's coverage is more than width depends slightly on how REML is widened (Table 4). Matched in each setting, the widened REML interval covered as well as AS-auto with the same interval score; this was the primary widening comparison. With the same width in each data set, AS-auto's estimate added {{f1(100*W("re_same_width","d_cov"))}} points. With one factor for all settings, AS-auto covered {{f1(100*W("re_one_factor","d_cov"))}} points more but had a worse interval score. By the rule set for that comparison (Supplement S12), AS-auto gets no credit for coverage beyond widening.

**Table 4.** AS-auto minus widened REML (all data sets, both generators). Negative interval score differences favour AS-auto.

{{T_width()}}

REML multiplied by {{f2(C("c"))}} and widened had lower RMSE than AS-auto ({{f3(P("shrunk_reml_dev","rmse"))}} against {{f3(P("adaptshrink_auto","rmse"))}}), about the same coverage ({{pc(P("shrunk_reml_dev","coverage"))}}% against {{pc(P("adaptshrink_auto","coverage"))}}%), narrower intervals ({{f3(P("shrunk_reml_dev","width"))}} against {{f3(P("adaptshrink_auto","width"))}}) and a better interval score ({{f2(P("shrunk_reml_dev","score"))}} against {{f2(P("adaptshrink_auto","score"))}}) (Table 5). The RMSE result held for a constant subtraction, for the original generator, and for factors from 0.60 (the lowest tried) to 0.94 (supplement; the range uses the evaluation data). AS-auto had the lower RMSE in {{n(PR("adaptshrink_auto","shrunk_reml_dev","scenarios_a_lower_rmse"))}} of 96 settings.

**Table 5.** AS-auto against shifted or shrunk REML, main generator. All constants were taken from the development simulations. Positive RMSE and interval score differences favour the REML comparator.

{{T_shrink()}}

With factors matched to each variant from the evaluation data, every version of AS-auto and UBCMA had a larger RMSE than shrunk REML (Table 6).

**Table 6.** The two checks applied to the variants of AdaptShrink and UBCMA, main settings, as in Table 1.

{{T_checks("own")}}

**Risk-of-bias ratings.** With no ratings, AS-auto's coverage fell from {{pc(P("adaptshrink_auto","coverage"))}}% to {{pc(P("auto_blind","coverage"))}}% (from {{pc(S("quality","moderate","adaptshrink_auto","coverage"))}}% to {{pc(S("quality","moderate","auto_blind","coverage"))}}% where quality bias was present), its mean width fell from {{f3(P("adaptshrink_auto","width"))}} to {{f3(P("auto_blind","width"))}}, and its RMSE rose slightly, to {{f3(P("auto_blind","rmse"))}}. A REML interval of the same width covered {{pc(P("reml_matched_blind","coverage"))}}%. Against the shrunk and widened REML result, AS-auto without ratings had {{sg3(PR("auto_blind","shrunk_reml_dev","d_rmse"))}} RMSE, {{sg1(100*PR("auto_blind","shrunk_reml_dev","d_cov"))}} points of coverage and {{sg3(PR("auto_blind","shrunk_reml_dev","d_score"))}} interval score. Ratings that were wrong one time in five gave coverage and RMSE between those with true and no ratings, but wider intervals than true ratings (mean width {{f3(P("auto_noisy","width",set="first100"))}} against {{f3(P("adaptshrink_auto","width",set="first100"))}}) (Table 7).

**Table 7.** Effect of the ratings given to UBCMA, first 100 repeats of each setting.

{{T_perf(["adaptshrink_auto","auto_noisy","auto_blind","ubcma","ubcma_noisy","ubcma_blind"], set="first100")}}

**By condition.** AS-auto's RMSE was below that of the shrunk REML estimate only at tau 0.05 ({{f3(S("tau","0.05","adaptshrink_auto","rmse"))}} against {{f3(S("tau","0.05","shrunk_reml_dev","rmse"))}}) (Table 8). Its coverage was higher in some conditions, most clearly at a true effect of 0.5 ({{pc(S("mu","0.5","adaptshrink_auto","coverage"))}}% against {{pc(S("mu","0.5","shrunk_reml_dev","coverage"))}}%) and for binary outcomes ({{pc(S("outcome","logor","adaptshrink_auto","coverage"))}}% against {{pc(S("outcome","logor","shrunk_reml_dev","coverage"))}}%), and lower in others, notably at tau 0.4 ({{pc(S("tau","0.4","adaptshrink_auto","coverage"))}}% against {{pc(S("tau","0.4","shrunk_reml_dev","coverage"))}}%). In these settings a true effect of 0.5 occurred only with binary outcomes, so the contrasts for that effect and for binary outcomes rest partly on the same data sets. These subgroup comparisons were not planned. With neither selection nor quality bias, AS-auto was worse than REML (RMSE {{f3(S("quality_mechanism","none|none","adaptshrink_auto","rmse"))}} against {{f3(S("quality_mechanism","none|none","reml_hksj","rmse"))}}).

**Table 8.** RMSE and coverage by condition, main generator.

{{T_strata()}}

### Bias towards no effect, and larger effects

In these settings REML was still biased upwards (mean bias {{f3(RV("-0.5","reml_hksj","bias"))}}, {{f3(RV("-0.3","reml_hksj","bias"))}} and {{f3(RV("0.8","reml_hksj","bias"))}} at true effects of -0.5, -0.3 and 0.8), which for the negative effects means towards zero (Table 9). Shrinking added to that bias: shrunk and widened REML covered {{pc(RV("-0.5","shrunk_reml_dev","coverage"))}}% at -0.5 and {{pc(RV("-0.3","shrunk_reml_dev","coverage"))}}% at -0.3, against {{pc(RV("-0.5","reml_matched","coverage"))}}% and {{pc(RV("-0.3","reml_matched","coverage"))}}% for widened REML and {{pc(RV("-0.5","adaptshrink_auto","coverage"))}}% and {{pc(RV("-0.3","adaptshrink_auto","coverage"))}}% for AS-auto. Its RMSE was larger than AS-auto's at -0.5 ({{f3(RV("-0.5","shrunk_reml_dev","rmse"))}} against {{f3(RV("-0.5","adaptshrink_auto","rmse"))}}), about the same at -0.3 ({{f3(RV("-0.3","shrunk_reml_dev","rmse"))}} against {{f3(RV("-0.3","adaptshrink_auto","rmse"))}}) and smaller at 0.8 ({{f3(RV("0.8","shrunk_reml_dev","rmse"))}} against {{f3(RV("0.8","adaptshrink_auto","rmse"))}}), where the upward bias again inflates the effect. The widening check did not change: widened REML covered more often than AS-auto at all three effects, and AS-auto's RMSE was within 0.005 of REML's at each. With the other methods' own frozen factors, none had an RMSE at least 0.005 below its shrunk REML at any of the three effects (Supplementary Table S5b). Trim-and-fill (fixed effect) at -0.5 came closest, with a difference of {{f4(RP("-0.5","trim_and_fill","d_rmse"))}}, and covered {{f1(100*RP("-0.5","trim_and_fill","d_cov"))}} points more often than its shrunk REML, from a low level.

**Table 9.** Arm with negative and large true effects, by true mean effect. Frozen shrinkage and width factors; REML widened is matched to AS-auto's width in each setting.

{{T_reverse()}}

### Comparators that failed

Our p-uniform*-type estimator had an RMSE of {{f2(BR("p_uniform_star","rmse"))}}, although its median absolute error was {{f3(BR("p_uniform_star","median_abs_error"))}}: {{n(BR("p_uniform_star","over_5"))}} estimates were wrong by more than 5 (largest {{n(BR("p_uniform_star","max_abs_error"))}}). Our step selection model had {{n(BR("vevea_hedges","over_5"))}} such estimates. Among data sets with errors above 1, {{pc(DG("p_uniform_star error over 1","share_at_most_1_nonsignificant"))}}% (p-uniform* type) and {{pc(DG("vevea_hedges error over 1","share_at_most_1_nonsignificant"))}}% (step model) had at most one non-significant study, against {{pc(DG("random sample","share_at_most_1_nonsignificant"))}}% of a random sample. Most of the others had at most one significant study. With one of the two kinds of study almost absent, the data carry little information about selection, the likelihood is nearly flat, and an unrestricted optimiser can run far from the data. These two estimators are therefore left out of Table 3, as is a variant of AdaptShrink built on them; their results are in the supplement and should not be read as results for the published methods. On the first 100 repeats the puniform package had RMSE {{f3(P("puni_star","rmse",set="first100"))}} and the metafor selection model {{f3(P("selmodel","rmse",set="first100"))}}, the latter still with some extreme estimates. p-curve gave no estimate in {{pc(BR("p_curve","no_estimate"))}}% of data sets, having few or no usable significant studies, and it assumes no heterogeneity. Its RMSE where it did give one was {{f3(BR("p_curve","rmse"))}}, and it is also left out of Tables 1 to 3. Trim-and-fill's low coverage in Table 3 partly reflects its fixed-effect interval: the REML version covered {{pc(P("trimfill_re","coverage",set="first100"))}}% against {{pc(P("trim_and_fill","coverage",set="first100"))}}%.

As a single worked example, Supplementary Table S10 applies several of the methods to the smaller trials of intravenous magnesium after myocardial infarction [@li], for comparison with two large trials [@isis4,magic]; it is not a test of accuracy.

## Discussion

In these settings the established methods did little that two changes to the conventional result could not do. None had a smaller RMSE than a matched shrinkage, and only the two forms of trim-and-fill covered materially more often than widened REML, from a low level. A shrinkage matched on the evaluation data is a demanding benchmark rather than a procedure; where factors from separate simulations existed, they gave the same direction of result on RMSE.

This does not make shrinkage a correction for publication bias. It helps in the main settings because any bias pushed estimates upwards and the true effects were between 0 and 0.5. The arm with negative effects shows this: where bias pulled estimates towards zero, shrinking covered less often than widening and, at -0.5, had a larger error than AS-auto. An analyst does not know which case applies. The point of the check is narrower: a simulation in which a constant beats a method has not shown that the method learns from the data how much to correct. We suggest that evaluations of bias adjustments report a width-matched and a shrinkage-matched conventional estimate alongside the usual comparators, and include settings in which bias does not inflate the effect, where the shrinkage check is expected to fail. The shrinkage yardstick can be gamed by a constant that is itself tuned on the evaluation data, as our matched version is; the frozen-factor version, with factors fixed on separate simulations, is therefore the form we recommend, and the matched version is a demanding benchmark only. A limited PubMed search found comparisons of adjustment methods [@mcshane,hong] and model averaging across them [@robma] but no study requiring these two comparisons; this was not a systematic search and we do not claim priority.

AS-auto looked better than conventional random-effects meta-analysis in the main settings: less error and much higher coverage. Neither advantage is clear once the checks are applied. Its average coverage can be matched by widening alone, although at the same width in each data set its estimate added {{f1(100*W("re_same_width","d_cov"))}} points of coverage (Table 4), and its error is larger than that of a fixed shrinkage of the conventional estimate. Over the main settings we found no material respect, as defined above, in which AS-auto did better than REML shrunk and widened by two numbers chosen on other simulations. AdaptShrink should not be used as a default estimator. On the same data sets its RMSE was lower than that of each established method tested (Supplementary Table S11), but the shrunk conventional estimate did better still and p-uniform* had a better interval score, so this lower error does not show better correction of bias. We do not see grounds here to prefer it to established methods run with tested software.

The other lessons concern information and software. AS-auto's coverage depended substantially on risk-of-bias ratings that were exactly right, which its comparators did not receive. Two of our own implementations produced extreme estimates that dominated their mean squared error.

### Limitations

The author designed AdaptShrink and UBCMA, so the worked case is not a neutral comparison, and no independent group has repeated it. The checks on established methods are post hoc, and their main version takes its factors from the evaluation data. Frozen-factor versions exist only for the methods run on all data sets, not for the published-software methods. The reason for stopping the arm with negative and large effects at 150 repeats is recorded in Supplement S12 only and awaits the owner's confirmation (class H). The constants of AdaptShrink and the frozen factors come from simulations related to the evaluation. One generator family and two effect measures were studied, and selection always favoured positive results. The arm with negative and large effects was added post hoc and did not include the published software. The interval formulae of AdaptShrink are heuristic. Published software was run with near-default settings and without the case-by-case checking an analyst would do. {{ROBMA("limit")}} Failed fits were excluded, so methods with failures were assessed on somewhat different data (common-set results are in the supplement). The dated design files have no external time stamp, and there is no version-control record of them made before the results.

### Conclusions

An adjustment for publication bias should be asked to do more than a widened and a shrunk conventional estimate. In the main settings AdaptShrink did not, and on RMSE neither did the established methods tested. Because the shrinkage check favours bias in one direction, evaluations should include settings where bias does not inflate the effect.

## Statements

**Reporting guideline:** ADEMP [@morris]; checklist supplied. PRISMA and CONSORT do not apply.

**Related publication:** UBCMA has been described before by the author [OWNER TO CONFIRM: citation, DOI and whether that article has been or needs to be corrected].

**Author contributions (CRediT):** Mahmood Ahmad: Conceptualization, Methodology, Software, Formal analysis, Writing - original draft, Writing - review and editing. [OWNER TO CONFIRM]

**Funding:** [OWNER TO CONFIRM]

**Competing interests:** The author works for Cochrane [OWNER TO CONFIRM: role title]; the supplement analyses trial data from a Cochrane review [@li], used with Cochrane's permission. The author is an editor of the journal to which this article is submitted and developed AdaptShrink and UBCMA. The author must have no role in its handling, peer review or editorial decision. [OWNER TO CONFIRM: exact editorial role and name of the independent handling editor]

**Ethics approval:** Not required: computer-generated data and published aggregate trial results only. [OWNER TO CONFIRM]

**Data and code availability:** Code, the scripts that produce every table and summary result files are supplied with the submission. The per-repeat result files are too large for the public code repository; they are collected in a separate compressed archive, with a checksum list, that has not yet been deposited. The magnesium trial data used in the supplement come from the R package metadat and are exported by a supplied script. [OWNER TO CONFIRM: repository, DOI and licence]

**Use of artificial intelligence:** An AI system (Claude, Anthropic) was used to check and correct code, run analyses, review an earlier version and draft and revise the manuscript. [OWNER TO CONFIRM: that the author has reviewed the results and text and takes responsibility for them]

## References

{{REFERENCES}}
