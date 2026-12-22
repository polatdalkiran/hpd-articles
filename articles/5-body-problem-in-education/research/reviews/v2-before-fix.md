---
title: "The Five-Body Problem of Schooling: How Homework and Assessment Demands Travel between Ministry, School, Teacher, Parent and Student"
subtitle: "Eğitimde 5 Cisim Problemi: 21 Ülkede Ödev, Ölçme-Değerlendirme Yükü, Geri Besleme Kopukluğu ve Kendi Kendini Besleyen Sistemik Krizin Anatomisi"
author:
  - name: "H. P. Dalkıran"
    affiliation: "Independent Researcher"
    email: "polatdalkiran@gmail.com"
    orcid: "0000-0000-0000-0000" # Yükleme öncesi ORCID kimliği ile güncellenmelidir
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
  secondary datasets (OECD TALIS 2024, OECD PISA 2022, UNESCO 2026, RAND, UK DfE,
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

# Eğitimde 5 Cisim Problemi: 21 Ülkede Ödev, Ölçme-Değerlendirme Yükü, Geri Besleme Kopukluğu ve Kendi Kendini Besleyen Sistemik Krizin Anatomisi

**The Five-Body Problem of Schooling: How Homework and Assessment Demands Travel between Ministry, School, Teacher, Parent and Student**

**Yazar:** H. P. Dalkıran (Bağımsız Araştırmacı / Independent Researcher)  
**İletişim:** polatdalkiran@gmail.com | **Sürüm:** 2.0.0-preprint | **Tarih:** 22 Kasım 2026  
**Disiplinlerarası Alanlar:** Eğitim Politikaları ve Sosyolojisi (`edu.POL`), Karmaşık Sistemler ve Sosyal Fizik (`physics.soc-ph`), Davranışsal İktisat ve Oyun Teorisi (`econ.GN`), Hesaplamalı Sosyal Bilimler (`cs.CY`)  
**Ön Baskı Uyarısı:** *Bu metin hakem değerlendirmesinden geçmemiş bir ön baskıdır (preprint). CC BY 4.0 lisansı ile paylaşılmıştır.*

> *"Çok fazla ödev vermenin çok fazla ödev kontrolüne yol açtığını çok geç fark eden; eskiden velilerle dönem sonlarında görüşürken önce düzenli e-postalar, ardından sürekli kısa mesajlar almaya başlayan herkese..."*  
> — **OECD TALIS 2024 Raporu, Teşekkür Bölümü (OECD, 2025)**

---

## Öz

Çağdaş kitle eğitimi sistemleri; yüksek gelirli refah devletlerinden yüksek rekabetli Doğu Asya sınav rejimlerine ve yüksek nüfuslu gelişmekte olan ekonomilere kadar geniş bir coğrafyada kronik bir verimlilik, motivasyon ve ruh sağlığı krizi yaşamaktadır. Mevcut yazın bu krizi çoğunlukla tekil değişkenlere —ücret düzeyine, ekran kullanımına, ebeveyn katılımına veya müfredat yoğunluğuna— indirgemektedir. Bu çalışma, söz konusu parçalı açıklamaların ötesine geçerek krizi **"Eğitimde 5 Cisim Problemi"** (Milli Eğitim Bakanlığı [$B_1$], Okul [$B_2$], Öğretmen [$B_3$], Veli [$B_4$] ve Öğrenci [$B_5$]) çerçevesinde biçimsel bir sistem dinamiği ve oyun teorisi problemi olarak modellemektedir.

Makale dört analitik katmandan oluşmaktadır. İlk olarak, öğretmenlerin günlük ödev ve sınav kontrolünde karşılaştığı zaman-bütçe sınırı çok değişkenli parametrik bir duyarlılık modeliyle ($T_{\text{kontrol}} = C \cdot S \cdot Q \cdot t_q / 60$ ve disiplin kaybına uyarlı aşırı yük oranı $\rho_{\text{efektif}}$) formüle edilmekte; sınıf mevcudu ($S \in [15, 45]$), soru türü (çoktan seçmeli, kısa yanıtlı, açık uçlu) ve disiplin kaybı ($\delta$) değiştikçe sistemin sürdürülebilir eşiği ($\rho^* = 0.20$) ve fiziksel kırılma eşiğini ($\rho_{\text{efektif}} \ge 1.0$) nerede aştığı kritik sınıf büyüklüğü ($S_{\text{kritik}}$) üzerinden türetilmektedir. İkinci olarak, $N$-cisim benzetmesi süsleyici bir metafor olmaktan çıkarılıp dört pekiştirici ($R_1\text{--}R_4$) ve iki zayıflamış dengeleyici ($D_1\text{--}D_2$) döngüden oluşan bir **Nedensel Döngü Diyagramı (CLD)** ile öğretmen–öğrenci arasındaki **Denetim Oyunu (Inspection Game)** Nash dengesi üzerine oturtulmaktadır. Aktör davranışları normatif genellemelerden arındırılarak İş Talepleri-Kaynakları (JD-R), Öz-Belirleme Kuramı (SDT), Hiperbolik Zamansal İskonto, Kendine Hizmet Eden Yükleme Yanlılığı, Bilişsel Çelişki ve Campbell–Goodhart Yasaları ile kuramsallaştırılmaktadır. Üçüncü olarak, OECD TALIS 2024 (55 sistem), PISA 2022 ($N = 613{,}744$ kıtalararası makine öğrenmesi analizi dahil), UNESCO (2026), RAND, Birleşik Krallık DfE, Pew Research Center ve ulusal anketler aracılığıyla **21 ülke** dört yapısal kriz rejiminde (Küme A–D) karşılaştırılmakta; Norveç, İsviçre ve Finlandiya gibi karşı-örnekler üzerinden etkileşim ağırlık vektörünün ($\mathbf{w}_k$) ülkelere göre nasıl eksen değiştirdiği gösterilmektedir. Dördüncü olarak, Reddit (`r/Teachers`), TikTok (`#TeacherQuitTok`), Sina Weibo ve Indischool üzerine yayımlanmış hesaplamalı söylem çalışmaları şeffaf bir **ikincil literatür sentezi protokolüyle** sınıflandırılmaktadır.

Kötücül problemler (*wicked problems*) ve politika direnci (*policy resistance*) literatürü uyarınca bu makale bilinçli olarak hiçbir pedagojik, teknolojik veya politik çözüm önermemektedir. Bulgular, tek bir cisme yönelen izole müdahalelerin (İsviçre'de yüksek ücretler, Singapur'da $\%75$ YZ entegrasyonu, Fransa 1956 ve Çin 2021 ödev yasakları, küresel veli işbirliği devri) sistemik gerilimi çözmek yerine komşu cisimlere aktararak kilitlenmeyi derinleştirdiğini göstermektedir.

**Anahtar Kelimeler:** Eğitimde 5 Cisim Problemi, Parametrik Duyarlılık Analizi, Nedensel Döngü Diyagramı, Denetim Oyunu, Nash Dengesi, Hiperbolik İskonto, Campbell Yasası, Üretken Yapay Zekâ, Karşılaştırmalı Eğitim.

---

## Abstract

Contemporary mass education systems—spanning affluent welfare states, high-stakes East Asian examination regimes, and populous developing economies—exhibit a chronic crisis of pedagogical efficiency, stakeholder exhaustion, and motivational erosion. Moving beyond single-factor explanations (e.g., pay levels, screen use, or curriculum density), this study formalizes the crisis as the **"Five-Body Problem of Schooling"** comprising the Ministry of Education ($B_1$), Schools ($B_2$), Teachers ($B_3$), Parents ($B_4$), and Students ($B_5$).

The manuscript advances four analytical layers. First, it constructs a multi-parameter sensitivity model of daily assessment load ($T_{\text{kontrol}} = C \cdot S \cdot Q \cdot t_q / 60$ and discipline-adjusted overload ratio $\rho_{\text{efektif}}$), deriving critical class-size tipping points ($S_{\text{kritik}}$) across realistic ranges of class size ($S \in [15, 45]$), assessment format (multiple-choice, short-answer, open-ended), teaching load ($C$), and classroom disruption ($\delta$). Second, it moves the $N$-body analogy beyond decorative metaphor by specifying a formal **Causal Loop Diagram (CLD)**—featuring four reinforcing loops ($R_1\text{--}R_4$) and two weakened balancing loops ($D_1\text{--}D_2$)—paired with a game-theoretic **Inspection Game** showing how excessive grading costs collapse the teacher–student interaction into a suboptimal Nash equilibrium of superficial checking and generative AI homework offloading. Behavioral dynamics are grounded in Job Demands-Resources (JD-R) theory, Self-Determination Theory (SDT), hyperbolic temporal discounting, self-serving attribution bias, cognitive dissonance, and Campbell–Goodhart metric distortion. Third, synthesizing OECD TALIS 2024 (55 systems), PISA 2022 (including continental machine learning evidence across $N = 613{,}744$ students), UNESCO (2026), RAND, UK DfE, Pew Research Center, and national datasets, the paper compares **21 countries** across four structural regimes (Clusters A–D), explicitly modeling counter-examples (Norway, Switzerland, and the Finnish context) through regime-specific coupling weight vectors ($\mathbf{w}_k$). Fourth, it synthesizes published computational analyses of Reddit (`r/Teachers`), TikTok (`#TeacherQuitTok`), Sina Weibo, and Indischool under an explicit **secondary synthesis protocol** clearly distinguished from primary scraping.

Grounded in wicked-problem theory and policy resistance, this study intentionally abstains from policy or technological prescriptions. Cross-national natural experiments demonstrate that isolated single-body interventions—high salaries (Switzerland), rapid AI integration (Singapore), formal homework bans (France 1956, China 2021), or homework surveillance delegation to parents—displace rather than dissipate systemic strain.

**Keywords:** Five-Body Problem of Schooling, Parametric Sensitivity Analysis, Causal Loop Diagram, Inspection Game, Nash Equilibrium, Hyperbolic Discounting, Campbell's Law, Generative AI, Comparative Education.

---

## 1. Giriş: Sistemik Kilitlenme, "5 Cisim Problemi" ve Teşhis Odaklı Epistemoloji

Klasik gök mekaniğinde $N \ge 3$ kütlenin birbirine karşılıklı kuvvet uyguladığı sistemler, kapalı formda analitik bir genel çözüme sahip değildir; aktörlerden birinin konumundaki veya momentumundaki küçük bir müdahale, sistemin tamamında doğrusal olmayan ve öngörülmesi güç yörünge sapmaları üretir. Modern kitle eğitimi mimarisi de, yerel olarak rasyonel görünen kurumsal ve bireysel tepkilerin etkileşim hâlinde kolektif bir işlevsizlik ürettiği beş temel aktörlü bir dinamik sistemdir. Bu çalışmada **"Eğitimde 5 Cisim Problemi"** olarak biçimselleştirilen çekirdek sistem şu beş aktörden oluşmaktadır:

$$
\mathcal{S} = \{B_1, B_2, B_3, B_4, B_5\} = \{\text{Milli Eğitim}, \text{Okul}, \text{Öğretmen}, \text{Veli}, \text{Öğrenci}\}
$$

Geleneksel eğitim politikası literatürü, bu aktörlerin sorunlarını genellikle izole ikililer hâlinde incelemektedir (*öğretmen tükenmişliği*, *sınav kaygısı*, *veli-okul iletişimi*, *dijital dikkat dağınıklığı*). Oysa bir cisme uygulanan her denetim veya rahatlatma hamlesi, öteki dört cismin karşı stratejileriyle sönümlenmekte ya da komşu cisimde daha sert bir kırılmaya dönüşmektedir. Ölçme-değerlendirme hesap verebilirliği artırıldığında öğretmen zaman-bütçesi çökmekte; öğretmeni rahatlatmak amacıyla ödev gözetimi veliye devredildiğinde ev içi çatışma ve okul-veli sürtüşmesi tırmanmakta; öğretmenin fiziksel olarak ayrıntılı denetim yapamadığını sezen öğrenci ödevi üretken yapay zekâ (YZ) aracılığıyla tasfiye etmekte; düşen öğrenme çıktılarına yanıt olarak bakanlık ve okul yönetimleri yeni sınav ve kanıt bürokrasisi üreterek döngüyü yeniden beslemektedir.

### 1.1. Küresel Makro Göstergeler (2023–2026)

Bu kilitlenmenin yerel bir yönetim aksaklığı ya da yalnızca düşük gelirli ülkelere özgü bir kaynak kıtlığı olmadığı, son dönemin en kapsamlı uluslararası veri setleriyle doğrudan doğrulanmaktadır:

* **OECD TALIS 2024 (55 Eğitim Sistemi, yaklaşık $280{,}000$ Öğretmen):** Tam zamanlı ortaokul öğretmenlerinin toplam çalışma süresinin yalnızca $\%43$'ü fiilî ders anlatımına gitmekte; $\%14$'ü ders planlamasına, $\%9$'u doğrudan ödev/sınav okumaya (*marking*) ve $\%6$'sı idari işlere harcanmaktadır (OECD, 2025). Stres kaynakları sıralamasında **aşırı idari iş yükü ($\%52$)** ilk sırada yer alırken, bunu doğrudan beş cisim modelinin gerilim hatlarını doğrulayan göstergeler izlemektedir: **öğrenci başarısından sorumlu tutulma ($\%45$)**, **veli kaygılarını yönetme ($\%42$)**, **aşırı ödev/sınav okuma yükü ($\%40$)**, sürekli değişen bakanlık politikalarına uyum ($\%39$), aşırı ders hazırlığı ($\%35$) ve fazla ders saati ($\%31$). Politika yapıcıların görüşlerine değer verdiğine inanan öğretmenlerde mesleği bırakma niyeti $\%35$, maaşından memnun olanlarda $\%25$, çalışma koşullarından memnun olanlarda ise yaklaşık $\%40$ daha düşüktür (OECD, 2025).
* **OECD PISA 2022 ve Kıtalararası Makine Öğrenmesi Kanıtı (`arXiv:2606.00791`):** 81 ülkeden $N = 613{,}744$ öğrenci verisiyle yürütülen kıtalararası makine öğrenmesi çalışması (Mayıs 2026), sınav/matematik kaygısı, okuldan kaçınma ve zayıf aile içi pedagojik desteğin tüm kıtalarda ve kültürel rejimlerde akademik performansı istikrarlı biçimde düşürdüğünü saptamıştır. PISA 2022 verilerine göre öğrencilerin $\%30$'u dijital cihazlar nedeniyle derste dikkatinin dağıldığını belirtmekte; yalnızca $\%60$'ı okul ödevleri için kendini motive edebileceğine güvenmekte; sadece $\%47$'si (düşük performanslılarda $\%40$'ın altında) anlamadığında öğretmenine soru sormakta ve $\%30$'u ihtiyaç duyduğunda öğretmeninden düzenli ek yardım alamadığını raporlamaktadır (OECD, 2023).
* **UNESCO Küresel İş Gücü Alarmı (Ekim 2026):** Ücret, toplumsal statü ve çalışma koşulları krizinin bileşkesi olarak küresel eğitim sistemlerinin 2030 hedeflerini sürdürebilmek için **$50$ milyon ek öğretmene** ihtiyaç duyduğu raporlanmıştır (UNESCO, 2026).

