# Fact-check B: sections 05, 06, 07, 08 (English)

Method: each cited sentence and table cell opened against the stored passage (library.py find, or direct read of the
passage file). Chinese (mee-2021, cn-2024, GMW), French (an-devoirs, rakocevic, snes-fsu, ser-2024), German (lch-2019,
lch-2024, bosch-2025, dumont), Japanese (mext, nier, jp mental-illness leave), Korean (segye, kr-2026) and Turkish
(ilkokul, ev-odevleri, portre, tr-2024, sozcu) passages were read in the original language.
Final state: `verify.py citations en` = ok; `verify.py numbers en` flags in these files are explained below.

## Errors corrected

| file | was | now | evidence |
|---|---|---|---|
| 05 | feedback d = 0.48 | d = 0.55 (interval 0.48 to 0.62) | wisniewski-2020: "d = 0.55 ... 17% negative ... CI 0.48 to 0.62"; 0.48 was the lower bound |
| 05 | David 2024: effort aversive "in samples that were mostly adults" | workers, athletes, college students; Asia effect somewhat weaker than Europe/North America | abstract does not say "mostly adults" |
| 05 | Galloway: "Those students reported more engagement and stress" | students who did more hours reported more engagement and stress; "privileged" replaced by source wording | abstract |
| 05 | dopamine review "role in effort" | "precise role of dopamine in cost-benefit decisions" | abstract |
| 05 | Westbrook "synthesis capacity ... effort" | dopamine synthesis capacity, cognitive effort, young healthy adults | abstract |
| 05 | Rosario: "substantive follow-up helped ... with small effects" | 3 of 5 follow-up types raised exam scores (orally, board, collect and grade); "small effects" removed, no effect size found in text; 26 = 45 randomised minus 19 excluded | 001, 002 passages |
| 05 | Pew 2026: "21% ... to some extent" | 10% all or most, 21% some, 23% a little, 45% none; 59% = school students use chatbots to cheat at least somewhat often | Pew 2026 p.6, p.9 |
| 05 | Lee 2024 "stayed stable" | "relatively stable", self-reported, three high schools before/after ChatGPT | abstract |
| 05 | Bastani: "chatbot raised practice performance by 48%, unaided 17% worse" | base chatbot, grades, high-school maths, field experiment; 17% vs pupils who never had access; tutor version with safeguards | abstract |
| 05 | Fan: "117 students" | 117 university students; knowledge gain and transfer no difference | abstract |
| 05 | Kestin: "beat active learning in one college course" | randomised trial, college students, more learning in less time; "one course" not in abstract | abstract |
| 05 | Glass and Kang | marked as press release (Rutgers); 14% to 55% retained | ScienceDaily text |
| 06 | Chinese six-parent study: "six interviewed parents described taking on tutoring"; "six Chinese mothers described homework after the working day" | 6 parents = 4 fathers + 2 mothers of junior-high pupils; mothers: tutoring classes not possible, sometimes extra help at home, forgot content, help can burden child; fathers left it to mothers. "After the working day" not in source, removed | cn-2024 section 4 |
| 06 | GMW: "a district admitted parents take over parent-child tasks" | Hangzhou Linping district bureau, kindergarten craft tasks, some parents | GMW 2024-06-11 |
| 06 | Dizon-Ross: "poorest parents were least accurate" | poorer, less-educated parents less accurate than richer | intro of paper |
| 06 | Maloney: "associated with less learning" | children of maths-anxious parents who report frequent help learned less over the school year, grades 1-2 | abstract |
| 06 | Barger "engagement at +.07" read as an association | achievement r = -.15, "but not engagement (r = .07)" | abstract |
| 06 | Dumont: population | non-academic tracks, grade 5 to 7 | abstract |
| 06 | Parentkind: "reported arguments" | "say homework causes arguments at home" (one in three); 70% useful confirmed | foreword and p.4 |
| 06 | "Pupils there were mostly positive" (implied same Turkish study) | separate Turkish interview study (portre-2020) | file ids differ |
| 06 | Unequal-homework 2024: "capacity unequal by class and confidence" | Covid-19 distance-learning study; class predicts cultural capital and parental self-efficacy, which contribute to achievement inequality | abstract |
| 06 | Korea 56.9% | "responding to parent complaints", lower-secondary teachers (Portugal 60.6% higher) | segye text |
| 07 | Au 2007 "narrowed in most, expansion in a minority" | narrowing is "primary effect", expansion in "a significant minority of cases" | abstract |
| 07 | 71% districts cited as "a 2006 survey" | Center on Education Policy 2006, known only via NBER working paper | Dee and Jacob text |
| 07 | Sozcu allegation dated 2025 | article dated 28 July 2023; wording matched to the headline and lede | passage header |
| 07 | NASUWT "one union's respondents in Great Britain ... self-selected member survey" | 10,626 teachers across UK and Crown Dependencies, 2025; sampling method not stated in passage | NASUWT page |
| 07 | Ofsted "73% of school workers in an Ofsted survey" | 2026 assessment quotes the 2024 Big Listen IFF report: 73% "more likely to say inspections always affected" wellbeing | Ofsted 2026 section 3 |
| 08 | Japan marking 4.3 h/week | 4.2 h/week lower secondary (4.4 in 2018); 4.3 is primary admin | nier p.12 table |
| 08 | Japan marking stress 36.6% | lower secondary, 2024, 25.3% in 2018 | nier p.12 |
| 08 | Japan "mext 2022 ... 10:45 a day" | weekday, October-November tabulation, class teachers (R4 = 2022) | mext p.16 |
| 08 | Japan fulfilment | satisfaction with interest and worth of work above international average | nier p.14 |
| 08 | CH "parents' cooperation 3.9 of 6" | not in source; replaced by parents domain 4.1 of 6 (public image 2.5 confirmed) | ser-2024 section 3.2.3.6 |
| 08 | TR "strongest item" 79% | 79% named "teachers not valued" the biggest problem in education | turkgun passage |
| 08 | SG year 2021 | fieldwork 2017, 20 parents | sg-2021 method |
| 08 | England strain 71%, 38% | "too much time on" administration and marking | DfE wave 4 p.10 |
| 08 | England 2019 marking | among teachers and middle leaders who did any marking | DfE 2019 fig. 6 |
| 08 | FR 9 in 10 | union members, incivility or violence | SNES-FSU |
| 08 | FR parents asking | "certains parents" | an-devoirs reply |
| 08 | DfE 2019 "a minority" | typically around 20% or less | key findings |
| 08 | Korea 15.9% vs 19.3% had no citation | citation added | segye |
| 08 | US cell 2,531 | removed n; figure appears only in library metadata, not in the passage |  |

