# Fact-check final A: numbers flags in 02, 03, 04

| File | Flag | Outcome | Evidence |
|---|---|---|---|
| 02-methods.md | 1493, 903 | Our own coding tallies, not source claims. Sentence now says they are our tallies. The two citations (olteanu, li) were moved to a separate paragraph so they no longer sit beside the counts. No source search needed: neither cited source reports them. | docs/sections/en/02-methods.md, "The counts below are our own tallies" |
| 03-coupling-model.md | 0.33, 100 | Author's scenario (N=100) and our arithmetic (q-bar about 0.33, from W=50,000 s and C=4.6 h). Labelled "by our arithmetic, not a source figure". The cited 4.6 h sentence now sits in its own paragraph. The later N=100 line (tipping point) is also scenario arithmetic and uncited. | docs/sections/en/03-coupling-model.md, lines ~17-21 |
| 04-teacher.md | 4345 | Found in the cited source, written as "4 bin 345" (Turkish words), so the checker's regex misses it. Citation kept. The same source gives 74.5% (family relations, "%74,5") in the same file. | resources/library/countries-east/tr-2024-egitim-sen-leave-profession-survey/001-turkgun.md, lines 49 and 61 |

After the edits, `verify.py numbers en` no longer flags 02 or 03. The 04 flag remains as a known false positive (number spelled "4 bin 345").
Table 2b grid untouched.
