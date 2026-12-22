# v1 validation 2: lines 121-260 (Section 2.1 table tail to Section 3.5)

File checked (read-only): `resources/library/.polat-dalkiran/egitimde_5_cisim_problemi_akademik_makale-v1.md`.
Evidence paths are relative to `resources/library/`. `verify.py citations en` returned `ok`, but it checks only the article sections, not this draft.

Verdicts: CONFIRMED, PARTLY, NOT FOUND, CONTRADICTED, SCENARIO.
NOT FOUND means no library passage carries the value. Where a library folder exists but is metadata-only or abstract-only, the note says so.

## Summary

- Most rows are NOT FOUND (no library passage). A minority are CONFIRMED (Pew, DfE, Bosch exhaustion, Japan hours, Korea 56.9% and 35%), a few PARTLY, three CONTRADICTED (Korea admin 50%, Swiss 22%, and the matrix copies of those), the rest SCENARIO.
- Most TALIS 2024 country figures cannot be checked. The OECD folders (`teacher-workload/oecd-2025-talis-2024-executive-summary`, `countries-west/oecd-2025-talis-2024-demands-of-teaching`, `framing/oecd-2025-talis-2024-results`) and the Norwegian press release (`official-statistics/kd-2025-talis-norge-pressmelding`) hold no figures. The first two and the Norwegian one are metadata-only. The third is abstract-only.
- RAND 2026 (`countries-west/rand-2026-state-of-american-teacher`) and RAND student AI use (`ai-homework/rand-2026-student-ai-homework`) are metadata-only.
- Galloway (2013), Pressman (2015), Bæck (2010, 2017), Deci (2000) and Shadmehr (2010) are abstract-only. Numbers beyond the abstract cannot be confirmed.
- No library source exists for Russia, Egypt, Iran, Argentina, India (NCERT/NCRB), Singapore (SingStat/MOE), China survey figures, Cornelsen, Böhm, Swiss Medical Weekly education strata, SKBF, CNA or Meduza. All are NOT FOUND.
- Pakistan has one qualitative abstract (`framing/kamran-2023-private-tutoring-punjab`, 50 parents). It is not the Gomal journal and gives no figures.

## Table

