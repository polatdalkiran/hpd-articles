# Systems brainstorm: taking the five-body metaphor seriously

Tags: [evidenced], [inferred], [speculative]. Evidence memos are cited by file.

## Minimal model (all symbols observable)

Teacher marking load and turnaround:
- M = N·h·m·τ, with N pupils, h items set per pupil per week, m share of items actually marked, τ minutes per item.
- Utilisation ρ = M / C, where C is weekly hours available for marking (TALIS or DfE hours minus other tasks).
- Return delay D ≈ D0 / (1 − ρ) for ρ < 1, a queueing form. When ρ ≥ 1 the backlog grows and m falls.

Homework volume and student effort:
- dh/dt = a·A + b·Π − c·(ρ − 1)+
- A is accountability pressure on the school (inspection, league-table or exam stakes). Π is parental demand for homework.
- The last term is the throttle: overloaded teachers set less, or only tick completion.
- Student effort e = e0 + κ·p, where p = m·q is the perceived probability of being checked at quality q.
- Effort falls with AI substitution s: de/dt = −λ(e − e0 − κp) − σ·s.

Parents and reciprocity:
- Parental help P_h grows with child difficulty d (Dumont 2014: low achievement predicts later control).
- d rises as e falls. Intrusive help has r ≈ −0.15 (Jiang 2023) and feeds back into d.
- Loop gain G = (∂h/∂A)(∂e/∂h)(∂d/∂e)(∂P_h/∂d)(∂d/∂P_h). The system is unstable only if G > 1, or if the delays are long enough at G < 1.

## (a) Better question and framing

1. **Stability, not cause.** Ask which couplings have gain above 1, in which country and period. The current question asks whether the account is supported. [inferred]
2. **Drop "five-body problem".** The metaphor fails in four places:
   - Couplings are non-reciprocal. The ministry shapes the teacher far more than the reverse, so there is no Newton's third law.
   - The system is dissipative and capacity-limited, not conservative.
   - Timescales differ: ministry reform runs in years, exams in months, homework in days. Separated timescales behave like nested slow-fast systems, not three equal masses.
   - Nothing in the memos shows chaos. [inferred]
3. **Better framing: a cascade of capacity-limited queues with delayed, non-reciprocal feedback.** Use "bodies" for readers, but present the model as the formal object. [speculative]
4. **Separate flow from state.** The author's 13.9 h is a flow scenario. Observed GB marking is 6.0-6.3 h (2019). The question is who sits at ρ ≥ 1, not the mean. The mean can sit at ρ < 1 while a tail of teachers (several classes, many items) exceeds 1. The memos hold no distribution. [evidenced: means only, ev-teacher]

## (b) Mechanisms and loops the author missed

1. **Overload is a negative feedback on homework** (the −c(ρ−1)+ term). The author tells a snowball story; saturation can brake it. England cut marking hours by 2.2 h and 1.7 h (2016-2019) after targeted action. [evidenced, ev-west] Whether saturation lowers homework volume or only checking quality is untested. [inferred]
2. **Quality drops before volume.** When ρ ≥ 1, m falls first (completion ticks). Students then learn p is low. This is the real S4/S6 mechanism and has no direct test. [inferred]
3. **Threshold, not slope, in delay.** ManyClasses found immediate versus delayed feedback had an effect of 0.002 (ev-learning). That fits D below a critical value. Delay costs may appear only near ρ → 1, when return takes weeks. [speculative]
4. **Reciprocal parent loop.** Struggling children attract more control, and control worsens struggling (Dumont 2014, DE). Child fixed effects erase the association (ECLS-K, US). The loop may be an artefact of selection. [evidenced]
5. **Exogenous drivers outside the five bodies:**
   - Private tutoring supply (KR 2024: ₩29.2 trillion).
   - Generative AI as a variable that cuts the cost of completing homework (σ·s).
   - Labour-market scarcity of teachers (attrition).
   These are missing variables. [inferred]
6. **Attrition as hidden coupling.** Leavers raise the load N·h per remaining teacher, so C effectively falls. England: 13% of those considering leaving left within a year, against 4% (2025). [evidenced, correlational] That turns teacher stress into a fast-acting reinforcing loop.
7. **Policy as controller with delay.** Ministries react to yearly results with multi-year reforms. A delayed controller on a faster plant produces oscillation; the NASUWT 62% "constant change" figure (GB 2025, union) fits churn. [speculative]
8. **Dumping and displacement.** A ban in one place relocates load to another body. The 2021 Chinese rule bans parental checking, yet craft tasks still land on parents (D); stress fell in a pre-post study (n=28,398, no control). [evidenced, weak]

## (c) Testable propositions and falsifiers

1. **Utilisation tail.** A minority of teachers exceed ρ = 1, and they set less homework or mark a smaller share. *Falsified* if TALIS or DfE teacher-level data show no negative association between marking hours and homework set, or no tail.
2. **Delay threshold.** Feedback effects on learning are flat for D up to a few days and drop beyond roughly two weeks. *Falsified* by a dose-response study with return times from 1 day to 4 weeks showing a linear or null slope throughout.
3. **Checking probability drives effort.** Within a class, students told that work is sampled (p fixed and random) put in more effort than students told completion is the only check. *Falsified* by a randomised variant of Rosário 2015 with equal effort. Karau's social loafing evidence is the analogue only.
4. **Parent loop dies under fixed effects.** Reciprocal control-achievement effects vanish in child fixed-effects panels in other countries (KR, JP, TR). *Falsified* if a longitudinal cohort shows a significant within-child effect of intrusive help on later achievement.
5. **Saturation brake.** Where marking hours fell after policy (England), homework volume fell little. If marking relief changes homework volume, then volume is not only marking-driven. *Falsified* by panel data showing no link between the change in marking hours and the change in homework set.
6. **AI shifts the thresholds.** AI use s raises the exam-homework gap (Glass-Kang: 14% to 55% scoring below homework mark, one US university). *Falsified* by multi-country panel data where the gap is flat while AI use climbs.
7. **Attrition amplifies.** Schools with higher vacancy rates show higher marking hours per remaining teacher and higher further exit. *Falsified* by a school-level panel with no vacancy effect on exit.

## (d) Three findings that would most surprise an informed reader

1. **The author's marking figure is several times too high.** Observed GB 6.0-6.3 h a week (2019) and JP 2-3 h (2022), against 13.9 h from the scenario (ev-teacher). Reported marking complaints are also not first: 38% in England (2025), 7.2% of coded social complaints. [evidenced]
2. **The immediate-feedback root cause is contradicted for timing.** ManyClasses (38 classes, preregistered): 0.002 [−0.05, 0.05]. [evidenced]
3. **China banned parental checking by decree, and measured stress fell.** This is the opposite of P2 (n=28,398, pre-post, no control). In Japan, with the longest hours in TALIS, fulfilment is above average (ev-east). The social corpus also shows policy complaints as a minority (Ministry 16.7%, K1 1.2%). [evidenced]
