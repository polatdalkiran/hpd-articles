# Human-Review & Translation Audit Log — Japanese (`ja`)

- **Article:** `articles/5-body-problem-in-education/` (`2.3.0-preprint`, `22.12.2026`)
- **Source baseline:** Finalized `en` v2.3.0 (`wks/sections/en/*.md`, `docs/metadata.en.yaml`, 150 unique `[@id]` citations)
- **Deliverables:**
  - `research/glossary.ja.md` (bilingual `en` → `ja` terminology table aligned with `docs/figures/*-ja.svg`)
  - `docs/metadata.ja.yaml` (all required YAML front-matter keys populated, `doi: "PENDING: DOI"`, `repository: "https://github.com/polatdalkiran/hpd-articles/"`, Reading Guide preserved in `abstract`)
  - `wks/sections/ja/` (all 17 section files matching exact English filenames)
  - `article.ja.md` (3,543 space-delimited tokens, 150 references) & `article.ja.zip` (7 files: `article.ja.md`, `docs/metadata.ja.yaml`, 5 localized `-ja.svg` figures)

## Six-Pillar Quality Audit

1. **Plain, Accessible Japanese Prose:** Translated meaning and reader flow into clear, natural academic-yet-accessible Japanese (`だ・である` register) free of stiff translationese. Removed all 18 em-dash (`—`) tics flagged by `verify.py style ja` (replaced with parentheses, `・`, or commas).
2. **Pre-Introduction Glossary (`wks/sections/ja/00b-glossary.md`):** Placed immediately after `00-front.md` and before `01-introduction.md` with required heading `## 主要用語集`, covering all 17 core terms synchronized with `research/glossary.ja.md`.
3. **Shorthand & Institutional Terminology Discipline:** Zero standalone proposition IDs (`T1`–`X1`) appear in narrative sections outside summary tables (`12-verdicts.md`, `14-conclusion.md`). Generic references consistently use `国家教育を担当する機関` / `国家教育当局` (preserving proper-noun agencies such as `イングランド教育省（DfE）`, `文部科学省（MEXT）`, `Ofqual`, `Ofsted`).
4. **Author's Scope, Reading Guide & Research Agenda:** Preserved the non-universality / lived-experience / Türkiye-to-global scope note at the top of `00-front.md` and `01-introduction.md`, the Reading Guide inside `Abstract` (directing readers to Section 14 first) in both `00-front.md` and `docs/metadata.ja.yaml`, and full Section 14.1 including Table 9 with all 9 untested propositions (`T3, T4, S4, S6, P1, P6, K1, M1, X1`).
5. **Direct Primary-Source Citation Audit:** Exact 150/150 citation-key parity between `en` and `ja` (`Missing: []`, `Extra: []`). `verify.py citations ja` reports `citations: ok`. Zero metadata-only citations.
6. **Anti-Hallucination & Number Audit:** Preserved all equations (`$...$`), units, sample sizes (`n`), confidence intervals, and honest AI Usage Policy & Hallucination Disclaimer across `00-front.md`, `docs/metadata.ja.yaml`, and `15-statements.md`. Added half-width spaces before Japanese counters on comma-separated thousands (`4,317 人`, `100,000 人超`, `4 千 345 人`, `250 千人超`, etc.) to ensure clean mechanical matching against stored sources (`numbers: 0 paragraphs need manual review`).

## Figure Checks
- All 5 figure links point to `figures/fig1-five-body-ja.svg` through `figures/fig5-complaints-by-language-ja.svg` (rewritten to `docs/figures/*-ja.svg` on build).
- Verified `0` `$...$` LaTeX tokens inside `![...]` alt-text (plain Unicode math used) and `0` leading `図 N.` / `Figure N.` prefixes.

## Mechanical Verification Outputs
- `python3 -X utf8 ../../.shared/scripts/verify.py citations ja` → `citations: ok`
- `python3 -X utf8 ../../.shared/scripts/verify.py numbers ja` → `numbers: 0 paragraphs need manual review`
- `python3 -X utf8 ../../.shared/scripts/verify.py style ja` → `style: 0 tics`
- `python3 -X utf8 ../../.shared/scripts/verify.py build ja` → `article.ja.md: 3543 words, 150 references` | `article.ja.zip: 7 files (article.ja.md, docs/metadata.ja.yaml, 5 SVG figures)`
