# Validation of Dalkiran v1, lines 1-120

Scope: abstract, introduction, section 2 and subsections (lines 1-120). The user's file was not edited.
Method: for each cited claim I opened the matching folder under `resources/library` and searched its parts and `original.*` files. I also searched the whole library for the figures (613,744; 2606.00791; 50 million; 280,000; the TALIS time shares).

Library status of the cited sources:
- `oecd-2025-talis-2024-results` is abstract-only. It has one part, `001-abstract.md`.
- `oecd-2025-talis-2024-demands-of-teaching`, `oecd-2025-talis-2024-executive-summary`, `oecd-pisa-2022-volume-ii` and `rittel-1973-dilemmas-general-theory-planning` are metadata-only. Their folders hold no text parts and no original files.
- No library folder exists for arXiv:2606.00791 or for a UNESCO (2026) workforce item.

Rule applied: a claim is CONFIRMED only if the source text states it. A metadata-only source cannot confirm anything, so those claims are NOT FOUND (no text available) and are not marked contradicted.

| Line | Claim (short) | Citation key | Verdict | Evidence location | Note |
|---|---|---|---|---|---|
| 30 | Quote on over-assigning homework, said to come from the TALIS 2024 acknowledgments | OECD 2025 (`oecd-2025-talis-2024-results`) | NOT FOUND | `framing/oecd-2025-talis-2024-results/001-abstract.md` | The abstract has no such text. An acknowledgments passage about homework checking and e-mails is implausible for an OECD report. Treat as unverified; do not reuse. |
| 41, 53 | TALIS 2024 covers 55 systems | OECD 2025 | CONFIRMED | `001-abstract.md`, line 5: "educators from 55 education systems" | Abstract-level only. |
| 41, 53, 72 | PISA 2022 with N = 613,744 in a cross-continental ML analysis | arXiv:2606.00791 (no library id) | NOT FOUND | No hit for "613,744" or "2606.00791" anywhere under `resources/` | The source is not in the library. The article ID format and the May 2026 date cannot be checked. |
| 41 | Sources include UNESCO (2026), RAND (2024-2026), DfE (2024-2025), Pew (2025-2026) | n/a | PARTLY | The library holds `rand-2026-state-of-american-teacher`, `dfe-2024-working-lives-...wave2`, `dfe-2025-...wave3`, `pew-2025-...`, `pew-2026-...` | Existence of related items only. The year ranges are not checked. No UNESCO 2026 item exists. |
| 71 | TALIS 2024 covers 280,000 teachers | OECD 2025 | NOT FOUND | The abstract gives no sample size. No library text contains it. | The WHO HBSC "280 000" hit is a different study (young people, 44 countries). |
| 71 | Teacher time split: 43% teaching, 14% planning, 9% marking, 6% administration | OECD 2025 | NOT FOUND | `demands-of-teaching` and `executive-summary` are metadata-only with no text | Cannot be checked. The "full-time lower-secondary" population is unverifiable. |
| 71 | 52% excessive admin, 45% accountability, 42% parent concerns, 40% marking, 39% policy changes, 35% preparation, 31% hours, as main stress sources | OECD 2025 | NOT FOUND | Same as above | The seven percentages are unverifiable. The wording "birincil stres kaynağı" (primary source) may overstate a survey item about stress "a lot". The "global" label is also uncertain, because TALIS reports an OECD or participant average. |
| 72 | PISA 2022: 30% distracted by digital devices; 60% self-motivated for homework; 47% ask the teacher when they don't understand (under 40% for low performers); 30% lack regular extra help | OECD 2023 (`oecd-pisa-2022-volume-ii`) | NOT FOUND | `homework-learning/oecd-pisa-2022-volume-ii/index.md`: metadata-only | No text to compare. The Volume II paywall/landing-page status leaves all four values unverified. |
| 72 | The ML study found test and maths anxiety, school avoidance and weak family support erode performance on all continents; 81 countries | arXiv:2606.00791 | NOT FOUND | No library source | As above. |
| 73 | UNESCO (Oct 2026): 50 million additional teachers needed by 2030 | UNESCO 2026 (no library id) | NOT FOUND | No hit for "50 million". Related items: `unesco-2024-global-report-teachers` (metadata-only) and a 2016 UIS figure of about 69 million cited in `madigan-2021-intentions-quit/007-...md` | The figure and date have no support. The "ücret, statü ve çalışma koşulları krizinin bileşkesi" causal framing is not supported either. |
| 37, 75 | Wicked problems framework (Rittel and Webber, 1973); premature solutions mask the contradiction | Rittel and Webber 1973 | PARTLY | `framing/rittel-1973-dilemmas-general-theory-planning/index.md`: metadata-only | The citation exists. The reading of the paper as a warning that "early prescriptions produce new side effects" cannot be checked from the library. |
| 75 | 21 countries represent more than 3.5 billion people | none | NOT FOUND | No citation | Uncited. Summing populations of the listed countries (China, India, US, etc.) would give about 3.9 billion or more. This is a rough check, not a source check; it is not a library result. |
| 39, 105-120 | Formulas for $T_{kontrol}$, $\rho_{efektif}$; baseline $C=5$, $S=20$, $Q=10$, $t_q=10$ s | none | SCENARIO | Lines 96-112 | I re-computed the arithmetic: 1,000 items/day; 166.7 min; 166.7/320 = 52.1%. It is correct. |
| 39, 53, 119 | Row 1 of the sensitivity matrix: 4x18x8 = 576 items; 96.0 min; 304.0 min effective; 31.6% | none | SCENARIO | Line 119 | The arithmetic is correct: 96/304 = 31.6%. |
| 39, 53 | Upper bound of 137.9% | none | SCENARIO | The row is outside lines 1-120 | Not checked here. It belongs to the rows after line 120. |
| 83, 115 | Daily grading consumes more than half of an 8-period, 320-minute school day | none | SCENARIO | Lines 99, 115 | This follows from the model assumptions only. It is not an empirical finding. Note that the base case assumes each of the 1,000 items is graded every day. |
| 41, 53 | Isolated interventions (Swiss pay, Singapore 75% AI, France 1956 ban, China 2021 Double Reduction) displace pressure to other bodies | none in lines 1-120 | NOT FOUND | No text in lines 1-120 supports it | The causal claim "deepens the crisis" is stated as a finding. It is the author's model inference, and the sources for the four interventions are cited later, not here. |

## Summary

- CONFIRMED: 1. This is the 55 systems claim, supported at abstract level only.
- PARTLY: 2.
- NOT FOUND: 10. Eight of these are unverifiable because the source is metadata-only or absent.
- CONTRADICTED: 0.
- SCENARIO: 4 rows.

## Gaps

- The full TALIS 2024 text (time shares, stress percentages, sample size) is not in the library. Fetch the full report if it is openly available, and do not use these percentages in the article before that.
- The PISA 2022 Volume II text, the arXiv paper and the UNESCO 2026 item are not in the library. Do not cite them from this file.
- The Rittel and Webber text is not in the library.
