# Article outline

Lead-author plan of 22 November 2026, built from the protocol, the evidence memos and their 279 quote-verified rows,
the four brainstorms, the methods review, provenance, the social analysis and the model. It binds all four writers.
Where a memo and this outline differ, follow this outline (see "Corrections to the memos").

## Title

**The Five-Body Problem of Schooling: How Homework and Assessment Demands Travel between Ministry, School, Teacher, Parent and Student**

English only. Genre: cs.CY / physics.soc-ph mixed-methods review with a conceptual model.
Target: 10,300 words with tables and captions, without references. Permitted range: 9,000-11,000.

## The defensible thesis

Homework is cheap to set and expensive to verify. The cost of finding out whether a child has done the work, and
understood it, does not vanish when a teacher runs out of time. Documented pathways can pass it on, as thinner
checking, as pressure on pupils, as informal work for parents, or as complaints that return to the teacher.
Accountability from above and credential demand from families can both push on the same chain.

The evidence supports several links of the author's five-body account, usually in weaker and more local form than
stated. It does not show that marking is teachers' largest problem, that the author's 13.9 hours a week is typical,
that delayed feedback is the root cause of student disengagement, or that the whole system is unstable. None of the
26 propositions is supported in full as worded. The five-body coupling is a testable model. It is not a finding.

What is exposed at the end: every body carries part of the cost, every body sees only part of the others' effort,
and the links that would decide whether this is a snowball are the ones almost nobody has measured.

## The narrative line

The reader follows one question, "who pays to find out whether the child has learned?", as the cost moves.

1. A pile of work to be marked (introduction), then the question and how we looked (methods).
2. The cost written down: who can afford to check, and what a pupil infers from that (model).
3. The teacher's desk, where the sums meet the time-use data.
4. The pupil's side of the same bargain, now with a chatbot in it.
5. The kitchen table, where informal checking and argument arrive, and where complaints start back.
6. The head's office and the ministry, where results become targets.
7. Nine countries and three contrasts, where the pattern bends or breaks.
8. What people complain about: first what surveys count, then, kept apart, what our small corpus contains.
9. What the strain is associated with in health, work, families and equality.
10. What others tried, and what was measured when they did.
11. The verdict on each claim, what we could not know, and the pile again, seen plainly.

Each section ends on the fact or tension that hands the cost to the next body. It does not end on a summary.

## File map and budgets

| file | heading | writer | words | tables | figure |
|---|---|---|--:|---|---|
| 00-front.md | title, placeholders, abstract, keywords | A | 340 | | |
| 01-introduction.md | 1. The cost of knowing | A | 580 | | |
| 02-methods.md | 2. How we tested the account | A | 600 | | |
| 03-coupling-model.md | 3. A model of five coupled bodies | A | 930 | 1, 2 | fig1-five-body |
| 04-teacher.md | 4. The teacher's desk | B | 980 | 3 | fig2-feasibility |
| 05-student.md | 5. The student's calculation | B | 820 | | |
| 06-parent.md | 6. The kitchen table | B | 700 | | |
| 07-school-ministry.md | 7. The head's office and the ministry | C | 600 | | |
| 08-countries.md | 8. Where the pattern bends | C | 840 | 4 | |
| 09-complaints.md | 9. What people complain about | D | 880 | 5, 6 | fig3, fig4, fig5 |
| 10-social-effects.md | 10. What the strain does outside the classroom | C | 570 | | |
| 11-tried-solutions.md | 11. What others proposed and tried | C | 640 | 7 | |
| 12-verdicts.md | 12. What survives of the account | D | 750 | 8 | |
| 13-limitations-ethics.md | 13. Limitations and ethics | D | 500 | | |
| 14-conclusion.md | 14. The situation, exposed | D | 360 | | |
| 15-statements.md | Statements | D | 210 | | |

Writer totals: A 2,450; B 2,500; C 2,650; D 2,700. Total 10,300. Stay within 5% of each budget.
All files go in `docs/sections/en/`. File order is article order, whoever writes the file.

## Rules for all writers

**Four kinds of statement, labelled in the prose**
- The author's scenario or proposition: "in the author's scenario", "the author proposes".
- Empirical finding: citation directly after it, with country, year, population, unit and design.
- Our social corpus: "in our corpus". No citation. Never in the same table or paragraph as published prevalence.
- Our inference or arithmetic: "we infer", "by our arithmetic".

**Numbers**
- Use only the numbers in this outline or in verified rows
  (`.claude/.venv/Scripts/python.exe -I -X utf8 .claude/scripts/verify.py claims "query"`).
- `numbers` checks a whole paragraph against the sources cited in it. Put our arithmetic and corpus counts in
  paragraphs without citations.
- After an important number, say in plain words what it means.
- GB figures are England unless marked UK. Never turn "not found" into zero.
- Say "press report" for Korean TALIS figures and "union survey" for union figures, every time.
- "Is associated with" for every correlation. One hedge per clause.

**Names and codes**
- T1-X1 in the article always mean the author's propositions. The social codebook reuses those letters with
  different meanings (its T3 is pay, its K2 is school management). Never print a social code. Use the labels of Table 6.
- Simulated brainstorm personas are not sources. Do not mention, paraphrase or build scenes from them.
- Name no private individual. Refer to "a headteacher" in the coroner's case. No method of death.

**Voice**
- One thoughtful researcher talking to colleagues. "We" for choices. Varied sentences and paragraphs.
- Scenes only from documented facts: a TALIS week, a Japanese working day, a French rule and the parents who ask
  for homework anyway. No invented person, weather, dialogue or event.
- Lists only for true enumerations. No rhetorical questions in the article (the guiding question above is
  internal; write it as a statement). No em dashes, no banned words, no "not only", no triplets for rhythm.
- Report support and contradiction with the same plainness.
- No recommendations anywhere, including "should", "needs to", "policymakers could", calls for a product, or
  solutions presented as implications. "No study measured X" is allowed. "Future research should" is not.
- No product promotion. ChatGPT and GPT-4 may be named only as what a study measured.

**Mechanics**
- Cite as `[@id]` or `[@id; @id]`. Never type a reference list. Use only ids listed here.
- Tables are numbered 1-8 as in the file map, each with a caption giving source, year and unit.
- Figures: `![caption](figures/NAME.en.png)`.
- Equations in `$...$` or `$$...$$`. Define every symbol.
- Section files start with `## N. Heading`. Subsections use `###`.

## Corrections to the memos (binding, checked against stored text)

1. England 2025: general administration is **71%**. The memos' "about 74%" is 2024. The full 2025 order for "too much
   time" is administration 71, behaviour follow-up 59, data 50, parents 50, lesson planning 41, marking 38. Marking
   is sixth (parents and some other items come from a smaller module, n=2,265; main items n=8,434; 2025 fieldwork).
2. FLASH: the stored abstract **does not report attainment**. Do not write "no attainment effect". It reports lower
   hours, and that teachers felt positive about potential learning benefits.
3. Japan MEXT 2022: 25 min x 5 + 4 x 2 = about **2.2 h** a week in primary, and 36 x 5 + 12 x 2 = **3.4 h** in lower
   secondary. The memos' "2-3 h" and "3.2 h" are wrong. TALIS 2024 gives 4.3 h for Japan on a different instrument.
4. England's 54.4 h (2016, Teacher Workload Survey) and 46.9 h (2025, Working Lives, all teachers) come from different
   surveys. Do not join them into one fall. Use 54.4 to 49.5 (2016-19) and 49.4 to 46.9 (2023-25). The 2025 full-time
   figure is 50.1.
