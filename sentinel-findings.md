# sentinel-findings.md

*Written by Sentinel — WARN-tier findings.*

## [WARN] P1-empty-dataframe-access
- **Location:** `nma/verify/codex_mahmood_nma.py:136`
- **Detail:** pattern matched: tau2 = float(scalars["tau2"].iloc[0])
- **Fix hint:** Guard with `if df.empty: return <sentinel>` or `if len(df) == 0: ...` immediately before the positional access, OR use `.iat[0]` / `.at[...]` with a prior existence check. If the file is a generator where this access is provably safe repo-wide, add `# sentinel:skip-file` near the top of the file.

- **Source:** MEMORY.md#top-5-cross-project-defects
- **When:** 2026-12-26T21:18:09.416662+00:00

## [WARN] P1-empty-dataframe-access
- **Location:** `truth-recovery-dta/make_dta_figures.py:120`
- **Detail:** pattern matched: vals.append(sub["mciw0_area"].iloc[0] if len(sub) else np.nan)
- **Fix hint:** Guard with `if df.empty: return <sentinel>` or `if len(df) == 0: ...` immediately before the positional access, OR use `.iat[0]` / `.at[...]` with a prior existence check. If the file is a generator where this access is provably safe repo-wide, add `# sentinel:skip-file` near the top of the file.

- **Source:** MEMORY.md#top-5-cross-project-defects
- **When:** 2026-12-26T21:18:09.420017+00:00

## [WARN] P1-empty-dataframe-access
- **Location:** `nma/test_nma.py:34`
- **Detail:** pattern matched: scal = pd.read_csv(REF / f"{tag}_scalars.csv").iloc[0]
- **Fix hint:** Guard with `if df.empty: return <sentinel>` or `if len(df) == 0: ...` immediately before the positional access, OR use `.iat[0]` / `.at[...]` with a prior existence check. If the file is a generator where this access is provably safe repo-wide, add `# sentinel:skip-file` near the top of the file.

- **Source:** MEMORY.md#top-5-cross-project-defects
- **When:** 2026-12-26T21:18:09.422380+00:00

## [WARN] P1-empty-dataframe-access
- **Location:** `nma/test_nma.py:49`
- **Detail:** pattern matched: scal = pd.read_csv(REF / f"{tag}_scalars.csv").iloc[0]
- **Fix hint:** Guard with `if df.empty: return <sentinel>` or `if len(df) == 0: ...` immediately before the positional access, OR use `.iat[0]` / `.at[...]` with a prior existence check. If the file is a generator where this access is provably safe repo-wide, add `# sentinel:skip-file` near the top of the file.

- **Source:** MEMORY.md#top-5-cross-project-defects
- **When:** 2026-12-26T21:18:09.422405+00:00

## [WARN] P1-empty-dataframe-access
- **Location:** `truth-recovery-dta/dta_bakeoff.py:458`
- **Detail:** pattern matched: hc_area = float(hc_area.iloc[0]) if len(hc_area) else None
- **Fix hint:** Guard with `if df.empty: return <sentinel>` or `if len(df) == 0: ...` immediately before the positional access, OR use `.iat[0]` / `.at[...]` with a prior existence check. If the file is a generator where this access is provably safe repo-wide, add `# sentinel:skip-file` near the top of the file.

- **Source:** MEMORY.md#top-5-cross-project-defects
- **When:** 2026-12-26T21:18:09.429047+00:00

## [WARN] P1-empty-dataframe-access
- **Location:** `truth-recovery/field_rescore_interval.py:167`
- **Detail:** pattern matched: nc = float(r.iloc[0]["raw_cov"]) if len(r) else float("nan")
- **Fix hint:** Guard with `if df.empty: return <sentinel>` or `if len(df) == 0: ...` immediately before the positional access, OR use `.iat[0]` / `.at[...]` with a prior existence check. If the file is a generator where this access is provably safe repo-wide, add `# sentinel:skip-file` near the top of the file.

- **Source:** MEMORY.md#top-5-cross-project-defects
- **When:** 2026-12-26T21:18:09.434598+00:00

## [WARN] P1-empty-dataframe-access
- **Location:** `nma/truth-recovery/nma_bakeoff.py:316`
- **Detail:** pattern matched: base_mciw = float(agg[agg["method"] == BASELINE]["mciw"].iloc[0])
- **Fix hint:** Guard with `if df.empty: return <sentinel>` or `if len(df) == 0: ...` immediately before the positional access, OR use `.iat[0]` / `.at[...]` with a prior existence check. If the file is a generator where this access is provably safe repo-wide, add `# sentinel:skip-file` near the top of the file.

