---
title: "Eğitim Endüstrisinde Beş Cisim Problemi: Ödev ve Ölçme-Değerlendirme Talepleri Ülkelerin Millî Eğitiminden Sorumlu Kurumları, Okul, Öğretmen, Veli ve Öğrenci Arasında Nasıl Taşınır? - Öğrenci Çalışma Kâğıdı"
author: "H.P. Dalkıran"
date: "22.12.2026"
license: "CC BY 4.0"
source_article: "https://github.com/polatdalkiran/hpd-articles/blob/main/articles/5-body-problem-in-education/article.tr.md"
source_doi: "PENDING: DOI"
generator_agent: "feynman-tutor"
---

# Eğitim Endüstrisinde Beş Cisim Problemi: Sınava Hazırlık Öğrenci Çalışma Kâğıdı

> **Çalışma Rehberi Notu (`feynman-tutor`):** İlk ilkelerden yola çıkan bu çalışma kâğıdı, kaynak önbaskıyı sezgisel kavramlara, görsel modellere ve aktif hatırlama alıştırmalarına dönüştürür; tamamı `article.tr.md` metnine dayanır. Hiçbir politika, öğretim yöntemi veya yazılım çözümü önermez. Kesin atıfları ve ampirik ayrıntıları birincil yayından doğrulayın:
> **[Kaynak Makale ve Zenodo Kaydı](https://github.com/polatdalkiran/hpd-articles/blob/main/articles/5-body-problem-in-education/article.tr.md)** (Zenodo kaydı: `PENDING: Zenodo DOI URL`) | **Depo Metni:** [article.tr.md](https://github.com/polatdalkiran/hpd-articles/blob/main/articles/5-body-problem-in-education/article.tr.md) | **DOI:** `PENDING: DOI` | **Sürüm:** `2.3.0-onbaski` | **Tarih:** `22.12.2026` | **Lisans:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

> **Yazarın Kapsamı, Konumu ve Yalnızca-Tanı İlkesi:** Yazarın 26 önermesinin hiçbiri evrensel olarak deneyimlenmiş ya da kanıtlanmış bir doğru olarak öne sürülmez. Her önerme, **H.P. Dalkıran**'ın başlangıçta **Türkiye** özelindeki yaşam döngüsü gözlemlerinden çıkardığı bir çıkarımdır; diğer ülkelerdeki yansımaları incelemeyi ve kültürel ile bölgesel yeni çalışmaları tetiklemeyi amaçlar. Yazar, öğrencilerin üstbiliş ve ödev iş akışlarına odaklanan **UnTrap** adlı eğitim yazılımı uygulamasını geliştirmekte olduğunu somut bir çıkar çatışması olarak beyan eder; katı yalnızca-tanı tasarımı bu yanlılık riskini azaltır.

> **Önerilen Okuma Yöntemi:** İlk okuyuşta uzun metni ve formülleri baştan sona sırayla okumayın. Temel bulguları ve henüz sınanmamış dokuz önermeyi (`T3, T4, S4, S6, P1, P6, K1, M1, X1`) kavramak için **önce Bölüm 14'e (Sonuç ve Gelecek Araştırmalar Gündemi)** göz atın; ardından gerektiğinde biçimsel model, ülke verileri ve ampirik yargılar için **Bölüm 2–13** arasını inceleyin.

---

## 1. Merak Kancası ve 100 Saniyelik Özet

- **Açılış Sorusu / Çelişki:** *10 soruluk bir ödevi vermek öğretmenin iki dakikasını alırken aynı kâğıtları 100 öğrenci için özenle kontrol etmek günde neredeyse üç saat sürüyorsa ve öğretmen bu süreyi bulamıyorsa, aradaki faturayı sessizce kim öder?*
- **Temel Sorun:** Kitlesel eğitim **asimetrik doğrulama maliyeti** üzerinde işler: ödev hazırlamak dakikalar sürerken her öğrencinin çalışmayı gerçekten yapıp anlamadığını dürüstçe kontrol etmek saatler gerektirir. Yazarın temel senaryosunda gereken süre (**13,9 saat/hafta**), OECD TALIS 2024 haftalık notlama ortalamasının (**4,6 saat/hafta**) üç katını aşar.
- **Bu Makalenin Önerdiği Çerçeve:** (1) **ülkelerin millî eğitiminden sorumlu kurumları** (bakanlıklar, federal ya da eyalet daireleri ve ulusal eğitim otoriteleri), (2) **okullar**, (3) **öğretmenler**, (4) **veliler** ve (5) **öğrenciler** arasında kurulan, yalnızca tanı amaçlı bir **beş cisim problemi** yaklaşımı. Çerçeve; kapasite sınırları, denetim oyunu, hiperbolik iskonto, doğrusal geri besleme matrisi (`x_{t+1} = J x_t + z_t`) ve **26 yazar önermesi** (`T1–X1`) üzerinden biçimlendirilir.
- **Doğrulanmış Temel Kanıtlar:** **275 kaynak** (**115** tam metin, **95** yalnızca özet, **65** yalnızca üstveri ve asla atıf yapılmamış; **320/320** birebir doğrulanmış alıntı satırı), ulusal göstergeler ve sekiz dilde **18.695** kamuya açık gönderiden oluşan model kodlamalı bir örneklem (**2.328** kodlanmış; **723** şikâyet; **419** çift kodlanmış) tarandı. Sonuçta **0** önerme tam desteklendi, **11** önerme kısmen desteklendi, **6** önerme tartışmalı kaldı, **0** önerme çürütüldü ve **9** önerme sınanmadı.
- **Sınır / Ana Kısıt:** Yayımlanmış araştırmalar genellikle her seferinde tek bir aktörü ölçer; kitaplıktaki hiçbir çalışma beş kesimi birlikte kapsayan etkileşim matrisi $J$'yi ya da kararlılık ölçütü $r(J)$'yi tahmin etmemiştir. Biçimsel modelin ampirik olarak uyumlandırılmış parametresi yoktur; sosyal derlem de insan kodlayıcı olmadan model tarafından kodlanmıştır (kamuoyu yaygınlığını değil, örneklenen sorguları betimler).
- **Bugün Neden Önemli:** Üretken yapay zekâ öğrencilerin kestirme yol maliyetini düşürüp tespiti bulanıklaştırırken yüksek riskli sınavlar talebi yüksek tutar. Kontrol maliyetini beş grup boyunca kimin üstlendiği ölçülmeden yalnızca tek bir kesime odaklanan düzenlemeler, yükü ortadan kaldırmak yerine komşu kesime kaydırma riski taşır.

---

## 2. Terimden Sezgiye Sözlük

| Akademik Terim | Yalın Türkçe Anlamı | Günlük Hayat Benzetmesi | Makaledeki İşlevi |
|---|---|---|---|
| **Beş Cisim Problemi** | **Ulusal eğitim kurumları**, okullar, öğretmenler, veliler ve öğrencilerden oluşan beş aktörlü bağlı sistem; bir kesimdeki baskı diğerlerine taşar. | Buz üzerinde el ele tutuşmuş beş patenci: biri ani bir çekiş yaptığında diğerlerinin dengesi bozulur. | Ana kavramsal çerçeve (birebir yörünge fiziği değildir; güç eşit değildir ve zaman ölçekleri gün, ay ve yıl olarak ayrışır). |
| **Asimetrik Doğrulama Maliyeti** | Ödev ve sınav vermek hızlıdır; her yanıtı dürüstçe kontrol etmek yavaştır. | 100 park cezası kesmek bir dakika sürer; yüzüne birden mahkemede itirazı incelemek günler alır. | Öğretmen, öğrenci, veli ve kurumlar arasında dolaşan temel darboğaz. |
| **Kapasite Eşiği** ($\bar q$, $u$, $M_{\text{crit}}$) | Haftalık $C$ saati, $N$ öğrenci, $n$ madde ve madde başına $\tau$ süresi verildiğinde öğretmenin gerçekten inceleyebileceği çalışma payı ($\bar q$) tavanı. | Tek espresso makineli bir kafe: siparişler makine sınırını aştığında kahveler aceleye gelir ya da atlanır. | Yönetilebilir kontrol ($u \le 1$) ile aşırı yükü ($u > 1$) ayırır ve kritik sınıf mevcudunu ($M_{\text{crit}}(\rho^*)$) belirler. |
| **Denetim Oyunu** | Öğrencinin **çalışmak** ya da **kaçınmak**, öğretmenin ise **kontrol etmek** ya da **atlamak** arasında seçim yaptığı oyun kuramı modeli. | Metro hattındaki bilet kontrolörleri: yolcular bilet ücretini, yakalanma olasılığı ve ceza ile tartar. | **Rejim 2**'yi (kısmi rastgele kontrol, $q^*, s^*$) **Rejim 1**'den (kapasite tuzağı: $s = 1, q = \bar q$) ayırır. |
| **Hiperbolik İskonto** ($V(\Delta_f)$) | Bekleme süresi $\Delta_f$ uzadıkça gelecekteki ödüllerin çekiciliği hızla düşer: $V(\Delta_f) = A_r / (1 + \kappa \Delta_f)$. | Hemen alınan bir atıştırmalık, bir ay sonra gelecek biraz daha değerli hediye çekinden daha cazip gelir. | Geciken sınav notlarının anlık telefon veya oyun ödülleriyle neden zor yarıştığını ve eğilimi ($g$) nasıl büyüttüğünü açıklar. |
| **Goodhart Yasası** (4 tür) | Bir puan yüksek riskli hedefe dönüştüğünde kurumlar asıl öğrenme yerine puanı yükseltmeye yönelir (regresyonsal, uç değer, nedensel, hasmane). | Çağrı merkezi çalışanlarına yalnızca "saatte kapatılan çağrı" sayısına göre prim vermek sorun çözmeyi değil telefonu erken kapatmayı doğurur. | Müfredat daralmasını (Au, 2007), Chicago puan hedeflemesini (Neal & Schanzenbach, 2010) ve taktiksel not itirazlarını (Ofqual, 2014) açıklar. |
| **Ters Nedensellik** | Neden ile sonucun ilk bakışta sanılanın tersi yönde işlemesi. | Şemsiye taşımak yağmurla birlikte görülür ama yağmuru şemsiyeler başlatmaz. | Veli ödev yardımının puanlarla negatif ilişkisini açıklar: zorlanan çocuk daha sıkı veli denetimi çeker (Dumont vd., 2014). |
| **Üretken Yapay Zekâya Yük Devri** | Zihinsel çabayı kendisi harcamak yerine ödevi sohbet botlarıyla tamamlamak. | Spor salonunda merdiven çıkmak yerine yürüyen merdiven kullanmak: yukarı çabuk çıkarsın ama bacakların çalışmaz. | Kestirme yol maliyetini ($c_a$) ve tespit olasılığını ($d$) düşürerek oyunu Rejim 1 tuzağına iter. |
| **Gölge Eğitim** | Örgün okulun yanında işleyen ücretli özel ders, dershane ve sınava hazırlık piyasası. | Fabrika çıkışlı sileceğe güvenmeyip cama ikinci bir özel silecek taktırmak. | Resmi ödev sınırları geldiğinde aile sınav kaygısını emer (ör. Güney Kore'de 2024'te %80,0 katılım). |
| **Spektral Yarıçap** ($r(J)$) | Doğrusal bağlı bir sistemde şokların sönümlenip sönümlenmediğini ($r(J) < 1$) yoksa büyüyüp büyümediğini ($r(J) > 1$) özetleyen tek sayı. | Mikrofon uğultusu: eşiğin altında ses kaybolur, üstünde giderek şiddetlenir. | `X1` önermesinin biçimsel sınamasıdır; tüm aktörler arası bağlantılar ($J$) ölçülmediği için henüz sınanmamıştır. |
| **Kanıt Dereceleri (A–D)** | Her yargının arkasındaki en güçlü çalışmanın dört basamaklı ölçeği (A: sentezler/sayımlar/büyük anketler; B: deneyler/boylamsal; C: kesitsel/sendika yoklamaları; D: haber/sosyal gönderi). | Hava tahmini güven ölçeği: uydu topluluk modeli ile mutfak penceresinden dışarı bakmak arasındaki fark. | Büyük temsili anketleri sendika yoklamalarından, basından ve model kodlamalı gönderilerden ayırır. |
| **Yalnızca-Tanı Kapsamı** | Hiçbir politika, öğretim veya yazılım çözümü önermeden ya da sıralamadan mekanizmanın nasıl işlediğini haritalamak. | Ameliyat veya ilaç yazmadan önce röntgen filmini doğru okumak. | Savunuculuk yanlılığını önler (özellikle yazarın UnTrap çıkar çatışması beyanı karşısında) ve ölçülmemiş parametrelere saygı gösterir. |

---

## 3. İlk İlkelerden Kavram Haritası ve Görsel Modeller

### Diyagram 1 - Birbirine Bağlı Beş Cisim ve Hipotez Döngüleri

Oklar yazarın *hipotez niteliğindeki* nedensel yönlerini gösterir (tüm sistem için ölçülmüş güçler değildir). **1. Cisim** için v2.3.0 tanımı kullanılmıştır: **Ülkelerin Millî Eğitiminden Sorumlu Kurumları**.

```mermaid
flowchart LR
    B1["1. Ulusal Eğitim Kurumları (Bakanlıklar, Federal/Eyalet Daireleri)"]
    B2["2. Okullar (Yöneticiler, Sınav Hedefleri, Denetim)"]
    B3["3. Öğretmenler (Kontrol Yükü L, Kapasite C)"]
    B4["4. Öğrenciler (Çaba ve Kaçınma / YZ S)"]
    B5["5. Veliler (Ev Denetimi ve Talep P)"]

    B1 -->|"A'dan H'ye: Hedef (+) veya Sınır (-)"| B2
    B2 -->|"H'den L'ye: Artan Hacim (+) ve R4 Ölçüt Bozulması"| B3
    B3 -->|"L'den S'ye: Yüzeysel Kontrol (+) ve R2 Dönüt Gecikmesi"| B4
    B4 -->|"S'den L'ye: Şüpheli / YZ Çalışma (+)"| B3
    B3 -->|"L'den H'ye: Yorgun Öğretmen Az Ödev Verir (-)"| B2
    B4 -->|"S'den P'ye: Zorlanma Denetim Çeker (+)"| B5
    B2 -->|"H'den P'ye: Ödev Eve Taşar (+)"| B5
    B5 -->|"P'den H'ye: Aile Ödev Talebi (+)"| B2
    B5 -->|"P'den L'ye: R3 Veli Şikâyetleri (+)"| B3
    B4 -->|"S'den A'ya: Zayıf Sonuç Hedef Artırır (+)"| B1

    D1["Zayıflamış Fren D1: Tek Başına Ücret Artışı (Zaman Yok)"] -.->|"rho_eff değerini düşürmez"| B3
    D2["Zayıflamış Fren D2: Tek Başına Ödev Sınırı (Sınav Sürer)"] -.->|"Gölge eğitime kayar"| B5
```

- **Dört Güçlendirici Döngü (Gerginliği Büyütür):**
  - **R1 (Notlama darboğazı ve yüzeysellik):** Hacim ($H$) arttıkça yük ($L$) yükselir, kontrol derinliği ($\bar q$) daralır, öğrenme ($S$) zayıflar ve yeni hedefler ($A$) gelir.
  - **R2 (Dönüt çöküşü ve YZ kaçışı):** Aşırı yük dönüt gecikmesini ($\Delta_f$) uzatır, hissedilen değeri $V(\Delta_f)$ düşürür, yapay zekâ kestirmelerini ($S$) artırır ve doğrulama maliyetini ($L$) yükseltir.
  - **R3 (Veliye devir ve geri tepme):** Öğretmen aşırı yükü günlük kontrolü veliye ($P$) taşır, evde çatışma üretir ve öğretmen masasına şikâyet ($P \to L$) olarak geri döner.
  - **R4 (Ölçüt bozulması ve denetim dalgaları):** Yüksek riskli puan hedefleri ($A$) sınava dönük ödevi ($H$) ve evrak işini artırır, öğretimi daraltır ve yeni denetimlere yol açar (Campbell / Goodhart).
- **İki Zayıflamış Dengeleyici Döngü:** **D1** (tek başına maaş artışı günlük kontrol oranını $\rho_{\text{eff}}$ değiştirmez) ve **D2** (sınav reformu olmadan ödev yasakları talebi özel derse ve veli kaygısına taşır).

### Diyagram 2 - Denetim Oyunu ve Kapasite Eşiği Karar Akışı

```mermaid
flowchart TD
    Start["Tek Ödev Maddesi: Öğrenci (çalış / kaçın) ve Öğretmen (kontrol / atla)"]
    Calc["Gerekli Caydırıcılık Payı: q* = g / (d * F), g = (c - c_a) - V(Delta_f)"]
    Cap["Ulaşılabilir Kontrol Tavanıyla Kıyasla: q_bar = min(1, C / (N * n * tau))"]
    Regime2["Rejim 2: q* <= q_bar (Kısıtsız Karma Denge)"]
    Regime1["Rejim 1: q_bar < q* (Kapasite Tuzağı Çöküşü)"]
    Out2["Rastgele Kısmi Kontrol (q*) ve Kısmi Kaçınma (s* = k / (d * B))"]
    Out1["Öğrenci Hep Kaçınır (s = 1); Öğretmen Tavanı Görür (q = q_bar) veya Bırakır (q = 0)"]
    AI["Dış Şok: Üretken YZ kestirme maliyetini (c_a) ve tespit olasılığını (d) düşürür"]

    Start --> Calc --> Cap
    AI -.->|"q* değerini yukarı iter"| Calc
    Cap -->|"Kapasite yeterli"| Regime2 --> Out2
    Cap -->|"Kapasite aşıldı"| Regime1 --> Out1
```

### Diyagram 3 - Veli Ödev Yardımında Ters Nedensellik

```mermaid
flowchart LR
    Naive["İlk Bakış: Denetleyici Veli Yardımı --> Düşük Sınav Puanı"]
    Actual1["Boylamasal Gerçek (Dumont vd., 2014): Öğrencinin Önceki Zorlanması"]
    Actual2["Daha Sıkı ve Denetleyici Veli Yardımını Tetikler"]
    Actual3["Sonraki Kazanımların Daha Düşük Olmasıyla Birlikte Görülür"]
    Fixed["ABD Çocuk Sabit Etkileri (Bodovski vd., 2022): Aynı Çocuk İçinde Bağ Kaybolur"]

    Actual1 --> Actual2 --> Actual3
    Actual3 -.->|"Karşılıklı döngü"| Actual1
```

### Çözülmüş Gerçek Dünya Senaryosu: Kesin Aritmetik ve OECD Ortalaması

Yazarın temel senaryosunu adım adım izleyelim (`research/model.json`, `article.tr.md` Tablo 1a–1b ve Tablo 3):

1. **Girdiler (Yazarın Test Maddesi Senaryosu):**
   - Sınıf sayısı $K_{\text{cls}} = 5$, sınıf başına öğrenci $M_{\text{pup}} = 20$ $\Rightarrow$ $N = 100$ öğrenci.
   - Günlük madde $Q_{\text{day}} = 10$ $\Rightarrow$ öğrenci başına haftalık $n = 5 \times 10 = 50$ madde (toplam $N n = 5.000$ madde/hafta).
   - Madde başına kontrol süresi $\tau = 10\text{ s}$.
2. **Haftalık Tam Kontrol Talebi ($W$):**
   $$W = 100 \times 50 \times 10\text{ s} = 50.000\text{ s/hafta} = 13,89\text{ sa/hf}\ (\text{yuvarlanmış }\mathbf{13,9\text{ sa/hf}})$$
   Günlük: $10.000\text{ s} = 166,7\text{ dk}$ (yazarın özetinde 170 dk) = sekiz 40 dakikalık ders gününün ($T_{\text{day}} = 320\text{ dk}$, $\delta = 0$) **%52,1'i** veya beş tekli dersin (200 dk) **%83,3'ü**. 180 günlük bir yılda: **500 saat**.
3. **OECD TALIS 2024 Ölçütüyle Kıyas ($C = 4,6\text{ sa/hf} = 16.560\text{ s}$):**
   - Kapasite kullanımı: $u = W / C = 50.000 / 16.560 \approx \mathbf{3,02}$ (kapasitenin üç katından fazla).
   - Ulaşılabilir en yüksek kontrol payı: $\bar q = \min(1, 16.560 / 50.000) \approx \mathbf{0,33}$ (yaklaşık her üç maddeden biri).
   - Tersten bakış: $4,6\text{ sa/hf}$, öğrenci başına günde yalnızca **33,1 saniye** (**madde başına 3,3 saniye**) bırakır. $\tau = 10\text{ s}$ ile tam kontrol en fazla **$N n \le 1.656$ haftalık madde** sığdırır.
4. **Duyarlılık Kontrolleri (Yazılı Çalışma ve Kesinti):**
   - Yazılı senaryo ($Q_{\text{day}} = 4, n = 20, \tau = 10\text{ s}$): $W = 20.000\text{ s} = \mathbf{5,6\text{ sa/hf}}$, $u \approx \mathbf{1,21}$, $\bar q \approx \mathbf{0,83}$.
   - Daha uzun yazılı yanıtlar ($\tau = 60\text{ s}, N = 100, \delta = 0$): $W_{\text{day}} = \mathbf{400\text{ dk/gün}}$ ($\rho_{\text{eff}} = \mathbf{1,25}$), 320 dakikalık öğretim gününün tamamını aşar.
   - Günlük %20 üst sınırında kritik sınıf mevcudu ($\rho^* = 0,20$, yazılı, $\tau = 10\text{ s}$): $M_{\text{crit}} = \mathbf{19,2}$ öğrenci ($\delta = 0$), $\delta = 0,15$ olduğunda **16,3** ve $\delta = 0,25$ olduğunda **14,4** öğrenciye düşer.

> **Önemli Uyarı:** Ne $\tau = 10\text{ s}$ ne de günlük 10 maddelik teslim ampirik bir kaynaktan gelir. 13,9 saat ile 4,6 saat arasındaki fark kesin aritmetiği gösterir; tipik öğretmenlerin haftada 13,9 saat notlama yaptığını *kanıtlamaz*. Tipik öğretmenler ya daha az madde verir ya da daha kısa sürede göz gezdirir.

### Bölüm 14 Araştırma Gündemi: Test Edilmemiş 9 Önerme (`Tablo 9`)

| ID | Önerilen Araştırma Alanı | Yeni Metrik / Araç | Açık Sorun | Sınanabilir Alt Önerme | Eşzamanlı Çok Aktörlü Anket / Çalışma Sistemi |
|---|---|---|---|---|---|
| **T3** | Doğrulama maliyeti ekonomisi | Yeniden öğretim kayıp endeksi (haftalık kaybedilen dk) | Notlama yükünü genel idari işlerden ayırmak | Haftalık kontrol yükü arttıkça aynı dönemdeki doğrulanmış yeniden öğretim süresi azalır | Sınıf gözlem kayıtlarıyla eşleştirilmiş zaman kullanımı günlükleri |
| **T4** | Öğretmen bilişsel ergonomisi | Tüm sınıf tanısal hatırlama hata oranı | Laboratuvar çalışma belleği (3–5 birim) ile sınıf takibi | Öğrencilerin konu eksiklerini zihinde izleme doğruluğu sınıf mevcudu büyüdükçe düşer | Öğrenci soru günlükleriyle eşleştirilmiş boylamsal öğretmen hatırlama denetimleri |
| **S4** | Yapay zekâ çağında caydırıcılık | Öğrencinin algıladığı denetim olasılığı ($\hat q$) | Öğrencilerin öğretmen sınırlarını doğru tahmin edip etmediği | Öğrenci başına ödev hacmi arttıkça ayrıntılı kontrol beklentisi düşer | Eşleştirilmiş öğretmen iş yükü ve öğrenci algı anketleri |
| **S6** | Sınıf içi sosyal kaytarma | Görev türleri arası tanınabilirlik-çaba farkı | Kalabalıkta saklanmayı düşük görev değerinden ayırmak | Düşük denetimli grup veya rutin görevlerde çaba daha fazla düşer | Denetim oranını çabayla eşleştiren tekrarlı sınıf görev panelleri |
| **P1** | Aile atıf çalışmaları | Veli-çocuk kalibrasyon farkı (tahmin ile sınav puanı) | Gerçek inanç yanlılığını eksik okul dönütünden ayırmak | Zamanında rubrikli dönüt sağlandığında bile beceri abartısı sürer | Eşleştirilmiş veli beklentisi ve öğrenci değerlendirme kohortları |
| **P6** | Ev içi taşma dinamikleri | Mesai sonrası ödev sürtünme ve kutuplaşma endeksi | Sınıf farkları ile iki uca keskin bölünme | Artan ödev çatışması aileleri kayıtsızlığa ya da aşırı katı denetime ayırır | Gelir katmanları boyunca çok dalgalı akşam günlük panelleri |
| **K1** | Okul piyasası denetimi | Denetlenmiş özel ve devlet diploma notu sapması | Basın iddialarını sistematik şişirmeden ayırmak | Rekabetçi sınav baskısı okul içi notlarda yukarı yönlü sapmayla birlikte görülür | Okul notları ile kör sınav puanlarını birleştiren ulusal idari denetimler |
| **M1** | Kurumsal etnografi | Politika değişim ve genelge devir hızı endeksi | Ulusal eğitim kurumları içindeki gözlemlenemeyen güdüler | İç siyasi döngüler genelge sayısını ve okul düzeyi denetim stresini öngörür | Ulusal eğitim yetkilileri ve müdürlerle gizli çok ülkeli görüşmeler |
| **X1** | Çok cisimli sistemler bilimi | Aktörler arası etkileşim matrisi ($J$) ve spektral yarıçap ($r(J)$) | Büyüyen kararsızlık ile kronik gergin denge | Bir aktördeki şok aynı akademik yıl içinde en az üç aktöre yayılır | Aynı okul kohortlarında eşzamanlı beş aktörlü boylamsal anketler |

---

## 4. Üst Düzey Kodlama: Karşılaştırma ve Sınırlar

### Karşılaştırma Matrisi

| Boyut | Yazarın Özgün Anlatısı (26 Önerme) | Doğrulanmış Ampirik Kayıt (`article.tr.md`) | Nerede Kırılır / Sınır |
|---|---|---|---|
| **Öğretmenin Baş Sorunu (`T1`, `T2`)** | Notlama ~170 dk/gün (13,9 sa/hf) ile öğretmenin 1 numaralı sorunudur. | **Tartışmalı (A):** OECD TALIS 2024 ortalama notlama = **4,6 sa/hf**; notlama stresi (**%40,3**), idari işlerin (**%51,7**) ve veli kaygılarının (**%41,6**) gerisindedir. İngiltere 4. Dalga (2025): notlama **6/6** sırada (**%38**, idari işler **%71**). | Yerel olarak notlama sıçrayabilir; aritmetik $N$, $n$ ve $\tau$ değerleri sağlandığında her zaman tamdır. |
| **Öğrenci Kopuşu (`S2`, `S5`)** | Kök neden anlık dönüt eksikliğidir; dopamin geciken notları yener. | **Tartışmalı (A):** Dönüt ortalamada yararlıdır ($d = 0,55$; **%17** negatif), ancak üniversitede birkaç günlük gecikmenin etkisi **0,002**'dir (%95 GA $[-0,05, 0,05]$; Fyfe vd., 2021). Basit dopamin iddiası tartışmalıdır. | K-12 düzeyinde e-ödev kâğıttan üstündür ($g = 0,309$; Yang vd., 2026); etki ödevde (**0,368**) sınavdan (**0,253**) güçlüdür. |
| **Veli Yardımı (`P2`, `P4`, `P5`)** | Kurallar kontrolü eve taşır; veli yardım yerine yasak/tehdit koyar ve puan düşer. | **P2 Tartışmalı (C), P4 Kısmen Desteklendi (A):** Çin veli kontrolünü yasakladı (2021), Fransa ilkokul yazılı ödevini yasakladı (1956); yine de aile talebi sürer. Negatif bağ ($r = -0,15$; Barger vd., 2019) çocuk sabit etkileriyle sıfırlanır (Bodovski vd., 2022). | Özerklik desteği matematikle olumlu ($r = +0,133$), denetleyici yardım olumsuz ilişkilidir ($r = -0,153$; Jiang vd., 2023). |
| **Ulusal Kurum Hedefleri (`M2`, `M3`)** | Puan hedefleri siyasete ve yatırımcılara yöneliktir; alt düzeyde verim çöküşü yaratır. | **M2 Kısmen Desteklendi (C), M3 Tartışmalı (A):** PISA reformları biçimlendirir ancak **sıfır** kaynak yatırımcı sinyalini sınar. Hesap verebilirlik stres artırır (Jerrim & Sims, 2021) *ve* ABD 4. sınıf matematik artışıyla (**+0,22 SD**; Dee & Jacob, 2011) örtüşür. | NCLB altında okuma etkisi sıfır kaldı; 2006 CEP anketine göre ABD bölgelerinin %71'i sınav dışı dersleri kıstı. |
| **Ülke Karşıt Örnekleri** | Uzun saatler her yerde doğrudan tükenmişlik ve ayrılma üretir. | **Örüntü kültürler arasında bükülür:** Japonya en uzun haftaya (**55,1 sa**, TALIS 2024) karşın OECD üstü iş doyumu bildirir; Güney Kore daha az saatle (**43,1 sa**, basın) **%56,9** veli şikâyeti stresi ve **%21** meslek pişmanlığı bildirir. | Ülkeler arası anketler farklı bildirim normlarını karıştırır; Avustralya/Rusya/İspanya/Arjantin/Singapur'a ait doğrulanmamış iddialar 15 Aralık 2026 denetiminde çıkarılmıştır. |
| **Alternatif Açıklamalar** | Gerginlik beş aktör arasındaki doğrulama darboğazından doğar. | Üç rakip açıklama da verilerin bir kısmına uyar: (1) yetersiz finansman ve düşük statü, (2) ailelerin diploma rekabeti, (3) Batı ve öğretmen odaklı anket yanlılığı. | Kitaplık zincirin nereden başladığını karara bağlayamaz; rakipler ikili bağlarda değil başlangıç tetikleyicisinde ayrışır. |

### Modeli Ne Yanlışlar? (Bölüm 3) ve Dışarıda Kalan Oyuncular (Bölüm 13)
1. **Yanlışlayıcı 1:** Öğrencinin kontrol olasılığı algısı ($\hat q$) ile çabası arasında hiçbir bağ çıkmaması.
2. **Yanlışlayıcı 2:** Daha ağır notlama yükünün kontrol derinliğini ya da verilen ödev hacmini etkilememesi.
3. **Yanlışlayıcı 3:** Boylamsal veride denetleyici veli yardımından sonraki öğrenci çabasına dönen yolun sıfır çıkması.
4. **Dışarıda Bırakılan Ticari Oyuncular (6. ve 7. Aktörler):** Ücretli **özel ders / gölge eğitim** piyasası ve **yapay zekâ / eğitim teknolojisi platformları**, modele kendi stratejik hedefleriyle değil yalnızca dış şoklar ($z_t$, $c_a$, $d$) olarak girer.

---

## 5. Yaygın Yanılgılar ("Sınav Tuzakları")

1. **Tuzak 1:** *"Makale beş cisim probleminin her ülkede aynı şekilde yaşanan evrensel bir kriz olduğunu kanıtlıyor."*
   - **Neden cazip gelir:** 12 ülke kıyaslanır ve başlık fizikten esinlenir.
   - **Makale gerçekte ne gösterir:** Yazar, 26 önermenin **hiçbirinin** evrensel olduğunu iddia etmediğini ve hepsinin Türkiye kökenli yaşam döngüsü gözlemlerinden çıktığını açıkça belirtir. Tüm sistem eşleşmesi (`X1`) **sınanmamıştır** (`yok` derecesi). Ülkeler keskin biçimde ayrışır (ör. Japonya, Güney Kore, İngiltere).

2. **Tuzak 2:** *"Tipik öğretmenler haftada 13,9 saat ödev notluyor."*
   - **Neden cazip gelir:** Sayı hem özette hem Bölüm 1'de geçer.
   - **Makale gerçekte ne gösterir:** **13,9 sa/hf** ($50.000\text{ s}$) yazarın *senaryo aritmetiğidir* ($100$ öğrenci $\times$ haftada $50$ madde $\times$ $10\text{ s}$). Gözlenen OECD TALIS 2024 notlama ortalaması **4,6 sa/hf** olup senaryonun üçte birinden azdır (`T2` **Tartışmalı**).

3. **Tuzak 3:** *"$r = -0,15$ meta-analiz bağı, velilerin ödeve yardım etmesinin notları düşürdüğünü kanıtlar."*
   - **Neden cazip gelir:** Negatif korelasyonlar zararlı bir müdahale gibi görünür.
   - **Makale gerçekte ne gösterir:** Bu bağın önemli bir kısmını **ters nedensellik** yönlendirir. Almanya boylamsal verisi (Dumont vd., 2014) zorlanan çocukların daha sıkı ve denetleyici yardım çektiğini gösterir; ABD çocuk sabit etkileri çözümlemesinde (Bodovski vd., 2022) ortalama bağ kaybolur. Tarz da önemlidir: matematikte özerklik desteği olumlu ilişkilidir ($r = +0,133$).

4. **Tuzak 4:** *"Birincil sosyal medya derleminde dünya kamuoyunun %28,9'u öğretmenlerden, %7,2'si notlamadan şikâyet ediyor."*
   - **Neden cazip gelir:** %95 Wilson güven aralıklı yüzdeler kamuoyu yoklaması gibi durur.
   - **Makale gerçekte ne gösterir:** Bunlar, Bluesky, Hacker News ve Stack Exchange'den alınan 18.695 gönderi içindeki **723 model kodlamalı şikâyetteki çok etiketli paylardır** (sıfır insan kodlayıcı; konuşmacıların **%48,8'i** "diğer" kodlu). Notlamayı yalnızca **İngilizce** arama terimleri açıkça adlandırdığından paylar nüfus yaygınlığını değil, sorgu dilini ve platform yanlılığını yansıtır.

