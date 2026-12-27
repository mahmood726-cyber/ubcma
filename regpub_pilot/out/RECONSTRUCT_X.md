# Reconstructability figure X -- the RIGHT-checked leg

**Date:** 2026-07-12 - **Leg:** S4 open-full-text lift, RIGHT-checked against independent gold.
**Discipline:** FOUND != RECOVERED != RIGHT held strictly separate. A recovered effect counts toward X only if RIGHT vs an INDEPENDENT gold (never its own OA source span). Every number tagged.

## Bottom line

- **FOUND** (OA datapoint emitted): **24** trials (15 T2D + 9 ONC). *VERIFIED.*
- **RECOVERED** (moves the anchor, state==NEITHER, no double-count): **11/15 T2D** + **6/9 ONC**. (4 T2D + 3 ONC were ALREADY poolable via registry/dual-source -> excluded to avoid double-count.) *VERIFIED.*
- **RIGHT** (vs independent Cochrane gold): **0/24**. Scanned 141 gold files (943 distinct NCTs, 3801 distinct PMIDs): **NCT overlap [], PMID overlap []**. **Zero overlap -> X is gross-recovered, RIGHT-UNCONFIRMED.** *FLAGGED.*

## The clean X table (single denominator, done both ways)

| Denominator | baseline | + S4 full-text (gross) | + R2/R3 | **X (gross)** | X (RIGHT-confirmed) | tag |
|---|--:|--:|--:|--:|--:|---|
| **A. 600 T2D poolability anchor** | 33.7% (202/600) | 35.5% (+11) | +0 | **35.5%** | 33.7% (0.0pp) | FLAGGED |
| **B0. 235 abstract (T2D only, mission's denom)** | 39.6% (93/235) | 46.0% (+15) | +0 | **46.0%** | 39.6% (0.0pp) | FLAGGED |
| **B. 339 abstract-retrievable (T2D+ONC)** | 34.8% (118/339) | 41.9% (+24) | +0 | **41.9%** | 34.8% (0.0pp) | FLAGGED |
| C. 350 ONC anchor (separate) | 21.1% (74/350) | 22.9% (+6) | +0 | **22.9%** | 21.1% | FLAGGED |

**R2/R3 statistical-reconstruction leg = +0 pp** (carried from `reconstruct_delta.json`: 127 movable trials, counts/numerators absent at source -> 0 gold-checked pp). Both legs land the same way at source: the missing ingredient is not extraction skill, it is that the number was never posted.

## X, stated plainly

- On the **600-trial T2D poolability anchor**: **X = 33.7% -> 35.5% GROSS-RECOVERED** (+1.8pp; 11 trials), **RIGHT-confirmed = 33.7%** (0.0pp validated, because 0 recovered trials overlap any independent gold). So X is a **tight range: 33.7% (RIGHT-floor) to 35.5% (gross ceiling)**.
- On the **339 abstract-retrievable denominator** (the S4 leg as originally measured): **34.8% -> 41.9% GROSS** (+7.1pp), RIGHT-confirmed floor 34.8%.
- ONC (separate 350 anchor): **21.1% -> 22.9% GROSS**.

## The two weaker checks (NOT RIGHT -- reported honestly as such)

**1. Source-span faithfulness** (do the extracted point/CI MAGNITUDES appear in the captured span? -- proves no hallucination vs the trial's OWN source, not external correctness): verdicts = {'magnitude_faithful': 16, 'raw_only': 8}. All 16 point-bearing recoveries are magnitude-faithful; the 8 'raw_only' are means/SD or proportion recoveries whose group numbers ARE the span; **0 mismatches**. Sign/direction is validated separately by the pipeline's point-in-CI integrity check (0 violations). This is the weaker audit the mission requires for the zero-gold subset; it is NOT evidence the number is externally right.

**2. Registry cross-source** (the ClinicalTrials.gov results section as an independent-SOURCE anchor -- still NOT Cochrane gold, and the estimand/analysis-population can differ): only **2/24** recovered trials have any registry primary effect posted. Of those, **1 CI-consistent** (['NCT03555994']), the other showed CI overlap but a different contrast. This is the strongest external signal available and it reaches only 2 trials -- it cannot lift the RIGHT-confirmed floor above ~0.

## The Makerere reading

With only **free Europe PMC OA full text**, poolability moves **33.7% -> 35.5%** on the 600-trial anchor (gross-recovered) -- a real but small lift, and one we **cannot yet certify as RIGHT** because no independent gold covers these 24 trials. The honest state: open full text FINDS and RECOVERS effects the registry never posted, but the confirming gold lives behind the same paywall/curation gap. The remaining tail -- the ~half of trials whose numbers are neither in the registry nor in an OA full text -- would require **paywalled sources** and is bounded by the **~11.8% OA full-text ceiling**: past that, the effect was simply never made public in any reconstructable form. R2/R3 statistical reconstruction adds nothing (0pp) because the counts are absent at source, not merely unextracted.

## Honest caveats

- **X is RIGHT-UNCONFIRMED.** 0/24 recovered trials overlap any of the 141 gold files (943 NCTs / 3801 PMIDs). The Cochrane-derived gold corpus and this registry-sampled corpus are disjoint populations. X is reported as gross-recovered with a RIGHT-confirmed floor of 0.0pp lift.
- **No gold was fabricated.** The registry cross-source check is reported as a distinct, weaker signal reaching only 2 trials, not as RIGHT.
- **Denominators differ by design.** The 600 anchor is the T2D sample; 339 is the abstract-retrievable subset (T2D 235 + ONC 104); ONC's full anchor is a separate 350. The gross lift is larger on the abstract denominator (fewer, richer trials) than on the full anchor.
- **No double-count.** 4/15 T2D + 3/9 ONC recovered trials were already poolable (state ONE/BOTH via the registry results section); they are excluded from the anchor lift.

## Reproduction
```
cd F:/ubcma/regpub_pilot
python src/reconstruct_X.py   # -> out/reconstruct_X.json, out/RECONSTRUCT_X.md
```
