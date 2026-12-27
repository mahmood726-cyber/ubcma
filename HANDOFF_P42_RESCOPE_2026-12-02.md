# Handoff to the pack lane: P42 is being RE-SCOPED. Do not bundle it as-is (2 Dec 2026)

Decision (Mahmood, 2 Dec 2026, in chat): P42 is to become more than the option (i) re-analysis. Mahmood's words: "p42 seems a paper that doesn't really say much. can we not make it much better" ... "yes do that".

- **Part 1** stays as Mahmood's dictated audit (his words, unchanged): P42_DICTATION_2026-11-30.md (Dispatch outputs).
- **Part 2 (new)**: a pre-registered, seeded re-run of the same 135-scenario design, which re-tests claims C1 to C14 and the headline.
- **Part 3 (new)**: the PET-PEESE mechanism test (usual SMD variance vs 4/N vs raw mean difference; wide vs narrow study sizes).
- Repo: mahmood726-cyber/pubbias-sim-rerun (PRIVATE). Protocol commit 86ccaf37c89b956d3570eb93c0f83fc2725e176c, tag protocol-v1. It was pushed before any code or result.

What this means for the pack lane:
1. **Do NOT bundle, freeze or submit P42** from P42_REFROZEN_2026-11-17.md or P42_FACT_SHEET_2026-11-28.md. The title, abstract, Discussion and Conclusions will change. A new pack (Part 2 and Part 3 sections, plus a revised title, abstract, discussion and conclusions) will follow, in the usual pack + fact sheet format.
2. Part 1's numbers (V42-1 to V42-34) are unchanged. Their fact sheet remains valid for the parts already dictated.
3. Any index or ready-list that shows P42 as "dictating / near ready" should show **RE-SCOPED (re-run in progress, 2 Dec)**.
4. Pending admin items (validation-archive release, README correction patch, venue) still stand. The venue question gets easier: a re-run with a mechanism result is a methods paper again.

## Update, 2 Dec 2026 (late afternoon): re-run complete; new pack ready for Mahmood
- Results: pubbias-sim-rerun (PRIVATE), commit 4ed080a1454c06335f2507f50af4146b63c800f8 (results ef33076; protocol 86ccaf3, pushed before any code). One command reproduced the analysis from a fresh GitHub clone, with output identical to the committed one.
- New files in the dictation folder, written in the STYLE_GUIDE_HUMAN style: P42_REBUILD_PACK_2026-12-02.md, P42_REBUILD_FACT_SHEET_2026-12-02.md (numchk against section 3: 0 misses), SCRIPT_P42_REBUILD_DIGITS.md (numchk: 0 misses), P42_PART1_HUMANISE_PROPOSAL_2026-12-02.md (optional, not applied), P42_RERUN_SUMMARY_2026-12-02.md.
- The new pack REPLACES the title, Abstract, Introduction, Discussion, Limitations and Conclusions of P42_REFROZEN_2026-11-17.md. Part 1 Methods and Results stay as dictated.
- Word counts (before -> after): Abstract 263 -> 248; Introduction 126 -> 176; Discussion + Limitations 289 -> 434; Conclusions 60 -> 83. Plus new Part 2 (645) and Part 3 (314). They are longer because of the new content, which the style guide's "shorter or the same" rule did not anticipate. Flagged.
- Still blocked on Mahmood: title (a)/(b), venue, the Part 1 proposal, and a public release or relabelling of the host column. Keep P42 out of every bundle until he dictates.
- Codex cross-check (read-only) of the pack: all numbers OK; FIXES NEEDED on wording scope, all 26 applied; fact sheet and digits script re-synced (numchk 0 misses). Repo now at 86415b8 (descriptive checks committed).

## Update, 2 Dec 2026 (evening): Mahmood's decisions (delegated via dispatch)
- Title (a): "Is the Copas model the best publication-bias adjustment with 20 or more studies? An audit and a pre-registered re-run of a simulation study".
- Venue: Research Synthesis Methods (research article), unless the board lane folds P42 into bundle B3. Question sent to the board lane: submission_2026-10-23/QUESTION_FOR_BOARD_LANE_P42_B3_2026-12-02.md (answer pending).
- Part 1 humanise proposal ACCEPTED, applied as dictation/P42_PART1_HUMANISED_2026-12-02.md (the dictation file is unchanged; numbers diffed: none added or changed). Use this file for Part 1 when bundling.
- Host column relabelled to node-A/B/C: repo release commit 4d42b87352435a795c07ecdec3aa2754824f0308 (PH2; results unchanged). The old repo history still has the machine names, so release via a Zenodo snapshot or a fresh public repo, not by flipping this one public.
- Dictation sheet for Parts 2 and 3 (plain text): dictation/P42_PARTS2-3_DICTATION_SHEET_2026-12-02.txt. The framing sections (title through Conclusions) wait for the board lane's B3 answer.
- Still: keep P42 out of every bundle build until Mahmood has dictated Parts 2 and 3.