| Line | Claim (short) | Citation key | Verdict | Evidence location | Note |
|---|---|---|---|---|---|
| 121 | Russia profile row: 6 classes, 23 students, rho 79.9%, "acute burnout threshold" | none (model row) | SCENARIO | author's model | Parameters taken from the Russia claim at line 220, which is itself NOT FOUND. |
| 122 | Brazil profile: delta 0.21, rho 98.9% | none (model row) | SCENARIO | author's model | The 0.21 comes from the TALIS Brazil claim at line 230 (NOT FOUND). |
| 123 | Open-ended profile rho 130.2%, "physically impossible" | none | SCENARIO | author's model | Arithmetic only. |
| 124 | Egypt/India crowded class rho 137.9% | none | SCENARIO | author's model | The 45-student class size is an author assumption. |
| 126 | TALIS 2024 salary satisfaction 39% | OECD TALIS 2024 | NOT FOUND | `teacher-workload/oecd-2025-talis-2024-executive-summary` (metadata-only) | Nothing to compare against. |
| 126 | US salary satisfaction 36% (RAND 2024) | RAND 2024 | NOT FOUND | `countries-west/rand-2026-state-of-american-teacher` (metadata-only); `teacher-workload/rand-2021-state-american-teacher-data-note` (metadata-only) | No figure in any RAND folder. |
| 126 | Korea salary satisfaction 29% | OECD TALIS 2024 | NOT FOUND | `official-statistics/segye-2025-kedi-talis2024-korea/001-10-1.md` | The Korean article does not report salary satisfaction. |
| 132 | Self-Determination Theory, Deci and Ryan 2000, as the basis of the "minimum energy, maximum feedback" claim | Deci and Ryan 2000 | PARTLY | `framing/deci-2000-what-and-why-of-goal-pursuits/001-abstract.md` | The source is SDT. Neither SDT nor the abstract supports "brain evolved to minimise effort". That is the author's inference. |
| 134 | Hyperbolic temporal discounting (Shadmehr 2010/2012; Sutlief 2025) | Shadmehr et al. | PARTLY | `framing/shadmehr-2010-temporal-discounting-motor-control/001-abstract.md` | The abstract confirms hyperbolic discounting of reward and that children discount more steeply. The paper is on saccades, not homework. Sutlief 2025 and Shadmehr 2012 have no library folder. |
| 136-138 | V = A/(1+k tau) | none | SCENARIO | author's model | The standard hyperbolic form. |
| 140 | k is markedly higher in adolescents because the prefrontal cortex is immature; homework feedback delay 24 h or longer, phone feedback near zero | none | NOT FOUND | none (Shadmehr abstract mentions children only) | The adolescent and prefrontal claims and the feedback delay values are uncited. |
| 142-146 | U = P·A/(1+k tau) − E | none | SCENARIO | author's model | |
| 148 | Student infers the teacher cannot check; anonymity is neuroeconomically efficient | none | SCENARIO | author's model | An inference, not an empirical finding. |
| 152 | Teen ChatGPT use for schoolwork was 13% in 2023 and 26% in 2024 | Pew 2025 | CONFIRMED | `ai-homework/pew-2025-teens-chatgpt-schoolwork/001-short-reads.md` line 43 | Ages 13-17. Pew reports the 26% as the current figure at the time of the 2025 short read. The source does not label it "2024". |
| 152 | 54% of teens use AI chatbots for school (fall 2025) | Pew 2026 | PARTLY | `ai-homework/pew-2026-teens-ai-schoolwork/001-how-teens.md` lines 147-151 | The source says 54% have ever used chatbots for schoolwork help. Survey dates are 25 Sep to 9 Oct 2025. "Jumped" compares an "ever used ChatGPT" figure with an "ever used any chatbot" figure, which are different measures. |
| 152 | 10% do all or most schoolwork with AI | Pew 2026 | CONFIRMED | same file lines 226-232 | "All or most", 1 in 10. |
| 152 | 59% (76% of AI users) say AI cheating happens "at least sometimes" | Pew 2026 | PARTLY | same file lines 352-378 | 59% is "extremely, very or somewhat often" (34+25). "Rarely/never" is 14%. 76% applies to those who have ever used chatbots for schoolwork. "At least sometimes" is a loose paraphrase. |
| 153 | RAND 2026: AI use for homework rose 48% to 62% (May-Dec 2025) | RAND 2026 | NOT FOUND | `ai-homework/rand-2026-student-ai-homework` (metadata-only) | |
| 153 | College Board May 2025: 69% of high schoolers use ChatGPT for assignments | College Board | NOT FOUND | no folder; no 69% in `ai-homework/` | |
| 154 | Bosch Stiftung 2026: "ChatGPT generation" teacher worry about cognitive loss | Robert Bosch Stiftung | NOT FOUND | `countries-west/bosch-2025-deutsches-schulbarometer-lehrkraefte` | The 2025 barometer covers AI tool use, with 62% of teachers feeling insecure about AI tools (`002-zentrale-ergebnisse.md` lines 16-17). No "ChatGPT Generation" phrase or finding found. |
| 155 | Galloway et al. 2013: 3.11 h/night, SD 1.46 | Galloway 2013 | PARTLY | `homework-learning/galloway-2013-stress/001-abstract.md` | The abstract confirms "more than 3 hr" and n = 4,317 in 10 high-performing schools. 3.11 and SD 1.46 are not in the library. |
| 155 | 56% primary stress source, 72% frequent stress, 82% physical symptoms, 6% "very useful" | Galloway 2013 | NOT FOUND | same abstract | The abstract confirms only direction (more homework, more stress and health problems). |
| 155 | r = 0.14 (hours vs GPA); abs r = 0.22-0.41 (well-being) | Galloway 2013 | NOT FOUND | same abstract | |
| 161 | Parents mostly believe the child has high innate potential; blame outside factors (self-serving attribution) | none | NOT FOUND | none | An uncited generalisation. |
| 162-163 | Curriculum obsolescence; parent becomes "homework police"; polarisation | none | SCENARIO | author's model | |
| 167 | Pressman et al. 2015, N = 1,173 parents | Pressman 2015 | PARTLY | `parents-family/pressman-2015-family-stress/001-abstract.md` | Direction confirmed: family stress rises with homework load and falls with parents' perceived capacity. N = 1,173 is not in the abstract. |
| 167 | Controlling parental involvement lowers the child's grades and self-confidence | Pressman 2015 | NOT FOUND | same abstract | The abstract does not mention grades, self-confidence or controlling involvement. |
| 168 | PMC11491404 (2024): home chaos predicts homework anxiety, 95% CI [0.200, 0.387] | PMC11491404 | NOT FOUND | no folder; "0.200" and "0.387" not in the library | |
| 169, 199, 240 | China: r = 0.886 (p < 0.01) between parental involvement and parental education anxiety (Tandfonline 2024) | Tandfonline 2024 | NOT FOUND | `countries-east/cn-2024-double-reduction-parent-homework-attitudes` has no 0.886 | The library has no passage with 0.886. Related folders: `cn-2023-double-reduction-parent-anxiety-qualitative` (qualitative) and `framing/zhang-2024-double-reduction-parents-perceptions`. The 0.886 value should be checked against the original paper. |
| 170 | Singapore tuition spend SGD 1.8 bn (SingStat 2025) | SingStat | NOT FOUND | none | `countries-east/sg-2021-middle-class-intensive-parenting` is qualitative and has no SingStat figure. |
| 170 | Punjab: parents' guilt and home pressure over tutoring costs (Gomal 2023) | Gomal Univ. J. | PARTLY | `framing/kamran-2023-private-tutoring-punjab/001-abstract.md` | The abstract supports parental financial burden from tutoring in Punjab, 50 parents. It does not mention "guilt" or "home pressure". The journal and the Gomal attribution are unverified. |
| 170 | Germany: 23% of parents seeking support got no school reply | Bosch 2026 | NOT FOUND | `countries-west/bosch-2025-deutsches-schulbarometer-lehrkraefte/011-...md` | The source is a teacher survey and has no parent figure. The 23% in `002-zentrale-ergebnisse.md` line 213 is "Bildungspolitik und Bürokratie" as a teacher challenge. |
| 176 | Campbell's Law (Campbell 1979; Nichols and Berliner 2007) | Campbell 1979 | PARTLY | `school-ministry/campbell-1979-planned-change/001-abstract.md` | The abstract is about impact-evaluation methodology and does not state the corruption principle. Nichols and Berliner 2007 is not in the library. |
| 178 | UK DfE 2024: heads and senior leaders average 58.2 h/week | DfE 2024 | PARTLY | `teacher-workload/dfe-2024-working-lives-teachers-leaders-wave2-main/004-definitions.md` lines 145-147 | 58.2 h is full-time leaders. All leaders average 57.4 h. |
| 178 | 62% say too much time responding to central government policy changes | DfE 2024 | CONFIRMED | same file lines 189-190 | The figure is for senior leaders and is 62% in 2023, down from 67%. |
| 178 | 56% of class teachers record and analyse performance data too much | DfE 2024 | CONFIRMED | same file lines 183 | Classroom teachers and middle leaders, 2023. |
| 179 | Cornelsen 2026: 94% of heads overwhelmed, 87% no time for development, 82% drowned in ministry paperwork | Cornelsen 2026 | NOT FOUND | none | No Cornelsen folder. |
| 183 | PISA/TIMSS rankings as an FDI showcase | none | NOT FOUND | none | Uncited. The library has PISA governance papers, for example `school-ministry/adamson-2017-pisa-policymaking-political-pantomime`, but they do not state FDI. |
| 185 | TALIS 2024: leaving intent 35% lower if teachers feel policymakers value their views; 25% if salary-satisfied; about 40% if conditions-satisfied | OECD 2025 | NOT FOUND | OECD folders are metadata-only | Unverifiable. |
| 191 | 21 countries on five continents, over 3.5 bn population | none | SCENARIO | author count | I counted 21 in Clusters A-D (8+5+6+2). The 3.5 bn is not sourced. |
| 193-195 | Cluster A exam names (Gaokao, Suneung, JEE/NEET, PSLE, Thanaweya Amma, Konkoor) | none | NOT FOUND | none | Uncited. |
| 197 | India: NCERT 2022, 81% of students say exams are the main anxiety | NCERT 2022 | NOT FOUND | none | |
| 197 | India: 2,248 student suicides in 2022; 7.6% of suicides; Kota 29 in 2023 | NCRB ADSI; PMC11268324 | NOT FOUND | none | No NCRB or PMC11268324 folder. |
| 198 | Singapore: TALIS 47.3 h/week, 3rd; MOE data 53 h | OECD TALIS; MOE | NOT FOUND | none | No Singapore passage. |
| 198 | Singapore: under one-third of time on instruction; 75% use AI; November 2025 parliament | MOE 2025 | NOT FOUND | none | |
| 198 | Singapore tuition spend 680 m to 1.8 bn SGD; top 20% spend 4.5 times the bottom 20% | SingStat | NOT FOUND | none | |
| 199 | China: Double Reduction in force July 2021, kept Zhongkao/Gaokao | none | PARTLY | `countries-east/state-council-2021-double-reduction`; `countries-east/mee-2021-double-reduction` | The policy exists in the library. I did not find the July 2021 date, and the Zhongkao/Gaokao claim is an analytic inference. |
| 199 | Shanghai TALIS 46.9 h/week | OECD TALIS | NOT FOUND | none | Caution: 46.9 h is the England all-teacher figure in `official-statistics/dfe-2026-wltl-wave4-research/004-...md`. It is also used for Alberta at lines 210 and 246. The value may have been copied between rows. |
| 199 | China Youth Daily: 27.3% of parents say anxiety did not fall | China Youth Daily | NOT FOUND | none | |
| 200 | Korea: top stressor is parent complaints, 56.9% | OECD TALIS 2024 | CONFIRMED | `official-statistics/segye-2025-kedi-talis2024-korea/001-10-1.md` line 29 | |
| 200 | Korea: admin load 50%, discipline 49% | OECD TALIS 2024 | CONTRADICTED | same file line 29 | Excess admin work is 46.9% and classroom order is 48.8%. Admin is 46.9%, not 50%. The same file puts Portugal (60.6%) above Korea on parent complaints, so Korea is second on that item, not first. |
| 200 | Korea: valued by society 35%, down 32 points since 2018 | OECD 2025 | CONFIRMED | same file line 44 | 35.2%, "32%p" drop. |
| 200 | Korea: salary satisfaction 29%, down 20 points | OECD 2025 | NOT FOUND | same file | |
| 200 | About 100 public teacher suicides Jan 2018-Jun 2023; Seoi teacher aged 26; 1,702 abuse complaints in 2022; survey n = 11,359, 78% saw no improvement (CNA 2024) | CNA 2024 | PARTLY | `countries-east/koreatimes-2026-protection-paradox/001-korea-s-child-protection-paradox-safeguarding-ch.md` line 20 | Only the 2023 Seoi Elementary suicide is in the library. The numbers 100, 26, 1,702, 11,359 and 78% are not found. CNA is not in the library. Sensitive topic: keep it sober, and give no method. |
| 201 | Japan: 55.1 h, highest among participating systems | MHLW 2024; OECD 2025 | CONFIRMED | `official-statistics/nier-2025-talis2024-teachers-point/001-1.md` lines 16-17, 23 | Lower secondary, full-time. "Longest among participating countries" matches. The source is NIER/MEXT, not OECD or MHLW directly. `official-statistics/rakocevic-2025-cnesco-metier-enseignant` (Japan 55 h) agrees. |
| 201 | Japan: 5.2 h admin | OECD 2025 | CONFIRMED | `nier-2025-.../001-1.md` lines 27-28 | "5.2h (6.1h in 2018)", 事務業務. |
| 201 | Japan: 63% stress from admin; 27% high stress; 14% mental health harmed "a lot" (Nippon.com 2026) | Nippon.com 2026 | NOT FOUND | none | No stress items in the NIER file. The 14.2% and 63.4% in that file are unrelated (professional learning). `countries-east/jp-2023-working-time-survey-news` says 14.2% of lower-secondary staff exceed 80 h overtime. |
| 202 | Egypt: 80% of classes 40+ students; 250,000-classroom shortage | Journal of Educational Review 2025 | NOT FOUND | none | No Egypt source. |
| 202 | Egypt: Thanaweya Amma 62%, pre-grade-9 73% take private tutoring (ELMPS 2021) | ELMPS 2021 | NOT FOUND | none | |
| 202 | Egypt: tutoring market USD 0.78 bn (2024) to 1.75 bn (2033) | Fast Company ME 2026 | NOT FOUND | none | |
| 202 | rho_effective above 137% in Egypt | none | SCENARIO | author's model | Fits row 124 of the model table. |
| 203 | Iran: 5% of suicides tied to exam failure; 16.5 m students, 43% with depression; NAMAD; USD 60-90 therapy | Nazarzadeh et al.; PMC11268324 | NOT FOUND | none | No Iran source. |
| 204 | Pakistan: 26 m out-of-school children (ASER 2024); tutoring 6% poorest quartile, 11-14% upper quartiles | ASER 2024 | NOT FOUND | none | |
| 204 | Pakistan Punjab: low-paid public teachers turn to tutoring; families' financial pressure raises home pressure | Gomal 2023 | PARTLY | `framing/kamran-2023-private-tutoring-punjab/001-abstract.md` | Same as line 170. It supports "public system inadequacies" and parental financial burden. It does not state teacher moonlighting. |
| 210 | Alberta: 42% "a lot of stress", 1st of 50+ systems; 2018 27%; OECD average 19% | OECD 2025 | NOT FOUND | none | No Canada source. |
| 210 | Alberta: 46.9 h/week, joint 4th with Shanghai | OECD 2025 | NOT FOUND | none | See the line 199 caution on 46.9. |
| 211 | Australia: 34% high job stress, 2nd in the world | TALIS 2024 | NOT FOUND | `official-statistics/acer-2025-talis2024-australia/001-...md` holds metadata only | |
| 211 | Australia: median 50 h/week, 75% above 45 h, 9 h planning, 6 h admin; 92% of leavers cite workload, 63% admin, 42% student/parent management | AITSL/ATWD | NOT FOUND | none | `official-statistics/rakocevic-2025-cnesco-metier-enseignant/001-...md` line 203 gives TALIS 2024 Australia 46 h for lower-secondary full-time. This differs from 50 h but the measures differ. |
| 212 | US: K-12 teachers 53 h vs 44 h for comparable workers; pay USD 70,000 vs 88,000; 36% adequate pay | RAND 2024, 2025 | NOT FOUND | RAND folders metadata-only | `rakocevic-2025-.../001-...md` line 203 gives the US at 45 h (TALIS 2024). That is a different measure from RAND's 53 h. |
| 212 | US: TALIS 30% high stress; 43% discipline stress | TALIS 2024 | NOT FOUND | none | |
| 212 | US: AI homework share 54%-69% | Pew 2026; RAND 2026 | PARTLY | see line 152 | 54% is Pew (an "ever used" figure). 69% is College Board, not RAND, and has no library source. |
| 213 | England: full-time teachers 52.4 h (2023) | UK DfE 2024 | CONFIRMED | `teacher-workload/dfe-2024-working-lives-teachers-leaders-wave2-main/004-definitions.md` lines 160-161 | |
| 213 | England: 49.3 h (secondary, 2025) | UK DfE 2025 | PARTLY | `official-statistics/dfe-2026-wltl-wave4-research/004-...md` line 211 | 49.3 is secondary in 2025 (all teachers) per the wave 4 report. The "full-time" qualifier is not stated at that line. |
| 213 | England: 54% call workload "unacceptable" and "out of control" | UK DfE | NOT FOUND | DfE wave 2-4 folders | The library says only 17% of teachers and leaders agree with "I have an acceptable workload" (wave 2, line 174). No 54% joint item found. |
| 213 | England: 75% admin; 56% data recording; 46% marking (38% in 2025) | UK DfE 2024, 2025 | CONFIRMED | wave 2 `004-definitions.md` lines 180-183; wave 3 `005-...md` line 170 (46% in 2023); wave 4 `005-...md` line 218 (38% in 2025) | The 46% is the 2023 value; the wave 3 value for 2024 is 43%. The text should state the years. |
| 214 | Germany: 33% feel exhausted several times a week; 10% daily | Bosch 2024-2026 | CONFIRMED | `countries-west/bosch-2025-deutsches-schulbarometer-lehrkraefte/002-zentrale-ergebnisse.md` lines 99-101 | "Fast ein Drittel ... mehrmals in der Woche; 10% täglich". 33% is rounded from "almost a third". |
| 214 | Germany: more than 25% consider leaving | Bosch | NOT FOUND | same folder | |
| 214 | Germany: 45+ h upper-secondary teachers, 46% mental non-recovery, 32% emotional exhaustion | Böhm et al. 2024 | NOT FOUND | none | No Böhm source. |
| 214 | Germany: student behaviour as main problem rose 35% to 46% in two years | Cornelsen 2026 / Bosch | PARTLY | `bosch-2025-.../002-zentrale-ergebnisse.md` lines 201-203 | The barometer gives "Verhalten der Schüler:innen" 42% (2025) vs 35% (2024). The 46% is not found as a challenge item. A 46% appears under behavioural "Auffälligkeiten" (`003-...md` line 23), which is a different item. The figures cover one year, not two. |
| 214 | Germany: 94% and 82% of heads (Cornelsen) | Cornelsen 2026 | NOT FOUND | none | |
| 220 | Russia: 6 classes, 22-23 students; load 20-67% above statutory; 75% burnout symptoms; 38% acute burnout; EGE/OGE panic and tutoring fraud | none; matrix cites Russian burnout studies 2016/2022, Meduza 2026 | NOT FOUND | none | No Russia source in the library. |
| 221 | France: 1956 decree and circular banning written homework in primary school | Circulaire 1956 | NOT FOUND | none (1956 appears in the library only in unrelated files) | `countries-west/an-devoirs-ecrits-question` may bear on this. I found no 1956 text in it. |
| 221 | France: DEPP/FCPE 2025 show written homework persists | DEPP/FCPE | NOT FOUND | `official-statistics/ceesay-2025-depp-ni-25-55-talis-pratiques` (abstract only) | The abstract does not mention homework. FCPE is not in the library. |
| 221 | France: TALIS 5.3 h marking (OECD average 4.6); 18% high stress | OECD 2025 | NOT FOUND | none | `rakocevic-2025-cnesco-metier-enseignant` has 38.7 h/week total for France, no marking hours. |
| 222 | Spain 880 h/yr vs OECD 773; Italy 744-770 h | OECD | NOT FOUND | `official-statistics/rakocevic-2025-.../001-...md` page 4 has a chart without values | |
| 222 | Italy and Spain: over 50% of teachers cite support-staff shortage (OECD avg 31%); Spanish strikes | OECD; Education International 2025 | NOT FOUND | none | |
| 223 | Norway: 53% admin stress, 52% marking stress (OECD avg 40%), 51% pupil well-being responsibility | OECD 2025 | NOT FOUND | `official-statistics/kd-2025-talis-norge-pressmelding` (metadata-only) | |
| 223 | Norway: valued by society 18%, down 16 points; under-30s 27% plan to leave (+18) | OECD 2025 | NOT FOUND | same | |
| 223 | Bæck 2010, 2017: homework rewards middle-class cultural capital in Norway | Bæck | PARTLY | `framing/baeck-2010-parental-involvement-practices/001-abstract.md`; `framing/baeck-2017-it-is-the-air-that-we-breathe/001-abstract.md` | The 2010 abstract: parents with more formal education are more active. The 2017 abstract: academic socialisation and inequality. Neither mentions homework. "Cultural capital" is not in either abstract. |
| 224 | Switzerland: LCH survey of 39,600 educators; 8.6-16% unpaid overtime (Education International 2019) | Education International 2019 | NOT FOUND | `countries-west/lch-2019-arbeitszeiterhebung/007-...md` | The LCH 2019 study exists, with overtime of about 5.3 h in one group (line 59). N = 39,600 and 8.6-16% are not found. Education International 2019 is not in the library. |
| 224 | Swiss Medical Weekly 2022: burnout in education 22% (95% CI 21-23%) | Swiss Med. Wkly. 2022 | CONTRADICTED | `framing/al-gobari-2022-burnout-switzerland-prevalence/001-doi.md` line 46 | The abstract gives overall burnout in the Swiss working population as 18% (95% CI 12-25%), clinical burnout 4%, and emotional exhaustion 18% (15-22%). It reports no education-sector stratum. 22% (21-23%) is not found. |
| 224 | SKBF 2026: family tension from homework rises with age | SKBF-CSRE 2026 | NOT FOUND | none | `countries-west/lch-2023-faktenblatt-hausaufgaben` exists but is not SKBF. |
| 224 | "Highest teacher pay and federal autonomy" | none | NOT FOUND | none | Uncited. |
| 230 | Brazil: 21% of lesson time on discipline; over 50% report disruptive noise; +5 h since 2018; valued by society 14% | OECD 2025 | NOT FOUND | none | No Brazil TALIS source. |
| 230 | 0.21 x 40 min = 8.4 min lost | none | SCENARIO | author's model arithmetic | 0.21 x 40 = 8.4. The arithmetic is correct. |
| 231 | Argentina: "Profesor Taxi", about 9 h per school (12 modules), multi-school work (Pritchett 2019) | Pritchett 2019 | NOT FOUND | none | `homework-learning/homework-latin-america-2019` has Argentina homework minutes only. It has no teacher employment data. |
| 231 | Fragmented contracts multiply the student pool N and make homework monitoring impossible | none | SCENARIO | author's inference | |
| 237 | OECD average row: 41.0 h, 43% teaching, 9% marking, 52% admin, 45% pressure, 42% parents, 40% marking, 39% salary, 22% value, under-30s 20% | OECD TALIS 2024; PISA 2022 | PARTLY | `official-statistics/nier-2025-talis2024-teachers-point/001-1.md` line 23-24 | 41.0 h and 40.4 h appear in the Japanese chart: the OECD lower-secondary average is 41.0 h (the 40.4 h is the primary level). The other items are not found. The 22% "valued by society" can be compared with the 21.7% OECD average in `segye-...001-10-1.md` line 44. |
| 238-258 | Matrix rows reuse the figures checked above | as in the rows above | see rows 193-231 | see above | The verdicts follow the claim rows. In addition: Canada's "+15 points" (42-27) and Norway's "+18" are arithmetic of unverified inputs. The Korea matrix cell "50% admin" is CONTRADICTED (46.9%). The Swiss cell "22%" is CONTRADICTED. The matrix cites "Liu and Feng (2026)", "Preprints.org (2025)" and "UNESCO (2026)", which are not in the library under those names (`framing/liu-2026-double-reduction-microblog-discourse` exists, but I did not confirm a match). |

## Cross-row issues (for the author)

1. 46.9 h/week is assigned to Shanghai (line 199), Alberta (lines 210, 246) and, by coincidence, equals the England all-teacher mean in DfE wave 4 (2025). Check the source row for each.
2. Korea 56.9% is the top stressor in Korea, but Portugal (60.6%) is higher. "The world's top" would be wrong.
3. Pew's 54% (ever used a chatbot for schoolwork) and 26% (ever used ChatGPT for schoolwork) are different measures. The draft presents them as a time trend.
4. The England "54% unacceptable and out of control" figure has no source in the DfE folders. The published item in the library is 17% agreeing "I have an acceptable workload".
5. Country-level TALIS figures (Singapore, Alberta, Australia, Brazil, Norway, France, Spain, Italy, US) cannot be checked until the TALIS country tables or a full-text OECD report are added to the library.
