# Reporting checklists: paper 02

Note on fit: STROBE was written for observational studies of participants. A cross-sectional analysis of registry records fits only some items (no participants, recruitment or follow-up); items that do not apply are omitted from the table below, and the one applicable item that is not met (13, flow of records) is marked NOT MET. ADEMP fits the simulation part well. Revised 22 December 2026 after section renumbering and relabelling of experiment groups.

## ADEMP (Morris, White, Crowther 2019) - simulation experiments

| Item | Reported where | Status |
|---|---|---|
| Aims | 2.4 Aims | Reported |
| Data-generating mechanisms (factors, levels, how varied) | 2.4, items 1-3 | Reported |
| Whether the design was fixed in advance | 2.2, 2.4 | Fixed-size and scrambled-weight experiments (groups 1-2): no protocol. Misspecification and estimated-size experiments (groups 3-4) designed after groups 1-2 results were known (stated, 2.4) |
| Estimand | 2.4 Estimand | Reported |
| Methods compared, with implementation | 2.4 Methods | Reported |
| Performance measures and definitions | 2.4 Performance measures | Reported |
| Number of replicates and justification | 2.4 | Counts reported; justification by Monte Carlo standard error only for misspecification and estimated-size experiments (Table 4, 5) |
| Monte Carlo uncertainty | Table 4 | Misspecification and estimated-size experiments only. Fixed-size experiments: no interval is given (too narrow; stated in 2.4 and Table 3) |
| Software, versions, seeds | 2.4, 2.5 | Reported; DuckDB version not recorded |
| Convergence / failures | Not applicable | Closed-form estimators; no failures |
| Code available | Statements | Supplied; no public deposit yet |

## STROBE (cross-sectional items relevant to a registry-record analysis)

| Item | Where | Status |
|---|---|---|
| 1 Title/abstract states design | Title, abstract | Partly ("feasibility study") |
| 2-3 Background, objectives | 1 | Reported |
| 5 Setting, dates | 2.2 | Snapshot date reported |
| 6 Eligibility / selection of records | 2.2 | Reported |
| 7-8 Variables, data sources | 2.2 | Reported |
| 9 Bias | 2.2, Limitations | Reported |
| 10 Study size | 3.1 | Reported (no a priori size) |
| 12 Statistical methods, missing data, sensitivity | 2.2, 3.1 | Reported; unreadable registry rows were not counted |
| 13 Numbers at each stage (flow) | 3.1 | NOT MET: no flow from registry to records (snapshot unavailable) |
| 14-16 Descriptive and main results | Table 1 | Reported |
| 19-21 Limitations, interpretation, generalisability | 4 | Reported |
| 22 Funding | Statements | To confirm |

## Round 2 update (2026-12-10)

| Item | Status |
|---|---|
| ADEMP: estimated-size experiments (group 4, 1,000 replicates, seed 20261211) | Reported (2.4, 3.5, Table 5); MCSE <= 0.002 |
| ADEMP: oracle comparisons identified as oracle | Reported (2.4, Limitations) |
| ADEMP: performance measure justification | Not justified in advance; stated (2.4, Limitations) |
| ADEMP: design fixed in advance | No; stated in Abstract, 2.2, Limitations |
| STROBE 12: interval for trial-level values | Added (3.1, seed 20261210) |
| STROBE 13: flow diagram | Still NOT MET (snapshot unavailable); stated in Limitations |
| STROBE 22 funding; competing interests | Placeholders for owner; editor role stated |
| Registration / protocol statement | Added ("None") |