### 1.2. Epistemolojik Duruş: Neden Çözüm Önerilmemektedir?

Eğitim politikası makalelerinin neredeyse tamamı bir "politika önerileri" bölümüyle sonlanır. Bu çalışmada herhangi bir pedagojik yöntem, teknolojik araç veya yasal reform önerilmemesi bir ihmal değil, **bilinçli bir epistemolojik kısıttır**. Bu tercih üç kuramsal temele dayanmaktadır:

1. **Kötücül Problemler (*Wicked Problems*):** Rittel ve Webber (1973), çok-aktörlü toplumsal sistemlerdeki yapısal sorunların kesin bir "doğru/yanlış" çözüm formülasyonuna sahip olmadığını; eksik veya yanlış tanımlanmış bir sistemde uygulanan her çözümün yeni, öngörülmemiş sorunlar doğurduğunu ortaya koymuştur.
2. **Sosyal Sistemlerin Sezgiye Aykırı Davranışı ve Politika Direnci:** Forrester (1971) ve Meadows (1999), çoklu geri besleme döngülerine sahip karmaşık sistemlerin yerel ve doğrusal müdahalelere karşı **politika direnci (*policy resistance*)** geliştirdiğini göstermiştir. Eğitimde 5 cisimden yalnızca birinin parametresini değiştiren reçeteler (ör. yalnızca ödevi yasaklamak, yalnızca ücret artırmak veya yalnızca YZ aracı dağıtmak), Bölüm 5'te ampirik olarak belgelendiği üzere sistemin gerilimini sönümlemek yerine komşu cisimlere aktarmaktadır.
3. **Çıkar Çatışması Şeffaflığı ve Nesnel Teşhis:** Yazarın ödev iş akışları üzerine yazılım geliştirmesi (*UnTrap*; bkz. Bölüm 8) nedeniyle, çalışma bilinçli olarak ürün, teknoloji veya politika savunusundan tamamen arındırılmış ve yalnızca **teşhis, biçimsel modelleme ve karşılaştırmalı ampirik belgeleme** sınırında tutulmuştur.

---

## 2. Kuramsal ve Biçimsel Çerçeve: Beş Cismin Davranışsal, Matematiksel ve Sistem Dinamiği Modellemesi

### 2.1. Öğretmen Cismi ($B_3$): Parametrik Zaman-Bütçe Duyarlılık Analizi ve Kırılma Eşiği (*Tipping Point*)

Öğretmenlik mesleğindeki kronik tükenmişlik, yalnızca öznel bir psikolojik kırılganlık değil; **İş Talepleri–Kaynakları Modeli (Job Demands–Resources [JD-R]; Bakker ve Demerouti, 2007)** ile **Maslach Tükenmişlik Kuramı (Maslach ve Leiter, 2016)** çerçevesinde, yapısal görev taleplerinin insan bilişsel ve zamansal kaynaklarını sistematik biçimde aşmasının sonucudur. Günlük operasyonel darboğazın merkezinde ise **ödev ve sınav kontrolü** yer almaktadır.

Tekil bir sayısal örneğe bağlı kalmamak için, öğretmenin günlük bireysel değerlendirme yükünü beş bağımsız parametreye bağlı sürekli bir zaman-bütçe fonksiyonu olarak tanımlayalım:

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

