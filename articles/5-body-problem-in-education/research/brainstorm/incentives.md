# Incentives and information brainstorm

Tags: [evidenced], [inferred], [speculative].

## Equilibrium of the inspection game

Student: do the work (cost c) or shirk, by copying or using AI (cost near 0, so the gain is g ≈ c). Teacher: check an item (cost k) or skip. A check catches a shirker with probability d and costs the shirker a penalty F. Catching is worth B to the teacher.

There is no pure-strategy equilibrium. If nobody checks, everyone shirks. If everyone works, checking is wasted. The mixed equilibrium is:
- Check probability q* = g / (d·F).
- Shirk probability s* = k / (d·B).

Each side's mixing rate is set by the *other* side's parameters. Three consequences:
1. Cheaper marking for the teacher (lower k) lowers shirking. A lighter student workload (lower c) lowers checking. Neither changes the party who acts.
2. Sampling is the equilibrium, not a failure. S4 ("the teacher cannot check everything") is the rational belief that q* < 1. Karau's evaluation-potential effect is the nearest evidence [evidenced, analogue only]. Rule 5 therefore applies to T2: checking every item is not the benchmark.
3. Generative AI cuts g (copying a plausible answer is nearly free) and cuts d (detectors misfire, and Liang 2023 reports bias against non-native English writers). As d→0, q* exceeds 1. Checking then has no deterrent value, shirking becomes the pure strategy, and the check stops carrying information [inferred]. Homework's role as a signal collapses first. Its role as practice depends on the student.

F is small for homework, because grades on low-stakes work barely matter. So q* is high wherever F is small [inferred]. The system needs frequent checking exactly where checking is least affordable.

## (a) Better question and framing

- Reframe as a chain of principals and agents, not five symmetric bodies. Ministry → school → teacher → student, with parents as an unpaid monitor and co-funder. Each link observes only a noisy signal of effort. A "five-body" metaphor hides who monitors whom.
- Separate **homework as practice** (the student gains) from **homework as signal** (others infer effort). The evidence on learning (TIMSS d = 0.186) bears only on practice. The author's loops mostly concern signalling [inferred].
- Ask where the cost of verification lands. The research question should be: who bears k, and who decides how large F is?
- Put the benchmark in the question. Compared with what? England's marking fell 2.2 h and 1.7 h a week after targeted action (GB 2019, DfE) [evidenced]. That shows the equilibrium moves with policy, so the system is not fixed.

## (b) Mechanisms and loops missed

1. **Goodhart ratchet.** The ministry measures scores, so schools and teachers produce measurable work, so homework becomes checkable (completion, quantity) rather than informative. Jacob 2003 found cheating in 4-5% of Chicago classrooms and strong sensitivity to incentives [evidenced]. Measurement falls in informational quality as stakes rise [inferred].
2. **Completion checking as a cheap signal.** A parent or teacher who checks completion pays low k but gets low d. Rosário 2015 found completion checks did not help [evidenced]. Shirkers satisfy them at no cost, so the signal pools honest and shirking students [inferred].
3. **Pooling and lemons.** If effort is indistinguishable, honest students lose the premium for effort and the market for credible grades unravels. The result is outside tutoring and high-stakes exams as separating devices, which is K1 and the KR spending of ₩29.2 trillion [inferred].
4. **Externality to households.** Verification cost moves to parents, who have no wage for it and bear the stress. Chinese policy bans exactly this (MEE 2021) [evidenced], which suggests ministries see the externality. Whether the ban binds is unknown.
5. **Adverse selection among teachers.** If checking cannot be done well, the conscientious bear the cost and leave. Part of the evidence points to pay and respect, not marking, as the leading reason (TR 2024, 79% "not valued"; KR 21% regret) [evidenced, union and TALIS press].
6. **Arms race.** Detectors raise AI use's cost slightly, so users move to paraphrasing tools. False accusations (78% of 49 Reddit cases, self-selected) lower trust and raise the cost of using the check at all [speculative].

## (c) Testable propositions

1. **AI and checking.** Teachers who learn that detection is unreliable cut spot-checks. *Falsified if* check frequency stays flat or rises after an AI-use shock, in teacher time-use diaries.
2. **Penalty size.** Shirking falls more with a small rise in check probability on high-stakes work than on low-stakes work. *Falsified if* homework weighting in the grade leaves copying unchanged in a randomised stakes experiment.
3. **Information.** Item-level feedback (high d) cuts copying more than completion checks (low d), at the same teacher time. *Falsified if* RCTs on checking type show equal effects. Rosário 2015 has this design in a small form (26 teachers).
4. **Complaint source.** In systems with strong accountability stakes (GB, US), staff complaints about data and administration rise faster than marking complaints. *Falsified if* marking complaints track admin complaints one-for-one. DfE 2025 has marking at 38% against 50% for data [evidenced]; a panel across years would test it.
5. **Externality.** Unpaid parental verification time is higher in the lowest income quintile only where tutoring is unaffordable. *Falsified if* time-use data show equal parental homework time across income. Kr's 87.6% vs 58.1% tutoring gap shows capacity differences exist [evidenced].
6. **Pooling.** Exam scores correlate more strongly with private tutoring spending than with homework hours across countries. *Falsified* if the reverse holds in PISA/TIMSS microdata.
7. **Stress.** Jerrim's modest accountability-stress link (TALIS, 40+ countries) means that moving k alone changes little in stress. *Falsified* if stress falls in proportion to marking hours in England's 2016-2019 panel.

## (d) Three findings that would most surprise an informed reader

1. **Marking is not the top complaint, and the scenario is contradicted.** Observed England marking was 6.0-6.3 h a week and Japan's roughly 2-3 h, against the 13.9 h scenario. DfE 2025 has marking at 38%, behind data work at 50% and administration at about 74%. The author's central teacher claim does not hold as stated.
2. **China's ban shows a ministry removing parents from checking, and measured stress fell.** The 2021 text forbids requiring parents to check or mark homework. A pre-post study (n = 28,398, no control) found lower depression and anxiety. This runs against P2 and M3, though the design is weak.
3. **Immediate feedback did not matter.** ManyClasses (38 classes, preregistered) found 0.002 [-0.05, 0.05] for immediate versus delayed feedback. S2's mechanism fails on timing, and the issue moves to content and detectability.

Gaps: no data on student beliefs about q (S4); no direct measure of k per item; no evidence for the investor half of M2.
