# Fact-Check Report: `ai-assisted-open-science`

**Audit Scope:**
- All 12 sections in `/projects/hpd-articles/ai-assisted-open-science/wks/sections/en/` (`00-abstract.md` through `11-conclusion-statements.md`)
- All 4 companion files in `/projects/hpd-articles/ai-assisted-open-science/docs/` (`MANIFESTO.md`, `DISCIPLINE_CHECKLIST.md`, `README.md`, `CONTRIBUTING.md`)
- Ground-truth verification files: `/projects/hpd-articles/ai-assisted-open-science/research/evidence/*.jsonl` (`134` rows), `/projects/hpd-articles/ai-assisted-open-science/resources/INDEX.md` (`75` sources), `/projects/hpd-articles/ai-assisted-open-science/research/brainstorm/synthesis-matrix.md`, `/projects/hpd-articles/ai-assisted-open-science/research/sources/*.json`, and archived source files under `/projects/hpd-articles/ai-assisted-open-science/resources/library/`.

---

## Executive Summary

| Audit Dimension | Status | Findings |
|---|---|---|
| **A. Excluded `metadata-only` IDs** | **PASS** | `0` citations or mentions of any of the 6 `metadata-only` IDs anywhere in the 12 sections or 4 companion docs. |
| **B. Citation & Factual/Numerical Audit** | **FAIL (8 discrepancies -> FIXED)** | All `[@id]` keys resolve to `research/evidence/*.jsonl` (`67` citable sources). `8` factual/attribution/tally discrepancies identified and targeted for immediate remediation (2026 event dates & `"Claude"` scope; Zurich vs. Bern reviewers in `weinstein-2012`; `Reiter-Palmon and Murugavel`; single-authored `bansal-2023`; bounded `lane-2015` wording; estimate qualifier on `cabanac-2021`; one-published-paper subgroup qualifier on `amano-2023`; `2 / 9 / 1` tally arithmetic for F5 in Table 1). |
| **C. `abstract-only` Discipline** | **FAIL (3 extrapolations + 4 flagging gaps -> FIXED)** | `3` claims extrapolated details absent from archived `abstract-only` text (`faraday-1832`, `bol-2018`, `sauermann-2015`). `3` Table/Conclusion citations (`way-2019`, `aceves-bueno-2017`, `smith-2021`) and `DISCIPLINE_CHECKLIST.md` omitted explicit `(abstract-only)` / source links. |
| **D. Layer 1–4 Separation & Section 9 / Table 2 Counts** | **PASS (counts 100%; minor doc polish)** | All `134` evidence records, `176` assignments, H1–H6 totals, direction counts, and A/B/C/D grade splits match `.jsonl` ground truth and `synthesis-matrix.md` verbatim. Minor polish identified in `CONTRIBUTING.md` and `DISCIPLINE_CHECKLIST.md`. |

---

## Detailed Checklist Audit

### A. Uncitable `metadata-only` Exclusion Check — **PASS**

Zero occurrences of all six `metadata-only` records across `00-abstract.md`–`11-conclusion-statements.md` and `docs/{MANIFESTO,DISCIPLINE_CHECKLIST,README,CONTRIBUTING}.md`:
- `hicks-2015-leiden-manifesto` — 0 citations (`full-text` `[@bornmann-2016-leiden-manifesto]` cited instead).
- `cope-2023-authorship-ai` — 0 citations.
- `gonthier-2008-four-color-theorem` — 0 citations.
- `boudry-2019-diagnosing-pseudoscience` — 0 citations.
- `merton-1968-matthew-effect` — 0 citations.
- `gliboff-2025-mendel-rediscovery` — 0 citations.

---

### B. Factual, Citation, Quotation, and Numerical Discrepancies

1. **[B1] Event Dates and Model Version (`alpoge-2026-riemann-lean`, `leanfro-2026-rh-verification`, `tao-2026-misalignment-math`)** (`01-introduction.md`, `04-historical-precedents.md`, plus check `fig2`):
   - `leanfro-2026-rh-verification` records Alpöge's Lean library release on **20 November 2026** (verified **21 November 2026**), NOT `29 November 2026`.
   - `alpoge-2026-riemann-lean` states **`Claude`** rather than `"Claude Opus 4.5"`.
   - `tao-2026-misalignment-math` is dated **11 September 2026** (roughly ten weeks earlier, not `"29 September 2026"` / `"exactly two months earlier"`).
