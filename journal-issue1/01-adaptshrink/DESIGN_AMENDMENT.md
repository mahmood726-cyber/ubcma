# Amendment to the held-out evaluation (written before any new result existed)

Written: 2026-12-09 00:05 (UK time). Already seen at this point: the development grids and the held-out run of
8 December (original generator, 11 replicates per scenario). Not yet seen: anything from the amended generator, any
replicate beyond the eleventh, any width-matched comparator, any interval score.

## Unchanged
The 96 scenarios, the 15 estimators, the constants (2, 4, 0.2), the member lists and all estimator code. No retuning, whatever the results.

## A. Amended generator (primary)
The original generator took k candidate studies, applied selection, redrew if fewer than six survived and finally kept every
study, so many small "selection" data sets were not selected. Amendment: **k is now the number of published studies**.
Candidate studies are drawn one after another from the same distributions, each is published or not by the same step or
Copas rule, until k are published. No redraw limit or fallback. The number of candidates needed is recorded.
Seeds: numpy default_rng([20261209, scenario, replicate]).
The 32 scenarios without selection need no change; they use the original generator and seeds and count for both generators.
Consequence to report: with selection, k published now means more than k studies conducted, so scenarios are not
like-for-like with the original generator.

## B. Original generator (kept, secondary)
The 64 selection scenarios, original code and seeds (20261208 + 100000 x scenario + replicate).

## Replicates and stopping
Target 1000 per scenario for each generator. Run in blocks of 10 replicates over all scenarios, in this order:
stage 1, replicates 1-250 for both generators; stage 2, replicates 251-1000 amended; stage 3, replicates 251-1000 original.
If not finished by 09:00 on 9 December, stop at the last block complete in all scenarios of that generator. The decision
uses the clock only. With 1000 replicates the Monte Carlo standard error (MCSE) of coverage is at most 1.6 points in one
scenario and about 0.4 points or less over a group of 16 scenarios.

## C. Width-matched random-effects comparators (all keep the REML + HKSJ estimate)
1. **RE-matched (primary):** half-width multiplied by one constant per scenario so that its mean width equals that of
   AS-auto in that scenario. This is "just widen the interval", at equal average width.
2. **RE-same-width:** in each data set, the half-width of AS-auto from the same data set. Isolates the effect of moving the centre.
3. **RE-one-factor:** one constant for all scenarios, matching the overall mean width.
The constants come from the evaluation data, which favours no method in the comparison of equal widths but means (1) and (3)
are not procedures an analyst could use as they stand.
Coverage gain over REML + HKSJ is split into width (RE-matched minus REML) and the rest (AS-auto minus RE-matched).

## Performance measures
Bias, RMSE, coverage, mean width, and (added) the interval score, width + 40 x distance by which the interval misses the
truth, lower is better (Gneiting and Raftery 2007). Equal weight per scenario. MCSE for every quantity; paired MCSE for every
difference. Failed fits excluded method by method and counted.

## Rules for the wording of conclusions (fixed now)
- A difference is called material only if it exceeds 1.96 MCSE **and** is at least 2 percentage points of coverage, or
  0.005 in RMSE or interval score. Otherwise it is called negligible.
- "AS-auto gains coverage beyond widening" requires AS-auto minus RE-matched to be materially positive over all scenarios
  and the interval score not materially worse. If RE-matched covers as well or better, the paper says the coverage gain is
  explained by width.
- Results are reported by quality bias x selection, by tau and by k, not only overall.

## Computing
To make this many replicates possible, the UBCMA, step-selection and p-uniform*-type likelihoods were compiled (code/run/fast.py)
without changing optimiser, start values or tolerances. Agreement with the original code on already computed data sets is
checked before the run (code/validation). Four worker processes (the PC has 4 cores, 8 logical processors).
