# Fact-check C: sections 09 to 15, 00 tallies, social numbers, disclosures

Checked against stored source text (library `find`), research/social/analysis.json, research/provenance.md.
`verify.py citations en`: ok. `verify.py numbers en`: 14 paragraphs flagged at start (five in my files, listed below).

## Changes made

| file | was | now | reason |
|---|---|---|---|
| 10 | "4% of those who were not [considering leaving]" | "not or were unsure" | DfE wave 4 p.36: "not considering leaving or were not sure" |
| 10 | US teachers "felt overwhelmed" 74% / 49% | "found teaching overwhelming extremely often or often" | Pew: frequency wording was dropped |
| 10 | coroner: inspection "contributed to the death" | "contributed more than minimally" | Regulation 28 report para 8: legal test |
| 10 | review "positive link ... in 48 of 52 studies" | 48 studies found positive association of academic pressure *or timing within the school year* with at least one outcome | Steare 2023 abstract; 39 cross-sectional is of 52 |
| 10 | "By income band, participation 87.6% against 58.1%" | names the bands (>=8 million won/month vs <3 million won) and says per pupil | Release tables 11 and 6: 87.6%/67.6 (man-won) vs 58.1%/20.5; the old wording did not say which bands |
| 11 | Google trial "+5.5 points, N=165" | "+5.5 percentage points on a later problem against human tutors, interval -1.4 to 12.4" | Source results: interval includes zero; comparator was human tutor |
| 11 | NCLB "maths +0.22 SD" | "4th-grade maths effect size 0.22 by 2007" | Dee and Jacob abstract |
| 11 | China interviews "describe parents taking over tutoring anyway" after the ban | mothers "still return to tutoring and homework"; author argues policy added to their burden | source does not link this to a parent-checking ban |

## Flags from `numbers en` in my files

- 09: 14,500 (Korean union, cited source: "1만4500여명", 81.6%); 2,531 (Pew; n is in the library meta.json note, "Survey of 2,531 public K-12 teachers, fielded Oct-Nov 2023", and not in the report text we hold: kept, low risk); 4,345 (Turkish survey text: "4 bin 345 öğretmen"). All inside table rows, so the paragraph check cannot see the row source.
- 10: 1.01 and 1.08 (Lancet abstract, OR 1.08, 1.01-1.16); 7,119 (MEXT, record "過去最多"); 36.6% (jp-2023 news: 中学校36.6%); 205,000 and 676,000 (release: 20.5 and 67.6 in units of 10,000 won); 45.4 (Turk Egitim-Sen 2017); 90.4 (Korea Times). All present in the cited source; no further edit.

## Verified without change

- Table 5: TALIS NIER chart values (lower secondary OECD 34.7/31.1/40.3/51.7/41.6; primary averages are the 43.0/37.9/40.7/53.4/48.6 column; layout is garbled so identification rests on the Japan-vs-average pattern); England 71/59/50/50/41/38; Pew 84%; Korea 56.9 (n=3,477) and 81.6; Turkey 79 and 77.8; Parentkind one in three / one in four, n=5,490; WHO 63/43 and 54/40. Ranks (England sixth of six, OECD third of five) correct. Korean gap 24.7, "25 points" ok. Tweets 49,528/247,484 = 20.0%.
- Social numbers (sections 09, 13) match analysis.json: 18,695 / 2,328 / 1,493 / 903 / 723 / 180 / 419; platforms 618 Bluesky + 34 + 13 + 16 + 42 = 105; speaker O 48.8%; body shares and equal-language weights; kappa ranges 0.70-0.79 (cross-cutting 0.65); Table 6 rows (k, %, CI, kappa); language cells; co-occurrence 0 to 13.
- Disclosures (13, 15) match provenance.md: models and roles, coder A/B (18% subsample = 419/2,328), no human validation, platforms excluded, five posts per account, personas not data. Section 13: "256 sources, 83 abstract only, 63 metadata only" equals INDEX.md.
- Table 7: DfE 2019 (2.2 and 1.7 h, 49 to 21, 56 to 37, 40% primary relief, about 20% otherwise); FLASH 52+51=103 schools, 0.16 and 0.17; ManyClasses 0.002 [-0.05, 0.05], 38 classes; Patall 14 studies; Kyoin 79.3% (KFTA, n=4,104); 35% curriculum cut (Egitim-Sen); NIER Japan hours about 4 h lower (52.1 vs 56.1; 55.1 vs 59.1).
- Section 12 / abstract tallies: Table 8 gives 2 contradicted (T1, T2), 11 partly (T5, T6, T7, S1, S3, S7, P3, P4, P5, K2, M2), 4 contested (S2, S5, P2, M3), 9 untested (T3, T4, S4, S6, P1, P6, K1, M1, X1) = 26. Abstract (00) and section 12 text state 11/4/2/9. **No mismatch.**
- Section 14: 4.6 h x about 3 = 13.9 h scenario; claims restate sections already checked.

## Not resolved / notes

- K1 is "Untested" with grade D (a press allegation). Consistent with the scale only if D means "indirect"; the author should confirm the scale wording in Section 2.
- The Sozcu article is dated 28 July 2023 though its id says 2025; the table gives no year.
- Pew n (2,531) rests on library metadata, not report text.
- Table 8 cells for T3 to X1 sources were spot-checked (Malawi beliefs, Karau abstract, Pew teen use, Dumont, Sozcu); the remaining abstract-only citations were not re-opened.
- Section 08 flags (not in scope) remain.
