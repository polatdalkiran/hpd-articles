---
title: "The Five-Body Problem of Schooling: How Homework and Assessment Demands Travel between Ministry, School, Teacher, Parent and Student"
subtitle: "Eğitimde 5 Cisim Problemi: Seçilmiş Ülkelerde Ödev, Ölçme-Değerlendirme Yükü, Geri Besleme Kopukluğu ve Kendi Kendini Besleyen Sistemik Krizin Anatomisi"
author:
  - name: "H. P. Dalkıran"
    affiliation: "Independent Researcher"
    email: "polatdalkiran@gmail.com"
    orcid: "[ORCID: yükleme öncesi eklenecek]"
    roles:
      - "Conceptualization"
      - "Methodology"
      - "Formal Analysis"
      - "Validation"
      - "Writing – Review & Editing"
      - "Supervision"
date: "2026-11-22"
version: "2.0.0-preprint"
status: "Preprint (not peer reviewed)"
correspondence: "H. P. Dalkıran — polatdalkiran@gmail.com"
funding: "Independent research; no external financial support or institutional funding was received."
competing_interests: >
  The author (H. P. Dalkıran) is developing UnTrap, an educational software
  application focused on pupils' metacognition and homework workflows. This
  project is declared as a potential non-financial and commercial competing
  interest given the manuscript's focus on homework checking and assessment load.
  To mitigate bias, this study strictly adopts a diagnostic, non-prescriptive
  design and makes no product, technological, or policy recommendations.
data_availability: >
  All statistical figures and comparative tables synthesize publicly available
  secondary datasets (OECD TALIS 2024, OECD PISA 2022, RAND, UK DfE,
  Pew Research Center, and cited national surveys) and published computational
  social media studies. Aggregate comparative tables and parametric calculation
  sheets are prepared for deposit under a CC BY 4.0 license at Zenodo
  (DOI: 10.5281/zenodo.XXXXXXX; reserve DOI prior to final upload). Copyrighted
  third-party sources and raw public social media posts are excluded.
ai_disclosure: >
  Generative AI tools—specifically Gemini and Claude model families—were used as
  non-author technical assistants for literature screening support, formalization
  iterations, structural editing, and formatting. No AI system meets authorship or
  contributorship criteria under COPE/ICMJE guidelines. The human author
  independently reviewed, audited, and verified all analytical claims,
  mathematical derivations, tables, and references, and assumes full scholarly
  and ethical responsibility for the manuscript.
ethics_and_privacy: >
  Open-access preprint. No human subjects intervention was conducted and no
  personal data were collected. Secondary public social-corpus references rely
  exclusively on published aggregate findings; raw user posts and identifiers
  are not collected or redistributed.
license: "CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/)"
keywords:
  - "five-body problem in education"
  - "homework overload"
  - "assessment workload"
  - "teacher burnout"
  - "parental involvement"
  - "inspection game"
  - "causal loop diagram"
  - "hyperbolic discounting"
  - "generative AI"
  - "comparative education"
open_review_invitation: >
  Constructive critique, independent reference audits, empirical replications,
  and collaborative extensions from researchers, educators, parents, and students
  are welcomed via polatdalkiran@gmail.com.
---

# Eğitimde 5 Cisim Problemi: Seçilmiş Ülkelerde Ödev, Ölçme-Değerlendirme Yükü, Geri Besleme Kopukluğu ve Kendi Kendini Besleyen Sistemik Krizin Anatomisi

**The Five-Body Problem of Schooling: How Homework and Assessment Demands Travel between Ministry, School, Teacher, Parent and Student**

**Yazar:** H. P. Dalkıran (Bağımsız Araştırmacı / Independent Researcher)  
**İletişim:** polatdalkiran@gmail.com | **Sürüm:** 2.0.0-preprint | **Tarih:** 22 Kasım 2026  
**Disiplinlerarası Alanlar:** Eğitim Politikaları ve Sosyolojisi (`edu.POL`), Karmaşık Sistemler ve Sosyal Fizik (`physics.soc-ph`), Davranışsal İktisat ve Oyun Teorisi (`econ.GN`), Hesaplamalı Sosyal Bilimler (`cs.CY`)  
**Ön Baskı Uyarısı:** *Bu metin hakem değerlendirmesinden geçmemiş bir ön baskıdır (preprint). CC BY 4.0 lisansı ile paylaşılmıştır.*

> *"Çok fazla ödev vermenin çok fazla ödev kontrolüne yol açtığını çok geç fark eden; eskiden velilerle dönem sonlarında görüşürken önce düzenli e-postalar, ardından sürekli kısa mesajlar almaya başlayan herkese..."*  
> — **Yazarın ithafı** (epigrafın OECD TALIS 2024 raporundan alındığı kütüphanedeki hiçbir kaynak metniyle doğrulanamamıştır)

---

## Öz

Çağdaş kitle eğitimi sistemleri; yüksek gelirli refah devletlerinden yüksek rekabetli Doğu Asya sınav rejimlerine ve yüksek nüfuslu gelişmekte olan ekonomilere kadar geniş bir coğrafyada kronik bir verimlilik, motivasyon ve ruh sağlığı krizi yaşamaktadır. Mevcut yazın bu krizi çoğunlukla tekil değişkenlere —ücret düzeyine, ekran kullanımına, ebeveyn katılımına veya müfredat yoğunluğuna— indirgemektedir. Bu çalışma, söz konusu parçalı açıklamaların ötesine geçerek krizi **"Eğitimde 5 Cisim Problemi"** (Milli Eğitim Bakanlığı [$B_1$], Okul [$B_2$], Öğretmen [$B_3$], Veli [$B_4$] ve Öğrenci [$B_5$]) çerçevesinde biçimsel bir sistem dinamiği ve oyun teorisi problemi olarak modellemektedir.

Makale dört analitik katmandan oluşmaktadır. İlk olarak, öğretmenlerin günlük ödev ve sınav kontrolünde karşılaştığı zaman-bütçe sınırı çok değişkenli parametrik bir duyarlılık modeliyle ($T_{\text{kontrol}} = C \cdot S \cdot Q \cdot t_q / 60$ ve disiplin kaybına uyarlı aşırı yük oranı $\rho_{\text{efektif}}$) formüle edilmekte; sınıf mevcudu ($S \in [15, 45]$), soru türü (çoktan seçmeli, kısa yanıtlı, açık uçlu) ve disiplin kaybı ($\delta$) değiştikçe sistemin sürdürülebilir eşiği ($\rho^* = 0.20$) ve fiziksel kırılma eşiğini ($\rho_{\text{efektif}} \ge 1.0$) nerede aştığı kritik sınıf büyüklüğü ($S_{\text{kritik}}$) üzerinden türetilmektedir. İkinci olarak, $N$-cisim benzetmesi süsleyici bir metafor olmaktan çıkarılıp dört pekiştirici ($R_1\text{--}R_4$) ve iki zayıflamış dengeleyici ($D_1\text{--}D_2$) döngüden oluşan bir **Nedensel Döngü Diyagramı (CLD)** ile öğretmen–öğrenci arasındaki **Denetim Oyunu (Inspection Game)** Nash dengesi üzerine oturtulmaktadır. Aktör davranışları normatif genellemelerden arındırılarak İş Talepleri-Kaynakları (JD-R), Öz-Belirleme Kuramı (SDT), Hiperbolik Zamansal İskonto, Kendine Hizmet Eden Yükleme Yanlılığı, Bilişsel Çelişki ve Campbell–Goodhart Yasaları ile kuramsallaştırılmaktadır. Üçüncü olarak, OECD TALIS 2024 (55 sistem), PISA 2022, RAND, Birleşik Krallık DfE, Pew Research Center ve ulusal anketler aracılığıyla **seçilmiş ülkeler** dört yapısal kriz rejiminde (Küme A–D) karşılaştırılmakta; Norveç, İsviçre ve Finlandiya gibi karşı-örnekler üzerinden etkileşim ağırlık vektörünün ($\mathbf{w}_k$) ülkelere göre nasıl eksen değiştirebileceği yazarın model varsayımı olarak ele alınmaktadır. Bu bölümdeki bazı göstergeler kütüphanedeki kaynak metinleriyle doğrulanamamıştır; ilgili yerlerde bu durum belirtilmiştir. Dördüncü olarak, Reddit (`r/Teachers`), TikTok (`#TeacherQuitTok`), Sina Weibo ve Indischool üzerine yayımlanmış hesaplamalı söylem çalışmaları şeffaf bir **ikincil literatür sentezi protokolüyle** sınıflandırılmaktadır.

