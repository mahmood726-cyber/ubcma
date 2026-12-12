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

**Table S3.** As Table 1, original generator.

{{T_perf(["reml_hksj","dl_hksj","henmi_copas","trim_and_fill","pet_peese","ubcma","ubcma_blind","adaptshrink_ens","adaptshrink_ens_calib","adaptshrink_petgate","adaptshrink_solo","adaptshrink_auto","auto_blind","reml_matched","shrunk_reml_dev"], gen="original")}}

**Table S4.** As Table 3, original generator.

{{T_shrink("original")}}

## S5. Methods against shrunk REML with factors fixed in development

**Table S5.** Main generator. Both the shrinkage and the width factor come from the development simulations.

{{T_bench("dev_fixed")}}

## S6. Sensitivity to the shrinkage factor

![Line graph of root mean squared error of the shrunk random-effects estimate against the shrinkage factor, with the AdaptShrink-auto value as a horizontal line.](figures/review_figure2.png)

**Figure S1.** RMSE of c times the REML estimate, main generator, overall and by true effect. This uses the evaluation data and is a sensitivity analysis. The horizontal line is AS-auto over all settings and is comparable with the solid curve only. Overall, factors up to 0.94 gave a smaller RMSE than AS-auto; at c = 0.96 it was {{f3(SN(0.96))}} against {{f3(P("adaptshrink_auto","rmse"))}}.

## S7. Published software and subsets

**Table S6.** First 100 repeats of each setting.

{{T_perf(["reml_hksj","shrunk_reml_dev","adaptshrink_auto","auto_blind","trim_and_fill","trimfill_re","vevea_hedges","selmodel","p_uniform_star","puni_star","henmi_copas","pet_peese"], set="first100")}}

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

The {{n(MGM("k_small"))}} trials other than ISIS-4 and MAGIC ({{n(MGM("n_small"))}} participants) in a Cochrane review of intravenous magnesium [@li], with 0.5 added to every cell, were analysed; no risk-of-bias ratings were available to UBCMA. ISIS-4 [@isis4] and MAGIC [@magic] together gave a log odds ratio of {{f2(MGM("mega_logor"))}} (standard error {{f3(MGM("mega_se"))}}). AS-auto moved the REML estimate from {{f2(MG("reml_hksj"))}} to {{f2(MG("adaptshrink_auto"))}}, still far from the large trials. This is one example, not a test of accuracy.

**Table S10.** Estimates for the smaller magnesium trials.

{{T_magnesium()}}

## S11. Reproduction and design files

Refitting every method on one repeat of each setting reproduced the saved estimates to rounding, apart from p-curve where no estimate exists. Every refit with altered ratings first reproduced the saved AS-auto result from the saved member estimates (largest difference below 1e-10). The 1000-repeat simulation itself was not run again.

SHA-256 of the design files:

- Held-out design (9 December 2026; file `DESIGN_AMENDMENT.md` in the code archive): `{{SHA("DESIGN_AMENDMENT.md")}}`
- Rules for the post-review yardsticks (12 December 2026; file `RULES.txt` in the code archive): `{{SHA("code/results/referee/RULES.txt")}}`

These hashes identify the files; they do not prove when they were written.
