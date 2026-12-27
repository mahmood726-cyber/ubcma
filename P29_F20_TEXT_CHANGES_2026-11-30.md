# P29 held-fix report

Baseline: `8a89a5b4`. Drafting only; no commit, push, PR, package install, or intentional network use. See the verification deviation below regarding the root test suite browser fixture.

| ID | Verdict | Root cause file:line (current code) | Test | Before/after files | Displayed change on built-in example(s) |
| --- | --- | --- | --- | --- | --- |
| F01 | NOT REPRODUCED | `multiplicative-ma/index.html:166-168` already appends all omitted line numbers and the fitted count after a successful fit. | `multiplicative-ma/tests/F01.test.cjs` | `_cx/F01.before.txt` / `_cx/F01.after.txt`: 1 pass each | none on built-in examples; no implementation change. With two invalid rows appended to the eight-row example, both before and after append exactly ` Left out (not effect, SE[, label]): line 9, line 10; 8 rows fitted.` The table is unchanged. |
| F20 | LANDED | `multiplicative-ma/index.html:61`, `:77`, `:166` unconditionally recommend UWLS as primary; `:8` repeats that recommendation in metadata. | `multiplicative-ma/tests/F20.test.cjs` (promoted from `.held.cjs` after passing) | `_cx/F20.before.txt`: 1 fail / `_cx/F20.after.txt`: 1 pass | Exact header, note, and full built-in interpretation changes below. No numbers change. |

LANDED means applied in this worktree for coordinator review, not committed or released. F01 cannot honestly supply a failing baseline: the requested behavior is already present. Its new regression test confirms the existing fix, including multiple omissions and identical table output.

## Exact displayed F20 changes

**Header paragraph**

Old: Random-effects pooling adds a between-study variance τ²; the multiplicative model inflates the within-study variances by a single factor φ = Q/(k−1). The point estimate is the fixed-effect one; the SE is the fixed-effect SE × √φ. This unrestricted weighted least squares (UWLS) estimator is recommended as the primary analysis for observational meta-analyses — where inverse-variance random-effects weights amplify standard-error manipulation by primary modellers — with random effects kept as a sensitivity analysis.

New: Random-effects pooling adds a between-study variance τ²; the multiplicative model inflates the within-study variances by a single factor φ = Q/(k−1). The point estimate is the fixed-effect one; the SE is the fixed-effect SE × √φ. UWLS has been proposed as a primary estimator, notably for observational evidence (Stanley & Doucouliagos 2015); this page compares the estimators and does not assess which assumptions or bias mechanisms apply to your data.

**Study-panel note**

Old: When to prefer which: for observational syntheses make UWLS (multiplicative) the primary estimate; for RCTs either is defensible — report both. φ ≈ 1 means the data are consistent with a common effect; φ ≫ 1 indicates over-dispersion (heterogeneity or small-study effects).

New: When to prefer which: UWLS (multiplicative) has been proposed as the primary estimate for observational syntheses; for RCTs either is defensible — report both. φ ≈ 1 means the data are consistent with a common effect; φ ≫ 1 indicates over-dispersion (heterogeneity or small-study effects).

**Full built-in interpretation**

Old: Multiplicative (UWLS) is highlighted as the primary estimate. φ = 2.49 > 1: the data are over-dispersed relative to a common effect (heterogeneity and/or small-study effects), so UWLS widens the CI beyond fixed-effect.

New: Multiplicative (UWLS) is highlighted. φ = 2.49 > 1: the data are over-dispersed relative to a common effect (heterogeneity and/or small-study effects), so UWLS widens the CI beyond fixed-effect.

For other valid inputs, the same interpretation prefix changes from `Multiplicative (UWLS) is highlighted as the primary estimate.` to `Multiplicative (UWLS) is highlighted.` Dispersion explanations and omission suffixes remain unchanged.

**Metadata (not visible in the page body)**

Old: UWLS / multiplicative-heterogeneity meta-analysis (Stanley & Doucouliagos): inflate within-study variances by φ=Q/(k−1) instead of adding τ². Recommended as the primary estimator for observational meta-analyses, with inverse-variance random-effects as a sensitivity analysis.

New: UWLS / multiplicative-heterogeneity meta-analysis (Stanley & Doucouliagos): inflate within-study variances by φ=Q/(k−1) instead of adding τ². UWLS has been proposed as a primary estimator for observational evidence; this page compares estimators without assessing which assumptions or bias mechanisms apply to your data.

## Evidence and constraints

- Read both supplied HELD notes. They contain proposed edits and quoted before/after wording. Searched the entire supplied `lim3-work` lane: no standalone patch or `.held.cjs` files remain. Historical `p29_before.out` and `p29_after4.out` concern the earlier limits suite, not F01/F20; current regressions were reconstructed from the held requirements.
- Existing tests changed: none. No tolerances changed. New tests execute the actual inline page script with the real shared engines in a minimal DOM stub; no invented research data or output is presented as real evidence.
- Protected-file list checked: no modified or added path is listed.
- No matching P29 coverage in `hub/shared/tests/*pixels*.spec.mjs`; no app `validate/adapter*.js`, PAGE_TEXT snapshot, or replay_quantities contract found. No SVG/canvas or numerical engine changes. Source line count is preserved; browser wrapping remains for coordinator review.
- No app package.json, node_modules, app.min.js, or index.prod.html exists; no build is required for this inline-script page.
- `_cx/index.before.html` preserves the baseline for review. Before/after logs capture identical built-in table HTML. `git diff --check` passes.

## Hardcode disclosure

| Content | Static or dynamic | Source |
| --- | --- | --- |
| Revised explanatory prose | Static | Authorized F20 held note; metadata aligned with the same qualified wording |
| Estimates, CI, SE, heterogeneity, omission count | Dynamic, unchanged | Existing page script and shared engines; tested using existing EXAMPLE |
| Regression expectations | Static test assertions | Authorized text requirement and deliberately invalid test rows |

## Verification

- Node suite: 17 tests, 11 passed, 6 skipped, 0 failed (`_cx/node-suite.txt`). CHROME was set to a nonexistent path so the existing limits suite cannot start a browser or server; its six browser checks belong to the coordinator.
- App pytest: 10 passed (`_cx/app-pytest.txt`).
- Root pytest first attempt: 12 passed, 775 deselected, 5 errors from the inaccessible default pytest temporary directory (`_cx/root-pytest.txt`). A retry using a workspace basetemp was interrupted. Final offline run: 6 passed, 11 skipped, 775 deselected, 0 failed (`_cx/root-pytest-offline.txt`); both browser environment variables disabled and basetemp confined to this worktree.
- Verification deviation: the initial root runs did not set ALM_CHROME; their `tests/test_rcheck_r_paths.py` fixture starts a local server and Chrome, contrary to the worker restriction. This was discovered on source review during the retry; that retry was interrupted with Ctrl-C. The final run sets both ALM_CHROME and CHROME to nonexistent paths to skip browser fixtures. Browser/server startup in the initial runs must not be treated as coordinator acceptance. No global process kill was used.

## Coordinator browser checks

Load the built-in example in both scales; confirm the revised header, note, and interpretation, unchanged table numbers and UWLS highlight, and acceptable wrapping at desktop/mobile widths. Append invalid rows and confirm their line numbers plus fitted count. Run the six existing browser tests in `limits.test.cjs`. Update the paper pack's Methods quotation for already-present F01 reporting, and its Figure 1 archived text/legend for F20. No completed browser verification is claimed here; the unintended fixture startup above is explicitly disclosed.