- **Source:** MEMORY.md#top-5-cross-project-defects
- **When:** 2026-12-26T21:18:09.436678+00:00

## [WARN] P1-empty-dataframe-access
- **Location:** `truth-recovery/test_field_bakeoff.py:49`
- **Detail:** pattern matched: h = sc[sc.method == "adaptshrink_ens"].iloc[0]
- **Fix hint:** Guard with `if df.empty: return <sentinel>` or `if len(df) == 0: ...` immediately before the positional access, OR use `.iat[0]` / `.at[...]` with a prior existence check. If the file is a generator where this access is provably safe repo-wide, add `# sentinel:skip-file` near the top of the file.

- **Source:** MEMORY.md#top-5-cross-project-defects
- **When:** 2026-12-26T21:18:09.441721+00:00

## [WARN] P1-empty-dataframe-access
- **Location:** `truth-recovery/test_field_bakeoff.py:50`
- **Detail:** pattern matched: c = sc[sc.method == "copas"].iloc[0]
- **Fix hint:** Guard with `if df.empty: return <sentinel>` or `if len(df) == 0: ...` immediately before the positional access, OR use `.iat[0]` / `.at[...]` with a prior existence check. If the file is a generator where this access is provably safe repo-wide, add `# sentinel:skip-file` near the top of the file.

- **Source:** MEMORY.md#top-5-cross-project-defects
- **When:** 2026-12-26T21:18:09.441744+00:00

## [WARN] P1-empty-dataframe-access
- **Location:** `truth-recovery/test_field_bakeoff.py:59`
- **Detail:** pattern matched: v = pair[pair.comparator == "copas"].iloc[0]
- **Fix hint:** Guard with `if df.empty: return <sentinel>` or `if len(df) == 0: ...` immediately before the positional access, OR use `.iat[0]` / `.at[...]` with a prior existence check. If the file is a generator where this access is provably safe repo-wide, add `# sentinel:skip-file` near the top of the file.

- **Source:** MEMORY.md#top-5-cross-project-defects
- **When:** 2026-12-26T21:18:09.441762+00:00

## [WARN] P1-empty-dataframe-access
- **Location:** `truth-recovery/test_field_bakeoff.py:63`
- **Detail:** pattern matched: assert bool(dom.iloc[0]["dominates_field"]) is True
- **Fix hint:** Guard with `if df.empty: return <sentinel>` or `if len(df) == 0: ...` immediately before the positional access, OR use `.iat[0]` / `.at[...]` with a prior existence check. If the file is a generator where this access is provably safe repo-wide, add `# sentinel:skip-file` near the top of the file.

- **Source:** MEMORY.md#top-5-cross-project-defects
- **When:** 2026-12-26T21:18:09.441778+00:00

## [WARN] P1-empty-dataframe-access
- **Location:** `truth-recovery/test_field_bakeoff.py:64`
- **Detail:** pattern matched: assert int(dom.iloc[0]["n_loss"]) == 0
- **Fix hint:** Guard with `if df.empty: return <sentinel>` or `if len(df) == 0: ...` immediately before the positional access, OR use `.iat[0]` / `.at[...]` with a prior existence check. If the file is a generator where this access is provably safe repo-wide, add `# sentinel:skip-file` near the top of the file.

- **Source:** MEMORY.md#top-5-cross-project-defects
- **When:** 2026-12-26T21:18:09.441793+00:00

## [WARN] P1-empty-dataframe-access
- **Location:** `truth-recovery/test_field_bakeoff.py:71`
- **Detail:** pattern matched: v = pair[pair.comparator == "copas"].iloc[0]
- **Fix hint:** Guard with `if df.empty: return <sentinel>` or `if len(df) == 0: ...` immediately before the positional access, OR use `.iat[0]` / `.at[...]` with a prior existence check. If the file is a generator where this access is provably safe repo-wide, add `# sentinel:skip-file` near the top of the file.

- **Source:** MEMORY.md#top-5-cross-project-defects
- **When:** 2026-12-26T21:18:09.441807+00:00