5. **Tuzak 5:** *"Çalışma ödevin veya hesap verebilirliğin öğrencilere hiç fayda sağlamadığını buldu."*
   - **Neden cazip gelir:** Makale yoğun biçimde gerginlik, kestirme yol ve ölçüt oyunlarına odaklanır.
   - **Makale gerçekte ne gösterir:** TIMSS verisinde ödev süresi küçük olumlu bir farkla ilişkilidir ($d = 0,186$; 8. sınıfta $0,256$, 4. sınıfta sıfıra yakın; Ozyildirim, 2021). ABD NCLB altında 4. sınıf matematik **+0,22 SD** arttı (Dee & Jacob, 2011) ve korumalı yapay zekâ eğitmenleri korumasız sohbet botlarını geride bıraktı (kaldırıldığında **-%17** sınav kaybı; Bastani vd., 2025).

6. **Tuzak 6:** *"`article.tr.md` Çin'in Çifte Azaltma politikasını, Fransa'nın 1956 yasağını ve yapay zekâ eğitmenlerini sıraladığı için bunları öneriyor."*
   - **Neden cazip gelir:** Tablo 7 gerçek dünyadan 15 müdahaleyi özetler.
   - **Makale gerçekte ne gösterir:** Çalışma katı biçimde **yalnızca-tanı** kapsamındadır. Müdahaleler yalnızca modelin `D1` ve `D2` frenlerini sınayan ampirik test örnekleri olarak yer alır; hiçbir politika, öğretim veya yazılım çözümü önerilmez ve sıralanmaz.