5. Inspection game: cheaper copying **raises** the gain from shirking. The incentives memo says it cuts it.
6. "Marking is not the top complaint anywhere it was measured" is too strong. The 2014 English consultation put
   marking-policy reform first. It was self-selected. Report it.
7. TALIS 2024 stress: marking (40.3%) is below at least administration (51.7%) and parent concerns (41.6%). We could
   not read the full chart of other stressors, so give no rank.
8. ManyClasses: 38 college classes and a delay of a few days. The abstract gives no country, so do not say US. It
   does not test school homework returned after weeks.
9. Bastani, Maloney and Pressman: the stored abstracts give no country. Do not supply one. Rosario is Portugal.
   Dizon-Ross is Malawi and does not transfer to rich systems.
10. China: the ban on parents checking is a rule, which is different from compliance. The fall in depression and
    anxiety is pre-post with no control. It does not "contradict" household transfer by itself.
11. Swiss "27% have enough time" was inferred from a target sentence. Do not use it.
12. Korean youth-suicide rates are not linked to homework or exams in our sources. Do not use them.
13. Pew autumn 2025: 45% of US teens had not used chatbots for schoolwork. That is not a response rate.
14. Dumont found help quality unrelated to socioeconomic background. That does not test polarisation.

## Verdict scale

- **Supported**: adequate direct evidence for the claim as worded.
- **Partly supported**: part of the claim, a weaker form, or only some settings.
- **Contested**: credible evidence points both ways.
- **Contradicted**: direct evidence runs against the claim as worded.
- **Untested**: no direct test found. This says nothing about whether the claim is false.

Counts (use exactly): supported 0; partly supported 11; contested 4; contradicted 2; untested 9; total 26.

## Revised propositions and verdicts

Grade is that of the best directly relevant evidence, A-D, or "none".

| id | author's claim | verdict | grade | revised proposition the evidence can bear | key source ids |
|---|---|---|---|---|---|
| T1 | Checking is the most important teacher problem | Contradicted | A | Marking is one substantial load among several, often behind administration or parent demands | nier-2025-talis2024-teachers-point; dfe-2025-wltl-wave4-summary; eef-2016-marked-improvement-written-marking |
| T2 | About 170 min a day of checking | Contradicted | A | The sum is correct as a scenario. At 13.9 h a week it is about three times the OECD mean of 4.6 h | nier-2025-talis2024-teachers-point; dfe-2019-teacher-workload-survey; mext-2024-kyoin-kinmu-r4-kakutei |
| T3 | Load displaces reteaching and help | Untested | none | Teachers report too little time. Lost reteaching has not been measured here | pew-2024-how-teachers-manage-workload; dfe-2025-working-lives-teachers-leaders-qualitative-workload |
| T4 | Mental analytics exceed human limits | Untested | none | Working memory is narrow in the laboratory. How teachers track pupils was not tested | cowan-2001-working-memory |
| T5 | Spill into private time, family problems | Partly supported | A | Work spills outside school. Marking's share and any family harm are not isolated | dfe-2019-teacher-workload-survey; mext-2024-kyoin-kinmu-r4-kakutei; tr-2024-egitim-sen-leave-profession-survey |
| T6 | Overload causes wrong, life-altering judgements | Partly supported | B | Grading is noisy and bias can persist. Overload as the cause is untested | brimi-2011-reliability-grading-high-school-english; lavy-sand-2018-origins-gender-human-capital-gaps; sudkamp-2012-judgment |
| T7 | Pay and rights comparison erodes idealism | Partly supported | A | Pay dissatisfaction and wish to leave are common in some systems. Eroded care is untested | dfe-2025-working-lives-teachers-leaders-wave3; segye-2025-kedi-talis2024-korea; nier-2025-talis2024-teachers-point |
| S1 | Students naturally dislike homework and exams | Partly supported | A | Effort is often aversive and can also be valued. "By nature" is untested | david-2024-unpleasant-thinking; inzlicht-2018-effort-paradox; steel-2007-procrastination |
| S2 | Root cause is missing immediate feedback | Contested | A | Feedback can help or harm. A few days' delay made no general difference in college classes | fyfe-2021-manyclasses-1-feedback-timing; kulik-1988-timing-feedback-verbal-learning; wisniewski-2020-feedback |
| S3 | Evolved effort minimisation favours phones | Partly supported | A | People weigh effort against alternatives. Phone links are small correlations, evolution untested | kool-2010-demand; kurzban-2013-opportunity-cost; smartphone-problematic-academic-2024 |
| S4 | "The teacher cannot check it all" | Untested | none | A plausible belief that the model formalises. Nobody here measured it | karau-1993-social-loafing (analogue) |
| S5 | Dopamine outcompetes the delayed grade | Contested | A | Delay discounting is documented in behaviour. The dopamine account is disputed | steel-2007-procrastination; dopamine-cost-benefit-2022; westbrook-2020-dopamine |
| S6 | Disengaged teachers make hiding efficient | Untested | none | Loafing falls with evaluation potential in group tasks. The classroom claim is untested | karau-1993-social-loafing (analogue) |
| S7 | Homework becomes a burden to remove with AI | Partly supported | A | US teen use is substantial and can harm or help learning by design. Motive is untested | pew-2026-teens-ai-schoolwork; bastani-2025-ai-harm; lee-2024-cheating |
| P1 | Parents overrate and blame distractions | Untested | none | Some parents hold inaccurate beliefs (Malawi). Overrating and blame were not measured | dizon-ross-2019-beliefs |
| P2 | Policy moves daily checking onto parents | Contested | A | Supervision lands informally on some parents, sometimes at parents' demand, sometimes against policy | mee-2021-double-reduction; cn-2024-double-reduction-parent-homework-attitudes; an-devoirs-ecrits-question |
| P3 | Parents cannot help, hide it, use old methods | Partly supported | B | Low confidence and maths anxiety can make help costly. Hiding and old methods are untested | maloney-2015-math-anxiety; pressman-2015-family-stress; patall-2008-parent-homework |
| P4 | Control replaces help | Partly supported | A | Intrusive help is weakly associated with lower achievement, partly because struggle attracts control | parental-homework-involvement-math-2023-frontiers; dumont-2014-reciprocal; much-ado-about-nothing-parental-homework-help-2022 |
| P5 | Joint homework damages the relationship | Partly supported | C | Some families report arguments and stress. Others value the help. Lasting damage is untested | parentkind-2024-national-parent-survey; pressman-2015-family-stress; ogretmen-ogrenci-ev-odevi-portre-2020 |
| P6 | Families polarise into neglect or over-control | Untested | none | Capacity to help is unequal. A two-way split and domestic amplification were not measured | kr-2026-private-education-expenditure-2024-release; roskam-2021-parental-burnout |
| K1 | Schools compete on exam results for profit or standing | Untested | D | One Turkish press allegation of grade inflation. Competition itself was not measured here | sozcu-2025-private-school-grade-inflation-claims |
| K2 | Schools push homework and exam teaching | Partly supported | A | US high-stakes testing often narrows teaching. Pressure to set homework was not measured | au-2007-high-stakes; neal-2010-left-behind; jacob-2003-rotten-apples |
| M1 | Pressured bureaucrats under political appointees | Untested | none | Political use of results is documented in England. Pressure inside ministries is not | grey-2018-pisa-multiple-truths-mediatised-governance |
| M2 | Scores are a political and investor signal | Partly supported | C | PISA is used politically. The investor half has no evidence here | breakspear-2012-pisa; adamson-2017-pisa-policymaking-political-pantomime; komatsu-2017-new-policy-law |
| M3 | Measures lower efficiency and raise pressure to crisis | Contested | A | Some measures add pressure or distortion. Others raised scores or coincided with relief | jerrim-2022-accountability-stress; dee-jacob-2011-nclb-student-achievement; cn-2022-double-reduction-stress-followup |
| X1 | A coupled, unstable five-body system | Untested | none | Some pairwise pathways are documented. Closed loops, gains and instability are unmeasured | jerrim-2022-accountability-stress; dumont-2014-reciprocal |