## [WARN] P1-empty-dataframe-access
- **Location:** `truth-recovery/test_field_bakeoff.py:75`
- **Detail:** pattern matched: assert bool(dom.iloc[0]["dominates_field"]) is False
- **Fix hint:** Guard with `if df.empty: return <sentinel>` or `if len(df) == 0: ...` immediately before the positional access, OR use `.iat[0]` / `.at[...]` with a prior existence check. If the file is a generator where this access is provably safe repo-wide, add `# sentinel:skip-file` near the top of the file.

- **Source:** MEMORY.md#top-5-cross-project-defects
- **When:** 2026-12-26T21:18:09.441822+00:00

## [WARN] P1-empty-dataframe-access
- **Location:** `truth-recovery/test_field_bakeoff.py:76`
- **Detail:** pattern matched: assert "copas" in dom.iloc[0]["loses_to"]
- **Fix hint:** Guard with `if df.empty: return <sentinel>` or `if len(df) == 0: ...` immediately before the positional access, OR use `.iat[0]` / `.at[...]` with a prior existence check. If the file is a generator where this access is provably safe repo-wide, add `# sentinel:skip-file` near the top of the file.

- **Source:** MEMORY.md#top-5-cross-project-defects
- **When:** 2026-12-26T21:18:09.441836+00:00

## [WARN] P1-empty-dataframe-access
- **Location:** `truth-recovery/matched_coverage_bakeoff.py:351`
- **Detail:** pattern matched: hc0 = float(hc0.iloc[0]) if len(hc0) else None
- **Fix hint:** Guard with `if df.empty: return <sentinel>` or `if len(df) == 0: ...` immediately before the positional access, OR use `.iat[0]` / `.at[...]` with a prior existence check. If the file is a generator where this access is provably safe repo-wide, add `# sentinel:skip-file` near the top of the file.

- **Source:** MEMORY.md#top-5-cross-project-defects
- **When:** 2026-12-26T21:18:09.444863+00:00

## [WARN] P1-empty-dataframe-access
- **Location:** `nma/reference/test_netmeta_parity.py:53`
- **Detail:** pattern matched: scal = pd.read_csv(REF / f"{tag}_scalars.csv").iloc[0]
- **Fix hint:** Guard with `if df.empty: return <sentinel>` or `if len(df) == 0: ...` immediately before the positional access, OR use `.iat[0]` / `.at[...]` with a prior existence check. If the file is a generator where this access is provably safe repo-wide, add `# sentinel:skip-file` near the top of the file.

- **Source:** MEMORY.md#top-5-cross-project-defects
- **When:** 2026-12-26T21:18:09.451934+00:00

## [WARN] P1-empty-dataframe-access
- **Location:** `scripts/reproduce_paper_results.py:110`
- **Detail:** pattern matched: return float(overall.loc[overall.method == method, "coverage"].iloc[0])
- **Fix hint:** Guard with `if df.empty: return <sentinel>` or `if len(df) == 0: ...` immediately before the positional access, OR use `.iat[0]` / `.at[...]` with a prior existence check. If the file is a generator where this access is provably safe repo-wide, add `# sentinel:skip-file` near the top of the file.

- **Source:** MEMORY.md#top-5-cross-project-defects
- **When:** 2026-12-26T21:18:09.454533+00:00

## [WARN] P1-empty-dataframe-access
- **Location:** `scripts/reproduce_paper_results.py:113`
- **Detail:** pattern matched: return float(overall.loc[overall.method == method, "rmse"].iloc[0])
- **Fix hint:** Guard with `if df.empty: return <sentinel>` or `if len(df) == 0: ...` immediately before the positional access, OR use `.iat[0]` / `.at[...]` with a prior existence check. If the file is a generator where this access is provably safe repo-wide, add `# sentinel:skip-file` near the top of the file.

- **Source:** MEMORY.md#top-5-cross-project-defects
- **When:** 2026-12-26T21:18:09.454556+00:00

## [WARN] P1-empty-dataframe-access
- **Location:** `scripts/reproduce_paper_results.py:118`
- **Detail:** pattern matched: return float(worst.loc[worst.method == method, "coverage"].iloc[0])
- **Fix hint:** Guard with `if df.empty: return <sentinel>` or `if len(df) == 0: ...` immediately before the positional access, OR use `.iat[0]` / `.at[...]` with a prior existence check. If the file is a generator where this access is provably safe repo-wide, add `# sentinel:skip-file` near the top of the file.

- **Source:** MEMORY.md#top-5-cross-project-defects
- **When:** 2026-12-26T21:18:09.454570+00:00

