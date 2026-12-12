# Supplement to: Is a publication-bias adjustment more than a wider interval or a uniform shrinkage? Two simulation studies

## S1. Development of AdaptShrink and the effect of two coding errors

The first version of the code had a trim-and-fill implementation that imputed far too many studies and a PET-PEESE implementation whose standard errors ignored heterogeneity. Both are members of the ensemble. Development grids: grid 1, 54 scenarios, 80 replicates; grid 2, 54 continuous scenarios, 40 replicates; grid 3, 36 binary scenarios, 40 replicates. The composite criterion counted a scenario for a method if twice the 95th percentile of its absolute error was not significantly larger than that of any comparator and its coverage was at least 88%. Ties count in favour of the method, and the criterion uses the true value, so meeting it is not evidence of superiority.

Variants: AS-fast applies the ensemble rule to the step selection model, the p-uniform*-type estimator and PET-PEESE. AS-solo is a positive-part James-Stein blend of the DerSimonian-Laird estimate and the PET intercept with a jackknife interval.

**Table S1.** Scenarios meeting the criterion (mean coverage over scored scenarios), before and after correction.

{{T_dev()}}

## S2. Study 1: further results

**Table S2.** REML intervals against AS-auto, all 96 scenarios. Differences are first term minus second; coverage in points; negative interval-score differences favour the first term.

{{T_paired()}}

**Table S3.** By tau, number of studies and outcome, amended generator.

{{T_strata()}}

**Table S4.** Original generator (selection often absent for small k), 1000 replicates per scenario.

{{T_overall('original')}}

**Table S5.** Copas-Shi minus comparator, paired on the same data sets, mean over scenarios (MCSE).

{{T_copas_paired()}}

![Two panels of coverage and error for eight estimators by quality bias and selection rule.](figures/figureS1_heldout_strata.png)

**Figure S1.** Study 1, amended generator: coverage and RMSE by condition.

## S3. Magnesium illustration

Outcome death, log odds ratios with 0.5 added to every cell, signed so that benefit is in the favoured direction for one-sided methods. The {{n(MGM('k_small'))}} trials other than ISIS-4 and MAGIC included {{n(MGM('n_small'))}} participants; "smaller" is relative, as two of them enrolled more than 2000. The two large trials pooled by inverse variance gave {{f2(MGM('mega_logor'))}} (SE {{f3(MGM('mega_se'))}}). This is one example, not a test of accuracy; small-study differences need not be due to publication bias. Study-level data are not reproduced here.

**Table S6.** Log odds ratio and 95% interval from the smaller trials.

{{T_magnesium()}}

## S4. Study 2: network estimates

**Table S7.** Random-effects estimates against placebo (HbA1c percentage points) and the value after multiplying by 1 - 0.158(1 - λ). This shows the size of the adjustment; it is not a corrected estimate of any drug's effect. tau {{f2(NET('tau'))}}; I² {{n(100*NET('I2'))}}%; inconsistency between designs Q = {{f1(NET('Qb'))}} on {{n(NET('dfb'))}} degrees of freedom, P = {{f3(NET('pb'))}}.

{{T_network()}}

## S5. Study 2: supporting experiments with imposed inflation

In these experiments effects were multiplied by 1 + b and no study was removed, so selection was not simulated. In the first set, b = B(1 - λ) for all studies of a treatment (pattern A) or in proportion to study standard error (pattern B), 400 replicates, no heterogeneity; the internal funnel methods use each treatment's own placebo-controlled studies and could be applied to only some treatments. The measure is twice the 95th percentile of the absolute error, chosen without a protocol. These runs used two of the three contrasts of the single three-arm study.

**Table S8.** Change from unadjusted in twice the 95th percentile of absolute error (negative is better).

{{T_h2h()}}

**Table S9.** Correction size drawn from the registry trial bootstrap (post hoc; 1000 replicates); bias proportional to 1 - λ. RMSE, HbA1c percentage points. "True size" is an unattainable benchmark. These runs used two of the three contrasts of the three-arm study.