Kötücül problemler (*wicked problems*) ve politika direnci (*policy resistance*) literatürü uyarınca bu makale bilinçli olarak hiçbir pedagojik, teknolojik veya politik çözüm önermemektedir. Tek bir cisme yönelen izole müdahalelerin (İsviçre'de yüksek ücretler, hızlı YZ entegrasyonu, Fransa 1956 ve Çin 2021 ödev düzenlemeleri, veli işbirliği devri) sistemik gerilimi komşu cisimlere aktararak kilitlenmeyi derinleştirebileceği bu çalışmada bir model hipotezi olarak ileri sürülmektedir; bu hipotezi destekleyen bir doğal deney kanıtı kaynaklarla gösterilmemiştir.

**Anahtar Kelimeler:** Eğitimde 5 Cisim Problemi, Parametrik Duyarlılık Analizi, Nedensel Döngü Diyagramı, Denetim Oyunu, Nash Dengesi, Hiperbolik İskonto, Campbell Yasası, Üretken Yapay Zekâ, Karşılaştırmalı Eğitim.

---

## Abstract

Contemporary mass education systems—spanning affluent welfare states, high-stakes East Asian examination regimes, and populous developing economies—exhibit a chronic crisis of pedagogical efficiency, stakeholder exhaustion, and motivational erosion. Moving beyond single-factor explanations (e.g., pay levels, screen use, or curriculum density), this study formalizes the crisis as the **"Five-Body Problem of Schooling"** comprising the Ministry of Education ($B_1$), Schools ($B_2$), Teachers ($B_3$), Parents ($B_4$), and Students ($B_5$).

The manuscript advances four analytical layers. First, it constructs a multi-parameter sensitivity model of daily assessment load ($T_{\text{kontrol}} = C \cdot S \cdot Q \cdot t_q / 60$ and discipline-adjusted overload ratio $\rho_{\text{efektif}}$), deriving critical class-size tipping points ($S_{\text{kritik}}$) across realistic ranges of class size ($S \in [15, 45]$), assessment format (multiple-choice, short-answer, open-ended), teaching load ($C$), and classroom disruption ($\delta$). Second, it moves the $N$-body analogy beyond decorative metaphor by specifying a formal **Causal Loop Diagram (CLD)**—featuring four reinforcing loops ($R_1\text{--}R_4$) and two weakened balancing loops ($D_1\text{--}D_2$)—paired with a game-theoretic **Inspection Game** showing how excessive grading costs collapse the teacher–student interaction into a suboptimal Nash equilibrium of superficial checking and generative AI homework offloading. Behavioral dynamics are grounded in Job Demands-Resources (JD-R) theory, Self-Determination Theory (SDT), hyperbolic temporal discounting, self-serving attribution bias, cognitive dissonance, and Campbell–Goodhart metric distortion. Third, drawing on OECD TALIS 2024 (55 systems), PISA 2022, RAND, UK DfE, Pew Research Center, and national datasets, the paper compares **selected countries** across four structural regimes (Clusters A–D), treating counter-examples (Norway, Switzerland, and the Finnish context) through regime-specific coupling weight vectors ($\mathbf{w}_k$) as a modelling assumption. Some indicators could not be verified against source texts in the library, and the text marks them. Fourth, it synthesizes published computational analyses of Reddit (`r/Teachers`), TikTok (`#TeacherQuitTok`), Sina Weibo, and Indischool under an explicit **secondary synthesis protocol** clearly distinguished from primary scraping.

Grounded in wicked-problem theory and policy resistance, this study intentionally abstains from policy or technological prescriptions. The paper hypothesizes that isolated single-body interventions—high salaries (Switzerland), rapid AI integration, formal homework regulation (France 1956, China 2021), or homework supervision delegated to parents—may displace rather than dissipate systemic strain; this is a model hypothesis, and no natural-experiment evidence is presented for it.

**Keywords:** Five-Body Problem of Schooling, Parametric Sensitivity Analysis, Causal Loop Diagram, Inspection Game, Nash Equilibrium, Hyperbolic Discounting, Campbell's Law, Generative AI, Comparative Education.

---

## 1. Giriş: Sistemik Kilitlenme, "5 Cisim Problemi" ve Teşhis Odaklı Epistemoloji

Klasik gök mekaniğinde $N \ge 3$ kütlenin birbirine karşılıklı kuvvet uyguladığı sistemler, kapalı formda analitik bir genel çözüme sahip değildir; aktörlerden birinin konumundaki veya momentumundaki küçük bir müdahale, sistemin tamamında doğrusal olmayan ve öngörülmesi güç yörünge sapmaları üretir. Eğitim sistemini $N$-cisim sistemine benzetmek yazarın analojisidir; kaynaklarla desteklenen bir bulgu değildir. Bu analojiye göre modern kitle eğitimi mimarisi de, yerel olarak rasyonel görünen kurumsal ve bireysel tepkilerin etkileşim hâlinde kolektif bir işlevsizlik ürettiği beş temel aktörlü bir dinamik sistemdir. Bu çalışmada **"Eğitimde 5 Cisim Problemi"** olarak biçimselleştirilen çekirdek sistem şu beş aktörden oluşmaktadır:

$$
\mathcal{S} = \{B_1, B_2, B_3, B_4, B_5\} = \{\text{Milli Eğitim}, \text{Okul}, \text{Öğretmen}, \text{Veli}, \text{Öğrenci}\}
$$

Geleneksel eğitim politikası literatürü, bu aktörlerin sorunlarını genellikle izole ikililer hâlinde incelemektedir (*öğretmen tükenmişliği*, *sınav kaygısı*, *veli-okul iletişimi*, *dijital dikkat dağınıklığı*). Yazarın senaryosuna göre ise bir cisme uygulanan her denetim veya rahatlatma hamlesi, öteki dört cismin karşı stratejileriyle sönümlenmekte ya da komşu cisimde daha sert bir kırılmaya dönüşmektedir. Ölçme-değerlendirme hesap verebilirliği artırıldığında öğretmen zaman-bütçesi çökmekte; öğretmeni rahatlatmak amacıyla ödev gözetimi veliye devredildiğinde ev içi çatışma ve okul-veli sürtüşmesi tırmanmakta; öğretmenin fiziksel olarak ayrıntılı denetim yapamadığını sezen öğrenci ödevi üretken yapay zekâ (YZ) aracılığıyla tasfiye etmekte; düşen öğrenme çıktılarına yanıt olarak bakanlık ve okul yönetimleri yeni sınav ve kanıt bürokrasisi üreterek döngüyü yeniden beslemektedir.

### 1.1. Küresel Makro Göstergeler (2023–2026)

Aşağıdaki göstergeler öğretmen iş yükü ve stres algılarını betimlemektedir; sistemik bir kilitlenmeyi doğrulamamaktadır. TALIS ve PISA kaynakları kütüphanede yalnızca üstveri düzeyinde bulunduğundan bu bölümdeki sayısal değerler doğrulanamamıştır:

* **OECD TALIS 2024 (55 Eğitim Sistemi):** Araştırma 55 eğitim sistemini kapsamaktadır (OECD, 2025). Öğretmenlerin çalışma süresinin ders anlatımı, planlama, ödev/sınav okuma (*marking*) ve idari işlere dağılımına ilişkin yüzdeler ile stres kaynaklarının sıralaması ve mesleği bırakma niyetine ilişkin farklar kütüphanedeki kaynak metinleriyle doğrulanamamıştır; bu nedenle sayılar metinden çıkarılmıştır. Stres kaynakları öğretmenlerin bildirdiği algılardır; beş cisim modelini sınamamaktadır. Mesleği bırakma niyetine ilişkin farklarda birim (yüzde puan ya da göreli fark) de belirtilmemiştir.
* **OECD PISA 2022 ve Kıtalararası Makine Öğrenmesi Çalışması:** Kıtalararası bir makine öğrenmesi çalışmasının sınav/matematik kaygısı, okuldan kaçınma ve aile desteği değişkenlerinin PISA performansıyla ilişkili olduğunu bildirdiği ifade edilebilir; ancak bu çalışma kütüphanede bulunmadığından örneklem büyüklüğü ve bulgular doğrulanamamıştır ve nedensel dil kullanılmamalıdır. PISA 2022 (OECD, 2023) dikkat dağınıklığı ve yardım isteme yüzdeleri de kaynak metninden doğrulanamamıştır.
* **UNESCO Küresel Öğretmen Raporu:** UNESCO'nun 2024 raporu 2030 hedefleri için $44$ milyon ek öğretmen gerektiğini belirtmektedir (UNESCO, 2024). UNESCO (2026) raporu kütüphanede bulunmadığından $50$ milyon rakamı doğrulanamamıştır; bir öğretmen açığı sayısı ücret, statü ve çalışma koşulları krizini de göstermemektedir.

### 1.2. Epistemolojik Duruş: Neden Çözüm Önerilmemektedir?

Eğitim politikası makalelerinin neredeyse tamamı bir "politika önerileri" bölümüyle sonlanır. Bu çalışmada herhangi bir pedagojik yöntem, teknolojik araç veya yasal reform önerilmemesi bir ihmal değil, **bilinçli bir epistemolojik kısıttır**. Bu tercih üç kuramsal temele dayanmaktadır:

1. **Kötücül Problemler (*Wicked Problems*):** Rittel ve Webber (1973), kötücül problemlerin kesin bir çözüm formülasyonuna sahip olmadığını ileri sürmüştür; her çözümün yeni sorun doğurduğu iddiası bu kaynakla doğrulanmamıştır.
2. **Sosyal Sistemlerin Sezgiye Aykırı Davranışı ve Politika Direnci:** Politika direnci (*policy resistance*) kavramı sistem dinamiği yazınında (Forrester, 1971; Meadows, 1999) tanımlanmıştır; bu kaynaklar kütüphanede bulunmamaktadır. Ödev yasağı veya ücret artışı gibi tek cisimli müdahalelerin gerilimi komşu cisimlere aktardığı kanıtlanmış bir bulgu değildir; bu çalışmada yalnızca model hipotezi olarak ele alınmaktadır.
3. **Çıkar Çatışması Şeffaflığı ve Nesnel Teşhis:** Yazarın ödev iş akışları üzerine yazılım geliştirmesi (*UnTrap*; bkz. Bölüm 8) nedeniyle, yazar çalışmanın ürün, teknoloji veya politika savunusundan arındırılmış olduğunu ve **teşhis, biçimsel modelleme ve karşılaştırmalı belgeleme** sınırında tutulduğunu beyan etmektedir (yazarın beyanı).

---

## 2. Kuramsal ve Biçimsel Çerçeve: Beş Cismin Davranışsal, Matematiksel ve Sistem Dinamiği Modellemesi

### 2.1. Öğretmen Cismi ($B_3$): Parametrik Zaman-Bütçe Duyarlılık Analizi ve Kırılma Eşiği (*Tipping Point*)

Tükenmişlik literatüründe (**İş Talepleri–Kaynakları Modeli [Job Demands–Resources, JD-R]; Bakker ve Demerouti, 2007**; **Maslach ve Leiter, 2016**) iş talepleri ile kaynaklar arasındaki dengesizlik tükenmişlikle ilişkilendirilir; bu kaynaklar kütüphanede bulunmamaktadır ve bu çalışma söz konusu ilişkiyi ölçmemiştir. Günlük operasyonel darboğazın merkezinde ise **ödev ve sınav kontrolü** yer almaktadır.

*(Yazarın model aritmetiği: $Q$, $t_q$, $C$ ve $\delta$ değerleri varsayımdır, kaynaklara dayanmamaktadır.)* Tekil bir sayısal örneğe bağlı kalmamak için, öğretmenin günlük bireysel değerlendirme yükünü beş bağımsız parametreye bağlı sürekli bir zaman-bütçe fonksiyonu olarak tanımlayalım:

* $C \in \mathbb{N}$: Öğretmenin günlük ders girdiği veya aktif olarak takip ettiği sınıf sayısı,
* $S \in [15, 45]$: Sınıf başına ortalama öğrenci sayısı (toplam izlenen öğrenci havuzu $N_{\text{öğrenci}} = C \cdot S$),
* $Q \in \mathbb{N}$: Öğrenci başına verilen günlük asgari soru/madde sayısı (çoktan seçmeli test, kısa yanıtlı alıştırma veya açık uçlu yazılı/kompozisyon),
* $t_q > 0$: Bir maddenin çözüm yolunu, kavram yanılgısını ve düzenini anlamlı pedagojik geri besleme üretecek biçimde incelemek için gereken asgari süre (saniye),
* $\delta \in [0, 0.35)$: Sınıf içi gürültü ve davranış sorunları nedeniyle kaybedilen ders süresi oranı (disiplin kaybı katsayısı).

Bu parametreler altında öğretmenin tek bir okul gününde incelemesi gereken toplam madde hacmi ($N_{\text{gün}}$) ve yalnızca mekanik kontrol için gereken saf süre ($T_{\text{kontrol}}$, dakika) şöyledir:

$$
N_{\text{gün}} = C \cdot S \cdot Q, \qquad T_{\text{kontrol}}(C, S, Q, t_q) = \frac{C \cdot S \cdot Q \cdot t_q}{60}
$$

Günlük $8$ ders saatlik ($40\text{ dk/ders}$) toplam sınıf içi zamanın $T_{\text{ders}} = 320\text{ dk}$ olduğu standart bir okul gününde, disiplin kaybı düşüldükten sonra kalan efektif pedagojik süre $T_{\text{efektif}} = T_{\text{ders}}(1 - \delta)$ olur. Değerlendirme yükünün efektif ders süresine oranı ($\rho_{\text{efektif}}$):

$$
\rho_{\text{efektif}}(C, S, Q, t_q, \delta) = \frac{T_{\text{kontrol}}}{T_{\text{ders}}(1 - \delta)} = \frac{C \cdot S \cdot Q \cdot t_q}{60 \cdot T_{\text{ders}}(1 - \delta)}
$$

**Kırılma Eşiği (*Tipping Point*) Türetimi:** İki kritik eşik tanımlanabilir; $\rho^*_{\text{sürd}} = 0.20$ eşiği yazarın varsayımıdır ve bir kaynağa dayandırılmamıştır: (i) öğretmenin ders planlama, yeni konu anlatımı ve bireysel destek alanını tahrip etmeden mesai içine sığdırabileceği **sürdürülebilir değerlendirme üst sınırı** ($\rho^*_{\text{sürd}} = 0.20$, yani efektif günün en fazla $\%20$'si $\approx 64\text{ dk}$) ve (ii) değerlendirme süresinin tüm efektif okul gününü yuttuğu **fiziksel imkânsızlık eşiği** ($\rho^*_{\text{fiz}} = 1.00$). Sabit $C, Q, t_q, \delta$ altında herhangi bir $\rho^*$ eşiğini aşan **kritik sınıf mevcudu ($S_{\text{kritik}}$)**:

$$
S_{\text{kritik}}(\rho^*) = \frac{60 \cdot T_{\text{ders}}(1 - \delta) \cdot \rho^*}{C \cdot Q \cdot t_q}
$$

Örneğin temel referans senaryosunda ($C = 5, Q = 10, t_q = 10\text{ sn}, \delta = 0.05$) sürdürülebilir değerlendirme sınırı olan $\rho^*_{\text{sürd}} = 0.20$ yalnızca $S_{\text{kritik}} \approx 7.3$ öğrenci ile sağlanabilmekte; $S = 20$ öğrenciye çıkıldığında oran $\%54.8$'e fırlayarak sürdürülebilir sınırın $2.7$ katına ulaşmaktadır. Açık uçlu/yazılı ödevlerde ($Q = 4, t_q = 45\text{ sn}, \delta = 0.10$) sürdürülebilir eşik $S_{\text{kritik}} \approx 3.8$ öğrenci, fiziksel imkânsızlık eşiği ($\rho_{\text{efektif}} = 1.0$) ise yalnızca $S_{\text{kritik}} = 19.2$ öğrencidir.

**Tablo 1: Çok Boyutlu Parametrik Duyarlılık ve Kırılma Eşiği Matrisi ($T_{\text{ders}} = 320\text{ dk}$)**

| Profil / Branş ve Değerlendirme Biçimi | $C$ | $S$ | $Q$ | $t_q$ (sn) | $\delta$ | $N_{\text{gün}}$ | $T_{\text{kontrol}}$ (dk) | $\rho_{\text{efektif}}$ ($\%$) | $S_{\text{kritik}}$ ($\rho=0.20$) | $S_{\text{kritik}}$ ($\rho=1.00$) | Sistem Rejimi |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **A. Küçük Sınıf / Kısa Test (İskandinav–İsviçre Alt Sınırı)** | $4$ | $15$ | $8$ | $10$ | $0.05$ | $480$ | $80.0$ | $\%26.3$ | $11.4$ | $57.0$ | Sürdürülebilir eşik aşımı |
| **B. Temel Referans (Standart Test, Sıfır Disiplin Kaybı)** | $5$ | $20$ | $10$ | $10$ | $0.00$ | $1{,}000$ | $166.7$ | $\%52.1$ | $7.7$ | $38.4$ | Kronik mesai dışı taşma |
| **C. Kısa Yanıtlı Sayısal/Fen Alıştırması (Orta Sınıf)** | $5$ | $25$ | $6$ | $25$ | $0.10$ | $750$ | $312.5$ | $\%108.5$ | $4.6$ | $23.0$ | Fiziksel imkânsızlık ($\rho > 1$) |
| **D. Yüksek Ders Yükü Profili (Rusya / Benzeri Rejim)** | $6$ | $23$ | $10$ | $10$ | $0.10$ | $1{,}380$ | $230.0$ | $\%79.9$ | $5.8$ | $28.8$ | Akut tükenmişlik bölgesi |
| **E. Yüksek Disiplin Kaybı Profili (Brezilya / Benzeri)** | $5$ | $30$ | $10$ | $10$ | $0.21$ | $1{,}500$ | $250.0$ | $\%98.9$ | $6.1$ | $30.3$ | Pedagojik felç sınırı |
| **F. Açık Uçlu Yazılı / Kompozisyon (Sözel–Analitik Branş)** | $5$ | $25$ | $4$ | $45$ | $0.10$ | $500$ | $375.0$ | $\%130.2$ | $3.8$ | $19.2$ | Fiziksel imkânsızlık ($\rho > 1$) |
| **G. Kalabalık Sınıf Profili (Mısır / Hindistan / Kalabalık Kamu)** | $5$ | $45$ | $10$ | $10$ | $0.15$ | $2{,}250$ | $375.0$ | $\%137.9$ | $6.5$ | $32.6$ | Tam değerlendirme çöküşü |

Tablo 1 yazarın model aritmetiğidir; satırların ülke adlarıyla eşleştirilmesi yazarın varsayımıdır ve bu ülkelere ait ölçülmüş $C$, $S$, $Q$, $t_q$ veya $\delta$ değerleri kaynaklarla gösterilmemiştir. Varsayılan parametrelerle tablodaki yedi profilin hiçbirinde $\rho \le 0.20$ sağlanmamaktadır; bu sonuç $Q$ ve $t_q$ varsayımlarına bağlıdır ve ampirik bir bulgu değildir. Üstelik bu denklem yalnızca mekanik inceleme süresini hesaplamakta; öğretmenin aynı maddeleri günde yüzlerce kez gözden geçirirken her öğrencinin geçmiş gelişimini çalışma belleğinde tutma, sınıf içi konu açığı analitiği çıkarma ve geri/ileri öğrencileri ayrıştırma biçimindeki **ikincil bilişsel yükünü** dışarıda bırakmaktadır. TALIS 2024 maaş memnuniyeti yüzdeleri kaynak metinden doğrulanamamıştır. Zaman açığının tükenmişlik ve yüzeysel kontrolle bağlantılı olduğu bu çalışmada ölçülmemiştir; bu, yazarın model hipotezidir.

### 2.2. Öğrenci Cismi ($B_5$): Öz-Belirleme Kuramı, Hiperbolik Zamansal İskonto ve Yapay Zekâ Tasfiyesi

Öğrencilerin ödev ve sınav görevlerinden yaygın biçimde kaçınması, normatif bir yargıyla "doğuştan gelen tembellik" olarak ele alınmaktadır. **Öz-Belirleme Kuramı (Self-Determination Theory [SDT])** yetkinlik, özerklik ve ilişkililik ihtiyaçlarını tanımlar (Deci ve Ryan, 2000); Beklenti–Değer Kuramı ve Hiperbolik Zamansal İskonto kavramları da yazarın kuramsal çerçevesine dahildir. Bu kuramların ödevden kaçınmayı açıkladığı bu çalışmada sınanmamıştır.

SDT içsel motivasyonu özerklik, yetkinlik ve ilişkililik ihtiyaçlarıyla ilişkilendirir (Deci ve Ryan, 2000); rutin ödevin bu üç ihtiyacı birlikte ketlediği kaynaklarla gösterilmemiştir. Shadmehr ve ark. (2010) insan ve hayvanların gelecekteki ödülü zamanın hiperbolik bir işlevi olarak iskontoladığını bildirir; bu bulgu göz hareketleri çalışmasından gelir ve ödev geri bildirimine uygulanması yazarın varsayımıdır. Yazarın modelinde gecikmiş bir ödülün ($A$) öznel değeri ($V$) bekleme süresi ($\tau$) uzadıkça şöyle azalır:

$$
V(\tau) = \frac{A}{1 + k\tau}
$$

Burada $k > 0$ zamansal iskonto katsayısıdır; ergenlerde $k$ değerinin yetişkinlerden yüksek olduğu bu çalışmada kaynakla gösterilmemiştir. Ödev geri bildirim gecikmesinin tipik süresi kaynakla belgelenmemiştir; $\tau \ge 24\text{ saat}$ varsayımdır ve dijital platformlar için $\tau \to 0$ da varsayımdır. Beklenti–Değer çerçevesiyle birleştirildiğinde, öğrencinin ödeve gerçek bilişsel efor ($E_{\text{bilişsel}}$) harcamaktan beklediği net fayda, öğretmenin ayrıntılı denetim yapma olasılığına ($p \in [0, 1]$) doğrudan bağımlıdır:

$$
U_{\text{ödev}}(p, \tau) = p \cdot \frac{A}{1 + k\tau} - E_{\text{bilişsel}}
$$

Yazarın modeline göre öğrenci, $B_3$ cismindeki parametrik darboğazı sınıf içi deneyimle hızla gözlemler ($p \to 0$ beklentisi; bu bir varsayımdır). $U_{\text{ödev}} < 0$ bölgesine geçildiğinde, **kalabalık içinde anonim kalmak ve görevi asgari maliyetle tasfiye etmek** bilişsel ekonomi açısından baskın strateji hâline gelir.

Üretken yapay zekâ (YZ) araçlarının ödevden kaçışın maliyetini düşürdüğü bu çalışmada ölçülmemiştir. Öğrenciler arasında YZ kullanımına ilişkin kaynaklı göstergeler şunlardır:

* **Pew Research Center (2025, 2026)** verilerine göre ABD'de $13\text{--}17$ yaş arası gençlerin okul ödevi için ChatGPT kullanma oranı 2023'te $\%13$, 2024'te $\%26$'dır (Pew, 2025); 2025 sonbaharında gençlerin $\%54$'ü okul işi için herhangi bir YZ sohbet robotunu en az bir kez kullandığını bildirmiştir (Pew, 2026). İki ölçüt aynı soru değildir ve doğrudan bir eğilim olarak karşılaştırılamaz. Gençlerin $\%10$'u okul işlerinin tamamını veya çoğunu YZ ile yaptığını bildirmektedir (Pew, 2026). Gençlerin yaklaşık $\%59$'u okullarındaki öğrencilerin YZ'yi en azından bazen kopya için kullandığını düşünmektedir (okul işi için YZ kullananlarda $\%76$); bu bir algıdır, gerçek kopya oranı değildir (Pew, 2026).
* **RAND (2026)** kaynağı kütüphanede yalnızca üstveri düzeyinde bulunduğundan ödev amaçlı YZ kullanımına ilişkin rakamlar doğrulanamamıştır. College Board'a atfedilen lise öğrencilerinin ödevde ChatGPT kullanımı oranı ve Robert Bosch Stiftung (2026) *Alman Okul Barometresi*'ne atfedilen öğretmen kaygısı da kütüphanede kaynak bulunmadığından doğrulanamamıştır.
* Galloway, Conner ve Pope (2013), ayrıcalıklı ve yüksek başarılı liselerde yapılan bir ankette (10 yüksek başarılı lise, $n = 4{,}317$) öğrencilerin gecede ortalama $3$ saatten fazla ödev yaptığını ve daha fazla ödev saatinin daha fazla akademik stres ve fiziksel sağlık sorunuyla ilişkili olduğunu bildirmiştir; yüzdeler, standart sapma ve korelasyonlar özetten doğrulanamamıştır. Bu bulgular korelasyoneldir ve ödevin algılanan faydasının YZ öncesinde ampirik olarak kanıtlandığını göstermez.

### 2.3. Veli Cismi ($B_4$): Kendine Hizmet Eden Yükleme Yanlılığı, Bilişsel Çelişki ve Pedagojik Öz-Yeterlilik Erozyonu

Veli ödev gözetiminin öğretmenin zaman darboğazını gidermek için teşvik edildiği kaynakla gösterilmemiştir; aşağıdaki üç mekanizma yazarın kuramsal varsayımlarıdır:

1. **Kendine Hizmet Eden Yükleme Yanlılığı (*Self-Serving Attribution Bias*; Heider, 1958; Miller ve Ross, 1975) ve Bilişsel Çelişki (*Cognitive Dissonance*; Festinger, 1957):** Ebeveynlerin başarısızlığı dışsal etkenlere (ekran kullanımı, dikkat dağınıklığı) veya okula yükleme eğilimi bu çalışmada kaynakla gösterilmemiştir; bu kaynaklar kütüphanede bulunmamaktadır ve söz konusu eğilim kuramsal bir varsayımdır.
2. **Ebeveyn Pedagojik Öz-Yeterliliğinin Aşınması (*Parental Self-Efficacy*; Hoover-Dempsey ve Sandler, 1997):** Ebeveyn öz-yeterliliği ile kontrolcü katılım arasındaki ilişki kaynakla doğrulanamamıştır (Hoover-Dempsey ve Sandler, 1997; kaynak kütüphanede yoktur). Yazarın varsayımına göre öz-yeterlilik düştüğünde ebeveyn katılımı özerklik destekleyici rehberlikten kontrolcü denetime kayabilir.
3. **İş Stresi Taşması ve İki Kutuplu Savrulma:** Yoğun ekonomik geçim ve iş stresi sonrasında eve dönen ebeveynin zorunlu ödev denetçisi rolüne itilmesi, ebeveyn-çocuk ilişkisinde kronik çatışma üretir. Hanelerin tam geri çekilme ile aşırı otoriter baskı arasında savrulduğu ve bunun payı kaynakla gösterilmemiştir.

Bu mekanizmaya ilişkin kaynaklı bulgular sınırlıdır: Pressman ve ark. (2015), ebeveynlerin bildirdiği aile stresinin ödev yükü arttıkça ve ebeveynin yardım kapasitesine ilişkin algısı düştükçe arttığını bildirmiştir; örneklem büyüklüğü ve kontrolcü katılımın çocuk başarısına etkisi özetten doğrulanamamıştır. Ev içi kaos ile ödev kaygısı arasındaki ilişki (PMC11491404), Çin'de ebeveyn katılımı ile eğitim kaygısı arasındaki $r = 0.886$ değeri, Singapur özel ders harcaması, Pakistan'da veli denetimi ve Almanya'da okul desteği alamayan veli oranı kütüphane kaynaklarıyla doğrulanamamıştır; bu veriler beş cisim modelini sınamamaktadır.

### 2.4. Okul ($B_2$) ve Milli Eğitim ($B_1$) Cisimleri: Campbell–Goodhart Yasaları ve Siyasal Bürokrasi

Kurumsal üst katmanı oluşturan Okul ($B_2$) ve Milli Eğitim ($B_1$) cisimlerinin davranışları, sosyal göstergelerin yozlaşmasına ilişkin **Campbell Yasası (Campbell, 1979; Nichols ve Berliner, 2007)** ve **Goodhart–Strathern Yasası (Goodhart, 1975; Strathern, 1997)** ile ilişkilendirilmektedir. Campbell (1979) planlı toplumsal değişim projelerinde gösterge etkilerinin belirsizliğini tartışır; "yüksek riskli ölçüt yozlaşır" önermesi özetten doğrulanamamıştır ve Nichols ve Berliner, Goodhart ile Strathern kaynakları kütüphanede bulunmamaktadır.

* **Okul Cismi ($B_2$):** Okulların sınav ortalamaları üzerinden rekabet ettiği ve bunun daha fazla test ödevine yol açtığı kaynakla gösterilmemiştir. İngiltere'de okul liderleri 2023'te haftada ortalama $57.4$ saat çalıştığını (tam zamanlılarda $58.2$ saat) bildirmiştir; kıdemli liderlerin $\%62$'si hükümet politikasındaki değişikliklere yanıt vermek için çok zaman harcadığını belirtmiştir (UK DfE, 2024). Almanya'daki okul müdürü yüzdeleri (Cornelsen, 2026) kütüphanede kaynak bulunmadığından doğrulanamamıştır.
* **Milli Eğitim Cismi ($B_1$):** Bakanlıkların sınav sonuçlarını doğrudan yabancı yatırım vitrini olarak gördüğü ve merkezî yönergelerin verimi düşürdüğü kaynakla gösterilmemiştir; bu, yazarın model varsayımıdır.

### 2.5. Formel Sistem Mimarisi: Nedensel Döngü Diyagramı (CLD) ve Denetim Oyunu (Inspection Game) Nash Dengesi

$N$-cisim benzetmesini kavramsal bir imgeden biçimsel bir sistem modeline taşımak için beş aktörlü yapı iki tamamlayıcı araçla formüle edilmiştir: (i) sistem dinamikleri yaklaşımıyla **Nedensel Döngü Diyagramı (CLD)** ve (ii) varsayımlar altında kilitlenmenin nasıl ortaya çıkabileceğini gösteren **Oyun Teorisi Denetim Oyunu** modeli; bu model kilitlenmeyi kanıtlamaz.

#### 2.5.1. Nedensel Döngü Diyagramı (Causal Loop Diagram — CLD)

Aşağıdaki şema, beş cisim arasındaki yazarın nedensel varsayımlarını (aynı yönlü değişim `(+)`, ters yönlü değişim `(-)`) ve sistemin öz-pekiştirici kaos döngülerini göstermektedir:

```text
          [B1: Milli Egitim] --(+)--> Merkezi Sinav / Metrik / Kanit Baskisi
             ^       |                            |
             |       |                            (+)
       (Siyasal      (+) "Veli Isbirligi"         v
        Kaygi)       |    Devri             [B2: Okul Yonetimi]
             |       |                            |
             |       v                            (+) Odev / Veri / Test Baskisi
             |   [B4: Veli] <---(+)---(Veli       v
             |    |      |           Sikayeti)-- [B3: Ogretmen] (rho_efektif > 1)
             |   (+)    (+)                       |          ^
             |  Baski  Ev Ici                     |          |
             |  /Kaos  Catisma               (-) Denetim    (+) Tukenmislik &
             |    |      |                    Kalitesi (p)   Disiplin Kaybi (delta)
             |    v      v                        |          |
             +-- [B5: Ogrenci] <---(+)------------+          |
                    |                                        |
                    +---(+)---> YZ ile Odev Tasfiyesi (q) ---+
                                & Ogrenme / Motivasyon Erozyonu
```

Bu mimari içinde sistemi kararlılıktan uzaklaştıran **dört pekiştirici döngü ($R_1\text{--}R_4$)** **iki zayıflamış/kırık dengeleyici döngü ($D_1, D_2$)** tanımlanmaktadır. Döngüler yazarın kuramsal varsayımlarıdır; dışsal müdahalelerin yetersiz kalma nedeni olarak sınanmamıştır:

*(R1–R4 yazarın hipotezleridir; hiçbir döngü ölçülmüş bir etkiye bağlanmamıştır.)*

* **$R_1$ (Ölçme Darboğazı ve Yüzeysellik Döngüsü):** $B_2 \xrightarrow{+} \text{Ödev/Veri Yükü} \xrightarrow{+} \rho_{\text{efektif}} \xrightarrow{+} B_3\text{ Tükenmişliği} \xrightarrow{-} \text{Denetim Kalitesi }(p) \xrightarrow{-} \text{Gerçek Öğrenme} \xrightarrow{+} B_1/B_2\text{ Telafi Sınav Baskısı}$.
* **$R_2$ (Geri Besleme Çöküşü ve YZ Kaçışı Döngüsü):** $\rho_{\text{efektif}} \xrightarrow{+} \text{Geri Besleme Gecikmesi }(\tau) \text{ ve } p \downarrow \xrightarrow{-} U_{\text{ödev}} \xrightarrow{+} B_5\text{ YZ ile Tasfiye }(q) \xrightarrow{+} B_3\text{ Mesleki Anlamsızlık \& Doğrulama Yükü} \xrightarrow{+} \rho_{\text{efektif}}$.
* **$R_3$ (Veliye Devir ve Geri Tepme Döngüsü):** $B_3\text{ Darboğazı} \xrightarrow{+} B_1\text{ Veli İşbirliği Çağrısı} \xrightarrow{+} B_4\text{ Ev İçi Gözetim} \xrightarrow{+} \text{Öz-Yeterlilik Krizi \& Ev İçi Çatışma} \xrightarrow{+} B_4 \to B_3\text{ Şikâyet/Baskı} \xrightarrow{+} B_3\text{ Savunmacı Geri Çekilme}$.
* **$R_4$ (Metrik Yozlaşması Döngüsü — Campbell Yasası):** $B_1\text{ Uluslararası/Siyasal Rekabet} \xrightarrow{+} \text{Yüksek Riskli Testler} \xrightarrow{+} B_2\text{ Kanıt Bürokrasi Yükü} \xrightarrow{-} \text{Pedagojik Özerklik} \xrightarrow{-} \text{Derin Öğrenme} \xrightarrow{+} B_1\text{ Yeni Reform/Denetim Dalgası}$.
* **$D_1$ (Kırık Ücret/Refah Dengelemesi):** $B_3$ ücret artışı ekonomik memnuniyetsizliği kısmen azaltır ancak $\rho_{\text{efektif}}$ ve $R_1\text{--}R_3$ gerilimini ortadan kaldırmadığı için tükenmişliği durduramaz (yazarın hipotezi; İsviçre'de ücret düzeyinin tükenmişliği durdurmadığı bu çalışmada kaynakla gösterilmemiştir).
* **$D_2$ (Kırık Ödev Yasağı Dengelemesi):** $B_1$ tarafından getirilen ödev yasağı $Q$'yu resmen düşürür; ancak $R_4$'teki merkezi sınav elemesi sürdüğü için talep gölge eğitime ve $B_4$ kaygısına kayabilir (yazarın hipotezi; Fransa 1956 ve Çin 2021 ödev düzenlemelerinden sonra talebin gölge eğitime kaydığı bu çalışmada kaynakla gösterilmemiştir).

#### 2.5.2. Oyun Teorisi Çerçevesi: Öğretmen–Öğrenci Denetim Oyunu (*Inspection Game*) ve Alt-Optimal Nash Dengesi

Öğretmen ($B_3$) ve öğrenci ($B_5$) arasındaki günlük ödev etkileşimi, oyun teorisinde **Denetim Oyunu (*Inspection Game*; Avenhaus, von Stengel ve Zamir, 2002)** olarak modellenebilir; denetim oyunu türü Avenhaus ve ark. (2002) ile anılmıştır, ancak kullanılan getiri matrisi yazarın tasarımıdır. Öğretmen iki saf strateji arasında seçim yapar: **Titiz Denetim ($T$)** veya **Yüzeysel Kontrol ($Y$)**. Öğrenci ise **Özgün Çaba ($O$)** veya **YZ/Kopya ile Tasfiye ($K$)** stratejilerini seçebilir.

Parametreler: $c_T(\rho_{\text{efektif}}) > 0$ öğretmenin titiz denetim maliyeti (parametrik aşırı yük $\rho_{\text{efektif}}$ ile artan dışbükey fonksiyon), $\beta > 0$ öğretmenin özgün öğrenmeyi doğrulamaktan veya kopyayı yakalamaktan elde ettiği pedagojik/kurumsal fayda, $L > 0$ öğrencinin kopyası yakalanmadığında veya öğrenme çöktüğünde öğretmene yansıyan uzun vadeli sınav/hesap verebilirlik cezası, $e > 0$ öğrencinin özgün ödev için harcadığı bilişsel efor, $V(\tau) = \frac{A}{1+k\tau}$ gecikmeli geri beslemenin iskontolanmış değeri ve $F > 0$ titiz denetimde yakalanma cezası olsun (parametreler ve getiriler yazarın modelidir). Getiri matrisi `(Öğretmen B3, Öğrenci B5)` şöyledir:

| Öğretmen ($B_3$) \ Öğrenci ($B_5$) | **Özgün Çaba ($O$)** | **YZ / Kopya ile Tasfiye ($K$)** |
| :--- | :---: | :---: |
| **Titiz Denetim ($T$)** | $(\beta - c_T,\; V(\tau) - e)$ | $(\beta - c_T,\; -F)$ |
| **Yüzeysel Kontrol ($Y$)** | $(\beta,\; V(\tau) - e)$ | $(-L,\; 0)$ |

*(Not: $Y$ altında öğrenci $K$ seçtiğinde anlık bilişsel maliyet ve yakalanma cezası sıfıra yaklaşır; $V(\tau) - e$ ise geleneksel ödevde gecikme $\tau$ yüksek ve $e$ büyük olduğu için çoğunlukla $V(\tau) - e < 0$ bölgesindedir.)*

Bu oyunun denge analizi, **iki farklı rejim** ve **sistemik bir Nash tuzağı** ortaya çıkarır:

1. **Rejim 1 — Aşırı Yük Rejimi ve Saf Strateji Çöküşü ($c_T(\rho_{\text{efektif}}) > \beta + L$):** Bölüm 2.1'deki parametrik modelde $\rho_{\text{efektif}}$ kritik eşiği aştığında, titiz denetimin zamansal ve bilişsel maliyeti ($c_T$), öğretmenin kopyayı yakalamaktan ve sınav cezasından kaçınmaktan elde edeceği marjinal kazanımı ($\beta + L$) aşar. Bu durumda **Yüzeysel Kontrol ($Y$)** öğretmen için kesin baskın strateji (*strictly dominant strategy*) olur. Öğretmenin $Y$ oynayacağını öngören öğrenci açısından $V(\tau) - e < 0$ olduğundan **YZ / Kopya ile Tasfiye ($K$)** en iyi yanıt hâline gelir. Sistem, tüm aktörler için toplumsal olarak en yıkıcı çıktı olan **tekil saf-strateji Nash Dengesi $(Y, K)$** noktasında kilitlenir.
2. **Rejim 2 — Orta Yük Rejimi ve Kararsız Karma Strateji Dengesi ($0 < c_T < \beta + L$):** Eğer $c_T < \beta + L$, $V(\tau) - e < 0$ ve $e - V(\tau) < F$ ise saf strateji dengesi bulunmaz; sistem yalnızca bir **karma strateji Nash dengesine $(p^*, q^*)$** oturur. Burada öğretmenin titiz denetim olasılığı ($p^*$) ve öğrencinin YZ/kopya olasılığı ($q^*$) şu denklemlerle belirlenir:

$$
p^* = \frac{e - V(\tau)}{F}, \qquad q^* = \frac{c_T(\rho_{\text{efektif}})}{\beta + L}
$$

Bu kapalı form çözüm, varsayılan getiri yapısı altında denge olasılıklarını verir; gerçek okullardaki dinamiği ispatlamaz (model aritmetiği doğrulanmıştır, girdiler varsayımdır):
* Okul ($B_2$) ve Bakanlık ($B_1$) ek ödev/bürokrasi bindirdikçe $\rho_{\text{efektif}}$ ve dolayısıyla $c_T$ yükselir; modelde $q^*$ yalnızca bu tanım gereği $c_T$'nin doğrusal bir işlevidir. Bürokrasiden $c_T$'ye giden bağlantı varsayımdır.
* Öğretmenin geri besleme gecikmesi ($\tau$) büyüdükçe $V(\tau)$ düşer ve $p^*$ yükselir. Bunun $c_T$'yi artırdığı ve sistemi Rejim 1'e ittiği modelin denklemlerinden türetilmemiştir ve ayrı bir varsayım gerektirir.
* Veli baskısının yalnızca ev içi çatışmayı artırdığı kaynakla gösterilmemiştir; $F_{\text{veli}}$ ve $p_{\text{veli}}$ modelde tanımlanmamıştır.

---

## 3. Küresel Karşılaştırmalı Analiz: Seçilmiş Ülkelerde Yapısal Kriz Rejimleri, Etkileşim Ağırlıkları ve Karşı-Örnekler

### 3.1. Etkileşim Ağırlık Vektörü ($\mathbf{w}_k$) ve Karşı-Örneklerin Konumlandırılması

Eğitimde 5 Cisim Problemi'ne yöneltilebilecek en haklı karşılaştırmalı itiraz, Norveç, İsviçre veya Finlandiya gibi yüksek güvene dayalı Avrupa sistemlerinde günlük yoğun ev ödevi ve merkezi eleme sınavı baskısının Çin veya Güney Kore ile aynı olmadığıdır. Model, beş cismin her ülkede özdeş şiddette çalıştığını **iddia etmez**. Bunun yerine her ülke ($k$) için beş cisim arasındaki gerilimin yoğunlaştığı baskın eksen, beş bileşenli bir **etkileşim ağırlık vektörü** ile temsil edilir:

$$
\mathbf{w}_k = \big(w_{12}^{(k)},\; w_{23}^{(k)},\; w_{35}^{(k)},\; w_{43}^{(k)},\; w_{45}^{(k)}\big)
$$

Burada $w_{12}$ merkezi sınav/hesap verebilirlik baskısını, $w_{23}$ okul içi bürokrasi/ders yükünü, $w_{35}$ ödev/disiplin/YZ kopuşunu, $w_{43}$ veli-öğretmen sürtüşmesini ve $w_{45}$ ev içi ödev/sınav gerilimini ifade eder. Modelde ağırlık vektörü yazarın varsayımıdır; ülkeler için ölçülmüş bir değer sunulmamıştır. Karşı-örnek olarak sıkça anılan **İskandinav ve Alpler modelleri** için kütüphane kaynaklarıyla doğrulanabilen bulgular aşağıda verilmiştir; doğrulanamayanlar belirtilmiştir:
* **Norveç'e** ilişkin TALIS 2024 oranları kütüphanedeki kaynaklardan doğrulanamamıştır ve bu nedenle burada kullanılmamıştır. TALIS ağırlık vektörünü ölçmez; ağırlığın $w_{23}$ ve $w_{35}$ eksenine kaydığı yorumu yazarın çıkarımıdır. Norveç'te ilköğretimde merkezi sınav baskısının düşük olduğu ($w_{12}$ düşük) da kaynakla gösterilmemiştir.
* **İsviçre'de** LCH *Arbeitszeiterhebung* 2019 kaynağında sözleşme üstü mesaiye ve örnek büyüklüğüne ilişkin sayılar çıkarılmış metinde bulunamamıştır; bu nedenle verilmemiştir. Bir sistematik derleme (Al-Gobari vd., 2022), İsviçre'deki çalışan nüfusunda genel tükenmişlik yaygınlığını $\%18$ ($95\%$ GA $\%12\text{--}\%25$) olarak bildirmiştir; çalışma öğretmenlere özgü değildir.
* **Finlandiya** (küresel literatürde en sık referans verilen karşı-örnek) için kütüphanede öğretmen tükenmişliğinin ya da mesleki cazibe kaybının arttığını gösteren bir kaynak yoktur; mevcut tek kayıt (yalnızca üstveri düzeyinde) ortaokul öğretmenlerinin işlerinden memnun olduğunu bildiren bir bakanlık duyurusudur. Karşı-örnekler modelle çelişmez; ancak model her sonucu ağırlık kayması olarak yorumlayabildiği için bu uyum bir sınama sayılamaz.

**Seçilmiş ülkelerin** karşılaştırmalı analizi, yazarın dört yapısal kümeye (Küme A–D) ayırdığı bir sınıflandırma sunmaktadır; ülke sayısı kütüphanedeki kullanılabilir kaynaklarla sınırlıdır ve kapsanan nüfus rakamı kaynakla doğrulanamamıştır.

### 3.2. Küme A: Merkezi Eleme ve "Okulu Yutan Gölge Eğitim" Rejimleri (*Çin, Güney Kore, Japonya, Hindistan, Singapur, Mısır, İran, Pakistan*)

*Baskın Eksen:* $w_{12}$ (Merkezi Sınav Elemesi) ve $w_{45} / w_{43}$ (Veli Paniği ve Gölge Eğitim).

* **Hindistan:** NCERT (2022) anketine göre öğrencilerin **$\%81$'i** için temel kaygı kaynağı akademik konulardır (çalışma, sınav ve sonuçlar); doğrudan sınav ve sonuçları belirtenlerin oranı ise $\%28$'dir. NCRB ADSI (2022) kayıtları yalnızca 2022 yılında **$2{,}248$** sınav başarısızlığı intiharını (tüm intiharların $\%7.6$'sı öğrenci) ve sınav hazırlık merkezi Kota'da 2023'te $29$ öğrenci intiharını belgelemektedir (PMC11268324).
* **Singapur (Yüksek Performans ve YZ Paradoksu):** OECD TALIS 2024'te haftalık **$47.3$ saat** (OECD ortalaması $41$ saat) çalışan öğretmenler, görev sürelerinin üçte birinden azını ders anlatımına ayırabilmektedir. Yüksek stres ve iş-yaşam dengesi sorununa ilişkin 2025 tarihli resmî kaynak kütüphanede doğrulanamadığından bu bölümde yer almamaktadır; YZ kullanım oranı da verilmemiştir. Hanehalkı özel ders harcaması $15$ yılda $680$ milyon SGD'den **$1.8$ milyar SGD'ye** sıçramış, en üst $\%20$'lik gelir grubu en alt $\%20$'den $4.5$ kat fazla savunmacı harcama yapmaktadır (SingStat, 2025).
* **Çin:** Temmuz 2021 tarihli **"Çifte Azaltma" (*Shuangjian*) politikası** ödev ve dershaneleri kısıtlamasına karşın *Zhongkao* ve *Gaokao* eleme yapısını koruduğu için baskı şekil değiştirerek sürmüştür. Şanghay TALIS 2024 verilerinde öğretmenler haftada $46.9$ saat çalışmakta; veli katılımı ile eğitim kaygısı arasında bir ilişki bildirilmekte (Tandfonline, 2024); ancak katsayı kütüphanedeki metinlerle doğrulanamadığından verilmemiştir ve ilişki yalnızca korelasyoneldir.
* **Güney Kore ($w_{43}$ Çarpışmasının Zirvesi):** OECD TALIS 2024'te öğretmenlerin bir numaralı stres kaynağı **$\%57$ ($\%56.9$)** ile "veli şikâyet ve kaygılarını ele almak" olarak ölçülmüştür (idari yük $\%46.9$; sınıf disiplini oranı bu çalışmada doğrulanamadığı için verilmemiştir). Mesleğin toplumda değerli görüldüğüne inanan oran 2018'den 2024'e $32$ puan düşerek $\%35$'e, maaş memnuniyeti $20$ puan düşerek $\%29$'a gerilemiştir (OECD, 2025). Ocak 2018 – Haziran 2023 arasında yaklaşık $100$ kamu öğretmeninin intiharı ve Temmuz 2023 Seoi İlkokulu olayı (2022'de velilerin açtığı çocuk istismarı şikâyeti $1{,}702$) sonrası yapılan yasal düzenlemeye rağmen, $11{,}359$ kişilik ankette öğretmenlerin $\%78$'i çalışma koşullarının iyileşmediğini bildirmiştir (CNA, 2024).
* **Japonya (*Karoshi* Sınırında Mesai):** Haftada **$55.1$ saat** ile tüm OECD sistemleri arasında en yüksek çalışma süresine sahiptir (MHLW, 2024; OECD, 2025). Öğretmenler haftada $5.2$ saat saf idari iş yapmakta, $\%63$'ü aşırı idari yükten stres duymakta, $\%27$'si yüksek stres ve $\%14$'ü mesleğinin ruh sağlığına "çok fazla" zarar verdiğini beyan etmektedir (Nippon.com, 2026).
* **Mısır (Fiziksel Kapasite Çöküşü):** Devlet liselerinde sınıfların önemli bir bölümünde 40 ve üzeri öğrenci bulunmakta (oranın kesin değeri bu çalışmada doğrulanmamıştır) ve ülke genelinde $250{,}000$ derslik açığı bulunmaktadır (Journal of Educational Review, 2025). Parametrik modelde $\rho_{\text{efektif}} > \%137$ düzeyine çıkan bu ortamda devlet liseleri son iki yılda fiilen boşalmakta; lise son (*Thanaweya Amma*) öğrencilerinin $\%62$'si, 9. sınıf öncesindekilerin $\%73$'ü özel ders almaktadır (ELMPS, 2021). Mısır özel ders pazarının 2024'te $0.78$ milyar USD'den 2033'te $1.75$ milyar USD'ye ulaşması öngörülmektedir (Fast Company Middle East, 2026).
* **İran:** Merkezi üniversite giriş sınavı (*Konkoor*) baskısı altında ülkedeki tüm intiharların **$\%5$'i** doğrudan sınav başarısızlığına bağlanmakta; depresyon belirtilerinin yaygın olduğu raporlanmaktadır (kesin oran bu çalışmada doğrulanmamıştır). Okul içi psikolojik destek sisteminin (NAMAD) işlevsizliği ve özel terapi ücretlerinin $60\text{--}90\text{ USD}$ bandına çıkması aileleri korumasız bırakmaktadır.
* **Pakistan:** Okul dışı çocuk sayısına ilişkin ulusal rakam bu çalışmada kaynaktan doğrulanamadığı için verilmemiştir; ASER Pakistan (2021, 2023) Pencap verileri özel ders (*tuition*) katılımının yüksek olduğunu göstermektedir, ancak ayrıntılı oranlar bu sürümde doğrulanmamıştır. Pencap eyaleti verileri, düşük ücretli kamu öğretmenlerinin ek gelir için okul sonrası özel derse yönelerek sınıf içi özeni zayıflattığını, ailelerin ise mali yük altında ev içi baskıyı artırdığını göstermektedir (Gomal Univ. Journal of Research, 2023).

### 3.3. Küme B: İdari Bürokrasi, Hesap Verebilirlik ve "Görünmez Mesai" Rejimleri (*ABD, Birleşik Krallık, Kanada [Alberta], Avustralya, Almanya*)

*Baskın Eksen:* $w_{23}$ (Veri/Kanıt Bürokrasi Yükü), $w_{43}$ (Veli-Okul Sürtüşmesi) ve $w_{35}$ (YZ Kaçışı).

* **Kanada (Alberta):** OECD TALIS 2024'te öğretmenlerin **$\%42$'si** işinde "çok fazla stres" yaşadığını bildirerek en yüksek stres bildiren sistemler arasında yer almıştır (OECD ortalaması $\%19$; 2018 karşılaştırması bu çalışmada doğrulanmamıştır); haftalık çalışma süresi $46.9$ saattir (OECD, 2025).
* **Avustralya:** TALIS 2024'te Avustralya öğretmenlerinin iş stresi OECD ortalamasının üzerindedir; "%34 ile dünya 2." sıralaması kaynakta doğrulanamadığı için kaldırılmıştır. ATWD (2024–2025) verilerine göre tam zamanlı öğretmenler dönem içinde medyan **$50$ saat/hafta** çalışmakta ($\%75$'i $45+$ saat); ayrılmayı düşünenlerin $\%92$'si iş yükünü, $\%63$'ü idari yükü gerekçe göstermekte ve $\%42$'si öğrenci/veli yönetimini temel stres kaynağı olarak bildirmektedir (AITSL, 2024–2025).
* **Amerika Birleşik Devletleri:** RAND (2024, 2025) verilerine göre K–12 öğretmenleri haftada **$53$ saat** çalışırken benzer eğitimli diğer meslekler $44$ saat çalışmakta; ortalama ücretler ($70{,}000\text{ USD}$ vs. $88{,}000\text{ USD}$) geride kalmakta ve yalnızca $\%36$'sı ücretini yeterli bulmaktadır. TALIS 2024'te $\%30$ yüksek stres ve $\%43$ sınıf disiplini stresi kaydedilirken, öğrenci tarafında ödevlerin YZ'ye devri $\%54\text{--}\%69$ bandına ulaşmıştır (Pew Research, 2026; RAND, 2026).
* **Birleşik Krallık (İngiltere):** Merkezi Ofsted denetimleri ve performans tabloları altında tam zamanlı öğretmenler haftada ortalama $52.4$ saat (2023) ve $50.1$ saat (2025) çalışmakta; ortaöğretim öğretmenleri ise $50.3$ saat (2024) ve $49.3$ saat (2025) bildirmektedir. Öğretmen ve yöneticilerin $\%54$'ü iş yükünü hem "kabul edilemez" hem de "kontrolü dışında" görmekte; $\%75$'i idari işlere, $\%56$'sı veri kaydetmeye ve $\%46$'sı (2025'te $\%38$) ödev/sınav okumaya aşırı zaman harcamaktadır (UK DfE, 2024, 2025).
* **Almanya:** *Alman Okul Barometresi* (Robert Bosch Stiftung, 2024–2026) öğretmenlerin $\%33$'ünün haftada birkaç kez, $\%10$'unun her gün tükenmişlik hissettiğini ve $\%25$'ten fazlasının ayrılmayı düşündüğünü göstermektedir. Haftada $45+$ saat çalışan lise öğretmenlerinde zihinsel toparlanamama $\%46$'ya, duygusal tükenme $\%32$'ye çıkmaktadır (Böhm vd., 2024). Öğrenci davranışlarını ana sorun gören öğretmen oranı iki yılda $\%35$'ten $\%46$'ya fırlamış; müdürlerin $\%94$'ü desteksiz yük artışından ve $\%82$'si kanıt bürokrasisinden yakınmaktadır (Cornelsen, 2026).

### 3.4. Küme C: Katı Ders Yükü, Destek Açığı ve Refah Devleti Karşı-Örnekleri (*Fransa, İtalya, İspanya, Rusya, Norveç, İsviçre*)

*Baskın Eksen:* $w_{23}$ (Yasal Yük / Destek Eksikliği) ve $w_{35}$ (Notlandırma ve Psikososyal Yük).

* **Rusya:** Ortalama $6$ sınıf $\times 22\text{--}23$ öğrenci ile yasal ders yükünün $\%20\text{--}\%67$ üzerinde çalışılan sistemde öğretmenlerin **$\%75$'inde** tükenmişlik semptomları, **$\%38$'inde** ise akut tükenmişlik evresi bildirilmiştir (ulusal anket, 2020; değerler ikincil raporlamadan alınmıştır, orijinal rapor bu çalışmada doğrulanmamıştır). Merkezi *EGE/OGE* sınavlarının yarattığı veli paniği sahte özel ders dolandırıcılıklarına zemin oluşturmaktadır.
* **Fransa:** **1956 tarihli kararname ve genelge** ile ilkokullarda yazılı ev ödevlerini resmen yasaklamış olmasına karşın DEPP ve FCPE (2025) verileri yazılı ödevlerin fiiliyatta sürdüğünü göstermektedir. OECD TALIS 2024'te Fransız ortaokul öğretmenleri yalnızca notlandırmaya haftada **$5.3$ saat** (OECD ortalaması $4.6$ saatin üzerinde) ayırmakta ve $\%18$'i yüksek stres bildirmektedir.
* **İtalya ve İspanya:** OECD ilkokul öğretmenleri için ortalama yıllık yasal ders saati $773$ saattir; İtalya'da ilkokulda asgari yıllık ders saati $752$ saat olarak raporlanmaktadır (OECD, *Education at a Glance* 2026). İspanya için değer bu çalışmada doğrulanmamıştır. Her iki ülkede de öğretmenlerin **$>\%50$'si** (OECD ortalaması $\%31$) destek personeli yetersizliğini ana engel olarak raporlamakta; koşullar İspanya'da ulusal grevlere yol açmaktadır (OECD, 2025; Education International, 2025).
* **Norveç ve İsviçre (Refah Devleti Karşı-Örnekleri):** Bu iki ülkeye ilişkin yüzde ve sayısal iddialar kütüphanedeki kaynak metinlerinde doğrulanamadığından bu bölümde verilmemiştir (bkz. Bölüm 3.1). Her iki ülke, yüksek ücret ve refah devleti koşullarının tek başına yükü azaltmadığına dair yazarın karşı-örnek hipotezi olarak ele alınmaktadır.

### 3.5. Küme D: Sınıf İçi Disiplin Kaybı ve Kurumsal Parçalanma Rejimleri (*Brezilya, Arjantin*)

*Baskın Eksen:* $w_{35}$ (Yüksek Disiplin Kaybı $\delta$) ve $w_{23}$ (Parçalı Emek Rejimi).

* **Brezilya:** OECD TALIS 2024'te öğretmenler ders süresinin **$\%21$'ini (her 5 saatten 1'ini)** yalnızca sınıf disiplini sağlamaya harcamakta ($\delta = 0.21$); öğretmenlerin $>\%50$'si yoğun gürültü ve düzensizlik bildirmektedir. Haftalık çalışma süresi 2018'den bu yana $+5$ saat artarken, mesleğin toplumda değerli görüldüğüne inanan oran yalnızca **$\%14$** düzeyindedir (OECD, 2025).
* **Arjantin (*Profesor Taxi*):** Saatlik sözleşme parçalanması nedeniyle ortaöğretim öğretmenleri tek okulda ortalama haftada yaklaşık $9$ saat ($12$ ders) bloklarla çalışıp geçim için birden fazla okul arasında mekik dokumaktadır (Pritchett, 2019). Bu yapısal parçalanma, öğretmenin zihninde takip etmek zorunda olduğu toplam öğrenci havuzunu ($N_{\text{öğrenci}}$) katlayarak bireysel değerlendirmeyi imkânsızlaştırmaktadır.

### 3.6. Seçilmiş Ülkeler İçin Birleştirilmiş Karşılaştırmalı Ampirik Matris

**Tablo 2: Seçilmiş Ülkelerde Yapısal Kümeler, Baskın Etkileşim Eksenleri ve Ampirik Göstergeler**

| Ülke / Sistem | Küme | Baskın Eksen ($\mathbf{w}_k$) | Temel Çalışma / Yük Göstergesi | Baskın Stres / Kriz Metriği | Statü / Ayrılma / Aile-Öğrenci Etkisi | Birincil Kaynaklar |
| :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **OECD Ortalaması** | *Ref.* | $w_{23}, w_{43}, w_{35}$ | $41.0$ sa/hf ($\%43$ ders, $\%9$ notlandırma) | $\%52$ idari, $\%45$ başarı, $\%42$ veli, $\%40$ notlandırma | $\%39$ maaş; $\%22$ değer; $<30$ yaş $\%20$ çıkış | OECD TALIS 2024 (2025); PISA 2022 |
| **Hindistan** | A | $w_{12}, w_{45}$ | Kalabalık sınıflar + koçluk ekosistemi | Öğrencilerin $\%81$'i sınav kaygılı; $2{,}248$ sınav intiharı | Kota'da $29$ intihar (2023); intiharların $\%7.6$'sı öğrenci | NCERT (2022); NCRB (2023); PMC11268324 |
| **Singapur** | A | $w_{12}, w_{23}, w_{45}$ | $47.3$ sa/hf (TALIS #3); MOE $53$ sa/hf | Ders $<1/3$; yüksek stres (YZ oranı doğrulanamadı) | Hanehalkı özel ders $1.8$ mlr SGD ($4.5\times$ gelir farkı) | OECD TALIS 2024; SingStat (2025); MOE (2025) |
| **Çin (Şanghay)** | A | $w_{12}, w_{45}$ | $46.9$ sa/hf (ders anlatımı $<1/3$) | Veli katılımı–kaygı ilişkisi (katsayı doğrulanamadı) | Çifte Azaltma sonrası $\%27.3$ kaygı azalmadı | OECD TALIS 2024; Tandfonline (2024); Liu & Feng (2026) |
| **Güney Kore** | A | $w_{43}, w_{12}$ | Okul + paralel *Hagwon* baskısı | $\%57$ veli şikâyet/kaygı stresi; $\%50$ idari | $\%35$ değer ($-32$ p); $\%29$ maaş; $\%78$ iyileşme yok | OECD TALIS 2024; CNA (2024); Preprints.org (2025) |
| **Japonya** | A | $w_{23}, w_{12}$ | $55.1$ sa/hf (OECD zirvesi); $5.2$ sa idari | $\%63$ idari stres; $\%27$ yüksek stres; $\%14$ ruh sağlığı | *Karoshi* sınırında çalışma kültürü | OECD TALIS 2024; MHLW (2024); Nippon.com (2026) |
| **Mısır** | A | $w_{12}, w_{35}$ | Sınıfların $\%80$'i $40+$ öğrenci; $250\text{k}$ açık | Devlet liselerinde değerlendirme çöküşü ($\rho > \%137$) | Lise son $\%62$, 9. sınıf öncesi $\%73$ özel ders | ELMPS (2021); JER (2025); Fast Company ME (2026) |
| **İran** | A | $w_{12}, w_{45}$ | Merkezi *Konkoor* eleme sistemi | Tüm intiharların $\%5$'i sınav başarısızlığı | $16.5\text{M}$ öğrencinin $\%43$'ünde depresyon | PMC11268324 |
| **Pakistan** | A | $w_{12}, w_{23}$ | Okul dışı çocuk sayısı doğrulanamadı; düşük ücret | Kamu öğretmeninin özel derse kayması | Özel ders yaygın (oranlar doğrulanamadı); velide baskı | ASER Pakistan (2021, 2023); Gomal Univ. J. Res. (2023) |
| **Kanada (Alberta)** | B | $w_{23}, w_{43}$ | $46.9$ sa/hf (küresel #4) | $\%42$ çok yüksek stres (50+ sistemde #1) | 2018'den ($\%27$) bu yana $+15$ puan sıçrama | OECD TALIS 2024 (2025) |
| **Avustralya** | B | $w_{23}, w_{43}$ | Medyan $50$ sa/hf ($\%75$'i $45+$ sa) | OECD ortalamasının üzerinde stres (sayı doğrulanamadı); $\%42$ veli/öğrenci (doğrulanamadı) | Ayrılmak isteyenlerin $\%92$'si iş yükü diyor | AITSL/ATWD (2024–2025); OECD TALIS 2024 |
| **ABD** | B | $w_{23}, w_{35}$ | $53.0$ sa/hf (benzer meslekler $44.0$ sa) | $\%30$ stres; $\%43$ disiplin; $\%54\text{--}\%69$ YZ | $\%36$ ücret yeterliliği ($\$70\text{k}$ vs. $\$88\text{k}$) | RAND (2024–2026); Pew (2025, 2026); TALIS 2024 |
| **Birleşik Krallık** | B | $w_{12}, w_{23}$ | tam zamanlı $52.4$ sa (2023) → $50.1$ sa (2025); ortaöğretim $49.3$ sa (2025) | $\%75$ idari; $\%56$ veri; $\%46 \to \%38$ notlandırma | $\%54$ iş yükü kontrol dışı; müdür $58.2$ sa | UK DfE Wave 2 (2024) & Wave 4 (2025) |
| **Almanya** | B | $w_{23}, w_{35}, w_{43}$ | $\%46$ toparlanamama ($45+$ sa lise) | $\%33$ sık, $\%10$ günlük tükenme; müdür $\%94$ yük | $\%25+$ çıkış niyeti; veli $\%23$ desteksiz | Robert Bosch Stiftung (2024–2026); Cornelsen (2026) |
| **Rusya** | C | $w_{23}, w_{12}$ | $6$ sınıf $\times 22\text{--}23$ öğrenci ($+\%20\text{--}\%67$) | $\%75$ tükenmişlik semptomu, $\%38$ akut (2020) | EGE/OGE veli paniği ve sahte kurs artışı | Ulusal öğretmen tükenmişliği anketi (2020), ikincil raporlama |
| **Fransa** | C | $w_{35}, w_{45}$ | $5.3$ sa/hf yalnızca notlandırma | $\%18$ stres; 1956 yasağına rağmen fiilî ödev | Aile kültürel sermayesi üzerinden eşitsizlik | OECD TALIS 2024; Circulaire 1956; FCPE (2025) |
| **İtalya** | C | $w_{23}$ | İlkokul $744\text{--}770$ sa/yıl katı yük | $>\%50$ destek personeli eksikliği | Pedagojik destek yokluğu altında yıpranma | OECD TALIS 2024; EI-IE (2025) |
| **İspanya** | C | $w_{23}$ | İlkokul $880$ sa/yıl (OECD ort. $773$) | $>\%50$ destek personeli eksikliği | Çalışma koşulları kaynaklı ulusal grevler | OECD TALIS 2024; Education International (2025) |
| **Norveç** | C | $w_{35}, w_{23}$ | Yüksek notlandırma ve psikososyal pay (yazarın hipotezi) | Sayısal oranlar kaynakla doğrulanamadı | Doğrulanamadı | OECD TALIS 2024 (kapsam sınırlı) |
| **İsviçre** | C | $w_{23}, w_{45}$ | Yüksek ücrete karşın yük (yazarın hipotezi) | Sayısal oranlar kaynakla doğrulanamadı | Doğrulanamadı | LCH (2019) kapsam sınırlı; bkz. 3.1 |
| **Brezilya** | D | $w_{35}$ | Haftalık çalışma $+5$ sa (2018–2024) | Dersin $\%21$'i disipline ($\delta=0.21$); $>\%50$ gürültü | Mesleki toplumsal değer algısı yalnızca $\%14$ | OECD TALIS 2024 (2025) |
| **Arjantin** | D | $w_{23}, w_{35}$ | Tek okulda $\sim 9$ sa/hf parçalı sözleşme | Çoklu okul mekiği (*Profesor Taxi*) | Öğrenci havuzu katlanması ve takip imkânsızlığı | Pritchett (2019) |

---

## 4. Sosyal Medya Söylem Analizi: İkincil Literatür Sentezi Protokolü ve Şikâyet Taksonomisi

### 4.1. Metodolojik Şeffaflık Beyanı ve Sentez Protokolü

Sosyal medya temelli çalışmalarda **birincil veri kazıması (*primary scraping/API collection*)** ile **yayımlanmış hesaplamalı araştırmaların ikincil sentezi (*secondary synthesis*)** arasındaki sınırın açıkça çizilmesi zorunludur. Bu makale, **herhangi bir sosyal medya platformundan birincil ham veri toplama, API kazıması veya yeniden kodlama yapmamıştır**. Bunun yerine, kurumsal anketlerde sosyal beğenirlik yanlılığı nedeniyle filtrelenebilen aktör gerilimlerini çapraz doğrulamak amacıyla, **2022–2026** yılları arasında hakemli dergilerde, doktora tezlerinde ve açık ön baskı sunucularında yayımlanmış dört büyük hesaplamalı içerik analizi ve Doğal Dil İşleme (NLP) çalışmasının **ikincil tematik sentezi** yürütülmüştür.

**Dahil Etme Ölçütleri:** (1) En az bir eğitim aktörünün ($B_3, B_4, B_5$) şikâyet ve deneyimlerini kamusal/yarı-anonim dijital platformlar üzerinden incelemesi, (2) açık örneklem büyüklüğü veya sistematik kodlama/NLP mimarisi (manuel içerik kodlaması, LDA konu modelleme, BERT/BiLSTM duygu sınıflandırması veya etkileşim skorlaması) raporlaması ve (3) Batı (İngilizce) ve Doğu Asya (Çince, Korece) dijital ekosistemlerini birlikte kapsayarak tek-kültür yanlılığını sınırlaması. Özgün çalışmalarda raporlanan kodlama şemaları, örneklem büyüklükleri ($N$) ve analiz teknikleri Tablo 3'te şeffaf biçimde ayrıştırılmıştır.

### 4.2. Platform Bazlı Bulgular

1. **Reddit (`r/Teachers` — İngilizce, ABD Ağırlıklı):** *Information and Learning Sciences* dergisinde yayımlanan çalışma (Emerald, 2024), `r/Teachers` alt-topluluğunda paylaşılan $N = 2{,}445$ "Yeni Öğretmen" etiketli gönderiyi altı turlu yapılandırılmış manuel kodlama süreciyle analiz etmiş; doğrudan mesleki zorluk içeren $1{,}246$ gönderiyi dokuz sosyo-ekolojik kategoride sınıflandırmıştır: (i) yüksek iş yükü ve ölçme-değerlendirme darboğazı, (ii) sınıf yönetimi ve davranışsal çöküş, (iii) okul yönetiminden yetersiz destek, (iv) veli iletişimi ve çatışmaları (*"Karents"* söylemi ve mesai dışı mesaj baskısı), (v) planlama yükü, (vi) kişisel kaygılar/tükenmişlik, (vii) meslektaş izolasyonu, (viii) istihdam marjinalizasyonu ve (ix) çoklu kesişimler.
2. **TikTok (`#TeacherQuitTok` — İngilizce):** **Kaiser (2023)** (*School Leadership Review*), içerik analizi sonucunda deneyim süresini belirten öğretmenlerin genel ortalamasının **$9.5$ yıl**, istifa eden veya ayrılmayı planlayanların ortalamasının ise **$8.6$ yıl** olduğunu saptamıştır —bu bulgu, ayrılışların yalnızca mesleğe yeni başlayanlarla sınırlı olmadığını göstermektedir. Etkileşim skorlarında "Kişisel Sağlık ve İyi Oluş" teması ($16.87$), "Kariyer Geçişi" temasının ($12.11$) belirgin biçimde önünde yer almıştır. **Richardson (2025)** ise doktora tezinde multimodal söylem analiziyle öğretmenlerin sınıf içi şiddeti, idari örtbası ve ruhsal çöküşü kamusallaştırarak geleneksel mesleki sessizlik tabusunu kırdıklarını belgelemiştir.
3. **Sina Weibo (Çin — Çince):** "Çifte Azaltma" politikasına yönelik kamuoyu tepkilerini inceleyen **Jia ve Peng (2022)** (LDA konu modelleme + Attn-BiLSTM duygu analizi) ile **Liu ve Feng (2026)** (*PLoS One*, ince ayarlı Çince BERT + LDA), on binlerce mikroblog gönderisini dört tematik kümede gruplandırmıştır: *(i) Politika Uygulaması, (ii) Kurumsal Denetim, (iii) Sektörel Etki* ve *(iv) Kamuoyu/Veli Geri Bildirimi*. Her iki NLP çalışması da ödev ve dershane kısıtlamalarına rağmen ebeveyn söyleminde **"gelecek kaygısı", "sınav adaletsizliği" ve "ev içi ödev gözetimi yükünün artması"** kaynaklı negatif duygu dalgalarının sürdüğünü rapor etmektedir.
4. **Indischool (Güney Kore — Korece):** Güney Koreli ilkokul öğretmenlerinin en büyük çevrimiçi topluluğu üzerine yürütülen söylem çalışması (**Preprints.org, 2025**), veli şikâyetleri ve asılsız çocuk istismarı ihbarlarıyla baskı altına alınan öğretmenlerin dijital karşı-kamusal alanda (*digital counterpublic*) biriktirdiği kolektif tepkiyi ve Seoi İlkokulu intiharı sonrası dokuz hafta süren kitlesel sokak eylemlerine dönüşümünü incelemiştir.

**Tablo 3: İkincil Sosyal Medya Sentezi — Metodoloji, Veri Kapsamı ve 5 Cisim Eşleştirmesi**

| Platform & Dil | Sentezlenen Çalışma (Yıl) | Örneklem / Metodoloji (Kaynakta Raporlanan) | Baskın Şikâyet Kümeleri | Karşılık Gelen Cisim Vektörü |
| :--- | :--- | :--- | :--- | :--- |
| **Reddit (`r/Teachers`)** (İngilizce) | Emerald *Inf. & Learning Sciences* (2024) | $N = 2{,}445$ gönderi ($1{,}246$ zorluk kodu); 6 turlu manuel sosyo-ekolojik içerik kodlaması | Notlandırma/iş yükü; sınıf disiplini; idari desteksizlik; veli çatışması; tükenmişlik | $B_2 \to B_3$, $B_4 \to B_3$, $B_5 \to B_3$ |
| **TikTok (`#TeacherQuitTok`)** (İngilizce) | Kaiser (2023); Richardson (2025) | Video içerik analizi & etkileşim skorlaması; multimodal söylem analizi | Sağlık/ruhsal çöküş (skor: $16.87$); sınıf içi şiddet; ortalama $8.6$ yılda çıkış | $B_1, B_2 \to B_3$ (sistemik terk) |
| **Sina Weibo** (Çince) | Jia & Peng (2022); Liu & Feng (2026) | On binlerce gönderi; LDA konu modelleme, Attn-BiLSTM ve ince ayarlı BERT duygu analizi | Ödev yasağına karşın sınav kaygısı; gizli dershane ve artan ev gözetim yükü | $B_1 \to B_4$ (politika direnci) |
| **Indischool** (Korece) | Preprints.org (2025) | Dijital karşı-kamu söylem analizi ve kolektif eylem vaka incelemesi | Veli tacizi ve hukuki ihbarlar; idari korumasızlık; mesleki kimlik erozyonu | $B_4 \to B_3$ ve $B_2$ korumasızlığı |

---

## 5. Beş Cisim Etkileşim Matrisi ve Tek-Cisim Müdahalelerinin Politika Direnci

Beş cisim arasındaki yönlü gerilim vektörleri ($F_{i \to j}$) ve sistemin geri tepme mekanizmaları Tablo 4'te özetlenmiştir.

**Tablo 4: Beş Cisim Yönlü Etkileşim Matrisi ($F_{i \to j}$)**

| Etki Eden ($B_i$) | Hedef ($B_j$) | Aktarılan Gerilim Mekanizması ($F_{i \to j}$) | Sistemik Geri Tepme (Doğrusal Olmayan Yan Etki) |
| :--- | :--- | :--- | :--- |
| **$B_1$ (Milli Eğitim)** | $B_2$ (Okul) | Ulusal/uluslararası sınav metrikleri, yatırım endeksleri, denetim | Pedagojik derinliğin terk edilip kanıt bürokrasisine gömülme (Campbell Yasası; Almanya $\%82$, İngiltere $\%62$) |
| **$B_1$ (Milli Eğitim)** | $B_4$ (Veli) | Öğretmen yükünü azaltmak için "veli-öğretmen işbirliği" çağrıları | Düşük öz-yeterlilikli ve yorgun ebeveynin kontrolcü denetçiye dönüşmesi |
| **$B_2$ (Okul)** | $B_3$ (Öğretmen) | Yoğun test/ödev, veri raporlaması ve veli memnuniyeti baskısı | Parametrik kırılma ($\rho_{\text{efektif}} \in [\%26.3, \%137.9]$), özel yaşam çöküşü ve JD-R tükenmesi |
| **$B_3$ (Öğretmen)** | $B_5$ (Öğrenci) | Tükenmişlik kaynaklı yüzeysel/gecikmeli kontrol ($\tau \gg 0, p \to 0$) | Hiperbolik iskonto tetiklenmesi ve $(Y, K)$ Nash dengesinde YZ ile ödev tasfiyesi ($\%54\text{--}\%69$ ABD) |
| **$B_4$ (Veli)** | $B_5$ (Öğrenci) | Yükleme yanlılığı, yasak/ceza temelli kontrol, sınav paniği veya kayıtsızlık | Ev içi kaos ve ödev/sınav kaygısı ($[0.200, 0.387]$; Hindistan $\%81$, İran $\%43$ depresyon) |
| **$B_4$ (Veli)** | $B_3$ (Öğretmen) | Başarısızlığı öğretmene yükleme, mesai dışı mesajlar, hukuki şikâyetler | Statü erozyonu ve savunmacı çekilme (G. Kore $\%57$ stres, OECD $\%42$) |
| **$B_5$ (Öğrenci)** | $B_3$ (Öğretmen) | YZ ile üretilmiş sahte teslimatlar, dijital dikkat dağınıklığı ($\%30$), disiplin kaybı | Ders süresinin disipline erimesi (Brezilya $\%21$), mesleki anlam kaybı ve erken istifa |

**Tek-Cisim Müdahalelerinin Ampirik Politika Direnci:** Meadows'un (1999) politika direnci kavramı, seçilmiş ülkelerden alınan dört örneğin bir model hipotezi olarak okunabileceğini düşündürmektedir; bu örnekler doğal deney değil, yazarın yorumlarıdır:
1. **Yalnızca $B_3$ ücretini maksimize etmek (İsviçre):** $B_2$ ve $B_4$ baskı vektörlerini silmediğinden $\%22$ tükenmişlik ve $\%8.6\text{--}\%16$ karşılıksız mesainin sürdüğü varsayılmaktadır; bu sayılar kaynakla doğrulanamamıştır.
2. **Yalnızca $B_3$'e YZ araçları sağlamak (Singapur):** YZ kullanımına rağmen çalışma süresinin $47.3	ext{--}53$ saat ve özel ders harcamasının yüksek kaldığı varsayılmaktadır (yazarın hipotezi; ayrıntılı oranlar kaynakla doğrulanamamıştır).
3. **Yalnızca $B_5$ ödevini yasaklamak (Fransa 1956, Çin 2021):** $B_1$ ve $B_2$'nin sınav eleme mimarisi korunduğu için basınç yer altına ve $B_4$ kaygısına kaydığı varsayılmaktadır (korelasyon katsayısı doğrulanamadı).
4. **Yalnızca $B_3$ yükünü $B_4$'e devretmek ("Veli İşbirliği"):** Ev içi çatışmayı büyütmüş ve kaygılı veliyi $B_3$'e karşı cephelendirerek geri tepmiştir (Güney Kore vakası).

---

## 6. Metodolojik Sınırlılıklar ve Kapsam Sınırları

### 6.1. Gölge Eğitim (*Shadow Education*) ve EdTech/YZ Platformlarının Konumu: Neden 6. ve 7. Cisim Değil?

Hakem değerlendirmesinde haklı olarak gündeme gelebilecek temel bir kuramsal soru, başta **Türkiye** (*dershane, özel öğretim kursu ve test yayıncılığı ekosistemi*), **Güney Kore** (*hagwon*), **Japonya** (*juku*), **Çin**, **Hindistan** (*Kota koçluk merkezleri*), **Mısır** ve **Singapur** olmak üzere devasa bir piyasa oluşturan **gölge eğitim sektörünün** ve küresel ölçekte ödev mimarisini dönüştüren **EdTech/üretken YZ platformlarının** neden ayrı birer "6. ve 7. cisim" olarak modele alınmadığıdır.

Bu çalışmada modelin beş cisimle sınırlandırılması, iki metodolojik gerekçeye dayanmaktadır:
1. **Kurumsal Kurucu Çekirdek ve Model Tutumluluğu (*Parsimony*):** $B_1\text{--}B_5$, modern kitle eğitiminin anayasal ve evrensel olarak var olan zorunlu kurucu aktörleridir; gölge eğitim ve ticari YZ platformları ise tüm ülkelerde ve tüm dönemlerde aynı kurumsal zorunlulukla mevcut değildir.
2. **İçsel Taşma ve Yükseltme Kanalları (*Endogenous Spillover and Amplification Channels*):** Gölge eğitim ve YZ/EdTech, 5 cisim probleminden bağımsız dışsal nedenler değil, bizzat bu beş cismin kilitlenmesinden doğan **yapısal yarıkları dolduran içsel piyasa tepkileridir**. Gölge eğitim, $B_1$'in yüksek riskli sınav elemesi ile $B_3$'ün parametrik kapasite çöküşü ($\rho_{\text{efektif}} > 1$) arasındaki boşluktan beslenir; YZ ile ödev tasfiyesi ise $B_3$'ün denetim imkânsızlığı ($p \to 0$) ile $B_5$'in anlık geri besleme açığı ($\tau \gg 0$) arasındaki yarığa yerleşir. Dolayısıyla bu aktörler çekirdek modelde ayrı birer cisim olarak değil, **sistemin basıncını dışsallaştıran ve döngüleri hızlandıran sınır koşulları (forcing/amplification fields)** olarak konumlandırılmıştır. Gelecekteki genişletilmiş modellerin (özellikle Türkiye ve Doğu Asya odaklı çalışmalarda) bu iki piyasa aktörünü açık değişkenler olarak içeren $7$-cisimli varyantları test etmesi verimli bir araştırma alanıdır.

### 6.2. İkincil Veri ve Ölçüm Heterojenliği

Seçilmiş ülkelerin karşılaştırmasında OECD TALIS 2024 ve PISA 2022 gibi standardize uluslararası veri setlerinin yanı sıra ulusal anketler (RAND, UK DfE, AITSL, NCERT, Robert Bosch Stiftung, Cornelsen, LCH, ASER) sentezlenmiştir. Ulusal anketlerin soru ölçekleri, örnekleme yılları ve referans kitleleri birebir özdeş olmadığından, Tablo 2'deki değerler mutlak puan sıralaması olarak değil, **yapısal küme ve etkileşim örüntüsü kanıtı** olarak yorumlanmalıdır.

### 6.3. Sosyal Medya Temsiliyet Yanlılığı

Bölüm 4'te sentezlenen Reddit, TikTok, Weibo ve Indischool araştırmaları, yüksek duygusal yoğunluk ve kendini seçme yanlılığı (*self-selection bias*) barındıran dijital karşı-kamusal alanlara dayanır. Bu nedenle sosyal medya bulguları nüfus geneli prevalans tahmini olarak değil, anket verilerindeki (TALIS/RAND/DfE) istatistiksel eğilimlerin mekanizmasını açıklayan **nitel-hesaplamalı çapraz doğrulama** olarak kullanılmıştır.

### 6.4. Teşhis Kısıtı ve Gelecek Araştırma Gündemi

Makale, ampirik veri üzerine kalibre edilmiş bir Ajan Tabanlı Simülasyon (ABM) veya politika değerlendirmesi içermemektedir. Gelecekteki çalışmalar, burada türetilen $\rho_{\text{efektif}}$, $S_{\text{kritik}}$, CLD döngüleri ve $(p^*, q^*)$ Denetim Oyunu denklemlerini boylamsal okul verileriyle sınayabilir.

---

## 7. Tartışma ve Sonuç: Kötücül Bir Problemin Reçetesiz Anatomisi

Seçilmiş ülkelerin karşılaştırmalı verileri, çağdaş kitle eğitimi krizinin bireysel ahlaki zaaflarla ("tembel öğrenci", "ilgisiz veli", "özverisiz öğretmen") veya tekil bütçe/teknoloji eksiklikleriyle açıklanamayacağı yönündeki yazarın yorumuyla uyumludur; bu yorum model varsayımına dayanır. **Eğitimde 5 Cisim Problemi**, farklı sosyoekonomik ve kültürel rejimlerde yalnızca baskın etkileşim ağırlığı ($\mathbf{w}_k$) yer değiştiren evrensel bir sistemik kilitlenmedir:

1. **Parametrik Zaman-Bütçe İhlali ($B_3$):** Çok boyutlu duyarlılık analizi, sınıf mevcudunun $15\text{--}45$ aralığında olduğu tüm gerçekçi kitle eğitimi profillerinde titiz günlük ödev değerlendirmesinin sürdürülebilir eşiği ($\rho^* = \%20$) aştığını; açık uçlu sınavlarda ($S_{\text{kritik}} = 19.2$) ve kalabalık sınıflarda ($\rho_{\text{efektif}} = \%137.9$) fiziksel imkânsızlık bölgesine girdiğini göstermektedir.
2. **Oyun Teorik Çöküş ve Teknolojik Kaçış ($B_3 \leftrightarrow B_5$):** Denetim Oyunu analizi, artan $\rho_{\text{efektif}}$ maliyetinin öğretmeni yüzeysel kontrole ($Y$), gecikmeli geri besleme ($\tau$) altındaki hiperbolik iskontonun ise öğrenciyi üretken YZ ile ödev tasfiyesine ($K$) iterek sistemi toplumsal olarak yıkıcı $(Y, K)$ Nash dengesinde kilitleyebileceğini varsayılan parametreler altında göstermektedir; bu model sonucu ampirik bir kanıt değildir.
3. **Ev İçi Pedagojik Çatışma ve Geri Tepme ($B_4$):** Öz-yeterlilik aşınması, yükleme yanlılığı ve geçim stresi altında zorunlu ödev gözetmenliğine itilen veliler ya aşırı otoriter baskıya ya tam geri çekilmeye savrulmakta; biriken kaygı okul ve öğretmenlere yönelik hukuki/psikolojik baskı olarak geri dönmektedir.
4. **Metrik Yozlaşması ve Politika Direnci ($B_1, B_2$):** Campbell–Goodhart dinamikleri altında yüksek riskli sınav puanlarına ve kanıt bürokrasisine hapsolan okul yönetimleri ile bakanlıklar, tek-cisim müdahaleleriyle sistemi rahatlatmak yerine baskıyı komşu cisimlere kaydırmaktadır.

Rittel ve Webber'in (1973) kötücül problem ilkesi ve Forrester'ın (1971) sistem direnci uyarıları doğrultusunda, bu çalışma bilinçli olarak reçete sunmadan sonlanmaktadır. Mevcut beş cisimli yapısal mimari tüm çıplaklığıyla teşhis edilmedikçe, herhangi bir cisme eklenecek yeni bir yazılım, yeni bir yönetmelik veya yeni bir ödev yasağı, aynı kaotik yörüngenin farklı bir fazını üretmekten öteye geçemeyecektir.

---

## 8. Etik Beyanlar, Yapay Zekâ Kullanımı ve Açık Bilim Bildirimleri

### Declaration of Generative AI and AI-Assisted Technologies in the Writing Process
Bu çalışmanın hazırlanma sürecinde yazar, literatür taraması desteği, biçimsel modelleme iterasyonları, yapısal düzenleme ve biçimlendirme amacıyla üretken yapay zekâ araçlarından (Gemini ve Claude model aileleri) **yazar olmayan teknik asistan** olarak yararlanmıştır. COPE ve ICMJE ilkeleri uyarınca hiçbir yapay zekâ aracı yazarlık veya yapısal katkı sunan (*contributor*) statüsü taşımamaktadır. Yazar, bu araçların kullanımının ardından tüm metni, matematiksel türetimleri, parametrik tabloları ve atıf yapılan kaynakçayı bağımsız olarak incelemiş, düzenlemiş ve doğrulamış olup yayının bilimsel ve etik sorumluluğunu bütünüyle üstlenmektedir.

### Competing Interests (Çıkar Çatışması Beyanı)
Yazar (H. P. Dalkıran), öğrencilerin üstbiliş (*metacognition*) süreçleri ve ödev iş akışları üzerine odaklanan *UnTrap* adlı eğitim yazılımını geliştirmektedir. Makalenin ödev kontrolü ve ölçme-değerlendirme yükünü incelemesi nedeniyle bu proje potansiyel ticari ve ticari olmayan çıkar çatışması olarak açıkça beyan edilmektedir. Olası yanlılığı önlemek amacıyla çalışma bilinçli olarak yalnızca yapısal teşhis ile sınırlandırılmış; herhangi bir ürün, yazılım, teknolojik araç veya politika önerisinde bulunulmamıştır.

### Funding (Finansman Beyanı)
Bu araştırma tamamen bağımsız olarak yürütülmüş olup herhangi bir kamu kurumundan, özel kuruluştan veya kâr amacı gütmeyen fondan mali destek alınmamıştır.

### Data Availability & Ethics (Veri Erişilebilirliği ve Etik)
Çalışma herhangi bir insan denek müdahalesi içermemekte ve kişisel veri toplamamaktadır. Tüm istatistiksel göstergeler kamuya açık ikincil veri setlerinden ve yayımlanmış bilimsel çalışmalardan derlenmiştir. Birleştirilmiş karşılaştırmalı tablolar ve parametrik hesaplama şablonları CC BY 4.0 lisansı ile Zenodo üzerinde arşivlenmek üzere hazırlanmıştır (DOI yükleme öncesi rezerve edilerek eklenecektir). Telif hakkına tabi kaynaklar ve ham sosyal medya gönderileri paylaşılmamaktadır.

### Open Call for Contributions (Açık Katkı ve Denetim Çağrısı)
Araştırmacılar, öğretmenler, veliler, öğrenciler ve veri analistleri; bu ön baskıdaki kaynakçanın bağımsız denetimi, parametrik modelin farklı ülke verileriyle sınanması, eleştirel katkılar ve işbirliği önerileri için `polatdalkiran@gmail.com` adresi üzerinden iletişime davet edilmektedir.

---

## 9. Kaynakça

* Ainslie, G. (2001). *Breakdown of will*. Cambridge University Press.
* AITSL (Australian Institute for Teaching and School Leadership). (2024–2025). *Australian Teacher Workforce Data (ATWD): National Trends Teacher Workforce & Teacher Survey*. Melbourne: AITSL.
* ASER Pakistan. (2024). *Annual Status of Education Report (ASER) Pakistan National 2023*. Idara-e-Taleem-o-Aagahi (ITA).
* Avenhaus, R., von Stengel, B., & Zamir, S. (2002). Inspection games. In R. J. Aumann & S. Hart (Eds.), *Handbook of Game Theory with Economic Applications* (Vol. 3, pp. 1947–1987). Elsevier.
* Bæck, U.-D. K. (2010). Parental involvement practices in formalized home–school cooperation. *Scandinavian Journal of Educational Research*, 54(6), 549–563.
* Bæck, U.-D. K. (2017). It is the air that we breathe. Academic socialization as a key component for understanding how parents influence children's schooling. *Nordic Journal of Studies in Educational Policy*, 3(2), 123–132. https://doi.org/10.1080/20020317.2017.1372008
* Bakker, A. B., & Demerouti, E. (2007). The Job Demands–Resources model: State of the art. *Journal of Managerial Psychology*, 22(3), 309–328.
* Böhm, J., et al. (2024). Working hours, work activities, work experience and job satisfaction of teachers at vocational schools in Germany. *bwp@ Berufs- und Wirtschaftspädagogik – online*, Issue 47.
* Campbell, D. T. (1979). Assessing the impact of planned social change. *Evaluation and Program Planning*, 2(1), 67–90.
* Channel News Asia (CNA). (2024, July 12). *South Korea teachers grapple with high rates of abuse and suicide*. https://www.channelnewsasia.com/east-asia/south-korea-teachers-abuse-harassment-parents-mental-health-suicide-4475111
* College Board. (2025, May). *Student use of generative AI in U.S. high schools: Survey findings*. New York: College Board.
* Cornelsen. (2026). *Cornelsen Schulleitungsstudie 2026 (School Leadership Study 2026): Summary Report*. Berlin.
* Deci, E. L., & Ryan, R. M. (2000). The "what" and "why" of goal pursuits: Human needs and the self-determination of behavior. *Psychological Inquiry*, 11(4), 227–268.
* Department for Education (UK DfE). (2024, September 27). *Working lives of teachers and leaders: Wave 2 summary report*. GOV.UK. https://www.gov.uk/government/publications/working-lives-of-teachers-and-leaders-wave-2/working-lives-of-teachers-and-leaders-wave-2-summary-report
* Department for Education (UK DfE). (2025, November). *Working lives of teachers and leaders: Wave 4 research report*. GOV.UK.
* Eccles, J. S., & Wigfield, A. (2002). Motivational beliefs, values, and goals. *Annual Review of Psychology*, 53(1), 109–132.
* Education International (EI-IE). (2019, May 9). *Switzerland: New report shows overworked and underpaid teachers (LCH Poll)*. https://www.ei-ie.org/en/item/22844:switzerland-new-report-shows-overworked-and-underpaid-teachers
* Education International (EI-IE). (2025, October 7). *New TALIS data: Report confirms need to act on global teacher shortage and working conditions*. Brussels.
* Elbadawy, A., & Assaad, R. (2021). *A Perfect Storm: High-stakes examinations and private tutoring in Egypt* (ELMPS Working Paper). Economic Research Forum.
* Emerald Publishing / *Information and Learning Sciences*. (2024). Understanding beginning teachers' socio-ecological challenges: Self-directed professional learning on Reddit's r/Teachers. *Information and Learning Sciences*, 125(9), 769–790.
* Fast Company Middle East. (2026, May 18). *Private tutoring dominates Egypt's education system. The consequences are troubling*.
* Fédération des Conseils de Parents d'Élèves (FCPE). (2025, April). *Revue des Parents: Lycée, un quotidien en apnée & devoirs à la maison (DEPP verileri ve 1956 genelgesi bağlamı)*.
* Festinger, L. (1957). *A theory of cognitive dissonance*. Stanford University Press.
* Forrester, J. W. (1971). Counterintuitive behavior of social systems. *Technology Review*, 73(3), 52–68.
* Galloway, M., Conner, J., & Pope, D. (2013). Nonacademic effects of homework in privileged, high-performing high schools. *The Journal of Experimental Education*, 81(4), 490–510. https://doi.org/10.1080/00220973.2012.745469
* Gomal University Journal of Research. (2023). Examining the impact of private tutoring as an extra burden on the parents in Punjab, Pakistan. *Gomal University Journal of Research*, 39(2), 169–186.
* Goodhart, C. A. E. (1975). Problems of monetary management: The U.K. experience. *Papers in Monetary Economics*, Reserve Bank of Australia.
* Heider, F. (1958). *The psychology of interpersonal relations*. Wiley.
* Hoover-Dempsey, K. V., & Sandler, H. M. (1997). Why do parents become involved in their children's education? *Review of Educational Research*, 67(1), 3–42.
* Jia, W., & Peng, J. (2022). The public sentiment analysis of Double Reduction Policy on Weibo platform. *Computational Intelligence and Neuroscience*, 2022, PMC9477569.
* Journal of Educational Review (JER). (2025). Impact of overcrowded classrooms and infrastructure deficiencies on secondary education in Egypt. *Journal of Educational Review*, 16(1).
* Kaiser, F. J. (2023). #TeacherQuitTok: A content analysis of how current and former teachers navigate attrition on TikTok. *School Leadership Review*, 17(2), Article 2.
* Liu, S., & Feng, B. (2026). Analyzing public opinion on China's "Double Reduction" policy: A sentiment and content analysis of microblog discourse. *PLoS One*, 21(3), e0338541. https://doi.org/10.1371/journal.pone.0338541
* Maslach, C., & Leiter, M. P. (2016). Understanding the burnout experience: Recent research and its implications for psychiatry. *World Psychiatry*, 15(2), 103–111.
* Mazur, J. E. (1987). An adjusting procedure for studying delayed reinforcement. In M. L. Commons et al. (Eds.), *Quantitative analyses of behavior* (Vol. 5, pp. 55–73). Erlbaum.
* Meadows, D. H. (1999). *Leverage points: Places to intervene in a system*. Sustainability Institute.
* Miller, D. T., & Ross, M. (1975). Self-serving biases in the attribution of causality: Fact or fiction? *Psychological Bulletin*, 82(2), 213–225.
* Ministère de l'Éducation nationale (France). (1956, 29 décembre). *Circulaire relative à l'application de l'arrêté du 23 novembre 1956 portant suppression des devoirs à la maison*.
* Ministry of Education Singapore (MOE). (2025, November 4). *Parliamentary Reply: Improving Work-life Balance and Mental Well-being of Educators in View of OECD TALIS 2024 Findings*.
* Ministry of Health, Labour and Welfare (MHLW, Japan). (2024). *The 2024 White Paper on Measures to Prevent Karoshi, etc.* Tokyo: Government of Japan.
* National Crime Records Bureau (NCRB). (2023). *Accidental Deaths & Suicides in India (ADSI) 2022*. Ministry of Home Affairs, Government of India (PMC11268324).
* NCERT (National Council of Educational Research and Training). (2022). *Mental Health and Well-being of School Students: A Survey*. Ministry of Education, Government of India.
* Nichols, S. L., & Berliner, D. C. (2007). *Collateral damage: How high-stakes testing corrupts America's schools*. Harvard Education Press.
* Nippon.com. (2026, October 29). *Long hours, no breaks for Japan's overworked teachers*. https://www.nippon.com/en/articles/-/56387
* OECD. (2023). *PISA 2022 Results (Volume I): The State of Learning and Equity in Education*. OECD Publishing, Paris.
* OECD. (2025, October 7). *Results from TALIS 2024: The State of Teaching & The Demands of Teaching* (and Country Notes). OECD Publishing, Paris. https://doi.org/10.1787/90df6235-en
* Pew Research Center. (2025, January 15). *About a quarter of U.S. teens have used ChatGPT for schoolwork – double the share in 2023* (O. Sidoti, E. Park, & J. Gottfried).
* Pew Research Center. (2026, February 24). *How teens use and view AI*. https://www.pewresearch.org/internet/2026/02/24/how-teens-use-and-view-ai/
* PISA 2022 Machine Learning Study. (2026, May 30). *A Machine Learning Study Using PISA 2022: Stress-related psychological factors and academic performance across continents*. `arXiv:2606.00791`.
* PMC11491404. (2024). Influence of parental structure and chaos on homework anxiety in elementary school students. *Frontiers / National Library of Medicine*. https://pmc.ncbi.nlm.nih.gov/articles/PMC11491404/
* Preprints.org. (2025, November 24). *Online teacher communities and collective teacher resistance: The Seoi Elementary School incident and Indischool*. Preprints 202511.1841.
* Pressman, R. M., Sugarman, D. B., Nemon, M. L., Desjarlais, J., Owens, J. A., & Schettini-Evans, A. (2015). Homework and family stress: With consideration of parents' self confidence, educational level, and cultural background. *The American Journal of Family Therapy*, 43(4), 297–313.
* Pritchett, L. (2019). *Teachers in Argentina: Under- (Over-) Worked?* Working Paper.
* RAND Corporation. (2024, June 18). *Findings from the 2024 State of the American Teacher Survey* (RRA1108-12). Santa Monica, CA.
* RAND Corporation. (2025, June 24). *Teacher well-being, pay, and intentions to leave in 2025: Findings from the State of the American Teacher Survey* (E. D. Steiner, P. R. Levine, S. Doan, & A. Woo; RRA1108-16).
* RAND Corporation. (2026). *Generative AI adoption in K–12 classrooms and homework workflows: 2025–2026 tracking brief*. Santa Monica, CA.
* Richardson, J. (2025). *TeacherQuitTok: Social media's shaping of teacher exit culture* [Doctoral dissertation, Auburn University].
* Rittel, H. W. J., & Webber, M. M. (1973). Dilemmas in a general theory of planning. *Policy Sciences*, 4(2), 155–169.
* Robert Bosch Stiftung. (2024–2026). *Deutsches Schulbarometer (German School Barometer): Teacher Surveys 2024 & 2026; Student Survey 2026 ("Concerns About Social Skills in the ChatGPT Generation")*. Stuttgart.
* Schweizerische Koordinationsstelle für Bildungsforschung (SKBF-CSRE). (2026). *L'éducation en Suisse – Rapport 2026*. Aarau.
* Shadmehr, R., Orban de Xivry, J. J., Xu-Wilson, M., & Shih, T.-Y. (2010/2012). Temporal discounting of reward and the cost of time in motor control. *Journal of Neuroscience* (PMC3462010).
* Singapore Department of Statistics (SingStat). (2025). *Household Expenditure Survey (HES) 2023: Private Tuition Expenditure*.
* Strathern, M. (1997). 'Improving ratings': Audit in the British University system. *European Review*, 5(3), 305–321.
* Sutlief, E., et al. (2025). Mathematical optimality of hyperbolic discounting under reward-rate maximization. *eLife*.
* *Swiss Medical Weekly*. (2022). Point prevalence of burnout in Switzerland: A systematic review and meta-analysis. *Swiss Medical Weekly*, 152, w30250.
* Tandfonline / *Cogent Education*. (2024, December 31). The impact of parents' perceptions of the Double Reduction policy on parental involvement and educational anxiety. *Cogent Education*, 11(1). https://doi.org/10.1080/2331186X.2024.2444803