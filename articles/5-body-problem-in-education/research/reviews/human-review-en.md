# Human Editorial Review & Verification Audit (`en` — Reviewer D Scope: Sections 12–15)

**Article:** `5-body-problem-in-education`  
**Target Version / Date:** `2.2.0-preprint` (`17.12.2026`)  
**Reviewer Role:** EN Human Reviewer D (owned files: `wks/sections/en/12-verdicts.md`, `13-limitations-ethics.md`, `14-conclusion.md`, `15-statements.md`, and this audit report)

## 1. Plain-Language Readability & Anti-Tic Edits

- **`12-verdicts.md`**: Rewrote opening and closing prose into clear, active sentences (`18 +/- 9` words/sentence, down from `23 +/- 14`). Preserved all 26 verdicts (`0` supported in full, `11` partly supported, `6` contested, `0` contradicted, `9` untested), evidence grades (`A`–`D` or `none`), numbers, causal hedges, and `[@id]` keys untouched.
- **`13-limitations-ethics.md`**: Split dense multi-clause paragraphs into plain, scannable paragraphs (`21 +/- 8` words/sentence, down from `25 +/- 9`). Clarified non-adjusted Wilson confidence intervals, non-experimental evidence limits, narrative anonymity for tragedy cases, and exploratory brainstorming persona boundaries.
- **`14-conclusion.md`**: Simplified institutional summary wording (`20 +/- 8` words/sentence) while preserving all numerical scenario and OECD TALIS 2024 anchors (`4.6` hours/week, `100` pupils, `50` items/week, `13.9` hours/week, `10` seconds/item, roughly one-third capacity coverage) and the strict diagnosis-only closing.
- **`15-statements.md`**: Simplified phrasing (`19 +/- 12` words/sentence), eliminated em-dashes and machine tics across all four owned sections (`0 tics` total).

## 2. Pre-Introduction Glossary (`00b-glossary.md`) Audit

- Verified presence and placement of `wks/sections/en/00b-glossary.md` (`## Key Terms and Definitions`, `18 +/- 5` words/sentence, `0 tics`) strictly between `00-front.md` and `01-introduction.md`, defining 17 recurring conceptual, game-theoretic, statistical, and scoping-review terms in plain English.

## 3. Shorthand & Code Reduction

- **`12-verdicts.md`**: Retained formal proposition IDs (`T1`–`X1`) strictly inside Table 8 (`ID` column and table caption) for traceability; removed all actor/arrow shorthand (`$T \leftrightarrow S$`, `$M \to K$`, `$P \leftrightarrow S$`, `$P \to T$`) from narrative prose in favor of natural contextual phrasing; clarified `spectral radius $r(J)$` inside Table 8 row `X1`.
- **`13-limitations-ethics.md`**: Removed standalone symbol tags (`$\tau$`, `$z_t$`, `($c_a, d$)`) from narrative prose and replaced them with plain English descriptions ("checking time per item", "outside shocks and shifting effort or detection costs"). Updated cross-reference `Section 15` to `the Statements section` to match `## Statements`.
- **`14-conclusion.md`**: Removed stacked symbol notation (`$C$`, `$N$`, `$n$`, `$W$`, `$\tau$`, `$\bar q$`, `$q^*$`, `$\Delta_f$`, `$V(\Delta_f)$`, `$R_1$–$R_4$`, `$D_1$–$D_2$`, `$r(J)$`) from conclusion prose while keeping every exact empirical and scenario quantity intact.

## 4. Author Propositions Polishing (`12-verdicts.md` Table 8 vs. `protocol.md`)

- Audited and polished all 26 `Author's proposition` cells and `What survives` summaries in Table 8 against `research/5-body-problem-in-education/protocol.md`, `research/protocol.md`, and `.archive/prompt.md`.
- Kept the author's conceptual claims strictly distinct from empirical outcomes and preserved every verdict, evidence grade, and `[@id]` citation without drift.

## 5. Direct Primary-Source Citation Audit

