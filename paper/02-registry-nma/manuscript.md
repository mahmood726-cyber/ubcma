# Can ClinicalTrials.gov set the size of a publication-bias correction in network meta-analysis? A feasibility study in type 2 diabetes

**Mahmood Ahmad**¹²

¹ Royal Free Hospital, London, United Kingdom
² Tahir Heart Institute, Rabwah, Pakistan

ORCID: 0000-0001-9107-3704 [OWNER TO CONFIRM: ORCID iD and affiliations; a second ORCID iD appears elsewhere in the author's files]. Correspondence: Mahmood Ahmad [OWNER TO CONFIRM: corresponding e-mail to publish].

**Article type:** Research methods (negative feasibility study).

**Keywords:** Network Meta-Analysis; Publication Bias; Registries; Clinical Trials as Topic; Computer Simulation; Diabetes Mellitus, Type 2 (terms chosen to match Medical Subject Headings).

## Abstract

**Background.** Networks of treatments often have few direct studies per comparison, which limits funnel-plot methods for publication bias. Trial registries record trials independently of publication, so they might supply an external correction. We examined whether ClinicalTrials.gov data can set the size of such a correction in network meta-analysis.

**Methods.** Cross-sectional analysis of saved registry records plus a simulation study; no protocol was written, and the trial-level analysis, the comparison with equal shrinkage and the estimated-size simulation were added after earlier results were known. For each glucose-lowering drug class, λ was the share of registered type 2 diabetes trials with posted results in the Aggregate Analysis of ClinicalTrials.gov (snapshot of 12 April 2026, not archived). λ counts ongoing, withdrawn and exempt trials as not posting, so it is not a reporting rate. The pooled relative gap κ in the mean absolute glycated haemoglobin (HbA1c) difference between registry results with and without a PubMed link was used to shrink each placebo-relative network estimate by the factor κ(1 − λ). The correction was evaluated by simulation on the geometry of a 26-study diabetes network. Effects were multiplied by an inflation factor in an assumed pattern and in two other patterns; no study was removed, so publication selection itself was not simulated. The correction was compared with equal shrinkage of all treatments, and with correction sizes drawn from the registry bootstrap distribution rather than set to the true inflation.

**Results.** Counting each outcome analysis (771 class-level records, 168 trials), κ was 0.158 (trial-resampling 95% interval 0.03 to 0.45). With one value per trial and class, κ over the same seven classes was 0.044 (0.00 to 0.40; signed 0.011, −0.18 to 0.38). With the true inflation known, the correction cut root mean squared error from 0.194 to 0.114 HbA1c percentage points at the stronger bias level, but equal shrinkage gave 0.117. When the correction size was drawn from the registry bootstrap distribution, the benefit was largely lost: with the stronger inflation (0.30) and no heterogeneity the error was 0.123 (record-level draws) or 0.141 (trial-level draws) against 0.195 unadjusted and 0.097 with the true size, and with no inflation it rose from 0.107 to 0.161 or 0.139. Class weights from the registry differed from equal shrinkage by at most 0.005 in every experiment.

**Conclusions.** In these data the registry did not give a dependable correction size: it depended on whether repeated analyses from one trial were counted separately, and its uncertainty removed most of the simulated gain. Class-specific weights added nothing over uniform shrinkage. The approach should not be used to adjust clinical estimates. The findings come from one network, one outcome, an unarchived registry snapshot and a simulation that did not model selection.

## 1. Introduction

Selective publication can exaggerate treatment benefit. Comparisons of regulatory submissions with the published literature have shown this for antidepressants and other drugs [11,12]. In network meta-analysis, several approaches exist for small-study effects and reporting bias: network meta-regression on study precision [4], selection models based on the Copas model extended to whole networks [5,6], other adjustment models [7], and structured risk-of-bias assessment [8]. Most draw on the published studies themselves or on assumptions elicited by the analyst. For pairwise meta-analysis, information from trial registries on unpublished trials has already been used to estimate a Copas selection model [9] and to weight published studies by the inverse of their estimated probability of publication [10]. We examined a simpler, aggregate use of registry data in a network; we did not implement or compare those methods. This paper is a negative feasibility report, not a proposal of a new method.

ClinicalTrials.gov offers a source outside the published studies. Its contents can be analysed through AACT [13]. United States rules require results of many trials to be posted there [14], although compliance has been incomplete [15]. A registry therefore holds two potentially useful quantities: how often trials of a drug class post results, and whether posted effects differ between trials that did and did not reach journals.

We asked three questions. First, do posted HbA1c effects differ between trials with and without a linked publication, and does that difference grow in classes where fewer trials post results? Second, if the difference is used as the size of a correction, when does the correction reduce error? Third, does weighting the correction by class add anything to shrinking all treatments equally?

## 2. Methods

### 2.1 Network

We used the 26-study network of glucose-lowering treatments described by Senn and colleagues [1] (`dat.senn2013`, R package metadat 1.6.0): ten treatments, outcome change in HbA1c (%). Random-effects estimates follow the graph-theoretical method [2] in netmeta [3]. The simulations use a Python implementation of the same method. As used in the study scripts, it receives two of the three contrasts of the single three-arm trial and so differs from netmeta by at most 0.0007 in estimates and standard errors; the network estimates in Table 2 are from netmeta and the difference affects only the simulations.

### 2.2 Registry quantities

Trials of type 2 diabetes were identified from the AACT conditions table and assigned to a drug class if any intervention name contained a class keyword. λ for a class was the number of such trials with a results-first-posted date divided by the number registered. No restriction was applied by trial status, completion date, phase or legal obligation to report, so λ also counts ongoing, withdrawn and exempt trials as not posting.

For the effect gap we took posted outcome analyses with an HbA1c title and a parameter type containing "mean difference", converted mmol/mol differences to percentage points (multiplying by 0.0915) and dropped absolute values above 5. A trial was "published" if AACT listed a PubMed identifier of reference type DERIVED or RESULT, and "unlinked" otherwise; unlinked does not mean unpublished. A trial with several interventions contributed to several classes. For class *c*, the relative gap was the mean absolute difference in published records divided by that in unlinked records, minus 1. The pooled gap κ was the mean over classes with at least 8 records in each group, weighted by the smaller group size, with negative gaps set to zero. We also fitted the gap against 1 − λ through the origin. A second version of the gap used the ratio of each difference to its standard error (taken from the posted confidence interval) in place of the difference. The study had no written protocol or registration; the minimum of 8 records, the weights and the truncation at zero were set in the analysis code, and we cannot show that they were chosen before the registry values were seen.

The first analysis counted each outcome analysis separately. After its results were known we repeated the calculation with one value per trial and class (the mean of its analyses) and resampled whole trials (2,000 bootstrap samples, seed 20261208) to express uncertainty for the record-level values. We later added sulfonylurea to the pooled value as a sensitivity check, applied the minimum of 8 per group to the trial-level data, and computed a trial-resampling interval for the trial-level values (2,000 samples, seed 20261210; a class with an empty cell in a resample is left out of that resample's pooled value). All of these additions are post hoc.

### 2.3 Correction

Each placebo-relative estimate *d* for treatment *t* was multiplied by 1 − κ(1 − λ). Benfluorex has no class in the extraction and was not adjusted. The correction changes the point estimate only; we do not propose an interval for it.

### 2.4 Simulation study

The study is reported using the aims, data-generating mechanisms, estimands, methods and performance measures framework [20]; a completed checklist is supplied.

**Aims.** To find when the correction reduces error, and whether class weighting matters.

**Data-generating mechanisms.** True placebo-relative effects were the fitted random-effects estimates. Each study contrast was drawn from a normal distribution with its observed standard error. Bias multiplied a treatment's true effect by 1 + *b*. Three groups of experiments were run.

1. Original experiments (400 replicates, seed 1, no between-study heterogeneity): *b* = B(1 − λ) with B = 0, 0.15, 0.263 or 0.30, either the same for all studies of a treatment (pattern A) or proportional to each study's standard error (pattern B).
2. Scrambled-weight control (300 replicates, 40 permutations, seed 1): λ values were permuted among treatments in the correction only.
3. Added experiments (2,000 replicates, seed 20261208): no bias; *b* proportional to 1 − λ (the assumed model); *b* equal for all classes; and *b* proportional to λ (the reverse ordering), each at B = 0.15 and 0.30 and scaled to the same average, with between-study standard deviation τ = 0 or 0.33 (the fitted value), drawn as arm-level deviations.

4. Estimated-size experiments (1,000 replicates, seed 20261211; post hoc): bias proportional to 1 − λ with B = 0, 0.15 or 0.30 and τ = 0 or 0.33. In each replicate the correction size κ was drawn at random from the 2,000 trial-bootstrap values of the registry estimate, at record level or at trial level (clamped at zero, seven classes), instead of being set to B. This represents a user who must take the size from the registry and carries its sampling uncertainty, but not other sources of error (class matching, linkage, the definition of λ), so it is optimistic.

In groups 1 and 3 the correction size is set to a fixed κ chosen from the registry before the simulation, and in the benchmark row of group 1 to the true B. These are oracle comparisons: they show the best case in which the size is right, not what a registry-based size would deliver.

**Estimand.** The nine placebo-relative mean differences.

**Methods.** Unadjusted estimates; registry correction with κ = 0.158; in the original experiments also the true B (an unattainable benchmark), κ = 0.263, κ = 0.5, and three adjustments computed from each treatment's own direct placebo-controlled studies: precision-effect test regression (PET, at least 3 studies) [16,17], trim and fill (at least 3) [18] and the Henmi–Copas point estimate, which equals the fixed-effect mean (at least 2) [19]. In the added experiments the comparator was equal shrinkage: every classed treatment multiplied by 1 − κ times the mean of (1 − λ).

**Performance measures.** In the original experiments, twice the 95th percentile of the absolute error, pooled over replicates and treatments, with the difference from the unadjusted analysis and a bootstrap interval (3,000 samples). This resamples treatment-by-replicate values as if independent, so the intervals are probably too narrow. The measure is unusual (it is the width that would contain 95% of errors if they were symmetric about zero) and is used here as a descriptive summary of one aspect of error; with no protocol we cannot show that it was chosen before the results were seen. In the added and estimated-size experiments, mean error in the direction of benefit (positive means benefit overstated) and root mean squared error (RMSE) with Monte Carlo standard error.

### 2.5 Software

Python 3.13.13, NumPy 2.4.6, SciPy 1.17.1, pandas 2.3.3, Matplotlib 3.10.9; R 4.6.0 with netmeta 3.5.0, meta 8.5.0 and metadat 1.6.0. The AACT extraction used DuckDB; its version was not recorded.

## 3. Results

### 3.1 Registry effect gap

The saved extraction held 771 class-level records from 168 trials (125 with a publication link, 43 without); 84 trials appeared under two or more classes, and one trial contributed up to 48 records to a single class. λ ranged from 0.20 (alpha-glucosidase inhibitors) to 0.48 (dipeptidyl peptidase-4 inhibitors).

With records counted singly, κ was 0.158, the through-origin slope 0.263 and the correlation between gap and 1 − λ across seven classes 0.50 (one-sided permutation p = 0.15; class bootstrap 95% interval −0.92 to 0.96). Resampling trials gave wide intervals: 0.03 to 0.45 for κ (which cannot fall below zero as defined), −0.08 to 0.43 for the signed weighted mean and −0.13 to 0.72 for the slope.

With one value per trial (post hoc), the signed weighted mean gap over the same seven classes was 0.011 (0.044 with negative gaps set to zero), the slope 0.013 and the correlation −0.57 (Table 1, Figure 1). At trial level two of those classes no longer met the minimum of 8 in each group (thiazolidinediones 11/7; alpha-glucosidase inhibitors 2/1). Applying the rule left five classes, with κ = 0.045 (signed 0.009) and a correlation of −0.25. The alpha-glucosidase class, which had the largest record-level gap (0.35), rested on two published trials and one unlinked trial. Including sulfonylurea, which had a large negative gap, changed the record-level κ from 0.158 to 0.155 (signed 0.157 to 0.144) and the signed trial-level value from 0.009 to −0.010. Resampling trials gave a 95% interval for the trial-level pooled value of 0.003 to 0.401 (clamped; point 0.044) and −0.175 to 0.382 (signed; point 0.011), against 0.029 to 0.452 and −0.090 to 0.437 for the record-level values under the same resampling (seed 20261210; the intervals quoted above, from seed 20261208 and a minimum-8 rule, differ slightly). The trial-level and record-level intervals overlap almost completely: the data cannot distinguish a gap near zero from one near 0.4.

**Table 1.** Mean absolute HbA1c difference (percentage points) in published and unlinked registry records, by drug class, counting each outcome analysis (left) or each trial once (right). Gap = published mean / unlinked mean − 1. n is given as published/unlinked. Abbreviations: AGI, alpha-glucosidase inhibitor; DPP4, dipeptidyl peptidase-4 inhibitor; GLP1, glucagon-like peptide-1 receptor agonist; SGLT2, sodium-glucose cotransporter-2 inhibitor; SU, sulfonylurea; TZD, thiazolidinedione. SU was excluded from the record-level pooled value (3 unlinked records).

| Class | λ | Records n | Means | Gap | Trials n | Means | Gap |
|---|---|---|---|---|---|---|---|
| Metformin | 0.40 | 101/21 | 0.45/0.42 | 0.08 | 41/10 | 0.42/0.40 | 0.06 |
| SGLT2 | 0.34 | 66/24 | 0.62/0.48 | 0.29 | 28/9 | 0.58/0.52 | 0.11 |
| DPP4 | 0.48 | 98/79 | 0.46/0.38 | 0.21 | 37/15 | 0.50/0.48 | 0.05 |
| GLP1 | 0.36 | 135/18 | 0.87/0.87 | 0.00 | 47/9 | 0.68/0.76 | −0.11 |
| TZD | 0.42 | 34/16 | 0.53/0.53 | −0.01 | 11/7 | 0.58/0.56 | 0.04 |
| Insulin | 0.36 | 69/14 | 0.39/0.39 | 0.00 | 41/11 | 0.33/0.36 | −0.08 |
| AGI | 0.20 | 10/48 | 0.47/0.35 | 0.35 | 2/1 | 0.31/0.35 | −0.12 |
| SU | 0.47 | 35/3 | 0.41/1.16 | −0.64 | 15/2 | 0.41/0.88 | −0.54 |

![Two scatter plots of the published-versus-unlinked gap against the share of trials without posted results, one point per drug class. With one record per analysis the fitted line rises (slope 0.26); with one record per trial the points scatter around zero and the line is flat (slope 0.01).](figures/figure1_registry_gap.png)

**Figure 1.** Relative gap in mean absolute HbA1c difference between published and unlinked trials, against 1 − λ. A, each outcome analysis counted separately. B, one value per trial and class. Labels give numbers published/unlinked; marker area grows with the smaller number. The line is the weighted least-squares fit through the origin to the seven blue classes; sulfonylurea (grey) is excluded. Abbreviations as in Table 1.

Two further analyses from the original extraction (the definition of a publication link, and the gap on the effect-to-standard-error scale) could not be re-run and are reported only as unverified saved output in Supplementary note S1; none of our conclusions rests on them.

### 3.2 The network with and without the correction

The network was heterogeneous (τ = 0.33, I² = 81%) and showed inconsistency between designs (Q = 22.5 on 7 degrees of freedom, p = 0.002), so its estimates should themselves be read cautiously. Applying κ = 0.158 would move estimates towards zero by up to 0.12 percentage points (Table 2). This illustrates the size of the adjustment; it is not a corrected estimate of any drug's effect.

**Table 2.** Random-effects estimates versus placebo (mean difference in HbA1c, percentage points, 95% confidence interval) and the value after multiplying by 1 − 0.158(1 − λ). No interval is given for the adjusted value.

| Treatment | Network estimate (95% CI) | Class | λ | Adjusted | Change |
|---|---|---|---|---|---|
| Rosiglitazone | −1.23 (−1.48 to −0.98) | TZD | 0.42 | −1.12 | 0.11 |
| Pioglitazone | −1.13 (−1.56 to −0.70) | TZD | 0.42 | −1.03 | 0.10 |
| Metformin | −1.13 (−1.43 to −0.82) | Metformin | 0.40 | −1.02 | 0.11 |
| Miglitol | −0.95 (−1.40 to −0.50) | AGI | 0.20 | −0.83 | 0.12 |
| Acarbose | −0.84 (−1.32 to −0.36) | AGI | 0.20 | −0.74 | 0.11 |
| Benfluorex | −0.73 (−1.29 to −0.17) | none | not used | −0.73 | 0.00 |
| Vildagliptin | −0.70 (−1.39 to −0.01) | DPP4 | 0.48 | −0.64 | 0.06 |
| Sitagliptin | −0.57 (−1.26 to 0.12) | DPP4 | 0.48 | −0.52 | 0.05 |
| Sulfonylurea | −0.42 (−0.89 to 0.06) | SU | 0.47 | −0.38 | 0.04 |

### 3.3 Simulations under the assumed model

When bias followed B(1 − λ), the registry correction with κ = 0.158 reduced the descriptive twice-95th-percentile error measure at B = 0.15 and above, and increased it when B was 0 (Table 3). Its close agreement with the true-B benchmark at B = 0.15 follows from the choice of B: 0.15 happens to be near 0.158. Adjustments computed within the network could be applied to only three of nine treatments (PET, trim and fill) or five (Henmi–Copas); PET increased error in every setting. These results compare a method that is told the correct form of the bias with methods that must estimate it, and should not be read as a general ranking. A pooled Egger-type test [16] used to decide whether to apply the correction was triggered in no more than 4% of replicates and so removed both the harm and the benefit. The original experiments also included B = 0.263, not shown in Table 3, where κ = 0.158 changed the error by −0.212 (pattern A) and −0.184 (pattern B). They also included a correction using each class's own truncated gap, which increased error at B = 0 (0.318) and B = 0.15 (0.104 and 0.144) and was weaker than the pooled value at B = 0.30 (−0.118 and −0.049, against −0.231 and −0.202).

**Table 3.** Original experiments: change from the unadjusted analysis in twice the 95th percentile of absolute error (HbA1c percentage points; negative values are better). Pattern A, constant bias per treatment; pattern B, bias proportional to study standard error. 400 replicates.

| Method | A, B=0 | A, B=0.15 | A, B=0.30 | B, B=0.15 | B, B=0.30 |
|---|---|---|---|---|---|
| True B (benchmark) | 0.000 | −0.118 | −0.306 | −0.097 | −0.222 |
| Registry κ = 0.158 | 0.053 | −0.119 | −0.231 | −0.098 | −0.202 |
| Registry κ = 0.263 | 0.145 | −0.071 | −0.308 | −0.036 | −0.235 |
| Fixed κ = 0.5 | 0.416 | 0.200 | −0.096 | 0.241 | 0.017 |
| PET | 0.680 | 0.641 | 0.577 | 0.604 | 0.480 |
| Trim and fill | 0.035 | 0.021 | 0.024 | 0.015 | −0.002 |
| Henmi–Copas point estimate | 0.020 | 0.002 | −0.004 | 0.004 | −0.008 |

### 3.4 Does class weighting matter?

In the scrambled-weight control as first run, permutation included benfluorex, whose placeholder value of 1 means "no correction". The true assignment then beat the scrambled average by 0.033 (B = 0.15) and 0.091 (B = 0.30). With permutation restricted to the eight classed treatments, the margins were 0.005 and 0.029. A margin in favour of the true assignment is expected here, because the same λ values generated the bias.

In the added experiments the registry correction and equal shrinkage were nearly indistinguishable (Table 4, Figure 2). Class weighting was slightly better when bias followed 1 − λ, slightly worse when it did not, and the differences were at most 0.005 in RMSE. Both reduced RMSE whenever bias was present. Without bias and without heterogeneity both increased RMSE; with τ = 0.33 both slightly reduced it despite adding bias, because shrinkage lowers variance.

**Table 4.** Added experiments: RMSE (HbA1c percentage points) over nine treatments, 2,000 replicates. Monte Carlo standard errors were 0.002 or less.

| Bias pattern | B | τ=0: unadjusted | τ=0: registry | τ=0: equal | τ=0.33: unadjusted | τ=0.33: registry | τ=0.33: equal |
|---|---|---|---|---|---|---|---|
| None | 0 | 0.105 | 0.130 | 0.128 | 0.261 | 0.254 | 0.253 |
| ∝ 1 − λ | 0.15 | 0.133 | 0.097 | 0.098 | 0.274 | 0.240 | 0.240 |
| ∝ 1 − λ | 0.30 | 0.194 | 0.114 | 0.117 | 0.309 | 0.248 | 0.249 |
| Equal | 0.15 | 0.131 | 0.099 | 0.098 | 0.273 | 0.241 | 0.240 |
| Equal | 0.30 | 0.190 | 0.113 | 0.113 | 0.307 | 0.248 | 0.247 |
| ∝ λ | 0.15 | 0.132 | 0.103 | 0.100 | 0.274 | 0.243 | 0.240 |
| ∝ λ | 0.30 | 0.190 | 0.122 | 0.117 | 0.307 | 0.252 | 0.249 |

![Two dot plots of root mean squared error for seven bias patterns, without and with heterogeneity. Registry-weighted correction and equal shrinkage nearly coincide in every row; both are below the unadjusted analysis when bias is present, and above it when there is no bias and no heterogeneity.](figures/figure2_rmse.png)

**Figure 2.** Root mean squared error of the nine placebo-relative estimates in the added experiments. A, no between-study heterogeneity. B, τ = 0.33. Rows give the bias pattern and B. Circles, unadjusted; squares, registry-weighted correction; triangles, equal shrinkage. Note the different horizontal scales.

### 3.5 Correction size estimated from the registry

The experiments above give the correction a size that is correct or nearly so. When the size was instead drawn from the registry bootstrap distribution (Table 5), the correction was worse than doing nothing without bias (RMSE 0.161 or 0.139 against 0.107 with no heterogeneity), helped little at B = 0.15 (0.125 or 0.116 against 0.133) and helped at B = 0.30 (0.123 or 0.141 against 0.195) but far less than the true size (0.097). Trial-level draws, with their lower centre, were close to unbiased at B = 0.15 (mean error 0.001) but left benefit overstated at B = 0.30 (mean error 0.067); record-level draws over-corrected at B = 0.15 (mean error −0.039). With heterogeneity (τ = 0.33) the correction was no better than unadjusted without bias (0.262 and 0.266 against 0.261) and reduced RMSE by 0.02 to 0.06 when bias was present, against 0.03 to 0.09 for the true size. Equal shrinkage with the same drawn sizes was within 0.003 of the registry-weighted version in every row. Drawn sizes were non-negative by construction (clamped gaps), so mean errors (in the result file round2_checks.csv) are shifted toward over-shrinkage when there is no bias.

**Table 5.** Estimated-size experiments (post hoc): RMSE (HbA1c percentage points) of the nine placebo-relative estimates, 1,000 replicates; Monte Carlo standard error 0.002 or less. Bias is proportional to 1 − λ with the stated B. "True size" shrinks by B(1 − λ), an unattainable benchmark. The two registry columns shrink by κ(1 − λ) with κ drawn at random from the trial bootstrap distribution of the record-level (mean of draws 0.209) or trial-level (0.135) clamped estimate.

| τ | B | Unadjusted | True size | Registry, record-level draws | Registry, trial-level draws |
|---|---|---|---|---|---|
| 0 | 0 | 0.107 | 0.107 | 0.161 | 0.139 |
| 0 | 0.15 | 0.133 | 0.098 | 0.125 | 0.116 |
| 0 | 0.30 | 0.195 | 0.097 | 0.123 | 0.141 |
| 0.33 | 0 | 0.261 | 0.261 | 0.266 | 0.262 |
| 0.33 | 0.15 | 0.270 | 0.238 | 0.245 | 0.249 |
| 0.33 | 0.30 | 0.308 | 0.223 | 0.248 | 0.264 |

## 4. Discussion

A correction whose size comes from outside the network is attractive where comparisons are sparse. Our results do not support using this one. The pooled gap that set its size was near zero once each trial was counted once, so the record-level value depended on trials that posted many analyses. This does not show that there is no difference between published and unlinked trials: the interval from resampling trials was wide and covered both zero and 0.4. A rise of the gap across classes, which motivated class weighting, was not established either. In simulation, class weights drawn from the registry gave almost the same error as one common shrinkage factor, which is expected when λ varies little among most classes (0.34 to 0.48 apart from one).

What the simulations with a known size show is limited and expected: if published effects are inflated by a given proportion, shrinking by a similar proportion reduces error, and shrinking when there is no inflation adds bias. The benchmark and fixed-κ comparisons are oracle comparisons (the correct size was supplied), so the good performance of κ = 0.158 at B = 0.15 reflects how B was chosen. The more relevant test is the estimated-size experiment: with the registry's own sampling uncertainty the benefit shrinks to a fraction of the oracle benefit at B = 0.30 and turns into harm when there is no bias. Whether the real inflation of published effects in diabetes trials is near 0, 0.15 or 0.30 is unknown, and the registry gap that was supposed to tell us was not informative.

Placed against the existing registry-informed methods [9,10], which use counts of unpublished registered trials in a Copas model or inverse-probability weights, our approach uses only an aggregate effect gap and a posting share and models no selection. Its failure here does not bear on those methods. This study cannot say whether such methods work in networks; it only reports that this simpler aggregate approach was not usable with these data.

### Limitations

- The AACT snapshot was not available when the analyses were checked (December 2026). λ, the record extraction and the alternative publication definitions were taken from saved files and code; only calculations downstream of those files were re-run.
- λ is the share of all registered trials with posted results. Because it includes ongoing, recently completed, withdrawn and legally exempt trials, it does not measure non-reporting.
- There was no protocol; several analysis choices and checks are post hoc.
- No simulation removed studies according to their results. The findings concern shrinkage of inflated effects, not recovery from a publication-selection process.
- The extraction disabled CSV quoting and skipped unreadable lines without counting them, so some registry rows may have been lost or mis-parsed.
- Keyword matching assigns a trial to a class when the drug is a comparator or background therapy. Absolute mean differences mix active- and placebo-controlled contrasts, doses and time points, and ignore direction.
- A missing PubMed link is a poor marker of non-publication.
- One network and one outcome were studied; it is heterogeneous and inconsistent. Simulated truths are its own estimates.
- The simulations ignore the correlation between the two contrasts of the three-arm study and treat bias as a multiple of the true effect.
- Most simulation comparisons supply the correct (oracle) or nearly correct correction size. The estimated-size experiment carries only the registry's sampling uncertainty, not errors of class matching, linkage or the definition of λ, and it draws sizes from a bootstrap distribution that is itself shaped by clamping at zero; it is therefore still optimistic for the registry method. The size of real selection-related inflation is unknown, so no setting of B can be called realistic.
- The oracle comparisons and fixed-κ settings (0.158, 0.263, 0.5) were set by us; their agreement with B = 0.15 does not validate the method.
- The "95th-percentile" performance measure is unusual and was not justified before the results were seen.
- Network selection models [5,6] and network meta-regression [4], the main published alternatives, were not run, so no claim is made about them.
- Exploratory registry analyses in other disease areas from our initial work could not be re-run and are not reported. Results in Supplementary note S1 could not be re-run and are unverified.
- No record-flow diagram from registry to analysed records can be given, because the snapshot was not available for re-extraction.
- The confidence intervals are from resampling trials within one extraction; they do not include extraction or classification error.

### Implications

Work that aims to use registries for this purpose would need to define the cohort of trials that were due to report, link publications by a validated method, analyse one prespecified effect per trial and comparison, and test the correction against bias patterns it does not assume.

## Statements

**Author contributions (CRediT).** Mahmood Ahmad: conceptualisation, methodology, software, formal analysis, data curation, writing (original draft), writing (review and editing). [OWNER TO CONFIRM: roles, and whether anyone else qualifies for authorship.]

**Funding.** None [OWNER TO CONFIRM].

**Competing interests.** DRAFT FOR OWNER TO CONFIRM: The author is an editor of the journal to which this article is submitted and has a role in its editorial board. The author had no role in the editorial handling of this manuscript, in the selection of reviewers or in the decision on publication; these were handled by an editor independent of the author. [OWNER TO CONFIRM: exact role and wording, name of the independent handling editor, and that this separation is in place. An earlier draft describes the role as "honorary member of the editorial board of Synthēsis (former Editor-in-Chief)".] The author has no financial interest in registries, software or drugs discussed [OWNER TO CONFIRM]. No other competing interests [OWNER TO CONFIRM].

**Ethics approval.** Not sought: the study used aggregate, publicly available trial-registry records and published network data, with no individual participant data [OWNER TO CONFIRM against institutional policy].

**Data availability.** The network data are in the R package metadat (`dat.senn2013`); a copy is in `code/data`. AACT is publicly available from the Clinical Trials Transformation Initiative. The extracted HbA1c records (`aact_hba1c_records.csv`, 771 rows), the λ values (`class_lambda.json`) and every result file cited here are in the code folder that accompanies this manuscript. The 12 April 2026 snapshot itself was not archived, so the extraction, λ and Supplementary note S1 cannot be regenerated from the deposit. [OWNER TO CONFIRM: deposit location and DOI.]

**Code availability.** Original and added analysis scripts (Python and R) accompany the manuscript; all numbers in the Results can be traced to a result file listed in the accompanying checks log. The source repository for the original work is public at https://github.com/mahmood726-cyber/ubcma [OWNER TO CONFIRM: that this is the intended repository, its licence, and an archived DOI before submission; the repository itself was not changed for this paper].

**Registration and protocol.** None. See Methods and Limitations.

**Use of artificial intelligence.** DRAFT FOR OWNER TO CONFIRM: An AI system (Claude, Anthropic) re-ran the analyses, wrote the added checks and simulations (including the trial-level interval and the estimated-size experiment), verified the references against Crossref and PubMed, identified errors in the earlier draft and revised the text over two rounds. The author reviewed and takes responsibility for the content. The earlier draft was also prepared with AI assistance [OWNER TO CONFIRM: tools used]. An AI system also carried out an internal pre-submission review and revision; this is not independent peer review [OWNER TO CONFIRM].

**Reporting guideline.** Simulation experiments follow the framework of Morris and colleagues [20]. The registry comparison is a cross-sectional analysis of records; relevant items of the STROBE statement [21] are listed in the accompanying checklist.

## Abbreviations

AACT, Aggregate Analysis of ClinicalTrials.gov; AGI, alpha-glucosidase inhibitor; CI, confidence interval; DPP4, dipeptidyl peptidase-4 inhibitor; GLP1, glucagon-like peptide-1 receptor agonist; HbA1c, glycated haemoglobin; PET, precision-effect test; RMSE, root mean squared error; SGLT2, sodium-glucose cotransporter-2 inhibitor; SU, sulfonylurea; TZD, thiazolidinedione.

## Supplementary note S1. Unverified saved output

These results come from files saved with the original extraction (`aact_kappa.json`, `aact_kappa_frozen.json`). The AACT snapshot of 12 April 2026 was not available, so we could not re-run the extraction and cannot verify them; they are not used for any conclusion. (i) The definition of a publication link mattered: κ = 0.35 and a correlation of −0.33 between gap and 1 − λ when "published" meant a sponsor-entered RESULT link, and κ = 0.12 and 0.73 when it meant an automatically DERIVED link. (ii) When the gap was computed on the ratio of effect to standard error, it was negative for metformin, SGLT2 and TZD and positive for DPP4, GLP1, insulin and AGI. A referee may reasonably ask for this note to be removed.

## References

1. Senn S, Gavini F, Magrez D, Scheen A. Issues in performing a network meta-analysis. Statistical Methods in Medical Research. 2013;22(2):169-189. doi:10.1177/0962280211432220. PMID: 22218368.
2. Rücker G. Network meta-analysis, electrical networks and graph theory. Research Synthesis Methods. 2012;3(4):312-324. doi:10.1002/jrsm.1058. PMID: 26053424.
3. Balduzzi S, Rücker G, Nikolakopoulou A, Papakonstantinou T, Salanti G, Efthimiou O, et al. netmeta: An R Package for Network Meta-Analysis Using Frequentist Methods. Journal of Statistical Software. 2023;106(2). doi:10.18637/jss.v106.i02.
4. Chaimani A, Salanti G. Using network meta-analysis to evaluate the existence of small-study effects in a network of interventions. Research Synthesis Methods. 2012;3(2):161-176. doi:10.1002/jrsm.57. PMID: 26062088.
5. Mavridis D, Sutton A, Cipriani A, Salanti G. A fully Bayesian application of the Copas selection model for publication bias extended to network meta-analysis. Statistics in Medicine. 2013;32(1):51-66. doi:10.1002/sim.5494. PMID: 22806991.
6. Mavridis D, Welton NJ, Sutton A, Salanti G. A selection model for accounting for publication bias in a full network meta-analysis. Statistics in Medicine. 2014;33(30):5399-5412. doi:10.1002/sim.6321. PMID: 25316006.
7. Trinquart L, Chatellier G, Ravaud P. Adjustment for reporting bias in network meta-analysis of antidepressant trials. BMC Medical Research Methodology. 2012;12(1):150. doi:10.1186/1471-2288-12-150. PMID: 23016799.
8. Chiocchia V, Nikolakopoulou A, Higgins JPT, Page MJ, Papakonstantinou T, Cipriani A, et al. ROB-MEN: a tool to assess risk of bias due to missing evidence in network meta-analysis. BMC Medicine. 2021;19(1):304. doi:10.1186/s12916-021-02166-3. PMID: 34809639.
9. Huang A, Komukai S, Friede T, Hattori S. Using clinical trial registries to inform Copas selection model for publication bias in meta-analysis. Research Synthesis Methods. 2021;12(5):658-673. doi:10.1002/jrsm.1506. PMID: 34169657.
10. Huang A, Morikawa K, Friede T, Hattori S. Adjusting for publication bias in meta-analysis via inverse probability weighting using clinical trial registries. Biometrics. 2023;79(3):2089-2102. doi:10.1111/biom.13822. PMID: 36602873.
11. Turner EH, Matthews AM, Linardatos E, Tell RA, Rosenthal R. Selective Publication of Antidepressant Trials and Its Influence on Apparent Efficacy. New England Journal of Medicine. 2008;358(3):252-260. doi:10.1056/nejmsa065779. PMID: 18199864.
12. Rising K, Bacchetti P, Bero L. Reporting Bias in Drug Trials Submitted to the Food and Drug Administration: Review of Publication and Presentation. PLoS Medicine. 2008;5(11):e217. doi:10.1371/journal.pmed.0050217. PMID: 19067477.
13. Tasneem A, Aberle L, Ananth H, Chakraborty S, Chiswell K, McCourt BJ, et al. The Database for Aggregate Analysis of ClinicalTrials.gov (AACT) and Subsequent Regrouping by Clinical Specialty. PLoS ONE. 2012;7(3):e33677. doi:10.1371/journal.pone.0033677. PMID: 22438982.
14. Zarin DA, Tse T, Williams RJ, Carr S. Trial Reporting in ClinicalTrials.gov — The Final Rule. New England Journal of Medicine. 2016;375(20):1998-2004. doi:10.1056/nejmsr1611785. PMID: 27635471.
15. Anderson ML, Chiswell K, Peterson ED, Tasneem A, Topping J, Califf RM. Compliance with Results Reporting at ClinicalTrials.gov. New England Journal of Medicine. 2015;372(11):1031-1039. doi:10.1056/nejmsa1409364. PMID: 25760355.
16. Egger M, Davey Smith G, Schneider M, Minder C. Bias in meta-analysis detected by a simple, graphical test. BMJ. 1997;315(7109):629-634. doi:10.1136/bmj.315.7109.629. PMID: 9310563.
17. Stanley TD, Doucouliagos H. Meta-regression approximations to reduce publication selection bias. Research Synthesis Methods. 2014;5(1):60-78. doi:10.1002/jrsm.1095. PMID: 26054026.
18. Duval S, Tweedie R. A Nonparametric “Trim and Fill” Method of Accounting for Publication Bias in Meta-Analysis. Journal of the American Statistical Association. 2000;95(449):89-98. doi:10.1080/01621459.2000.10473905.
19. Henmi M, Copas JB. Confidence intervals for random effects meta-analysis and robustness to publication bias. Statistics in Medicine. 2010;29(29):2969-2983. doi:10.1002/sim.4029. PMID: 20963748.
20. Morris TP, White IR, Crowther MJ. Using simulation studies to evaluate statistical methods. Statistics in Medicine. 2019;38(11):2074-2102. doi:10.1002/sim.8086. PMID: 30652356.
21. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP, et al. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) Statement: Guidelines for Reporting Observational Studies. PLoS Medicine. 2007;4(10):e296. doi:10.1371/journal.pmed.0040296. PMID: 17941714.
