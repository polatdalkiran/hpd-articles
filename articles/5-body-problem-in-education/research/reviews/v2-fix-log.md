## Part 1

File edited: `research/reviews/v2-fixed.md` (language kept Turkish; headings and tables kept). Claims found by text, not line number.

### Title, header, ruling
- Title, subtitle, abstract (TR and EN), section 3 heading, 3.6 heading, Table 2 title: "21 Ülkede" -> "Seçilmiş Ülkelerde" / "selected countries". Other "21 ülke" claims (section 3 opening, 3.6 sources note, "Tek-Cisim" paragraph, conclusion) changed to "seçilmiş ülkeler". The country list in sections 3 to 5 was not checked here (Part 2); the 3.5 billion population figure was removed.
- ORCID replaced with `[ORCID: yükleme öncesi eklenecek]`; the old comment removed. Zenodo DOI placeholder left (not requested).
- `data_availability`: "UNESCO 2026" removed from the source list.
- Epigraph: attribution to the TALIS 2024 acknowledgements removed; marked as author's dedication, not verified.

### Abstract and section 1
- Abstract: PISA N = 613,744 and UNESCO (2026) removed; "natural experiments" and "göstermektedir" (displacement) replaced with a model hypothesis; "Singapur %75 YZ" removed (NOT FOUND); w_k shift stated as assumption.
- $N$-body analogy marked as the author's analogy; displacement narrative marked "yazarın senaryosu".
- 1.1 intro: "doğrudan doğrulanmaktadır" -> descriptive, not confirmatory.
- TALIS: all percentages (43, 14, 9, 6; 52-31; 35, 25, 40) and "~280,000" removed as unverified (metadata-only); 55 systems kept (CONFIRMED). "Doğrudan beş cisim modelinin... doğrulayan" removed.
- PISA/ML study: N, 81 countries, causal "düşürdüğünü" replaced by association wording; PISA 30/60/47/30 % removed as unverified.
- UNESCO: 50 million removed; 44 million from the 2024 report in the library stated, cited UNESCO, 2024; "alarm"/causal framing removed.
- Wicked problems: "her çözüm yeni sorun doğurur" removed. Forrester/Meadows: "göstermiştir" and "Bölüm 5'te ampirik olarak belgelendiği" removed.
- Competing interest: "tamamen arındırılmış" -> author's declaration.

### Section 2
- JD-R/Maslach: causal "sonucudur" -> association wording, not measured here.
- Model arithmetic labelled as author's; 20 % threshold stated as author's assumption (OECD/pedagogy basis removed).
- "Tablo 1 ... kanıtlamaktadır" -> assumption-dependent result; row-to-country matching stated as assumption.
- TALIS pay satisfaction 39/36/29 % removed; Maslach mechanism marked as author's hypothesis.
- SDT/Expectancy-Value/hyperbolic discounting: reduced to what Deci and Ryan (2000) and Shadmehr et al. (2010) support; "ketler", adolescent k, tau >= 24 h marked as unsupported or assumption.
- AI cost "neredeyse sıfır" removed.
- Pew: 13 %/26 % (2025) and 54 % (2026) separated as different items; 10 % kept; 59 %/76 % rewritten as perception.
- RAND 48/62 %, College Board 69 %, Bosch 2026 removed as unverified. Galloway: rewritten with n = 4,317, 10 schools, association only; 3.11 h, SD, 56/72/82/6 %, r values removed; "kanıtlanmıştır" removed.
- Parents: supervision motive, attribution bias, self-efficacy, "önemli bir bölümü" marked unsupported. Pressman: association only, N = 1,173 and "kanıtlamıştır" removed. PMC11491404, Tandfonline r = 0.886, SingStat, Gomal, Bosch 23 % removed as unverified; "teyit etmektedir" removed.
- Campbell/Goodhart: proposition marked unverified. UK DfE: 57.4 h (58.2 h full-time) and 62 % senior leaders (England, 2023); Germany Cornelsen percentages removed; school competition and ministry "FDI vitrini" claims marked unsupported.
- Game theory: "kanıtlayan" removed; Avenhaus reference limited to game type; CLD "yönlü nedensellik" -> author's causal assumptions; loops marked hypotheses; D1 and D2 marked as hypotheses.
- Regime 1: "kesin baskın yanıt" -> "en iyi yanıt". Regime 2: condition $e-V<F$ added.
- "ispatlamaktadır" replaced; bureaucracy-to-$c_T$ link and the tau-to-$c_T$ feedback marked as assumptions not derived; $F_{veli}$/$p_{veli}$ noted as undefined.
- Conclusion (section 5 area): "kanıtlamaktadır" for the (Y,K) equilibrium changed to model result.

### Not done
- Table 1 row labels (country names) kept as is; the text now states they are assumptions.
- Sections after 2.5 (Part 2 and later) were not otherwise validated or edited.

## Parts 2 and 3 (applied to research/reviews/v2-fixed.md)

Pre-edit copy: `C:/__TEMP/__USR/claude/d9bfb04a3bfbf9c4/7e6fcc7e-129c-4429-a094-50ec6b71dbfb/scratchpad/v2-fixed.before-part23.md` (scratchpad, may be cleared).

- Section 3.2 Singapore: unverified 75 % AI-use figure and 2025 parliamentary claim removed.
- Section 3.2 China: Tandfonline r = 0.886 and 27.3 % parent figure replaced with "correlational, coefficient not verified".
- Section 3.4 Norway/Switzerland: numeric claims removed; both countries framed as author's counter-example hypothesis.
- Country matrix: Norway and Switzerland rows stripped of unverified figures; Singapore %75 and China r removed; Argentina UNESCO (2026) citation removed.
- Reference list: UNESCO (2026) entry removed (report not in library).
- Sina Weibo paragraph: "doğrulamaktadır" -> "rapor etmektedir".
- Section 3.6 "Tek-Cisim" block: "teoremini dört doğal deneyle doğrulamaktadır" -> model hypothesis; items 1-4 marked as author's interpretation; unverified figures flagged.
- `verify.py style` on the file: 0 tics.

### Still not verified (Part 2 scope, not checked here)
- Australia, UK, Russia, France, Italy/Spain, Brazil, Argentina, Germany, Korea, Japan, Egypt, Iran and Pakistan figures in section 3 and the matrix were NOT checked against library sources. Several (e.g., Australia 34 %, UK 75 %, Russia 75 %, Pakistan 26 M, SingStat 1.8 bn SGD) still need a fact-check pass.
- Remaining "%75" figures: Australia (matrix row), UK, Russia.
- Declarations and interaction-matrix section were not re-read in this pass.
- Library copy (`resources/library/.polat-dalkiran/`) not updated: write guard in place.
