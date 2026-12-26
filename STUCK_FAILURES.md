# STUCK_FAILURES.md

*Written by Sentinel — BLOCK-tier violations.*

## [BLOCK] P0-hardcoded-local-path
- **Location:** `truth-recovery-dta/run_agy_hsroc.py:26`
- **Detail:** pattern matched: INPUT FILES (all in F:\ubcma-dta\truth-recovery-dta\):
- **Fix hint:** Replace absolute paths with relative paths, config-driven roots, or environment variables. Use candidate-root discovery for data snapshots.

- **Source:** lessons.md#code-quality
- **When:** 2026-12-26T21:18:08.606307+00:00

## [BLOCK] P0-hardcoded-local-path
- **Location:** `truth-recovery-dta/run_agy_hsroc.py:36`
- **Detail:** pattern matched: 6. Write results to F:\ubcma-dta\truth-recovery-dta\verify_hsroc_agy_result.json with structure:
- **Fix hint:** Replace absolute paths with relative paths, config-driven roots, or environment variables. Use candidate-root discovery for data snapshots.

- **Source:** lessons.md#code-quality
- **When:** 2026-12-26T21:18:08.606391+00:00