- Stored library status (`resources/INDEX.md`): `275` total sources (`115` `full-text`, `95` `abstract-only`, `65` `metadata-only`).
- Spot-checked all `abstract-only` citations in `12-verdicts.md` and `13-limitations-ethics.md` directly against stored `001-abstract.md` texts (`fyfe-2021-manyclasses-1-feedback-timing`, `bastani-2025-ai-harm`, `breakspear-2012-pisa`, `jerrim-2022-accountability-stress`, `dumont-2014-reciprocal`, `au-2007-high-stakes`, `mellon-2017-representative`, `maloney-2015-math-anxiety`, `david-2024-unpleasant-thinking`, `inzlicht-2018-effort-paradox`, `kool-2010-demand`, `smartphone-problematic-academic-2024`, `karau-1993-social-loafing`, `steel-2007-procrastination`, `shadmehr-2010-temporal-discounting-motor-control`, `dopamine-cost-benefit-2022`, `miller-1975-self-serving-biases-attribution`, `pressman-2015-family-stress`, `unequal-homework-social-class-parental-self-efficacy-2024`, `baeck-2010-parental-involvement-practices`, `grey-2018-pisa-multiple-truths-mediatised-governance`, `komatsu-2017-new-policy-law`) plus key `full-text` entries (`li-2023-llm-in-the-loop-thematic`, `bray-hajar-2023-shadow-education-middle-east`, `madigan-2021-intentions-quit`, `min-choi-2025-indischool-seoi-resistance`, `nasuwt-2025-big-question-survey`, `e-homework-2026-meta-analysis-k12`, `dee-jacob-2011-nclb-student-achievement`, `wisniewski-2020-feedback`) via `library.py find` and `verify.py claims`.
- **Precision corrections applied in `13-limitations-ethics.md`:**
  1. Corrected the `li-2023-llm-in-the-loop-thematic` summary so `$0.87$` vs. `$0.54$` accurately describes agreement between a human coder and an LLM codebook versus an independent third coder applying the same scheme.
  2. Tightened the shadow-education citation in `13-limitations-ethics.md` so South Korea (`@kr-2026-private-education-expenditure-2024-release`), China (`@mee-2021-double-reduction`), Singapore (`@sg-2021-middle-class-intensive-parenting`), and the 12 Middle Eastern countries reviewed by van den Hoven (`@bray-hajar-2023-shadow-education-middle-east`) each map strictly to stored sources without attributing Japan or Turkey to the Middle East book review.

## 6. Anti-Hallucination & Policy Synchronization Audit

- **Causal hedges & disclosures:** Correlational designs, non-representative social-corpus bounds, `abstract-only` restrictions, and unmeasured closed-loop parameters remain explicitly stated. Zero invented anecdotes, DOIs, or URLs.
- **Disclosures in `15-statements.md`:** Synchronized AI Usage Policy (non-author status of Antigravity and Claude tools; independent primary-reference verification and hallucination warning), `UnTrap` material competing-interest disclosure, strict diagnosis-only research design, author accountability (`H.P. Dalkıran`, ORCID `0009-0003-6925-4893`), CC BY 4.0 license, privacy policy, and open-artifact exclusions (`resources/library/` and raw social posts excluded) with `00-front.md`.
- **Version / Date Sync Flag:** Updated `15-statements.md` to `2.2.0-preprint` and `17.12.2026` (matching `00-front.md`). During this audit, `docs/metadata.en.yaml` and `docs/author-disclaimer.yaml` were still at `2.1.0-preprint` / `15.12.2026` (untouched because YAML files lie outside Reviewer D ownership) and require orchestrator synchronization to `2.2.0-preprint` / `17.12.2026` prior to `verify.py build en`.

## 7. Final Verification Gate Results (Run After All Edits)

- `verify.py evidence`: `evidence: 320/320 verified` (exit `0`)
- `verify.py citations en`: `citations: ok` (exit `0`; zero unknown or `metadata-only` citations)
- `verify.py numbers en`: `numbers: 0 paragraphs need manual review` (exit `0`)
- `verify.py style en`: `style: 0 tics` (exit `0`; Reviewer D sections: `12-verdicts.md` `18 +/- 9`, `13-limitations-ethics.md` `21 +/- 8`, `14-conclusion.md` `20 +/- 8`, `15-statements.md` `19 +/- 12`; note peer sections `08`–`10` averaged `24`–`26` words at check time).


---

## v2.3.0 Revision Audit (`22.12.2026`)

- **Body 1 terminology updated:** Replaced generic "ministry of education" / "ministry" references with "institutions responsible for national education" / "national education authorities" across all English sections, metadata, keywords, disclaimer, and protocol (proper nouns such as DfE, MEXT, MEB preserved).
- **Lived-experience & Türkiye-to-global scope note added:** Prominent positionality callout added before Abstract in `00-front.md` and reinforced in `01-introduction.md` and `docs/metadata.en.yaml`.
- **Reading Guide added in Abstract:** Advises readers to read Section 14 first before exploring Sections 2–13.
- **Section 14 expanded (Future Research Agenda):** Added Subsection `14.1` and Table 9 covering all 9 untested propositions (`T3, T4, S4, S6, P1, P6, K1, M1, X1`) across 5 pillars (new fields, new metrics, open problems, falsifiable sub-propositions, synchronized five-actor longitudinal survey systems). Diagnosis-only stance preserved.
- **KaTeX & duplicate figure-prefix fix:** Removed `$...$` LaTeX and `Figure N.` prefixes from all 5 `![...]` image alt-texts. Verified `katex_leaks=0` and `dup_prefixes=0` in `docs/pdf/article.en.pdf`.
- **Figures upgraded:** Regenerated all 5 pure-SVG figures with editorial styling across all 11 languages (`docs/figures/`, 0 PNGs).
- **Gates:** `evidence: 320/320 verified`, `citations: ok`, `numbers: 0 paragraphs need manual review`, `style: 0 tics`, `article.en.md` (`18,723` words, `150` refs), `article.en.zip` (`7` files).
