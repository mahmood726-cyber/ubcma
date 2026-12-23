# Supplement

## S1. Variants of AdaptShrink

**AS-fast** applies the ensemble rule to our step selection model, our p-uniform*-type estimator and PET-PEESE, avoiding UBCMA. **AS-solo** is a positive-part James-Stein blend of the DL estimate and the PET intercept with a jackknife interval.

## S2. Development simulations and the effect of correcting two errors

Grid 1: 54 settings (mu 0, 0.2, 0.5; tau 0, 0.1, 0.3; 10 or 40 studies; three selection mechanisms), 80 repeats. Grid 2: 54 continuous settings (tau 0.1, 0.3, 0.5; 5 or 40 studies), 40 repeats. Grid 3: 36 binary settings (mu 0, 0.4, 0.8; tau 0.15, 0.4; 10 or 40 studies), 40 repeats. All had quality bias. The original composite criterion counted a setting for a method if its matched-coverage interval width (twice the 95th percentile of the absolute error) was not significantly larger than any comparator's and its coverage was at least 88%.

**Table S1.** Settings meeting the criterion (mean coverage), as first coded and after correction.

{{T_dev()}}

## S3. Constants of the shrinkage comparators

**Table S2.** Factors taken from the development simulations (equal weight per setting).

{{T_constants()}}

The primary comparator used c = {{f3(C("c"))}} and f = {{f3(C("f"))}}. The least-squares factor was {{f3(C("c_ls"))}}, the constant subtraction matching AS-auto's mean {{f3(C("shift_to_method"))}}, and the development bias of REML {{f3(C("shift_to_truth"))}}.

## S4. Original generator

**Table S3.** As Table 3, original generator.

{{T_perf(["reml_hksj","dl_hksj","henmi_copas","trim_and_fill","pet_peese","ubcma","ubcma_blind","adaptshrink_ens","adaptshrink_ens_calib","adaptshrink_petgate","adaptshrink_solo","adaptshrink_auto","auto_blind","reml_matched","shrunk_reml_dev"], gen="original")}}

**Table S4.** As Table 5, original generator.

{{T_shrink("original")}}

## S5. Arm with negative and large effects: all estimators

**Table S5.** 132 settings, 150 repeats each, by true mean effect. Frozen factors. RMSE, bias and coverage as in Table 9.

{{T_reverse_full()}}

**Table S5b.** Each method against REML shrunk and widened by the factors fixed for it in development, by true mean effect. Positive differences favour shrunk REML for RMSE and interval score, and the method for coverage.

{{T_reverse_pairs()}}

## S6. Sensitivity to the shrinkage factor

![Line graph of root mean squared error of the shrunk random-effects estimate against the shrinkage factor, with the AdaptShrink-auto value as a horizontal line.](figures/review_figure2.png)

**Figure S1.** RMSE of c times the REML estimate, main generator, overall and by true effect. This uses the evaluation data and is a sensitivity analysis. The horizontal line is AS-auto over all settings and is comparable with the solid curve only. Overall, factors up to 0.94 gave a smaller RMSE than AS-auto; at c = 0.96 it was {{f3(SN(0.96))}} against {{f3(P("adaptshrink_auto","rmse"))}}.

## S7. Published software and subsets

**Table S6.** First 100 repeats of each setting.

{{T_perf(["reml_hksj","shrunk_reml_dev","adaptshrink_auto","auto_blind","trim_and_fill","trimfill_re","vevea_hedges","selmodel","p_uniform_star","puni_star","limitmeta","henmi_copas","pet_peese"], set="first100")}}

**Table S7.** First 25 repeats of each setting, including Copas-Shi at default settings. Copas-Shi returned no result in {{n(CPF("failed"))}} of {{n(CPF("datasets"))}} data sets.

{{T_perf(["reml_hksj","shrunk_reml_dev","adaptshrink_auto","auto_blind","copas_shi"], set="first25")}}

**Table S8.** Data sets on which every method run on all data sets gave a result.

{{T_perf(["reml_hksj","henmi_copas","trim_and_fill","pet_peese","ubcma","adaptshrink_auto","auto_blind","shrunk_reml_dev"], set="common")}}

## S8. Comparators that failed

**Table S9.** Extreme estimates and missing results. "First100" rows allow comparison of our code with published software.

{{T_broken()}}

AS-fast, which uses two of these estimators, had RMSE {{f3(P("adaptshrink_fast","rmse"))}}, coverage {{pc(P("adaptshrink_fast","coverage"))}}% and mean width {{f2(P("adaptshrink_fast","width"))}}. Our step selection model had RMSE {{f3(P("vevea_hedges","rmse"))}} and coverage {{pc(P("vevea_hedges","coverage"))}}%; p-curve {{f3(P("p_curve","rmse"))}} and {{pc(P("p_curve","coverage"))}}%; the p-uniform*-type estimator {{f2(P("p_uniform_star","rmse"))}} and {{pc(P("p_uniform_star","coverage"))}}%. Counting a missing result as not covering, coverage was {{pc(FF("p_curve"))}}% for p-curve, {{pc(FF("p_uniform_star"))}}% for the p-uniform*-type estimator and {{pc(FF("ubcma"))}}% for UBCMA.