## Number flags still printed by verify.py (all verified in source; checker cannot match)

- 05 0.55/0.62 and 06/08 56.9, 15.9: source text escapes the decimal point (`0\.55`, `56\.9`), so the string match fails.
- 08 2022: the MEXT source is dated by Reiwa year (令和4年度); 2022 is the conversion.
- 08 1916/2086/2222: Swiss apostrophe thousands separators (1‘916) in lch-2019.
- 08 table flag covers whole table; each cell checked above.
- 05 0.48: appears in source as the interval lower bound.

## Checked, no change

Kluger d = .41, over a third; Kulik; ManyClasses 0.002 [-0.05, 0.05], 38 classes; phone r = -0.162 and -0.110 (n = 48,490),
1% to 3% of variance is r squared of 0.012 to 0.026 (our arithmetic confirmed); Steel 691; Karau 78; Pew 2025 13% and 26%;
Liang; Jerrim; DfE 32%; Grey; Adamson; Komatsu; Breakspear; Dee and Jacob 0.22; Neal; Jacob 4 to 5%; Patall 14; Pressman;
math meta r = -0.153, I2 94%, autonomy +0.133; meta -0.064; much-ado fixed effects; Tampere 47.2%, n = 2,310, 2010;
Korea 43.1 h, regret 21%, tutoring 80.0%; Japan 55.1 h, 0.77%, 7,119; LCH 2,086 to 2,222 vs 1,916; LCH 74% to 91%; Bosch 43+40 = 83%.

## Gaps

- Kurzban 2013 and Inzlicht 2018 (section 5) were not re-opened; their sentences are framing statements.
- Pew 2023 field year is stated only in library metadata (survey fielded Oct-Nov 2023), not in the passage text.
- Many sources are abstract-only (bastani, david, kluger, fan, kestin, lee, maloney, patall, dumont, much-ado); claims limited to abstracts.
- The "unaided performance" 17% and 48% are relative grade changes as stated in the abstract.
