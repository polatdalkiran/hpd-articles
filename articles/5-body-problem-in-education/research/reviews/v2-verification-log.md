# v2-fixed.md: web verification log (pass 4)

Date: 2026-11-24. Tool: WebSearch (standard). Firecrawl was not usable: the configured key in `.claude/settings.json` is a placeholder, and the `mcp.firecrawl.dev` OAuth server needs an interactive login.
Backup before edits: scratchpad `v2-fixed.pre-verify.md`.

| Claim (v2-fixed.md) | Search result | Action |
|---|---|---|
| Australia: TALIS 2024 "%34 high stress, world #2" (sec. 3.3; matrix row) | Not found. Only 34% seen was an OECD figure on curriculum-change stress | Removed the rank and the number; kept "above OECD average" (ACER/OECD) |
| Pakistan: 26 M out-of-school, "ASER Pakistan 2024" (sec. 3.2; matrix) | No ASER 2024 report found; results were ASER 2021/2023 only | Figure removed; citation changed to ASER 2021, 2023 |
| Pakistan: private-tuition %6 / %11-14 by quartile | Not found; ASER Punjab figures differ (33%/20%; 38%/30%) | Quartile figures removed |
| Russia: 75% burnout symptoms, 38% acute, "2022" (sec. 3.4; matrix) | Source is a national survey of autumn 2020 ("I Am a Teacher"); 2022 is a Bashkortostan study citing it | Year set to 2020; flagged as secondary reporting; matrix reference corrected |
| UK: 49.3 h secondary (2025) | Confirmed (Schools Week; DfE WLTL wave 4, Nov 2025) | Kept |
| UK: 52.4 h (2023) and 50.3 h (2024) baseline | Sources conflict: wave 3 gives 47.8 h (2024 baseline) vs Schools Week 50.3 h | NOT changed; check DfE data tables before use |

## Still open
- Sections 3.2-3.4 and the matrix for France, Italy, Spain, Germany, Japan, Korea, Egypt, Iran, Brazil, Argentina, Canada, Norway, Switzerland were not re-checked in this pass.
- UK 52.4 h baseline: resolve against the DfE data tables.
- The ASER Pakistan 2024 reference entry (line ~488) gives year 2024 with title "National 2023"; confirm the bibliographic year.
- Author placeholders (ORCID, Zenodo DOI) remain by design.

## Update (Firecrawl enabled, same day)

| Claim | Source checked | Action |
|---|---|---|
| UK 52.4 h (2023), 49.3 h (2025) mixed scopes | DfE WLTL wave 4 summary, phase table (secondary: 51.2 / 51.4 / 50.3 / 49.3 for 2022-2025); WLTL wave 4 research report (full-time teachers, all phases: 51.9 / 52.4 / 51.2 / 50.1) | Scopes separated: full-time all phases 52.4 (2023) → 50.1 (2025); secondary 50.3 (2024) → 49.3 (2025). Prose and matrix row updated. The earlier "47.8 h" wave 3 figure is the DfE "distribution of hours" measure, a different series, not used. |

The UK open item is closed. Firecrawl note: `firecrawl_search` with `scrapeOptions` returned about 400k characters and was too large; without it, results are short excerpts and suitable for checks.

## Update 2 (Firecrawl): TALIS country checks

| Claim | Source | Result | Action |
|---|---|---|---|
| Korea: 56.9% parent complaints (main stress) | Korea JoongAng Daily, Korea Herald, Chosun (TALIS 2024) | Confirmed | Kept |
| Korea: admin load 50%, class discipline 49% | same (admin 46.9%) | Admin wrong; discipline not found | Admin set to 46.9%; discipline removed |
| Canada (Alberta): 42% high stress; OECD avg 19% | OECD country notes; ATA news | Confirmed | Kept |
| Canada (Alberta): "world #1 of 50+ systems"; 2018 27% | OECD note says "higher than OECD average", no rank found | Not confirmed | Rank softened to "among the highest-stress systems"; 2018 value removed |
| Singapore: 47.3 h/week (OECD avg 41) | OECD country notes | Confirmed | Kept with OECD average |
| Singapore: "3rd in the world"; MOE 53 h | not found | Not confirmed | Removed |

Still unchecked (sections 3.2-3.4): Japan 55.1 h and 27%/14%; Egypt 80% of classes ≥40 and 250,000 classrooms; Iran 5% and 43% depression; Germany 33%/10%/25%; France 5.3 h; Italy and Spain 880 h / 744-770 h; Brazil 21%; Argentina ~9 h; US RAND 53 h / 44 h / $70k vs $88k; Ofsted/UK 54% figure; India NCERT 81%, NCRB 2,248.

## Update 3 (Firecrawl): remaining country checks

| Claim | Source | Result | Action |
|---|---|---|---|
| Japan 55.1 h/wk; admin 5.2 h | OECD TALIS 2024 country note | Confirmed (OECD avg 41 h; admin 3 h) | Kept |
| Egypt: 80% of classes at 40+ | not found; overcrowding (40-50 pupils) confirmed by AJOL article | Not confirmed | Exact share removed |
| Egypt: 250,000 classroom shortage | HRW (2025), EIPR (2025), AUC policy paper | Confirmed | Kept; citation in the article names a different source, check |
| Iran: 5% of suicides from exam failure | PMC11268324 | Confirmed | Kept |
| Iran: 16.5 M students, 43% depression | not found; systematic review says about half of university students | Not confirmed | Figures removed, wording "widespread" |
| France: 5.3 h marking (full-time) | OECD TALIS 2024 country note (OECD avg 4.6) | Confirmed | Kept |
| Italy: 744-770 h band | OECD Education at a Glance 2026: 752 h primary | Band wrong | Replaced with 752 h, cited to EAG 2026 |
| Spain: 880 h; OECD primary avg 773 h | 773 confirmed (OECD via bonviewpress); Spain 880 not found | Spain not confirmed | Spain value flagged as unverified |
| Brazil: 21% class time on discipline (OECD avg 15%) | OECD TALIS 2024 country note | Confirmed | Kept |
| US RAND: 53 h; 44 h for other adults | NEA (RAND 2025); transformingeducation | 53 confirmed; the comparator differs between sources (46 vs 44) | Kept, comparator flagged |
| US RAND: salary $70k vs $88k; "36% say pay adequate" | RAND 2025: ~$73k base; 2026: $75.6k vs ~$105k | Not confirmed for the stated year | NOT changed; verify against the RAND 2025 report |
| India: 2,248 exam-failure suicides; 7.6% students | PMC11558707, PMC11268324, Lok Sabha answer | Confirmed | Kept |
| India: NCERT 81% | NCERT survey (2022) | 81% cite academics; 28% cite exams/results alone | Sentence corrected |
| Germany: Schulbarometer 33% / 10% / 25% | Bosch Stiftung 2025/2026 pages found; figures not in excerpts | Not confirmed | NOT changed; check the PDF |
| Argentina: ~9 h at one school | not searched | Unchecked | NOT changed |
| UK: 54% of teachers say workload unacceptable and beyond control | not searched | Unchecked | NOT changed |
| Japan: 63% admin stress, 27% high stress, 14% ... | not searched | Unchecked | NOT changed |