## The coupling model

Present it as our formalisation of the author's account: a thinking tool with no estimated parameter.

### 1. Capacity

A teacher has $N$ pupils, sets $n$ items per pupil per week, spends $\tau$ seconds checking an item and has $C$
seconds a week for checking. The load of full checking is $W = Nn\tau$, utilisation is $u = W/C$, and the greatest
share of items that can be checked is

$$\bar q = \min\left(1, \frac{C}{Nn\tau}\right).$$

Scenario values: $N=100$, $n=50$, $\tau=10$ give $W=50{,}000$ s, or 13.9 h a week. If $C$ equalled the OECD mean of
4.6 h (an illustration, since that mean covers many different pupil loads), $u \approx 3.0$ and $\bar q \approx 0.33$.
One item in three could get its ten seconds.

### 2. The student-teacher inspection game

For one item the student works or shirks (copies, or hands in a machine's answer). The teacher checks or skips.

- $c$: effort cost of working. $c_a$: cost of shirking. $b$: the learning benefit as the student values it now.
- $g = (c - c_a) - b$: the net gain from shirking.
- $d$: probability that a check detects shirking. $F$: the student's loss if detected.
- $k$: teacher's cost of a check. $B$: teacher's value of detecting. $L$: teacher's loss when work is shirked.

Table 1, payoffs (student, teacher):

| | check | skip |
|---|---|---|
| work | $b-c,\ -k$ | $b-c,\ 0$ |
| shirk | $-c_a-dF,\ dB-k-L$ | $-c_a,\ -L$ |

With $0<g<dF$ and $dB>k$, and enough time, there is no pure-strategy equilibrium. The mixed one is

$$q^*=\frac{g}{dF},\qquad s^*=\frac{k}{dB}.$$

What to explain in words:
- Each side's rate is set by the other side's payoffs. Costlier checking means more shirking. A bigger gain from
  shirking means more checking, until capacity binds.
- **Capacity trap.** If $q^*>\bar q$, shirking is the student's best reply even when the teacher checks as much as
  time allows. This is where T2 meets S4: "the teacher cannot check it all" becomes a correct inference inside
  the model. It remains untested in classrooms.
- If $dB\le k$ the teacher does not check. If $g\le 0$ the student works unwatched. That second case is why perceived
  value (S2) and delay (S5, which shrinks $b$ today) matter to the argument.
- A cheap completion tick lowers both $k$ and $d$.
- Generative AI lowers $c_a$, so $g$ rises, and may lower $d$, so both $q^*$ and $s^*$ rise. As $d$ nears zero a
  check stops carrying information. False accusations, omitted here, would weaken deterrence further.
- The game concerns homework as a signal. Homework as practice can still benefit a student nobody checks.
- These are comparative statics. They are not advice.

### 3. Coupling

One state per body, each a deviation from its own baseline: ministry target pressure $A$, school-assigned volume $H$,
teacher load $L$, student shirking $S$, parent pressure $P$. With $x=(A,H,L,S,P)^\top$ and outside shocks $z$
(pay and staffing, tutoring markets, AI),

$$x_{t+1}=Jx_t+z_t.$$

Table 2 lists the non-zero links of $J$. Columns: link; sign; what it means; evidence status.

| link | sign | meaning | evidence status and source |
|---|---|---|---|
| S to A | + | weak results raise targets | indirect, political use of results [@breakspear-2012-pisa] |
| A to H | + or - | targets add work, or relief rules remove it | narrowing [@au-2007-high-stakes]; caps [@mee-2021-double-reduction] |
| P to H | + | parents ask for homework | reported, FR and TR [@an-devoirs-ecrits-question; @ilkokul-ev-odevleri-yonetici-ogretmen-veli-2020] |
| H to L | + | more items, more checking | arithmetic, not estimated |
| L to H | - | overloaded teachers set less | hypothesis, a possible brake |
| L to S | + | thinner checking, more shirking | model only; group-task analogue [@karau-1993-social-loafing] |
| S to L | + | doubtful work costs more to verify | hypothesis |
| H to P | + | volume reaches the home | correlation [@pressman-2015-family-stress] |
| S to P | + | struggle attracts control | longitudinal proxy, low functioning [@dumont-2014-reciprocal] |
| P to S | + | intrusive help, less engagement | proxy, contested [@dumont-2014-reciprocal; @much-ado-about-nothing-parental-homework-help-2022] |
| P to L | + | complaints add load and stress | survey [@segye-2025-kedi-talis2024-korea] |

Loops to name in prose: the long accountability ring (A, H, L, S, A); the household loop (S, P, S); the demand loop
(H, P, H); the complaint return (L, S, P, L); the brake (H, L, H with one negative link).

The linear system returns to baseline if the spectral radius $r(J)<1$ and diverges from it if $r(J)>1$. For one
isolated positive ring that threshold is a gain product above 1. With overlapping loops no single product decides.
No coefficient has been estimated, so we cannot say which side of 1 any country sits on. A stable but unpleasant
high-load equilibrium fits the same facts.

### 4. What the metaphor does and does not carry

It carries mutual dependence: no body's load can be understood alone. It does not carry chaos, equal masses,
reciprocal forces or conservation. Influence is lopsided, capacity is limited, and the clocks differ (homework in
days, exams in months, reforms in years). Say this in one paragraph and keep the author's name for the problem.

### 5. What would falsify it

Three observations, phrased as tests and not as advice: pupils' belief about checking unrelated to their effort;
heavier marking loads unrelated to checking depth or assigned volume; within-child estimates showing no return path
from parental control to later effort.

## Writer A

Files and budgets: `00-front.md` (340), `01-introduction.md` (580), `02-methods.md` (600),
`03-coupling-model.md` (930). Total 2,450. Places **fig1-five-body**. Tables 1 and 2.

### 00-front.md (340)

- `# ` title as above. Then three marked placeholders: `[AUTHOR NAME: to be completed by the author]`,
  `[AFFILIATION: to be completed by the author]`, `[CORRESPONDENCE: to be completed by the author]`.
  Never insert a real name or e-mail address. One line: "Preprint, not peer reviewed. Drafted with AI assistance."
- `## Abstract`, 240-270 words with bold labels, no citations:
  - **Background.** Checking has a cost, and the author's five-body account says how it travels.
  - **Objective.** Test 26 propositions and expose the problem, proposing no solution.
  - **Methods.** Rapid scoping review searched 22 November 2026; a capacity and inspection-game model; 18,695 public
    posts in eight languages, 2,328 coded by a language model, 419 re-coded by a second model.
  - **Results.** 0 supported in full, 11 partly, 4 contested, 2 contradicted, 9 untested. OECD mean marking 4.6 h a week
    (2024) against the 13.9 h scenario. Marking stresses 40.3%, administration 51.7%. Parental homework help has small,
    partly reciprocal negative associations. Accountability can distort and can raise scores. In the corpus,
    teacher-related themes are 28.9% of 723 coded complaints, marking 7.2%, descriptive only.
  - **Interpretation.** Linked pressures are documented, whole-system instability is not.
- `**Keywords:**` homework; assessment; teacher workload; parental involvement; accountability; inspection game;
  generative AI; complex systems; comparative education.

### 01-introduction.md (580): The cost of knowing

Argument:
1. Open on the pile, from facts: in an ordinary week of 2024 a full-time lower-secondary teacher in the OECD spent
   4.6 h on pupils' work, within 41.0 h [@nier-2025-talis2024-teachers-point]. Written work is quick to assign and
   slow to read, and somebody pays the difference.
2. The author's account, labelled as such: five bodies (ministry, school, teacher, parent, student), the 10,000-second
   sum, the student who reckons nobody can check, the parent handed the checking, the school and ministry chasing
   aggregate scores. Tell it as a chain in prose. No list of 26.
3. Why it deserves a test: parts are familiar from large surveys (84% of US teachers lack time for grading, planning,
   paperwork and e-mail, 2023 [@pew-2024-how-teachers-manage-workload]; 63% of 15-year-old girls in the WHO European
   region felt schoolwork pressure in 2021/22 [@who-2024-hbsc-schoolwork-pressure]), while the joins are assumed.
   Homework is not worthless: across TIMSS its time contrast is d = 0.186, near zero at grade 4 and 0.256 at grade 8
   [@ozyildirim-2022-homework-timss]. Say how small that is.
4. The research question from the protocol, as a statement, and the thesis in short form.
5. What this paper does not do: recommend. Others' remedies appear only as objects of study.
6. One short paragraph on the route through the sections, written as the journey of the cost, not a contents list.

Source ids: nier-2025-talis2024-teachers-point; pew-2024-how-teachers-manage-workload;
who-2024-hbsc-schoolwork-pressure; ozyildirim-2022-homework-timss; cooper-2006-homework.

### 02-methods.md (600): How we tested the account

Subsections: Propositions and verdicts; Literature; Social corpus; Model.
- The propositions and the framing are the human author's. "We" covers choices made in an AI-assisted workflow:
  Claude models (Haiku 5.5, Sonnet 5.5, Opus 5.5) did search, screening, extraction, coding, synthesis and drafting.
- Literature: structured rapid scoping review, one search date (22 November 2026), web plus OpenAlex, Crossref, ERIC,
  Europe PMC, arXiv. Not systematic, not registered, no PRISMA, single-pass selection. Landmarks added by DOI and
  title-checked. Notices screened through Crossref.
- Library: 256 sources: 110 full text, 83 abstract only, 63 metadata only and never cited. 279 evidence rows, each
  quote matched mechanically. A matched quote does not prove a right interpretation. Grades A-D and the verdict scale.
- Countries: core US, GB, FR, CN, KR, JP, NO, CH, TR; contrast FI, DE, SG.
- Corpus: Bluesky public search (en, tr, de, fr, ja, ko, zh, no), Hacker News and Stack Exchange (English).
  November 2024 to October 2026; Stack Exchange not restricted to that period (newest 100 per query). One random 14-day window a month,
  50 most recent matches per query. Five posts per account. Text scrubbed, cut to 600 characters, deduplicated.
- 18,695 posts; seeded stratified sample of 2,328 (480 English, up to 280 per other language); coder A Claude Haiku 5.5
  on all, coder B Claude Sonnet 5.5 on a random 18% (419), blind to A. No human coded or validated. All results use A,
  no adjudication. Relevance kappa 0.68; complaint kappa 0.76 among 194 both judged relevant.
- Flow: 1,493 relevant; 903 complaint stance; 180 fitted no code; **723 coded complaints are the denominator**.
  Up to three codes each, unweighted, nominal Wilson intervals. Not prevalence.
- Model: arithmetic recomputed over a grid of seconds per item. A scenario, no empirical fit.
- Citations allowed for method limits: olteanu-2019-social-data; li-2023-llm-in-the-loop-thematic.

### 03-coupling-model.md (930): A model of five coupled bodies

- Open with the modest claim: the model says what would have to be true for the author's snowball.
- Place `![Figure 1. The five bodies and the couplings the author proposes, with the complaint return we added. Arrows are hypotheses, not estimated effects.](figures/fig1-five-body.en.png)`
- Say the figure is simplified: Table 2 also has parental demand and the brake, and "shifted checking" may be informal.
- Reproduce parts 1-5 of "The coupling model": all equations, Tables 1 and 2, conditions and limits.
- After each equation a plain sentence. Keep the capacity trap as the hinge that the next three sections use.
- End by handing the parameters to the desk: $N$, $\tau$ and $C$ are where section 4 starts.

Source ids: those in Table 2; jerrim-2022-accountability-stress for stress contagion among colleagues;
liang-2023-detectors for weak detection.

## Writer B

Files and budgets: `04-teacher.md` (980), `05-student.md` (820), `06-parent.md` (700). Total 2,500.
Places **fig2-feasibility**. Table 3.

### 04-teacher.md (980): The teacher's desk

Subsections: The sum; What is observed; What the load is blamed for; Pay and staying.

**The sum (T2).** Open on the author's five piles of twenty exercise books, labelled as the scenario: 1,000 items,
10 s each, 166.7 min (the author rounds to 170), 52.1% of eight 40-minute lessons. Five classes met once give only
200 lesson minutes, so the share is 83.3%. Say the two lesson counts are inconsistent in the brief and report both.
Lesson minutes are the wrong yardstick for work that may be done at night, so also give 13.9 h a week, 500 h in a
180-day year. The 10 s and the full daily submission have no source.

Table 3, the author's scenario (our arithmetic, minutes a day and hours a week), from model.json:

| task | seconds per item | min/day | % of 8 lessons | % of 5 lessons | h/week |
|---|--:|--:|--:|--:|--:|
| 10 test items | 5 | 83.3 | 26.0 | 41.7 | 6.9 |
| 10 test items | 10 | 166.7 | 52.1 | 83.3 | 13.9 |
| 10 test items | 30 | 500.0 | 156.2 | 250.0 | 41.7 |
| 4 written items | 10 | 66.7 | 20.8 | 33.3 | 5.6 |
| 4 written items | 60 | 400.0 | 125.0 | 200.0 | 33.3 |

`![Figure 2. Share of an eight-lesson day needed to check every item, by seconds per item. The author's scenario (100 pupils), not observed teacher time.](figures/fig2-feasibility.en.png)`

Turn it round with model budgets: 4.5 h a week leaves 32.4 s per pupil a day, 3.24 s per test item. This is the finding
to linger on: typical time is far below the scenario, and that can mean the scenario is untypical or that checking
is thin. Our inference; the data cannot separate the two.

**What is observed (T1, T2).**
- TALIS 2024, full-time lower secondary, OECD (27 systems): 4.6 h marking, 22.7 h teaching, 41.0 h in all; stress from
  marking 40.3%, administration 51.7%, parents 41.6% [@nier-2025-talis2024-teachers-point].
- England 2019, those who marked: 6.0 h primary, 6.3 h secondary; 8.8 h among "far too much", 4.1 h among "about
  right"; 53% of primary said too much [@dfe-2019-teacher-workload-survey]. 2016 secondary 8.0 h
  [@dfe-2016-teacher-workload-survey-brief].
- England 2025: marking 38%, against administration 71% and data 50% [@dfe-2025-wltl-wave4-summary].
  2023: 51% secondary, 43% primary [@dfe-2024-working-lives-teachers-leaders-wave2-main].
- Against that: 2014 consultation, over half of 44,000 self-selected ranked marking-policy reform first
  [@eef-2016-marked-improvement-written-marking].
- France 2024: near 10% of primary working time, highest among those compared (slides)
  [@rakocevic-2025-cnesco-metier-enseignant].
- Japan 2022, grading including test setting and report cards: weekdays 25 and 36 min, weekend days 4 and 12 min
  [@mext-2024-kyoin-kinmu-r4-kakutei]. Japanese marking stress rose to 36.6% from 25.3% (lower secondary, 2018-24) while
  hours did not rise [@nier-2025-talis2024-teachers-point]. Strain is more than minutes.
- US 2023: 84%, pooled tasks [@pew-2024-how-teachers-manage-workload].
- Verdicts: T1 contradicted as worded, narrower form holds. T2 contradicted as typical, valid as a sum.

**What the load is blamed for (T3-T6).**
- T3 untested. Qualitative England: 10% planning and assessment time is 2-3 h
  [@dfe-2025-working-lives-teachers-leaders-qualitative-workload]. Japan: five fewer pupils per teacher went with
  2.8 fewer hours, correlation [@japan-2021-student-teacher-ratio-working-hours].
- T4 untested: three to five chunks, laboratory [@cowan-2001-working-memory].
- T5 partly: England 12.8 out-of-school hours (2019) [@dfe-2019-teacher-workload-survey]. Turkish union survey 2024,
  n=4,345: 74.5% say money strains family relations, so the named cause is pay
  [@tr-2024-egitim-sen-leave-profession-survey].
- T6 partly: one essay, 73 US teachers, 50-96 [@brimi-2011-reliability-grading-high-school-english]; same examiner no
  more consistent than two [@tisi-2013-nfer-review-marking-reliability]; Israeli primary bias persisting
  [@lavy-sand-2018-origins-gender-human-capital-gaps]. Against: judgements correlate .63 with tests, 75 studies
  [@sudkamp-2012-judgment]; the judge-fatigue effect overestimated [@glockner-2016-hungry-judge]. Burnout and
  achievement: four of seven studies [@madigan-2021-burnout-outcomes]. No study ties marker overload to error.

**Pay and staying (T7).** England 2024 58% dissatisfied with pay [@dfe-2025-working-lives-teachers-leaders-wave3];
53% of working leavers earn less, at 34.8 h against stayers' 48.2 [@dfe-2025-wltl-wave4-summary]; Korea 21% regret
(press) [@segye-2025-kedi-talis2024-korea]; Turkey 68.3% would leave (union)
[@tr-2024-egitim-sen-leave-profession-survey]; Japan longest hours yet above-average fulfilment
[@nier-2025-talis2024-teachers-point]. Nothing measures lost idealism.

Hand-off: whatever is not checked, the pupil can notice.

### 05-student.md (820): The student's calculation

Subsections: Effort and delay; Being seen; The machine in the bargain.
- Open on documented homework evenings: more than 3 h a night for 4,317 students in 10 privileged high schools, with
  more engagement as well as more stress [@galloway-2013-stress].
- S1, S3: 170 studies, 4,670 people, 29 countries, effort and negative affect, weaker in Asia, mostly adults
  [@david-2024-unpleasant-thinking]; choice of easier task, six experiments [@kool-2010-demand]; effort as opportunity
  cost [@kurzban-2013-opportunity-cost]; effort adds value [@inzlicht-2018-effort-paradox]. Phones r = -0.162
  [@mobile-phone-academic-2018], r = -0.110, n=48,490 [@smartphone-problematic-academic-2024]. Translate: about 1-3%
  of variation, by our arithmetic, in its own paragraph.
- S5: procrastination with aversiveness and delay, 691 correlations [@steel-2007-procrastination]; no consensus on
  dopamine [@dopamine-cost-benefit-2022]; higher synthesis capacity, more willingness to exert effort
  [@westbrook-2020-dopamine]; not "the reward transmitter" [@mental-effort-neurobiology-2023].
- S2: feedback d = 0.48, 17% of effects negative [@wisniewski-2020-feedback]; d = .41, over a third lowered performance
  [@kluger-1996-feedback]; timing 0.002 [-0.05, 0.05] [@fyfe-2021-manyclasses-1-feedback-timing]; quizzes favour
  immediate, laboratory the reverse [@kulik-1988-timing-feedback-verbal-learning]. State plainly that the author's
  root cause fails on timing as tested, and that "what the work contributes" was never tested.
- S4, S6, being seen: connect to $q^*$ and $\bar q$ without repeating equations. Portugal, 26 teachers, six weeks:
  substantive follow-up helped, completion ticks did not, small effects [@rosario-2015-feedback-homework]. Loafing
  falls with evaluation, 78 studies [@karau-1993-social-loafing]. The belief itself: not found.
- S7 use: US teens 13% (2023) to 26% (2024) ChatGPT for schoolwork [@pew-2025-teens-chatgpt-schoolwork]; 2025: 21%
  some, 23% a little, 45% none; 59% think peers cheat with it at least somewhat often [@pew-2026-teens-ai-schoolwork].
  Yet cheating stable at three schools [@lee-2024-cheating].
- S7 learning: nearly 1,000 pupils, +48% in practice, 17% worse unaided; guardrails largely removed the harm
  [@bastani-2025-ai-harm]; 117 students, better essays, no knowledge gain [@fan-2025-laziness]; an AI tutor beat active
  learning in one college course [@kestin-2025-tutor]. Homework-exam gap at one US university: 14% to 55%, 2008-17,
  before chatbots [@glass-kang-2022-homework-internet]. Detectors misread non-native writers [@liang-2023-detectors].
- Omit Kosmyna and Gerlich: too weak for the space.
- Hand-off: when school cannot verify the work, the nearest adult may be asked to.

### 06-parent.md (700): The kitchen table

- Open on two documents: France has barred written homework in primary since 1956, and the same 2013 reply records
  anxious parents asking for it [@an-devoirs-ecrits-question]. The table is set from both sides.
- P2: China forbids requiring parents to check or mark [@mee-2021-double-reduction]; six interviewed parents took on
  tutoring themselves [@cn-2024-double-reduction-parent-homework-attitudes]; a district admitted parents take over
  parent-child tasks, press [@cn-parents-homework-tutoring-conflict-2024-gmw]; Turkish teacher cites parental demand
  against regulation [@ilkokul-ev-odevleri-yonetici-ogretmen-veli-2020]. The author's "cooperation policy" text: not found.
- P1: inaccurate beliefs, Malawi, poorest least accurate [@dizon-ross-2019-beliefs]. Overrating and blame: not found.
- P3: stress rises with load and low confidence [@pressman-2015-family-stress]; maths-anxious parents' frequent help,
  less learning, grades 1-2 [@maloney-2015-math-anxiety]; forgotten content, n=6
  [@cn-2024-double-reduction-parent-homework-attitudes]; training raised completion in 14 experiments
  [@patall-2008-parent-homework]. Hiding and outdated methods: not found.
- P4: 448 studies, homework help r = -.15 with achievement, +.07 engagement [@barger-2019-involvement]; intrusive
  r = -0.153, I2 = 94%; autonomy support +0.133 [@parental-homework-involvement-math-2023-frontiers]; overall -0.064
  [@parental-homework-meta-2023]; Germany reciprocal, n=2,830 [@dumont-2014-reciprocal]; US child fixed effects erase
  it [@much-ado-about-nothing-parental-homework-help-2022]. Explain reverse causation with care: this is the core.
  Bans, threats, punishment frequency: not found.
- P5: UK 2024, n=5,490: 70% useful, one in three arguments [@parentkind-2024-national-parent-survey]; Turkish parents,
  "stress" coded 23 times against 165 for "repetition" [@ev-odevleri-ogretmen-ogrenci-veli-2019]; pupils mostly
  positive [@ogretmen-ogrenci-ev-odevi-portre-2020]. Evening after work: mothers, n=6
  [@cn-2024-double-reduction-parent-homework-attitudes].
- P6: unequal capacity [@unequal-homework-social-class-parental-self-efficacy-2024]; help quality not linked to SES
  [@dumont-2014-reciprocal]. A split into two camps was not measured.
- The return path: Korea parent complaints top stressor, 56.9%, TALIS 2024 press
  [@segye-2025-kedi-talis2024-korea]. Hand-off to the office where both complaints and results land.

## Writer C

Files and budgets: `07-school-ministry.md` (600), `08-countries.md` (840), `10-social-effects.md` (570),
`11-tried-solutions.md` (640). Total 2,650. Places **no figure**. Tables 4 and 7.
Section 9 (Writer D) sits between your second and third files.

### 07-school-ministry.md (600): The head's office and the ministry

- Open on a number that became a target: after NCLB, a 2006 survey found 71% of US districts had cut time in at least
  one subject for reading and maths [@dee-jacob-2011-nclb-student-achievement].
- K2: narrowing in 49 qualitative studies, expansion in a minority [@au-2007-high-stakes]; gains in the middle, not at
  the bottom, Chicago [@neal-2010-left-behind]; serious cheating by staff in at least 4-5% of classrooms a year,
  incentive-sensitive [@jacob-2003-rotten-apples]. No row measures homework pressure from schools.
- K1: untested. One allegation, Turkish private schools' diploma grades, 2025, press
  [@sozcu-2025-private-school-grade-inflation-claims]. League-table study was inaccessible; say so without citing it.
- M1: not measured. Reform churn: 62% of one union's respondents, constant change, GB 2025
  [@nasuwt-2025-big-question-survey]; senior leaders in England, 43% too much time responding to policy change is
  available in [@dfe-2025-wltl-wave4-summary].
- M2: PISA influenced reform in most systems [@breakspear-2012-pisa]; government distorted OECD messages, England
  [@grey-2018-pisa-multiple-truths-mediatised-governance]; "political theatre"
  [@adamson-2017-pisa-policymaking-political-pantomime]; growth claim disputed [@komatsu-2017-new-policy-law].
  **Investor signal: not found.** State it without softening.
- M3 both ways: modest accountability-stress correlation, 100,000+ teachers, 40+ countries, contagion among
  colleagues, little from heads [@jerrim-2022-accountability-stress]; NCLB +0.22 SD grade-4 maths, reading null
  [@dee-jacob-2011-nclb-student-achievement]; England 32% find accountability informative
  [@dfe-2026-wltl-wave4-research]; inspection and wellbeing 73%
  [@ofsted-2026-independent-wellbeing-impact-assessment]. Do not claim lower efficiency as a general finding.
- Reverse direction: families' demand reaches schools too. Hand-off: whether the chain looks the same everywhere.

### 08-countries.md (840): Where the pattern bends

- Open on Japan's day: 10 h 45 min on site in primary, 2022 [@mext-2024-kyoin-kinmu-r4-kakutei], longest TALIS week,
  and fulfilment above average [@nier-2025-talis2024-teachers-point].
- Table 4, "What was found in each country", columns: country; teachers' time (year, unit, population); marking; a
  reported strain; rule or demand at home; what breaks or limits the author's pattern. Cite inside cells.

| country | time | marking | strain | rule or demand at home | bends the pattern |
|---|---|---|---|---|---|
| US | not found | not found | 2023, 77% stressful; 70% understaffed (pew-2024-how-teachers-manage-workload) | not found | NCLB maths +0.22 SD (dee-jacob-2011-nclb-student-achievement) |
| GB, England | 2025, 46.9 h/week all teachers, 50.1 full-time (dfe-2025-wltl-wave4-summary) | 2019, 6.0/6.3 h/week (dfe-2019-teacher-workload-survey) | 2025, admin 71%, marking 38% | UK 2024, one in three parents report arguments (parentkind-2024-national-parent-survey) | marking fell 2.2/1.7 h, 2016-19 |
| FR | not found | 2024, near 10% of primary time (rakocevic-2025-cnesco-metier-enseignant) | 2018, 9 in 10 union respondents met incivility (snes-fsu-2018-pasdevague-survey) | 2013, written-homework ban restated, parental demand (an-devoirs-ecrits-question) | demand from below |
| CN | not found | not found | not found for schoolteachers | 2021, caps of 60/90 min, parent checking banned (mee-2021-double-reduction) | symptoms fell pre-post, n=28,398 (cn-2022-double-reduction-stress-followup) |
| KR | 2024, 43.1 h/week lower secondary, press (segye-2025-kedi-talis2024-korea) | not found | parent complaints 56.9% | 2024, tutoring participation 80.0% (kr-2026-private-education-expenditure-2024-release) | high stress 15.9% against OECD 19.3% |
| JP | 2024, 55.1 h/week lower secondary (nier-2025-talis2024-teachers-point) | 4.3 h/week | marking stress 36.6%; mental-illness leave 0.77%, FY2023 (jp-2024-mental-illness-leave-mext) | not found | fulfilment above average |
| NO | not found | not found | not found | 2010, free homework help (norwegian-policy-free-homework-assistance-2020) | benefits reported, no size |
| CH | 2019, 2,086-2,222 h/year against 1,916 reference, German-speaking, union (lch-2019-arbeitszeiterhebung) | not found | public standing 2.5 of 6, Romandy 2024 (ser-2024-enquete-satisfaction-suisse-romande) | parents' cooperation 3.9 of 6 | staff climate 74% (1990) to 91% (2024) (lch-2024-berufszufriedenheit-kurzbericht) |
| TR | not found | not found | 2024, "not valued" 79%, union (tr-2024-egitim-sen-leave-profession-survey) | 2020, parent demand, qualitative (ilkokul-ev-odevleri-yonetici-ogretmen-veli-2020) | top complaint is standing, not marking |
| FI | not found | not found | 2010, 47% no burnout risk, n=2,310 (tampere-2020-teacher-burnout-profiles) | not found | healthier profile, old data |
| DE | not found | not found | 2025, 83% extra work from mixed classes (bosch-2025-deutsches-schulbarometer-lehrkraefte) | reciprocal control, 2014 (dumont-2014-reciprocal) | load has other sources |
| SG | not found | not found | not found | 2021, parents criticise and use tutoring (sg-2021-middle-class-intensive-parenting) | demand from below, qualitative |

- Then three paragraphs, not twelve: (a) long hours with meaning, or fewer with grievance (JP, KR, TR);
  (b) rules against homework or parental checking, and demand from families (FR, CN, SG, KR);
  (c) load that moved under policy (England, with only a minority feeling relief) and systems we cannot see (NO, FI).
- Warn: populations, years and instruments differ, so this is not a ranking. The sources cannot test whether
  centralised systems differ from decentralised ones.

### 10-social-effects.md (570): What the strain does outside the classroom

Four threads in prose, each ending on what cannot be attributed to homework.
- **Children.** 63% of 15-year-old girls, 43% of boys pressured, up from 54% and 40% in 2018
  [@who-2024-hbsc-schoolwork-pressure]; England cohort n=4,714: 0.43 depressive-symptom points per pressure point,
  self-harm OR 1.08 (1.01-1.16) [@academic-pressure-adolescent-depression-england-2026-lancet]; 48 of 52 studies
  positive, 39 cross-sectional [@steare-2023-pressure]; Japan school refusal 3.7% (FY2023), cause not attributed
  [@jp-2024-school-refusal-survey-mext].
- **Teachers.** Japan 7,119 on mental-illness leave, record [@jp-2024-mental-illness-leave-mext]; 36.6% of lower
  secondary over 80 overtime hours a month [@jp-2023-working-time-survey-news]; England 13% of those considering
  leaving had left a year later, against 4% [@dfe-2025-wltl-wave4-summary]; US women 74%, men 49% overwhelmed
  [@pew-2024-how-teachers-manage-workload]. A coroner found an inspection contributed to a headteacher's suicide,
  2023, one case [@berkshire-coroner-2023-ruth-perry-pfd], while teaching staff overall have 31% lower suicide risk
  than average [@ofsted-2026-independent-wellbeing-impact-assessment]. Two sober sentences, no method, no name.
- **Families and inequality.** Korea 2024: KRW 29.2 trillion; participation 87.6% against 58.1%, 676,000 against
  205,000 won a month by income band [@kr-2026-private-education-expenditure-2024-release]; gendered burden, n=6
  [@cn-2024-double-reduction-parent-homework-attitudes]; family support 62% against 71% by affluence
  [@who-2024-hbsc-schoolwork-pressure]; parental burnout tracks individualism, homework not measured
  [@roskam-2021-parental-burnout].
- **Trust.** Korea: 90.4% of 993 concluded child-abuse reports against teachers ended without charges, press of
  ministry data [@koreatimes-2026-protection-paradox]; 70.0% of non-reporters feared counter-complaint, federation
  [@kr-2025-kfta-teacher-protection-survey]; Turkey 2017 45.4% violence, union
  [@turk-egitim-sen-ogretmene-siddet-anket]; detector bias [@liang-2023-detectors].
- Close on this: "social crisis" is the author's term. These are serious strains, and no source measures a crisis
  produced by the five-body loop.

### 11-tried-solutions.md (640): What others proposed and tried

Open: we list these because their results test the account. We recommend none and do not rank them.
Table 7: who and what; where and when; what was measured; what was not shown. Cite in cells.

| who and what | where, when | measured | not shown |
|---|---|---|---|
| Government workload programme | England 2016-19 | marking -2.2/-1.7 h/week; "very serious" 49 to 21% primary, 56 to 37% secondary; 40% of primary staff with changed marking policy felt relief, other changes usually 20% or less (dfe-2019-teacher-workload-survey) | causation, learning |
| Code-based marking with peer and self-assessment | England, 103 schools | hours 0.16, marking 0.17, effect sizes (wheeler-2023-flash-marking-intervention) | attainment in the abstract |
| Homework caps, ban on parent checking | China 2021 | policy (mee-2021-double-reduction); symptoms fell, n=28,398 (cn-2022-double-reduction-stress-followup) | control group, compliance |
| Written-homework ban | France 1956, restated 2013 | ministry calls it largely respected, questioner disputes (an-devoirs-ecrits-question) | outcomes |
| Free homework help | Norway 2010 | benefits reported (norwegian-policy-free-homework-assistance-2020) | effect sizes |
| Work-style reform | Japan 2018-24 | about 4 h/week less, still longest; marking stress up (nier-2025-talis2024-teachers-point) | cause |
| Teacher-protection laws | Korea 2023 | 79.3% saw no improvement, federation poll 2025 (kr-2025-kfta-teacher-protection-survey) | representative data |
| Parent training | 14 experiments | completion up, problems down (patall-2008-parent-homework) | clear attainment gain |
| Substantive homework follow-up | Portugal, 26 teachers | small gains, none from completion checks (rosario-2015-feedback-homework) | durability |
| Immediate feedback | 38 college classes | 0.002 [-0.05, 0.05] (fyfe-2021-manyclasses-1-feedback-timing) | long delays, schools |
| AI tutors | several trials | gain in one college course (kestin-2025-tutor); +5.5 points, N=165, vendor preprint (google-2025-learnlm-uk-tutoring-trial); harm without guardrails (bastani-2025-ai-harm) | teacher load, scale |
| High-stakes accountability | US from 2002 | maths +0.22 SD, reading null (dee-jacob-2011-nclb-student-achievement) | gain without distortion |
| Lower-stakes inspection, proposed | England 2025 | assessment predicts less harm (ofsted-2026-independent-wellbeing-impact-assessment) | a result |
| Curriculum cut, "Maarif" model | Turkey 2026 | union disputes that the 35% cut lightens load (mebin-mufredat-degisikligi-egitim-sen-2026) | an independent measure |

Two paragraphs after it: loads did move in some places, so the situation is not a law of nature; almost every result
measures one body, so whether cost was removed or moved to another is unknown. Say nothing about what to adopt.

## Writer D

Files and budgets: `09-complaints.md` (880), `12-verdicts.md` (750), `13-limitations-ethics.md` (500),
`14-conclusion.md` (360), `15-statements.md` (210). Total 2,700.
Places **fig3-complaints-by-body, fig4-complaints-by-type, fig5-complaints-by-language**. Tables 5, 6 and 8.

### 09-complaints.md (880): What people complain about

Two subsections that never share a paragraph or table.

**9.1 What published surveys count.** Table 5: population, year, design; complaint group; %; source.
- OECD lower secondary 2024, stress: administration 51.7, parents 41.6, marking 40.3, lesson preparation 34.7, too
  many lessons 31.1 [@nier-2025-talis2024-teachers-point].
- England teachers and middle leaders 2025, too much time: administration 71, behaviour 59, data 50, parents 50,
  planning 41, marking 38 [@dfe-2025-wltl-wave4-summary].
- US 2023, n=2,531: too little time for pooled tasks 84 [@pew-2024-how-teachers-manage-workload].
- Korea 2024, n=3,477, press: parent complaints 56.9 [@segye-2025-kedi-talis2024-korea]; union poll July 2023,
  n about 14,500, days after a teacher's death: 81.6 [@kr-2023-teachers-union-parent-complaint-survey].
- Turkey 2024, union, n=4,345: not valued 79; no money at month end 77.8
  [@tr-2024-egitim-sen-leave-profession-survey].
- UK parents 2024, n=5,490: arguments about one in three; question homework's value one in four
  [@parentkind-2024-national-parent-survey].
- Pupils: pressure 63 girls, 43 boys, aged 15 [@who-2024-hbsc-schoolwork-pressure].
- Prose: the items differ, so compare order within a survey, not levels between. No grouped homework-complaint survey
  of students was found, and none of schools or ministries. Published social-media studies measure tone on narrow
  topics: 49,528 of 247,484 English tweets on ChatGPT in education negative
  [@arxiv-2023-chatgpt-education-worries-social-media].

**9.2 What our corpus contains (grade D, discourse, not prevalence).**
- Repeat denominator: 723 coded complaints of 1,493 relevant posts; 180 further complaints fitted no code. 618 are
  Bluesky; all 105 others are English forums. Speaker is "other" for 48.8%, so a theme about a body is not that
  body speaking.
- `![Figure 3. Complaint themes by body, share of 723 coded complaints in our corpus, November 2024 to October 2026 (Stack Exchange not date-restricted), multi-label, nominal 95% intervals. Model-coded, not prevalence.](figures/fig3-complaints-by-body.en.png)`
  Teacher 28.9, student 23.2, parent 17.6, ministry 16.7, school 16.3, cross-cutting 2.1; sum over 100 because
  multi-label; body kappa 0.70-0.79 (cross-cutting 0.65). Equal language weight changes little: 27.3, 22.8, 16.9,
  18.2, 17.4, 2.2.
- Table 6, only codes fit to show (label; k; % of 723; 95% interval; kappa):

| label | k | % | interval | kappa |
|---|--:|--:|--:|--:|
| School: management, discipline, resources | 109 | 15.1 | 12.7-17.9 | 0.69 |
| Teacher: other workload | 56 | 7.7 | 6.0-9.9 | 0.64 |
| Teacher: marking load | 52 | 7.2 | 5.5-9.3 | 0.82 |
| Teacher: pay, status | 52 | 7.2 | 5.5-9.3 | 0.92 |
| Student: AI, copying | 47 | 6.5 | 4.9-8.5 | 0.70 |
| Parent: labour shifted home | 41 | 5.7 | 4.2-7.6 | 0.66 |
| Student: overload, lost free time | 39 | 5.4 | 4.0-7.3 | 1.00 |
| Student: exam pressure | 31 | 4.3 | 3.0-6.0 | 0.74 |
| Teacher: stress, quitting | 21 | 2.9 | 1.9-4.4 | 0.66 |
| Parent: hostility to teachers | 21 | 2.9 | 1.9-4.4 | 0.80 |
| Student: procrastination, screens | 20 | 2.8 | 1.8-4.2 | 0.80 |
| Inequality, tutoring cost | 15 | 2.1 | 1.3-3.4 | 0.65 |

  Name what was withheld for poor or undefined agreement: poor or unfair grading, policy churn, funding and
  politicisation, national testing, dislike, parental pressure, parental disengagement, family strain, inability to
  help. Kappa 1.00 rests on few positives. The school category is broad and is not evidence for K2.
- `![Figure 4. Complaint types with usable coder agreement, share of 723 coded complaints in our corpus, nominal 95% intervals. The results-race category has only 9 posts.](figures/fig4-complaints-by-type.en.png)`
- `![Figure 5. Body themes by language, Bluesky only, share of each language's coded complaints. Languages are not countries, and cells under ten posts are too small to compare.](figures/fig5-complaints-by-language.en.png)`
  Say only: teacher themes are the largest cell in de (35.6%, n=90), en (41.8%, n=55), fr (43.1%, n=130); student
  themes in zh (39.1%, n=69) and ko (29.1%, n=79). No test of difference, no cell under 10 in prose, nothing from
  Norwegian (n=32), zh is mostly Traditional script.
- Close: body co-occurrence within posts is 0-13 pairs. The corpus shows themes and cannot show coupling.

### 12-verdicts.md (750): What survives of the account

- Open: 0, 11, 4, 2, 9, and what that means. Untested is the second-largest group and is a finding about the literature.
- **Table 8, all 26 rows**: id; author's claim (short); verdict; best grade; what survives (shorten the revised wording
  to at most 14 words); key sources (one or two, as citations; keep "analogue" where marked). This is the only verdict
  table in the article.
