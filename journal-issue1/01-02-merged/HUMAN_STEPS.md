# Steps only a person can do

## Before submission
1. **Decide the design.** Accept one merged, negative paper, or send paper 01 alone. Accept that the earlier positive
   conclusions of both source drafts did not hold.
2. **Owner facts** (marked `[OWNER TO CONFIRM]` in `code/manuscript_source.md`; edit there, then run
   `python code/build.py`, `build_docx.py manuscript.md supplement.md`, `verify_numbers.py`):
   affiliations; ORCID (two different iDs are in your files); corresponding author and e-mail; contributions;
   funding; competing-interest wording and the named independent handling editor; ethics wording; AI-use statement;
   repository URL, licence and DOI.
3. **UBCMA article.** Give its citation and DOI, and decide whether it needs a correction first (it used the earlier
   trim-and-fill code and an aspirin file that did not match published counts; neither was re-checked here).
4. **Authorship.** A sole author who designed both methods is the main neutrality problem. Ask a statistician to
   re-run the held-out study and the network simulation from the code (commands in CHECKS.md) and to read the paper.

## Would strengthen the paper
5. Run RoBMA on a machine where JAGS loads (it was blocked here), on the same 2400 data sets
   (`python code/pairwise/additions.py export <dir>`). Change the security policy only if you manage that machine and
   want to.
6. Put DESIGN_AMENDMENT.md (in `01-adaptshrink`) and ANALYSIS_ADDITIONS.md somewhere with an external time stamp.
   This records them as they are now; it cannot prove when they were written.
7. Download an AACT snapshot again and re-extract with CSV quoting on, counting skipped lines. This will change
   Study 2's numbers and allows a record flow diagram.

## Production
8. Open both .docx files in Word and check layout. Read each cited paper against the sentence that cites it.
9. JATS conversion, DTD check and PMC Style Checker (not done).
10. The public repositories hold the two separate drafts under `journal-issue1/`. Decide whether to replace them.
    Nothing was committed, pushed or published.
