# Referee report: "The Five-Body Problem of Schooling"

Reviewed: docs/sections/en/00 to 15, against the brief (what-is-the-problem.md), research/protocol.md,
research/provenance.md and the open issues in docs/INDEX.md. Date: 22 November 2026.
Tool checks run: `verify.py style en` (0 tics), `citations en` (ok), `numbers en` (13 paragraphs flagged, listed in M1).

## Overall assessment

The manuscript is unusually honest about its limits. The model is correct, the verdict counts add up
(11 + 4 + 2 + 9 = 26, matching Table 8), and the AI disclosure matches provenance.md. It is not ready for a
preprint server. Several numbers do not trace to their cited source, two sections contradict each other on
the same fact, some verdict labels and grades overstate the evidence, and four open issues from docs/INDEX.md
are still open. Recommendation: major revision.

Brief compliance: the five bodies, the teacher arithmetic (both the 10-item and 4-item variants), countries,
complaints statistics, social effects and tried solutions are all covered, and no solution is recommended.
The brief asks for "all social media"; the article correctly says it did not achieve this (sections 2, 13).
The brief's "teacher-parent cooperation methodology" was not located (section 6), which is stated. Compliant.

## Major issues

**M1. Numbers that do not trace to the cited source.** `verify.py numbers en` flags 13 paragraphs. Several
look like real errors, not tool noise:
- 10-social-effects.md: "36.6% of lower-secondary teachers exceeded 80 hours of overtime" is the same figure
  as the TALIS marking-stress share (36.6%) and is not found in `jp-2023-working-time-survey-news`. Likely a
  copy error. Fix: replace it with the figure from the stored quote of that source, or delete the clause.
- 06-parent.md and 08/09: 56.9% (Korean parent complaints) and 15.9% (high stress) are flagged as absent from
  `segye-2025-kedi-talis2024-korea`. Fix: check against the stored text; correct or delete.
- 05-student.md: interval 0.48 to 0.62 for d = 0.55 is not found in `wisniewski-2020-feedback`. Fix: verify or
  drop the interval.