- Then three rival readings, each with its evidence and what it cannot explain:
  1. Resources and status, marking as symptom [@tr-2024-egitim-sen-leave-profession-survey;
     @dfe-2025-wltl-wave4-summary; @pew-2024-how-teachers-manage-workload].
  2. Credential demand from below [@kr-2026-private-education-expenditure-2024-release; @an-devoirs-ecrits-question].
  3. Salience and selection: the loudest measured body is the most surveyed one
     [@olteanu-2019-social-data; @kr-2023-teachers-union-parent-complaint-survey].
- Say where the author is strongest (several separate strains, a credible capacity argument, AI entering the bargain)
  and weakest (primacy of marking, timing as root cause, investors, instability). No softening.

### 13-limitations-ethics.md (500): Limitations and ethics

- Literature: rapid, single-pass, one day, not systematic. 83 abstract only, 63 metadata only. OECD, RAND and Gallup
  refused automated download, so TALIS averages come from Japan's NIER report and Korea's from press. We recorded
  the gaps and bypassed nothing. The US and England dominate. Missing: marking hours for US, NO, CH, CN, KR, TR;
  students' own views; ministry-internal evidence; investor evidence; seconds per item.
- Social: self-selected, platforms excluded (Reddit, Eksi Sozluk, mastodon.social, Apple reviews refused access;
  YouTube needs a key; X, Instagram, TikTok, Facebook, Weibo, Zhihu, Naver not collected). Not all social media.
  Users differ from populations [@mellon-2017-representative; @olteanu-2019-social-data]. Window ends favour recent
  posts, query wording shapes bodies, only English queries named marking, Stack Exchange not date-restricted, Norwegian thin,
  22 codes by 8 languages with no multiplicity control, intervals ignore strata, clustering and coder error.
