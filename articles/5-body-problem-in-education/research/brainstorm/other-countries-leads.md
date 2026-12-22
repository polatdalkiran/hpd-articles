# Other-countries research note: leads and verification

Input: `resources/library/eğitimde_5_cisim_problemi_akademik_makale-other-countries.md` (Turkish, 13 extra countries).

**Status: research input only. Not a source. Nothing in it is cited, and no figure from it is in the article.** It names sources, but none of them is in `research/sources/`, and the library rules forbid citing an unindexed or metadata-only source.

## Why nothing was adopted

1. **Claims could not be checked.** The one source it names that is in the library, ACER's TALIS 2024 Australian report, is **abstract-only** in the library. The stored text has no hours, stress or median-workload figures, so the document's Australian numbers (median 50 hours, 34% high stress, 75% working 45+ hours) can't be confirmed.
2. **Singapore figures conflict within the document.** It gives 47.3 hours a week (TALIS) and 53 hours (MOE) without reconciling them. It also gives household tuition spending of SGD 1.8 billion and a 15-year rise from SGD 680 million. No library source holds these figures.
3. **The bibliography includes items that can't be verified from here.** Examples include the Cornelsen 2026 study, the UNESCO October 2026 report (the library holds UNESCO's 2024 report, which the document does not cite), and the arXiv PISA machine-learning preprint `2606.00791`. The "Pritchett 2019" Argentina paper is not in the library or the manifests, so no stored text exists for it.
4. **One quotation is unusable as it stands.** The document presents an "OECD confession" from the TALIS 2024 acknowledgements as a possible epigraph. It is not in any stored source, so it can't be quoted.
5. **Scope claims are not supportable.** "21 countries, 5 continents, over 3.5 billion people" is not a method. The article's methods (section 2) cover 9 core countries plus 3 contrasts, and they do not claim global coverage. Adding countries would change the protocol.
6. **Overreach in the interpretation.** Statements such as "a machine-learning study proves that anxiety lowers performance on every continent" describe correlation at a scale the source can't support. The article's own rule (correlational designs, no proof) would reject them.

## Usable idea (not evidence)

The document's four-cluster grouping is a reasonable way to present counter-examples: (A) centralised exams and shadow education, (B) bureaucracy and accountability, (C) fixed timetables with support shortages, (D) classroom discipline and fragmented employment. It sits close to what section 8 ("Where the pattern bends") already does for the eight core countries. If it is ever used, it must be rebuilt from sourced data for each country.

## Lead list, with status

| Country | Lead in the document | Status in this project |
|---|---|---|
| Australia | TALIS 2024 workload, stress, median hours | Source in library is abstract-only; figures unverified |
| Singapore | 47.3 / 53 hours; SGD 1.8 bn tuition | Not in library; conflicting figures |
| Alberta (Canada) | 42% high stress; 46.9 hours | Not in library |
| Germany | Schulbarometer 2024/2026; principals' surveys | Not in library |
| Russia | 6 classes, 22–23 pupils, tuition fraud | Not in library; old and unverified sources |
| Italy, Spain | Support-staff shortage; fixed annual hours | Not in library; OECD TALIS figures unverified |
| Brazil | 21% of lesson time on discipline | Not in library |
| Argentina | Multi-school employment (~9 hours a week per school) | Not in library |
| Egypt | Class sizes, tutoring spend, 250,000 classroom gap | Not in library |
| Iran | Suicide and exam-failure shares | Not in library; press and NCRI sources are not usable |
| Pakistan | Tuition by income quartile | Not in library |
| India | Exam-failure suicides; 81% of students cite exams | Not in library; NCRB and NCERT reports not stored |

## To use any of these, a verified route is needed

1. Run a librarian pass (`library.py search` and `fetch`) for each lead with a DOI or open URL. Add only those that reach `full-text` or `abstract-only` status.
2. Check each number against the stored text, using the fact-checker's method.
3. Update the protocol (`research/protocol.md`) before adding any country, since the scope is part of the design.
4. Keep the article's no-prescription scope.

Until then, the article stays at 9 core countries and 3 contrasts, as in section 2 of the methods.