- 10-social-effects.md: 90.4%, 45.4%, 676,000 and 205,000 won, OR 1.08 (1.01 to 1.16) and 7,119 are flagged.
  Fix: verify each against its stored quote. For the Korean figures, confirm the income bands ("8 million won or
  more", "under 3 million won") appear in the release (open issue 3 is not closed until then).
- 08-countries.md: Swiss 2,086 to 2,222 and 1,916 h/year; 2022 for Reiwa 4 (Reiwa 4 school year is
  April 2022 to March 2023; say "fiscal 2022").
- 09-complaints.md: n = 2,531, about 14,500 and 4,345. Fix: verify and state the source for each n.
- 02, 03, 04: 1,493/903, 0.33/100 and 4,345 are our own counts or arithmetic. Fix: mark them "our corpus" or
  "our arithmetic" so the checker and the reader can tell them apart.

**M2. Arithmetic error in the inverse calculation (04-teacher.md, "The same sum can be turned round").** The text
uses 4.5 h a week while every other place uses the TALIS mean of 4.6 h. With 4.6 h, 100 pupils and 5 days,
the result is 33.1 s per pupil a day and 3.3 s per item, not 32.4 and 3.24. Fix: "If a teacher gives the OECD
mean of 4.6 hours a week to checking, that is about 33 seconds per pupil a day, or 3.3 seconds for each of ten
items." Also add that the 4.6 h mean covers teachers with fewer than 100 pupils, as section 3 already says.

**M3. Internal contradiction on the English ranking of marking (open issue 4, not resolved).** Section 4 says
"among the ten tasks in the 2025 survey it ranked sixth"; section 9 and Table 5 say "sixth of six" with only six
items shown. Fix: read the DfE summary once and use one wording in both places, for example "sixth of the six
tasks we report from the 2025 survey" if the full list is not available, and state the number of tasks in the
survey only if the source gives it.

**M4. Internal contradiction on the Chinese parent study.** Section 6 says the mothers "said that tutoring classes
were not possible under the policy". Section 11 says the study "describes mothers who still return to tutoring
and homework, and argues that the policy added to their burden". Fix: reread the stored quote of
`cn-2024-double-reduction-parent-homework-attitudes` and make both sentences say the same thing. If the burden
claim is the authors' argument, attribute it: "the authors argue".

**M5. T1 and T2 verdicts overstate (section 4, Table 8).**
- T1 ("most important problem") is marked Contradicted, grade A. The evidence is a TALIS stress list that the
  authors admit they could not read in full, and an England "too much time" item, which measures time
  allocation, not importance. Fix: change T1 to Contested, keep grade A, and in "what survives" say "In the two
  ranked surveys we could read, marking comes below administration".
- T2 is a scenario. Protocol rule 5 says the author's arithmetic is a scenario, not an observation, so it cannot
  be contradicted by a mean. Fix: either relabel T2 "Untested as a typical figure; correct as arithmetic" with
  verdict Contested, or keep Contradicted but rename the claim in Table 8 to "170 minutes a day is typical",
  and change the abstract and section 12 counts accordingly.

**M6. Evidence grades attached to partly relevant evidence (open issue 5).** Grade should be that of the best
*directly relevant* evidence (section 2).
- T5 grade A: the DfE survey measures out-of-school hours, not family problems; the Turkish item is a union
  online survey (C) about pay. Fix: grade A for spill-over only; write "A (spill-over), C (family)" or B.
- T7 grade A: one source is a press report (D), the other measures pay dissatisfaction, not eroded idealism.
  Fix: grade A for pay dissatisfaction, and state that the idealism part has none.
- S5 grade A: the dopamine reviews do not test the claim directly. Fix: grade B or "A (procrastination),
  none (dopamine)".
- S7 grade A: Pew is representative for use; the burden motive has none. Fix: split as above.
- P2 grade A: the cited sources are a policy text and a ministerial reply. These are documents, not A-grade
  evidence under the protocol's scale. Fix: grade C or D, or add a column note "policy document".
- K1: Untested with grade D is coherent only if D is labelled as illustration. Fix: "Untested; D (one press
  allegation)".

**M7. Abstract and section 9 overstate what the corpus marking share means.** Section 13 states that only English
queries named marking. The 7.2% marking share is therefore partly a product of query design. The abstract says
teacher themes "make up" 28.9% though codes are multi-label. Fix in the abstract: "In our model-coded corpus,
teacher themes appear in 28.9% of 723 complaints and marking in 7.2% (only English queries named marking); this
describes the sample, not prevalence." Add the same query caveat beside Figure 3 and Table 6.

**M8. Figure 4 and Table 6 disagree (open issue 8, not resolved).** The caption of Figure 4 names a results-race
category of 9 posts that Table 6 withholds. Fix: either regenerate Figure 4 from exactly the 12 codes in Table 6,
or add the row to Table 6 with its kappa and a note that it is shown for completeness. The caption must name
the same set.

**M9. Date and source mismatches.**
- 07: `sozcu-2025-...` is described as "dated July 2023". Fix: check the stored page; correct either the date in
  the text or the year in meta.json.
- 10: "teaching staff overall have a suicide risk 31% lower" is a secondary citation through the Ofsted impact
  assessment. Fix: write "the Ofsted impact assessment cites occupational statistics showing ...", with country
  (England and Wales) and period.
- 07: "73% of individuals working in schools were more likely to say that inspections 'always' affected..." is
  ungrammatical and unclear (73% cannot be "more likely"). Fix: quote the comparison exactly as the source
  states it, or report only the plain share.