- Coding: model-to-model, one vendor family, shared bias possible, no human validation. In another domain agreement
  fell from 0.87 to 0.54 with a further coder [@li-2023-llm-in-the-loop-thematic].
- Verdicts are judgements of one AI-assisted synthesis. Correlations dominate. The model is unfitted and linear.
- Ethics: public endpoints only, no identities stored, text scrubbed, nothing quoted, at most five posts per account,
  no contact, no raw redistribution. No ethics-board review is recorded. Children may be among the posters.
  Suicide reported without method or name. Simulated personas used only in internal brainstorming and are not
  informants, data or results.

### 14-conclusion.md (360): The situation, exposed

No recommendations, no "should", no outlook, no list, no new numbers beyond one or two already used.
1. Return to the pile and follow it once round, using only what was found: a teacher with a few seconds for an answer;
   a pupil able to infer that and now able to produce the answer without doing it; a parent asked, or asking, to
   stand in, with help that can hurt and a struggle that invites control; a school and a ministry that see scores.
2. Say what is not known: whether the circle amplifies itself. The joins are the least measured part.
3. End on exposure, in short declarative sentences: the work is set, someone has to find out whether it was done and
   understood, and at present that cost has no agreed owner. The last sentence states the situation and stops.

### 15-statements.md (210): Statements

