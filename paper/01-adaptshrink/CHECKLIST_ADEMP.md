# ADEMP checklist (Morris, White, Crowther. Stat Med 2019;38:2074-2102)

| Item | Reported | Where / note |
|---|---|---|
| Aims defined | yes | Introduction; Methods |
| Data-generating mechanisms and parameters | yes | Methods, Data-generating mechanisms |
| Factors varied and how combined | yes | development grids and held-out grid, factorial as listed |
| Estimand | yes | mean of the true effects, mu |
| Methods compared, with software | yes | Methods: estimators, comparators, software |
| Performance measures defined | yes | bias, RMSE, coverage, width, convergence; MCIW0 and the field count for the development grids |
| Number of replicates | yes | stated for each grid; 1000 per scenario in the held-out run |
| Justification of number of replicates | yes | 1000 per scenario; MCSE of coverage about 0.1 points overall and (per-scenario MCSE not tabulated here); staged target fixed in DESIGN_AMENDMENT.md |
| Monte Carlo standard errors | partly | held-out bias, RMSE, coverage, interval score, paired differences, jackknife for width-matched; not development-grid counts |
| Seeds | yes | Methods, Software and seeds |
| Handling of non-convergence | yes | excluded; proportions reported |
| Code available | partly | supplementary files; no public repository yet |
| Software versions | yes | Methods |
| Pre-specified vs exploratory | partly | development grids are exploratory; held-out design, amended generator, comparators and wording rules fixed in a dated file before the 1000-replicate run (after the 11-replicate run was seen); not registered |
| Neutrality | no | the authors designed the method being evaluated; stated in Limitations |
| Limitations | yes | Discussion |
