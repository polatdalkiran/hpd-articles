---
title: "The Five-Body Problem of Schooling: How Homework and Assessment Demands Travel between National Education Authorities, Schools, Teachers, Parents, and Students — Student Study Worksheet"
author: "H.P. Dalkıran"
date: "22.12.2026"
license: "CC BY 4.0"
source_article: "https://github.com/polatdalkiran/hpd-articles/blob/main/articles/5-body-problem-in-education/article.en.md"
source_doi: "PENDING: DOI"
generator_agent: "feynman-tutor"
---

# The Five-Body Problem of Schooling — Exam-Ready Student Study Worksheet

> **Study Guide Notice (`feynman-tutor`):** This first-principles worksheet translates the source preprint into intuitive concepts, visual models, and active-recall practice strictly grounded in `article.en.md`. It recommends no policy, teaching, or software fixes. Verify exact citations and empirical details in the primary publication:
> **[Source Article & Zenodo Record](https://github.com/polatdalkiran/hpd-articles/blob/main/articles/5-body-problem-in-education/article.en.md)** (Zenodo deposit: `PENDING: Zenodo DOI URL`) | **Repository Manuscript:** [article.en.md](https://github.com/polatdalkiran/hpd-articles/blob/main/articles/5-body-problem-in-education/article.en.md) | **DOI:** `PENDING: DOI` | **Version:** `2.3.0-preprint` | **Date:** `22.12.2026` | **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

> **Author's Scope, Positionality & Diagnosis-Only Note:** None of the author's 26 propositions is claimed to be universally experienced or established. Each is an inference drawn solely from **H.P. Dalkıran**'s life-cycle observations, initially rooted in **Türkiye**, to examine cross-national reflections and spark culturally and regionally grounded follow-up studies. The author declares developing **UnTrap** (an educational software application for pupils' metacognition and homework workflows) as a material competing interest, mitigated by a strict diagnosis-only design.

> **Recommended Reading Guide:** Do not read the long manuscript straight from page 1 to the end on your first pass. **Start with Section 14 (Conclusion and Future Research Agenda)** to grasp the main findings and the nine untested propositions (`T3, T4, S4, S6, P1, P6, K1, M1, X1`), then inspect **Sections 2–13** for the formal model, country data, and empirical verdicts as needed.

---

## 1. The Curiosity Hook & 100-Second Overview

- **The Paradox / Opening Question:** *Why does assigning a 10-question homework sheet take a teacher two minutes, while carefully checking those same sheets for 100 pupils demands almost three hours a day—and if the teacher cannot find those hours, who silently ends up paying the bill?*
- **The Core Problem:** Mass schooling runs on an **asymmetric verification cost**: creating work scales in minutes, but honestly checking whether each pupil did and understood it scales in hours, far exceeding the OECD TALIS 2024 average marking week of **4.6 hours** under the author's baseline scenario (**13.9 hours**).
- **What This Paper Proposes:** A diagnosis-only **five-body problem** framing across (1) **institutions responsible for national education** (ministries, federal or state departments, and national education authorities), (2) **schools**, (3) **teachers**, (4) **parents**, and (5) **students**, formalized through capacity limits, an inspection game, hyperbolic discounting, and a linear feedback matrix (`x_{t+1} = J x_t + z_t`) alongside **26 author propositions** (`T1–X1`).
- **Key Verified Evidence:** Across **275 sources** (**115** full-text, **95** abstract-only, **65** metadata-only never cited; **320/320** quote-verified rows), national indicators, and a model-coded sample of **18,695** public posts (**2,328** coded; **723** complaints; **419** double-coded), **0** propositions hold in full, **11** are partly supported, **6** are contested, **0** are contradicted, and **9** remain untested.
- **Boundary / Main Limitation:** Published studies mostly examine one actor at a time; no study in the library measures cross-body coupling matrix $J$ or its stability metric $r(J)$ across all five groups together. The formal model has zero empirically fitted parameters, and the social corpus is model-coded without human validation (describing sampled queries, not public prevalence).
- **Why It Matters Right Now:** Generative AI lowers the effort cost of student shortcuts and blurs detection while high-stakes exams keep demand high. Without measuring who bears checking costs across all five groups, reforms targeting just one group risk shifting strain to a neighbor instead of removing it.

---

## 2. Jargon-to-Intuition Decoder

