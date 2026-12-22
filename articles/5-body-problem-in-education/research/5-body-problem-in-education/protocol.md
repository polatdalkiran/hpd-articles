# Research Protocol: The Five-Body Problem of Schooling: How Homework and Assessment Demands Travel between National Education Authorities, Schools, Teachers, Parents, and Students

Version: 2.3 | Date: 22.12.2026 | Primary Language: `en` | Target Languages: `en`, `tr`, `zh`, `fr`, `es`, `de`, `ru`, `ko`, `sw`, `mn`, `ja`

> **Canonical Cross-Reference:** This protocol synchronizes and extends the pre-existing study protocol at [`../protocol.md`](../protocol.md) (`research/protocol.md`, dated 22.11.2026) and the original problem brief in [`.archive/prompt.md`](../../.archive/prompt.md). `research/protocol.md` remains preserved intact as the baseline study specification.

## 1. Scope & Core Question

**Research Question:** How do the demands placed on five coupled bodies (ministry, school, teacher, parent, student) around homework and assessment propagate and amplify one another, and how far does published empirical evidence and observed public discourse support the author's account?

**Diagnosis-Only Stance (Non-Negotiable):** The study **exposes the problem and proposes no solution**. Policies, pedagogical reforms, and technological interventions that others have proposed or implemented (e.g., China's Double Reduction, France's 1956 homework ban, England's teacher workload programme, Norway's free homework help, AI tutors) are strictly in scope as **empirical objects of study** (who proposed what, what happened) that test the model. No policy, pedagogical, or technological solution is recommended or ranked.

**Language Workflow:** All research, evidence verification, modeling, drafting, and quality gates execute strictly in **English (`en`) first**. Once verified, the English manuscript is translated into **Turkish (`tr`)** and the full defined multilingual set (`zh`, `fr`, `es`, `de`, `ru`, `ko`, `sw`, `mn`, `ja`) under identical readability, glossary, and anti-hallucination rules.

## 2. Conceptual Framework & Five-Body Notation

The five coupled bodies are **Institutions Responsible for National Education (`M`, ministries, federal or state departments, and national education authorities)**, **School (`K`)**, **Teacher (`T`)**, **Parent (`P`)**, and **Student (`S`)**, with cross-cutting structural/inequality effects (`E` / `X`).

To prevent symbol collisions across baseline materials, all modeling and prose use the unified notation anchored in `research/model.json` (preserved intact) and any extended sensitivity outputs in `research/parametric_model.json`:
- $K_{\text{cls}}$ (classes taught, base $5$), $M_{\text{pup}}$ (pupils/class, base $20$), $N = K_{\text{cls}} M_{\text{pup}}$ (total pupils, base $100$)
- $Q_{\text{day}}$ (daily items/pupil: $10$ test or $4$ written), $n = 5 Q_{\text{day}}$ (weekly items/pupil: $50$ or $20$)
- $\tau$ (checking seconds/item, base $10\text{ s}$), $C$ (weekly checking capacity in s/week, OECD TALIS 2024 benchmark $16{,}560\text{ s} = 4.6\text{ h/week}$), $W = N n \tau$ (weekly full-checking demand, $50{,}000\text{ s} = 13.9\text{ h/week}$ in the test scenario), $u = W / C$, $\bar q = \min(1, C / W)$
- Optional disruption-adjusted extension: $\delta \in [0, 1)$, $T_{\text{eff}} = (1 - \delta) T_{\text{day}}$, $\rho_{\text{eff}} = W_{\text{day}} / T_{\text{eff}}$, $M_{\text{crit}}$
- Inspection-game payoffs $(c, c_a, b, g, d, F, k, B, L)$ with $g = (c - c_a) - b$, $q^* = g / (dF)$, $s^* = k / (dB)$
- Hyperbolic feedback discounting $V(\Delta_f) = A / (1 + \kappa \Delta_f)$ where $\Delta_f$ is feedback delay
- Five-body state deviations $x = (A, H, L, S, P)^\top$, $x_{t+1} = J x_t + z_t$, and hypothesized causal-loop dynamics $R_1$–$R_4$, $D_1$–$D_2$

## 3. The Author's 26 Propositions (T1–X1)

Preserved verbatim in scope and identifiers from [`../protocol.md`](../protocol.md); each proposition receives an empirical verdict (`supported`, `partly supported`, `contested`, `contradicted`, or `untested`) alongside the highest relevant evidence grade (`A`–`D`):

### Teacher (T1–T7)
- **T1:** Homework and exam checking is the most important teacher problem.
- **T2:** 5 classes x 20 pupils x 10 items x 10 s = 10,000 s, about 170 min: over half of eight 40-minute lessons.
- **T3:** The load displaces reteaching, new content and help for weaker pupils.
- **T4:** Holding per-pupil and per-topic analytics in the head exceeds human limits.
- **T5:** Checking spills into private time and causes family problems.
- **T6:** Overload leads to superficial checking and wrong judgements that alter life courses.
- **T7:** Comparing pay and rights with the effort required erodes care and idealism.

### Student (S1–S7)
- **S1:** Students by nature dislike homework and exams.
- **S2:** A root cause is the lack of immediate feedback on what the work contributes.
- **S3:** The brain evolved to minimise effort, so it prefers phones, games and social media.
- **S4:** Students rationalise: "the teacher cannot check thousands of answers in detail".
- **S5:** Immediate reward (dopamine) outcompetes a delayed grade.
- **S6:** When teachers disengage, hiding in the crowd becomes the efficient strategy.
- **S7:** Homework becomes a burden to be eliminated with AI.

