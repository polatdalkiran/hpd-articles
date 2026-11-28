"""Reproducible high-resolution bilingual SVG & PNG figure generator for the Geointelligence preprint.

Run from project root:
    python3 scripts/generate_figures.py

Outputs eighteen 100% pure vector SVGs under docs/figures/ (2x HiDPI dimensions, zero embedded rasters)
and eighteen matching high-resolution PNGs under docs/figures/png/:
  - fig1-pyramid-{en,tr}.svg                 Three-tier pyramid + asymmetric bidirectional service + Geo-AI & Predictive GEOINT
  - fig2-chess-{en,tr}.svg                   Chessboard Analogy: Ontological primacy of Foundation Data (D1)
  - fig3-spectrum-{en,tr}.svg                Geointelligence Spectrum: Four Questions, Decision Point (D3) & Layers
  - fig4-coverage-matrix-{en,tr}.svg         Definition Coverage Matrix heatmap across 7 frameworks x 11 analytical dimensions
  - fig5-hypotheses-{en,tr}.svg              Empirical evidence status across Hypotheses H1-H5 (support vs. counter-evidence)
  - fig6-gavllm-moe-{en,tr}.svg              Stratified GAVLLM-cloud / Geo-SLM-edge / Geo-NLM-edge MoE architecture
  - fig7-ontology-evolution-{en,tr}.svg      Semantic ladder of meaning (scoped to ontology) & four-era historical evolution
  - fig8-gavlm-ontology-pipeline-{en,tr}.svg Five-stage neuro-symbolic ontological grounding pipeline for vision models
  - fig9-counter-geoint-planes-{en,tr}.svg   Counter-GEOINT (D7) four threat planes & GAVLLM-Sentinel defense bus
"""
from html import escape
from pathlib import Path
import shutil
import subprocess
import tempfile
import textwrap

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "figures"
PNG_OUT = OUT / "png"


def write_figure_svg(name, lang, svg):
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{name}-{lang}.svg"
    path.write_text(svg, "utf-8")
    return path


def wrap_lines(text, width):
    return textwrap.wrap(text, width=width, break_long_words=False, break_on_hyphens=False) or [""]


def tspan_block(lines, x, start_y, line_h, cls="sans", extra=""):
    out = []
    for idx, line in enumerate(lines):
        y = start_y + idx * line_h
        out.append(f'<text x="{x}" y="{y:.1f}" class="{cls}" {extra}>{escape(line)}</text>')
    return "\n  ".join(out)


