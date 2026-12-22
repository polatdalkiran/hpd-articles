# Fact-check A: sections 00 to 04

Method: each cited sentence and table cell was checked against stored source text (library `find` and direct reads), and our own numbers against `research/social/analysis.json`, `analysis.md`, `research/model.json`, `research/provenance.md`, `social.py` and `resources/INDEX.md`. After the edits, `verify.py citations en` reports ok and `style en` reports 0 tics.

## Changes made

| # | file | was | now | reason (source passage) |
|---|---|---|---|---|
| 1 | docs/outline.md (3 places) | Stack Exchange "undated" | "not restricted to that period" / "not date-restricted" | `social.py` queries Stack Exchange sorted by creation, newest 100 per query, with no date window; provenance.md says the same. Section 02 and Figure 3 caption (section 09) already read correctly; the outline still carried the error. |
| 2 | 01 | Cooper 2006: "US studies from 1987 to 2003" | "studies conducted since 1987" | The stored abstract says only "research conducted in the United States since 1987". The end year 2003 is not in the stored text (abstract-only source). |
| 3 | 01, 04 | Pew: "In 2023, 84% of US teachers ... lacked time" | "public K-12 teachers", "autumn 2023", "regular work hours" | Stored report: "84% say they don't have enough time during their regular work hours"; population is public K-12 teachers (report line 88). The fieldwork date is in meta.json ("fielded Oct-Nov 2023"), not in the page text. |
| 4 | 03 Table 2 | S to A: "political use of results" | "PISA results shaped policy reform in most participating systems" | Breakspear abstract: PISA "has had an influence on policy reform in the majority of participating countries". "Political use" and "targets" are not in the abstract. |
| 5 | 03 Table 2 | P to L: "survey" | "press report of a Korean TALIS survey" | The source is a Segye press report (56.9% parent complaints, lower-secondary, Korea). Grade D. |
| 6 | 03 | detector "misreads some honest writers" | "misclassifies non-native English writing as machine-made" | Liang abstract (abstract-only) states exactly this. |
| 7 | 03 | Jerrim: "Stress spreads among colleagues in a study of more than 100,000 teachers" | "associated among colleagues within schools, ... over 40 countries" | Abstract: "strong evidence of emotional contagion", from observational data; causal verb softened, "over 40 countries" added. |
| 8 | 04 | DfE 2025: marking "came last" in "the 2025 order of six items" | "ranked sixth among the ten tasks" | Figure 3.1 lists ten tasks; too-much shares are 71, 59, 50, 50, 41, 38, 34, 34, 27, 15. Marking (38%) is sixth. Citation added. |
| 9 | 04 | France: 10% of time was "the highest among the tasks compared" | "highest share among the countries compared" | Cnesco slide 9: "le plus haut taux observé parmi les pays comparés". |
| 10 | 04 | DfE 2019: "teachers who marked", "far too much work", "53% of primary teachers" | "teachers and middle leaders"; "far too much time" on marking; 53% "spent too much time on it" | Source population is teachers and middle leaders; 8.8 vs 4.1 h refers to perceiving marking as far too much vs about right; the 53% is for marking only. The 2016 figure (8.0 h) is likewise "secondary school classroom teachers and middle leaders". |
| 11 | 04 | Qualitative study: "teachers saying 10% of time ... two or three hours" | "some full-time teachers ... 10% of teaching time set aside for planning, preparation and assessment ... two or three hours a week" | Source text, section 3. |
| 12 | 04 | Japan ratio: "five fewer pupils per teacher went with 2.8 fewer working hours" | adds "lower-secondary" and "a week" | Abstract: lowering the ratio by five in lower-secondary school was associated with 2.8 h shorter weekly hours. |
| 13 | 04 | "English teachers worked 12.8 hours outside school" | "teachers and middle leaders reported 12.8 hours ... in evenings, weekends and other out-of-school time" | DfE 2019 section 3.4. |
| 14 | 04 | Turkey: "74.5% said money problems strain family relations" in a "union survey" | "online union survey", "74.5% of respondents said economic difficulties affect their family relations" | Türkgün text: online survey of 4 bin 345 teachers in 81 provinces; 74,5%. |
| 15 | 04 | Brimi: "graded by 73 US teachers" | "graded on a 100-point scale by 73 teachers in a single US school district" | Brimi: 90 teachers graded; 73 used the 100-point scale; one district. |
| 16 | 04 | Tisi: "A review found the same examiner no more consistent than two different ones" | review "quotes one essay-marking case" with that result | Tisi section 016 quotes Meadows and Billington for a single case, not a general finding. |
| 17 | 04 | Madigan: "Four of seven studies linked teacher burnout to pupil outcomes" | "In a review of seven studies of academic achievement, four associated teacher burnout with worse achievement" | Madigan p. 11: seven achievement studies; "associated with worse achievement more often than not (in four of ..." |
| 18 | 04 | Leavers: "53% earned less, at 34.8 hours" (year implied 2024) | "In 2025, of leavers still in work, 53% reported earning less ..., 34.8 h against 48.2 for those still teaching or leading" | Wave 4 summary, comparison section; the sentence had merged two statistics. |
| 19 | 04 | Turkey: "68.3% ... would leave" | "online respondents said they would leave for a better job" | Türkgün: 68.3% would leave if a better job existed. |
| 20 | 04 | "Japan has the longest hours and still above-average fulfilment" | "longest hours among participants ... higher job satisfaction than other graduates" | NIER p. 2 chart is PIAAC job satisfaction of teachers minus other graduates (Japan +19.6 points); it is not an above-average-fulfilment measure. |
| 21 | 00 | "40.3% of teachers ... 51.7%" | "OECD lower-secondary teachers" | Population in NIER chart is the OECD lower-secondary mean (27 systems). |