### Parent (P1–P6)
- **P1:** Parents overrate their child and blame failure on external distractions.
- **P2:** Teacher-parent cooperation policy moves daily homework checking onto parents.
- **P3:** Parents cannot solve forgotten content, hide it, or teach it with outdated methods.
- **P4:** They substitute control (bans, threats, punishment, completion checks) for help.
- **P5:** Compulsory joint homework damages the parent-child relationship, especially after work.
- **P6:** Families polarise into neglect or over-control, amplifying domestic problems.

### School (K1–K2)
- **K1:** Schools compete on national exam results for profit or reputation.
- **K2:** They push teachers toward more homework and exam-centred teaching, feeding the snowball.

### Ministry (M1–M3)
- **M1:** Ministries are pressured bureaucrats under politically appointed leaders.
- **M2:** Aggregate achievement is a political success metric and a signal to international investors.
- **M3:** Their measures trigger the teacher-parent-student sub-problem: lower efficiency, higher pressure, social crisis.

### System (X1)
- **X1:** The five bodies form a coupled, unstable "five-body problem" with reinforcing loops.

## 4. Country & Topic Scopes

**Countries (ISO alpha-2; `INT` for cross-national):**
- **Core:** `US`, `GB`, `FR`, `CN`, `KR`, `JP`, `NO`, `CH`, `TR`
- **Contrast where useful:** `FI`, `DE`, `SG`

**Topics (Source Manifests in `research/sources/` & `resources/library/`):**

| Topic / Manifest | Scope |
|---|---|
| `teacher-workload` | marking hours, working time, burnout, work-family conflict, pay, attrition |
| `assessment-feedback` | grading reliability, fatigue, bias, feedback effects and timing, consequences of grades |
| `homework-learning` | homework effects, time, motivation, procrastination, effort cost, reward, phones |
| `ai-homework` | generative-AI use, cheating, effects on learning |
| `parents-family` | involvement, math anxiety, conflict, control, ability, inequality, shadow education |
| `school-ministry` | accountability, league tables, teaching to the test, politics, PISA, growth and FDI |
| `countries-west` | US, GB, FR, NO, CH, plus FI and DE: statistics, policy, complaints, social effects |
| `countries-east` | CN, KR, JP, TR, plus SG: statistics, policy, complaints, social effects |
| `social-media` | published social-media studies and large complaint surveys on all five bodies |
| `official-statistics` | OECD TALIS, PISA, WHO HBSC, and national statistical/ministry reports |
| `turkiye` | Türkiye national exam, homework, private-school, and teacher-workload evidence |
| `framing` / `framing-add` | JD-R, SDT, hyperbolic discounting, attribution bias, cognitive dissonance, Goodhart/Campbell |
| `nash-add` | inspection-game and strategic compliance formalization |
| `5-body-problem-in-education` | incremental v2.1.0 gap-closure fetches (if any) |

## 5. Evidence Grading (A–D)

Preserved from [`../protocol.md`](../protocol.md):
- **A**: meta-analysis, systematic review, official census or large representative survey
- **B**: RCT, quasi-experiment, longitudinal study, peer-reviewed large sample
- **C**: cross-sectional or small study, union or NGO survey, working paper
- **D**: journalism, opinion, social media (illustration of discourse, never prevalence)

## 6. Epistemic, Search & Citation Rules

1. Every empirical claim traces to a stored source in `resources/library/<topic>/<id>/` and a verbatim quote in `research/evidence/*.jsonl`.
2. Report disagreement and null results with the same prominence as support.
3. A correlation is worded strictly as a correlation.
4. Numbers carry country, year, population, unit, and study design.
5. The author's arithmetic is explicitly labeled as a scenario, not an empirical observation.
6. Language is not country: social-corpus results (`research/social/`) are reported by language, explicitly noting model-only coding (`research/provenance.md`) and platform selection limits.
7. Cite only `full-text` sources (or `abstract-only` sources strictly for claims supported by their stored abstract, labeled in references). Never cite `metadata-only` sources.
8. Search in English plus relevant local languages for countries in scope when closing evidence gaps.

## 7. Verification Gates

Run from `articles/5-body-problem-in-education/`:
1. `../../.venv/bin/python -X utf8 ../../.shared/scripts/verify.py evidence` — 100% verbatim quote verification (`N/N verified`).
2. `../../.venv/bin/python -X utf8 ../../.shared/scripts/verify.py citations <lang>` — `citations: ok` (zero unknown or `metadata-only` citations).
3. `../../.venv/bin/python -X utf8 ../../.shared/scripts/verify.py numbers <lang>` — assert stdout `numbers: 0 paragraphs need manual review`.
4. `../../.venv/bin/python -X utf8 ../../.shared/scripts/verify.py style <lang>` — assert stdout `style: 0 tics`.
5. `../../.venv/bin/python -X utf8 ../../.shared/scripts/verify.py build <lang>` — clean assembly of `article.<lang>.md`.
6. `../../.venv/bin/python -X utf8 ../../.shared/scripts/verify.py bundle all` — refresh `article.en.zip` and `article.tr.zip`.
