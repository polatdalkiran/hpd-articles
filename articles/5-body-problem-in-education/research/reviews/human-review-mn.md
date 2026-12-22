# Human-Review & Translation Audit Log — Mongolian (`mn`)

- **Article:** `5-body-problem-in-education` (`2.3.0-preprint`, `22.12.2026`)
- **Language:** Mongolian (`mn`), translated from finalized English (`en`) v2.3.0 source
- **Role / Protocol:** `paper-translator` + `human-review` checklist (`.shared/skills/multilingual-translation.md`, `.shared/skills/human-review.md`)
- **Outputs Produced:**
  - `research/glossary.mn.md`
  - `docs/metadata.mn.yaml` (exact key parity with `docs/metadata.en.yaml`)
  - All 17 sections under `wks/sections/mn/` (`00-front.md` through `15-statements.md`)
  - `article.mn.md` (`18826 words, 150 references`)
  - `article.mn.zip` (`7 files (article.mn.md, docs/metadata.mn.yaml, 5 SVG figures)`)

## Six-Pillar Audit Summary

1. **Plain, Accessible Mongolian Prose:** Translated into natural, clear modern Cyrillic Mongolian aimed at an educated general reader. Mean sentence length spans 15 to 25 words across sections (`0 tics` in `verify.py style mn`; zero em dashes `—`). Two polish edits were applied during self-audit: replaced stray English `"to"` in `11-tried-solutions.md` Table 7 (`$-0.05$-аас $0.05$`) and smoothed double-verb phrasing in `14-conclusion.md` Table 9 (`S4`).
2. **Pre-Introduction Glossary (`wks/sections/mn/00b-glossary.md`):** Placed immediately after `00-front.md` and before `01-introduction.md`, using exact required heading `## Үндсэн нэр томьёоны тайлбар толь`, covering all 17 recurring concepts in 1 to 2 plain sentences each and synchronized with `research/glossary.mn.md`.
3. **Institutional & Shorthand Discipline:** Used `үндэсний боловсролыг хариуцдаг байгууллагууд` / `үндэсний боловсролын байгууллагууд` consistently in place of generic `"ministry of education"`; retained specific proper-noun agencies (`DfE`, `MEXT`, `MEB`, `Ofqual`, `Ofsted`, `NASUWT`, `NFER`, `NBER`). Formal IDs (`T1`–`X1`) appear only inside structured summary/agenda tables (`Table 8`, `Table 9`), while narrative prose restates concepts directly.
4. **Scope, Reading Guide, Author Propositions & Future Research Agenda:** Preserved the non-universality / lived-experience / Türkiye-to-global scope note at the top of `00-front.md` and `01-introduction.md`, the **Унших заавар** (Reading Guide) directing readers to Section 14 first inside both `00-front.md` and `docs/metadata.mn.yaml`, all 26 verdicts in `12-verdicts.md` Table 8, and the full Section 14.1 Future Research Agenda including Table 9 (`T3, T4, S4, S6, P1, P6, K1, M1, X1`).
5. **Direct Primary-Source Citation & Figure Integrity:** Programmatic parity check confirmed **0 citation mismatches** across all 17 section files vs `wks/sections/en/`. All 5 figure links point to `figures/fig1-five-body-mn.svg` through `figures/fig5-complaints-by-language-mn.svg` with plain Unicode math (no `$...$` LaTeX in `![...]` alt-text) and no leading `Зураг N.` / `Figure N.` prefix.
6. **Anti-Hallucination & Metadata Safeguards:** All numeric values, units, sample sizes (`n`), confidence intervals, equations (`$...$`), causal hedges, `abstract-only` disclosures (`[зөвхөн хураангуйг үзсэн]` auto-generated in `## Ном зүй`), competing interest (UnTrap), and AI Usage Policy & Hallucination Disclaimer match the English source and are synchronized across `00-front.md`, `docs/metadata.mn.yaml`, and `15-statements.md`. Zero fabricated claims, numbers, or citations.

## Automated Verification Outputs

- `python3 -X utf8 ../../.shared/scripts/verify.py citations mn` -> `citations: ok`
- `python3 -X utf8 ../../.shared/scripts/verify.py numbers mn` -> `numbers: 0 paragraphs need manual review`
- `python3 -X utf8 ../../.shared/scripts/verify.py style mn` -> `style: 0 tics`
- `python3 -X utf8 ../../.shared/scripts/verify.py build mn` -> `article.mn.md: 18826 words, 150 references` / `article.mn.zip: 7 files (article.mn.md, docs/metadata.mn.yaml, 5 SVG figures)`