Four `###` subsections under `## Statements`, plus contributions.
- **AI assistance** (must be complete): the problem statement, five-body framing and propositions are the human
  author's. Claude models (Anthropic: Haiku 5.5, Sonnet 5.5, Opus 5.5), as specialised agents, did search, screening,
  extraction, social coding by both coders, synthesis, modelling, drafting and editing. No human has yet checked the
  article, validated the coding or read every source. The author must check it before submission and takes
  responsibility only after doing so. AI is not an author.
- **Data availability**: aggregate counts, evidence rows, model output and scripts are in the project repository
  `[REPOSITORY LOCATION: to be completed by the author]`. Downloaded sources and raw posts are kept locally and not
  redistributed, for copyright and privacy.
- **Funding**: `[FUNDING: to be completed by the author]`. Do not write "none".
- **Competing interests**: `[COMPETING INTERESTS: to be completed by the author]`. Do not write "none".
- **Author contributions**: `[AUTHOR CONTRIBUTIONS: to be confirmed by the author]`.

## Known gaps that stay open

- No direct evidence: T3, T4, S4, S6, P1 overrating, P6 polarisation, K1, M1, the investor half of M2, X1 instability.
- Thin or absent countries: NO, SG, CN teachers, TR official statistics, US and CH marking hours.
- The TALIS 2024 full stressor ranking could not be read here (PDF rendering unavailable).
- FLASH attainment results are not in the stored text.
- The figures are fixed. Fig1 shows hypotheses, and fig4 and fig5 include small cells, so their captions above are binding.

## Acceptance checks, run by each writer

`verify.py style en`, `verify.py citations en`, `verify.py numbers en`, then at the end `verify.py build en`,
each through the project interpreter from the project root. Build must report 9,000-11,000 words.