## Checked and confirmed (no change)

- NIER TALIS 2024 (OECD lower-secondary mean): 4.6 h marking, 22.7 h teaching, 41.0 h total, 40.3% marking stress, 51.7% administration, 41.6% parents' concerns, 27 systems. Japan lower-secondary stress 25.3% to 36.6%, marking hours 4.6 to 4.3 (did not rise). The page layout is garbled, and I read the groups as Japan primary, primary average, Japan lower-secondary, OECD in that order.
- Section 1: 4.6/41.0 = 11.2% ("a little over a tenth"); WHO 63% girls, 43% boys, 2021/22, aged 15; TIMSS d = 0.186 overall, grade 4 = -0.057, grade 8 = 0.256 (Ozyildirim Table 2).
- Section 3 arithmetic: W = 100 x 50 x 10 = 50,000 s = 13.9 h; C = 4.6 h = 16,560 s; u = 3.02; q-bar = 0.331. The 0.33 and 100 flagged by `numbers` are our own scenario computations, not source numbers.
- Table 3 matches model.json for all five rows. 4.5 h a week gives 32.4 s per pupil per day and 3.24 s per test item (model.json budgets).
- Section 2: 256 sources = 110 full-text + 83 abstract-only + 63 metadata-only (INDEX.md); 18,695 posts; 2,328 sampled (480 en, up to 280 per other language, `social.py`); 419 double-coded = 18%; kappa 0.68 relevance, 0.76 complaint; 194 jointly relevant posts; 1,493 relevant; 903 complaints; 180 uncoded; 723 denominator. The `numbers` flags on 1493 and 903 are our corpus counts from analysis.json. 600-character cut, 5 posts per account, 14-day window and 50 matches per query agree with `social.py`.
- Abstract: 11 + 4 + 2 + 9 = 26 verdicts, matching the 26 rows of section 12; marking 7.2% (52 of 723) and teacher body 28.9% (209 of 723) match analysis.md.
- Section 4: DfE 2019 hours (6.0, 6.3, 8.8, 4.1, 53%, 12.8), DfE 2016 8.0 h, DfE 2023 51% and 43%, DfE 2025 38%, 71%, 50%, wave 3 pay dissatisfaction 58% (2024), EEF 44,000 respondents, MEXT grading 25 and 36 weekday minutes and 4 and 12 weekend minutes (definition includes test setting and report cards), Sudkamp .63 across 75 studies, Glockner overestimation, Cowan three to five chunks, Korea 21% regret, Korea 56.9% parent-complaint stress.
- `numbers` flag 4,345 in section 04: present in the Turkish source as "4 bin 345", which the tool cannot match.

## Gaps and notes for others

- The Cooper end year (2003) is not in the stored abstract. Section 08 and others cite Pew "in 2023" the same way; the date rests on meta.json only.
- The Pew statement "autumn 2023" rests on the library metadata note, not on the page text.
- Table 2 sources for P to H (French and Turkish documents) were confirmed only as far as the stored passages go: the French reply records parental pressure for homework; the Turkish study is qualitative.
- Outside my files, `numbers` still flags sections 05, 06, 08, 09 and 10; these were not reviewed here. `research/tasks/08-factcheck.json` still contains the word "undated" and was left untouched.
