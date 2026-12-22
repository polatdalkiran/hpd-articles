# Verification Audit of Open `v2-fix-log.md` Country Claims

**Date:** 2026-12-15  
**Scope:** Systematic verification of all open Part 2/3 comparative country claims flagged in `research/reviews/v2-fix-log.md` and `research/reviews/v2-verification-log.md` against stored sources in `resources/library/`.  
**Governing Rule:** Only claims supported by verbatim quotes in `full-text` (or explicitly scoped `abstract-only`) library sources are admissible. `metadata-only` sources and unstored reports are **EXCLUDED**.

---

## Summary Table

| Open Claim (`v2-fix-log.md`) | Verdict | Stored Source ID(s) & Status | Action for Manuscript |
|---|---|---|---|
| **Australia 34% / 75%** (`34%` high stress world #2; AITSL `50h` median, `75%` `45+h`) | **UNVERIFIED / EXCLUDED** | `acer-2025-talis2024-australia` (`abstract-only`, no numbers); `jerrim-2021-high-workload-teacher-wellbeing` (`metadata-only`); AITSL absent | Exclude all unverified AU percentages and ranks |
| **UK 54% / 75%** (`54%` workload unacceptable & lack control; `75%` excess admin / stress) | **VERIFIED (with year scope)** | `dfe-2025-working-lives-wave4` (`full-text`); `dfe-2024-working-lives-teachers-leaders-wave2-main` (`full-text`); `education-support-2025-twix` (`full-text`) | Include with explicit England state-school scope and **2023 vs. 2025** wave distinction (`54%` in 2023 -> `43%` in 2025; `75%` admin in 2022–2023 -> `71%` in 2025) |
| **Russia 75%** (`75%` burnout symptoms, `38%` acute, 2020; `6x22-23` classes) | **UNVERIFIED / EXCLUDED** | None in `resources/library/` | Exclude Russia prevalence claims |
| **Japan 63% / 27% / 14%** (`63%` admin stress; `27%` high stress; `14%` severe mental-health harm) | **PARTIAL (`~63%` VERIFIED; `27%`, `14%` EXCLUDED)** | `nier-2025-talis2024-teachers-point` (`full-text`); `mext-2025-talis2024-summary` (`full-text`); `jp-2023-working-time-survey-news` (`full-text`) | Use exact TALIS 2024 Japan admin-stress figures (`62.8%` lower-secondary, `66.0%` primary); exclude unverified `27%` overall high stress and `14%` mental-health harm (cite verified `14.2%` primary >80h/mo karoshi overtime and `7,119` [`0.77%`] mental-illness leave instead) |
| **US RAND $70k / $88k / 36%** (`53h` vs `44h`; `$70k` vs `$88k`; `36%` pay adequate) | **UNVERIFIED / EXCLUDED** | `steiner-2025-teacher-well-being-pay-intentions` (`abstract-only`, no numbers); `rand-2026-state-of-american-teacher` & `rand-2021-*` (`metadata-only`) | Exclude RAND salary/hours numbers; ground US teacher workload in `full-text` Pew Research Center (`pew-2024-how-teachers-manage-workload`, `pew-2024-whats-it-like-teacher-america`) |
| **Germany 33% / 10% / 25%** (`33%` weekly exhaustion, `10%` daily exhaustion, `>25%` quit intent) | **PARTIAL (`33%–34%` & `10%` VERIFIED; `>25%` quit EXCLUDED)** | `bosch-2025-deutsches-schulbarometer-lehrkraefte` (`full-text`) | Use exact verified figures: "nearly one-third" (`34%`) exhausted several times/week and `10%` daily (`33%` also = combined high-risk clusters `19% + 14%`); replace unverified `>25%` quit intent with verified `30%` who would not choose teaching again |
| **Argentina ~9h** (`~9h/week` single-school fragmented contract, Pritchett 2019) | **UNVERIFIED / EXCLUDED** | Pritchett (2019) absent; `homework-latin-america-2019` (`full-text`, student homework only) | Exclude Argentina *Profesor Taxi* `~9h` claim |
| **SingStat 1.8B SGD** (`680M -> 1.8B SGD` private tuition, `4.5x` income gap) | **UNVERIFIED / EXCLUDED** | SingStat HES absent; only `sg-2021-middle-class-intensive-parenting` (`full-text`) & `sg-2021-guiding-young-child-parents-educational-work` (`abstract-only`) stored | Exclude SingStat `1.8B SGD` and `4.5x` expenditure claims; retain qualitative Singapore intensive-parenting evidence |
| **Spain 880h** (`880h/year` primary statutory teaching vs `773h` OECD avg) | **UNVERIFIED / EXCLUDED** | None in `resources/library/` | Exclude Spain `880h` and OECD `773h` statutory teaching-hour figures |

---

## Detailed Audit Notes & Verbatim Evidence

### 1. Australia (`34%` / `75%`) — UNVERIFIED / EXCLUDED
- `resources/library/official-statistics/acer-2025-talis2024-australia/001-talis-2024-australian-report-the-teaching-and-le.md` (`abstract-only`) summarizes report headings only and contains zero stress percentages, rankings, or working-hour figures.
- `resources/library/teacher-workload/jerrim-2021-high-workload-teacher-wellbeing/meta.json` is `metadata-only` (cannot be cited).
- No AITSL / Australian Teacher Workforce Data (ATWD) report is stored in `resources/library/`.

### 2. United Kingdom (`54%` / `75%`) — VERIFIED (Year-Scoped)
- **`54%` unacceptable workload AND insufficient control (2023 Wave 2; improved to `43%` in 2025 Wave 4):**
  - Source: `dfe-2025-working-lives-wave4` (`full-text`, `001-working-lives-of.md`, p. 9):
    > `"In total, 43% of teachers and leaders thought their workload was both not acceptable and that they did not have sufficient control over it, a decrease compared with 2024 (49%), 2023 (54%) and 2022 (57%)."`
  - Corroborated in `dfe-2024-working-lives-teachers-leaders-wave2-main` (`012-time-spent-on-non-teaching-tasks.md`, p. 71):
    > `"Combined, over half (54%) of teachers and leaders thought their workload was both unacceptable and that they did not have sufficient control over it, a lower proportion than 2022 (57%)."`
- **`75%` spending too much time on general administrative work (2022–2023; improved to `71%` in 2025):**
  - Source: `dfe-2025-working-lives-wave4` (`full-text`, `001-working-lives-of.md`, p. 10):
    > `"the proportion who felt they spent too much time on this was at its lowest in the series (71% in 2025, 74% in 2024, 75% in 2023 and 2022)."`
  - Additionally, `education-support-2025-twix` (`full-text`, `005-measuring-wellbeing-our-findings.md`) verifies `75%` among UK senior leaders for high work stress:
    > `"75% of senior leaders indicated they had high levels of stress at work the previous week."`
  - **Audit note:** In `v2-fixed.md`, `54%`, `75%`, `56%` (data recording in 2023; `50%` in 2025), and `58.2h` (full-time leaders in 2023; `56.5h` in 2025) mixed Wave 2 (2023) and Wave 4 (2025) values. Both waves are verified in `dfe-2025-working-lives-wave4`, provided each number carries its exact year.

### 3. Russia (`75%` burnout, `38%` acute) — UNVERIFIED / EXCLUDED
- No Russian teacher burnout, workload, or class-size survey exists in `resources/library/`. All quantitative Russia claims from the archived PDF must be excluded.

### 4. Japan (`63%` / `27%` / `14%`) — PARTIALLY VERIFIED
- **`~63%` administrative stress — VERIFIED (with exact primary/lower-secondary split):**
  - Source: `nier-2025-talis2024-teachers-point` (`full-text`, `002-9.md`, p. 12):
    > `"66.0% (61.9%) ... 62.8% (52.5%) 事務的業務 多すぎる"`
  - In TALIS 2024, `62.8%` of Japanese lower-secondary teachers (up from `52.5%` in 2018) and `66.0%` of primary teachers (up from `61.9%`) reported feeling "quite a bit" or "a lot" of stress from having too much administrative work.
- **`27%` overall high stress & `14%` mental-health harm — UNVERIFIED / EXCLUDED:**
  - Neither `27%` nor `14%` mental-health harm appears in `nier-2025-talis2024-teachers-point`, `mext-2025-talis2024-summary`, `mext-2024-teacher-working-hours-survey-jp`, `mext-2024-kyoin-kinmu-r4-kakutei`, or `jp-2024-mental-illness-leave-mext`.
  - Verified Japan mental-health and overtime figures in `resources/library/` are instead: `14.2%` of primary and `36.6%` of lower-secondary teachers exceeding 80 overtime hours/month (`jp-2023-working-time-survey-news`) and `7,119` public-school education staff (`0.77%`) on mental-illness sick leave in FY2023 (`jp-2024-mental-illness-leave-mext`).

### 5. United States RAND (`$70k` / `$88k` / `36%` / `53h vs 44h`) — UNVERIFIED / EXCLUDED
- `steiner-2025-teacher-well-being-pay-intentions` (`abstract-only`) states only topic scope (`"sources of job-related stress, pay, hours worked, and intentions to leave"`) with zero dollar amounts or percentages.
- `rand-2026-state-of-american-teacher` and `rand-2021-state-american-teacher-data-note` are `metadata-only` (download blocked by host).
- Ground US teacher hours/stress/pay dissatisfaction strictly in verified `full-text` Pew Research Center sources (`pew-2024-how-teachers-manage-workload`, `pew-2024-whats-it-like-teacher-america`, `pew-2024-teacher-survey-topline`).

### 6. Germany (`33%` / `10%` / `>25%`) — PARTIALLY VERIFIED
- **`33%` (`34%` exact) weekly exhaustion & `10%` daily exhaustion — VERIFIED:**
  - Source: `bosch-2025-deutsches-schulbarometer-lehrkraefte` (`full-text`, `002-zentrale-ergebnisse.md`, p. 11):
    > `"Fast ein Drittel der Lehrkräfte fühlt sich mehrmals in der Woche erschöpft, jede:r Zehnte (10 %) sogar täglich."`
  - Source: `bosch-2025-deutsches-schulbarometer-lehrkraefte` (`full-text`, `008-betrachten-lehrkrafte-intelligenz-als-veranderba.md`, p. 57):
    > `"Es wird deutlich, dass 34 % der Lehrkräfte berichten, sich mehrmals in der Woche erschöpft zu fühlen, und 10 % sogar täglich erschöpft sind."`
  - Note: Additionally, `33%` (`18.7% + 14.2%`, rounded to `19% + 14%`) is the combined share of teachers in the two high-risk well-being clusters ("unzufrieden – erschöpft" and "erschöpft – zynisch", `002-zentrale-ergebnisse.md` p. 11 & `009-...md` p. 63).
- **`>25%` intention to leave — UNVERIFIED / EXCLUDED (use verified `30%` regret metric instead):**
  - Although the questionnaire appendix (`016-fragebogen.md`) includes a career-change question, the report text does not report a `>25%` quit-intention statistic.
  - What is verified (`008-...md`, p. 55) is:
    > `"und 30 % geben an, sie würden den Beruf eher nicht bzw. überhaupt nicht noch einmal ergreifen."`

### 7. Argentina (`~9h` single-school fragmented contract) — UNVERIFIED / EXCLUDED
- Pritchett (2019) is not in `resources/library/`. Only `homework-latin-america-2019` (`full-text`, student homework minutes and non-completion in Grade 6) is stored.

### 8. Singapore (`1.8B SGD`, `680M SGD`, `4.5x` income gap) — UNVERIFIED / EXCLUDED
- SingStat *Household Expenditure Survey* is not in `resources/library/`. Only `sg-2021-middle-class-intensive-parenting` (`full-text`) and `sg-2021-guiding-young-child-parents-educational-work` (`abstract-only`) are stored.

### 9. Spain (`880h` statutory primary teaching vs `773h` OECD avg) — UNVERIFIED / EXCLUDED
- Neither Spain's `880h` figure nor the OECD `773h` primary average is present in `resources/library/`.
