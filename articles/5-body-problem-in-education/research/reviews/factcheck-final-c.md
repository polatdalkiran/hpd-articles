# Final fact-check C: numbers flags in 09-complaints.md and 10-social-effects.md

Paths are under `resources/library/`.

| File | Flag | Outcome | Evidence |
|---|---|---|---|
| 09 | 14500 | Found, citation kept | `countries-east/kr-2023-teachers-union-parent-complaint-survey/` index.md, meta.json and original.html.txt give 14500, and 001-14500.md and original.html.txt give "1만4…" (about 14,500). |
| 09 | 2531 | Not in the cited source's text, found in a different source. Added `@pew-2024-teacher-survey-topline` to the table row. | The cited `official-statistics/pew-2024-how-teachers-manage-workload/` has 2,531 only in meta.json (note). `official-statistics/pew-2024-teacher-survey-topline/001-pew-research-center.md` lines 16 and 24 give "TOTAL N=2,531" and public K-12 teachers 2,531, ±2.4 points. The cited source's 84% claim is unchanged. |
| 09 | 4345 | Found, citation kept | `countries-east/tr-2024-egitim-sen-leave-profession-survey/001-turkgun.md` line 49: "81 ilde 4 bin 345 öğretmenle yapılan anket" (written out in words, which is why the checker missed it). The 79% "not valued" figure is on line 73. |
| 10 | 1.01, 1.08 | Found, citation kept | `parents-family/academic-pressure-adolescent-depression-england-2026-lancet/001-abstract.md`: "adjusted odds ratio 1·08, 1·01-1·16" (middle-dot decimal format). |
| 10 | 7119 | Found, citation kept | `countries-east/jp-2024-mental-illness-leave-mext/001-section.md` line 64 and original.html.txt line 82: 7,119 on leave for mental illness in R5 (fiscal 2023), a record. |
| 10 | 36.6 | Found, citation kept | `countries-east/jp-2023-working-time-survey-news/original.html.txt` line 273 and the title: 36.6% of lower-secondary teachers above 80 hours of overtime a month. The survey is the fiscal 2022 provisional result. |
| 10 | 45.4 | Found, citation kept | `turkiye/turk-egitim-sen-ogretmene-siddet-anket/001-haberler-...md` line 7: violence exposure rose from 41.4% to 45.4%. The 2017 date is on line 9. |
| 10 | 90.4 | Found, citation kept | `countries-east/koreatimes-2026-protection-paradox/001-korea-s-child-protection-paradox-...md` line 24: "90.4 percent of the 993 concluded cases ended with no charges". |

The Korean income-band sentence in 10 was not restored. `verify.py citations en` passes after the edit.