def fig1_pyramid(lang):
    tr = lang == "tr"
    if tr:
        aria_title = "Şekil 1. Üç Katmanlı Coğrafi İstihbarat Piramidi ve Asimetrik İki Yönlü Servis Mimarisi"
        aria_desc = (
            "Üç operasyonel katmanı (1. Katman Coğrafi İstihbarat, 2. Katman Konumsal İstihbarat, "
            "3. Katman Hedef İstihbaratı), aşağıdan yukarı açık arz ile yukarıdan aşağı yetki sınırlı talep "
            "akışlarını ve yatay Geo-AI (GAVLLM-cloud / SLM-edge / NLM-edge) ile Tahminsel GEOINT bileşenlerini gösterir."
        )
        kicker = "KAVRAMSAL MİMARİ · BÖLÜM 4.4"
        title = "Üç Katmanlı Coğrafi İstihbarat Piramidi ve Asimetrik İki Yönlü Servis Mimarisi"
        subtitle = "Özgün kavramsal mimari (Yazar) | Açık aşağıdan yukarı arz (push), kısıtlı yukarıdan aşağı talep (pull) ve D7 koruyucu kalkanı"
        t3_h = "3. KATMAN · HEDEF İSTİHBARATI"
        t3_s1 = "Decision-Grade GEOINT · Karar Kapısı"
        t3_s2 = "Güven eşiği, CDE, hukuk ve seçenek matrisi"
        t2_h = "2. KATMAN · KONUMSAL İSTİHBARAT (Dynamic GEOINT)"
        t2_s1 = "Canlı aktörler, hareketli platformlar ve konumu değişebilen taktik nesneler"
        t2_s2 = "Çoklu-İST füzyonu (GÖRİS / SİNİS / İNSİS / AKİS) · 1. katman üzerinde"
        t1_h = "1. KATMAN · COĞRAFİ İSTİHBARAT (Foundational GEOINT)"
        t1_s1 = "Doğal ve sabit yapay coğrafi varlıklar • n-boyutlu öznitelikler (mekânsal, spektral, beşerî)"
        t1_s2 = "Statik / yarı-statik Foundation Data • Konum yalnızca bir özniteliktir (HGM, SHOD)"
        up_l1, up_l2 = "Açık Arz", "(Standart OGC/ISO Push)"
        dn_l1, dn_l2 = "Kısıtlı Talep", "(Yetki Sınırlı Pull)"
        g_h1, g_h2 = "COĞRAFİ YAPAY ZEKÂ", "(Geo-AI · MoE)"
        g_bullets = [
            "GAVLLM-cloud (Bulut)",
            "Geo-SLM-edge (Tek Er)",
            "Geo-NLM-edge (Sensör)",
            "• Doğal konumsal MoE",
            "• Deterministik çekirdek",
            "• GAVLLM-Sentinel (D7)",
            "• Detay & bilgi dönüşümü",
            "• Raporlama & ikaz",
        ]
        g_foot = "D1–D3 tüm katmanlara yatay hizmet"
        p_h1, p_h2 = "TAHMİNSEL COĞRAFİ", "İSTİHBARAT (D6)"
        p_bullets = [
            "Geo-AI + deterministik",
            "algoritmalar",
            "• D1–D3 çıktıları girdi",
            "• İlave toplama deneyi",
            "• Senaryo simülasyonu",
            "• Mekânsal tahminleme",
            "• Anlık kapalı geri besleme",
        ]
        p_foot = "Stratejik ulusal karargâh (MGK)"
        d7_title = "D7 · KARŞI COĞRAFİ İSTİHBARAT (COUNTER-GEOINT) & GAVLLM-SENTINEL KALKANI"
        d7_sub = "Fiziksel Sahte Tesis / Balonlar  •  Dijital Harita Veri Kirliliği  •  GNSS/PNT Manipülasyonu  •  Sosyal Medya OSINT Bot Trollemesi Savunması"
        foot = "Kaynak: Yazarın özgün mimarisi; UN-GGIM / OGC / ISO standart servis ve temel tema ilkeleri (2018–2019) ile NGA katman modeliyle (2018) uyumlu."
    else:
        aria_title = "Figure 1. Three-Tier Geointelligence Pyramid and Asymmetric Bidirectional Service Architecture"
        aria_desc = (
            "Conceptual pyramid architecture placing Geographic Intelligence (Tier 1) at the base, Spatial Intelligence "
            "(Tier 2) in the middle, and Target Intelligence (Tier 3) at the apex, linked by open bottom-up supply and "
            "security-scoped top-down demand, flanked by cross-cutting Geo-AI (GAVLLM MoE) and Predictive GEOINT."
        )
        kicker = "CONCEPTUAL ARCHITECTURE · SECTION 4.4"
        title = "Three-Tier Geointelligence Pyramid and Asymmetric Bidirectional Service Architecture"
        subtitle = "Author's conceptual architecture | Open bottom-up supply (push), scoped top-down demand (pull), and D7 protective shield"
        t3_h = "TIER 3 · TARGET INTELLIGENCE"
        t3_s1 = "Decision-Grade GEOINT · Action Gate"
        t3_s2 = "Confidence bounds, CDE, legal & COA matrix"
        t2_h = "TIER 2 · SPATIAL INTELLIGENCE (Dynamic GEOINT)"
        t2_s1 = "Living actors, mobile platforms & relocatable tactical objects"
        t2_s2 = "Multi-INT fusion (IMINT / SIGINT / HUMINT / OSINT) anchored on Tier 1"
        t1_h = "TIER 1 · GEOGRAPHIC INTELLIGENCE (Foundational GEOINT)"
        t1_s1 = "Natural & fixed artificial entities • n-dimensional attributes (spatial, spectral, human)"
        t1_s2 = "Static / semi-static Foundation Data • Location is only one attribute (Mapping Agencies)"
        up_l1, up_l2 = "Open Supply", "(Standardized Push)"
        dn_l1, dn_l2 = "Scoped Demand", "(Restricted Pull)"
        g_h1, g_h2 = "GEOSPATIAL AI", "(Geo-AI · MoE)"
        g_bullets = [
            "GAVLLM-cloud (Cloud)",
            "Geo-SLM-edge (Soldier)",
            "Geo-NLM-edge (Sensor)",
            "• Spatially native MoE",
            "• Deterministic kernel",
            "• GAVLLM-Sentinel (D7)",
            "• Feature & info fusion",
            "• Reporting & alerts",
        ]
        g_foot = "Cross-cutting engine across Tiers 1–3"
        p_h1, p_h2 = "PREDICTIVE", "GEOINT (D6)"
        p_bullets = [
            "Geo-AI + deterministic",
            "physical/doctrinal models",
            "• Ingests D1–D3 outputs",
            "• Collection experiments",
            "• Scenario simulation",
            "• Spatio-temporal forecast",
            "• Continuous closed loop",
        ]
        p_foot = "Strategic national HQ / NSC"
        d7_title = "D7 · COUNTER-GEOSPATIAL INTELLIGENCE (COUNTER-GEOINT) & GAVLLM-SENTINEL SHIELD"
        d7_sub = "Physical Terrain Decoys / Mock-Ups  •  Digital Geospatial Data Pollution  •  GNSS/PNT Manipulation  •  OSINT Bot-Poisoning Defense"
        foot = "Source: Author's conceptual architecture; aligned with open service & fundamental theme standards (UN-GGIM, 2018–2019) and NGA layering principles (2018)."

    g_items = "\n  ".join(
        f'<text x="38" y="{218 + i * 28}" class="sans side-item" {"font-weight=\"700\" fill=\"#1E3A8A\"" if i < 3 else "fill=\"#1E293B\""}>{escape(txt)}</text>'
        for i, txt in enumerate(g_bullets)
    )
    p_items = "\n  ".join(
        f'<text x="984" y="{222 + i * 31}" class="sans side-item" {"font-weight=\"700\" fill=\"#5B21B6\"" if i < 2 else "fill=\"#1E293B\""}>{escape(txt)}</text>'
        for i, txt in enumerate(p_bullets)
    )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 725" width="2400" height="1450" shape-rendering="geometricPrecision" text-rendering="geometricPrecision" role="img" aria-labelledby="t1 d1">
  <title id="t1">{escape(aria_title)}</title>
  <desc id="d1">{escape(aria_desc)}</desc>
  <defs>
    <style>
      .sans {{ font-family: "DejaVu Sans", "Liberation Sans", "Inter", Arial, sans-serif; }}
      .mono {{ font-family: "DejaVu Sans Mono", "Liberation Mono", Consolas, monospace; }}
      .kicker {{ font-size: 11px; font-weight: 700; letter-spacing: 1.6px; fill: #64748B; }}
      .fig-title {{ font-size: 19px; font-weight: 700; fill: #0F172A; }}
      .fig-sub {{ font-size: 12px; fill: #475569; }}
      .tier-h {{ font-size: 12.0px; font-weight: 700; letter-spacing: 0.3px; }}
      .tier-s {{ font-size: 10.6px; fill: #1E293B; }}
      .tier-m {{ font-size: 9.8px; fill: #475569; }}
      .side-h {{ font-size: 12.6px; font-weight: 700; }}
      .side-item {{ font-size: 10.8px; }}
      .side-foot {{ font-size: 10.0px; font-style: italic; fill: #475569; }}
      .flank {{ font-size: 11.2px; font-weight: 700; }}
    </style>
    <filter id="sh1" x="-5%" y="-5%" width="110%" height="114%">
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#0F172A" flood-opacity="0.08"/>
    </filter>
    <marker id="arrTeal" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#0F766E"/>
    </marker>
    <marker id="arrAmber" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#B45309"/>
    </marker>
  </defs>

  <rect width="1200" height="725" rx="12" fill="#FFFFFF"/>
  <rect x="1" y="1" width="1198" height="723" rx="11" fill="none" stroke="#E2E8F0" stroke-width="1.5"/>

  <text x="36" y="34" class="sans kicker">{escape(kicker)}</text>
  <text x="36" y="58" class="sans fig-title">{escape(title)}</text>
  <text x="36" y="78" class="sans fig-sub">{escape(subtitle)}</text>
  <line x1="28" y1="90" x2="1172" y2="90" stroke="#E2E8F0" stroke-width="1"/>

  <!-- Left Pillar: Geo-AI (MoE) -->
  <g filter="url(#sh1)">
    <rect x="24" y="114" width="206" height="480" rx="12" fill="#F8FAFC" stroke="#2563EB" stroke-width="2"/>
    <rect x="24" y="114" width="206" height="6" rx="3" fill="#2563EB"/>
    <text x="127" y="148" text-anchor="middle" class="sans side-h" fill="#1D4ED8">{escape(g_h1)}</text>
    <text x="127" y="167" text-anchor="middle" class="sans side-h" fill="#1D4ED8">{escape(g_h2)}</text>
    <line x1="42" y1="184" x2="212" y2="184" stroke="#BFDBFE" stroke-width="1.2"/>
    {g_items}
    <line x1="42" y1="538" x2="212" y2="538" stroke="#BFDBFE" stroke-width="1"/>
    <text x="127" y="566" text-anchor="middle" class="sans side-foot">{escape(g_foot)}</text>
  </g>

  <!-- Right Pillar: Predictive GEOINT -->
  <g filter="url(#sh1)">
    <rect x="970" y="114" width="206" height="480" rx="12" fill="#F5F3FF" stroke="#6D28D9" stroke-width="2"/>
    <rect x="970" y="114" width="206" height="6" rx="3" fill="#6D28D9"/>
    <text x="1073" y="148" text-anchor="middle" class="sans side-h" fill="#5B21B6">{escape(p_h1)}</text>
    <text x="1073" y="167" text-anchor="middle" class="sans side-h" fill="#5B21B6">{escape(p_h2)}</text>
    <line x1="988" y1="184" x2="1158" y2="184" stroke="#DDD6FE" stroke-width="1.2"/>
    {p_items}
    <line x1="988" y1="538" x2="1158" y2="538" stroke="#DDD6FE" stroke-width="1"/>
    <text x="1073" y="566" text-anchor="middle" class="sans side-foot">{escape(p_foot)}</text>
  </g>

  <!-- Asymmetric Arrows -->
  <line x1="252" y1="548" x2="404" y2="162" stroke="#0F766E" stroke-width="3.2" marker-end="url(#arrTeal)"/>
  <g transform="translate(292, 340) rotate(-68)">
    <rect x="-82" y="-22" width="164" height="38" rx="6" fill="#FFFFFF" fill-opacity="0.92"/>
    <text x="0" y="-4" text-anchor="middle" class="sans flank" fill="#0F766E">{escape(up_l1)}</text>
    <text x="0" y="12" text-anchor="middle" class="sans" font-size="10.0" font-weight="600" fill="#0F766E">{escape(up_l2)}</text>
  </g>

  <line x1="796" y1="162" x2="948" y2="548" stroke="#B45309" stroke-width="2.8" stroke-dasharray="7 4" marker-end="url(#arrAmber)"/>
  <g transform="translate(908, 340) rotate(68)">
    <rect x="-82" y="-22" width="164" height="38" rx="6" fill="#FFFFFF" fill-opacity="0.92"/>
    <text x="0" y="-4" text-anchor="middle" class="sans flank" fill="#B45309">{escape(dn_l1)}</text>
    <text x="0" y="12" text-anchor="middle" class="sans" font-size="10.0" font-weight="600" fill="#B45309">{escape(dn_l2)}</text>
  </g>

  <!-- Pyramid Tier 3 (Apex) -->
  <g filter="url(#sh1)">
    <polygon points="600,100 410,258 790,258" fill="#FEF3C7" stroke="#D97706" stroke-width="2.2" stroke-linejoin="round"/>
    <text x="600" y="208" text-anchor="middle" class="sans" font-size="10.4" font-weight="700" fill="#92400E">{escape(t3_h)}</text>
    <text x="600" y="228" text-anchor="middle" class="sans" font-size="10.0" font-weight="600" fill="#1E293B">{escape(t3_s1)}</text>
    <text x="600" y="246" text-anchor="middle" class="sans" font-size="9.2" fill="#475569">{escape(t3_s2)}</text>
  </g>

  <!-- Pyramid Tier 2 (Middle) -->
  <g filter="url(#sh1)">
    <polygon points="410,274 790,274 862,422 338,422" fill="#D9F3EF" stroke="#0F766E" stroke-width="2.2" stroke-linejoin="round"/>
    <text x="600" y="316" text-anchor="middle" class="sans tier-h" fill="#0F766E">{escape(t2_h)}</text>
    <text x="600" y="352" text-anchor="middle" class="sans tier-s">{escape(t2_s1)}</text>
    <text x="600" y="384" text-anchor="middle" class="sans tier-m">{escape(t2_s2)}</text>
  </g>

  <!-- Pyramid Tier 1 (Base) -->
  <g filter="url(#sh1)">
    <polygon points="324,438 876,438 940,594 260,594" fill="#E0ECFF" stroke="#1E3A5F" stroke-width="2.2" stroke-linejoin="round"/>
    <text x="600" y="480" text-anchor="middle" class="sans tier-h" fill="#1E3A5F">{escape(t1_h)}</text>
    <text x="600" y="518" text-anchor="middle" class="sans tier-s">{escape(t1_s1)}</text>
    <text x="600" y="552" text-anchor="middle" class="sans tier-m">{escape(t1_s2)}</text>
  </g>

  <!-- Bottom Protective Bar: D7 Counter-GEOINT & GAVLLM-Sentinel -->
  <g filter="url(#sh1)">
    <rect x="24" y="616" width="1152" height="66" rx="10" fill="#FFF1F2" stroke="#BE123C" stroke-width="1.8"/>
    <rect x="24" y="616" width="8" height="66" rx="3" fill="#BE123C"/>
    <text x="600" y="641" text-anchor="middle" class="sans" font-size="12.2" font-weight="700" fill="#9F1239">{escape(d7_title)}</text>
    <text x="600" y="663" text-anchor="middle" class="sans" font-size="11.0" fill="#1E293B">{escape(d7_sub)}</text>
  </g>

  <text x="600" y="706" text-anchor="middle" class="sans" font-size="10.6" fill="#64748B">{escape(foot)}</text>
</svg>
"""
    return write_figure_svg("fig1-pyramid", lang, svg)


def fig2_chess(lang):
    tr = lang == "tr"
    if tr:
        aria_title = "Şekil 2. Satranç tahtası analojisi"
        aria_desc = (
            "Satranç tahtası analojisi temel coğrafi altlığın (D1) ontolojik önceliğini gösterir. "
            "Tahta Coğrafi İstihbaratı (D1), ızgara ve saat jeodezik ağ ile PNT'yi, taşlar ve hamleler "
            "Konumsal İstihbarat (D2) ile C4ISR unsurlarını, kurallar ve karar kapısı ise Hedef İstihbaratı (D3), "
            "doktrin ve hukuku temsil eder. Tahta yoksa oyun oynanamaz."
        )
        kicker = "KAVRAMSAL ANALOJİ · BÖLÜM 4.8"
        title = "Satranç Tahtası Analojisi: Güvenceli Temel Altlık Neden Her Hamleden Önce Gelir?"
        pnt_txt = "GGRF / WGS84 · 39.93°K 32.86°D · 14:32:08Z"
        map_hdr = "YAPISAL EŞLEME"
        c1_t = "Tahta  →  Coğrafi İstihbarat (D1)"
        c1_s = "Doğal ve sabit yapay varlıkların kalıcı n-boyutlu temel referans altlığı."
        c2_t = "Izgara ve Saat  →  Jeodezik Ağ ve PNT (GGRF)"
        c2_s = "Tüm algılayıcı ve katmanları hizalayan ortak koordinat ve zaman standardı."
        c3_t = "Taşlar ve Hamleler  →  Konumsal İstihbarat (D2) ve C4ISR"
        c3_s = "Tahta üzerinde dinamik izlenen canlı aktörler, platformlar ve C4ISR unsurları."
        c4_t = "Kurallar ve Karar  →  Hedef İstihbaratı (D3), Doktrin & Hukuk"
        c4_s = "Güven eşikleri, tali hasar hesabı, angajman kuralları ve komuta sorumluluğu."
        ban_t = "Tahta Yoksa Oyun Yok"
        ban_s1 = "Elinizdeki tüm taşlar vezir olsa bile, satranç tahtasına ve kurallarına"
        ban_s2 = "sahip olmadan oyunu oynayamazsınız (D1 temel altlık ilkesi)."
    else:
        aria_title = "Figure 2. The chessboard analogy"
        aria_desc = (
            "The chessboard analogy illustrates the ontological primacy of Foundation Data (D1). "
            "The board represents Geographic Intelligence (D1), the coordinate grid and clock represent "
            "the geodetic frame and PNT (GGRF), the pieces and moves represent Spatial Intelligence (D2) "
            "and C4ISR elements, and the rules and gate represent Target Intelligence (D3), doctrine, and law."
        )
        kicker = "CONCEPTUAL ANALOGY · SECTION 4.8"
        title = "The Chessboard Analogy: Why Assured Foundation Data Precedes Every Move"
        pnt_txt = "GGRF / WGS84 · 39.93°N 32.86°E · 14:32:08Z"
        map_hdr = "STRUCTURAL MAPPING"
        c1_t = "The Board  →  Geographic Intelligence (D1)"
        c1_s = "Persistent n-dimensional natural and fixed artificial reference base (Foundation Data)."
        c2_t = "Grid & Clock  →  Geodetic Frame & PNT (GGRF)"
        c2_s = "Shared coordinate datum and timing standard anchoring every sensor and dataset."
        c3_t = "Pieces & Moves  →  Spatial Intelligence (D2) & C4ISR"
        c3_s = "Living actors, mobile platforms, sensors, and units tracked dynamically on the board."
        c4_t = "Rules & Gate  →  Target Intelligence (D3), Doctrine & Law"
        c4_s = "Confidence thresholds, collateral checks, rules of engagement, and human authority."
        ban_t = "No Board, No Game"
        ban_s1 = "Even if every piece is a queen, the game cannot be played without owning"
        ban_s2 = "the chessboard and mastering its rules (D1 foundational primacy)."

    ranks = "\n".join(
        f'    <text x="53" y="{176 + i * 48}">{8 - i}</text>' for i in range(8)
    )
    files = "\n".join(
        f'    <text x="{92 + i * 48}" y="554">{ch}</text>' for i, ch in enumerate("abcdefgh")
    )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 610" width="2240" height="1220" shape-rendering="geometricPrecision" text-rendering="geometricPrecision" role="img" aria-labelledby="t2 d2">
  <title id="t2">{escape(aria_title)}</title>
  <desc id="d2">{escape(aria_desc)}</desc>

  <defs>
    <style>
      .sans {{ font-family: "DejaVu Sans", "Liberation Sans", "Inter", Arial, sans-serif; }}
      .mono {{ font-family: "DejaVu Sans Mono", "Liberation Mono", Consolas, monospace; }}
      .kicker {{ font-size: 11px; font-weight: 700; letter-spacing: 1.6px; fill: #64748B; }}
      .fig-title {{ font-size: 19px; font-weight: 700; fill: #0F172A; }}
      .coord {{ font-size: 11px; font-weight: 600; fill: #94A3B8; }}
      .card-title {{ font-size: 13.8px; font-weight: 700; fill: #0F172A; }}
      .card-sub {{ font-size: 11.4px; fill: #475569; }}
      .pin-txt {{ font-size: 11.5px; font-weight: 700; fill: #FFFFFF; }}
    </style>

    <pattern id="chessGrid" width="96" height="96" patternUnits="userSpaceOnUse">
      <rect x="0" y="0" width="48" height="48" fill="#F8FAFC"/>
      <rect x="48" y="0" width="48" height="48" fill="#D5E0EC"/>
      <rect x="0" y="48" width="48" height="48" fill="#D5E0EC"/>
      <rect x="48" y="48" width="48" height="48" fill="#F8FAFC"/>
    </pattern>

    <filter id="cardShadow" x="-6%" y="-6%" width="112%" height="118%">
      <feDropShadow dx="0" dy="3" stdDeviation="5" flood-color="#0F172A" flood-opacity="0.08"/>
    </filter>
    <filter id="boardShadow" x="-6%" y="-6%" width="114%" height="114%">
      <feDropShadow dx="0" dy="6" stdDeviation="10" flood-color="#0F172A" flood-opacity="0.16"/>
    </filter>

    <linearGradient id="bannerGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#1E3A5F"/>
      <stop offset="100%" stop-color="#1D4ED8"/>
    </linearGradient>

    <marker id="moveArrow" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#EA580C"/>
    </marker>

    <g id="piece-king">
      <path d="M -2,-17 L 2,-17 L 2,-13 L 5,-13 L 5,-10 L 2,-10 L 2,-7 C 7,-7 10,-3 9,3 L 7,10 L -7,10 L -9,3 C -10,-3 -7,-7 -2,-7 L -2,-10 L -5,-10 L -5,-13 L -2,-13 Z"/>
      <rect x="-9" y="10" width="18" height="3.5" rx="1.5"/>
      <rect x="-11" y="13.5" width="22" height="3" rx="1.2"/>
    </g>
    <g id="piece-queen">
      <circle cx="-10" cy="-10" r="2.2"/><circle cx="-5" cy="-13" r="2.2"/><circle cx="0" cy="-14.5" r="2.2"/><circle cx="5" cy="-13" r="2.2"/><circle cx="10" cy="-10" r="2.2"/>
      <path d="M -9,-8 L -5,0 L -4,-10 L 0,-1 L 4,-10 L 5,0 L 9,-8 L 7,10 L -7,10 Z"/>
      <rect x="-9" y="10" width="18" height="3.5" rx="1.5"/>
      <rect x="-11" y="13.5" width="22" height="3" rx="1.2"/>
    </g>
    <g id="piece-rook">
      <path d="M -9,-13 L -5,-13 L -5,-9 L -2,-9 L -2,-13 L 2,-13 L 2,-9 L 5,-9 L 5,-13 L 9,-13 L 9,-5 L 6,-3 L 7,10 L -7,10 L -6,-3 L -9,-5 Z"/>
      <rect x="-9" y="10" width="18" height="3.5" rx="1.5"/>
      <rect x="-11" y="13.5" width="22" height="3" rx="1.2"/>
    </g>
    <g id="piece-knight">
      <path d="M -7,10 L -6,2 C -6,-2 -9,-4 -9,-7 C -9,-10 -5,-13 -1,-14 L 1,-16 L 3,-13 C 7,-12 10,-8 10,-3 C 10,2 6,4 4,5 L 7,10 Z"/>
      <rect x="-9" y="10" width="18" height="3.5" rx="1.5"/>
      <rect x="-11" y="13.5" width="22" height="3" rx="1.2"/>
    </g>
    <g id="piece-bishop">
      <circle cx="0" cy="-15" r="2.3"/>
      <path d="M 0,-12 C 6,-9 8,-3 6,4 L 7,10 L -7,10 L -6,4 C -8,-3 -6,-9 0,-12 Z"/>
      <rect x="-9" y="10" width="18" height="3.5" rx="1.5"/>
      <rect x="-11" y="13.5" width="22" height="3" rx="1.2"/>
    </g>
  </defs>

  <rect width="1120" height="610" rx="12" fill="#FFFFFF"/>
  <rect x="1" y="1" width="1118" height="608" rx="11" fill="none" stroke="#E2E8F0" stroke-width="1.5"/>

  <text x="36" y="34" class="sans kicker">{escape(kicker)}</text>
  <text x="36" y="58" class="sans fig-title">{escape(title)}</text>
  <line x1="28" y1="72" x2="1092" y2="72" stroke="#E2E8F0" stroke-width="1"/>

  <g filter="url(#boardShadow)">
    <rect x="36" y="92" width="448" height="486" rx="12" fill="#0F172A"/>
    <rect x="37" y="93" width="446" height="484" rx="11" fill="none" stroke="#334155" stroke-width="1"/>
  </g>

  <g>
    <rect x="52" y="104" width="416" height="28" rx="6" fill="#1E293B"/>
    <g transform="translate(68, 118)" stroke="#38BDF8" stroke-width="1.5" fill="none">
      <circle cx="0" cy="0" r="6"/>
      <polyline points="0,-3.5 0,0 2.5,1.5"/>
    </g>
    <text x="82" y="122" class="mono" font-size="11" font-weight="700" fill="#38BDF8">PNT</text>
    <text x="112" y="122" class="mono" font-size="10.8" fill="#CBD5E1">{escape(pnt_txt)}</text>
    <circle cx="452" cy="118" r="10" fill="#2563EB"/>
    <text x="452" y="122" text-anchor="middle" class="mono pin-txt">2</text>
  </g>

  <g class="mono coord" text-anchor="middle">
{ranks}
  </g>
  <g class="mono coord" text-anchor="middle">
{files}
  </g>

  <g transform="translate(68, 148)">
    <rect width="384" height="384" fill="url(#chessGrid)" stroke="#475569" stroke-width="1.5"/>
    <g fill="none" stroke="#1E3A5F" stroke-opacity="0.14" stroke-width="1.2">
      <path d="M 16,320 Q 110,260 190,295 T 365,245"/>
      <path d="M 25,355 Q 125,295 210,325 T 370,285"/>
      <path d="M 20,120 Q 130,85 230,115 T 368,78"/>
    </g>
    <g stroke="#2563EB" stroke-opacity="0.28" stroke-width="1">
      <line x1="192" y1="0" x2="192" y2="384" stroke-dasharray="4 4"/>
      <line x1="0" y1="192" x2="384" y2="192" stroke-dasharray="4 4"/>
      <circle cx="192" cy="192" r="22" fill="none"/>
    </g>
    <rect x="192" y="144" width="48" height="48" fill="#EA580C" fill-opacity="0.14" stroke="#EA580C" stroke-width="1.6" stroke-dasharray="4 2"/>
    <circle cx="216" cy="168" r="9" fill="none" stroke="#EA580C" stroke-width="1.3"/>
    <path d="M 298 250 L 230 182" stroke="#EA580C" stroke-width="2.2" stroke-dasharray="5 3" fill="none" marker-end="url(#moveArrow)"/>

    <use href="#piece-king" transform="translate(360, 24)" fill="#0F172A" stroke="#FFFFFF" stroke-width="1"/>
    <use href="#piece-rook" transform="translate(120, 24)" fill="#0F172A" stroke="#FFFFFF" stroke-width="1"/>
    <use href="#piece-knight" transform="translate(264, 120)" fill="#0F172A" stroke="#FFFFFF" stroke-width="1"/>

    <use href="#piece-queen" transform="translate(120, 360)" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.8"/>
    <use href="#piece-queen" transform="translate(168, 360)" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.8"/>
    <use href="#piece-king" transform="translate(216, 360)" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.8"/>
    <use href="#piece-queen" transform="translate(264, 312)" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.8"/>
    <use href="#piece-bishop" transform="translate(312, 264)" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.8"/>

    <circle cx="48" cy="240" r="11" fill="#1E3A5F" stroke="#FFFFFF" stroke-width="2"/>
    <text x="48" y="244" text-anchor="middle" class="mono pin-txt">1</text>
    <circle cx="348" cy="230" r="11" fill="#EA580C" stroke="#FFFFFF" stroke-width="2"/>
    <text x="348" y="234" text-anchor="middle" class="mono pin-txt">3</text>
  </g>

  <circle cx="468" cy="554" r="11" fill="#475569" stroke="#FFFFFF" stroke-width="2"/>
  <text x="468" y="558" text-anchor="middle" class="mono pin-txt">4</text>

  <text x="524" y="108" class="sans kicker">{escape(map_hdr)}</text>

  <g filter="url(#cardShadow)">
    <rect x="524" y="122" width="560" height="78" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.2"/>
    <rect x="524" y="122" width="6" height="78" rx="3" fill="#1E3A5F"/>
    <circle cx="558" cy="161" r="14" fill="#1E3A5F"/>
    <text x="558" y="165" text-anchor="middle" class="mono pin-txt">1</text>
    <text x="588" y="152" class="sans card-title">{escape(c1_t)}</text>
    <text x="588" y="175" class="sans card-sub">{escape(c1_s)}</text>
  </g>

  <g filter="url(#cardShadow)">
    <rect x="524" y="212" width="560" height="78" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.2"/>
    <rect x="524" y="212" width="6" height="78" rx="3" fill="#2563EB"/>
    <circle cx="558" cy="251" r="14" fill="#2563EB"/>
    <text x="558" y="255" text-anchor="middle" class="mono pin-txt">2</text>
    <text x="588" y="242" class="sans card-title">{escape(c2_t)}</text>
    <text x="588" y="265" class="sans card-sub">{escape(c2_s)}</text>
  </g>

  <g filter="url(#cardShadow)">
    <rect x="524" y="302" width="560" height="78" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.2"/>
    <rect x="524" y="302" width="6" height="78" rx="3" fill="#EA580C"/>
    <circle cx="558" cy="341" r="14" fill="#EA580C"/>
    <text x="558" y="345" text-anchor="middle" class="mono pin-txt">3</text>
    <text x="588" y="332" class="sans card-title">{escape(c3_t)}</text>
    <text x="588" y="355" class="sans card-sub">{escape(c3_s)}</text>
  </g>

  <g filter="url(#cardShadow)">
    <rect x="524" y="392" width="560" height="78" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.2"/>
    <rect x="524" y="392" width="6" height="78" rx="3" fill="#475569"/>
    <circle cx="558" cy="431" r="14" fill="#475569"/>
    <text x="558" y="435" text-anchor="middle" class="mono pin-txt">4</text>
    <text x="588" y="422" class="sans card-title">{escape(c4_t)}</text>
    <text x="588" y="445" class="sans card-sub">{escape(c4_s)}</text>
  </g>

  <g filter="url(#cardShadow)">
    <rect x="524" y="486" width="560" height="92" rx="10" fill="url(#bannerGrad)"/>
    <rect x="542" y="504" width="4" height="56" rx="2" fill="#38BDF8"/>
    <text x="560" y="523" class="sans" font-size="15.5" font-weight="700" fill="#FFFFFF">{escape(ban_t)}</text>
    <text x="560" y="545" class="sans" font-size="12.5" fill="#E2E8F0">{escape(ban_s1)}</text>
    <text x="560" y="563" class="sans" font-size="12.5" fill="#E2E8F0">{escape(ban_s2)}</text>
  </g>
</svg>
"""
    return write_figure_svg("fig2-chess", lang, svg)


def fig3_spectrum(lang):
    tr = lang == "tr"
    if tr:
        aria_title = "Şekil 3. Coğrafi İstihbarat Yelpazesi: Dört Soru, Karar Noktası ve Kurumsal Katmanlar"
        aria_desc = (
            "Geçmişten geleceğe uzanan dört sorulu zamansal yelpaze: bugüne kadar orada ne oldu (D1 Coğrafi İstihbarat), "
            "şu anda orada ne oluyor (D2 Konumsal İstihbarat), Karar Noktası'nda karara esas seçeneklerim neler "
            "(D3 Hedef İstihbaratı) ve bundan sonra neler olabilir (D6 Tahminsel Coğrafi İstihbarat), "
            "yatay Geo-AI (D5) ve kapalı geri besleme döngüsüyle gösterilir."
        )
        kicker = "DÖRT SORULU YELPAZE · BÖLÜM 4.9"
        title = "Coğrafi İstihbarat Yelpazesi: Dört Komuta Sorusu ve Kurumsal Katmanlar"
        q1_tag, q1_h, q1_s1, q1_s2 = "1. SORU", "Bugüne kadar ne oldu?", "Kalıcı temel altlık ve", "harekât sonrası arazi değişimi"
        q2_tag, q2_h, q2_s1, q2_s2 = "2. SORU", "Şu anda ne oluyor?", "Canlı operasyonel resim ve", "hareketli aktör takibi"
        dp_tag, dp_h, dp_s1, dp_s2 = "3. SORU · KARAR NOKTASI", "Seçeneklerim neler?", "Karara esas kinetik / dışı", "hareket tarzları ve CDE/AK"
        q3_tag, q3_h, q3_s1, q3_s2 = "4. SORU", "Bundan sonra ne olabilir?", "Mekânsal-zamansal simülasyon", "ve toplama deneyleri"
        ax_past, ax_pres, ax_fut = "GEÇMİŞ", "ŞİMDİ", "GELECEK"
        d1_n, d1_o1, d1_o2, d1_t = "Coğrafi İstihbarat", "Ulusal sivil ve askerî", "haritacılık (örn. HGM, SHOD)", "GÜNLER – ON YILLAR"
        d2_n, d2_o1, d2_o2, d2_t = "Konumsal İstihbarat", "Stratejik/operatif askerî", "istihbarat (J2/A2, ISR)", "SANİYELER – SAATLER"
        d3_n, d3_o1, d3_o2, d3_t = "Hedef İstihbaratı", "Hedef uzmanları ve", "onay makamları", "KARAR MATRİSİ · GÜVEN VE AK"
        d6_n, d6_o1, d6_o2, d6_t = "Tahminsel GEOINT", "Stratejik ulusal karargâh", "(MGK vb.)", "KAPALI DÖNGÜ ÖNGÖRÜ"
        note1_b = "3. Soru — Karar Noktası (D3):"
        note1_t = '"Karara esas seçeneklerim neler?" sorusunu güven eşiği, tali hasar (CDE), hukuki uygunluk ve seçenek matrisiyle yanıtlar.'
        note2_b = "Yatay Geo-AI (GAVLLM) ve Kapalı Döngü:"
        note2_t = "Anlık konumsal izler (D2), seçilen karar sonuçları (D3) ve harekât sonrası güncellemeler D6 modellerini ve D1 altlığını besler."
    else:
        aria_title = "Figure 3. The Geointelligence Spectrum: Four Questions, Decision Point, and Institutional Layers"
        aria_desc = (
            "Four-question temporal and institutional spectrum from past to future: what happened up to today (D1 Geographic Intelligence), "
            "what is happening now (D2 Spatial Intelligence), what are my decision-grade options at the Decision Point "
            "(D3 Target Intelligence), and what could happen next (D6 Predictive GEOINT), supported by cross-cutting Geo-AI (D5)."
        )
        kicker = "FOUR-QUESTION SPECTRUM · SECTION 4.9"
        title = "The Geointelligence Spectrum: Four Command Questions & Institutional Layers"
        q1_tag, q1_h, q1_s1, q1_s2 = "QUESTION 1", "What happened up to today?", "Persistent baseline &", "post-operation terrain change"
        q2_tag, q2_h, q2_s1, q2_s2 = "QUESTION 2", "What is happening now?", "Live operational picture &", "mobile-actor tracking"
        dp_tag, dp_h, dp_s1, dp_s2 = "Q3 · DECISION POINT", "Decision-grade options?", "Kinetic / non-kinetic COAs,", "confidence, CDE & ROE checks"
        q3_tag, q3_h, q3_s1, q3_s2 = "QUESTION 4", "What could happen next?", "Spatio-temporal simulation &", "collection experiments"
        ax_past, ax_pres, ax_fut = "PAST", "PRESENT", "FUTURE"
        d1_n, d1_o1, d1_o2, d1_t = "Geographic Intelligence", "National civil & military", "mapping bodies (e.g., HGM, SHOD)", "DAYS – DECADES"
        d2_n, d2_o1, d2_o2, d2_t = "Spatial Intelligence", "Strategic & operational", "military intel (J2/A2, ISR)", "SECONDS – HOURS"
        d3_n, d3_o1, d3_o2, d3_t = "Target Intelligence", "Specialist targeteers &", "approval authorities", "DECISION MATRIX · CONFIDENCE"
        d6_n, d6_o1, d6_o2, d6_t = "Predictive GEOINT", "Strategic national HQ", "(e.g., NSC / MGK)", "CLOSED-LOOP FORECASTS"
        note1_b = "Question 3 — Decision Point (D3):"
        note1_t = 'Answers "What are my decision-grade options?" with confidence bounds, legal/CDE validation, and comparative COAs.'
        note2_b = "Cross-Cutting Geo-AI (GAVLLM) & Closed Loop:"
        note2_t = "Live spatial tracks (D2), chosen decision outcomes (D3), and post-op updates continuously retrain D6 and refresh D1."

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 555" width="2240" height="1110" shape-rendering="geometricPrecision" text-rendering="geometricPrecision" role="img" aria-labelledby="t3 d3">
  <title id="t3">{escape(aria_title)}</title>
  <desc id="d3">{escape(aria_desc)}</desc>

  <defs>
    <style>
      .sans {{ font-family: "DejaVu Sans", "Liberation Sans", "Inter", Arial, sans-serif; }}
      .mono {{ font-family: "DejaVu Sans Mono", "Liberation Mono", Consolas, monospace; }}
      .kicker {{ font-size: 11px; font-weight: 700; letter-spacing: 1.6px; fill: #64748B; }}
      .fig-title {{ font-size: 19px; font-weight: 700; fill: #0F172A; }}
      .q-tag {{ font-size: 10.5px; font-weight: 700; letter-spacing: 1.1px; }}
      .q-head {{ font-size: 14.2px; font-weight: 700; fill: #0F172A; }}
      .q-sub {{ font-size: 11.8px; fill: #475569; }}
      .layer-code {{ font-size: 11.5px; font-weight: 700; letter-spacing: 0.8px; }}
      .layer-name {{ font-size: 15px; font-weight: 700; fill: #FFFFFF; }}
      .layer-org {{ font-size: 11.8px; fill: #E2E8F0; }}
      .layer-time {{ font-size: 10px; font-weight: 600; fill: #CBD5E1; }}
      .axis-lbl {{ font-size: 11px; font-weight: 700; letter-spacing: 1.3px; fill: #64748B; }}
    </style>

    <pattern id="dotGrid" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="12" cy="12" r="0.9" fill="#CBD5E1" opacity="0.5"/>
    </pattern>

    <linearGradient id="axisGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#1E3A5F"/>
      <stop offset="38%" stop-color="#2563EB"/>
      <stop offset="65%" stop-color="#EA580C"/>
      <stop offset="100%" stop-color="#5B21B6"/>
    </linearGradient>

    <linearGradient id="gD1" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#1E3A5F"/>
      <stop offset="100%" stop-color="#142947"/>
    </linearGradient>
    <linearGradient id="gD2" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#2563EB"/>
      <stop offset="100%" stop-color="#1D4ED8"/>
    </linearGradient>
    <linearGradient id="gD3" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#1E293B"/>
      <stop offset="100%" stop-color="#0F172A"/>
    </linearGradient>
    <linearGradient id="gD6" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#6D28D9"/>
      <stop offset="100%" stop-color="#4C1D95"/>
    </linearGradient>

    <filter id="cardShadow" x="-6%" y="-6%" width="112%" height="118%">
      <feDropShadow dx="0" dy="3" stdDeviation="5" flood-color="#0F172A" flood-opacity="0.08"/>
    </filter>
  </defs>

  <rect width="1120" height="555" rx="12" fill="#FFFFFF"/>
  <rect x="1" y="1" width="1118" height="553" rx="11" fill="none" stroke="#E2E8F0" stroke-width="1.5"/>

  <rect x="28" y="76" width="1064" height="460" rx="8" fill="#F8FAFC"/>
  <rect x="28" y="76" width="1064" height="460" rx="8" fill="url(#dotGrid)"/>

  <text x="36" y="34" class="sans kicker">{escape(kicker)}</text>
  <text x="36" y="58" class="sans fig-title">{escape(title)}</text>
  <line x1="28" y1="70" x2="1092" y2="70" stroke="#E2E8F0" stroke-width="1"/>

  <g stroke="#94A3B8" stroke-width="1.6" stroke-dasharray="4 3">
    <line x1="172" y1="200" x2="172" y2="296"/>
    <line x1="430" y1="200" x2="430" y2="296"/>
    <line x1="688" y1="200" x2="688" y2="296" stroke="#EA580C"/>
    <line x1="946" y1="200" x2="946" y2="296"/>
  </g>

  <g filter="url(#cardShadow)">
    <rect x="52" y="96" width="240" height="104" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.2"/>
    <rect x="52" y="96" width="240" height="5" rx="2.5" fill="#1E3A5F"/>
    <text x="172" y="122" text-anchor="middle" class="mono q-tag" fill="#1E3A5F">{escape(q1_tag)}</text>
    <text x="172" y="148" text-anchor="middle" class="sans q-head">{escape(q1_h)}</text>
    <text x="172" y="170" text-anchor="middle" class="sans q-sub">{escape(q1_s1)}</text>
    <text x="172" y="186" text-anchor="middle" class="sans q-sub">{escape(q1_s2)}</text>
  </g>

  <g filter="url(#cardShadow)">
    <rect x="310" y="96" width="240" height="104" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.2"/>
    <rect x="310" y="96" width="240" height="5" rx="2.5" fill="#2563EB"/>
    <text x="430" y="122" text-anchor="middle" class="mono q-tag" fill="#2563EB">{escape(q2_tag)}</text>
    <text x="430" y="148" text-anchor="middle" class="sans q-head">{escape(q2_h)}</text>
    <text x="430" y="170" text-anchor="middle" class="sans q-sub">{escape(q2_s1)}</text>
    <text x="430" y="186" text-anchor="middle" class="sans q-sub">{escape(q2_s2)}</text>
  </g>

  <g filter="url(#cardShadow)">
    <rect x="568" y="96" width="240" height="104" rx="10" fill="#FFF7ED" stroke="#EA580C" stroke-width="1.6" stroke-dasharray="5 3"/>
    <rect x="590" y="108" width="196" height="20" rx="10" fill="#EA580C"/>
    <text x="688" y="122" text-anchor="middle" class="mono q-tag" fill="#FFFFFF">{escape(dp_tag)}</text>
    <text x="688" y="149" text-anchor="middle" class="sans q-head" fill="#9A3412">{escape(dp_h)}</text>
    <text x="688" y="170" text-anchor="middle" class="sans q-sub">{escape(dp_s1)}</text>
    <text x="688" y="186" text-anchor="middle" class="sans q-sub">{escape(dp_s2)}</text>
  </g>

  <g filter="url(#cardShadow)">
    <rect x="826" y="96" width="240" height="104" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.2"/>
    <rect x="826" y="96" width="240" height="5" rx="2.5" fill="#5B21B6"/>
    <text x="946" y="122" text-anchor="middle" class="mono q-tag" fill="#5B21B6">{escape(q3_tag)}</text>
    <text x="946" y="148" text-anchor="middle" class="sans q-head">{escape(q3_h)}</text>
    <text x="946" y="170" text-anchor="middle" class="sans q-sub">{escape(q3_s1)}</text>
    <text x="946" y="186" text-anchor="middle" class="sans q-sub">{escape(q3_s2)}</text>
  </g>

  <text x="52" y="234" class="mono axis-lbl">{escape(ax_past)}</text>
  <rect x="394" y="220" width="72" height="16" rx="4" fill="#F8FAFC"/>
  <text x="430" y="232" text-anchor="middle" class="mono axis-lbl">{escape(ax_pres)}</text>
  <text x="1062" y="234" text-anchor="end" class="mono axis-lbl">{escape(ax_fut)}</text>

  <rect x="52" y="246" width="1008" height="4" rx="2" fill="url(#axisGrad)"/>
  <polygon points="1072,248 1054,239 1054,257" fill="#5B21B6"/>

  <circle cx="172" cy="248" r="12" fill="#1E3A5F" stroke="#FFFFFF" stroke-width="3"/>
  <circle cx="430" cy="248" r="12" fill="#2563EB" stroke="#FFFFFF" stroke-width="3"/>
  <polygon points="688,233 703,248 688,263 673,248" fill="#0F172A" stroke="#EA580C" stroke-width="3"/>
  <circle cx="946" cy="248" r="12" fill="#5B21B6" stroke="#FFFFFF" stroke-width="3"/>

  <g filter="url(#cardShadow)">
    <rect x="52" y="296" width="240" height="134" rx="10" fill="url(#gD1)"/>
    <rect x="144" y="310" width="56" height="20" rx="10" fill="#FFFFFF" fill-opacity="0.18"/>
    <text x="172" y="324" text-anchor="middle" class="mono layer-code" fill="#FFFFFF">D1</text>
    <text x="172" y="352" text-anchor="middle" class="sans layer-name">{escape(d1_n)}</text>
    <text x="172" y="376" text-anchor="middle" class="sans layer-org">{escape(d1_o1)}</text>
    <text x="172" y="392" text-anchor="middle" class="sans layer-org">{escape(d1_o2)}</text>
    <text x="172" y="416" text-anchor="middle" class="mono layer-time">{escape(d1_t)}</text>
  </g>

  <g filter="url(#cardShadow)">
    <rect x="310" y="296" width="240" height="134" rx="10" fill="url(#gD2)"/>
    <rect x="402" y="310" width="56" height="20" rx="10" fill="#FFFFFF" fill-opacity="0.22"/>
    <text x="430" y="324" text-anchor="middle" class="mono layer-code" fill="#FFFFFF">D2</text>
    <text x="430" y="352" text-anchor="middle" class="sans layer-name">{escape(d2_n)}</text>
    <text x="430" y="376" text-anchor="middle" class="sans layer-org">{escape(d2_o1)}</text>
    <text x="430" y="392" text-anchor="middle" class="sans layer-org">{escape(d2_o2)}</text>
    <text x="430" y="416" text-anchor="middle" class="mono layer-time">{escape(d2_t)}</text>
  </g>

  <g filter="url(#cardShadow)">
    <rect x="568" y="296" width="240" height="134" rx="10" fill="url(#gD3)"/>
    <rect x="568" y="296" width="240" height="5" rx="2.5" fill="#EA580C"/>
    <rect x="660" y="310" width="56" height="20" rx="10" fill="#EA580C"/>
    <text x="688" y="324" text-anchor="middle" class="mono layer-code" fill="#FFFFFF">D3</text>
    <text x="688" y="352" text-anchor="middle" class="sans layer-name">{escape(d3_n)}</text>
    <text x="688" y="376" text-anchor="middle" class="sans layer-org">{escape(d3_o1)}</text>
    <text x="688" y="392" text-anchor="middle" class="sans layer-org">{escape(d3_o2)}</text>
    <text x="688" y="416" text-anchor="middle" class="mono layer-time">{escape(d3_t)}</text>
  </g>

  <g filter="url(#cardShadow)">
    <rect x="826" y="296" width="240" height="134" rx="10" fill="url(#gD6)"/>
    <rect x="918" y="310" width="56" height="20" rx="10" fill="#FFFFFF" fill-opacity="0.22"/>
    <text x="946" y="324" text-anchor="middle" class="mono layer-code" fill="#FFFFFF">D6</text>
    <text x="946" y="352" text-anchor="middle" class="sans layer-name">{escape(d6_n)}</text>
    <text x="946" y="376" text-anchor="middle" class="sans layer-org">{escape(d6_o1)}</text>
    <text x="946" y="392" text-anchor="middle" class="sans layer-org">{escape(d6_o2)}</text>
    <text x="946" y="416" text-anchor="middle" class="mono layer-time">{escape(d6_t)}</text>
  </g>

  <rect x="52" y="448" width="1014" height="72" rx="8" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.1"/>
  <circle cx="72" cy="472" r="4.5" fill="#EA580C"/>
  <text x="86" y="476" class="sans" font-size="10.5" fill="#334155">
    <tspan font-weight="700" fill="#0F172A">{escape(note1_b)}</tspan> {escape(note1_t)}
  </text>
  <circle cx="72" cy="500" r="4.5" fill="#2563EB"/>
  <text x="86" y="504" class="sans" font-size="10.5" fill="#334155">
    <tspan font-weight="700" fill="#0F172A">{escape(note2_b)}</tspan> {escape(note2_t)}
  </text>
</svg>
"""
    return write_figure_svg("fig3-spectrum", lang, svg)


def fig4_coverage_matrix(lang):
    tr = lang == "tr"
    data = [
        [2, 2, 2, 2, 2, 2, 2],
        [2, 2, 1, 2, 1, 1, 2],
        [2, 1, 1, 1, 2, 1, 0],
        [2, 2, 2, 2, 2, 2, 1],
        [2, 2, 2, 2, 2, 2, 0],
        [2, 2, 2, 2, 1, 2, 0],
        [2, 1, 0, 1, 1, 0, 1],
        [2, 1, 1, 1, 1, 0, 1],
        [2, 0, 0, 0, 0, 0, 0],
        [2, 1, 1, 1, 2, 1, 2],
        [2, 1, 1, 1, 1, 1, 1],
    ]
    if tr:
        aria_title = "Şekil 4. Tanım Kapsama Matrisi Isı Haritası"
        aria_desc = "Yazarın yedi bileşenli çerçevesi ile ABD, NATO, Birleşik Krallık, Çin, Rusya ve uluslararası standartların on bir boyutlu kapsama karşılaştırması."
        kicker = "KARŞILAŞTIRMALI DOKTRİN MATRİSİ · BÖLÜM 6.1"
        title = "Tanım Kapsama Matrisi: Yazarın Çerçevesi ile Ulusal ve Uluslararası Doktrinler"
        cols = [
            ("Yazarın", "Mimarisi"),
            ("ABD", "(JP 2-03/3-60)"),
            ("NATO", "(AAP-06/3.9)"),
            ("Birleşik Krallık", "(JDP 2-00)"),
            ("Çin", "(ÇHO/ISF-ASF)"),
            ("Rusya", "(VTU/RUSI)"),
            ("Uluslararası", "(UN-GGIM/ISO)"),
        ]
        rows = [
            "1. Sabit coğrafi varlık / temel altlık",
            "2. n-boyutlu öznitelikler (spektral / beşerî)",
            "3. Statik vs. dinamik açık ontolojik ayrım",
            "4. Canlı / hareketli / geçici aktör takibi",
            "5. Çoklu-İST / çoklu algılayıcı füzyonu",
            "6. Ayrı Hedef İstihbaratı karar-düzeyi katmanı",
            "7. Asimetrik servis yönetişimi (arz / talep)",
            "8. Özgün Coğrafi Yapay Zekâ (GAVLLM MoE)",
            "9. Özgün Tahminsel Coğrafi İstihbarat (D6)",
            "10. Ulusal kurumsal iş bölümü / mükerrerlik",
            "11. Özgün Karşı-GEOINT & Sentinel savunması (D7)",
        ]
        labels = {0: "Yok", 1: "Kısmi", 2: "Açık"}
        dim_hdr = "ANALİTİK BOYUT"
        foot = "Kaynak: Yazarın tam metin kaynak sentezine (10 U.S.C. §467, NGA, JP 2-03/3-60, NATO AAP-06/AJP-3.9, UK JDP 2-00/CETAS, NDU/CASI/Takshashila, FMSO/CNA/RUSI, UN-GGIM 2018–2019) dayalı sınıflandırma."
    else:
        aria_title = "Figure 4. Definition Coverage Matrix Heatmap"
        aria_desc = "Eleven-dimension coverage comparison across the author's seven-part framework and six verified doctrinal/standards comparators."
        kicker = "COMPARATIVE DOCTRINAL MATRIX · SECTION 6.1"
        title = "Definition Coverage Matrix: Author's Framework vs. National and International Doctrines"
        cols = [
            ("Author's", "Framework"),
            ("USA", "(JP 2-03/3-60)"),
            ("NATO", "(AAP-06/3.9)"),
            ("United Kingdom", "(JDP 2-00)"),
            ("China", "(PLA/ISF-ASF)"),
            ("Russia", "(VTU/RUSI)"),
            ("International", "(UN-GGIM/ISO)"),
        ]
        rows = [
            "1. Fixed geographic entities / foundation data",
            "2. n-dimensional attributes (spectral / human)",
            "3. Explicit static vs. dynamic ontological split",
            "4. Dynamic living / mobile / relocatable tracking",
            "5. Multi-INT / multi-sensor fusion",
            "6. Dedicated Target Intelligence decision layer",
            "7. Asymmetric service model (open push / scoped pull)",
            "8. Explicit Geo-AI (GAVLLM MoE architecture)",
            "9. Dedicated Predictive GEOINT discipline (D6)",
            "10. National division of labor (anti-duplication)",
            "11. Dedicated Counter-GEOINT & Sentinel AI (D7)",
        ]
        labels = {0: "Absent", 1: "Partial", 2: "Explicit"}
        dim_hdr = "ANALYTICAL DIMENSION"
        foot = "Source: Author's synthesis of verified full-text sources (10 U.S.C. §467, NGA, JP 2-03/3-60, NATO AAP-06/AJP-3.9, UK JDP 2-00/CETAS, NDU/CASI/Takshashila, FMSO/CNA/RUSI, UN-GGIM 2018–2019)."

    cell_styles = {
        2: ("#1E3A8A", "#1E40AF", "#FFFFFF", "700"),
        1: ("#FEF3C7", "#F59E0B", "#92400E", "600"),
        0: ("#F1F5F9", "#CBD5E1", "#64748B", "500"),
    }

    x0, col_w, gap_x = 392, 118, 6
    y0, row_h, gap_y = 148, 44, 6

    col_svg = []
    for j, (c1, c2) in enumerate(cols):
        cx = x0 + j * (col_w + gap_x) + col_w / 2
        bg_c = "#EFF6FF" if j == 0 else "#F8FAFC"
        bd_c = "#2563EB" if j == 0 else "#CBD5E1"
        col_svg.append(f'<rect x="{x0 + j * (col_w + gap_x)}" y="96" width="{col_w}" height="44" rx="7" fill="{bg_c}" stroke="{bd_c}" stroke-width="1.2"/>')
        col_svg.append(f'<text x="{cx:.1f}" y="114" text-anchor="middle" class="sans" font-size="11.2" font-weight="700" fill="#0F172A">{escape(c1)}</text>')
        col_svg.append(f'<text x="{cx:.1f}" y="130" text-anchor="middle" class="sans" font-size="10.0" fill="#475569">{escape(c2)}</text>')

    grid_svg = []
    for i, r_lbl in enumerate(rows):
        ry = y0 + i * (row_h + gap_y)
        rbg = "#FFFFFF" if i % 2 == 0 else "#F8FAFC"
        grid_svg.append(f'<rect x="32" y="{ry}" width="350" height="{row_h}" rx="7" fill="{rbg}" stroke="#E2E8F0" stroke-width="1"/>')
        grid_svg.append(f'<text x="46" y="{ry + 26}" class="sans" font-size="11.6" font-weight="600" fill="#0F172A">{escape(r_lbl)}</text>')
        for j, val in enumerate(data[i]):
            cx = x0 + j * (col_w + gap_x)
            fill_c, stroke_c, txt_c, fw = cell_styles[val]
            grid_svg.append(f'<rect x="{cx}" y="{ry}" width="{col_w}" height="{row_h}" rx="7" fill="{fill_c}" stroke="{stroke_c}" stroke-width="1.1"/>')
            grid_svg.append(f'<text x="{cx + col_w / 2:.1f}" y="{ry + 27}" text-anchor="middle" class="sans" font-size="11.5" font-weight="{fw}" fill="{txt_c}">{escape(labels[val])}</text>')

    # Legend pills top-right
    leg_x = 870
    leg_svg = []
    for idx, val in enumerate((2, 1, 0)):
        lx = leg_x + idx * 124
        fc, sc, tc, fw = cell_styles[val]
        leg_svg.append(f'<rect x="{lx}" y="38" width="112" height="24" rx="12" fill="{fc}" stroke="{sc}" stroke-width="1.1"/>')
        leg_svg.append(f'<text x="{lx + 56}" y="54" text-anchor="middle" class="sans" font-size="11" font-weight="{fw}" fill="{tc}">{escape(labels[val])}</text>')

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 754" width="2560" height="1508" shape-rendering="geometricPrecision" text-rendering="geometricPrecision" role="img" aria-labelledby="t4 d4">
  <title id="t4">{escape(aria_title)}</title>
  <desc id="d4">{escape(aria_desc)}</desc>
  <defs>
    <style>
      .sans {{ font-family: "DejaVu Sans", "Liberation Sans", "Inter", Arial, sans-serif; }}
      .kicker {{ font-size: 11px; font-weight: 700; letter-spacing: 1.6px; fill: #64748B; }}
      .fig-title {{ font-size: 18.5px; font-weight: 700; fill: #0F172A; }}
    </style>
  </defs>

  <rect width="1280" height="754" rx="12" fill="#FFFFFF"/>
  <rect x="1" y="1" width="1278" height="752" rx="11" fill="none" stroke="#E2E8F0" stroke-width="1.5"/>

  <text x="34" y="34" class="sans kicker">{escape(kicker)}</text>
  <text x="34" y="58" class="sans fig-title">{escape(title)}</text>
  {"".join(leg_svg)}
  <line x1="28" y1="76" x2="1252" y2="76" stroke="#E2E8F0" stroke-width="1"/>

  <rect x="32" y="96" width="350" height="44" rx="7" fill="#0F172A"/>
  <text x="207" y="123" text-anchor="middle" class="sans" font-size="11.5" font-weight="700" letter-spacing="1.0" fill="#FFFFFF">{escape(dim_hdr)}</text>

  {"".join(col_svg)}
  {"".join(grid_svg)}

  <text x="640" y="730" text-anchor="middle" class="sans" font-size="10.4" fill="#64748B">{escape(foot)}</text>
</svg>
"""
    return write_figure_svg("fig4-coverage-matrix", lang, svg)


def fig5_hypotheses(lang):
    tr = lang == "tr"
    if tr:
        aria_title = "Şekil 5. Hipotez Doğrulama Durumu (H1–H5)"
        aria_desc = "Beş temel hipotezin (H1–H5) doğrulanmış destekleyici kanıtları, karşı-kanıtları ve sınırlılıklarının özeti."
        kicker = "AMPİRİK DEĞERLENDİRME · BÖLÜM 7"
        title = "Hipotez Doğrulama Durumu (H1–H5): Destekleyici Kanıtlar ve Karşı-Kanıt / Sınırlılıklar"
        headers = ["ID", "Hipotez", "Tam Metin Destekleyici Kanıt", "Karşı-Kanıt ve Sınırlılıklar", "Yargı"]
        rows = [
            ("H1", "Katman ayrımı mükerrer coğrafi toplamayı azaltır",
             "GAO-15-193 & GAO-13-94 mükerrerliği doğruluyor; UN-GGIM 14 Tema & DoD DCIP tek altlığı destekliyor",
             "Ana neden zayıf koordinasyon; katman ayrımının nedensel etkisi henüz sınanmadı",
             ("KISMİ /", "SINANMADI"), "#FEF3C7", "#D97706", "#92400E"),
            ("H2", "Dinamik aktör analizi statik haritacılıktan ayrı bir yöntemdir",
             "Atwood (2015) 4 ABI sütunu; Llinas (2014); NGA OBP/SOM; ÇHO 2024 ASF/ISF kurumsal ayrımı",
             "ABD, NATO ve BK doktrini dinamik faaliyetleri tek GEOINT çatısı altında tutuyor",
             ("YÖNTEM", "DESTEKLİ"), "#D9F3EF", "#0F766E", "#115E59"),
            ("H3", "İnce çözünürlüklü mekânsal tahminleme ampirik tabana sahiptir",
             "Radford (2022) düşüşte %43,8 vs %4,8 başarı; Hegre vd. (2019) 36 aylık ViEWS özeti",
             "Geçmiş kayıplara bağımlı; ani şiddet tırmanmalarını öngörmede zayıf kalıyor",
             ("TEMEL", "DESTEKLİ"), "#D9F3EF", "#0F766E", "#115E59"),
            ("H4", "Geo-AI (GAVLLM & Sentinel) aldatma ve çıkarımı yürütür",
             "Yerzhanuly (2025) ViT %95,11 (>130 bin); Liu (2024) Change-Agent; CETAS (2024) MÖ-EO",
             "Tek veri seti; CETAS/CNA karıştırma belgeliyor; yerel MoE & Sentinel kıyası sınanmadı",
             ("KISITLI", "DESTEKLİ"), "#E0ECFF", "#2563EB", "#1E40AF"),
            ("H5", "Sıkışan hedefleme döngüsü ayrı D3 karar katmanını gerektirir",
             "Maven: saatten dakikaya; JP 3-60 & AJP-3.9 hedef DB/CDE; RUSI (2026) kitle-hassas",
             "Airwars (25→79 sivil kayıp): eşzamanlı AK gevşemesi yüzünden nedensellik ayrıştırılamıyor",
             ("HIZ", "DOĞRULANDI"), "#FEF3C7", "#D97706", "#92400E"),
        ]
        foot = "Kaynak: research/geoint/protocol.md ve research/evidence/*.jsonl (45/45 alıntı doğrulamalı tam metin kayıt)."
    else:
        aria_title = "Figure 5. Hypothesis Verification Status (H1–H5)"
        aria_desc = "Summary of quote-verified supporting evidence, counter-evidence, and verification verdicts across Hypotheses H1 to H5."
        kicker = "EMPIRICAL EVALUATION · SECTION 7"
        title = "Hypothesis Verification Status (H1–H5): Verified Support vs. Counter-Evidence and Limits"
        headers = ["ID", "Hypothesis", "Full-Text Supporting Evidence", "Counter-Evidence & Limits", "Verdict"]
        rows = [
            ("H1", "Layer separation reduces duplicated geospatial collection",
             "GAO-15-193 & GAO-13-94 confirm duplication; UN-GGIM 14 Themes & DoD DCIP support single foundation",
             "Attributed mainly to weak coordination; causal effect of layer split remains untested",
             ("PARTIAL /", "UNTESTED"), "#FEF3C7", "#D97706", "#92400E"),
            ("H2", "Dynamic actor analysis is methodologically distinct from mapping",
             "Atwood (2015) 4 ABI pillars; Llinas (2014); NGA OBP/SOM; PLA 2024 ASF/ISF split",
             "US, NATO & UK doctrines retain activities inside one unified GEOINT umbrella",
             ("METHOD", "SUPPORTED"), "#D9F3EF", "#0F766E", "#115E59"),
            ("H3", "Fine-resolution spatial forecasting has an empirical basis",
             "Radford (2022) 43.8% vs 4.8% de-escalation; Hegre et al. (2019) 36-mo ViEWS abstract",
             "Relies on lagged fatalities; struggles to forecast sudden escalations in violence",
             ("BASELINE", "SUPPORTED"), "#D9F3EF", "#0F766E", "#115E59"),
            ("H4", "Geo-AI (GAVLLM & Sentinel) enables extraction & Counter-GEOINT",
             "Yerzhanuly (2025) ViT 95.11% (>130k); Liu (2024) Change-Agent; CETAS (2024) ML-EO",
             "Single dataset; CETAS/CNA show jamming/spoofing; native MoE & Sentinel untested",
             ("BENCHMARK", "SUPPORTED"), "#E0ECFF", "#2563EB", "#1E40AF"),
            ("H5", "Compressed AI targeting cycles require an explicit D3 gate",
             "Maven: hours to minutes; JP 3-60 & AJP-3.9 target DB/CDE; RUSI (2026) mass precision",
             "Airwars (25→79 civilian deaths): AI causal role 'nigh impossible' to isolate under ROE shift",
             ("SPEED", "VERIFIED"), "#FEF3C7", "#D97706", "#92400E"),
        ]
        foot = "Source: research/geoint/protocol.md and research/evidence/*.jsonl (45/45 quote-verified full-text records)."

    xs = [28, 100, 382, 738, 1094]
    ws = [62, 272, 346, 346, 158]

    hdr_svg = []
    for x, w, h in zip(xs, ws, headers):
        hdr_svg.append(f'<rect x="{x}" y="88" width="{w}" height="40" rx="7" fill="#1E3A5F"/>')
        hdr_svg.append(f'<text x="{x + w / 2:.1f}" y="113" text-anchor="middle" class="sans" font-size="12" font-weight="700" fill="#FFFFFF">{escape(h)}</text>')

    rows_svg = []
    y = 140
    row_h, step = 96, 108
    for idx, (hid, hyp, sup, cnt, v_lines, v_bg, v_bd, v_tx) in enumerate(rows):
        bg = "#F8FAFC" if idx % 2 == 0 else "#FFFFFF"
        rows_svg.append(f'<rect x="{xs[0]}" y="{y}" width="{ws[0]}" height="{row_h}" rx="8" fill="{bg}" stroke="#CBD5E1" stroke-width="1.1"/>')
        rows_svg.append(f'<text x="{xs[0] + ws[0] / 2:.1f}" y="{y + 54}" text-anchor="middle" class="sans" font-size="15" font-weight="700" fill="#1E3A5F">{escape(hid)}</text>')

        for col_i, (val, wrap_w, fw) in enumerate(((hyp, 31, "600"), (sup, 41, "400"), (cnt, 41, "400")), start=1):
            x, w = xs[col_i], ws[col_i]
            rows_svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{row_h}" rx="8" fill="{bg}" stroke="#CBD5E1" stroke-width="1.1"/>')
            lines = wrap_lines(val, wrap_w)[:4]
            total_h = (len(lines) - 1) * 18
            start_y = y + (row_h - total_h) / 2 + 4
            for li, ln in enumerate(lines):
                rows_svg.append(f'<text x="{x + 14}" y="{start_y + li * 18:.1f}" class="sans" font-size="11.4" font-weight="{fw}" fill="#0F172A">{escape(ln)}</text>')

        rows_svg.append(f'<rect x="{xs[4]}" y="{y}" width="{ws[4]}" height="{row_h}" rx="8" fill="{v_bg}" stroke="{v_bd}" stroke-width="1.8"/>')
        rows_svg.append(f'<text x="{xs[4] + ws[4] / 2:.1f}" y="{y + 44}" text-anchor="middle" class="sans" font-size="11.4" font-weight="700" fill="{v_tx}">{escape(v_lines[0])}</text>')
        rows_svg.append(f'<text x="{xs[4] + ws[4] / 2:.1f}" y="{y + 62}" text-anchor="middle" class="sans" font-size="11.4" font-weight="700" fill="{v_tx}">{escape(v_lines[1])}</text>')
        y += step

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 710" width="2560" height="1420" shape-rendering="geometricPrecision" text-rendering="geometricPrecision" role="img" aria-labelledby="t5 d5">
  <title id="t5">{escape(aria_title)}</title>
  <desc id="d5">{escape(aria_desc)}</desc>
  <defs>
    <style>
      .sans {{ font-family: "DejaVu Sans", "Liberation Sans", "Inter", Arial, sans-serif; }}
      .kicker {{ font-size: 11px; font-weight: 700; letter-spacing: 1.6px; fill: #64748B; }}
      .fig-title {{ font-size: 18.5px; font-weight: 700; fill: #0F172A; }}
    </style>
  </defs>

  <rect width="1280" height="710" rx="12" fill="#FFFFFF"/>
  <rect x="1" y="1" width="1278" height="708" rx="11" fill="none" stroke="#E2E8F0" stroke-width="1.5"/>

  <text x="30" y="34" class="sans kicker">{escape(kicker)}</text>
  <text x="30" y="58" class="sans fig-title">{escape(title)}</text>
  <line x1="28" y1="74" x2="1252" y2="74" stroke="#E2E8F0" stroke-width="1"/>

  {"".join(hdr_svg)}
  {"".join(rows_svg)}

  <text x="640" y="692" text-anchor="middle" class="sans" font-size="10.6" fill="#64748B">{escape(foot)}</text>
</svg>
"""
    return write_figure_svg("fig5-hypotheses", lang, svg)


def fig6_gavllm_moe(lang):
    tr = lang == "tr"
    if tr:
        aria_title = "Şekil 6. Katmanlı GAVLLM-cloud, Geo-SLM-edge ve Geo-NLM-edge Çoklu Uzman Mimarisi"
        aria_desc = (
            "Stratejik bulut katmanında (GAVLLM-cloud) seyrek coğrafi uzman yönlendiricisinin deterministik "
            "jeodezik doğrulama çekirdeğiyle nasıl birleştiği; taktik ve tek er katmanına (Geo-SLM-edge) ve "
            "gömülü sensör düğümlerine (Geo-NLM-edge) nasıl damıtıldığı gösterilmektedir."
        )
        kicker = "GEO-AI MİMARİSİ · BÖLÜM 4.5.1"
        title = "Konumsal Farkındalıklı Çoklu Uzman Modeli: GAVLLM-cloud / SLM-edge / NLM-edge"
        c_tag = "1. KADEME · STRATEJİK / OPERATİF BULUT"
        c_title = "GAVLLM-cloud (Konumsal Farkındalıklı MoE Görsel-Dil Modeli)"
        c_sub = "Dış RAG yaması yerine koordinat-temelli çoklu uzman yönlendirmesi; ağır çok adımlı coğrafi işleme orkestrasyonu"
        r_hdr = "SEYREK COĞRAFİ UZMAN YÖNLENDİRİCİSİ (MoE Router)"
        e1_t, e1_s = "D1 Fotogram.", "Altlık & DSM"
        e2_t, e2_s = "D2 Çoklu-İST", "Füzyon & iz"
        e3_t, e3_s = "D3 Hedef/CDE", "Seçenek & güven"
        e4_t, e4_s = "D6 Öngörü", "Simülasyon"
        e5_t, e5_s = "Gözcü (D7)", "Karşı-GEOINT"
        k_hdr = "DETERMİNİSTİK JEODEZİK VE FİZİK ÇEKİRDEĞİ"
        k_l1 = "• Kesin WGS84 / GGRF koordinat ve datum kilidi"
        k_l2 = "• Halüsinasyon kesici geometri & görüş hattı"
        k_l3 = "• OGC/ISO şema & insan onaylı V&V geçidi"
        s_tag = "2. KADEME · TAKTİK VE TEK ER UÇ BİRİMİ (DDIL ÖZERK)"
        s_title = "Geo-SLM-edge (Damıtılmış Küçük Konumsal Dil Modeli)"
        s_b1_t, s_b1_s = "Komuta Araçları & İHA İst.", "Yerel füzyon, rota & tehdit bağlamı"
        s_b2_t, s_b2_s = "Tek Er Giyilebilir Uç Birim", "Çevrimdışı sütre, görüş hattı & mikro arazi"
        s_b3_t, s_b3_s = "Yerel Deterministik Kilit", "Önceden yüklü D1 karoları & MGRS çekirdeği"
        n_tag = "3. KADEME · GÖMÜLÜ SENSÖR VE MİKRO-UÇ (ULTRA DÜŞÜK SWaP)"
        n_title = "Geo-NLM-edge (Konumsal, Durumsal & Çevresel Nano Model)"
        n_b1_t, n_b1_s = "Sahipsiz Yer Sensörleri (UGS)", "Sismik/akustik anomali kapılaması"
        n_b2_t, n_b2_s = "Mikro-İHA & EO/IR Düğüm", "Sis/örtünme ikazı & özet paketleme"
        n_b3_t, n_b3_s = "Donanım PNT / IMU Damga", "Dar bant kesintili şifreli telemetri"
        dn_lbl = ("Damıtma & İmzalı", "Model Güncellemesi")
        up_lbl = ("Coğrafi Etiketli", "Doğrulanmış Akış")
        foot = "Kaynak: Yazarın özgün GAVLLM-cloud / SLM-edge / NLM-edge kavramı (Bölüm 4.5.1). VLLM burada çıkarım motoru vLLM değil Vision-Large Language Model anlamındadır."
    else:
        aria_title = "Figure 6. Stratified GAVLLM-cloud, Geo-SLM-edge, and Geo-NLM-edge Mixture-of-Experts Architecture"
        aria_desc = (
            "Stratified geospatial-aware Mixture-of-Experts architecture showing GAVLLM-cloud with sparse domain experts "
            "coupled to a deterministic geodetic verification kernel, distilled down to tactical and dismounted-soldier "
            "Geo-SLM-edge units and ultra-low-SWaP embedded sensor Geo-NLM-edge nodes."
        )
        kicker = "GEO-AI ARCHITECTURE · SECTION 4.5.1"
        title = "Geospatial-Aware VLLM MoE: GAVLLM-cloud / SLM-edge / NLM-edge"
        c_tag = "ECHELON 1 · STRATEGIC & OPERATIONAL CLOUD"
        c_title = "GAVLLM-cloud (Spatially Native MoE Vision-Large Language Model)"
        c_sub = "Replaces bolt-on RAG wrappers with coordinate-grounded sparse experts offloading multi-step geoprocessing"
        r_hdr = "SPARSE GEOSPATIAL MoE ROUTER"
        e1_t, e1_s = "D1 Photogram.", "Foundation & DSM"
        e2_t, e2_s = "D2 Multi-INT", "Track & fusion"
        e3_t, e3_s = "D3 Target/CDE", "Options & conf."
        e4_t, e4_s = "D6 Forecast", "Sim & collection"
        e5_t, e5_s = "Sentinel (D7)", "Counter-GEOINT"
        k_hdr = "DETERMINISTIC GEODETIC & PHYSICS KERNEL"
        k_l1 = "• Exact WGS84 / GGRF datum & projection lock"
        k_l2 = "• Anti-hallucination geometry, LOS & slope check"
        k_l3 = "• OGC/ISO schema & human-governed V&V gate"
        s_tag = "ECHELON 2 · TACTICAL & DISMOUNTED SOLDIER EDGE (DDIL AUTONOMOUS)"
        s_title = "Geo-SLM-edge (Distilled Geospatial Small Language Model)"
        s_b1_t, s_b1_s = "Command Vehicles & UAV GCS", "Local multi-INT context & corridor routing"
        s_b2_t, s_b2_s = "Dismounted Soldier Compute", "Offline defilade, LOS & micro-terrain cues"
        s_b3_t, s_b3_s = "Local Deterministic Lock", "Pre-cached D1 tiles & offline MGRS kernel"
        n_tag = "ECHELON 3 · EMBEDDED SENSOR & MICRO-EDGE (ULTRA-LOW SWaP)"
        n_title = "Geo-NLM-edge (Spatial, Situational & Environmental Nano Model)"
        n_b1_t, n_b1_s = "Unattended Ground Sensors", "Seismic/acoustic local anomaly gating"
        n_b2_t, n_b2_s = "Micro-UAV & EO/IR Nodes", "Fog/occlusion alerts & burst filtering"
        n_b3_t, n_b3_s = "Hardware PNT / IMU Stamp", "Low-bandwidth encrypted burst uplink"
        dn_lbl = ("Distillation &", "Signed Updates")
        up_lbl = ("Verified Geo-Tagged", "Telemetry Upflow")
        foot = "Source: Author's original GAVLLM-cloud / SLM-edge / NLM-edge architecture (Section 4.5.1). VLLM denotes Vision-Large Language Model (distinct from vLLM runtime)."

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 650" width="2560" height="1300" shape-rendering="geometricPrecision" text-rendering="geometricPrecision" role="img" aria-labelledby="t6 d6">
  <title id="t6">{escape(aria_title)}</title>
  <desc id="d6">{escape(aria_desc)}</desc>

  <defs>
    <style>
      .sans {{ font-family: "DejaVu Sans", "Liberation Sans", "Inter", Arial, sans-serif; }}
      .mono {{ font-family: "DejaVu Sans Mono", "Liberation Mono", Consolas, monospace; }}
      .kicker {{ font-size: 11px; font-weight: 700; letter-spacing: 1.6px; fill: #64748B; }}
      .fig-title {{ font-size: 19px; font-weight: 700; fill: #0F172A; }}
      .band-tag {{ font-size: 10.5px; font-weight: 700; letter-spacing: 1.2px; }}
      .band-title {{ font-size: 15px; font-weight: 700; fill: #0F172A; }}
      .band-sub {{ font-size: 11.4px; fill: #475569; }}
      .box-t {{ font-size: 10.8px; font-weight: 700; fill: #0F172A; }}
      .box-s {{ font-size: 9.8px; fill: #475569; }}
      .kern-t {{ font-size: 10.8px; font-weight: 700; fill: #FFFFFF; }}
      .kern-l {{ font-size: 10.0px; fill: #E2E8F0; }}
      .arrow-lbl {{ font-size: 10.8px; font-weight: 700; }}
    </style>

    <filter id="cardShadow" x="-4%" y="-6%" width="108%" height="116%">
      <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#0F172A" flood-opacity="0.07"/>
    </filter>
    <marker id="arrDown" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#2563EB"/>
    </marker>
    <marker id="arrUp" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#0F766E"/>
    </marker>
    <marker id="arrBi" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#EA580C"/>
    </marker>
  </defs>

  <rect width="1280" height="650" rx="12" fill="#FFFFFF"/>
  <rect x="1" y="1" width="1278" height="648" rx="11" fill="none" stroke="#E2E8F0" stroke-width="1.5"/>

  <text x="36" y="34" class="sans kicker">{escape(kicker)}</text>
  <text x="36" y="58" class="sans fig-title">{escape(title)}</text>
  <line x1="28" y1="70" x2="1252" y2="70" stroke="#E2E8F0" stroke-width="1"/>

  <g filter="url(#cardShadow)">
    <rect x="32" y="88" width="996" height="202" rx="12" fill="#F8FAFC" stroke="#1E3A5F" stroke-width="1.8"/>
    <rect x="32" y="88" width="996" height="6" rx="3" fill="#1E3A5F"/>
    <text x="50" y="112" class="mono band-tag" fill="#1E3A5F">{escape(c_tag)}</text>
    <text x="50" y="133" class="sans band-title">{escape(c_title)}</text>
    <text x="50" y="151" class="sans band-sub">{escape(c_sub)}</text>

    <rect x="50" y="164" width="596" height="112" rx="8" fill="#EFF6FF" stroke="#2563EB" stroke-width="1.3"/>
    <text x="348" y="182" text-anchor="middle" class="mono band-tag" fill="#1D4ED8">{escape(r_hdr)}</text>

    <rect x="60" y="194" width="110" height="70" rx="6" fill="#FFFFFF" stroke="#93C5FD" stroke-width="1.1"/>
    <text x="115" y="220" text-anchor="middle" class="sans box-t">{escape(e1_t)}</text>
    <text x="115" y="242" text-anchor="middle" class="sans box-s">{escape(e1_s)}</text>

    <rect x="177" y="194" width="110" height="70" rx="6" fill="#FFFFFF" stroke="#93C5FD" stroke-width="1.1"/>
    <text x="232" y="220" text-anchor="middle" class="sans box-t">{escape(e2_t)}</text>
    <text x="232" y="242" text-anchor="middle" class="sans box-s">{escape(e2_s)}</text>

    <rect x="294" y="194" width="110" height="70" rx="6" fill="#FFFFFF" stroke="#93C5FD" stroke-width="1.1"/>
    <text x="349" y="220" text-anchor="middle" class="sans box-t">{escape(e3_t)}</text>
    <text x="349" y="242" text-anchor="middle" class="sans box-s">{escape(e3_s)}</text>

    <rect x="411" y="194" width="110" height="70" rx="6" fill="#FFFFFF" stroke="#93C5FD" stroke-width="1.1"/>
    <text x="466" y="220" text-anchor="middle" class="sans box-t">{escape(e4_t)}</text>
    <text x="466" y="242" text-anchor="middle" class="sans box-s">{escape(e4_s)}</text>

    <rect x="528" y="194" width="110" height="70" rx="6" fill="#FFF1F2" stroke="#E11D48" stroke-width="1.3"/>
    <text x="583" y="220" text-anchor="middle" class="sans box-t" fill="#9F1239">{escape(e5_t)}</text>
    <text x="583" y="242" text-anchor="middle" class="sans box-s">{escape(e5_s)}</text>

    <line x1="650" y1="212" x2="680" y2="212" stroke="#EA580C" stroke-width="2.2" marker-end="url(#arrBi)"/>
    <line x1="680" y1="232" x2="650" y2="232" stroke="#EA580C" stroke-width="2.2" marker-end="url(#arrBi)"/>

    <rect x="684" y="164" width="328" height="112" rx="8" fill="#0F172A" stroke="#EA580C" stroke-width="1.6"/>
    <text x="848" y="186" text-anchor="middle" class="mono kern-t">{escape(k_hdr)}</text>
    <text x="698" y="212" class="sans kern-l">{escape(k_l1)}</text>
    <text x="698" y="234" class="sans kern-l">{escape(k_l2)}</text>
    <text x="698" y="256" class="sans kern-l">{escape(k_l3)}</text>
  </g>

  <g filter="url(#cardShadow)">
    <rect x="32" y="318" width="996" height="132" rx="12" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.8"/>
    <rect x="32" y="318" width="996" height="6" rx="3" fill="#0F766E"/>
    <text x="50" y="342" class="mono band-tag" fill="#0F766E">{escape(s_tag)}</text>
    <text x="50" y="363" class="sans band-title">{escape(s_title)}</text>

    <rect x="50" y="376" width="308" height="58" rx="8" fill="#FFFFFF" stroke="#5EEAD4" stroke-width="1.2"/>
    <text x="204" y="400" text-anchor="middle" class="sans box-t">{escape(s_b1_t)}</text>
    <text x="204" y="419" text-anchor="middle" class="sans box-s">{escape(s_b1_s)}</text>

    <rect x="376" y="376" width="308" height="58" rx="8" fill="#FFFFFF" stroke="#5EEAD4" stroke-width="1.2"/>
    <text x="530" y="400" text-anchor="middle" class="sans box-t">{escape(s_b2_t)}</text>
    <text x="530" y="419" text-anchor="middle" class="sans box-s">{escape(s_b2_s)}</text>

    <rect x="702" y="376" width="310" height="58" rx="8" fill="#FFFFFF" stroke="#5EEAD4" stroke-width="1.2"/>
    <text x="857" y="400" text-anchor="middle" class="sans box-t">{escape(s_b3_t)}</text>
    <text x="857" y="419" text-anchor="middle" class="sans box-s">{escape(s_b3_s)}</text>
  </g>

  <g filter="url(#cardShadow)">
    <rect x="32" y="476" width="996" height="126" rx="12" fill="#FFFBEB" stroke="#D97706" stroke-width="1.8"/>
    <rect x="32" y="476" width="996" height="6" rx="3" fill="#D97706"/>
    <text x="50" y="500" class="mono band-tag" fill="#B45309">{escape(n_tag)}</text>
    <text x="50" y="520" class="sans band-title">{escape(n_title)}</text>

    <rect x="50" y="532" width="308" height="56" rx="8" fill="#FFFFFF" stroke="#FCD34D" stroke-width="1.2"/>
    <text x="204" y="555" text-anchor="middle" class="sans box-t">{escape(n_b1_t)}</text>
    <text x="204" y="574" text-anchor="middle" class="sans box-s">{escape(n_b1_s)}</text>

    <rect x="376" y="532" width="308" height="56" rx="8" fill="#FFFFFF" stroke="#FCD34D" stroke-width="1.2"/>
    <text x="530" y="555" text-anchor="middle" class="sans box-t">{escape(n_b2_t)}</text>
    <text x="530" y="574" text-anchor="middle" class="sans box-s">{escape(n_b2_s)}</text>

    <rect x="702" y="532" width="310" height="56" rx="8" fill="#FFFFFF" stroke="#FCD34D" stroke-width="1.2"/>
    <text x="857" y="555" text-anchor="middle" class="sans box-t">{escape(n_b3_t)}</text>
    <text x="857" y="574" text-anchor="middle" class="sans box-s">{escape(n_b3_s)}</text>
  </g>

  <line x1="1078" y1="115" x2="1078" y2="565" stroke="#2563EB" stroke-width="2.8" stroke-dasharray="6 3" marker-end="url(#arrDown)"/>
  <text x="1096" y="210" class="sans arrow-lbl" fill="#1D4ED8">{escape(dn_lbl[0])}</text>
  <text x="1096" y="226" class="sans arrow-lbl" fill="#1D4ED8">{escape(dn_lbl[1])}</text>

  <line x1="1056" y1="565" x2="1056" y2="115" stroke="#0F766E" stroke-width="2.8" marker-end="url(#arrUp)"/>
  <text x="1096" y="425" class="sans arrow-lbl" fill="#0F766E">{escape(up_lbl[0])}</text>
  <text x="1096" y="441" class="sans arrow-lbl" fill="#0F766E">{escape(up_lbl[1])}</text>

  <text x="640" y="630" text-anchor="middle" class="sans" font-size="10.4" fill="#64748B">{escape(foot)}</text>
</svg>
"""
    return write_figure_svg("fig6-gavllm-moe", lang, svg)


def fig7_ontology_evolution(lang):
    tr = lang == "tr"
    if tr:
        aria_title = "Şekil 7. Anlam Merdiveni ve Ontolojinin Dört Dönemlik Tarihsel Evrimi"
        aria_desc = "Ontolojinin taksonomi, veri modeli, semantik model ve bilgi grafları karşısındaki kapsamını gösteren anlam merdiveni ile dört dönemlik tarihsel gelişim."
        kicker = "ONTOLOJİK TEMELLER · BÖLÜM 5.1–5.2"
        title = "Anlam Merdiveni (Ontoloji Kapsamı) ve Dört Dönemlik Tarihsel Evrim"
        top_hdr = "A. ANLAM MERDİVENİ VE KAVRAMSAL KAPSAM (VERİDEN OTOMATİK MUHAKEMEYE)"
        bot_hdr = "B. ONTOLOJİNİN DÖRT DÖNEMLİK GELİŞİM TARİHİ"
        rungs = [
            ("1. FOLKSONOMİ", "Serbest Etiketler", ["• Gayriresmî etiket yığını", "• Yapı ve tutarlılık yok", "• Sözlük denetimi zayıf"], "#F8FAFC", "#CBD5E1", "#475569", False),
            ("2. TAKSONOMİ", "Sınıf İskeleti (is-a)", ["• Kalıtım hiyerarşisi", "• Bireyleri kutulara ayırır", "• İlişki bağları kısıtlı"], "#EFF6FF", "#93C5FD", "#1D4ED8", False),
            ("3. VERİ / SEMANTİK", "Depolama & Yıldız Şema", ["• Uygulama/BI odaklı", "• Kapalı Dünya (CWA)", "• Eksik kayıt = yanlış"], "#FFFBEB", "#F59E0B", "#B45309", False),
            ("4. ONTOLOJİ (TBox)", "Odak Alan · Biçimsel Kural", ["• Kavramlar + tipli ilişkiler", "• Mantıksal aksiyomlar", "• Açık Dünya (OWA) ilkesi"], "#1E3A8A", "#1E40AF", "#FFFFFF", True),
            ("5. BİLGİ GRAFI (ABox)", "Gözlenen Veri & Çıkarım", ["• TBox üzerine örnek veri", "• Köken damgalı bağlar", "• Otomatik mantıksal çıkarım"], "#F0FDFA", "#0F766E", "#0F766E", False),
        ]
        eras = [
            ("DÖNEM 1 · ANTİK ÇAĞ–1730", "Felsefi Kökenler", "Aristoteles varlık kategorileri; 1600'lerde terim türetimi; Christian Wolff (1730) sistemleştirmesi."),
            ("DÖNEM 2 · 20. YY SONU / 1993", "YZ Uzman Sistemleri", "Uyumsuz tıp/mühendislik bilgi tabanlarını paylaşma ihtiyacı; Gruber (1993): açık belirtim tanımı."),
            ("DÖNEM 3 · 1989–2012", "Semantik Web & KG", "Berners-Lee (1989/2001) RDF, RDFS, OWL ve SHACL; Wikidata; Google Bilgi Grafı (2012)."),
            ("DÖNEM 4 · GÜNÜMÜZ", "Nöro-Sembolik Etmenler", "LLM ve VLM halüsinasyonlarını Veri-Mantık-Eylem ekseninde sınırlayan deterministik katman."),
        ]
        foot = "Kaynak: Yazarın sentez çerçevesi (Bölüm 5.1–5.2); folksonomi-ontoloji anlam merdiveni ve dört dönemlik ontoloji tarihçesi."
    else:
        aria_title = "Figure 7. Semantic Ladder of Meaning and Four-Era Historical Evolution of Ontology"
        aria_desc = "Semantic ladder scoping ontology relative to folksonomy, taxonomy, data/semantic models, and knowledge graphs, paired with four historical eras."
        kicker = "ONTOLOGICAL FOUNDATIONS · SECTION 5.1–5.2"
        title = "The Semantic Ladder of Meaning (Scoped to Ontology) and Four-Era Historical Evolution"
        top_hdr = "A. SEMANTIC LADDER OF MEANING (FROM RAW TAGS TO AUTOMATED REASONING)"
        bot_hdr = "B. FOUR-ERA HISTORICAL DEVELOPMENT OF ONTOLOGY"
        rungs = [
            ("1. FOLKSONOMY", "Free-Text Tags", ["• Informal tag soup", "• No hierarchy or logic", "• High ambiguity"], "#F8FAFC", "#CBD5E1", "#475569", False),
            ("2. TAXONOMY", "Class Skeleton (is-a)", ["• Nested inheritance", "• Classifies individuals", "• No rich relations"], "#EFF6FF", "#93C5FD", "#1D4ED8", False),
            ("3. DATA / SEMANTIC", "Storage & BI Star Schema", ["• App or reporting bound", "• Closed-World (CWA)", "• Unlisted = false"], "#FFFBEB", "#F59E0B", "#B45309", False),
            ("4. ONTOLOGY (TBox)", "Scope · Formal Rules", ["• Concepts + typed links", "• Axioms & constraints", "• Open-World (OWA)"], "#1E3A8A", "#1E40AF", "#FFFFFF", True),
            ("5. KNOWLEDGE GRAPH", "Instantiated ABox Data", ["• Observed entities & links", "• Stamped provenance", "• Automated inference"], "#F0FDFA", "#0F766E", "#0F766E", False),
        ]
        eras = [
            ("ERA 1 · ANTIQUITY–1730", "Philosophical Roots", "Aristotle's categories of being; 1600s term coinage; Christian Wolff's 1730 formalization."),
            ("ERA 2 · LATE 20TH C. / 1993", "AI Expert Systems", "Sharing incompatible domain knowledge; Thomas Gruber (1993): explicit specification."),
            ("ERA 3 · 1989–2012", "Semantic Web & KGs", "Berners-Lee (1989/2001) RDF, RDFS, OWL, SHACL; Wikidata; Google Knowledge Graph (2012)."),
            ("ERA 4 · PRESENT", "Neuro-Symbolic Agents", "Non-negotiable semantic layer uniting Data, Logic, and Actions to bound LLMs and VLMs."),
        ]
        foot = "Source: Author's synthesis (Sections 5.1–5.2) situating formal ontology scope and four historical eras."

    rungs_svg = []
    card_w, gap = 216, 26
    x_start = 48
    for i, (tag, sub, bullets, bg, bd, hdr_c, focus) in enumerate(rungs):
        cx = x_start + i * (card_w + gap)
        cy = 186 - i * 16
        ch = 162 + i * 16
        sw = "2.2" if focus else "1.4"
        rungs_svg.append(f'<g filter="url(#cardShadow)">')
        rungs_svg.append(f'<rect x="{cx}" y="{cy}" width="{card_w}" height="{ch}" rx="10" fill="{bg}" stroke="{bd}" stroke-width="{sw}"/>')
        if focus:
            rungs_svg.append(f'<rect x="{cx}" y="{cy}" width="{card_w}" height="6" rx="3" fill="#60A5FA"/>')
        rungs_svg.append(f'<text x="{cx + 14}" y="{cy + 26}" class="mono" font-size="10.5" font-weight="700" fill="{hdr_c}">{escape(tag)}</text>')
        sub_c = "#E2E8F0" if focus else "#0F172A"
        bul_c = "#F1F5F9" if focus else "#334155"
        rungs_svg.append(f'<text x="{cx + 14}" y="{cy + 47}" class="sans" font-size="12.2" font-weight="700" fill="{sub_c}">{escape(sub)}</text>')
        rungs_svg.append(f'<line x1="{cx + 14}" y1="{cy + 58}" x2="{cx + card_w - 14}" y2="{cy + 58}" stroke="{bd}" stroke-opacity="0.45" stroke-width="1"/>')
        for bi, b in enumerate(bullets):
            rungs_svg.append(f'<text x="{cx + 14}" y="{cy + 80 + bi * 22}" class="sans" font-size="11.2" fill="{bul_c}">{escape(b)}</text>')
        rungs_svg.append('</g>')
        if i < len(rungs) - 1:
            ax1 = cx + card_w + 3
            ax2 = cx + card_w + gap - 4
            ay = cy + 68
            rungs_svg.append(f'<line x1="{ax1}" y1="{ay}" x2="{ax2}" y2="{ay - 8}" stroke="#64748B" stroke-width="2.0" marker-end="url(#arrSlate)"/>')

    eras_svg = []
    ew, egap = 278, 22
    ex0 = 48
    eras_svg.append(f'<line x1="120" y1="438" x2="1160" y2="438" stroke="#CBD5E1" stroke-width="3"/>')
    era_colors = ("#64748B", "#2563EB", "#0F766E", "#1E3A8A")
    for i, (etag, etitle, edesc) in enumerate(eras):
        ex = ex0 + i * (ew + egap)
        ec = era_colors[i]
        eras_svg.append(f'<circle cx="{ex + ew / 2:.1f}" cy="438" r="8" fill="{ec}" stroke="#FFFFFF" stroke-width="2.5"/>')
        eras_svg.append(f'<g filter="url(#cardShadow)">')
        eras_svg.append(f'<rect x="{ex}" y="460" width="{ew}" height="152" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.3"/>')
        eras_svg.append(f'<rect x="{ex}" y="460" width="{ew}" height="5" rx="2.5" fill="{ec}"/>')
        eras_svg.append(f'<text x="{ex + 14}" y="484" class="mono" font-size="10.2" font-weight="700" fill="{ec}">{escape(etag)}</text>')
        eras_svg.append(f'<text x="{ex + 14}" y="506" class="sans" font-size="14" font-weight="700" fill="#0F172A">{escape(etitle)}</text>')
        for li, ln in enumerate(wrap_lines(edesc, 34)):
            eras_svg.append(f'<text x="{ex + 14}" y="{530 + li * 19}" class="sans" font-size="11.2" fill="#475569">{escape(ln)}</text>')
        eras_svg.append('</g>')

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 680" width="2560" height="1360" shape-rendering="geometricPrecision" text-rendering="geometricPrecision" role="img" aria-labelledby="t7 d7">
  <title id="t7">{escape(aria_title)}</title>
  <desc id="d7">{escape(aria_desc)}</desc>
  <defs>
    <style>
      .sans {{ font-family: "DejaVu Sans", "Liberation Sans", "Inter", Arial, sans-serif; }}
      .mono {{ font-family: "DejaVu Sans Mono", "Liberation Mono", Consolas, monospace; }}
      .kicker {{ font-size: 11px; font-weight: 700; letter-spacing: 1.6px; fill: #64748B; }}
      .fig-title {{ font-size: 19px; font-weight: 700; fill: #0F172A; }}
    </style>
    <filter id="cardShadow" x="-4%" y="-6%" width="108%" height="116%">
      <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#0F172A" flood-opacity="0.07"/>
    </filter>
    <marker id="arrSlate" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#64748B"/>
    </marker>
  </defs>

  <rect width="1280" height="680" rx="12" fill="#FFFFFF"/>
  <rect x="1" y="1" width="1278" height="678" rx="11" fill="none" stroke="#E2E8F0" stroke-width="1.5"/>

  <text x="36" y="34" class="sans kicker">{escape(kicker)}</text>
  <text x="36" y="58" class="sans fig-title">{escape(title)}</text>
  <line x1="28" y1="72" x2="1252" y2="72" stroke="#E2E8F0" stroke-width="1"/>

  <text x="48" y="100" class="mono" font-size="11" font-weight="700" fill="#1E3A5F">{escape(top_hdr)}</text>
  {"".join(rungs_svg)}

  <line x1="48" y1="388" x2="1232" y2="388" stroke="#E2E8F0" stroke-width="1"/>
  <text x="48" y="414" class="mono" font-size="11" font-weight="700" fill="#1E3A5F">{escape(bot_hdr)}</text>
  {"".join(eras_svg)}

  <text x="640" y="656" text-anchor="middle" class="sans" font-size="10.4" fill="#64748B">{escape(foot)}</text>
</svg>
"""
    return write_figure_svg("fig7-ontology-evolution", lang, svg)


def fig8_gavlm_ontology_pipeline(lang):
    tr = lang == "tr"
    if tr:
        aria_title = "Şekil 8. Konumsal Farkındalıklı Görsel Modeller için Nöro-Sembolik Ontolojik Temellendirme Hattı"
        aria_desc = "Ham bilgisayarlı görü ve VLM tespitlerini alan TBox'ı, deterministik jeodezik çekirdek, 1. Katman füzyonu ve GAVLLM-Sentinel çıkarımı üzerinden geçiren beş aşamalı hat."
        kicker = "NÖRO-SEMBOLİK GÖRSEL HAT · BÖLÜM 5.4"
        title = "Konumsal Farkındalıklı Görsel Modeller İçin Nöro-Sembolik Ontolojik Temellendirme Hattı"
        edge_lbls = [("Uç", "Sözleş."), ("Datum", "Kilidi"), ("Çıkarım", "Kapısı")]
        stages = [
            ("AŞAMA 1 · HAM ALGI", "Görsel & Çoklu-İST Girişi",
             ["• EO / SAR / FMV / OSINT", "• Sınırlayıcı kutu + güven", "• Konumsal kör aday ABox", "• Zaman & sensör damgası"],
             "#FFFBEB", "#D97706", "#B45309", "#0F172A", "#475569"),
            ("AŞAMA 2 · ALAN TBox'I", "Standart Şema & Kısıtlar",
             ["• UN-GGIM / OGC / ISO taban", "• D1–D3/D7 sınıf uzantısı", "• OWL aksiyomu & SHACL", "• Açık Dünya (OWA) kuralı"],
             "#EFF6FF", "#2563EB", "#1D4ED8", "#0F172A", "#475569"),
            ("AŞAMA 3 · D1 FÜZYONU", "Altlık & Jeodezik Çekirdek",
             ["• D1 arazi/yükseklik birleşimi", "• Köprü yükü & yol genişliği", "• Deterministik projeksiyon", "• Kalıcı-geçici bağlam bağı"],
             "#F0FDFA", "#0F766E", "#0F766E", "#0F172A", "#475569"),
            ("AŞAMA 4–5 · KARAR", "Çıkarım, Sentinel & D3 Kapısı",
             ["• Durum terfisi (Relocatable)", "• GAVLLM-Sentinel aldatma filtresi", "• Sahte karo / maket karantinası", "• İnsana hesap verebilir COA"],
             "#0F172A", "#E11D48", "#FDA4AF", "#FFFFFF", "#CBD5E1"),
        ]
        bad_h = "TEMELLENDİRİLMEMİŞ VLM / KAPALI DÜNYA (CWA)"
        bad_p = "Piksel halüsinasyonu ve datum kayması · Tabloda olmayan tehdit = yok sayılır · Arazi fiziği ve köprü sınırı denetlenmez"
        good_h = "ONTOLOJİ TEMELLİ GAVLLM / AÇIK DÜNYA (OWA)"
        good_p = "Model önerir, ontoloji ve jeodezik çekirdek eler · Gözlenmeyen tehdit = bilinmeyen · Tam köken izi ve D3 hukuk denetimi"
        foot = "Kaynak: Yazarın GAVLLM-cloud / SLM-edge / NLM-edge paradigması için nöro-sembolik ontolojik temellendirme hattı (Bölüm 5.4)."
    else:
        aria_title = "Figure 8. Neuro-Symbolic Ontological Grounding Pipeline for Geospatial-Aware Vision Models"
        aria_desc = "Five-stage pipeline linking raw vision detections to domain TBox rules, Tier 1 Foundation Data fusion, deterministic geodetic kernel checks, and GAVLLM-Sentinel inference."
        kicker = "NEURO-SYMBOLIC VISION PIPELINE · SECTION 5.4"
        title = "Neuro-Symbolic Ontological Grounding Pipeline for Geospatial-Aware Vision Models"
        edge_lbls = [("Edge", "Contract"), ("Datum", "Lock"), ("Action", "Gate")]
        stages = [
            ("STAGE 1 · RAW INGRESS", "Vision & Multi-INT Feed",
             ["• EO / SAR / FMV / OSINT", "• Bounding boxes + score", "• Candidate ABox instance", "• Sensor & time stamped"],
             "#FFFBEB", "#D97706", "#B45309", "#0F172A", "#475569"),
            ("STAGE 2 · DOMAIN TBox", "Standards & Constraints",
             ["• UN-GGIM / OGC / ISO base", "• D1–D3/D7 class extensions", "• OWL axioms & SHACL rules", "• Open-World (OWA) logic"],
             "#EFF6FF", "#2563EB", "#1D4ED8", "#0F172A", "#475569"),
            ("STAGE 3 · D1 FUSION", "Foundation & Kernel Lock",
             ["• Join onto D1 terrain/DSM", "• Bridge load & road width", "• Deterministic kernel math", "• Cross-tier terrain physics"],
             "#F0FDFA", "#0F766E", "#0F766E", "#0F172A", "#475569"),
            ("STAGE 4–5 · GATE", "Inference, Sentinel & D3",
             ["• Promotes RelocatableAsset", "• GAVLLM-Sentinel screening", "• Decoy / deepfake quarantine", "• Auditable D3 human COAs"],
             "#0F172A", "#E11D48", "#FDA4AF", "#FFFFFF", "#CBD5E1"),
        ]
        bad_h = "UNGROUNDED VLM / CLOSED-WORLD SCHEMA (CWA)"
        bad_p = "Coordinate hallucination & datum drift · Unlisted asset treated as absent · No terrain physics or bridge-load enforcement"
        good_h = "ONTOLOGY-GROUNDED GAVLLM / OPEN-WORLD (OWA)"
        good_p = "Model proposes, ontology & kernel dispose · Unobserved threat stays unknown · Full provenance & D3 command oversight"
        foot = "Source: Author's five-stage neuro-symbolic ontological grounding workflow for GAVLLM-cloud / SLM-edge / NLM-edge (Section 5.4)."

    stages_svg = []
    sw, sgap = 250, 64
    sx0 = 44
    for i, (tag, stitle, bullets, bg, bd, tag_c, title_c, bul_c) in enumerate(stages):
        sx = sx0 + i * (sw + sgap)
        stages_svg.append(f'<g filter="url(#cardShadow)">')
        stages_svg.append(f'<rect x="{sx}" y="106" width="{sw}" height="318" rx="11" fill="{bg}" stroke="{bd}" stroke-width="1.8"/>')
        stages_svg.append(f'<rect x="{sx}" y="106" width="{sw}" height="6" rx="3" fill="{bd}"/>')
        stages_svg.append(f'<text x="{sx + 15}" y="136" class="mono" font-size="10.2" font-weight="700" fill="{tag_c}">{escape(tag)}</text>')
        stages_svg.append(f'<text x="{sx + 15}" y="162" class="sans" font-size="13.6" font-weight="700" fill="{title_c}">{escape(stitle)}</text>')
        stages_svg.append(f'<line x1="{sx + 15}" y1="178" x2="{sx + sw - 15}" y2="178" stroke="{bd}" stroke-opacity="0.4" stroke-width="1"/>')
        for bi, b in enumerate(bullets):
            by = 212 + bi * 46
            pill_bg = "#1E293B" if bg == "#0F172A" else "#FFFFFF"
            stages_svg.append(f'<rect x="{sx + 12}" y="{by - 20}" width="{sw - 24}" height="34" rx="7" fill="{pill_bg}" stroke="{bd}" stroke-opacity="0.35" stroke-width="1"/>')
            stages_svg.append(f'<text x="{sx + 21}" y="{by + 1}" class="sans" font-size="10.8" font-weight="600" fill="{bul_c}">{escape(b)}</text>')
        stages_svg.append('</g>')
        if i < len(stages) - 1:
            ax1 = sx + sw + 5
            ax2 = sx + sw + sgap - 7
            mid_x = sx + sw + sgap / 2
            l1, l2 = edge_lbls[i]
            stages_svg.append(f'<rect x="{sx + sw + 4}" y="206" width="{sgap - 8}" height="32" rx="6" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1"/>')
            stages_svg.append(f'<text x="{mid_x:.1f}" y="219" text-anchor="middle" class="sans" font-size="9.0" font-weight="700" fill="#1D4ED8">{escape(l1)}</text>')
            stages_svg.append(f'<text x="{mid_x:.1f}" y="231" text-anchor="middle" class="sans" font-size="9.0" font-weight="700" fill="#1D4ED8">{escape(l2)}</text>')
            stages_svg.append(f'<line x1="{ax1}" y1="264" x2="{ax2}" y2="264" stroke="#2563EB" stroke-width="2.4" marker-end="url(#arrBlue)"/>')

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 660" width="2560" height="1320" shape-rendering="geometricPrecision" text-rendering="geometricPrecision" role="img" aria-labelledby="t8 d8">
  <title id="t8">{escape(aria_title)}</title>
  <desc id="d8">{escape(aria_desc)}</desc>
  <defs>
    <style>
      .sans {{ font-family: "DejaVu Sans", "Liberation Sans", "Inter", Arial, sans-serif; }}
      .mono {{ font-family: "DejaVu Sans Mono", "Liberation Mono", Consolas, monospace; }}
      .kicker {{ font-size: 11px; font-weight: 700; letter-spacing: 1.6px; fill: #64748B; }}
      .fig-title {{ font-size: 19px; font-weight: 700; fill: #0F172A; }}
    </style>
    <filter id="cardShadow" x="-4%" y="-6%" width="108%" height="116%">
      <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#0F172A" flood-opacity="0.07"/>
    </filter>
    <marker id="arrBlue" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#2563EB"/>
    </marker>
  </defs>

  <rect width="1280" height="660" rx="12" fill="#FFFFFF"/>
  <rect x="1" y="1" width="1278" height="658" rx="11" fill="none" stroke="#E2E8F0" stroke-width="1.5"/>

  <text x="36" y="34" class="sans kicker">{escape(kicker)}</text>
  <text x="36" y="58" class="sans fig-title">{escape(title)}</text>
  <line x1="28" y1="72" x2="1252" y2="72" stroke="#E2E8F0" stroke-width="1"/>

  {"".join(stages_svg)}

  <g filter="url(#cardShadow)">
    <rect x="42" y="460" width="584" height="132" rx="10" fill="#FFF1F2" stroke="#E11D48" stroke-width="1.5"/>
    <text x="62" y="490" class="mono" font-size="11.2" font-weight="700" fill="#9F1239">{escape(bad_h)}</text>
    <line x1="62" y1="502" x2="606" y2="502" stroke="#FECDD3" stroke-width="1"/>
    {tspan_block(wrap_lines(bad_p, 64), 62, 528, 22, "sans", 'font-size="12.0" fill="#475569"')}

    <rect x="654" y="460" width="584" height="132" rx="10" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.5"/>
    <text x="674" y="490" class="mono" font-size="11.2" font-weight="700" fill="#0F766E">{escape(good_h)}</text>
    <line x1="674" y1="502" x2="1218" y2="502" stroke="#99F6E4" stroke-width="1"/>
    {tspan_block(wrap_lines(good_p, 64), 674, 528, 22, "sans", 'font-size="12.0" fill="#0F172A"')}
  </g>

  <text x="640" y="634" text-anchor="middle" class="sans" font-size="10.4" fill="#64748B">{escape(foot)}</text>
</svg>
"""
    return write_figure_svg("fig8-gavlm-ontology-pipeline", lang, svg)


def fig9_counter_geoint_planes(lang):
    tr = lang == "tr"
    if tr:
        aria_title = "Şekil 9. Karşı Coğrafi İstihbarat (D7) Tehdit Düzlemleri ve GAVLLM-Sentinel Savunma Mimarisi"
        aria_desc = "Fiziksel maketler, dijital veri kirliliği, coğrafi jamming ve OSINT bot zehirlemesi tehdit düzlemlerini ve GAVLLM-Sentinel karşı tedbir hattını gösterir."
        kicker = "KARŞI COĞRAFİ İSTİHBARAT · BÖLÜM 4.7"
        title = "Karşı Coğrafi İstihbarat (D7): Dört Tehdit Düzlemi ve GAVLLM-Sentinel Savunması"
        planes = [
            ("DÜZLEM 1 · FİZİKSEL", "Topoğrafik Maket & Balon", "Gerçek arazi üzerine yerleştirilen şişme/ısıtmalı tesis veya köşe yansıtıcılar.", "Hedef: D1 · D2 · D3", "#FFFBEB", "#D97706", "#B45309"),
            ("DÜZLEM 2 · DİJİTAL", "Harita & Veri Kirliliği", "Sahte uydu karoları (deepfake geography), kaydırılmış yükseklik veya vektör verisi.", "Hedef: D1 · D5 · D6", "#EFF6FF", "#2563EB", "#1D4ED8"),
            ("DÜZLEM 3 · SİNYAL", "Coğrafi Jamming & PNT", "Bölgesel GNSS karıştırma, sahte efemeris, SAR gürültüsü ve EO/IR perdeleme.", "Hedef: D2 · D5", "#FFF1F2", "#E11D48", "#9F1239"),
            ("DÜZLEM 4 · OSINT", "Sosyal Medya Bot Zehirleme", "Otomatik botları ve LLM tarayıcılarını yanıltan sahte konumlu trol paylaşımları.", "Hedef: D2 · D5 · D6", "#F5F3FF", "#7C3AED", "#5B21B6"),
        ]
        bus_hdr = "GAVLLM-SENTINEL ÇOKLU KİPLİ DOĞRULAMA VE MEŞRU KARŞI TEDBİR HATTI"
        counters = [
            ("Çoklu Kipli Kütle & Tarih", "SAR RCS + ısıl atalet + tarihsel D1 inşa geçmişi doğrulaması"),
            ("Köken & OGC Zinciri", "Difüzyon/radyometrik denetim + kriptografik OGC saklama kilidi"),
            ("PNT İzolasyonu & Uç Devri", "Çoklu bant çapraz kontrol + çevrimdışı Geo-SLM-edge devri"),
            ("Fizik & İST Karantinası", "D1 arazi/ufuk geometrisi çaprazlaması + çoklu-İST karantinası"),
        ]
        law_strip = "YASAL SINIR: Uluslararası İnsancıl Hukuk (LOAC/IHL) Hainlik Yasağı · Sivil/Vurulmayacak Varlık Koruması · İnsan Komuta Sorumluluğu"
        foot = "Kaynak: Yazarın Karşı Coğrafi İstihbarat (D7) ve Gözcü Uzmanı (GAVLLM-Sentinel) mimarisi (Bölüm 4.7 ve Tablo 2)."
    else:
        aria_title = "Figure 9. Counter-Geospatial Intelligence (D7) Threat Planes and GAVLLM-Sentinel Defense"
        aria_desc = "Four adversarial threat planes (physical decoys, digital data pollution, geospatial jamming/PNT, OSINT bot poisoning) countered by GAVLLM-Sentinel under LOAC/IHL rules."
        kicker = "COUNTER-GEOSPATIAL INTELLIGENCE · SECTION 4.7"
        title = "Counter-Geospatial Intelligence (D7): Four Threat Planes and GAVLLM-Sentinel Defense"
        planes = [
            ("PLANE 1 · PHYSICAL", "Topographic Decoys", "Inflatable, heated, or radar-reflective mock facilities staged onto real physical terrain.", "Targets: D1 · D2 · D3", "#FFFBEB", "#D97706", "#B45309"),
            ("PLANE 2 · DIGITAL", "Cartographic Data Pollution", "Synthetic satellite tiles (deepfake geography), offset DEM grids, or corrupted vectors.", "Targets: D1 · D5 · D6", "#EFF6FF", "#2563EB", "#1D4ED8"),
            ("PLANE 3 · SIGNAL", "Geospatial Jamming & PNT", "Regional GNSS jamming, ephemeris spoofing, SAR clutter, and EO/IR obscuration.", "Targets: D2 · D5", "#FFF1F2", "#E11D48", "#9F1239"),
            ("PLANE 4 · OSINT", "Bot-Poisoning Feeds", "Coordinated synthetic imagery and fake geotags baiting automated OSINT scrapers.", "Targets: D2 · D5 · D6", "#F5F3FF", "#7C3AED", "#5B21B6"),
        ]
        bus_hdr = "GAVLLM-SENTINEL CROSS-MODAL VERIFICATION & LAWFUL COUNTER-GEOINT BUS"
        counters = [
            ("Mass & D1 History Check", "SAR RCS + thermal inertia + longitudinal D1 construction baseline"),
            ("Provenance & OGC Chain", "Radiometric/diffusion audit + cryptographic OGC custody lock"),
            ("PNT Isolation & Edge Mode", "Cross-band ephemeris check + offline Geo-SLM-edge fallback"),
            ("Terrain Physics Quarantine", "D1 horizon/relief consistency + multi-INT bot quarantine"),
        ]
        law_strip = "LEGAL BOUNDARY: LOAC / IHL Non-Perfidy Rule  •  Civilian & No-Strike Entity Protection  •  Human Command Accountability"
        foot = "Source: Author's Counter-Geospatial Intelligence (D7) and Sentinel Expert (GAVLLM-Sentinel) framework (Section 4.7 and Table 2)."

    p_svg = []
    c_svg = []
    pw, pgap = 282, 22
    px0 = 43
    for i, ((ptag, ptitle, pdesc, ptgt, bg, bd, tc), (chdr, cdesc)) in enumerate(zip(planes, counters)):
        px = px0 + i * (pw + pgap)
        p_svg.append(f'<g filter="url(#cardShadow)">')
        p_svg.append(f'<rect x="{px}" y="98" width="{pw}" height="214" rx="10" fill="{bg}" stroke="{bd}" stroke-width="1.6"/>')
        p_svg.append(f'<rect x="{px}" y="98" width="{pw}" height="6" rx="3" fill="{bd}"/>')
        p_svg.append(f'<text x="{px + 16}" y="126" class="mono" font-size="10.5" font-weight="700" fill="{tc}">{escape(ptag)}</text>')
        p_svg.append(f'<text x="{px + 16}" y="150" class="sans" font-size="14.5" font-weight="700" fill="#0F172A">{escape(ptitle)}</text>')
        p_svg.append(f'<line x1="{px + 16}" y1="164" x2="{px + pw - 16}" y2="164" stroke="{bd}" stroke-opacity="0.35" stroke-width="1"/>')
        for li, ln in enumerate(wrap_lines(pdesc, 34)):
            p_svg.append(f'<text x="{px + 16}" y="{188 + li * 20}" class="sans" font-size="11.4" fill="#334155">{escape(ln)}</text>')
        p_svg.append(f'<rect x="{px + 16}" y="270" width="{pw - 32}" height="28" rx="6" fill="#FFFFFF" stroke="{bd}" stroke-width="1"/>')
        p_svg.append(f'<text x="{px + pw / 2:.1f}" y="288" text-anchor="middle" class="mono" font-size="10.2" font-weight="700" fill="{tc}">{escape(ptgt)}</text>')
        p_svg.append('</g>')
        ax = px + pw / 2
        p_svg.append(f'<line x1="{ax:.1f}" y1="316" x2="{ax:.1f}" y2="358" stroke="{bd}" stroke-width="2.4" marker-end="url(#arrRose)"/>')

        c_svg.append(f'<rect x="{px + 6}" y="404" width="{pw - 12}" height="104" rx="8" fill="#1E293B" stroke="{bd}" stroke-width="1.3"/>')
        c_svg.append(f'<text x="{px + pw / 2:.1f}" y="428" text-anchor="middle" class="sans" font-size="12.2" font-weight="700" fill="#FFFFFF">{escape(chdr)}</text>')
        for li, ln in enumerate(wrap_lines(cdesc, 31)):
            c_svg.append(f'<text x="{px + pw / 2:.1f}" y="{452 + li * 18}" text-anchor="middle" class="sans" font-size="10.6" fill="#CBD5E1">{escape(ln)}</text>')

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 620" width="2560" height="1240" shape-rendering="geometricPrecision" text-rendering="geometricPrecision" role="img" aria-labelledby="t9 d9">
  <title id="t9">{escape(aria_title)}</title>
  <desc id="d9">{escape(aria_desc)}</desc>
  <defs>
    <style>
      .sans {{ font-family: "DejaVu Sans", "Liberation Sans", "Inter", Arial, sans-serif; }}
      .mono {{ font-family: "DejaVu Sans Mono", "Liberation Mono", Consolas, monospace; }}
      .kicker {{ font-size: 11px; font-weight: 700; letter-spacing: 1.6px; fill: #64748B; }}
      .fig-title {{ font-size: 19px; font-weight: 700; fill: #0F172A; }}
    </style>
    <filter id="cardShadow" x="-4%" y="-6%" width="108%" height="116%">
      <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#0F172A" flood-opacity="0.07"/>
    </filter>
    <marker id="arrRose" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#E11D48"/>
    </marker>
  </defs>

  <rect width="1280" height="620" rx="12" fill="#FFFFFF"/>
  <rect x="1" y="1" width="1278" height="618" rx="11" fill="none" stroke="#E2E8F0" stroke-width="1.5"/>

  <text x="36" y="34" class="sans kicker">{escape(kicker)}</text>
  <text x="36" y="58" class="sans fig-title">{escape(title)}</text>
  <line x1="28" y1="72" x2="1252" y2="72" stroke="#E2E8F0" stroke-width="1"/>

  {"".join(p_svg)}

  <g filter="url(#cardShadow)">
    <rect x="34" y="362" width="1212" height="206" rx="12" fill="#0F172A" stroke="#E11D48" stroke-width="1.8"/>
    <text x="640" y="388" text-anchor="middle" class="mono" font-size="11.8" font-weight="700" letter-spacing="1.0" fill="#FDA4AF">{escape(bus_hdr)}</text>
    {"".join(c_svg)}
    <rect x="49" y="522" width="1182" height="32" rx="7" fill="#134E4A" stroke="#14B8A6" stroke-width="1.2"/>
    <text x="640" y="542" text-anchor="middle" class="mono" font-size="10.8" font-weight="700" fill="#CCFBF1">{escape(law_strip)}</text>
  </g>

  <text x="640" y="596" text-anchor="middle" class="sans" font-size="10.4" fill="#64748B">{escape(foot)}</text>
</svg>
"""
    return write_figure_svg("fig9-counter-geoint-planes", lang, svg)


def export_highres_pngs(svg_dims):
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    if not chrome:
        print("Warning: headless Chrome not found; skipping PNG export.")
        return []
    PNG_OUT.mkdir(parents=True, exist_ok=True)
    exported = []
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        for svg_path, vw, vh in svg_dims:
            png_path = PNG_OUT / (svg_path.stem + ".png")
            html_path = tmp / f"{svg_path.stem}.html"
            html_path.write_text(
                f"<!doctype html><html><body style='margin:0;padding:0;overflow:hidden;background:#fff;'>"
                f"<img src='{svg_path.resolve().as_uri()}' style='display:block;width:{vw}px;height:{vh}px;'/>"
                f"</body></html>",
                "utf-8",
            )
            subprocess.run(
                [
                    chrome,
                    "--headless=new",
                    "--disable-gpu",
                    "--no-sandbox",
                    "--force-device-scale-factor=2",
                    f"--window-size={vw},{vh}",
                    f"--screenshot={png_path}",
                    html_path.as_uri(),
                ],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            exported.append(png_path)
    return exported


def main():
    builders = [
        (fig1_pyramid, 1200, 725),
        (fig2_chess, 1120, 610),
        (fig3_spectrum, 1120, 555),
        (fig4_coverage_matrix, 1280, 754),
        (fig5_hypotheses, 1280, 710),
        (fig6_gavllm_moe, 1280, 650),
        (fig7_ontology_evolution, 1280, 680),
        (fig8_gavlm_ontology_pipeline, 1280, 660),
        (fig9_counter_geoint_planes, 1280, 620),
    ]
    svg_dims = []
    for lang in ("en", "tr"):
        for fn, vw, vh in builders:
            svg_path = fn(lang)
            svg_dims.append((svg_path, vw, vh))
    pngs = export_highres_pngs(svg_dims)
    print(f"Generated {len(svg_dims)} pure-vector SVG figures and {len(pngs)} 2x HiDPI PNG exports:")
    for p, _, _ in svg_dims:
        print(" ", p.relative_to(ROOT).as_posix())
    for p in pngs:
        print(" ", p.relative_to(ROOT).as_posix())


if __name__ == "__main__":
    main()
