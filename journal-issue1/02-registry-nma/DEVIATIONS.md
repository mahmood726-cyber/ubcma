# Deviations (real deviations only)

There was no protocol and no registration for this study (manuscript, Statements and Methods). So there is no pre-specified plan to deviate from. The following are post hoc steps and departures from the first body of work, listed so they are not mistaken for pre-specified analyses. Chronology is in SUPPLEMENT_analysis_history.md.

1. Trial-level analysis (one value per trial and class), minimum of 8 per group at trial level, and sulfonylurea sensitivity check: post hoc, added after the record-level results were known.
2. Misspecification experiments with equal shrinkage as comparator: designed after the fixed-size and scrambled-weight results were known.
3. Estimated-size experiments (correction size drawn from the registry bootstrap distribution): designed after the above (10 December 2026).
4. Trial-resampling intervals: two bootstrap seeds were used at different stages (20261208, 20261210); the manuscript reports 20261210 only.
5. Scrambled-weight control: the first version permuted benfluorex (placeholder lambda = 1); re-run restricted to the eight classed treatments. Both margins are reported.
6. Performance measure for the fixed-size experiments (twice the 95th percentile of absolute error): chosen without a protocol; no interval is given for it.
7. Python engine input: the simulations give the three-arm trial two of its three contrasts (difference from netmeta at most 0.0007); netmeta values are used for Table 2.
8. AACT snapshot not archived; extraction and lambda cannot be regenerated (H1). Analyses that depended only on that extraction and could not be re-run are not reported.
