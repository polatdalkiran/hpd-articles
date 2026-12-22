# Ripoti ya Mapitio ya Lugha na Uhakiki (`sw` — Kiswahili Sanifu)

- **Makala:** *Tatizo la Miili Mitano Katika Elimu: Jinsi Mahitaji ya Kazi za Nyumbani na Tathmini Yanavyosafiri Kati ya Taasisi Zinazosimamia Elimu ya Taifa, Shule, Walimu, Wazazi, na Wanafunzi* (`articles/5-body-problem-in-education/`)
- **Toleo:** `2.3.0-preprint` (`22.12.2026`)
- **Lugha lengwa:** Kiswahili Sanifu (`sw`)
- **Wigo:** Tafsiri ya kiwango cha juu na ukaguzi wa mwisho wa sehemu zote 17 (`wks/sections/sw/`), `docs/metadata.sw.yaml`, `research/glossary.sw.md`, na ujenzi wa `article.sw.md` + `article.sw.zip`.

## 1. Usomaji, Lugha Rahisi na Uthabiti wa Istilahi

- Sehemu zote 17 zilitafsiriwa moja kwa moja kutoka toleo lililokamilishwa la Kiingereza (`v2.3.0-preprint`) kwenda Kiswahili Sanifu cha asili, chenye mtiririko wazi kwa msomaji wa umma aliyeelimika bila misemo mikavu ya tafsiri ya moja kwa moja.
- Hakuna alama za *em dash* (`—`), misemo ya Kiingereza au Kituruki ya AI (*tics*), wala vishazi vilivyobaki bila kutafsiriwa (`0 tics` katika `verify.py style sw`; wastani wa urefu wa sentensi ~18–31 maneno).
- Makosa madogo ya uandishi yaliyobainika wakati wa ukaguzi yalirekebishwa moja kwa moja: `ukrepaji` → `ukwepaji` (`03-coupling-model.md`), `4 thousand 345` → `elfu 4 na 345` (`04-teacher.md`), `$4$ elfu $345$` (`09-complaints.md`), na vipimo vya `h/week`/`min/day`/`1/time` → `h/wiki`/`min/siku`/`1/muda` (`03-coupling-model.md`, `12-verdicts.md`).
- Istilahi zote kuu ziliwianishwa katika `research/glossary.sw.md` na `wks/sections/sw/00b-glossary.md`, zikiwemo istilahi za maamuzi ya Table 8 (*Inaungwa mkono kwa kiasi*, *Ina utata*, *Haijajaribiwa*) na *taasisi zinazosimamia elimu ya taifa* / *mamlaka za elimu za taifa* badala ya "wizara ya elimu" ya jumla (majina rasmi kama DfE, MEXT, Ofsted, Ofqual, NFER, OECD, WHO yamehifadhiwa).

## 2. Kamusi Kabla ya Utangulizi (`00b-glossary.md`)

- `wks/sections/sw/00b-glossary.md` imewekwa mara baada ya `00-front.md` na mara kabla ya `01-introduction.md`.
- Inatumia kichwa rasmi kilichoagizwa: `## Kamusi ya Istilahi Muhimu`.
- Inafafanua istilahi 17 kuu za makala kwa sentensi 1–2 fupi zisizo na ugumu wa kitaaluma.

## 3. Kupunguza Vifupisho vya Ndani na Kuhifadhi Wigo wa Mwandishi

- Maandishi ya masimulizi hayatumii misimbo ya ndani ya pekee (`T1`, `P2`, `S5`, n.k.); dhana halisi zinarudiwa kiasili katika muktadha wake. Misimbo rasmi imehifadhiwa tu katika Jedwali la 8 (`T1–X1`, kauli-hoja zote 26) na Jedwali la 9 (`T3, T4, S4, S6, P1, P6, K1, M1, X1`, kauli-hoja 9 ambazo hazijajaribiwa).
- Ufafanuzi wa kutokuwa wa ulimwengu mzima, uzoefu wa maisha wa mwandishi ulioanzia Uturuki (`Türkiye`), na lengo la kiutamaduni umehifadhiwa mwanzoni mwa `00-front.md` (kwenye dokezo la mwandishi na Muhtasari) na `01-introduction.md`.
- **Mwongozo wa Usomaji** unaomwelekeza msomaji kusoma Sehemu ya 14 kwanza umehifadhiwa katika `00-front.md` na `docs/metadata.sw.yaml`.
- Sehemu ya 14 (`14.1` na Jedwali la 9) inawasilisha kikamilifu ajenda ya utafiti wa baadaye kwa kauli-hoja zote 9 ambazo hazijajaribiwa bila kutoa mapendekezo ya sera, ufundishaji, au programu.

## 4. Ukaguzi wa Nukuu za Moja kwa Moja, Michoro na Usawazishaji wa Metadata

- **Usawiano wa nukuu (`en` vs `sw`):** `150` vyanzo vya kipekee katika `en` na `150` katika `sw` (`0` vilivyokosekana, `0` vya ziada); `verify.py citations sw` → `citations: ok`.
- **Marejeleo ya lugha lengwa:** `verify.py build sw` ilizalisha sehemu ya `## Marejeleo` yenye marejeleo 150 (`na wenzake`, `b.t.`, `[muhtasari pekee ulisomwa]`).
- **Michoro:** Viunganishi vyote vitano vinaelekeza kwenye `figures/fig1-five-body-sw.svg` hadi `figures/fig5-complaints-by-language-sw.svg`, bila `$...$` ya LaTeX ndani ya maandishi mbadala (`alt-text`) na bila kiambishi awali `Mchoro N.` au `Figure N.`.
- **Metadata:** `docs/metadata.sw.yaml` ina funguo zote 21 zinazohitajika, `date: "22.12.2026"`, `version: "2.3.0-preprint"`, `doi: "PENDING: DOI"`, na `repository: "https://github.com/polatdalkiran/hpd-articles/"`.

## 5. Ulinzi Dhidi ya Taarifa za Kubuni na Kanusho la AI

- **Uhakiki wa namba:** `verify.py numbers sw` → `numbers: 0 paragraphs need manual review`. Namba zote, asilimia, ukubwa wa sampuli (`n`), vipindi vya kujiamini, na milinganyo (`$...$`, `$$...$$`) zimehifadhiwa sawa na toleo la Kiingereza.
- **Kanusho la AI na mgongano wa kimaslahi:** Sera ya Matumizi ya AI na Kanusho la Taarifa za Kubuni, wigo wa utambuzi pekee, leseni ya `CC BY 4.0`, na mgongano wa kimaslahi wa **UnTrap** vimewianishwa katika `00-front.md`, `docs/metadata.sw.yaml`, na `15-statements.md`.
- Hakuna madai mapya, nukuu za kubuni, au takwimu zilizoongezwa.

## 6. Matokeo ya Mwisho ya `verify.py`

```text
citations: ok
numbers: 0 paragraphs need manual review
style: 0 tics
article.sw.md: 22469 words, 150 references
article.sw.zip: 7 files (article.sw.md, docs/metadata.sw.yaml, 5 SVG figures)
```
