# Validation 3: v2 draft (Polat-Dalkıran), lines 403 to 550

File checked (read-only, not edited): `resources/library/.polat-dalkiran/egitimde_5_cisim_problemi_akademik_makale-v2.md`. The file is Turkish and stays Turkish; every replacement below is Turkish.
Scope: section 5 (interaction matrix, single-body tests), section 6 (limitations), section 7 (conclusion), section 8 (declarations), section 9 (references).

Method. The draft uses author-year citations, not `[@id]` keys. Each citation was matched to a library folder through `resources/INDEX.md`, `research/sources/*.json` and `library.py find`. Figures were searched in all `.md` parts (and `original.*` where present) in several number formats (`0.886`, `.886`, `47.3`, `1.8 billion`, `%`, `per cent`). Prior result `v1-validation-3.md` was reused for items that did not change. The author's own files in `.polat-dalkiran/` were excluded as evidence, because they are the file under test (the string `0.886` occurs only there).
Verdicts: CONFIRMED, PARTLY, NOT FOUND, CONTRADICTED, SCENARIO, MISLEADING. Abstract-only sources support only their abstract; metadata-only sources cannot be cited.

## A. Claims (sections 5 to 8)

| Line | Claim (short) | Citation | Verdict | Evidence location | Proposed Turkish replacement |
|---|---|---|---|---|---|
| 405, 407 | Directed tension vectors $F_{i \to j}$ and "geri tepme" mechanisms summarised in Table 4 | none | SCENARIO | author's model | "Tablo 4, yazarın kavramsal modelinin yönlü etkileşim varsayımlarını özetler; bu varsayımlar ölçülmüş etkiler değildir." |
| 411 | Pedagogical depth abandoned for evidence bureaucracy (Campbell's Law); Germany 82%, UK 62% | Campbell (1979); Cornelsen | PARTLY | `school-ministry/campbell-1979-planned-change/001-abstract.md` (abstract-only); no Cornelsen item in library | "Campbell (1979), nicel sosyal göstergelere ne kadar çok önem verilirse bozulmaya o kadar açık hale geldiğini ileri sürer; Almanya ve Birleşik Krallık için verilen yüzdeler kütüphanedeki kaynaklarda bulunamamıştır ve doğrulanana kadar çıkarılmalıdır." |
| 412 | Ministry calls for "veli-öğretmen işbirliği" turn tired, low-efficacy parents into controlling supervisors | none | NOT FOUND | no source text | "Bakanlık çağrılarının velileri kontrolcü denetçiye dönüştürdüğü kanıtlanmış değildir; bu, modelin varsayımıdır." |
| 413 | $\rho_{\text{efektif}} \in [26.3\%, 137.9\%]$; private-life collapse; JD-R exhaustion | none | SCENARIO | model arithmetic (no source or parameters in this section); Bakker & Demerouti (2007) not in library | "$\rho_{\text{efektif}}$ aralığı yazarın varsayımsal parametrelerinden türetilmiş model çıktısıdır; ampirik bir ölçüm değildir." |
| 414 | Burnout leads to superficial control, hyperbolic discounting, and AI offloading "54–69% US" | Pew 2025, 2026 (implied) | MISLEADING | `ai-homework/pew-2026-teens-ai-schoolwork/001-how-teens.md` (54% of US teens used chatbots for schoolwork help); 69% not located | "Pew (2026) araştırmasında ABD'li ergenlerin %54'ü okul çalışmalarında yardım için sohbet robotu kullandığını bildirmiştir; bu oran öğretmen tükenmişliğinden kaynaklanan bir ödev tasfiyesini göstermez ve %69 değeri kaynakta bulunamamıştır." |
| 415 | Homework/exam anxiety [0.200, 0.387]; India 81%, Iran 43% depression | PMC11491404 and others | NOT FOUND | no matching passage; PMC11491404 not in library or manifests | "Ev ödevi kaygısı aralığı ile Hindistan ve İran depresyon yüzdeleri kütüphanedeki kaynaklarda bulunamamıştır; bu rakamlar doğrulanana kadar metinden çıkarılmalıdır." |
| 416 | Korea 57% stress, OECD 42% (parent blame, status erosion) | OECD TALIS 2024; CNA | PARTLY | `official-statistics/segye-2025-kedi-talis2024-korea/001-10-1.md` line 29: parent complaint 56.9% (Korean lower-secondary teachers) is the top stress source. 42.7% there is Korea's figure for demands from external administrative bodies, not an OECD average for parents | "KEDI'nin TALIS 2024 sonuçlarına göre Güney Koreli ortaokul öğretmenlerinin %56,9'u veli şikâyetlerine yanıt vermeyi stresin başlıca kaynağı olarak göstermiştir (Segye, 2025); %42 değeri OECD ortalaması değildir, bu kalemin OECD ortalaması kaynakta verilmemiştir." |
| 416 | "Statü erozyonu ve savunmacı çekilme" | CNA | NOT FOUND | CNA item not in library; Korea Times (`koreatimes-2026-protection-paradox`) reports 1,870 abuse reports, 90.4% of 993 concluded cases without charges | "Eğitim Bakanlığı verilerine göre Eylül 2023 ile Şubat 2026 arasında öğretmenler hakkında 1.870 çocuk istismarı ihbarı yapılmıştır ve sonuçlanan 993 dosyanın %90,4'ü suçlama olmadan kapanmıştır (Korea Times, 2026); bunun savunmacı çekilmeye yol açtığı gösterilmemiştir." |
| 417 | Digital distraction 30%; Brazil 21% of lesson time on discipline | OECD (PISA/TALIS) | NOT FOUND | PISA 2022 Vol. II and TALIS "demands" items are metadata-only; no text states 30% or 21% | "Dijital dikkat dağınıklığı (%30) ve Brezilya'da ders süresinin %21'inin disipline gitmesi kütüphanedeki kaynaklarda bulunamamıştır." |
| 419 | 21-country data set "doğrulamaktadır" Meadows' theorem with four "doğal deney" | Meadows (1999) | MISLEADING | Meadows not in library; the data are cross-sectional secondary statistics, no natural experiment | "Dört örnek, Meadows'un (1999) politika direnci fikriyle uyumlu olabilecek betimsel vakalardır; doğal deney değildir ve teoremi sınamaz." |
| 420 | Raising only B3's pay (Switzerland): 22% burnout, 8.6–16% unpaid overtime | LCH; Swiss Med. Wkly. | CONTRADICTED | `framing/al-gobari-2022-burnout-switzerland-prevalence/001-doi.md`: 18% overall burnout (95% CI 12–25) and 4% clinical burnout, for Swiss workers generally, not teachers; no 22% or 8.6–16% found in `lch-2019-arbeitszeiterhebung`; no pay-only intervention is described | "Al-Gobari ve ark. (2022), İsviçre'de çalışanlar arasında genel tükenmişlik yaygınlığını %18 (%95 GA 12–25) olarak tahmin etmiştir; bu öğretmenlere özgü değildir ve ücret artışının sonucunu ölçmez. %22 ve %8,6–16 değerleri kaynaklarda bulunamamıştır." |
| 421 | Singapore: AI tools only for B3; 75% teachers use AI, 47.3–53 h, tuition S$1.8 bn | MOE; SingStat | NOT FOUND | MOE reply and SingStat HES are not in library or manifests; searches for `47.3`, `1.8 billion`, `75%` returned nothing | "Singapur'daki öğretmenlerin YZ kullanım oranı, çalışma süresi ve özel ders harcaması için kütüphanede kaynak yoktur; ifade doğrulanmadan kullanılamaz." |
| 422 | Banning only homework (France 1956, China 2021) pushes pressure underground and to B4 anxiety, r = 0.886 | MEN 1956; Cogent Educ. | CONTRADICTED | France: `countries-west/an-devoirs-ecrits-question/001-assemblee-nationale.md` says the ban on written exercises is recalled since 1956 and largely respected, while other home work continues. China: `framing/zhang-2024-double-reduction-parents-perceptions/001-abstract.md` (abstract-only, n = 296 parents) reports that higher anxiety correlated with stronger perception of the policy and that active involvement mediated a reduction of anxiety; r = 0.886 is not stated | "Fransa'da 1956'dan beri yazılı ev ödevi yasağı hatırlatılmakta ve okullarda büyük ölçüde uyulmaktadır, ancak ev çalışması başka biçimlerde sürmektedir (Millî Eğitim Bakanlığı yanıtı, 2013). Zhang ve ark. (2024) 296 veliyi anketlemiş ve veli katılımının eğitim kaygısındaki azalmaya aracılık ettiğini bildirmiştir; r = 0,886 değeri kaynakta bulunamamıştır ve baskının yer altına kaydığı gösterilmemiştir." |
| 423 | Delegating B3's load to B4 backfired and turned anxious parents against B3 (Korea case) | none | PARTLY | Korea Times item documents parent abuse allegations against teachers; it does not say they stem from delegating workload to parents | "Güney Kore'de veli şikâyetleri ve öğretmenlere yönelik istismar ihbarları belgelenmiştir; bunların yükün velilere devredilmesinden kaynaklandığı kaynaklarda gösterilmemiştir." |
| 431–435 | Shadow education and EdTech are "devasa piyasa"; not 6th/7th bodies but endogenous spillover | none | SCENARIO | conceptual argument; Bray (2018, abstract-only) and Bray & Hajar (2023) are in the library but not cited here | "Gölge eğitim ve YZ platformları çekirdek modelde ayrı cisim sayılmamıştır; bu, yazarın modelleme tercihidir ve gölge eğitimin beş cismin kilitlenmesinden doğduğu ampirik olarak gösterilmemiştir." |
| 435 | Shadow education is fed by the gap between B1 exam selection and B3 capacity collapse ($\rho > 1$) | none | SCENARIO | model; no source | "Bu nedensellik, modelden türetilmiş bir varsayımdır." |
| 439 | Surveys synthesised: RAND, UK DfE, AITSL, NCERT, Bosch, Cornelsen, LCH, ASER; TALIS 2024, PISA 2022 | various | PARTLY | in library: DfE (several), Bosch 2025, LCH 2019/2023/2024, RAND (Steiner 2025, abstract-level; RAND 2026 metadata-only), TALIS 2024 (abstract-only), PISA (metadata-only). Not in library: AITSL, NCERT, Cornelsen, ASER | "Karşılaştırma, DfE, Bosch, LCH ve RAND yayınlarına dayanır; AITSL, NCERT, Cornelsen ve ASER kaynakları kütüphanede bulunmamaktadır ve bu kaynaklara dayanan değerler doğrulanmamıştır." The caveat that scales and years differ is accurate and should stay. |
| 443 | Social-media studies (Reddit, TikTok, Weibo, Indischool) are self-selected, not prevalence estimates | Emerald; Kaiser; Jia; Liu; Preprints.org | PARTLY | caveat is accurate (cf. `social-media/mellon-2017-representative`); library holds Emerald Reddit, Emerald TikTok (abstract-only), Jia (abstract-only), Liu (full text); Kaiser, Richardson, Preprints.org (Indischool) absent | "Reddit, Weibo ve TikTok çalışmaları kendini seçen örneklemlere dayanır ve yaygınlık tahmini sunmaz; Kaiser (2023) ve Indischool ön baskısı kütüphanede yoktur." |
| 443 | Social findings serve as "nitel-hesaplamalı çapraz doğrulama" of survey trends | none | MISLEADING | self-selected posts cannot validate survey trends | "Sosyal medya bulguları anket eğilimlerini doğrulamaz; yalnızca kendini seçmiş kullanıcıların dile getirdiği şikâyet temalarını betimler." |
| 447 | No calibrated ABM or policy evaluation; future work may test $\rho$, $S$, CLD, $(p^*, q^*)$ | none | CONFIRMED | consistent with brief (no solution) | Keep; the sentence is an honest scope statement. |
| 453 | 21 countries, "five continents", over 3.5 billion people | none | NOT FOUND | no population source in library | "Karşılaştırma 21 ülkeyi kapsar; toplam nüfus rakamı kaynakla desteklenmemiştir ve çıkarılmalıdır." |
| 453 | Data "ortaya koymaktadır" that the crisis cannot be explained by individual failings or single budget/technology gaps; "evrensel" lock-in | none | MISLEADING | descriptive secondary data cannot exclude explanations or establish universality; no cross-country test was run | "Derlenen veriler, öğretmen iş yükü, veli kaygısı ve ödev tutumlarının birden çok ülkede birlikte raporlandığını gösterir; bireysel ya da bütçe temelli açıklamaları dışlamaz ve evrensel bir kilitlenmeyi kanıtlamaz." |
| 455 | Sensitivity analysis: class size 15–45, rigorous daily homework marking exceeds $\rho^* = 20\%$; open-ended exams ($S_{\text{kritik}} = 19.2$), crowded classes ($\rho = 137.9\%$) reach "physical impossibility" | none | SCENARIO | model arithmetic; parameters not given in this section | "Duyarlılık analizi yazarın varsayımsal parametrelerine dayanan bir model hesabıdır; gözlenen bir öğretmen çalışma süresi değildir." |
| 456 | Audit-game analysis "kanıtlamaktadır" that the $(Y, K)$ Nash equilibrium locks the system | Ainslie; Mazur; Avenhaus et al.; Shadmehr (implied) | MISLEADING | Ainslie, Mazur, Avenhaus not in library; Shadmehr is abstract-only on motor control, not homework. A model solution is not empirical proof | "Denetim oyunu modeli, belirli varsayımlar altında $(Y, K)$ dengesinin olası olduğunu gösterir; bu, öğrenci ve öğretmen davranışının gözlemlenmiş kanıtı değildir." |
| 457 | Parents pushed to supervise homework swing to authoritarian pressure or withdrawal; anxiety returns as legal/psychological pressure on schools | none | NOT FOUND | no cited figure; Korea Times documents complaints only | "Velilerin ya otoriter baskıya ya geri çekilmeye yöneldiği bu çalışmada ölçülmemiştir; Güney Kore'deki öğretmen aleyhine ihbarlar belgelenmiş, ancak nedeni gösterilmemiştir." |
| 458 | Ministries and schools "tek-cisim müdahaleleriyle ... baskıyı komşu cisimlere kaydırmaktadır" | Campbell; Goodhart | MISLEADING | Campbell abstract-only; Goodhart not in library; no intervention study | "Tek-cisim müdahalelerinin baskıyı komşu aktörlere kaydırdığı kaynaklarla gösterilmemiştir; bu bir model hipotezidir." |
| 460 | Rittel & Webber (1973) and Forrester (1971) justify ending without a prescription | Rittel; Forrester | PARTLY | Rittel is `framing/rittel-1973-...` metadata-only (cannot be cited); Forrester not in library | "Kötücül problem kavramı Rittel ve Webber'e (1973) atfedilir; kaynak metni kütüphanede yoktur, bu nedenle atıf yalnızca doğrulanmış bir metinle yapılmalıdır." |
| 460 | Any new software, regulation or homework ban "aynı kaotik yörüngenin farklı bir fazını üretmekten öteye geçemeyecektir" | none | MISLEADING | unfalsifiable prediction; also reads as an indirect recommendation | "Bu çalışma, yeni bir müdahalenin sonucunu öngörmez ve bir politika önerisi sunmaz." |
| 467 | Gemini and Claude used as non-author technical assistants; author verified output | none | CONFIRMED (declaration) | AI-assistance disclosure retained as required | Keep. |
| 470 | Author develops UnTrap software; declared as competing interest; no product recommendation | none | CONFIRMED (declaration) | matches project record | Keep. The claim that no product is mentioned should be checked against the rest of the file, outside this range. |
| 473 | Fully independent, no funding | none | NOT FOUND | cannot be checked against sources | State as an author declaration, not a finding: "Yazar, bu çalışma için dış finansman almadığını beyan eder." |
| 476 | No human subjects or personal data; all figures from public secondary data; Zenodo CC BY 4.0 planned | none | PARTLY | model outputs ($\rho$, $S$, $(p^*, q^*)$) are not public data; social posts are third-party personal content | "Tüm ampirik göstergeler yayımlanmış kaynaklardan alınmıştır; model çıktıları yazarın hesaplamalarıdır. Zenodo kaydı henüz oluşturulmamıştır." |
| 479 | Open call to contact an e-mail address | none | NOT FOUND | not a factual claim; author's own address | Not evidence-bearing. Check that the project allows an e-mail in the preprint. |

## B. References (section 9, lines 485 to 550)

"In library" means a folder under `resources/library` (status in brackets); "manifest" means `research/sources/*.json`.

| Reference | Status | Note and proposed action |
|---|---|---|
| Ainslie (2001) | NOT FOUND | No item. Remove or acquire. |
| AITSL (2024–25) | NOT FOUND | No item. Remove or acquire. |
| ASER Pakistan (2024) | NOT FOUND | No item. |
| Avenhaus et al. (2002) | NOT FOUND | No item. |
| Bæck (2010) | FOUND, abstract-only (`baeck-2010-parental-involvement-practices`) | Cite only what the abstract says. |
| Bæck (2017) | FOUND, abstract-only (`baeck-2017-it-is-the-air-that-we-breathe`) | As above. |
| Bakker & Demerouti (2007) | NOT FOUND | No item. |
| Böhm et al. (2024) | NOT FOUND | No item. |
| Campbell (1979) | FOUND, abstract-only (`campbell-1979-planned-change`) | Supports the general law only. |
| CNA (2024) | NOT FOUND | No item; use the Korea Times item `koreatimes-2026-protection-paradox` (full text) if the point is kept. |
| College Board (2025) | NOT FOUND | No item. |
| Cornelsen (2026) | NOT FOUND | No item. Germany 82% depends on it; remove the figure. |
| Deci & Ryan (2000) | FOUND, abstract-only (`deci-2000-what-and-why-of-goal-pursuits`) | |
| DfE (2024, wave 2) | FOUND, full text (`dfe-2024-working-lives-teachers-leaders-wave2-main`) | |
| DfE (2025, wave 4) | FOUND, full text (`dfe-2026-wltl-wave4-research`, `dfe-2025-wltl-wave4-summary`) | Library dates it 2026; check the year. |
| Eccles & Wigfield (2002) | NOT FOUND | No item. |
| EI-IE (2019, LCH poll) | NOT FOUND | No item; `lch-2019-arbeitszeiterhebung` is in the manifest. Replace with the LCH report. |
| EI-IE (2025, TALIS) | NOT FOUND | No item. |
| Elbadawy & Assaad (2021) | NOT FOUND | No item. |
| Emerald (2024), r/Teachers | FOUND, abstract-only (`emerald-2024-beginning-teachers-reddit`) | |
| Fast Company ME (2026) | NOT FOUND | No item. |
| FCPE (2025) | NOT FOUND | No item. The 1956 ban is supported instead by `an-devoirs-ecrits-question`. The title mixes Turkish ("verileri ... bağlamı") into a French/English reference. |
| Festinger (1957) | NOT FOUND | Library holds Cooper (2019) `cooper-2019-cognitive-dissonance-review` in manifest as a possible substitute. |
| Forrester (1971) | NOT FOUND | No item. |
| Galloway et al. (2013) | FOUND, abstract-only (`galloway-2013-stress`) | |
| Gomal Univ. J. Res. (2023) | FOUND, abstract-only (`kamran-2023-private-tutoring-punjab`) | Author is Kamran; reference lists the journal as author. Correct. |
| Goodhart (1975) | NOT FOUND | No item. |
| Heider (1958) | NOT FOUND | No item. |
| Hoover-Dempsey & Sandler (1997) | NOT FOUND | No item. Library has related parental-involvement items (Hill 2009, Barger 2019). |
| Jia & Peng (2022) | FOUND, abstract-only (`jia-2022-double-reduction-weibo-sentiment`) | |
| JER (2025), Egypt classrooms | NOT FOUND | No item. |
| Kaiser (2023) | NOT FOUND | Closest is `emerald-2024-teacherquittok-tiktok-attrition` (abstract-only), a different paper. |
| Liu & Feng (2026) | FOUND, full text (`liu-2026-double-reduction-microblog-discourse`) | |
| Maslach & Leiter (2016) | NOT FOUND | No item. |
| Mazur (1987) | NOT FOUND | No item. |
| Meadows (1999) | NOT FOUND | No item. The "theorem" label in line 419 has no source. |
| Miller & Ross (1975) | FOUND, abstract-only (`miller-1975-self-serving-biases-attribution`) | |
| MEN France (1956) | NOT FOUND (primary circular) | The 2013 parliamentary reply `an-devoirs-ecrits-question` supports the 1956 ban indirectly. |
| MOE Singapore (2025) | NOT FOUND | No item. Line 421 depends on it. |
| MHLW Japan (2024) | NOT FOUND | No item. `jp-2023-working-time-survey-news` is a different source. |
| NCRB (2023) | NOT FOUND | No item. |
| NCERT (2022) | NOT FOUND | No item. |
| Nichols & Berliner (2007) | NOT FOUND | No item. |
| Nippon.com (2026, English) | NOT FOUND | Only the Japanese 2023 item `jp-2023-working-time-survey-news` exists. Do not cite the 2026 article unless acquired. |
| OECD (2023), PISA 2022 Vol. I | NOT FOUND / metadata-only | Only Vol. II and country notes (metadata-only) exist. Cannot be cited. |
| OECD (2025), TALIS 2024 | FOUND, abstract-only (`oecd-2025-talis-2024-results`) | Sub-reports ("demands of teaching", executive summary, country notes) are metadata-only. |
| Pew (2025, Jan) | FOUND, full text (`pew-2025-teens-chatgpt-schoolwork`) | |
| Pew (2026, Feb) | FOUND, full text (`pew-2026-teens-ai-schoolwork`) | |
| PISA 2022 ML study, arXiv:2606.00791 | NOT FOUND | No item. Check that the identifier exists before keeping it. |
| PMC11491404 (2024) | NOT FOUND | No item. Author, journal and title fields are missing ("Frontiers / National Library of Medicine"); remove or replace. |
| Preprints.org (2025), Indischool | NOT FOUND | No item. |
| Pressman et al. (2015) | FOUND, abstract-only (`pressman-2015-family-stress`) | |
| Pritchett (2019) | NOT FOUND | No item. |
| RAND (2024, RRA1108-12) | NOT FOUND | A RRA1108 item is in the manifest (`teacher-workload.json`) but not confirmed for -12; verify the number. |
| RAND (2025, RRA1108-16) | FOUND, library (`steiner-2025-teacher-well-being-pay-intentions`) | Matches the title. |
| RAND (2026), generative AI brief | NOT FOUND | Closest is `rand-2026-student-ai-homework` (metadata-only), a different title. Cannot be cited. |
| Richardson (2025) | NOT FOUND | No item. |
| Rittel & Webber (1973) | FOUND, metadata-only (`rittel-1973-dilemmas-general-theory-planning`) | Cannot be cited for content. |
| Robert Bosch Stiftung (2024–26) | PARTLY | Only `bosch-2025-deutsches-schulbarometer-lehrkraefte` (full text) exists; the 2024, 2026 and student-survey parts are not held. |
| SKBF (2026) | NOT FOUND | No item. |
| Shadmehr et al. (2010/2012) | FOUND, abstract-only (`shadmehr-2010-temporal-discounting-motor-control`) | Motor-control study. The year "2010/2012" is ambiguous. |
| SingStat (2025) | NOT FOUND | No item. |
| Strathern (1997) | NOT FOUND | No item. |
| Sutlief et al. (2025) | NOT FOUND | No item. |
| Swiss Med. Wkly. (2022) | FOUND, full text (`al-gobari-2022-burnout-switzerland-prevalence`) | Article number is wrong: the DOI in the library is `SMW.2022.w30229`, the reference says `w30250`. Authors (Al-Gobari et al.) are missing. Correct both. |
| Cogent Education (2024) | FOUND, abstract-only (`zhang-2024-double-reduction-parents-perceptions`) | Authors (Zhang et al.) are missing from the reference. |

## Counts

Claims table: 35 rows. CONFIRMED 3 (incl. 2 declarations); SCENARIO 5; PARTLY 7; NOT FOUND 9; CONTRADICTED 2; MISLEADING 9 (some rows span several claims).
References: 78 entries. Found in library or manifest 26 (full text 9, abstract-only 14, metadata-only 1, partly 2); NOT FOUND 52.

## Main findings

1. The central empirical claim of section 5 (r = 0.886, banning homework shifts pressure to parent anxiety) has no support. The only matching library source (Zhang et al. 2024, abstract-only) reports that parental involvement mediated a reduction of anxiety, which runs against the draft. The string `0.886` appears only in the author's own files.
2. "Four natural experiments" and "doğrulamaktadır" and "kanıtlamaktadır" turn descriptive cases and model output into proof. Replace with "betimsel vakalar" and "model varsayımı".
3. The Swiss, Singapore, India, Iran, Brazil, Germany and UK figures in lines 411, 415, 417, 420 and 421 have no library source. Korea's 57% is confirmed; the paired "OECD 42%" is a different Korean figure.
4. The ρ, S and $(p^*, q^*)$ results are SCENARIO. Label them as the author's arithmetic in every place they appear.
5. About two thirds of the bibliography is not in the library; some entries are malformed (PMC11491404, EI-IE, FCPE, Swiss Med. Wkly. article number).
6. The "3.5 milyar" and "evrensel" claims are unsupported.