| Academic Term | Plain-English Meaning | Everyday Analogy | Role in This Paper |
|---|---|---|---|
| **Five-Body Problem** | A linked system of five schooling actors—**national education authorities**, schools, teachers, parents, and students—where pressure on one spills onto the rest. | Five skaters holding hands on ice: one sudden tug swings everyone else out of balance. | Core framing (not literal orbital physics; power is unequal and clocks differ: days, months, years). |
| **Asymmetric Verification Cost** | Assigning tasks is fast; checking every answer honestly is slow. | Printing 100 parking tickets takes a minute; contesting and reviewing all 100 in court takes days. | Root bottleneck that moves across teachers, students, parents, and institutions. |
| **Capacity Threshold** ($\bar q$, $u$, $M_{\text{crit}}$) | The hard ceiling on the share of work ($\bar q$) a teacher can actually inspect given weekly hours $C$, pupil count $N$, items $n$, and time per item $\tau$. | A coffee bar with one espresso machine: once orders pass machine capacity, shots get rushed or skipped. | Separates manageable checking ($u \le 1$) from overload ($u > 1$) and sets critical class size $M_{\text{crit}}(\rho^*)$. |
| **Inspection Game** | A game-theory match where the student picks **work** or **shirk** and the teacher picks **check** or **skip**. | Ticket inspectors on a metro line: riders weigh the fare against odds of being checked and the fine. | Predicts **Regime 2** (partial random checks, $q^*, s^*$) vs. **Regime 1** (capacity trap: $s = 1, q = \bar q$). |
| **Hyperbolic Discounting** ($V(\Delta_f)$) | Future rewards lose pull sharply as waiting time $\Delta_f$ grows: $V(\Delta_f) = A_r / (1 + \kappa \Delta_f)$. | A crisp $10 snack right now beats a $15 gift card that arrives next month. | Explains why delayed exam grades compete poorly against instant phone/game rewards, raising temptation $g$. |
| **Goodhart's Law** (4 variants) | Once a score becomes a high-stakes target, institutions game the score rather than the underlying goal (regressional, extremal, causal, adversarial). | Paying call-center staff purely for "calls ended per hour" produces rapid hang-ups, not solved problems. | Explains curriculum narrowing (Au, 2007), Chicago score targeting (Neal & Schanzenbach, 2010), and tactical grade appeals (Ofqual, 2014). |
| **Reverse Causation** | Cause and effect point backward from the naive story. | Carrying umbrellas correlates with rain, yet umbrellas do not cause storms. | Explains why parental homework help shows a negative link to test scores: struggling children trigger tighter parental control (Dumont et al., 2014). |
| **Generative AI Offloading** | Using chatbots to finish assigned work instead of doing the mental effort oneself. | Taking an escalator in a gym workout: you reach the top fast without training your legs. | Cuts shirking cost $c_a$ and lowers detector reliability $d$, pushing the inspection game toward Regime 1. |
| **Shadow Education** | Paid private tutoring, cram schools, and test-prep courses running alongside public schooling. | Buying an extra private windshield because you distrust the factory wiper blades. | Absorbs family exam anxiety when public rules cap homework (e.g., 80.0% participation in South Korea, 2024). |
| **Spectral Radius** ($r(J)$) | A single number summarizing whether shocks in a coupled linear system fade out ($r(J) < 1$) or snowball outward ($r(J) > 1$). | Microphone feedback: below threshold the squeal dies away; above threshold it screams louder. | Formal test for proposition `X1`—currently unmeasured because no study estimates all cross-body links in $J$. |
| **Evidence Grades (A–D)** | Four-tier rating of the strongest study behind a verdict (A: syntheses/censuses/large surveys; B: RCTs/longitudinal; C: snapshot/union polls; D: news/social posts). | A weather forecast rating: satellite ensemble vs. looking out one kitchen window. | Keeps high-grade surveys separate from union polls, journalism, and model-coded social posts. |
| **Diagnosis-Only Scope** | Mapping how a mechanism behaves without recommending or ranking policy, teaching, or software fixes. | A doctor reading an X-ray accurately before prescribing any surgery or medication. | Protects against advocacy bias (especially given the author's UnTrap competing interest) and respects unmeasured parameters. |

---

## 3. First-Principles Concept Map & Visual Models

### Diagram 1 — The Five Coupled Bodies & Hypothesized Feedback Loops

Arrows show the author's *hypothesized* causal directions (not measured whole-system strengths). Notice **Body 1** uses the v2.3.0 definition: **National Education Authorities**.

```mermaid
flowchart LR
    B1["1. National Education Authorities (Ministries, Federal/State Depts)"]
    B2["2. Schools (Leaders, Test Targets, Audits)"]
    B3["3. Teachers (Checking Load L, Capacity C)"]
    B4["4. Students (Effort vs. Shirking / AI S)"]
    B5["5. Parents (Home Control & Demand P)"]

    B1 -->|"A to H: Targets (+) or Caps (-)"| B2
    B2 -->|"H to L: More Volume (+) & R4 Metric Distortion"| B3
    B3 -->|"L to S: Thinner Checking (+) & R2 Feedback Delay"| B4
    B4 -->|"S to L: Doubtful / AI Work (+)"| B3
    B3 -->|"L to H: Tired Teachers Assign Less (-)"| B2
    B4 -->|"S to P: Struggle Draws Control (+)"| B5
    B2 -->|"H to P: Homework Reaches Home (+)"| B5
    B5 -->|"P to H: Family Homework Demand (+)"| B2
    B5 -->|"P to L: R3 Parent Complaints (+)"| B3
    B4 -->|"S to A: Weak Results Raise Targets (+)"| B1

    D1["Weakened Brake D1: Pay Raises Alone (No Time Relief)"] -.->|"Does not lower rho_eff"| B3
    D2["Weakened Brake D2: Homework Caps Alone (Exams Kept)"] -.->|"Spills to Shadow Tutoring"| B5
```

- **Four Reinforcing Loops (Amplify Strain):**
  - **R1 (Marking bottleneck & superficiality):** More volume ($H$) raises load ($L$) and shrinks checking depth ($\bar q$), weakening learning ($S$) and inviting compensatory targets ($A$).
  - **R2 (Feedback collapse & AI escape):** Overload stretches feedback delay ($\Delta_f$), shrinks felt value $V(\Delta_f)$, encourages AI shortcuts ($S$), and increases verification cost ($L$).
  - **R3 (Parent offloading & backlash):** Teacher overload pushes daily checking to parents ($P$), sparking homework conflict and rebounding onto teachers as complaints ($P \to L$).
  - **R4 (Metric distortion & audit waves):** High-stakes score targets ($A$) drive test-focused volume ($H$) and paperwork, narrowing teaching and fueling new audits (Campbell / Goodhart).
- **Two Weakened Balancing Loops:** **D1** (higher pay alone leaves daily checking ratios $\rho_{\text{eff}}$ unchanged) and **D2** (homework bans without exam reform push demand into private tutoring and parent anxiety).

### Diagram 2 — The Inspection Game & Capacity Threshold Decision Flow

```mermaid
flowchart TD
    Start["Single Assigned Item: Student (work vs. shirk) & Teacher (check vs. skip)"]
    Calc["Compute Required Deterrence Share: q* = g / (d * F), where g = (c - c_a) - V(Delta_f)"]
    Cap["Compare Against Feasible Checking Ceiling: q_bar = min(1, C / (N * n * tau))"]
    Regime2["Regime 2: q* <= q_bar (Unconstrained Mixed Equilibrium)"]
    Regime1["Regime 1: q_bar < q* (Capacity Trap Collapse)"]
    Out2["Random Partial Checking (q*) & Partial Shirking (s* = k / (d * B))"]
    Out1["Student Always Shirks (s = 1); Teacher Hits Ceiling (q = q_bar) or Quits (q = 0)"]
    AI["External Shock: Generative AI lowers shortcut cost (c_a) & detection odds (d)"]

    Start --> Calc --> Cap
    AI -.->|"Pushes q* UP"| Calc
    Cap -->|"Capacity Sufficient"| Regime2 --> Out2
    Cap -->|"Capacity Exceeded"| Regime1 --> Out1
```

### Diagram 3 — Reverse Causation in Parental Homework Help

```mermaid
flowchart LR
    Naive["Naive Reading: Controlling Parent Help --> Lower Test Scores"]
    Actual1["Actual Longitudinal Path (Dumont et al., 2014): Prior Student Struggle"]
    Actual2["Triggers Tighter / Controlling Parental Help"]
    Actual3["Accompanies Lower Subsequent Gains"]
    Fixed["US Child Fixed Effects (Bodovski et al., 2022): Link Disappears Within Same Child"]

    Actual1 --> Actual2 --> Actual3
    Actual3 -.->|"Reciprocal Loop"| Actual1
```

### Worked Real-World Scenario — Exact Arithmetic vs. Observed OECD Mean

Walk step-by-step through the author's baseline scenario (`research/model.json`, Table 1a–1b and Table 3 of `article.en.md`):

1. **Inputs (Author's Test-Item Scenario):**
   - Classes $K_{\text{cls}} = 5$, pupils per class $M_{\text{pup}} = 20$ $\Rightarrow$ $N = 100$ pupils.
   - Daily items $Q_{\text{day}} = 10$ $\Rightarrow$ weekly items $n = 5 \times 10 = 50$ per pupil ($N n = 5{,}000$ items/week).
   - Checking time per item $\tau = 10\text{ s}$.
2. **Weekly Full-Checking Demand ($W$):**
   $$W = 100 \times 50 \times 10\text{ s} = 50{,}000\text{ s/week} = 13.89\text{ h/week}\ (\mathbf{13.9\text{ h/week}}\text{ rounded})$$
   Per day: $10{,}000\text{ s} = 166.7\text{ min}$ (rounded to 170 min in the author's brief) = **52.1%** of an eight 40-minute-lesson day ($T_{\text{day}} = 320\text{ min}$, $\delta = 0$), or **83.3%** of five single lessons (200 min). Over a 180-day year: **500 hours**.
3. **Compare to OECD TALIS 2024 Benchmark ($C = 4.6\text{ h/week} = 16{,}560\text{ s}$):**
   - Capacity utilization: $u = W / C = 50{,}000 / 16{,}560 \approx \mathbf{3.02}$ (over triple capacity).
   - Max feasible checking share: $\bar q = \min(1, 16{,}560 / 50{,}000) \approx \mathbf{0.33}$ (about 1 in 3 items).
   - Reversed view: $4.6\text{ h/week}$ leaves only **33.1 seconds per pupil per day** (**3.3 seconds per item**). At $\tau = 10\text{ s}$, full checking fits at most **$N n \le 1{,}656$ weekly items**.
4. **Sensitivity Checks (Written-Work & Disruption):**
   - Written scenario ($Q_{\text{day}} = 4, n = 20, \tau = 10\text{ s}$): $W = 20{,}000\text{ s} = \mathbf{5.6\text{ h/week}}$, $u \approx \mathbf{1.21}$, $\bar q \approx \mathbf{0.83}$.
   - Longer written answers ($\tau = 60\text{ s}, N = 100, \delta = 0$): $W_{\text{day}} = \mathbf{400\text{ min/day}}$ ($\rho_{\text{eff}} = \mathbf{1.25}$), exceeding the entire 320-minute instructional day.
   - Critical class size at a 20% daily ceiling ($\rho^* = 0.20$, written, $\tau = 10\text{ s}$): $M_{\text{crit}} = \mathbf{19.2}$ pupils ($\delta = 0$), drops to **16.3** ($\delta = 0.15$), and **14.4** ($\delta = 0.25$).

> **Key Caveat:** Neither $\tau = 10\text{ s}$ nor daily 10-item submission comes from an empirical source. The gap between 13.9 h and 4.6 h proves exact arithmetic, *not* that typical teachers mark 13.9 hours weekly—typical teachers either assign fewer items or check more briefly.

### Section 14 Research Agenda — All 9 Untested Propositions (`Table 9`)

| ID | Proposed Research Field | New Metric / Instrument | Open Problem | Testable Sub-Proposition | Synchronized Multi-Actor Survey / Study System |
|---|---|---|---|---|---|
| **T3** | Verification-cost economics | Reteaching-displacement index (minutes lost/week) | Separating marking load from general admin time | Higher weekly checking load reduces verified reteaching minutes within the same term | Time-use diaries linked with classroom observation logs |
| **T4** | Teacher cognitive ergonomics | Whole-class diagnostic recall error rate | Lab working-memory tasks (3–5 chunks) vs. classroom tracking | Teacher accuracy tracking per-pupil topic gaps drops sharply as class size grows | Longitudinal teacher-recall audits paired with student item logs |
| **S4** | AI-era assessment deterrence | Student perceived-audit probability ($\hat q$) | Whether pupils estimate teacher checking limits accurately | Pupils' perceived chance of detailed checking falls as assigned volume per pupil rises | Linked teacher workload and pupil belief questionnaires |
| **S6** | Classroom social loafing | Identifiability-effort gap across task formats | Separating crowd-hiding from low task value | Effort drops more on low-audit group or routine tasks than on closely checked work | Repeated classroom task panels matching audit rate to effort |
| **P1** | Family attribution studies | Parent-child calibration gap (estimated vs. tested score) | Separating true belief bias from missing school feedback | Overestimation of pupil ability persists even when timely rubric feedback is provided | Matched parent-expectation and pupil-assessment cohorts |
| **P6** | Household spillover dynamics | Post-work homework friction & polarization index | Class differences vs. bimodal split into extremes | Rising homework conflict splits families toward disengagement or strict control | Multi-wave evening diary panels across income strata |
| **K1** | School-market auditing | Audited private-vs-public diploma-grade discrepancy | Separating press allegations from systematic inflation | Competitive exam pressure correlates with upward drift in school-assigned grades | National administrative audits linking school and blind-exam scores |
| **M1** | Institutional ethnography | Policy-churn & directive-turnover index | Unobserved internal incentives inside education authorities | Internal political cycles predict directive volume and school-level audit stress | Confidential multi-country interviews of authority officials and principals |
| **X1** | Multi-body systems science | Cross-body coupling matrix ($J$) & spectral radius ($r(J)$) | Escalating instability vs. chronic strained steady state | Cross-body shocks propagate across at least three actors within one academic year | Synchronized five-actor longitudinal surveys in identical school cohorts |

---

## 4. Higher-Order Encoding: Compare, Contrast & Boundaries

### Compare & Contrast Matrix

| Dimension | Author's Original Account (26 Propositions) | Verified Empirical Record (`article.en.md`) | When It Breaks / Boundary Limit |
|---|---|---|---|
| **Teacher's Top Problem (`T1`, `T2`)** | Marking is the #1 teacher issue at ~170 min/day (13.9 h/week). | **Contested (Grade A):** OECD TALIS 2024 mean marking = **4.6 h/week**; marking stress (**40.3%**) trails admin (**51.7%**) and parent concerns (**41.6%**). England Wave 4 (2025): marking ranks **6th of 6** (**38%** vs. admin **71%**). | Marking can still spike locally; the arithmetic holds whenever $N$, $n$, and $\tau$ match the scenario. |
| **Student Disengagement (`S2`, `S5`)** | Missing immediate feedback is the root cause; dopamine beats delayed grades. | **Contested (Grade A):** Feedback helps on average ($d = 0.55$; **17%** negative), yet multi-day college delay had effect **0.002** (95% CI $[-0.05, 0.05]$; Fyfe et al., 2021). Simple dopamine claim disputed. | E-homework beats paper in K-12 ($g = 0.309$; Yang et al., 2026), stronger on assignments (**0.368**) than exams (**0.253**). |
| **Parental Help (`P2`, `P4`, `P5`)** | Policies push checking home; parents replace help with bans/threats, hurting scores. | **P2 Contested (Grade C), P4 Partly Supported (Grade A):** China banned parent checking (2021) & France banned primary written homework (1956), yet family demand persists. Negative help-score link ($r = -0.15$; Barger et al., 2019) shrinks to zero with child fixed effects (Bodovski et al., 2022). | Autonomy support helps math ($r = +0.133$), unlike controlling help ($r = -0.153$; Jiang et al., 2023). |
| **National Authority Targets (`M2`, `M3`)** | Score targets serve politicians & investors and trigger a lower-level efficiency collapse. | **M2 Partly Supported (Grade C), M3 Contested (Grade A):** PISA shapes reforms, but **zero** stored sources test investor signaling. Accountability adds stress (Jerrim & Sims, 2021) *and* coincided with US grade-4 math gains (**+0.22 SD**; Dee & Jacob, 2011). | Reading stayed null under NCLB, and 71% of US districts cut non-tested subjects (2006 CEP survey). |
| **Country Counter-Examples** | Hours directly predict burnout and quitting everywhere. | **Pattern bends across cultures:** Japan logs the longest week (**55.1 h**, TALIS 2024) yet above-OECD job satisfaction; South Korea logs fewer hours (**43.1 h**, press) yet **56.9%** parent-complaint stress & **21%** career regret. | Cross-system surveys mix self-report norms; Australia/Russia/Spain/Argentina/Singapore unverified claims were stripped in the 15 Dec 2026 audit. |
| **Alternative Explanations** | Strain originates in verification bottlenecks across five bodies. | Three rival accounts also fit parts of the data: (1) underfunding & low standing, (2) credential competition from families, (3) Western/teacher survey bias. | Library cannot settle where the chain starts; rivals disagree on the trigger, not on pairwise existence. |

### What Would Falsify the Model (Section 3) + Omitted Players (Section 13)
1. **Falsifier 1:** Pupils' beliefs about teacher checking rates ($\hat q$) show zero link to their effort.
2. **Falsifier 2:** Heavier marking loads show zero link to checking depth or assigned volume.
3. **Falsifier 3:** Longitudinal tracking shows zero return path from controlling parental help to later student effort.
4. **Omitted Commercial Actors (6th & 7th Players):** Paid **private tutoring / shadow education** and **AI / EdTech platforms** enter the model only as outside shocks ($z_t$, $c_a$, $d$) rather than strategic actors with their own goals.

---

## 5. Common Misconceptions ("Exam Traps")

1. **Trap 1:** *"The paper proves the five-body problem is a universal crisis happening the same way in every country."*
   - **Why it sounds tempting:** The paper compares 12 countries and uses a physics-sounding title.
   - **What the article actually shows:** The author explicitly states **none** of the 26 propositions is claimed to be universal; all originate from life-cycle observations rooted in Türkiye. Whole-system coupling (`X1`) is **untested** (`none` grade). Country patterns diverge sharply (e.g., Japan vs. South Korea vs. England).

2. **Trap 2:** *"Typical teachers spend 13.9 hours a week marking homework."*
   - **Why it sounds tempting:** That number appears in the abstract and Section 1.
   - **What the article actually shows:** **13.9 h/week** ($50{,}000\text{ s}$) is the author's *scenario arithmetic* ($100$ pupils $\times$ $50$ items/week $\times$ $10\text{ s}$). Observed OECD TALIS 2024 mean marking is **4.6 h/week**—less than one-third of the scenario (`T2` is **Contested**).

3. **Trap 3:** *"A meta-analysis link of $r = -0.15$ proves parents helping with homework harms children's grades."*
   - **Why it sounds tempting:** Negative correlations look like harmful interventions.
   - **What the article actually shows:** **Reverse causation** drives much of the link. Longitudinal German data (Dumont et al., 2014) show struggling children trigger tighter, controlling help, and US child fixed-effects analysis (Bodovski et al., 2022) makes the average association disappear. Style matters too: autonomy support in math correlates positively ($r = +0.133$).

4. **Trap 4:** *"In the primary social-media corpus, 28.9% of the global public complains about teachers and 7.2% about marking."*
   - **Why it sounds tempting:** Percentages with 95% Wilson intervals look like public opinion polls.
   - **What the article actually shows:** Those are **multi-label shares inside 723 model-coded complaints** (drawn from 18,695 posts on Bluesky, Hacker News, and Stack Exchange; zero human coders; **48.8%** speakers coded "other"). Only **English** search terms explicitly named marking, so shares reflect query wording and platform bias, *not* population prevalence.

5. **Trap 5:** *"The study found zero evidence that homework or accountability ever helps students."*
   - **Why it sounds tempting:** The paper focuses heavily on strain, shortcuts, and metric gaming.
   - **What the article actually shows:** On TIMSS, homework time shows a small positive gap ($d = 0.186$; $0.256$ at grade 8, near zero at grade 4; Ozyildirim, 2021). Under US NCLB, grade-4 math rose **+0.22 SD** (Dee & Jacob, 2011), and safeguarded AI tutors outperformed unguarded chatbots (**-17%** exam harm when removed; Bastani et al., 2025).

6. **Trap 6:** *"Because `article.en.md` lists China's Double Reduction, France's 1956 ban, and AI tutors, the paper recommends adopting them."*
   - **Why it sounds tempting:** Table 7 reviews 15 real-world interventions.
   - **What the article actually shows:** The study is strictly **diagnosis-only**. Interventions appear solely as empirical test cases (checking brakes `D1` and `D2`). It recommends and ranks **no** policy, teaching, or software fix.

---

## 6. Active-Recall Questions & Self-Test Prompts

### Tier 1 — Conceptual Recall
1. Name all five actors in the v2.3.0 framing of the five-body problem, using the updated label for Body 1.
2. What distinguishes the **two equilibria** (Regime 1 vs. Regime 2) of the student-teacher inspection game?
3. Why does the author recommend reading **Section 14 before Sections 2–13**?
4. Define **reverse causation** using parental homework help, and explain why **diagnosis-only scope** matters alongside the author's competing interest.

### Tier 2 — Mechanism & Evidence Interpretation
1. Calculate weekly full-checking demand $W$, utilization $u$, and max checking share $\bar q$ for the author's baseline test scenario ($K_{\text{cls}}=5, M_{\text{pup}}=20, Q_{\text{day}}=10, \tau=10\text{ s}$) against $C = 4.6\text{ h/week}$ ($16{,}560\text{ s}$). How does $\bar q$ change in the written-work scenario ($Q_{\text{day}}=4$)?
2. Using OECD TALIS 2024 and England DfE Wave 4 (2025) figures, explain why proposition **`T1`** ("checking is the single biggest teacher problem") received a **Contested (Grade A)** verdict.
3. Why did the paper separate Section 9.2 (published discourse studies) from Section 9.3 (the 18,695-post primary corpus), and what do the inter-model $\kappa$ values (**0.68** relevance, **0.76** complaint stance) tell you about the limits of Section 9.3?
4. Contrast the empirical evidence for **Goodhart's Law / metric distortion** (`K2`, `M3`) with the unverified gap for **investor signaling** (`M2`) and **school competition** (`K1`).

### Tier 3 — First-Principles Transfer (Feynman Test)
1. *Explain to a parent without equations or jargon* why a teacher who cares deeply about students can still end up skimming homework while students turn to AI chatbots—and why both sides are reacting logically to their own constraints.
2. *Explain why banning homework or raising teacher pay alone* corresponds to weakened balancing loops **D2** and **D1**, referencing one real country case from Table 4 or Table 7.
3. *Design a 1-paragraph research pitch* targeting **any two** of the nine untested propositions (`T3, T4, S4, S6, P1, P6, K1, M1, X1`) using the Section 14 metrics and synchronized multi-actor survey systems.

<details>
<summary><strong>Self-Test Answer Key & Grading Rubric</strong></summary>

- **Tier 1.1:** (1) Institutions responsible for national education / national education authorities (ministries, federal or state departments), (2) schools, (3) teachers, (4) parents, and (5) students. *Full marks require Body 1 framed broadly, not just "ministry."*
- **Tier 1.2:** Regime 2 ($q^* \le \bar q$) is an unconstrained mixed equilibrium with partial random checking ($q^* = g / (dF)$) and partial shirking ($s^* = k / (dB)$). Regime 1 ($\bar q < q^*$) is a pure-strategy **capacity trap**: student always shirks ($s = 1$), and teacher checks at ceiling ($q = \bar q$) if $dB > k$ or quits ($q = 0$) if $dB \le k$.
- **Tier 1.3:** Section 14 gives the core diagnostic synthesis plus the structured research agenda (Table 9) for the 9 untested propositions (`T3, T4, S4, S6, P1, P6, K1, M1, X1`), letting readers orient themselves before diving into formulas, country tables, and citations in Sections 2–13.
- **Tier 1.4:** Reverse causation means poor prior pupil performance triggers tighter parental control, reversing the naive assumption that help caused lower grades (Dumont et al., 2014; Bodovski et al., 2022). Diagnosis-only scope prevents advocacy bias, important because the author is developing **UnTrap** (declared competing interest) and the model has no fitted parameters.
- **Tier 2.1:** Baseline test: $N=100, n=50 \Rightarrow W = 50{,}000\text{ s} = 13.89\text{ h/week}$ ($13.9$ rounded); $u = 50{,}000/16{,}560 \approx 3.02$; $\bar q \approx 0.33$ (33.1 s/pupil/day, 3.3 s/item). Written ($Q_{\text{day}}=4, n=20$): $W = 20{,}000\text{ s} = 5.56\text{ h/week}$ ($5.6$ rounded); $u \approx 1.21$; $\bar q \approx 0.83$.
- **Tier 2.2:** TALIS 2024 (27 OECD systems): marking stress **40.3%** trails admin **51.7%** and parent concerns **41.6%**. England Wave 4 (2025): marking ranks **6th of 6** (**38%**) behind admin (**71%**), behavior follow-up (**59%**), data (**50%**), parent communication (**50%**), and planning (**41%**).
- **Tier 2.3:** To prevent pooling external peer-reviewed studies with the authors' own sample. Two AI models (Claude Haiku 5.5 and Sonnet 5.5) double-coded 419 posts with **no human coder**; $\kappa = 0.68$ (on-topic) and $0.76$ (complaint stance, among 194 both-relevant) show moderate-to-good inter-model consistency, yet disagreements were unresolved and external studies warn LLM coding can diverge when human coders check it (Dai et al., 2023).
- **Tier 2.4:** `K2` (Partly supported, Grade A): high-stakes testing narrows instruction (Au, 2007), drives staff cheating (4–5% Chicago classrooms; Jacob & Levitt, 2003), and prompts tactical grade appeals (Ofqual, 2014), though direct homework mandates are unmeasured. `M3` (Contested, Grade A): stress correlates with accountability (Jerrim & Sims, 2021) alongside US grade-4 math gains (+0.22 SD; Dee & Jacob, 2011). `M2` (Partly supported, Grade C): PISA drives reforms, zero investor-signaling evidence. `K1` (Untested, Grade D): Turkish private-school grade inflation relies only on press allegations (Sözcü, 2023).
- **Tier 3.1 (Checklist):** Mentions (a) quick to assign vs. slow to verify, (b) hitting the daily/weekly time ceiling $\bar q$, (c) delayed grades losing value (hyperbolic discounting), (d) AI lowering shortcut cost $c_a$ and blurring detection $d$, (e) rational best response under Regime 1 trap rather than moral laziness.
- **Tier 3.2 (Checklist):** **D1** (pay raises don't reduce $\rho_{\text{eff}}$; e.g., Turkey pay/standing complaints vs. Japan long hours with high satisfaction), **D2** (homework caps leave exam selection intact; e.g., France's 1956 ban amid ongoing parent demand, or China's 2021 Double Reduction alongside parent anxiety/Weibo criticism over Gaokao and tutoring costs, or Korea's 80.0% private tutoring participation).
- **Tier 3.3 (Checklist):** Selects two IDs from `T3, T4, S4, S6, P1, P6, K1, M1, X1`, names exact Table 9 metric (e.g., $\hat q$ for `S4`, $J$ and $r(J)$ for `X1`, policy-churn index for `M1`), and specifies synchronized multi-actor data collection (same schools/cohorts across repeated terms).

</details>

---

## 7. One-Page Quick-Revision Cheat Sheet

- **Core Thesis in 1 Sentence:** Assigning homework and tests takes minutes while checking them thoroughly takes hours, and nobody across mass schooling's five bodies—national education authorities, schools, teachers, parents, and students—currently owns that verification cost.
- **Key Equations to Know Cold:**
  - Checking ceiling: $\bar q = \min\!\left(1, \frac{C}{N n \tau}\right)$, load ratio $u = W / C$
  - Critical class size: $M_{\text{crit}}(\rho^*) = \frac{60\,T_{\text{day}}(1-\delta)\,\rho^*}{K_{\text{cls}} Q_{\text{day}} \tau}$
  - Hyperbolic delay: $V(\Delta_f) = \frac{A_r}{1 + \kappa \Delta_f}$, temptation $g = (c - c_a) - V(\Delta_f)$
  - Regime 2 equilibrium: $q^* = \frac{g}{dF}$, $s^* = \frac{k}{dB}$; Regime 1 trap triggers when $\bar q < q^*$
  - Linear coupling: $x_{t+1} = J x_t + z_t$ (unstable if spectral radius $r(J) > 1$; unmeasured)
- **Top Verified Numbers to Remember:**
  - **26 propositions:** 0 supported in full | **11** partly supported | **6** contested | 0 contradicted | **9** untested (`T3, T4, S4, S6, P1, P6, K1, M1, X1`).
  - **Library & corpus:** 275 sources (115 full-text, 95 abstract-only, 65 metadata-only); 320/320 quote-verified rows; 18,695 posts (2,328 coded, 723 complaints, 419 double-coded, $\kappa = 0.68 / 0.76$).
  - **Checking math vs. reality:** 13.9 h/week scenario vs. **4.6 h/week** OECD TALIS 2024 mean (**51.7%** admin stress, **41.6%** parent concerns, **40.3%** marking).
  - **Country anchors:** Japan **55.1 h/week** (above-OECD satisfaction); Korea **56.9%** parent-complaint stress, **80.0%** tutoring (**29.2T KRW**); England **38%** marking vs. **71%** admin; US **84%** time shortage (combined duties), **26%** teen ChatGPT use (2024); WHO HBSC **63%** girls / **43%** boys schoolwork pressure (2021/22).
  - **Key effect sizes:** TIMSS homework $d = 0.186$; feedback $d = 0.55$ (17% negative); college delay $0.002$; K-12 e-homework $g = 0.309$; parental help $r = -0.15$ (disappears in fixed effects); unguarded AI **-17%** exam after removal; NCLB grade-4 math **+0.22 SD**.
- **5-Sentence Feynman Final Check:**
  1. Five schooling actors—national education authorities, schools, teachers, parents, and students—pass homework and assessment demands among one another, starting from the author's Türkiye-rooted observations rather than a universal claim.
  2. Checking every answer carefully takes far more human time than assigning it, pushing overloaded teachers toward a sharp capacity ceiling $\bar q$.
  3. Below the deterrence threshold, delayed grades and generative AI shortcuts pull the classroom into a capacity trap where shallow checks and shortcuts reinforce each other.
  4. Strain spills onto parents (often looking like reverse causation in score correlations), rebounds as parent complaints, and meets Goodhart-style score gaming from schools and authorities.
  5. Published studies verify many pairwise links, but **whether all five bodies form an unstable spiral (`X1`)—along with `T3, T4, S4, S6, P1, P6, K1, M1`—remains open for synchronized multi-actor research.**
- **Spaced-Repetition Schedule:** **Day 1** (Tier 1 self-test) $\to$ **Day 3** (redraw Diagrams 1 & 2 from memory, check `D1`/`D2`) $\to$ **Day 7** (Tier 2 calculations + all 6 Exam Traps) $\to$ **Day 21** (Tier 3 teach-back + Section 14 `Table 9` recall).