**M10. Front matter and statements are placeholders (open issue 9).** Author, affiliation, correspondence,
funding, competing interests and contributions are empty. The author's EdTech interest (a metacognitive
homework app) is a material competing interest for an article on homework checking. Fix: the author must fill
all placeholders and declare that interest before submission; the repository location must be a working link
that excludes resources/library and raw posts.

**M11. Reference metadata (open issue 6).** Some references fall back to venue names. Fix: complete personal
authors in each source's meta.json and rebuild; do not type the list by hand.

## Minor issues

1. **Internal jargon (open issue 2).** "rows" appears in 07 ("none of these rows", "from these rows"); "our
   library" in 07 and 08 ("in our library", "our library holds"). Fix: "none of these studies", "the sources we
   hold".
2. **Over-defensive phrases.** "We state it plainly" (05) and "We state that without softening" (07) read as
   tics. Fix: delete both; the plain sentence does the work. "This is the finding we linger on" (04): replace
   with "This is the result that matters most here" or delete.
3. **Repeated disclaimers.** "not prevalence", "press report", "untested" recur in almost every paragraph of
   sections 5, 8, 9 and 12. Fix: keep one statement per section and move the general caution to section 13, as
   open issue 2 requests.
4. **05, phones.** The paragraph on phone meta-analyses is split into two one-sentence paragraphs. Fix: merge
   them, and give the populations (for example school or university students) and years.
5. **05, ManyClasses.** "0.002, interval -0.05 to 0.05" has no unit. Fix: "an effect size of 0.002 (95% interval
   -0.05 to 0.05)". Same in Table 7.
6. **07, NCLB.** "0.22 standard deviations... about a fifth of the spread between pupils" is loose. Fix: "about a
   fifth of one standard deviation of pupil scores".
7. **06, Hangzhou.** Kindergarten craft tasks are not school homework checking. Fix: say so or drop the sentence
   from the P2 argument.
8. **08, Table 4 caption.** "years 1990 to 2025" but a cell cites a 2026 release (Korean tutoring) and the
   text uses "fiscal 2023". Fix: state "data years 1990 to 2024; publications to 2026".
9. **08, Japan figure.** "12 fewer than the Japanese full-time figure" compares a press-reported Korean figure
   with a Japanese one that may differ in definition. Fix: add "if the definitions match".
10. **09, Korean figures.** "differ by 25 points" (81.6 vs 56.9 = 24.7). Fine, but say "about 25".
11. **10, coroner's case.** The citation key and rendered reference title name the headteacher. The text rightly
    does not. Because the PFD report is public and widely reported, this is acceptable, but check that the
    rendered reference does not add details of method.
12. **12, "strongest where..."** The three-part list reads as a reflexive triplet. Fix: name the one strongest
    point (the capacity argument plus AI) in one sentence.
13. **12, third rival reading.** "explains little of the large probability samples": TALIS and DfE are not all
    probability samples in every country. Fix: "of the large national surveys".
14. **13.** "Of 256 sources, 83 were abstract only" omits the 110 in full text given in section 2. Fix: give all
    three numbers in both places.
15. **14.** "A pupil can infer this" states as fact what section 5 marks untested. Fix: "A pupil may infer this,
    though nobody has measured it."
16. **01.** "about 10,000 seconds a day" then 13.9 h a week appears only later; give the weekly figure once in
    section 1 so the abstract's comparison is anchored.
17. **Thin evidence (open issue 7).** Norway, US marking hours, Turkish official statistics, student surveys and
    M1 remain empty. These gaps are stated honestly in section 13; no fix required beyond keeping that
    statement, but do not cite them as findings anywhere else.

## Humanized English

The prose is clear, uses "we" well and has no flagged tics. Concrete openings (the exercise books, the
kitchen table, the Japanese teacher's day) work and are built from documented facts. Remaining problems are
clipped one-line sentences in sections 13 and 14 (mean 12 words, little variation) and the defensive
repetition in minor issues 2 and 3. Join some short sentences in section 13 into argued paragraphs; keep the
short closing lines of section 14.