## [WARN] P1-empty-dataframe-access
- **Location:** `truth-recovery-dta/make_phase2_scoreboard.py:97`
- **Detail:** pattern matched: r = g.iloc[0]
- **Fix hint:** Guard with `if df.empty: return <sentinel>` or `if len(df) == 0: ...` immediately before the positional access, OR use `.iat[0]` / `.at[...]` with a prior existence check. If the file is a generator where this access is provably safe repo-wide, add `# sentinel:skip-file` near the top of the file.

- **Source:** MEMORY.md#top-5-cross-project-defects
- **When:** 2026-12-26T21:18:09.455220+00:00

## [WARN] P1-empty-dataframe-access
- **Location:** `truth-recovery-dta/make_phase2_scoreboard.py:288`
- **Detail:** pattern matched: cov = float(g["raw_cov"].iloc[0])
- **Fix hint:** Guard with `if df.empty: return <sentinel>` or `if len(df) == 0: ...` immediately before the positional access, OR use `.iat[0]` / `.at[...]` with a prior existence check. If the file is a generator where this access is provably safe repo-wide, add `# sentinel:skip-file` near the top of the file.

- **Source:** MEMORY.md#top-5-cross-project-defects
- **When:** 2026-12-26T21:18:09.455335+00:00

## [WARN] P1-claim-grounding
- **Location:** `paper/manuscript.md:297`
- **Detail:** document states 1 quantitative effect claim(s) (e.g. 'p < 0.0') but carries no resolvable source identifier (DOI/PMID/NCT/URL) anywhere - the claims are ungrounded.
- **Fix hint:** add the DOI/PMID/NCT of the source each effect estimate comes from, or run the Overmind claim-grounding witness (overmind ground) to bind each claim to a corpus record
- **Source:** F:\e156\docs\assurance-standard.md#1-citation-verification
- **When:** 2026-12-26T21:18:10.146294+00:00

## [WARN] P1-claim-grounding
- **Location:** `truth-recovery-dta/REPORT_DTA.md:28`
- **Detail:** document states 4 quantitative effect claim(s) (e.g. 'p < 0.1') but carries no resolvable source identifier (DOI/PMID/NCT/URL) anywhere - the claims are ungrounded.
- **Fix hint:** add the DOI/PMID/NCT of the source each effect estimate comes from, or run the Overmind claim-grounding witness (overmind ground) to bind each claim to a corpus record
- **Source:** F:\e156\docs\assurance-standard.md#1-citation-verification
- **When:** 2026-12-26T21:18:10.146294+00:00

## [WARN] P1-claim-grounding
- **Location:** `truth-recovery/REALHC_REPORT.md:54`
- **Detail:** document states 1 quantitative effect claim(s) (e.g. 'P=0.9') but carries no resolvable source identifier (DOI/PMID/NCT/URL) anywhere - the claims are ungrounded.
- **Fix hint:** add the DOI/PMID/NCT of the source each effect estimate comes from, or run the Overmind claim-grounding witness (overmind ground) to bind each claim to a corpus record
- **Source:** F:\e156\docs\assurance-standard.md#1-citation-verification
- **When:** 2026-12-26T21:18:10.146294+00:00

## [WARN] P1-claim-grounding
- **Location:** `truth-recovery/REPORT_MATCHED_COVERAGE.md:179`
- **Detail:** document states 1 quantitative effect claim(s) (e.g. 'P=0.9') but carries no resolvable source identifier (DOI/PMID/NCT/URL) anywhere - the claims are ungrounded.
- **Fix hint:** add the DOI/PMID/NCT of the source each effect estimate comes from, or run the Overmind claim-grounding witness (overmind ground) to bind each claim to a corpus record
- **Source:** F:\e156\docs\assurance-standard.md#1-citation-verification
- **When:** 2026-12-26T21:18:10.146294+00:00

## [WARN] P1-module-stdout-reassign
- **Location:** `truth-recovery-dta/make_phase2_scoreboard.py:25`
- **Detail:** module-level `sys.stdout = io.TextIOWrapper(...)` without a `"pytest" not in sys.modules` guard — will corrupt pytest's I/O capture when imported
- **Fix hint:** Add `and "pytest" not in sys.modules` to the enclosing `if sys.platform == "win32":` condition, or move the reassignment inside a function called from main()
- **Source:** lessons.md#python-module--test-collection-traps  (Module-level sys.stdout reassignment kills pytest capture, 2026-04-16)
- **When:** 2026-12-26T21:18:12.608811+00:00