{{T_estimated()}}

**Table S10.** Known-size experiments under three bias patterns (2000 replicates), registry class weights and equal shrinkage, κ = 0.158. These runs used two of the three contrasts of the three-arm study.

{{T_misspec()}}

In a scrambled-weight control restricted to the eight classed treatments, the true assignment of λ beat the average permuted assignment by {{f3(SCR(0))}} (B = 0.15) and {{f3(SCR(1))}} (B = 0.30) on the Table S8 measure; a margin is expected because the same λ generated the bias.

## S6. Study 2: sensitivity of the registry gap

Applying the minimum of 8 per group to the trial-level data left five classes (κ {{f3(REC('per_trial','summary','pooled_clamped'))}}, signed {{f3(REC('per_trial','summary','pooled_signed'))}}). Adding sulfonylurea gave {{f3(PEER('per analysis rule >=8 plus SU','truncated'))}} counting every analysis and {{f3(PEER('per trial rule >=8 plus SU','truncated'))}} by trial. Counting every analysis, the slope of the gap on 1 - λ was {{f3(REC('per_analysis','summary','slope'))}} and the correlation {{f2(REC('per_analysis','summary','corr'))}} (permutation P = {{f2(CORR('perm_p'))}}; class bootstrap 95% interval {{f2(CORR('boot_ci',0))}} to {{f2(CORR('boot_ci',1))}}). By trial over the same seven classes they were {{f3(REC('per_trial_same_seven','slope'))}} and {{f2(REC('per_trial_same_seven','corr'))}}.

## S7. Study 2 selection simulation with the trial-level κ

**Table S11.** As Table 5 of the article with κ = 0.044.

{{T_selection('trial')}}

## S8. What was re-run for this article

All from saved inputs. Study 1: the summary tables were recomputed from the per-replicate files and were identical; {{n(REGEN('n'))}} data sets were regenerated from their seeds with REML results matching to rounding error; every estimator was refitted on one replicate of all 96 scenarios and matched the saved values to rounding error; the development-grid summaries and the magnesium analysis were recomputed and were identical. The 160,000-data-set simulation itself was not repeated. Study 2: the record summaries, the netmeta fit and all the simulations in the supplement were re-run and were identical. The AACT extraction and λ could not be re-run.

## S9. ADEMP checklist (Morris and colleagues)

| Item | Study 1 | Study 2 selection simulation |
|---|---|---|
| Aims | Does AS-auto improve on random effects, its members and widening? | Do registry class weights improve on equal shrinkage under selection? |
| Data-generating mechanisms | Methods 2.2 | Methods 2.3 |
| Estimand | Mean true effect | Nine placebo-relative mean differences |
| Methods | Methods 2.2 | Unadjusted, class-weighted and equal shrinkage at two κ values |
| Performance measures | Bias, RMSE, coverage, width, interval score, MCSEs | Bias, RMSE, MCSEs |
| Replicates | 1000 per scenario; coverage MCSE {{f1(100*MCSE_COV_MAX())}} points overall | 2000 per scenario |
| Failures | Excluded by method, proportions reported; also counted as non-coverage | None |
| Pre-specification | Partly (dated file, after an 11-replicate run) | Dated file written after all other results |
| Neutral comparison | No: the author designed the method | No: the author's own adjustment |

## S10. STROBE items for the registry analysis

| Item | Where |
|---|---|
| Design, setting, dates | Methods 2.3 (cross-sectional; AACT snapshot of 12 April 2026) |
| Participants (records) and eligibility | Methods 2.3; no flow diagram is possible because the snapshot was not available |
| Variables | Methods 2.3 |
| Bias | Limitations |
| Study size | All eligible records in the saved extraction |
| Statistical methods, sensitivity analyses | Methods 2.3; Section S6 |
| Main results, uncertainty | Results 3.2 |
| Limitations, generalisability | Discussion |
| Funding | Statements |