2. **[B2] Historical Reviewer Attribution (`weinstein-2012-einstein-patent-office`)** (`04-historical-precedents.md`):
   - Heinrich Burkhardt and Alfred Kleiner were **University of Zürich** reviewers of Einstein's 1905 doctoral dissertation, NOT reviewers of his 1907 Bern habilitation. At Bern in 1907, faculty members spoke in favor while Aimé Forster returned `"The Electrodynamics of Moving Bodies"` (`"I can't understand a word of what you've written here!"`).
3. **[B3] Co-Author Name (`reiter-palmon-2018-problem-construction`)** (`05-sociology-of-gatekeeping.md`):
   - Co-author is **Vignesh Murugavel** (`Reiter-Palmon and Murugavel`), not `Robinson`.
4. **[B4] Author Count (`bansal-2023-kariko-mrna`)** (`04-historical-precedents.md`):
   - Single-authored by **Amit Bansal** (`"Bansal points out"`, not `"Bansal and colleagues"`).
5. **[B5] Unsourced Biographical Detail (`lane-2015-leeuwenhoek-unseen-world`)** (`04-historical-precedents.md`):
   - The indexed excerpt covers Leeuwenhoek's 1677 letter/observations and `"later scientists"` unable to match his lenses' `< 1 µm` resolution; remove unsourced `"cloth merchant"` / `"Royal Society observers"` phrasing.
6. **[B6] Estimate Qualifier (`cabanac-2021-tortured-phrases`)** (`03-philosophical-foundations.md`):
   - Explicitly phrase as an estimate (`~500 questionable articles flagged for tortured phrases and editorial irregularities`).
7. **[B7] Subgroup Baseline Qualifier (`amano-2023-non-native-english-science`)** (`01-introduction.md`, `05-sociology-of-gatekeeping.md`):
   - Reading-time (`+46.6%` / `+90.8%`) and writing-rejection (`38.1%` / `35.9%` vs `14.4%`) percentages compare researchers **who have published one English-language paper** (one-paper career baseline).
8. **[B8] Table 1 Tally Arithmetic (`F5: EU ERA`)** (`08-comparative-governance-matrix.md`, `synthesis-matrix.md`):
   - Counting `D1`–`D12` yields `2 Full` (`D3`, `D6`), `9 Partial` (`D1, D2, D4, D5, D7, D8, D10, D11, D12`), `1 Absent` (`D9`) -> **`2 / 9 / 1`**, not `2 / 8 / 2`.

---

### C. `abstract-only` Discipline

1. **[C1] `faraday-1832-experimental-researches`** (`04-historical-precedents.md`): Remove unsourced `"bookbinder's apprentice"`, `"meticulous bench apparatus rather than mathematical formalism"`, and `"terrestrial materials"`; anchor strictly to `"dispensing with iron"` and `"an infinity of bodies"` exhibiting `"induction of electricity in motion"`.
2. **[C2] `bol-2018-matthew-effect-funding`** (`05-sociology-of-gatekeeping.md`): Replace `"regression discontinuity on Dutch grant thresholds"` and `"equally qualified"` with exact abstract wording (`winners just above a major funding threshold against near-threshold nonwinners with near-identical review scores (abstract-only)`).
3. **[C3] `sauermann-2015-crowd-science-patterns`** (`05-sociology-of-gatekeeping.md`): Replace `"uneven volunteer retention and skewed effort curves"` with exact abstract wording (`depends on continued volunteer interest and labor inputs`).
4. **[C4] Explicit `(abstract-only)` Markers**: Add `(abstract-only)` markers in `09-hypothesis-evaluation.md` (`way-2019`, `aceves-bueno-2017`), `11-conclusion-statements.md` (`smith-2021`), and `docs/DISCIPLINE_CHECKLIST.md` (`Dell'Acqua et al., 2023 (abstract-only)`).

---

### D. Counts & Layer 1–4 Polish

- Verified `100%` exact match on all `134` records (`37A / 33B / 59C / 5D`; `83 supports / 29 qualifies / 15 contradicts / 7 context`) and all `176` proposition assignments (`H1: 34`, `H2: 27`, `H3: 32`, `H4: 22`, `H5: 17`, `H6: 44`).
- Minor doc polish: add explicit Layer 4 banner to `docs/CONTRIBUTING.md`, cite sources clearly in `docs/CONTRIBUTING.md` and `docs/DISCIPLINE_CHECKLIST.md`, and label `scripts/verify_evidence_and_hashes.py` in `docs/DISCIPLINE_CHECKLIST.md` as an illustrative contributor template distinct from `../.shared/scripts/verify.py`.