---

## 6. Aktif Hatırlama Soruları ve Öz Değerlendirme İstemleri

### Düzey 1 - Kavramsal Hatırlama
1. Beş cisim probleminin v2.3.0 çerçevesindeki beş aktörünü, 1. Cisim için güncellenen ifadeyi kullanarak sıralayın.
2. Öğrenci-öğretmen denetim oyunundaki **iki dengeyi** (Rejim 1 ve Rejim 2) birbirinden ne ayırır?
3. Yazar neden **Bölüm 2–13'ten önce Bölüm 14'ün** okunmasını önermektedir?
4. **Ters nedenselliği** veli ödev yardımı üzerinden tanımlayın ve yazarın çıkar çatışması beyanı yanında **yalnızca-tanı kapsamının** neden önemli olduğunu açıklayın.

### Düzey 2 - Mekanizma ve Kanıt Yorumlama
1. Yazarın temel test senaryosu ($K_{\text{cls}}=5, M_{\text{pup}}=20, Q_{\text{day}}=10, \tau=10\text{ s}$) için $C = 4,6\text{ sa/hf}$ ($16.560\text{ s}$) karşısında haftalık tam kontrol talebi $W$, kullanım oranı $u$ ve en yüksek kontrol payı $\bar q$'yu hesaplayın. Yazılı senaryoda ($Q_{\text{day}}=4$) $\bar q$ nasıl değişir?
2. OECD TALIS 2024 ve İngiltere DfE 4. Dalga (2025) verilerini kullanarak **`T1`** önermesinin ("kontrol öğretmenin tek başına en büyük sorunudur") neden **Tartışmalı (A)** yargısını aldığını açıklayın.
3. Makale Bölüm 9.2'yi (yayımlanmış söylem çalışmaları) Bölüm 9.3'ten (18.695 gönderilik birincil derlem) neden ayırdı ve modeller arası $\kappa$ değerleri (ilgililik **0,68**, şikâyet tutumu **0,76**) Bölüm 9.3'ün sınırları hakkında ne söyler?
4. **Goodhart Yasası / ölçüt bozulması** (`K2`, `M3`) için mevcut ampirik kanıtları, **yatırımcı sinyali** (`M2`) ve **okul rekabeti** (`K1`) alanındaki doğrulanmamış boşluklarla karşılaştırın.