## S9. Failures of UBCMA inside AS-auto

UBCMA failed or gave an infinite interval in {{pc(INFO("ubcma_member_lost"))}}% of data sets; AS-auto's mean width was then {{f2(INFO("auto_mean_width_member_lost"))}} instead of {{f2(INFO("auto_mean_width_member_kept"))}}.

## S10. Magnesium after myocardial infarction

The {{n(MGM("k_small"))}} trials other than ISIS-4 and MAGIC ({{n(MGM("n_small"))}} participants) in a Cochrane review of intravenous magnesium [@li], with 0.5 added to every cell, were analysed; no risk-of-bias ratings were available to UBCMA. The review's trial data are used with Cochrane's permission; the author works for Cochrane (see Competing interests). ISIS-4 [@isis4] and MAGIC [@magic] together gave a log odds ratio of {{f2(MGM("mega_logor"))}} (standard error {{f3(MGM("mega_se"))}}). AS-auto moved the REML estimate from {{f2(MG("reml_hksj"))}} to {{f2(MG("adaptshrink_auto"))}}, still far from the large trials. This is one example, not a test of accuracy.

**Table S10.** Estimates for the smaller magnesium trials.

{{T_magnesium()}}

## S11. Reproduction and design files

Refitting every method on one repeat of each setting reproduced the saved estimates to rounding, apart from p-curve where no estimate exists. Every refit with altered ratings first reproduced the saved AS-auto result from the saved member estimates (largest difference below 1e-10). The 1000-repeat simulation itself was not run again.

SHA-256 of the design files:

- Held-out design (9 December 2026; file `DESIGN_AMENDMENT.md` in the code archive): `{{SHA("DESIGN_AMENDMENT.md")}}`
- Rules for the post-review yardsticks (12 December 2026; file `RULES.txt` in the code archive): `{{SHA("code/results/referee/RULES.txt")}}`

- Plan for the arm with negative and large effects, RoBMA and published software on all repeats (17 December 2026; file `RULES_17dec.md`; departures from it in `RULES_17dec_NOTES.md`): `{{SHA("RULES_17dec.md")}}`

These hashes identify the files; they do not prove when they were written.

## S12. Order of analyses

The development simulations came first. The held-out settings, the amended generator, the widening of REML to AdaptShrink's width and the wording rules followed on 9 December 2026. After a review of the then draft by an AI system, the shrunk comparators, the analyses of ratings and the published software on subsets were added under rules dated 12 December 2026, written after the reviewer's results on a subset had been seen. On 17 December 2026 limit meta-analysis, then the arm with negative and large effects and the widening check for every method were added, again after review by AI. No estimator or development constant was changed by any of these additions.

The amended generator, the widening of REML to AdaptShrink's width, the number of repeats and the wording rules were written in a dated, unregistered file before the 1000-repeat run, after a run of 11 repeats had been seen. That file named the widening matched in each setting as the comparison that decides whether coverage is more than width. Correcting two programming errors in the author's earlier code (trim-and-fill and PET-PEESE, both members of AdaptShrink) greatly weakened the development results (Table S1); all reported results use the corrected code. The arm with negative and large effects was planned with 250 repeats per setting; it was stopped on the clock, before any result was read, when 150 were complete.

**Stopped runs of published software (17 December 2026).** The plan of that date (`RULES_17dec.md`) also included two runs that were not completed. Neither was scored and neither contributes to any result; departures from the plan are recorded in `RULES_17dec_NOTES.md`.

- RoBMA 4.0.0 with package defaults, planned for up to the first 100 repeats of each setting, was started as one process and stopped after about nine minutes. Its saved output holds 10 data sets (the first repeat of 10 of the 96 settings).
- The extension of metafor selmodel, puniform, metafor trim-and-fill (REML) and metasens limit meta-analysis from 100 to all 1000 repeats was started and stopped after about three minutes, to free the processors for the other runs. The first three had saved 321 further data sets (repeats 101 to 103 of all 96 settings and 33 data sets of repeat 104); limit meta-analysis had saved none. Published software therefore stays on the first 100 repeats (Copas-Shi on the first 25).

## S13. Median absolute error, and AS-auto on the same data sets

**Table S11.** Added after review (17 December 2026), main settings. Each row uses the data sets on which the method and AS-auto both gave a result. Median absolute error is taken over all those data sets together; shrunk REML uses the method's matched factor of Table 1. RMSE as in the main text.

{{T_medae()}}