**Kırılma Eşiği (*Tipping Point*) Türetimi:** Pedagojik literatür ve OECD zaman kullanımı dağılımları dikkate alındığında iki kritik eşik tanımlanabilir: (i) öğretmenin ders planlama, yeni konu anlatımı ve bireysel destek alanını tahrip etmeden mesai içine sığdırabileceği **sürdürülebilir değerlendirme üst sınırı** ($\rho^*_{\text{sürd}} = 0.20$, yani efektif günün en fazla $\%20$'si $\approx 64\text{ dk}$) ve (ii) değerlendirme süresinin tüm efektif okul gününü yuttuğu **fiziksel imkânsızlık eşiği** ($\rho^*_{\text{fiz}} = 1.00$). Sabit $C, Q, t_q, \delta$ altında herhangi bir $\rho^*$ eşiğini aşan **kritik sınıf mevcudu ($S_{\text{kritik}}$)**:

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

Tablo 1, kritik bir yapısal gerçeği kanıtlamaktadır: Sınıf mevcudunun $15$ ile $45$ arasında değiştiği **hiçbir gerçekçi kitle eğitimi profilinde** titiz günlük ödev kontrolü sürdürülebilir eşik ($\rho \le \%20$) içinde kalmamaktadır. Üstelik bu denklem yalnızca mekanik inceleme süresini hesaplamakta; öğretmenin aynı maddeleri günde yüzlerce kez gözden geçirirken her öğrencinin geçmiş gelişimini çalışma belleğinde tutma, sınıf içi konu açığı analitiği çıkarma ve geri/ileri öğrencileri ayrıştırma biçimindeki **ikincil bilişsel yükünü** dışarıda bırakmaktadır. Zaman açığı özel yaşama taştığında ve ücret–çaba dengesizliğiyle birleştiğinde (OECD TALIS 2024'te maaş memnuniyeti $\%39$, ABD'de $\%36$, Güney Kore'de $\%29$), Maslach'ın tanımladığı **duygusal tükenme ve duyarsızlaşma (*depersonalization*)** süreci devreye girmekte; öğretmen ayakta kalabilmek için rasyonel bir savunma stratejisi olarak **yüzeysel kontrol** mekanizmasına çekilmektedir.

### 2.2. Öğrenci Cismi ($B_5$): Öz-Belirleme Kuramı, Hiperbolik Zamansal İskonto ve Yapay Zekâ Tasfiyesi

Öğrencilerin ödev ve sınav görevlerinden yaygın biçimde kaçınması, normatif bir yargıyla "doğuştan gelen tembellik" olarak değil; **Öz-Belirleme Kuramı (Self-Determination Theory [SDT]; Deci ve Ryan, 2000)**, **Beklenti–Değer Kuramı (Expectancy–Value Theory; Eccles ve Wigfield, 2002)** ve davranışsal nöroekonomideki **Hiperbolik Zamansal İskonto (Hyperbolic Temporal Discounting; Mazur, 1987; Ainslie, 2001)** ilkelerinin etkileşimiyle açıklanmalıdır.

SDT'ye göre içsel motivasyon özerklik, yetkinlik ve ilişkililik gereksinimlerinin karşılanmasına bağlıdır; dışsal zorlamaya dayalı, bireysel seviyeye uyarlanmamış ve gecikmeli notlandırılan rutin ödevler bu üç temel ihtiyacı eşzamanlı olarak ketler. Nörobilişsel düzeyde ise karar mekanizmaları, gecikmiş bir ödülün ($A$) öznel değerini ($V$) bekleme süresi ($\tau$) uzadıkça hiperbolik olarak aşındırır (Shadmehr vd., 2010/2012; Sutlief vd., 2025):

$$
V(\tau) = \frac{A}{1 + k\tau}
$$

Burada $k > 0$, ergenlikte prefrontal yürütücü kontrol ağlarının olgunlaşma sürecinde olması nedeniyle yetişkinlere kıyasla yüksek seyreden zamansal iskonto katsayısıdır. Geleneksel ödev döngüsünde nitelikli geri besleme gecikmesi $\tau \ge 24\text{ saat}$ (çoğunlukla birkaç gün veya hafta) iken, dijital platformlar ve video oyunları $\tau \to 0$ düzeyinde anlık ödül sinyali üretir. Beklenti–Değer çerçevesiyle birleştirildiğinde, öğrencinin ödeve gerçek bilişsel efor ($E_{\text{bilişsel}}$) harcamaktan beklediği net fayda, öğretmenin ayrıntılı denetim yapma olasılığına ($p \in [0, 1]$) doğrudan bağımlıdır:

$$
U_{\text{ödev}}(p, \tau) = p \cdot \frac{A}{1 + k\tau} - E_{\text{bilişsel}}
$$

Öğrenci, $B_3$ cismindeki parametrik darboğazı sınıf içi deneyimle hızla gözlemler ($p \to 0$ beklentisi). $U_{\text{ödev}} < 0$ bölgesine geçildiğinde, **kalabalık içinde anonim kalmak ve görevi asgari maliyetle tasfiye etmek** bilişsel ekonomi açısından baskın strateji hâline gelir.

Üretken yapay zekâ (YZ) araçlarının küresel yaygınlaşması bu kaçış mekanizmasının maliyetini neredeyse sıfıra indirmiştir:

* **Pew Research Center (2025, 2026)** verilerine göre ABD'de $13\text{--}17$ yaş arası gençler arasında okul ödevleri için ChatGPT kullanımı 2023'te $\%13$'ten 2024'te $\%26$'ya yükselmiş; 2025 sonbaharında (Şubat 2026 raporu) genel YZ sohbet robotlarını okul işlerinde kullanan gençlerin oranı **$\%54$'e** ulaşmıştır. Gençlerin $\%10$'u okul işlerinin tamamını veya çoğunu YZ ile yaptığını, $\%59$'u (YZ kullanıcılarında $\%76$'sı) okullarında YZ aracılığıyla kopya/ödev devrinin en azından "bazen" veya "sıklıkla" yaşandığını raporlamaktadır.
* **RAND (2026)** verileri ABD'li öğrencilerde ödev amaçlı YZ kullanımının Mayıs–Aralık 2025 arasında $\%48$'den $\%62$'ye çıktığını; **College Board (2025)** ise lise öğrencilerinin $\%69$'unun ödevlerde ChatGPT kullandığını saptamıştır.
* **Robert Bosch Stiftung (2026)** *Alman Okul Barometresi*, öğretmenlerin "ChatGPT kuşağı" olarak nitelediği öğrencilerin ödevleri YZ'ye devrederek temel yazma, akıl yürütme ve sosyal becerilerde aşınma yaşadığından duyduğu kaygıyı belgelemektedir.
* Ödevin öğrenciler gözündeki düşük algılanan faydası YZ öncesinde de ampirik olarak kanıtlanmıştır: **Galloway, Conner ve Pope (2013)**, günde ortalama $3.11$ saat ($SD = 1.46$) ödev verilen yüksek performanslı liselerde öğrencilerin $\%56$'sının ödevi birincil stres kaynağı, $\%72$'sinin sık/sürekli stres nedeni ve $\%82$'sinin fiziksel semptom tetikleyicisi olarak gördüğünü; yalnızca **$\%6$'sının** ödevleri öğrenme açısından "çok faydalı" bulduğunu tespit etmiştir (ödev saati–GPA korelasyonu $r = 0.14$ ile zayıf, psikolojik iyi oluş kaybıyla korelasyonu $\vert r \vert = 0.22\text{--}0.41$ ile belirgin biçimde güçlüdür).

### 2.3. Veli Cismi ($B_4$): Kendine Hizmet Eden Yükleme Yanlılığı, Bilişsel Çelişki ve Pedagojik Öz-Yeterlilik Erozyonu

Öğretmenin zaman darboğazını telafi etmek amacıyla bakanlıkların ve okulların teşvik ettiği "evde veli ödev gözetimi", $B_4$ cismini üç köklü sosyal-psikolojik mekanizmanın kesişiminde yoğun gerilime maruz bırakmaktadır:

1. **Kendine Hizmet Eden Yükleme Yanlılığı (*Self-Serving Attribution Bias*; Heider, 1958; Miller ve Ross, 1975) ve Bilişsel Çelişki (*Cognitive Dissonance*; Festinger, 1957):** Ebeveynler, çocuklarının akademik potansiyeline dair yüksek beklenti ve koruyucu öz-imgeler geliştirme eğilimindedir. Düşük sınav veya ödev performansı bu olumlu beklentiyle çatıştığında doğan bilişsel çelişki, sıklıkla başarısızlığın yapısal pedagojik kopukluk yerine dışsal/davranışsal etkenlere (ekran kullanımı, dikkat dağınıklığı) veya doğrudan okul/öğretmen yetersizliğine yüklenmesiyle azaltılmaya çalışılır.
2. **Ebeveyn Pedagojik Öz-Yeterliliğinin Aşınması (*Parental Self-Efficacy*; Hoover-Dempsey ve Sandler, 1997):** Yıllar içinde unutulmuş veya öğretim yöntemi değişmiş müfredat içerikleriyle karşılaşan ebeveynler, çocuğa kavramsal destek sunmakta zorlanır. Öğretici yetkinlik düştüğünde ebeveyn katılımı **özerklik destekleyici rehberlikten** koparak, yalnızca teslimatı zorlayan **kontrolcü ve cezalandırıcı denetime** (yasaklar, tehditler, "ödevini yaptın mı?" sorgusu) veya hatalı/eski yöntem aktarımı kaynaklı pedagojik karmaşaya dönüşür.
3. **İş Stresi Taşması ve İki Kutuplu Savrulma:** Yoğun ekonomik geçim ve iş stresi sonrasında eve dönen ebeveynin zorunlu ödev denetçisi rolüne itilmesi, ebeveyn-çocuk ilişkisinde kronik çatışma üretir. Bu kronik gerilim karşısında hanelerin önemli bir bölümü iki uç davranıştan birine savrulur: ya ev içi barışı korumak için **tam geri çekilme (kayıtsızlık)** ya da sınav kaygısıyla beslenen **aşırı otoriter/müdahaleci baskı**.

Bu mekanizma kültürlerarası ampirik çalışmalarla güçlü biçimde desteklenmektedir: **Pressman vd. (2015)** ($N = 1{,}173$ ebeveyn), ödev yükü arttıkça ve ebeveynin konuya ilişkin **algılanan öz-yeterliliği düştükçe** aile içi stresin anlamlı düzeyde yükseldiğini, kontrolcü ebeveyn katılımının ise çocuğun hem akademik başarısını hem özgüvenini düşürdüğünü kanıtlamıştır. İlkokul öğrencilerinde ebeveyn kaynaklı ev içi kaosun ödev kaygısını anlamlı ve pozitif yönde yordadığı ($95\%$ GA $[0.200, 0.387]$) belgelenmiştir (PMC11491404, 2024). Çin'de ebeveyn katılımı ile ebeveyn eğitim kaygısı arasında $r = 0.886$ ($p < 0.01$) düzeyinde olağanüstü güçlü bir korelasyon ölçülmüştür (Tandfonline, 2024). Benzer biçimde Singapur'da savunmacı özel ders harcamalarının $1.8$ milyar SGD'ye çıkması (SingStat, 2025), Pakistan'da mali baskı altındaki velilerin ev içi kontrolü sertleştirmesi (Gomal Univ. Journal of Research, 2023) ve Almanya'da yardım talep eden velilerin $\%23$'ünün okuldan destek alamaması (Robert Bosch Stiftung, 2026), $B_4$ cisminin küresel ölçekte yapısal bir sıkışma yaşadığını teyit etmektedir.

### 2.4. Okul ($B_2$) ve Milli Eğitim ($B_1$) Cisimleri: Campbell–Goodhart Yasaları ve Siyasal Bürokrasi

Kurumsal üst katmanı oluşturan Okul ($B_2$) ve Milli Eğitim ($B_1$) cisimlerinin davranışları, sosyal göstergelerin yozlaşmasına ilişkin **Campbell Yasası (Campbell, 1979; Nichols ve Berliner, 2007)** ve **Goodhart–Strathern Yasası (Goodhart, 1975; Strathern, 1997)** ile açıklanır: *Bir ölçüt yüksek riskli bir hedefe dönüştüğünde, iyi bir ölçüt olmaktan çıkar ve ölçtüğü toplumsal süreci bozar.*

* **Okul Cismi ($B_2$):** Özel okullar kayıt ve kârlılık, devlet okulları ise kurumsal itibar, fonlama ve yönetici terfisi için ulusal sınav ortalamaları üzerinden rekabet eder. Bu rekabet, okul yönetimlerini öğretmenler ($B_3$) üzerinde daha fazla test ödevi, deneme sınavı ve kanıt/veri raporlaması baskısı kurmaya zorlar. Birleşik Krallık'ta okul yöneticileri haftada ortalama $58.2$ saat çalışmakta ve $\%62$'si merkezi politika değişikliklerine uyum için aşırı zaman harcadığını bildirmektedir (UK DfE, 2024). Almanya'da okul müdürlerinin $\%94$'ü ek kaynak olmadan artan sorumluluklardan, $\%87$'si okul geliştirmeye vakit kalmamasından ve $\%82$'si bakanlık destek programlarının kanıt bürokrasisinden yakınmaktadır (Cornelsen, 2026).
* **Milli Eğitim Cismi ($B_1$):** Atanmış siyasal liderlik ve baskı altındaki üst bürokrasi, ulusal sınav ortalamalarını ve uluslararası endeksleri (PISA, TIMSS) yalnızca iç politik meşruiyet değil, aynı zamanda **beşerî sermaye kalitesi ve doğrudan yabancı yatırım (FDI) vitrini** olarak görür. Alt üçlü sistemin ($B_3, B_4, B_5$) biyolojik ve zamansal sınırlarına duyarsız biçimde yürürlüğe konan her merkezi hesap verebilirlik veya "veli işbirliği" yönergesi, sistemin tabanındaki basıncı yükselterek verimi aşağı çeker.

### 2.5. Formel Sistem Mimarisi: Nedensel Döngü Diyagramı (CLD) ve Denetim Oyunu (Inspection Game) Nash Dengesi

$N$-cisim benzetmesini kavramsal bir imgeden biçimsel bir sistem modeline taşımak için beş aktörlü yapı iki tamamlayıcı araçla formüle edilmiştir: (i) sistem dinamikleri yaklaşımıyla **Nedensel Döngü Diyagramı (CLD)** ve (ii) mikro-stratejik kilitlenmeyi kanıtlayan **Oyun Teorisi Denetim Oyunu**.

#### 2.5.1. Nedensel Döngü Diyagramı (Causal Loop Diagram — CLD)

Aşağıdaki şema, beş cisim arasındaki yönlü nedensellik bağlantılarını (aynı yönlü değişim `(+)`, ters yönlü değişim `(-)`) ve sistemin öz-pekiştirici kaos döngülerini göstermektedir:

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

Bu mimari içinde sistemi kararlılıktan uzaklaştıran **dört pekiştirici döngü ($R_1\text{--}R_4$)** ve dışsal müdahalelerin neden yetersiz kaldığını açıklayan **iki zayıflamış/kırık dengeleyici döngü ($D_1, D_2$)** tanımlanmaktadır:

* **$R_1$ (Ölçme Darboğazı ve Yüzeysellik Döngüsü):** $B_2 \xrightarrow{+} \text{Ödev/Veri Yükü} \xrightarrow{+} \rho_{\text{efektif}} \xrightarrow{+} B_3\text{ Tükenmişliği} \xrightarrow{-} \text{Denetim Kalitesi }(p) \xrightarrow{-} \text{Gerçek Öğrenme} \xrightarrow{+} B_1/B_2\text{ Telafi Sınav Baskısı}$.
* **$R_2$ (Geri Besleme Çöküşü ve YZ Kaçışı Döngüsü):** $\rho_{\text{efektif}} \xrightarrow{+} \text{Geri Besleme Gecikmesi }(\tau) \text{ ve } p \downarrow \xrightarrow{-} U_{\text{ödev}} \xrightarrow{+} B_5\text{ YZ ile Tasfiye }(q) \xrightarrow{+} B_3\text{ Mesleki Anlamsızlık \& Doğrulama Yükü} \xrightarrow{+} \rho_{\text{efektif}}$.
* **$R_3$ (Veliye Devir ve Geri Tepme Döngüsü):** $B_3\text{ Darboğazı} \xrightarrow{+} B_1\text{ Veli İşbirliği Çağrısı} \xrightarrow{+} B_4\text{ Ev İçi Gözetim} \xrightarrow{+} \text{Öz-Yeterlilik Krizi \& Ev İçi Çatışma} \xrightarrow{+} B_4 \to B_3\text{ Şikâyet/Baskı} \xrightarrow{+} B_3\text{ Savunmacı Geri Çekilme}$.
* **$R_4$ (Metrik Yozlaşması Döngüsü — Campbell Yasası):** $B_1\text{ Uluslararası/Siyasal Rekabet} \xrightarrow{+} \text{Yüksek Riskli Testler} \xrightarrow{+} B_2\text{ Kanıt Bürokrasi Yükü} \xrightarrow{-} \text{Pedagojik Özerklik} \xrightarrow{-} \text{Derin Öğrenme} \xrightarrow{+} B_1\text{ Yeni Reform/Denetim Dalgası}$.
* **$D_1$ (Kırık Ücret/Refah Dengelemesi):** $B_3$ ücret artışı ekonomik memnuniyetsizliği kısmen azaltır ancak $\rho_{\text{efektif}}$ ve $R_1\text{--}R_3$ gerilimini ortadan kaldırmadığı için tükenmişliği durduramaz (İsviçre vakası).
* **$D_2$ (Kırık Ödev Yasağı Dengelemesi):** $B_1$ tarafından getirilen ödev yasağı $Q$'yu resmen düşürür; ancak $R_4$'teki merkezi sınav elemesi sürdüğü için talep gölge eğitime ve $B_4$ kaygısına kayar (Fransa 1956 ve Çin 2021 vakaları).

#### 2.5.2. Oyun Teorisi Çerçevesi: Öğretmen–Öğrenci Denetim Oyunu (*Inspection Game*) ve Alt-Optimal Nash Dengesi

Öğretmen ($B_3$) ve öğrenci ($B_5$) arasındaki günlük ödev etkileşimi, oyun teorisinde **Denetim Oyunu (*Inspection Game*; Avenhaus, von Stengel ve Zamir, 2002)** olarak modellenebilir. Öğretmen iki saf strateji arasında seçim yapar: **Titiz Denetim ($T$)** veya **Yüzeysel Kontrol ($Y$)**. Öğrenci ise **Özgün Çaba ($O$)** veya **YZ/Kopya ile Tasfiye ($K$)** stratejilerini seçebilir.

Parametreler: $c_T(\rho_{\text{efektif}}) > 0$ öğretmenin titiz denetim maliyeti (parametrik aşırı yük $\rho_{\text{efektif}}$ ile artan dışbükey fonksiyon), $\beta > 0$ öğretmenin özgün öğrenmeyi doğrulamaktan veya kopyayı yakalamaktan elde ettiği pedagojik/kurumsal fayda, $L > 0$ öğrencinin kopyası yakalanmadığında veya öğrenme çöktüğünde öğretmene yansıyan uzun vadeli sınav/hesap verebilirlik cezası, $e > 0$ öğrencinin özgün ödev için harcadığı bilişsel efor, $V(\tau) = \frac{A}{1+k\tau}$ gecikmeli geri beslemenin iskontolanmış değeri ve $F > 0$ titiz denetimde yakalanma cezası olsun. Getiri matrisi `(Öğretmen B3, Öğrenci B5)` şöyledir:

| Öğretmen ($B_3$) \ Öğrenci ($B_5$) | **Özgün Çaba ($O$)** | **YZ / Kopya ile Tasfiye ($K$)** |
| :--- | :---: | :---: |
| **Titiz Denetim ($T$)** | $(\beta - c_T,\; V(\tau) - e)$ | $(\beta - c_T,\; -F)$ |
| **Yüzeysel Kontrol ($Y$)** | $(\beta,\; V(\tau) - e)$ | $(-L,\; 0)$ |

*(Not: $Y$ altında öğrenci $K$ seçtiğinde anlık bilişsel maliyet ve yakalanma cezası sıfıra yaklaşır; $V(\tau) - e$ ise geleneksel ödevde gecikme $\tau$ yüksek ve $e$ büyük olduğu için çoğunlukla $V(\tau) - e < 0$ bölgesindedir.)*

Bu oyunun denge analizi, **iki farklı rejim** ve **sistemik bir Nash tuzağı** ortaya çıkarır:

1. **Rejim 1 — Aşırı Yük Rejimi ve Saf Strateji Çöküşü ($c_T(\rho_{\text{efektif}}) > \beta + L$):** Bölüm 2.1'deki parametrik modelde $\rho_{\text{efektif}}$ kritik eşiği aştığında, titiz denetimin zamansal ve bilişsel maliyeti ($c_T$), öğretmenin kopyayı yakalamaktan ve sınav cezasından kaçınmaktan elde edeceği marjinal kazanımı ($\beta + L$) aşar. Bu durumda **Yüzeysel Kontrol ($Y$)** öğretmen için kesin baskın strateji (*strictly dominant strategy*) olur. Öğretmenin $Y$ oynayacağını öngören öğrenci açısından $V(\tau) - e < 0$ olduğundan **YZ / Kopya ile Tasfiye ($K$)** kesin baskın yanıt hâline gelir. Sistem, tüm aktörler için toplumsal olarak en yıkıcı çıktı olan **tekil saf-strateji Nash Dengesi $(Y, K)$** noktasında kilitlenir.
2. **Rejim 2 — Orta Yük Rejimi ve Kararsız Karma Strateji Dengesi ($0 < c_T < \beta + L$):** Eğer $c_T < \beta + L$ ve $V(\tau) - e < 0$ ise saf strateji dengesi bulunmaz; sistem yalnızca bir **karma strateji Nash dengesine $(p^*, q^*)$** oturur. Burada öğretmenin titiz denetim olasılığı ($p^*$) ve öğrencinin YZ/kopya olasılığı ($q^*$) şu denklemlerle belirlenir:

$$
p^* = \frac{e - V(\tau)}{F}, \qquad q^* = \frac{c_T(\rho_{\text{efektif}})}{\beta + L}
$$

Bu kapalı form çözümü, 5 cisim arasındaki gizli dinamiği matematiksel olarak ispatlamaktadır:
* Okul ($B_2$) ve Bakanlık ($B_1$) ek ödev/bürokrasi bindirdikçe $\rho_{\text{efektif}}$ ve dolayısıyla $c_T$ yükselir; denge noktasında öğrencinin **YZ/kopya oranı ($q^*$) doğrudan ve doğrusal olarak artar**.
* Öğretmenin geri besleme gecikmesi ($\tau$) büyüdükçe $V(\tau)$ düşer; sistemin dengede kalabilmesi için öğretmenin daha yüksek oranda ($p^*$) denetim yapması gerekir, fakat bu da $c_T$'yi daha fazla artırarak sistemi Rejim 2'den hızla **Rejim 1'deki kalıcı $(Y, K)$ çöküşüne** iter.
* Veli ($B_4$) baskısı, öğrencinin evde yakalanma/çatışma maliyetini ($F_{\text{veli}}$) artırmaya çalışsa da ebeveynin bilişsel öz-yeterliliği düşük olduğundan $p_{\text{veli}}$ gerçek bir pedagojik doğrulama üretemez; yalnızca ev içi çatışmayı ve $B_4 \to B_3$ sürtüşmesini büyütür.

---

## 3. Küresel Karşılaştırmalı Analiz: 21 Ülkede Yapısal Kriz Rejimleri, Etkileşim Ağırlıkları ve Karşı-Örnekler

### 3.1. Etkileşim Ağırlık Vektörü ($\mathbf{w}_k$) ve Karşı-Örneklerin Konumlandırılması

Eğitimde 5 Cisim Problemi'ne yöneltilebilecek en haklı karşılaştırmalı itiraz, Norveç, İsviçre veya Finlandiya gibi yüksek güvene dayalı Avrupa sistemlerinde günlük yoğun ev ödevi ve merkezi eleme sınavı baskısının Çin veya Güney Kore ile aynı olmadığıdır. Model, beş cismin her ülkede özdeş şiddette çalıştığını **iddia etmez**. Bunun yerine her ülke ($k$) için beş cisim arasındaki gerilimin yoğunlaştığı baskın eksen, beş bileşenli bir **etkileşim ağırlık vektörü** ile temsil edilir:

$$
\mathbf{w}_k = \big(w_{12}^{(k)},\; w_{23}^{(k)},\; w_{35}^{(k)},\; w_{43}^{(k)},\; w_{45}^{(k)}\big)
$$

Burada $w_{12}$ merkezi sınav/hesap verebilirlik baskısını, $w_{23}$ okul içi bürokrasi/ders yükünü, $w_{35}$ ödev/disiplin/YZ kopuşunu, $w_{43}$ veli-öğretmen sürtüşmesini ve $w_{45}$ ev içi ödev/sınav gerilimini ifade eder. Karşı-örnek olarak sıkça anılan **İskandinav ve Alpler modelleri** incelendiğinde mekanizmanın ortadan kalkmadığı, yalnızca ağırlık vektörünün yer değiştirdiği görülür:
* **Norveç'te** ilköğretimde merkezi sınav terörü düşüktür ($w_{12}$ düşük); ancak OECD TALIS 2024 verileri, ağırlığın doğrudan $w_{23}$ ve $w_{35}$ eksenine kaydığını göstermektedir: Norveçli öğretmenlerin **$\%52$'si aşırı ödev/sınav notlandırmadan** (OECD ortalaması $\%40$'ın $12$ puan üzerinde), $\%53$'ü idari yükten ve $\%51$'i öğrencilerin psikososyal iyilik hâlinden sorumlu tutulmaktan yoğun stres duymakta; $30$ yaş altı öğretmenlerin $\%27$'si beş yıl içinde mesleği bırakmayı planlamaktadır (OECD, 2025).
* **İsviçre'de** yüksek ücret ve federal özerklik bulunmasına karşın sözleşme üstü $\%8.6\text{--}\%16$ karşılıksız mesai (LCH, $N = 39{,}600$) ve $\%22$ mesleki tükenmişlik prevalansı (*Swiss Medical Weekly*, 2022) mevcuttur.
* **Finlandiya** (küresel literatürde en sık referans verilen karşı-örnek) geleneksel olarak düşük ödev yükü ve yüksek öğretmen özerkliğiyle ayrışsa da, son dönem OECD TALIS 2024 ve ulusal eğitim verileri, dijital dikkat dağınıklığı, heterojen sınıf içi destek ihtiyacı ve artan idari/psikososyal yük üzerinden öğretmen tükenmişliği ile mesleki cazibe kaybının burada da belirginleştiğini ortaya koymaktadır (OECD, 2025). Dolayısıyla karşı-örnekler 5 cisim modelini yanlışlamamakta; aksine, bir eksendeki baskı düşürüldüğünde sistemik yükün diğer eksenlerde nasıl yeniden belirdiğini göstermektedir.

Beş kıtaya ve $3.5$ milyardan fazla nüfusa yayılan **21 ülkenin** karşılaştırmalı analizi, küresel krizin dört yapısal kümede toplandığını ortaya koymaktadır.

### 3.2. Küme A: Merkezi Eleme ve "Okulu Yutan Gölge Eğitim" Rejimleri (*Çin, Güney Kore, Japonya, Hindistan, Singapur, Mısır, İran, Pakistan*)

*Baskın Eksen:* $w_{12}$ (Merkezi Sınav Elemesi) ve $w_{45} / w_{43}$ (Veli Paniği ve Gölge Eğitim).

* **Hindistan:** NCERT (2022) anketine göre öğrencilerin **$\%81$'i** için temel kaygı kaynağı doğrudan sınavlar ve sınav sonuçlarıdır. NCRB ADSI (2022) kayıtları yalnızca 2022 yılında **$2{,}248$** sınav başarısızlığı intiharını (tüm intiharların $\%7.6$'sı öğrenci) ve sınav hazırlık merkezi Kota'da 2023'te $29$ öğrenci intiharını belgelemektedir (PMC11268324).
* **Singapur (Yüksek Performans ve YZ Paradoksu):** OECD TALIS 2024'te haftalık **$47.3$ saat** ile dünya 3.'sü (MOE verilerinde **$53$ saat**) olan öğretmenler, görev sürelerinin üçte birinden azını ders anlatımına ayırabilmektedir. Öğretmenlerin **$\%75$'i** YZ araçlarını iş akışına entegre etmiş olmasına karşın yüksek stres ve iş-yaşam dengesi krizi Kasım 2025'te parlamento gündemine taşınmıştır (MOE Singapore, 2025). Hanehalkı özel ders harcaması $15$ yılda $680$ milyon SGD'den **$1.8$ milyar SGD'ye** sıçramış, en üst $\%20$'lik gelir grubu en alt $\%20$'den $4.5$ kat fazla savunmacı harcama yapmaktadır (SingStat, 2025).
* **Çin:** Temmuz 2021 tarihli **"Çifte Azaltma" (*Shuangjian*) politikası** ödev ve dershaneleri kısıtlamasına karşın *Zhongkao* ve *Gaokao* eleme yapısını koruduğu için baskı şekil değiştirerek sürmüştür. Şanghay TALIS 2024 verilerinde öğretmenler haftada $46.9$ saat çalışmakta; ebeveynlerin $\%27.3$'ü kaygılarının azalmadığını belirtmekte ve veli katılımı ile eğitim kaygısı arasında $r = 0.886$ ($p < 0.01$) pozitif korelasyon gözlenmektedir (Tandfonline, 2024).
* **Güney Kore ($w_{43}$ Çarpışmasının Zirvesi):** OECD TALIS 2024'te öğretmenlerin bir numaralı stres kaynağı **$\%57$ ($\%56.9$)** ile "veli şikâyet ve kaygılarını ele almak" olarak ölçülmüştür (idari yük $\%50$, sınıf disiplini $\%49$). Mesleğin toplumda değerli görüldüğüne inanan oran 2018'den 2024'e $32$ puan düşerek $\%35$'e, maaş memnuniyeti $20$ puan düşerek $\%29$'a gerilemiştir (OECD, 2025). Ocak 2018 – Haziran 2023 arasında yaklaşık $100$ kamu öğretmeninin intiharı ve Temmuz 2023 Seoi İlkokulu olayı (2022'de velilerin açtığı çocuk istismarı şikâyeti $1{,}702$) sonrası yapılan yasal düzenlemeye rağmen, $11{,}359$ kişilik ankette öğretmenlerin $\%78$'i çalışma koşullarının iyileşmediğini bildirmiştir (CNA, 2024).
* **Japonya (*Karoshi* Sınırında Mesai):** Haftada **$55.1$ saat** ile tüm OECD sistemleri arasında en yüksek çalışma süresine sahiptir (MHLW, 2024; OECD, 2025). Öğretmenler haftada $5.2$ saat saf idari iş yapmakta, $\%63$'ü aşırı idari yükten stres duymakta, $\%27$'si yüksek stres ve $\%14$'ü mesleğinin ruh sağlığına "çok fazla" zarar verdiğini beyan etmektedir (Nippon.com, 2026).
* **Mısır (Fiziksel Kapasite Çöküşü):** Devlet liselerinde sınıfların **$\%80$'i $40$ ve üzeri öğrenci** barındırmakta ve ülke genelinde $250{,}000$ derslik açığı bulunmaktadır (Journal of Educational Review, 2025). Parametrik modelde $\rho_{\text{efektif}} > \%137$ düzeyine çıkan bu ortamda devlet liseleri son iki yılda fiilen boşalmakta; lise son (*Thanaweya Amma*) öğrencilerinin $\%62$'si, 9. sınıf öncesindekilerin $\%73$'ü özel ders almaktadır (ELMPS, 2021). Mısır özel ders pazarının 2024'te $0.78$ milyar USD'den 2033'te $1.75$ milyar USD'ye ulaşması öngörülmektedir (Fast Company Middle East, 2026).
* **İran:** Merkezi üniversite giriş sınavı (*Konkoor*) baskısı altında ülkedeki tüm intiharların **$\%5$'i** doğrudan sınav başarısızlığına bağlanmakta; $16.5$ milyon öğrencinin **$\%43$'ünde** depresyon belirtileri raporlanmaktadır (PMC11268324). Okul içi psikolojik destek sisteminin (NAMAD) işlevsizliği ve özel terapi ücretlerinin $60\text{--}90\text{ USD}$ bandına çıkması aileleri korumasız bırakmaktadır.
* **Pakistan:** $26$ milyon okul dışı çocuğun bulunduğu sistemde (ASER Pakistan, 2024), özel ders (*tuition*) en yoksul çeyrekte $\%6$, üst çeyreklerde $\%11\text{--}\%14$ düzeyindedir. Pencap eyaleti verileri, düşük ücretli kamu öğretmenlerinin ek gelir için okul sonrası özel derse yönelerek sınıf içi özeni zayıflattığını, ailelerin ise mali yük altında ev içi baskıyı artırdığını göstermektedir (Gomal Univ. Journal of Research, 2023).

### 3.3. Küme B: İdari Bürokrasi, Hesap Verebilirlik ve "Görünmez Mesai" Rejimleri (*ABD, Birleşik Krallık, Kanada [Alberta], Avustralya, Almanya*)

*Baskın Eksen:* $w_{23}$ (Veri/Kanıt Bürokrasi Yükü), $w_{43}$ (Veli-Okul Sürtüşmesi) ve $w_{35}$ (YZ Kaçışı).

* **Kanada (Alberta):** OECD TALIS 2024'te öğretmenlerin **$\%42$'si** işinde "çok fazla stres" yaşadığını bildirerek **50'den fazla sistem arasında dünya 1.'si** olmuştur (2018'de $\%27$; OECD ortalaması $\%19$); haftalık çalışma süresi $46.9$ saattir (OECD, 2025).
* **Avustralya:** TALIS 2024'te **$\%34$** yüksek iş stresi ile dünya 2.'sidir. ATWD (2024–2025) verilerine göre tam zamanlı öğretmenler dönem içinde medyan **$50$ saat/hafta** çalışmakta ($\%75$'i $45+$ saat); ayrılmayı düşünenlerin $\%92$'si iş yükünü, $\%63$'ü idari yükü gerekçe göstermekte ve $\%42$'si öğrenci/veli yönetimini temel stres kaynağı olarak bildirmektedir (AITSL, 2024–2025).
* **Amerika Birleşik Devletleri:** RAND (2024, 2025) verilerine göre K–12 öğretmenleri haftada **$53$ saat** çalışırken benzer eğitimli diğer meslekler $44$ saat çalışmakta; ortalama ücretler ($70{,}000\text{ USD}$ vs. $88{,}000\text{ USD}$) geride kalmakta ve yalnızca $\%36$'sı ücretini yeterli bulmaktadır. TALIS 2024'te $\%30$ yüksek stres ve $\%43$ sınıf disiplini stresi kaydedilirken, öğrenci tarafında ödevlerin YZ'ye devri $\%54\text{--}\%69$ bandına ulaşmıştır (Pew Research, 2026; RAND, 2026).
* **Birleşik Krallık (İngiltere):** Merkezi Ofsted denetimleri ve performans tabloları altında tam zamanlı öğretmenler haftada $52.4$ saat (2023) ile $49.3$ saat (ortaöğretim, 2025) çalışmaktadır. Öğretmen ve yöneticilerin $\%54$'ü iş yükünü hem "kabul edilemez" hem de "kontrolü dışında" görmekte; $\%75$'i idari işlere, $\%56$'sı veri kaydetmeye ve $\%46$'sı (2025'te $\%38$) ödev/sınav okumaya aşırı zaman harcamaktadır (UK DfE, 2024, 2025).
* **Almanya:** *Alman Okul Barometresi* (Robert Bosch Stiftung, 2024–2026) öğretmenlerin $\%33$'ünün haftada birkaç kez, $\%10$'unun her gün tükenmişlik hissettiğini ve $\%25$'ten fazlasının ayrılmayı düşündüğünü göstermektedir. Haftada $45+$ saat çalışan lise öğretmenlerinde zihinsel toparlanamama $\%46$'ya, duygusal tükenme $\%32$'ye çıkmaktadır (Böhm vd., 2024). Öğrenci davranışlarını ana sorun gören öğretmen oranı iki yılda $\%35$'ten $\%46$'ya fırlamış; müdürlerin $\%94$'ü desteksiz yük artışından ve $\%82$'si kanıt bürokrasisinden yakınmaktadır (Cornelsen, 2026).

### 3.4. Küme C: Katı Ders Yükü, Destek Açığı ve Refah Devleti Karşı-Örnekleri (*Fransa, İtalya, İspanya, Rusya, Norveç, İsviçre*)

*Baskın Eksen:* $w_{23}$ (Yasal Yük / Destek Eksikliği) ve $w_{35}$ (Notlandırma ve Psikososyal Yük).

* **Rusya:** Ortalama $6$ sınıf $\times 22\text{--}23$ öğrenci ile yasal ders yükünün $\%20\text{--}\%67$ üzerinde çalışılan sistemde öğretmenlerin **$\%75$'inde** tükenmişlik semptomları, **$\%38$'inde** ise işlevselliği bozan akut tükenmişlik evresi tespit edilmiştir. Merkezi *EGE/OGE* sınavlarının yarattığı veli paniği sahte özel ders dolandırıcılıklarına zemin oluşturmaktadır.
* **Fransa:** **1956 tarihli kararname ve genelge** ile ilkokullarda yazılı ev ödevlerini resmen yasaklamış olmasına karşın DEPP ve FCPE (2025) verileri yazılı ödevlerin fiiliyatta sürdüğünü göstermektedir. OECD TALIS 2024'te Fransız ortaokul öğretmenleri yalnızca notlandırmaya haftada **$5.3$ saat** (OECD ortalaması $4.6$ saatin üzerinde) ayırmakta ve $\%18$'i yüksek stres bildirmektedir.
* **İtalya ve İspanya:** İspanya'da ilkokul yıllık yasal ders saati **$880$ saat** (OECD ortalaması $773$ saat), İtalya'da $744\text{--}770$ saat bandında sabittir. Her iki ülkede de öğretmenlerin **$>\%50$'si** (OECD ortalaması $\%31$) destek personeli yetersizliğini ana engel olarak raporlamakta; koşullar İspanya'da ulusal grevlere yol açmaktadır (OECD, 2025; Education International, 2025).
* **Norveç ve İsviçre (Refah Devleti Karşı-Örnekleri):** Norveç'te öğretmenlerin $\%53$'ü idari yükten, **$\%52$'si aşırı notlandırmadan**, $\%51$'i psikososyal sorumluluktan stres duymakta; toplumsal değer algısı $\%18$'e ($-16$ puan) düşmüş ve $30$ yaş altında ayrılma niyeti $\%27$'ye ($+18$ puan) tırmanmıştır (OECD, 2025; ayrıca ev ödevinin sınıfsal eşitsizliği yeniden üretimi için bkz. Bæck, 2010, 2017). İsviçre'de ise dünyanın en yüksek maaşlarına karşın $\%8.6\text{--}\%16$ karşılıksız fazla mesai ve $\%22$ genel tükenmişlik prevalansı ($95\%$ GA $\%21\text{--}\%23$) saptanmıştır (Education International, 2019; *Swiss Medical Weekly*, 2022; SKBF-CSRE, 2026).

### 3.5. Küme D: Sınıf İçi Disiplin Kaybı ve Kurumsal Parçalanma Rejimleri (*Brezilya, Arjantin*)

*Baskın Eksen:* $w_{35}$ (Yüksek Disiplin Kaybı $\delta$) ve $w_{23}$ (Parçalı Emek Rejimi).

* **Brezilya:** OECD TALIS 2024'te öğretmenler ders süresinin **$\%21$'ini (her 5 saatten 1'ini)** yalnızca sınıf disiplini sağlamaya harcamakta ($\delta = 0.21$); öğretmenlerin $>\%50$'si yoğun gürültü ve düzensizlik bildirmektedir. Haftalık çalışma süresi 2018'den bu yana $+5$ saat artarken, mesleğin toplumda değerli görüldüğüne inanan oran yalnızca **$\%14$** düzeyindedir (OECD, 2025).
* **Arjantin (*Profesor Taxi*):** Saatlik sözleşme parçalanması nedeniyle ortaöğretim öğretmenleri tek okulda ortalama haftada yaklaşık $9$ saat ($12$ ders) bloklarla çalışıp geçim için birden fazla okul arasında mekik dokumaktadır (Pritchett, 2019). Bu yapısal parçalanma, öğretmenin zihninde takip etmek zorunda olduğu toplam öğrenci havuzunu ($N_{\text{öğrenci}}$) katlayarak bireysel değerlendirmeyi imkânsızlaştırmaktadır.

### 3.6. 21 Ülkelik Birleştirilmiş Karşılaştırmalı Ampirik Matris

**Tablo 2: 21 Ülkede Yapısal Kümeler, Baskın Etkileşim Eksenleri ve Ampirik Göstergeler**

| Ülke / Sistem | Küme | Baskın Eksen ($\mathbf{w}_k$) | Temel Çalışma / Yük Göstergesi | Baskın Stres / Kriz Metriği | Statü / Ayrılma / Aile-Öğrenci Etkisi | Birincil Kaynaklar |
| :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **OECD Ortalaması** | *Ref.* | $w_{23}, w_{43}, w_{35}$ | $41.0$ sa/hf ($\%43$ ders, $\%9$ notlandırma) | $\%52$ idari, $\%45$ başarı, $\%42$ veli, $\%40$ notlandırma | $\%39$ maaş; $\%22$ değer; $<30$ yaş $\%20$ çıkış | OECD TALIS 2024 (2025); PISA 2022 |
| **Hindistan** | A | $w_{12}, w_{45}$ | Kalabalık sınıflar + koçluk ekosistemi | Öğrencilerin $\%81$'i sınav kaygılı; $2{,}248$ sınav intiharı | Kota'da $29$ intihar (2023); intiharların $\%7.6$'sı öğrenci | NCERT (2022); NCRB (2023); PMC11268324 |
| **Singapur** | A | $w_{12}, w_{23}, w_{45}$ | $47.3$ sa/hf (TALIS #3); MOE $53$ sa/hf | Ders $<1/3$; $\%75$ YZ kullanımına karşın yüksek stres | Hanehalkı özel ders $1.8$ mlr SGD ($4.5\times$ gelir farkı) | OECD TALIS 2024; SingStat (2025); MOE (2025) |
| **Çin (Şanghay)** | A | $w_{12}, w_{45}$ | $46.9$ sa/hf (ders anlatımı $<1/3$) | Veli katılımı–kaygı $r = 0.886$ ($p < 0.01$) | Çifte Azaltma sonrası $\%27.3$ kaygı azalmadı | OECD TALIS 2024; Tandfonline (2024); Liu & Feng (2026) |
| **Güney Kore** | A | $w_{43}, w_{12}$ | Okul + paralel *Hagwon* baskısı | $\%57$ veli şikâyet/kaygı stresi; $\%50$ idari | $\%35$ değer ($-32$ p); $\%29$ maaş; $\%78$ iyileşme yok | OECD TALIS 2024; CNA (2024); Preprints.org (2025) |
| **Japonya** | A | $w_{23}, w_{12}$ | $55.1$ sa/hf (OECD zirvesi); $5.2$ sa idari | $\%63$ idari stres; $\%27$ yüksek stres; $\%14$ ruh sağlığı | *Karoshi* sınırında çalışma kültürü | OECD TALIS 2024; MHLW (2024); Nippon.com (2026) |
| **Mısır** | A | $w_{12}, w_{35}$ | Sınıfların $\%80$'i $40+$ öğrenci; $250\text{k}$ açık | Devlet liselerinde değerlendirme çöküşü ($\rho > \%137$) | Lise son $\%62$, 9. sınıf öncesi $\%73$ özel ders | ELMPS (2021); JER (2025); Fast Company ME (2026) |
| **İran** | A | $w_{12}, w_{45}$ | Merkezi *Konkoor* eleme sistemi | Tüm intiharların $\%5$'i sınav başarısızlığı | $16.5\text{M}$ öğrencinin $\%43$'ünde depresyon | PMC11268324 |
| **Pakistan** | A | $w_{12}, w_{23}$ | $26\text{M}$ okul dışı çocuk; düşük ücret | Kamu öğretmeninin özel derse kayması | Özel ders alt $\%6$, üst $\%11\text{--}\%14$; velide baskı | ASER Pakistan (2024); Gomal Univ. J. Res. (2023) |
| **Kanada (Alberta)** | B | $w_{23}, w_{43}$ | $46.9$ sa/hf (küresel #4) | $\%42$ çok yüksek stres (50+ sistemde #1) | 2018'den ($\%27$) bu yana $+15$ puan sıçrama | OECD TALIS 2024 (2025) |
| **Avustralya** | B | $w_{23}, w_{43}$ | Medyan $50$ sa/hf ($\%75$'i $45+$ sa) | $\%34$ yüksek stres (#2); $\%42$ veli/öğrenci | Ayrılmak isteyenlerin $\%92$'si iş yükü diyor | AITSL/ATWD (2024–2025); OECD TALIS 2024 |
| **ABD** | B | $w_{23}, w_{35}$ | $53.0$ sa/hf (benzer meslekler $44.0$ sa) | $\%30$ stres; $\%43$ disiplin; $\%54\text{--}\%69$ YZ | $\%36$ ücret yeterliliği ($\$70\text{k}$ vs. $\$88\text{k}$) | RAND (2024–2026); Pew (2025, 2026); TALIS 2024 |
| **Birleşik Krallık** | B | $w_{12}, w_{23}$ | $52.4$ sa (2023); $49.3$ sa (2025) | $\%75$ idari; $\%56$ veri; $\%46 \to \%38$ notlandırma | $\%54$ iş yükü kontrol dışı; müdür $58.2$ sa | UK DfE Wave 2 (2024) & Wave 4 (2025) |
| **Almanya** | B | $w_{23}, w_{35}, w_{43}$ | $\%46$ toparlanamama ($45+$ sa lise) | $\%33$ sık, $\%10$ günlük tükenme; müdür $\%94$ yük | $\%25+$ çıkış niyeti; veli $\%23$ desteksiz | Robert Bosch Stiftung (2024–2026); Cornelsen (2026) |
| **Rusya** | C | $w_{23}, w_{12}$ | $6$ sınıf $\times 22\text{--}23$ öğrenci ($+\%20\text{--}\%67$) | $\%75$ tükenmişlik semptomu, $\%38$ akut | EGE/OGE veli paniği ve sahte kurs artışı | Rus Tükenmişlik Araştırmaları (2016, 2022) |
| **Fransa** | C | $w_{35}, w_{45}$ | $5.3$ sa/hf yalnızca notlandırma | $\%18$ stres; 1956 yasağına rağmen fiilî ödev | Aile kültürel sermayesi üzerinden eşitsizlik | OECD TALIS 2024; Circulaire 1956; FCPE (2025) |
| **İtalya** | C | $w_{23}$ | İlkokul $744\text{--}770$ sa/yıl katı yük | $>\%50$ destek personeli eksikliği | Pedagojik destek yokluğu altında yıpranma | OECD TALIS 2024; EI-IE (2025) |
| **İspanya** | C | $w_{23}$ | İlkokul $880$ sa/yıl (OECD ort. $773$) | $>\%50$ destek personeli eksikliği | Çalışma koşulları kaynaklı ulusal grevler | OECD TALIS 2024; Education International (2025) |
| **Norveç** | C | $w_{35}, w_{23}$ | Yüksek notlandırma ve psikososyal pay | $\%53$ idari, $\%52$ notlandırma, $\%51$ psikososyal | $\%18$ değer ($-16$ p); $<30$ yaş $\%27$ çıkış ($+18$ p) | OECD TALIS 2024; Bæck (2010, 2017) |
| **İsviçre** | C | $w_{23}, w_{45}$ | Sözleşme üstü $\%8.6\text{--}\%16$ fazla mesai | $\%22$ mesleki tükenmişlik ($95\%$ GA $\%21\text{--}\%23$) | Yüksek ücrete karşın tükenme ve ev gerilimi | LCH ($N=39{,}600$); *Swiss Med. Wkly.* (2022); SKBF (2026) |
| **Brezilya** | D | $w_{35}$ | Haftalık çalışma $+5$ sa (2018–2024) | Dersin $\%21$'i disipline ($\delta=0.21$); $>\%50$ gürültü | Mesleki toplumsal değer algısı yalnızca $\%14$ | OECD TALIS 2024 (2025) |
| **Arjantin** | D | $w_{23}, w_{35}$ | Tek okulda $\sim 9$ sa/hf parçalı sözleşme | Çoklu okul mekiği (*Profesor Taxi*) | Öğrenci havuzu katlanması ve takip imkânsızlığı | Pritchett (2019); UNESCO (2026) |

---

## 4. Sosyal Medya Söylem Analizi: İkincil Literatür Sentezi Protokolü ve Şikâyet Taksonomisi

### 4.1. Metodolojik Şeffaflık Beyanı ve Sentez Protokolü

Sosyal medya temelli çalışmalarda **birincil veri kazıması (*primary scraping/API collection*)** ile **yayımlanmış hesaplamalı araştırmaların ikincil sentezi (*secondary synthesis*)** arasındaki sınırın açıkça çizilmesi zorunludur. Bu makale, **herhangi bir sosyal medya platformundan birincil ham veri toplama, API kazıması veya yeniden kodlama yapmamıştır**. Bunun yerine, kurumsal anketlerde sosyal beğenirlik yanlılığı nedeniyle filtrelenebilen aktör gerilimlerini çapraz doğrulamak amacıyla, **2022–2026** yılları arasında hakemli dergilerde, doktora tezlerinde ve açık ön baskı sunucularında yayımlanmış dört büyük hesaplamalı içerik analizi ve Doğal Dil İşleme (NLP) çalışmasının **ikincil tematik sentezi** yürütülmüştür.

**Dahil Etme Ölçütleri:** (1) En az bir eğitim aktörünün ($B_3, B_4, B_5$) şikâyet ve deneyimlerini kamusal/yarı-anonim dijital platformlar üzerinden incelemesi, (2) açık örneklem büyüklüğü veya sistematik kodlama/NLP mimarisi (manuel içerik kodlaması, LDA konu modelleme, BERT/BiLSTM duygu sınıflandırması veya etkileşim skorlaması) raporlaması ve (3) Batı (İngilizce) ve Doğu Asya (Çince, Korece) dijital ekosistemlerini birlikte kapsayarak tek-kültür yanlılığını sınırlaması. Özgün çalışmalarda raporlanan kodlama şemaları, örneklem büyüklükleri ($N$) ve analiz teknikleri Tablo 3'te şeffaf biçimde ayrıştırılmıştır.

### 4.2. Platform Bazlı Bulgular

1. **Reddit (`r/Teachers` — İngilizce, ABD Ağırlıklı):** *Information and Learning Sciences* dergisinde yayımlanan çalışma (Emerald, 2024), `r/Teachers` alt-topluluğunda paylaşılan $N = 2{,}445$ "Yeni Öğretmen" etiketli gönderiyi altı turlu yapılandırılmış manuel kodlama süreciyle analiz etmiş; doğrudan mesleki zorluk içeren $1{,}246$ gönderiyi dokuz sosyo-ekolojik kategoride sınıflandırmıştır: (i) yüksek iş yükü ve ölçme-değerlendirme darboğazı, (ii) sınıf yönetimi ve davranışsal çöküş, (iii) okul yönetiminden yetersiz destek, (iv) veli iletişimi ve çatışmaları (*"Karents"* söylemi ve mesai dışı mesaj baskısı), (v) planlama yükü, (vi) kişisel kaygılar/tükenmişlik, (vii) meslektaş izolasyonu, (viii) istihdam marjinalizasyonu ve (ix) çoklu kesişimler.
2. **TikTok (`#TeacherQuitTok` — İngilizce):** **Kaiser (2023)** (*School Leadership Review*), içerik analizi sonucunda deneyim süresini belirten öğretmenlerin genel ortalamasının **$9.5$ yıl**, istifa eden veya ayrılmayı planlayanların ortalamasının ise **$8.6$ yıl** olduğunu saptamıştır —bu bulgu, ayrılışların yalnızca mesleğe yeni başlayanlarla sınırlı olmadığını göstermektedir. Etkileşim skorlarında "Kişisel Sağlık ve İyi Oluş" teması ($16.87$), "Kariyer Geçişi" temasının ($12.11$) belirgin biçimde önünde yer almıştır. **Richardson (2025)** ise doktora tezinde multimodal söylem analiziyle öğretmenlerin sınıf içi şiddeti, idari örtbası ve ruhsal çöküşü kamusallaştırarak geleneksel mesleki sessizlik tabusunu kırdıklarını belgelemiştir.
3. **Sina Weibo (Çin — Çince):** "Çifte Azaltma" politikasına yönelik kamuoyu tepkilerini inceleyen **Jia ve Peng (2022)** (LDA konu modelleme + Attn-BiLSTM duygu analizi) ile **Liu ve Feng (2026)** (*PLoS One*, ince ayarlı Çince BERT + LDA), on binlerce mikroblog gönderisini dört tematik kümede gruplandırmıştır: *(i) Politika Uygulaması, (ii) Kurumsal Denetim, (iii) Sektörel Etki* ve *(iv) Kamuoyu/Veli Geri Bildirimi*. Her iki NLP çalışması da ödev ve dershane kısıtlamalarına rağmen ebeveyn söyleminde **"gelecek kaygısı", "sınav adaletsizliği" ve "ev içi ödev gözetimi yükünün artması"** kaynaklı negatif duygu dalgalarının sürdüğünü doğrulamaktadır.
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

**Tek-Cisim Müdahalelerinin Ampirik Politika Direnci:** 21 ülkelik veri seti, Meadows'un (1999) politika direnci teoremini dört doğal deneyle doğrulamaktadır:
1. **Yalnızca $B_3$ ücretini maksimize etmek (İsviçre):** $B_2$ ve $B_4$ baskı vektörlerini silmediğinden $\%22$ tükenmişlik ve $\%8.6\text{--}\%16$ karşılıksız mesai sürmektedir.
2. **Yalnızca $B_3$'e YZ araçları sağlamak (Singapur):** Öğretmenlerin $\%75$'i YZ kullanmasına rağmen çalışma süresi $47.3\text{--}53$ saat ve özel ders pazarı $1.8$ milyar SGD bandında kalmıştır.
3. **Yalnızca $B_5$ ödevini yasaklamak (Fransa 1956, Çin 2021):** $B_1$ ve $B_2$'nin sınav eleme mimarisi korunduğu için basınç yer altına ve $B_4$ kaygısına ($r = 0.886$) kaymıştır.
4. **Yalnızca $B_3$ yükünü $B_4$'e devretmek ("Veli İşbirliği"):** Ev içi çatışmayı büyütmüş ve kaygılı veliyi $B_3$'e karşı cephelendirerek geri tepmiştir (Güney Kore vakası).

---

## 6. Metodolojik Sınırlılıklar ve Kapsam Sınırları

### 6.1. Gölge Eğitim (*Shadow Education*) ve EdTech/YZ Platformlarının Konumu: Neden 6. ve 7. Cisim Değil?

Hakem değerlendirmesinde haklı olarak gündeme gelebilecek temel bir kuramsal soru, başta **Türkiye** (*dershane, özel öğretim kursu ve test yayıncılığı ekosistemi*), **Güney Kore** (*hagwon*), **Japonya** (*juku*), **Çin**, **Hindistan** (*Kota koçluk merkezleri*), **Mısır** ve **Singapur** olmak üzere devasa bir piyasa oluşturan **gölge eğitim sektörünün** ve küresel ölçekte ödev mimarisini dönüştüren **EdTech/üretken YZ platformlarının** neden ayrı birer "6. ve 7. cisim" olarak modele alınmadığıdır.

Bu çalışmada modelin beş cisimle sınırlandırılması, iki metodolojik gerekçeye dayanmaktadır:
1. **Kurumsal Kurucu Çekirdek ve Model Tutumluluğu (*Parsimony*):** $B_1\text{--}B_5$, modern kitle eğitiminin anayasal ve evrensel olarak var olan zorunlu kurucu aktörleridir; gölge eğitim ve ticari YZ platformları ise tüm ülkelerde ve tüm dönemlerde aynı kurumsal zorunlulukla mevcut değildir.
2. **İçsel Taşma ve Yükseltme Kanalları (*Endogenous Spillover and Amplification Channels*):** Gölge eğitim ve YZ/EdTech, 5 cisim probleminden bağımsız dışsal nedenler değil, bizzat bu beş cismin kilitlenmesinden doğan **yapısal yarıkları dolduran içsel piyasa tepkileridir**. Gölge eğitim, $B_1$'in yüksek riskli sınav elemesi ile $B_3$'ün parametrik kapasite çöküşü ($\rho_{\text{efektif}} > 1$) arasındaki boşluktan beslenir; YZ ile ödev tasfiyesi ise $B_3$'ün denetim imkânsızlığı ($p \to 0$) ile $B_5$'in anlık geri besleme açığı ($\tau \gg 0$) arasındaki yarığa yerleşir. Dolayısıyla bu aktörler çekirdek modelde ayrı birer cisim olarak değil, **sistemin basıncını dışsallaştıran ve döngüleri hızlandıran sınır koşulları (forcing/amplification fields)** olarak konumlandırılmıştır. Gelecekteki genişletilmiş modellerin (özellikle Türkiye ve Doğu Asya odaklı çalışmalarda) bu iki piyasa aktörünü açık değişkenler olarak içeren $7$-cisimli varyantları test etmesi verimli bir araştırma alanıdır.

### 6.2. İkincil Veri ve Ölçüm Heterojenliği

21 ülkelik karşılaştırmada OECD TALIS 2024 ve PISA 2022 gibi standardize uluslararası veri setlerinin yanı sıra ulusal anketler (RAND, UK DfE, AITSL, NCERT, Robert Bosch Stiftung, Cornelsen, LCH, ASER) sentezlenmiştir. Ulusal anketlerin soru ölçekleri, örnekleme yılları ve referans kitleleri birebir özdeş olmadığından, Tablo 2'deki değerler mutlak puan sıralaması olarak değil, **yapısal küme ve etkileşim örüntüsü kanıtı** olarak yorumlanmalıdır.

### 6.3. Sosyal Medya Temsiliyet Yanlılığı

Bölüm 4'te sentezlenen Reddit, TikTok, Weibo ve Indischool araştırmaları, yüksek duygusal yoğunluk ve kendini seçme yanlılığı (*self-selection bias*) barındıran dijital karşı-kamusal alanlara dayanır. Bu nedenle sosyal medya bulguları nüfus geneli prevalans tahmini olarak değil, anket verilerindeki (TALIS/RAND/DfE) istatistiksel eğilimlerin mekanizmasını açıklayan **nitel-hesaplamalı çapraz doğrulama** olarak kullanılmıştır.

### 6.4. Teşhis Kısıtı ve Gelecek Araştırma Gündemi

Makale, ampirik veri üzerine kalibre edilmiş bir Ajan Tabanlı Simülasyon (ABM) veya politika değerlendirmesi içermemektedir. Gelecekteki çalışmalar, burada türetilen $\rho_{\text{efektif}}$, $S_{\text{kritik}}$, CLD döngüleri ve $(p^*, q^*)$ Denetim Oyunu denklemlerini boylamsal okul verileriyle sınayabilir.

---

## 7. Tartışma ve Sonuç: Kötücül Bir Problemin Reçetesiz Anatomisi

Beş kıtaya ve $3.5$ milyardan fazla dünya nüfusuna yayılan 21 ülkenin karşılaştırmalı verileri, çağdaş kitle eğitimi krizinin bireysel ahlaki zaaflarla ("tembel öğrenci", "ilgisiz veli", "özverisiz öğretmen") veya tekil bütçe/teknoloji eksiklikleriyle açıklanamayacağını ortaya koymaktadır. **Eğitimde 5 Cisim Problemi**, farklı sosyoekonomik ve kültürel rejimlerde yalnızca baskın etkileşim ağırlığı ($\mathbf{w}_k$) yer değiştiren evrensel bir sistemik kilitlenmedir:

1. **Parametrik Zaman-Bütçe İhlali ($B_3$):** Çok boyutlu duyarlılık analizi, sınıf mevcudunun $15\text{--}45$ aralığında olduğu tüm gerçekçi kitle eğitimi profillerinde titiz günlük ödev değerlendirmesinin sürdürülebilir eşiği ($\rho^* = \%20$) aştığını; açık uçlu sınavlarda ($S_{\text{kritik}} = 19.2$) ve kalabalık sınıflarda ($\rho_{\text{efektif}} = \%137.9$) fiziksel imkânsızlık bölgesine girdiğini göstermektedir.
2. **Oyun Teorik Çöküş ve Teknolojik Kaçış ($B_3 \leftrightarrow B_5$):** Denetim Oyunu analizi, artan $\rho_{\text{efektif}}$ maliyetinin öğretmeni yüzeysel kontrole ($Y$), gecikmeli geri besleme ($\tau$) altındaki hiperbolik iskontonun ise öğrenciyi üretken YZ ile ödev tasfiyesine ($K$) iterek sistemi toplumsal olarak yıkıcı $(Y, K)$ Nash dengesinde kilitlediğini kanıtlamaktadır.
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
* UNESCO. (2026, October). *Global Report on Teachers: Addressing the 50 Million Teacher Shortage for Education 2030*.