### Düzey 3 - İlk İlkelerden Aktarım (Feynman Testi)
1. *Öğrencilerini önemseyen bir öğretmenin* yine de ödevlere yüzeysel göz gezdirmek zorunda kalabildiğini ve öğrencilerin yapay zekâ sohbet botlarına yöneldiğini, **denklem veya teknik terim kullanmadan** bir veliye anlatın.
2. *Tek başına ödev yasağının veya maaş artışının* neden zayıflamış dengeleyici döngüler **D2** ve **D1**'e karşılık geldiğini Tablo 4 veya Tablo 7'den gerçek bir ülke örneğiyle açıklayın.
3. Test edilmemiş dokuz önermeden **herhangi ikisini** (`T3, T4, S4, S6, P1, P6, K1, M1, X1`) hedefleyen, Bölüm 14 metriklerini ve eşzamanlı çok aktörlü anket sistemlerini kullanan 1 paragraflık bir araştırma önerisi tasarlayın.

<details>
<summary><strong>Öz Değerlendirme Yanıt Anahtarı ve Puanlama Ölçütleri</strong></summary>

- **Düzey 1.1:** (1) Ülkelerin millî eğitiminden sorumlu kurumları / ulusal eğitim kurumları (bakanlıklar, federal ya da eyalet daireleri), (2) okullar, (3) öğretmenler, (4) veliler ve (5) öğrenciler. *Tam puan için 1. Cisim yalnızca "bakanlık" olarak değil geniş biçimde tanımlanmalıdır.*
- **Düzey 1.2:** Rejim 2 ($q^* \le \bar q$), kısmi rastgele kontrol ($q^* = g / (dF)$) ve kısmi kaçınma ($s^* = k / (dB)$) içeren kısıtsız karma dengedir. Rejim 1 ($\bar q < q^*$) ise saf stratejili bir **kapasite tuzağıdır**: öğrenci her zaman kaçınır ($s = 1$); öğretmen $dB > k$ ise tavanına kadar kontrol eder ($q = \bar q$), $dB \le k$ ise kontrolü bırakır ($q = 0$).
- **Düzey 1.3:** Bölüm 14 temel tanısal sentezi ve test edilmemiş 9 önerme (`T3, T4, S4, S6, P1, P6, K1, M1, X1`) için yapılandırılmış araştırma gündemini (Tablo 9) sunar; böylece okur Bölüm 2–13'teki formül ve tablolara girmeden yönünü bulur.
- **Düzey 1.4:** Ters nedensellik, önceki düşük öğrenci başarısının daha sıkı veli denetimini tetiklemesidir (Dumont vd., 2014; Bodovski vd., 2022). Yalnızca-tanı kapsamı savunuculuk yanlılığını önler; bu durum yazarın **UnTrap** adlı projeyi geliştirmesi (beyan edilmiş çıkar çatışması) ve modelde uyumlandırılmış parametre bulunmaması açısından kritiktir.
- **Düzey 2.1:** Temel test: $N=100, n=50 \Rightarrow W = 50.000\text{ s} = 13,89\text{ sa/hf}$ (yuvarlanmış $13,9$); $u = 50.000/16.560 \approx 3,02$; $\bar q \approx 0,33$ (33,1 s/öğrenci/gün, 3,3 s/madde). Yazılı ($Q_{\text{day}}=4, n=20$): $W = 20.000\text{ s} = 5,56\text{ sa/hf}$ (yuvarlanmış $5,6$); $u \approx 1,21$; $\bar q \approx 0,83$.
- **Düzey 2.2:** TALIS 2024 (27 OECD sistemi): notlama stresi **%40,3**, idari işler (**%51,7**) ve veli kaygılarının (**%41,6**) gerisindedir. İngiltere 4. Dalga (2025): notlama **%38** ile idari işler (**%71**), davranış takibi (**%59**), veri (**%50**), veli iletişimi (**%50**) ve planlamanın (**%41**) ardından 6/6 sıradadır.
- **Düzey 2.3:** Dış hakemli çalışmaları yazarın kendi örneklemiyle karıştırmamak için. İki yapay zekâ modeli (Claude Haiku 5.5 ve Sonnet 5.5) 419 gönderiyi **insan kodlayıcı olmadan** çift kodladı; $\kappa = 0,68$ (ilgililik) ve $0,76$ (şikâyet tutumu, ikisinin de ilgili bulduğu 194 gönderide) orta-iyi uyum gösterir, ancak uyuşmazlıklar çözülmemiştir ve dış çalışmalar insan eklendiğinde uyumun düşebildiğini gösterir (Dai vd., 2023).
- **Düzey 2.4:** `K2` (Kısmen desteklendi, A): yüksek riskli sınavlar öğretimi daraltır (Au, 2007), Chicago sınıflarının %4–5'inde usulsüzlüğe yol açar (Jacob & Levitt, 2003) ve taktiksel not itirazlarını doğurur (Ofqual, 2014); doğrudan ödev baskısı ölçülmemiştir. `M3` (Tartışmalı, A): hesap verebilirlik stresle (Jerrim & Sims, 2021) ve ABD 4. sınıf matematik artışıyla (+0,22 SD; Dee & Jacob, 2011) birlikte görülür. `M2` (Kısmen desteklendi, C): PISA reformları etkiler; yatırımcı sinyali kanıtı sıfırdır. `K1` (Sınanmadı, D): Türkiye özel okul not şişirmesi iddiaları yalnızca basın haberine dayanır (Sözcü, 2023).
- **Düzey 3.1 (Kontrol Listesi):** (a) ödev vermenin hızlı, doğrulamanın yavaş olması, (b) günlük/haftalık zaman tavanı $\bar q$, (c) geciken notların değer kaybetmesi (hiperbolik iskonto), (d) yapay zekânın kestirme maliyetini $c_a$ ve yakalanma olasılığını $d$ düşürmesi, (e) tembellik değil Rejim 1 tuzağına rasyonel tepki.
- **Düzey 3.2 (Kontrol Listesi):** **D1** (ücret artışı $\rho_{\text{eff}}$'yi düşürmez; ör. Türkiye ücret/saygınlık yakınmalarına karşı Japonya uzun saat + yüksek doyum), **D2** (sınav elemesi sürerken ödev yasağı; ör. Fransa 1956 yasağı + süren veli talebi, Çin 2021 Çifte Azaltma + Gaokao/özel ders kaygısı veya Kore %80,0 özel ders katılımı).
- **Düzey 3.3 (Kontrol Listesi):** `T3, T4, S4, S6, P1, P6, K1, M1, X1` içinden iki kod seçer, Tablo 9'daki kesin metriği adlandırır (ör. `S4` için $\hat q$, `X1` için $J$ ve $r(J)$, `M1` için politika devir hızı endeksi) ve eşzamanlı çok aktörlü boylamsal veri toplamayı (aynı okullar/kohortlar, tekrarlı dönemler) belirtir.

</details>

---

## 7. Tek Sayfalık Hızlı Tekrar Kâğıdı

- **1 Cümlede Ana Tez:** Ödev ve sınav vermek dakikalar sürerken her yanıtı özenle kontrol etmek saatler alır; şu anda kitlesel eğitimin beş aktörü (ülkelerin millî eğitiminden sorumlu kurumları, okullar, öğretmenler, veliler ve öğrenciler) arasında bu doğrulama maliyetinin sahibi yoktur.
- **Ezbere Bilinecek Temel Denklemler:**
  - Kontrol tavanı: $\bar q = \min\!\left(1, \frac{C}{N n \tau}\right)$, yük oranı $u = W / C$
  - Kritik sınıf mevcudu: $M_{\text{crit}}(\rho^*) = \frac{60\,T_{\text{day}}(1-\delta)\,\rho^*}{K_{\text{cls}} Q_{\text{day}} \tau}$
  - Hiperbolik gecikme: $V(\Delta_f) = \frac{A_r}{1 + \kappa \Delta_f}$, eğilim $g = (c - c_a) - V(\Delta_f)$
  - Rejim 2 dengesi: $q^* = \frac{g}{dF}$, $s^* = \frac{k}{dB}$; Rejim 1 tuzağı $\bar q < q^*$ olduğunda tetiklenir
  - Doğrusal eşleşme: $x_{t+1} = J x_t + z_t$ (spektral yarıçap $r(J) > 1$ ise kararsız; ölçülmemiştir)
- **Akılda Tutulacak Doğrulanmış Sayılar:**
  - **26 önerme:** 0 tam desteklendi | **11** kısmen desteklendi | **6** tartışmalı | 0 çürütüldü | **9** sınanmadı (`T3, T4, S4, S6, P1, P6, K1, M1, X1`).
  - **Kitaplık ve derlem:** 275 kaynak (115 tam metin, 95 yalnızca özet, 65 yalnızca üstveri); 320/320 birebir doğrulanmış alıntı; 18.695 gönderi (2.328 kodlanmış, 723 şikâyet, 419 çift kodlanmış, $\kappa = 0,68 / 0,76$).
  - **Kontrol matematiği ve gerçeklik:** 13,9 sa/hf senaryoya karşı **4,6 sa/hf** OECD TALIS 2024 ortalaması (**%51,7** idari stres, **%41,6** veli kaygısı, **%40,3** notlama).
  - **Ülke dayanakları:** Japonya **55,1 sa/hf** (OECD üstü doyum); Kore **%56,9** veli şikâyeti stresi, **%80,0** özel ders (**29,2 trilyon KRW**); İngiltere **%38** notlama vs. **%71** idari işler; ABD **%84** zaman yetersizliği (tüm görevler birlikte), **%26** genç ChatGPT kullanımı (2024); DSÖ HBSC kızlar **%63** / erkekler **%43** okul baskısı (2021/22).
  - **Temel etki büyüklükleri:** TIMSS ödev $d = 0,186$; dönüt $d = 0,55$ (%17 negatif); üniversite gecikme etkisi $0,002$; K-12 e-ödev $g = 0,309$; veli yardımı $r = -0,15$ (sabit etkilerde kaybolur); korumasız YZ kaldırılınca **-%17** sınav; NCLB 4. sınıf matematik **+0,22 SD**.
- **5 Cümlede Feynman Son Kontrolü:**
  1. Ulusal eğitim kurumları, okullar, öğretmenler, veliler ve öğrencilerden oluşan beş aktör, yazarın evrensel olmayan Türkiye kökenli gözlemlerinden doğan ödev ve ölçme-değerlendirme taleplerini birbirine aktarır.
  2. Her yanıtı dikkatle kontrol etmek ödevi vermekten katbekat fazla insan zamanı gerektirdiği için aşırı yüklü öğretmenler sert bir kapasite tavanına ($\bar q$) çarpar.
  3. Caydırıcılık eşiğinin altında, geciken notlar ve üretken yapay zekâ kestirmeleri sınıfı yüzeysel kontrol ile kestirme yolun birbirini beslediği bir kapasite tuzağına çeker.
  4. Baskı velilere taşar (kesitsel puan korelasyonlarında ters nedensellik olarak görünür), veli şikâyeti olarak geri döner ve okullar ile ulusal eğitim kurumlarının Goodhart tipi puan hedeflemeleriyle karşılaşır.
  5. Yayımlanmış çalışmalar birçok ikili bağlantıyı doğrular; ancak **beş aktörün birlikte kararsız bir sarmal oluşturup oluşturmadığı (`X1`) ile `T3, T4, S4, S6, P1, P6, K1, M1` eşzamanlı çok aktörlü araştırmalara açık kalmaktadır.**
- **Aralıklı Tekrar Takvimi:** **1. Gün** (Düzey 1 öz test) $\to$ **3. Gün** (Diyagram 1 ve 2'yi ezberden çiz, `D1`/`D2`'yi kontrol et) $\to$ **7. Gün** (Düzey 2 hesapları + 6 Sınav Tuzağı) $\to$ **21. Gün** (Düzey 3 başkasına anlatım + Bölüm 14 `Tablo 9` hatırlama).
