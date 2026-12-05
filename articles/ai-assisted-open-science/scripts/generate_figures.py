"""Reproducible pure-vector SVG & 2x HiDPI PNG figure generator for ai-assisted-open-science.

Run from ai-assisted-open-science/:
    /projects/hpd-articles/.venv/bin/python3 -X utf8 scripts/generate_figures.py

Outputs 16 pure-vector SVGs (8 English `-en.svg` and 8 Turkish `-tr.svg`) under docs/figures/
and 16 matching 2x HiDPI PNGs under docs/figures/png/.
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

FONT_STACK = "'Inter', 'Liberation Sans', 'DejaVu Sans', Arial, sans-serif"
MONO_STACK = "'JetBrains Mono', 'DejaVu Sans Mono', monospace"


def svg_header(vw, vh, aria_title, aria_desc):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vw} {vh}" width="{vw}" height="{vh}" role="img" aria-label="{escape(aria_title)}">
  <title>{escape(aria_title)}</title>
  <desc>{escape(aria_desc)}</desc>
  <defs>
    <style>
      .sans {{ font-family: {FONT_STACK}; fill: #0F172A; }}
      .mono {{ font-family: {MONO_STACK}; fill: #0F172A; }}
      .kicker {{ font-family: {FONT_STACK}; font-size: 11px; font-weight: 700; letter-spacing: 1.4px; fill: #1D4ED8; }}
      .title {{ font-family: {FONT_STACK}; font-size: 21px; font-weight: 700; fill: #0F172A; }}
      .subtitle {{ font-family: {FONT_STACK}; font-size: 12.5px; fill: #475569; }}
      .h2 {{ font-family: {FONT_STACK}; font-size: 14.5px; font-weight: 700; fill: #0F172A; }}
      .h3 {{ font-family: {FONT_STACK}; font-size: 12px; font-weight: 700; fill: #0F172A; }}
      .body {{ font-family: {FONT_STACK}; font-size: 11.5px; fill: #334155; }}
      .small {{ font-family: {FONT_STACK}; font-size: 10.5px; fill: #475569; }}
      .cap {{ font-family: {FONT_STACK}; font-size: 10px; fill: #64748B; }}
    </style>
    <marker id="arrowBlue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1D4ED8"/>
    </marker>
    <marker id="arrowSlate" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/>
    </marker>
    <marker id="arrowTeal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0F766E"/>
    </marker>
    <marker id="arrowRed" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#B91C1C"/>
    </marker>
  </defs>
  <rect width="{vw}" height="{vh}" fill="#FFFFFF"/>
"""


def wrap_text(text, width):
    return textwrap.wrap(text, width=width, break_long_words=False, break_on_hyphens=False) or [""]


def draw_lines(lines, x, y, lh, cls="body", extra=""):
    return "\n  ".join(
        f'<text x="{x}" y="{y + i * lh:.1f}" class="{cls}" {extra}>{escape(line)}</text>'
        for i, line in enumerate(lines)
    )


def save_svg(name, svg_content, lang="en"):
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{name}-{lang}.svg"
    path.write_text(svg_content, "utf-8")
    return path


FIG1_DATA = {
    "en": dict(
        aria_t="Figure 1. Epistemic Demarcation Plane: Methodological Discipline versus Institutional Pedigree",
        aria_d="2x2 quadrant diagram separating Methodological Discipline from Institutional Pedigree.",
        kicker="CONCEPTUAL ARCHITECTURE · SECTION 3",
        title="Figure 1. The Demarcation Plane: Methodological Discipline vs. Institutional Pedigree",
        subtitle="Author conceptual model grounded in Popper, Lakatos, Longino, Merton, and Hansson [thornton-2026; hansson-2025; reiss-sprenger-2014] | Unit: Epistemic Classification",
        center_pill="DOMAIN-INDEXED METHODOLOGICAL DISCIPLINE",
        center_w=390,
        y_axis="METHODOLOGICAL DISCIPLINE (Low  →  High)",
        x_axis="INSTITUTIONAL PEDIGREE & SHELTER (Low / Outsider  →  High / Elite Umbrella)",
        q2_pill="TARGET: SOVEREIGN SCIENCE", q2_w=185, q2_h="Sovereign Disciplined Science",
        q2=[
            "• Unaffiliated problem-solvers & field practitioners",
            "• Six-Gate verification + auxiliary & failure contracts",
            "• Simulated Dimension used adversarially (not oracle)",
            "• Credential-blind review evaluates Solution Intelligence",
            "• Historical analogues: Leeuwenhoek, Faraday, 1905 Einstein",
        ],
        q1_pill="ESTABLISHED BENCHMARK", q1_w=176, q1_h="Credentialed Rigorous Science",
        q1=[
            "• Supported by infrastructure & institutional training",
            "• Preregistration, formal proof kernels, replication",
            "• Resource privilege: 80% US faculty from 20.4% PhDs",
            "• High status boosts acceptance (>20% vs <2% in RCT)",
            "• Rigorous core, yet gatekeeping filters outsiders",
        ],
        q3_pill="PROPOSED SIX-GATE FILTER", q3_w=218, q3_h="Epistemic Noise & Speculation",
        q3=[
            "• Untested leaps without auxiliary or failure controls",
            "• Sycophantic AI validation reinforces misconceptions",
            "• Zero prior-art audit or reproducible data trail",
            "• Epistemic conscientiousness deficit (Hansson 2025)",
            "• Screened out on method, independent of social origin",
        ],
        q4_pill="CREDENTIALS & MAINSTREAM PATHOLOGY", q4_w=256, q4_h="Cartels, Replication Gaps & Slop",
        q4=[
            "• Citation cartels inflating JIFs by 17–130% (Kojaku 2021)",
            "• Replication drop: 97% orig. sig. vs 36% replicated",
            "• ~500 questionable tortured-phrase articles (Cabanac 2021)",
            "• 17.5% CS abstracts & 16.9% EMNLP reviews AI-modified",
            "• Formal venue status fails to prevent systemic slop",
        ],
        cap="Source: Author conceptual synthesis anchored in [@hansson-2025-science-pseudoscience; @thornton-2026-karl-popper; @huber-2022-nobel-novice; @wapman-2022-us-faculty-hiring; @kojaku-2021-citation-cartels-cidre; @osc-2015-reproducibility].",
    ),
    "tr": dict(
        aria_t="Şekil 1. Epistemik Sınır Çizim Düzlemi: Yöntemsel Disiplin ve Kurumsal Soyağacı",
        aria_d="Yöntemsel Disiplini Kurumsal Soyağacından ayıran 2x2 kadran diyagramı.",
        kicker="KAVRAMSAL MİMARİ · BÖLÜM 3",
        title="Şekil 1. Sınır Çizim Düzlemi: Yöntemsel Disiplin vs. Kurumsal Soyağacı",
        subtitle="Popper, Lakatos, Longino, Merton ve Hansson temelli kavramsal model [thornton-2026; hansson-2025; reiss-sprenger-2014] | Birim: Epistemik Sınıflama",
        center_pill="ALANA ENDEKSLİ YÖNTEMSEL DİSİPLİN",
        center_w=360,
        y_axis="YÖNTEMSEL DİSİPLİN (Düşük  →  Yüksek)",
        x_axis="KURUMSAL SOYAĞACI VE ŞEMSİYE (Düşük / Kurum Dışı  →  Yüksek / Seçkin Şemsiyesi)",
        q2_pill="HEDEF: EGEMEN BİLİM", q2_w=172, q2_h="Egemen Disiplinli Bilim",
        q2=[
            "• Kurum dışı sorun çözücüler ve saha uygulayıcıları",
            "• Altı Kapı doğrulaması + yardımcı ve çökme sözleşmeleri",
            "• Simüle Edilmiş Boyut çekişmeli kullanılır (kâhin değil)",
            "• Unvandan bağımsız değerlendirme Çözüm Zekâsını tartar",
            "• Tarihsel örnekler: Leeuwenhoek, Faraday, 1905 Einstein",
        ],
        q1_pill="YERLEŞİK ÖLÇÜT", q1_w=155, q1_h="Diplomalı Titiz Bilim",
        q1=[
            "• Laboratuvar altyapısı ve kurumsal eğitimle destekli",
            "• Ön kayıt, biçimsel kanıt çekirdekleri, yineleme",
            "• Kaynak ayrıcalığı: ABD kadrosunun %80i %20.4 kurumdan",
            "• Yüksek statü kabulü artırır (RCT: >%20 vs <%2)",
            "• Sağlam çekirdek, ancak kapı bekçiliği dışarıyı eler",
        ],
        q3_pill="ÖNERİLEN ALTI KAPI SÜZGECİ", q3_w=228, q3_h="Epistemik Gürültü ve Spekülasyon",
        q3=[
            "• Yardımcı/başarısızlık kontrolsüz sınanmamış sıçramalar",
            "• Dalkavuk yapay zekâ onayı yanılgıları pekiştirir",
            "• Öncül taraması ve yinelenebilir veri izi yok",
            "• Epistemik özen eksikliği (Hansson 2025)",
            "• Toplumsal kökenden bağımsız yöntemle elenir",
        ],
        q4_pill="UNVANLI VE ANA AKIM PATOLOJİSİ", q4_w=256, q4_h="Karteller, Yineleme Açığı ve Çöp",
        q4=[
            "• JIFi %17–%130 şişiren atıf kartelleri (Kojaku 2021)",
            "• Yineleme düşüşü: %97 ilk anlamlılık vs %36 yineleme",
            "• ~500 kuşkulu bozulmuş ifadeli makale (Cabanac 2021)",
            "• %17.5 CS özeti ve %16.9 EMNLP raporu YZ müdahaleli",
            "• Resmi mecra statüsü sistematik çöpü engelleyemez",
        ],
        cap="Kaynak: [@hansson-2025-science-pseudoscience; @thornton-2026-karl-popper; @huber-2022-nobel-novice; @wapman-2022-us-faculty-hiring; @kojaku-2021-citation-cartels-cidre; @osc-2015-reproducibility] temelli yazar sentezi.",
    ),
}


def fig1_demarcation_architecture(lang="en"):
    d = FIG1_DATA[lang]
    vw, vh = 1160, 700
    s = [svg_header(vw, vh, d["aria_t"], d["aria_d"])]
    s.append(f'<text x="44" y="38" class="kicker">{escape(d["kicker"])}</text>')
    s.append(f'<text x="44" y="66" class="title">{escape(d["title"])}</text>')
    s.append(f'<text x="44" y="88" class="subtitle">{escape(d["subtitle"])}</text>')

    gx, gy, gw, gh = 130, 122, 960, 466
    mx, my = gx + gw // 2, gy + gh // 2

    s.append(f'<rect x="{gx}" y="{gy}" width="{gw//2 - 8}" height="{gh//2 - 8}" rx="12" fill="#ECFDF5" stroke="#0F766E" stroke-width="2"/>')
    s.append(f'<rect x="{mx + 8}" y="{gy}" width="{gw//2 - 8}" height="{gh//2 - 8}" rx="12" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.8"/>')
    s.append(f'<rect x="{gx}" y="{my + 8}" width="{gw//2 - 8}" height="{gh//2 - 8}" rx="12" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.5"/>')
    s.append(f'<rect x="{mx + 8}" y="{my + 8}" width="{gw//2 - 8}" height="{gh//2 - 8}" rx="12" fill="#FFFBEB" stroke="#D97706" stroke-width="1.5"/>')

    cw = d["center_w"]
    s.append(f'<line x1="{gx - 24}" y1="{my}" x2="{gx + gw + 24}" y2="{my}" stroke="#0F172A" stroke-width="3" stroke-dasharray="9 5"/>')
    s.append(f'<rect x="{mx - cw//2}" y="{my - 14}" width="{cw}" height="28" rx="14" fill="#0F172A"/>')
    s.append(f'<text x="{mx}" y="{my + 4}" text-anchor="middle" font-family="{FONT_STACK}" font-size="11.5" font-weight="700" fill="#FFFFFF">{escape(d["center_pill"])}</text>')
    s.append(f'<line x1="{mx}" y1="{gy - 10}" x2="{mx}" y2="{gy + gh + 10}" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="4 4"/>')

    s.append(f'<text x="{gx - 78}" y="{gy + gh//2}" transform="rotate(-90 {gx - 78},{gy + gh//2})" text-anchor="middle" font-family="{FONT_STACK}" font-size="13" font-weight="700" fill="#0F172A">{escape(d["y_axis"])}</text>')
    s.append(f'<text x="{mx}" y="{gy + gh + 34}" text-anchor="middle" font-family="{FONT_STACK}" font-size="13" font-weight="700" fill="#475569">{escape(d["x_axis"])}</text>')

    s.append(f'<rect x="{gx + 18}" y="{gy + 16}" width="{d["q2_w"]}" height="22" rx="11" fill="#0F766E"/>')
    s.append(f'<text x="{gx + 18 + d["q2_w"]/2}" y="{gy + 31}" text-anchor="middle" font-family="{FONT_STACK}" font-size="10.5" font-weight="700" fill="#FFFFFF">{escape(d["q2_pill"])}</text>')
    s.append(f'<text x="{gx + 20}" y="{gy + 60}" class="h2">{escape(d["q2_h"])}</text>')
    s.append(draw_lines(d["q2"], gx + 20, gy + 84, 21, "body"))

    s.append(f'<rect x="{mx + 26}" y="{gy + 16}" width="{d["q1_w"]}" height="22" rx="11" fill="#1D4ED8"/>')
    s.append(f'<text x="{mx + 26 + d["q1_w"]/2}" y="{gy + 31}" text-anchor="middle" font-family="{FONT_STACK}" font-size="10.5" font-weight="700" fill="#FFFFFF">{escape(d["q1_pill"])}</text>')
    s.append(f'<text x="{mx + 28}" y="{gy + 60}" class="h2">{escape(d["q1_h"])}</text>')
    s.append(draw_lines(d["q1"], mx + 28, gy + 84, 21, "body"))

    s.append(f'<rect x="{gx + 18}" y="{my + 26}" width="{d["q3_w"]}" height="22" rx="11" fill="#B91C1C"/>')
    s.append(f'<text x="{gx + 18 + d["q3_w"]/2}" y="{my + 41}" text-anchor="middle" font-family="{FONT_STACK}" font-size="10.5" font-weight="700" fill="#FFFFFF">{escape(d["q3_pill"])}</text>')
    s.append(f'<text x="{gx + 20}" y="{my + 70}" class="h2">{escape(d["q3_h"])}</text>')
    s.append(draw_lines(d["q3"], gx + 20, my + 94, 21, "body"))

    s.append(f'<rect x="{mx + 26}" y="{my + 26}" width="{d["q4_w"]}" height="22" rx="11" fill="#B45309"/>')
    s.append(f'<text x="{mx + 26 + d["q4_w"]/2}" y="{my + 41}" text-anchor="middle" font-family="{FONT_STACK}" font-size="10.5" font-weight="700" fill="#FFFFFF">{escape(d["q4_pill"])}</text>')
    s.append(f'<text x="{mx + 28}" y="{my + 70}" class="h2">{escape(d["q4_h"])}</text>')
    s.append(draw_lines(d["q4"], mx + 28, my + 94, 21, "body"))

    cap = wrap_text(d["cap"], 158)
    s.append(draw_lines(cap, 44, vh - 34, 14, "cap"))
    s.append("</svg>")
    return save_svg("fig1-demarcation-architecture", "\n".join(s), lang)


FIG2_DATA = {
    "en": dict(
        aria_t="Figure 2. Five-Century Arc of Disruptive Instruments, Outsiders, and Epistemic Resistance",
        aria_d="Timeline from 1670s Leeuwenhoek microscopy to November 2026 Lean 4 verification.",
        kicker="HISTORICAL-COMPARATIVE SYNTHESIS · SECTION 4",
        title="Figure 2. Disruptive Instruments, Outsiders, and Verification Norms (1670s–2026)",
        subtitle="Documented episodes [lane-2015; faraday-1832; weinstein-2012; mcclintock-1950; bansal-2023; hales-2017; jumper-2021; trinh-2024; alpoge-2026; leanfro-2026] | Case Sequence",
        nodes=[
            ("1670s", "Leeuwenhoek", "High-res microscopes; <1 um microbes doubted [lane-2015]", True, "#0F766E"),
            ("1832", "Michael Faraday", "Induction in infinity of bodies; iron dispensed [faraday-1832]", False, "#0F766E"),
            ("1905", "Albert Einstein", "Bern patent clerk; 1907 habilitation returned [weinstein-2012]", True, "#1D4ED8"),
            ("1950", "B. McClintock", "Maize transposition ignored outside Drosophila orthodoxy [mcclintock-1950]", False, "#1D4ED8"),
            ("2005", "Karikó & Weissman", "mRNA rejected by Nature & Science; instability delayed clinics [bansal-2023]", True, "#1D4ED8"),
            ("2017", "Kepler / Flyspeck", "Referees could not certify proof; HOL Light ~5,000 CPUh [hales-2017]", False, "#6D28D9"),
            ("2021–24", "AlphaFold & Geo", "0.96 A protein (128 TPUs) & 25/30 IMO vs 0% GPT-4 [jumper-2021; trinh-2024]", True, "#6D28D9"),
            ("2026", "Lean 4 & 25 Fields", "Nov RH verified in Lean vs Sept misalignment letter [alpoge-2026; tao-2026]", False, "#B91C1C"),
        ],
        cav_title="Methodological Qualification: Survivorship Bias & Genuine Technical Barriers (H2)",
        cav_body="Celebrating retrospectively vindicated pioneers omits the unmeasured denominator of uncredentialed submissions that fail basic mathematical or empirical validity. Historical delays also tracked real technical deficits: Einstein lacked access to current literature [weinstein-2012], unmodified mRNA degraded rapidly in vivo [bansal-2023], and complex simulations exhibit essential epistemic opacity [winsberg-alvarado-2026]. Lowering entry barriers therefore requires stricter formal verification gates.",
        cap="Source: Compiled from verified historical and formal-proof studies in research/evidence/philosophy-history.jsonl and ai-science-epistemology.jsonl.",
    ),
    "tr": dict(
        aria_t="Şekil 2. Yıkıcı Araçlar, Kurum Dışı Aktörler ve Epistemik Direncin Beş Yüzyılı",
        aria_d="1670ler Leeuwenhoek mikroskopisinden Kasım 2026 Lean 4 doğrulamasına zaman çizelgesi.",
        kicker="TARİHSEL-KARŞILAŞTIRMALI SENTEZ · BÖLÜM 4",
        title="Şekil 2. Yıkıcı Araçlar, Kurum Dışı Aktörler ve Doğrulama Normları (1670ler–2026)",
        subtitle="Belgelenmiş vakalar [lane-2015; faraday-1832; weinstein-2012; mcclintock-1950; bansal-2023; hales-2017; jumper-2021; trinh-2024; alpoge-2026; leanfro-2026] | Vaka Sırası",
        nodes=[
            ("1670ler", "Leeuwenhoek", "Yüksek çözünürlük; <1 um mikrop kuşkusu [lane-2015]", True, "#0F766E"),
            ("1832", "Michael Faraday", "Demirsiz ortamda sonsuz cisimde indüksiyon [faraday-1832]", False, "#0F766E"),
            ("1905", "Albert Einstein", "Bern patent memuru; 1907 tezi iade [weinstein-2012]", True, "#1D4ED8"),
            ("1950", "B. McClintock", "Drosophila dışı mısır transpozisyonu ihmal [mcclintock-1950]", False, "#1D4ED8"),
            ("2005", "Karikó & Weissman", "mRNA Nature & Science reddi; kararsızlık [bansal-2023]", True, "#1D4ED8"),
            ("2017", "Kepler / Flyspeck", "Hakemler onaylayamadı; HOL Light ~5.000 sa [hales-2017]", False, "#6D28D9"),
            ("2021–24", "AlphaFold & Geo", "0.96 A protein (128 TPU); 25/30 IMO vs %0 GPT-4", True, "#6D28D9"),
            ("2026", "Lean 4 & 25 Fields", "Kasım RH Lean onayı vs Eylül mektubu [alpoge-2026; tao-2026]", False, "#B91C1C"),
        ],
        cav_title="Yöntemsel Nitelendirme: Hayatta Kalma Yanlılığı ve Gerçek Teknik Engeller (H2)",
        cav_body="Geriye dönük haklı çıkmış öncüleri anmak, temel matematik veya ampirik geçerlilikten kalan kurum dışı başvuruların ölçülmemiş paydasını dışarıda bırakır. Tarihsel gecikmeler gerçek teknik engelleri de yansıtmıştır: Einstein güncel literatüre erişememiştir [weinstein-2012], modifiye edilmemiş mRNA hızla parçalanmıştır [bansal-2023] ve simülasyonlar özsel epistemik opaklık taşır [winsberg-alvarado-2026]. Giriş engellerini indirmek bu nedenle daha sıkı biçimsel doğrulama gerektirir.",
        cap="Kaynak: research/evidence/philosophy-history.jsonl ve ai-science-epistemology.jsonl içindeki doğrulanmış tarihsel çalışmalardan derlenmiştir.",
    ),
}


def fig2_historical_revolutions(lang="en"):
    d = FIG2_DATA[lang]
    vw, vh = 1240, 725
    s = [svg_header(vw, vh, d["aria_t"], d["aria_d"])]
    s.append(f'<text x="40" y="38" class="kicker">{escape(d["kicker"])}</text>')
    s.append(f'<text x="40" y="66" class="title">{escape(d["title"])}</text>')
    s.append(f'<text x="40" y="88" class="subtitle">{escape(d["subtitle"])}</text>')

    y_spine = 338
    s.append(f'<line x1="55" y1="{y_spine}" x2="1185" y2="{y_spine}" stroke="#1D4ED8" stroke-width="4" marker-end="url(#arrowBlue)"/>')

    xs = [115, 255, 395, 535, 675, 815, 960, 1105]
    for idx, (yr, title, desc, above, col) in enumerate(d["nodes"]):
        x = xs[idx]
        s.append(f'<circle cx="{x}" cy="{y_spine}" r="9" fill="{col}" stroke="#FFFFFF" stroke-width="2.5"/>')
        bw, bh = 204, 148
        bx = max(24, min(vw - bw - 24, x - bw // 2))
        if above:
            by = y_spine - 32 - bh
            s.append(f'<line x1="{x}" y1="{y_spine - 9}" x2="{x}" y2="{by + bh}" stroke="{col}" stroke-width="1.8"/>')
        else:
            by = y_spine + 32
            s.append(f'<line x1="{x}" y1="{y_spine + 9}" x2="{x}" y2="{by}" stroke="{col}" stroke-width="1.8"/>')

        s.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="10" fill="#F8FAFC" stroke="{col}" stroke-width="1.6"/>')
        s.append(f'<rect x="{bx + 12}" y="{by + 12}" width="64" height="20" rx="10" fill="{col}"/>')
        s.append(f'<text x="{bx + 44}" y="{by + 26}" text-anchor="middle" font-family="{FONT_STACK}" font-size="10.5" font-weight="700" fill="#FFFFFF">{escape(yr)}</text>')
        s.append(f'<text x="{bx + 12}" y="{by + 52}" class="h3" style="fill:#0F172A;">{escape(title)}</text>')
        lines = wrap_text(desc, 29)
        s.append(draw_lines(lines[:4], bx + 12, by + 74, 16, "small"))

    s.append('<rect x="40" y="546" width="1160" height="114" rx="10" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.4"/>')
    s.append(f'<text x="58" y="570" class="h3" style="fill:#991B1B;">{escape(d["cav_title"])}</text>')
    caveat = wrap_text(d["cav_body"], 144)
    s.append(draw_lines(caveat[:4], 58, 590, 16, "small"))
    s.append(f'<text x="40" y="{vh - 18}" class="cap">{escape(d["cap"])}</text>')
    s.append("</svg>")
    return save_svg("fig2-historical-revolutions", "\n".join(s), lang)


FIG3_DATA = {
    "en": dict(
        aria_t="Figure 3. Empirical Metrics of Academic Gatekeeping, Compute Concentration, AI Dual-Edge, and Citizen Science",
        aria_d="Four-panel quantitative bar chart plotting exact verified percentages from peer-reviewed RCTs, censuses, and audits.",
        kicker="QUANTITATIVE EMPIRICAL EVIDENCE · SECTIONS 5–7",
        title="Figure 3. Verified Quantitative Drivers: Gatekeeping, Compute Divide, AI Slop & Replication",
        subtitle="All bars plot uniform 0–100% absolute empirical rates or benchmark proportions verbatim from research/evidence/*.jsonl | Unit: Percentage (%)",
        panels=[
            ("A. Status & Linguistic Gatekeeping (H1)", 40, 108, 590, 290, [
                ("Novice author reject rate (Huber 2022, n=313)", 65.4, "#B91C1C"),
                ("Anonymized reject rate (Huber 2022, n=313)", 48.2, "#D97706"),
                ("Nobel laureate reject rate (Huber 2022, n=313)", 22.6, "#1D4ED8"),
                ("Writing reject: Mod. English (Amano 2023, n=908)", 38.1, "#B91C1C"),
                ("Writing reject: Low English (Amano 2023, n=908)", 35.9, "#D97706"),
                ("Writing reject: Native English (Amano 2023)", 14.4, "#0F766E"),
            ]),
            ("B. Institutional & Compute Concentration (H1, H5)", 650, 108, 590, 290, [
                ("Industry-only notable ML share 2022 (Besiroglu 2024)", 81.0, "#B91C1C"),
                ("US faculty trained at 20.4% univs (Wapman 2022)", 80.0, "#1D4ED8"),
                ("Academic ML share: early 2010s (Besiroglu 2024)", 65.0, "#0F766E"),
                ("Academic ML share: early 2020s (Besiroglu 2024)", 10.0, "#B91C1C"),
                ("US univs with zero top-10 depts (Wapman 2022)", 64.0, "#D97706"),
                ("Top-5 univ share of top-10 US slots (Wapman 2022)", 23.2, "#7C3AED"),
            ]),
            ("C. AI Sycophancy, Proof Failure & Text Slop (H4)", 40, 418, 590, 290, [
                ("Claude 1.3 false mistake admission (Sharma 2024)", 98.0, "#B91C1C"),
                ("PM prefers sycophancy on hard myths (Sharma 2024)", 45.0, "#D97706"),
                ("arXiv CS abstracts LLM-modified (Liang 2024)", 17.5, "#7C3AED"),
                ("EMNLP 2023 peer reviews AI-modified (Liang 2024)", 16.9, "#7C3AED"),
                ("Nature 2023 peer reviews AI-modified (Liang 2024)", 1.6, "#0F766E"),
                ("GPT-4 natural-lang. IMO-AG-30 pass rate (Trinh 2024)", 0.0, "#B91C1C"),
            ]),
            ("D. Citizen Science & Replication Reality (H3, H6)", 650, 418, 590, 290, [
                ("Psych. originals significant (OSC 2015, n=100)", 97.0, "#475569"),
                ("Psych. replications significant (OSC 2015, n=100)", 36.0, "#B91C1C"),
                ("DIY bio participants college-edu (Eireiner 2025)", 92.0, "#D97706"),
                ("DIY bio holding/studying STEM degree (Eireiner 2025)", 76.0, "#D97706"),
                ("Citizen-sci abstracts positive (Aceves-Bueno, abst.)", 73.0, "#1D4ED8"),
                ("Citizen-sci P<=0.05 diff vs profs (Aceves-Bueno, abst.)", 38.4, "#B91C1C"),
            ]),
        ],
        cap="Sources: [@huber-2022-nobel-novice; @amano-2023-non-native-english-science; @wapman-2022-us-faculty-hiring; @besiroglu-2024-compute-divide; @sharma-2024-sycophancy; @liang-2024-peer-reviews; @liang-2024-llm-papers; @trinh-2024-alphageometry; @osc-2015-reproducibility; @eireiner-2025-diy-biology-barriers; @aceves-bueno-2017-citizen-science-accuracy].",
    ),
    "tr": dict(
        aria_t="Şekil 3. Akademik Kapı Bekçiliği, Hesaplama Uçurumu, YZ Çöpü ve Yineleme Ölçümleri",
        aria_d="Hakemli deneyler, sayımlar ve denetimlerden birebir doğrulanmış yüzdeleri çizen dört panelli çubuk grafik.",
        kicker="NİCEL AMPİRİK KANITLAR · BÖLÜM 5–7",
        title="Şekil 3. Doğrulanmış Nicel Sürücüler: Kapı Bekçiliği, Hesaplama, YZ Çöpü ve Yineleme",
        subtitle="Tüm çubuklar research/evidence/*.jsonl kayıtlarındaki tekdüze %0–100 mutlak oranları gösterir | Birim: Yüzde (%)",
        panels=[
            ("A. Statü ve Dilsel Kapı Bekçiliği (H1)", 40, 108, 590, 290, [
                ("Acemi yazar ret oranı (Huber 2022, n=313)", 65.4, "#B91C1C"),
                ("Anonimleştirilmiş ret oranı (Huber 2022, n=313)", 48.2, "#D97706"),
                ("Nobel ödüllü ret oranı (Huber 2022, n=313)", 22.6, "#1D4ED8"),
                ("Yazım reddi: Orta İngilizce (Amano 2023, n=908)", 38.1, "#B91C1C"),
                ("Yazım reddi: Düşük İngilizce (Amano 2023, n=908)", 35.9, "#D97706"),
                ("Yazım reddi: Ana dili İngilizce (Amano 2023)", 14.4, "#0F766E"),
            ]),
            ("B. Kurumsal ve Hesaplama Yoğunlaşması (H1, H5)", 650, 108, 590, 290, [
                ("2022 yalnızca-endüstri ML payı (Besiroglu 2024)", 81.0, "#B91C1C"),
                ("ABD kadrosunun %20.4 üniv. mezunu payı (Wapman)", 80.0, "#1D4ED8"),
                ("Akademi ML payı: 2010lar başı (Besiroglu 2024)", 65.0, "#0F766E"),
                ("Akademi ML payı: 2020ler başı (Besiroglu 2024)", 10.0, "#B91C1C"),
                ("İlk 10da sıfır bölümü olan ABD üniv. (Wapman)", 64.0, "#D97706"),
                ("İlk 5 üniv. top-10 bölüm payı (Wapman 2022)", 23.2, "#7C3AED"),
            ]),
            ("C. YZ Dalkavukluğu, Kanıt Hatası ve Çöp (H4)", 40, 418, 590, 290, [
                ("Claude 1.3 hatalı özür kabulü (Sharma 2024)", 98.0, "#B91C1C"),
                ("Zor yanılgıda dalkavukluk tercihi (Sharma 2024)", 45.0, "#D97706"),
                ("arXiv CS özetleri LLM düzenlemeli (Liang 2024)", 17.5, "#7C3AED"),
                ("EMNLP 2023 hakem raporu YZ müdahaleli (Liang)", 16.9, "#7C3AED"),
                ("Nature 2023 hakem raporu YZ müdahaleli (Liang)", 1.6, "#0F766E"),
                ("GPT-4 doğal dil IMO-AG-30 başarısı (Trinh 2024)", 0.0, "#B91C1C"),
            ]),
            ("D. Yurttaş Bilimi ve Yineleme Gerçekliği (H3, H6)", 650, 418, 590, 290, [
                ("Psikoloji ilk çalışma anlamlılık (OSC 2015, n=100)", 97.0, "#475569"),
                ("Psikoloji yineleme anlamlılık (OSC 2015, n=100)", 36.0, "#B91C1C"),
                ("DIY biyo üniversite eğitimli payı (Eireiner 2025)", 92.0, "#D97706"),
                ("DIY biyo doğa bilimleri derecesi (Eireiner 2025)", 76.0, "#D97706"),
                ("Yurttaş bilimi olumlu özet (Aceves-Bueno, özet)", 73.0, "#1D4ED8"),
                ("Profesyonelden P<=0.05 sapma (Aceves-Bueno, özet)", 38.4, "#B91C1C"),
            ]),
        ],
        cap="Kaynaklar: [@huber-2022-nobel-novice; @amano-2023-non-native-english-science; @wapman-2022-us-faculty-hiring; @besiroglu-2024-compute-divide; @sharma-2024-sycophancy; @liang-2024-peer-reviews; @liang-2024-llm-papers; @trinh-2024-alphageometry; @osc-2015-reproducibility; @eireiner-2025-diy-biology-barriers; @aceves-bueno-2017-citizen-science-accuracy].",
    ),
}


def fig3_gatekeeping_evidence(lang="en"):
    d = FIG3_DATA[lang]
    vw, vh = 1280, 770
    s = [svg_header(vw, vh, d["aria_t"], d["aria_d"])]
    s.append(f'<text x="40" y="36" class="kicker">{escape(d["kicker"])}</text>')
    s.append(f'<text x="40" y="64" class="title">{escape(d["title"])}</text>')
    s.append(f'<text x="40" y="86" class="subtitle">{escape(d["subtitle"])}</text>')

    for ptitle, px, py, pw, ph, items in d["panels"]:
        s.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.4"/>')
        s.append(f'<text x="{px + 18}" y="{py + 28}" class="h2">{escape(ptitle)}</text>')
        bx0 = px + 300
        bw_max = 220
        for pct in (0, 50, 100):
            gx = bx0 + bw_max * pct / 100
            s.append(f'<line x1="{gx:.1f}" y1="{py + 44}" x2="{gx:.1f}" y2="{py + ph - 28}" stroke="#E2E8F0" stroke-width="1"/>')
            s.append(f'<text x="{gx:.1f}" y="{py + ph - 12}" text-anchor="middle" class="cap">{pct}%</text>')

        y_start = py + 56
        row_h = 34
        for idx, (label, val, col) in enumerate(items):
            ry = y_start + idx * row_h
            s.append(f'<text x="{px + 16}" y="{ry + 14}" class="small" style="fill:#1E293B;">{escape(label)}</text>')
            bar_w = max(3, bw_max * val / 100.0)
            s.append(f'<rect x="{bx0}" y="{ry + 2}" width="{bar_w:.1f}" height="18" rx="4" fill="{col}"/>')
            s.append(f'<text x="{bx0 + bar_w + 6:.1f}" y="{ry + 15}" class="small" style="font-weight:700;fill:#0F172A;">{val:.1f}%</text>')

    cap = wrap_text(d["cap"], 172)
    s.append(draw_lines(cap, 40, vh - 36, 14, "cap"))
    s.append("</svg>")
    return save_svg("fig3-gatekeeping-evidence", "\n".join(s), lang)


FIG4_DATA = {
    "en": dict(
        aria_t="Figure 4. Ontology of the Orthogonal Simulated Dimension and Two-Stage Scientific Truth",
        aria_d="Architectural diagram contrasting the disembodied Simulated Dimension against Physical and Biospheric Reality.",
        kicker="ONTOLOGY & AUTODIDACTIC PEDAGOGY · SECTION 6",
        title="Figure 4. The Orthogonal Simulated Dimension, Human Steward Membrane & Two-Stage Truth",
        subtitle="Author ontological model separating disembodied AI simulation from physical/biospheric accountability [alpoge-2026; tao-2026; messeri-2024; sharma-2024] | Scope: System Model",
        l_pill="PHYSICAL & BIOSPHERIC REALITY", l_w=220, l_h="Embodied World & Consequences",
        left=[
            ("1. Environmental Problem-Sensing", "Human observers perceive ecological anomalies, clinical friction, material scarcity, and social harm directly in situ."),
            ("2. Irreversible Stakes", "Biological pain, ecological collapse, dual-use harm, and social humiliation exist exclusively in this physical plane."),
            ("3. Stage 2: Human Comprehension", "Human intellect must distill machine outputs into intelligible concepts, verify empirical fit, and assume moral liability."),
            ("4. Biospheric Stewardship", "Strict non-harm filter blocks synthetic pathogens, ecological toxins, or fabricated claims before real-world action."),
        ],
        m_pill="PILOT & STEWARD MEMBRANE", m_w=216, m_h="Human Epistemic Sovereignty",
        mid=[
            ("1. Formulate Question & Scope", "Human defines variables & real-world constraints (Gate 1)", "#1D4ED8"),
            ("2. Adversarial Red-Team Entry", "Ban oracle trust; demand falsification & counter-evidence (Gate 4)", "#B45309"),
            ("3. Verification / Comprehension", "Separate Stage 1 formal validity from Stage 2 human mastery", "#6D28D9"),
            ("4. Source & Safety Audit", "Zero unverified citations; dual-use & ecology screen (Gate 6)", "#B91C1C"),
        ],
        r_pill="THE SIMULATED DIMENSION (AI SPACE)", r_w=246, r_h="Disembodied Epistemic Sandbox",
        right=[
            ("1. Immune to Physical Suffering", "AI feels no hunger, pain, ecological loss, or academic humiliation; failure costs zero lives inside simulation."),
            ("2. Stage 1: Formal & Compute Search", "High-dimensional counterfactuals, cross-domain mapping, symbolic solvers, and Lean 4 kernel checks."),
            ("3. Autodidactic Laboratory", "Self-taught learners rehearse hypotheses, test edge cases, and translate formal notation across languages."),
            ("4. Structural Hazards Contained", "Sycophancy (45% PM preference on myths), hallucinations, and illusions of understanding blocked at membrane."),
        ],
        covenant="Two-Stage Scientific Truth Covenant: Stage 1 (machine verification) establishes formal validity; Stage 2 (human comprehension) turns output into science.",
        cap="Source: Author ontological framework incorporating empirical risks from [@messeri-2024-illusions-understanding; @sharma-2024-sycophancy; @alpoge-2026-riemann-lean; @tao-2026-misalignment-math].",
    ),
    "tr": dict(
        aria_t="Şekil 4. Dik Simüle Edilmiş Boyut Ontolojisi ve İki Aşamalı Bilimsel Hakikat",
        aria_d="Bedensiz Simüle Edilmiş Boyutu Fiziksel ve Biyosferik Gerçeklikten ayıran mimari şema.",
        kicker="ONTOLOJİ VE KENDİ KENDİNE ÖĞRENME PEDAGOJİSİ · BÖLÜM 6",
        title="Şekil 4. Simüle Edilmiş Boyut, İnsan Emanetçi Zarı ve İki Aşamalı Hakikat",
        subtitle="Bedensiz YZ simülasyonunu fiziksel/biyosferik sorumluluktan ayıran ontolojik model [alpoge-2026; tao-2026; messeri-2024; sharma-2024] | Kapsam: Sistem",
        l_pill="FİZİKSEL VE BİYOSFERİK GERÇEKLİK", l_w=242, l_h="Bedenselleşmiş Dünya ve Sonuçlar",
        left=[
            ("1. Çevresel Sorun Algısı", "İnsan gözlemciler ekolojik aykırılıkları, klinik sürtüşmeleri, maddi kıtlığı ve toplumsal zararı yerinde algılar."),
            ("2. Geri Dönülmez Riskler", "Biyolojik acı, ekolojik çöküş, çift kullanım zararı ve aşağılama yalnızca bu fiziksel düzlemde yaşanır."),
            ("3. Aşama 2: İnsani Kavrayış", "İnsan aklı makine çıktılarını anlaşılır kavramlara damıtmalı, ampirik uyumu doğrulamalı ve sorumluluk almalıdır."),
            ("4. Biyosferik Emanetçilik", "Sıkı zararsızlık süzgeci fiziksel eylem öncesi sentetik patojenleri, toksinleri ve uydurma iddiaları durdurur."),
        ],
        m_pill="PİLOT VE EMANETÇİ ZARI", m_w=216, m_h="İnsan Epistemik Egemenliği",
        mid=[
            ("1. Soru ve Kapsam İnşası", "İnsan değişkenleri ve gerçek dünya kısıtlarını tanımlar (Kapı 1)", "#1D4ED8"),
            ("2. Çekişmeli Kırmızı Takım", "Kâhin güvenini yasakla; karşı kanıt ve çürütme iste (Kapı 4)", "#B45309"),
            ("3. Doğrulama / Kavrayış Ayrımı", "Aşama 1 biçimsel geçerliliği Aşama 2 ustalıktan ayır", "#6D28D9"),
            ("4. Kaynak ve Güvenlik Denetimi", "Sıfır doğrulamasız atıf; çift kullanım ve ekoloji taraması (Kapı 6)", "#B91C1C"),
        ],
        r_pill="SİMÜLE EDİLMİŞ BOYUT (YZ UZAYI)", r_w=244, r_h="Bedensiz Epistemik Kum Havuzu",
        right=[
            ("1. Fiziksel Acıdan Bağışık", "Yapay zekâ açlık, acı, ekolojik kayıp veya aşağılama hissetmez; simülasyonda başarısızlık can yakmaz."),
            ("2. Aşama 1: Biçimsel & Hesaplama", "Yüksek boyutlu karşı olgusallar, disiplinler arası tarama, sembolik çözücüler ve Lean 4 çekirdek denetimi."),
            ("3. Kendi Kendine Öğrenme Labı", "Bağımsız öğrenenler hipotez sınar, uç durumları dener ve biçimsel gösterimleri diller arası çevirir."),
            ("4. Yapısal Riskler Zarda Tutulur", "Dalkavukluk (zor yanılgıda %45), halüsinasyon ve anlama yanılsamaları zar sınırında engellenir."),
        ],
        covenant="İki Aşamalı Bilimsel Hakikat Sözleşmesi: Aşama 1 (makine doğrulaması) biçimsel geçerliliği kurar; Aşama 2 (insan kavrayışı) çıktıyı bilime dönüştürür.",
        cap="Kaynak: [@messeri-2024-illusions-understanding; @sharma-2024-sycophancy; @alpoge-2026-riemann-lean; @tao-2026-misalignment-math] risklerini içeren yazar ontolojisi.",
    ),
}


def fig4_simulated_dimension(lang="en"):
    d = FIG4_DATA[lang]
    vw, vh = 1200, 680
    s = [svg_header(vw, vh, d["aria_t"], d["aria_d"])]
    s.append(f'<text x="40" y="38" class="kicker">{escape(d["kicker"])}</text>')
    s.append(f'<text x="40" y="66" class="title">{escape(d["title"])}</text>')
    s.append(f'<text x="40" y="88" class="subtitle">{escape(d["subtitle"])}</text>')

    s.append('<rect x="40" y="120" width="370" height="475" rx="14" fill="#ECFDF5" stroke="#0F766E" stroke-width="2"/>')
    s.append(f'<rect x="58" y="138" width="{d["l_w"]}" height="24" rx="12" fill="#0F766E"/>')
    s.append(f'<text x="{58 + d["l_w"]/2}" y="154" text-anchor="middle" font-family="{FONT_STACK}" font-size="11" font-weight="700" fill="#FFFFFF">{escape(d["l_pill"])}</text>')
    s.append(f'<text x="58" y="186" class="h2">{escape(d["l_h"])}</text>')
    y_l = 212
    for bt, bd in d["left"]:
        s.append(f'<rect x="58" y="{y_l}" width="334" height="84" rx="8" fill="#FFFFFF" stroke="#99F6E4" stroke-width="1.3"/>')
        s.append(f'<text x="70" y="{y_l + 20}" class="h3" style="fill:#0F766E;">{escape(bt)}</text>')
        s.append(draw_lines(wrap_text(bd, 47), 70, y_l + 38, 15, "small"))
        y_l += 94

    s.append('<rect x="460" y="120" width="280" height="475" rx="14" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="2.2"/>')
    s.append(f'<rect x="{600 - d["m_w"]//2}" y="138" width="{d["m_w"]}" height="24" rx="12" fill="#1D4ED8"/>')
    s.append(f'<text x="600" y="154" text-anchor="middle" font-family="{FONT_STACK}" font-size="11" font-weight="700" fill="#FFFFFF">{escape(d["m_pill"])}</text>')
    s.append(f'<text x="600" y="186" text-anchor="middle" class="h2">{escape(d["m_h"])}</text>')
    ym = 215
    for st, sd, col in d["mid"]:
        s.append(f'<rect x="480" y="{ym}" width="240" height="78" rx="8" fill="#FFFFFF" stroke="{col}" stroke-width="1.5"/>')
        s.append(f'<text x="600" y="{ym + 22}" text-anchor="middle" class="h3" style="fill:{col};">{escape(st)}</text>')
        s.append(draw_lines(wrap_text(sd, 34), 600, ym + 41, 15, "small", 'text-anchor="middle"'))
        ym += 92

    s.append('<rect x="790" y="120" width="370" height="475" rx="14" fill="#F5F3FF" stroke="#6D28D9" stroke-width="2"/>')
    s.append(f'<rect x="808" y="138" width="{d["r_w"]}" height="24" rx="12" fill="#6D28D9"/>')
    s.append(f'<text x="{808 + d["r_w"]/2}" y="154" text-anchor="middle" font-family="{FONT_STACK}" font-size="11" font-weight="700" fill="#FFFFFF">{escape(d["r_pill"])}</text>')
    s.append(f'<text x="808" y="186" class="h2">{escape(d["r_h"])}</text>')
    y_r = 212
    for bt, bd in d["right"]:
        s.append(f'<rect x="808" y="{y_r}" width="334" height="84" rx="8" fill="#FFFFFF" stroke="#DDD6FE" stroke-width="1.3"/>')
        s.append(f'<text x="820" y="{y_r + 20}" class="h3" style="fill:#6D28D9;">{escape(bt)}</text>')
        s.append(draw_lines(wrap_text(bd, 47), 820, y_r + 38, 15, "small"))
        y_r += 94

    s.append('<line x1="410" y1="255" x2="460" y2="255" stroke="#0F766E" stroke-width="2.5" marker-end="url(#arrowTeal)"/>')
    s.append('<line x1="740" y1="255" x2="790" y2="255" stroke="#1D4ED8" stroke-width="2.5" marker-end="url(#arrowBlue)"/>')
    s.append('<line x1="790" y1="450" x2="740" y2="450" stroke="#6D28D9" stroke-width="2.5" marker-end="url(#arrowSlate)"/>')
    s.append('<line x1="460" y1="450" x2="410" y2="450" stroke="#B91C1C" stroke-width="2.5" marker-end="url(#arrowRed)"/>')

    s.append(f'<text x="40" y="622" class="body" style="font-weight:700;">{escape(d["covenant"])}</text>')
    s.append(f'<text x="40" y="{vh - 18}" class="cap">{escape(d["cap"])}</text>')
    s.append("</svg>")
    return save_svg("fig4-simulated-dimension", "\n".join(s), lang)


FIG5_DATA = {
    "en": dict(
        aria_t="Figure 5. Executable Six-Gate Verification Pipeline for Sovereign Open Science",
        aria_d="Sequential pass/fail pre-publication workflow with automated deterministic pre-screening triage.",
        kicker="EXECUTABLE GOVERNANCE PIPELINE · SECTION 7 & DISCIPLINE_CHECKLIST.MD",
        title="Figure 5. The Six-Gate Sovereign Verification Pipeline (Untested Design Proposal)",
        subtitle="Layer 4 operational workflow linking automated pre-screening triage, human adversarial protocols, and credential-blind review | Scope: Pre-Publication Gates",
        s0_h="Stage 0 — Automated Deterministic Pre-Screen (Protects Scarce Reviewer Capacity)",
        s0_b="Citation existence & DOI check · Verbatim quote alignment · Tortured-phrase / AI-slop filter [cabanac-2021] · Hidden prompt-injection sanitizer [ec-era-2025] · Credential stripping",
        gates=[
            ("GATE 1", "Scope, Baseline & Pre-Analysis", "Define anomaly in clear variables, anchor prior baselines, separate Layers 1–4, register analytical exclusions.", "#0F766E"),
            ("GATE 2", "Cryptographic Provenance", "Verify citations verbatim, compute SHA-256 dataset hashes, enforce 3-tier code transparency [creel-2020].", "#1D4ED8"),
            ("GATE 3", "Pluralist Demarcation", "Declare Lakatosian auxiliaries, disconfirming limits, simulation compromises, and specialist critic community.", "#1D4ED8"),
            ("GATE 4", "Anti-Sycophancy Red-Team", "Run fresh-context Protocols 4A–4C, save failed probes, pair prompts with non-LLM frontier baselines.", "#6D28D9"),
            ("GATE 5", "Stage 1 Reproducibility", "Pass Lean/HOL Light kernels (0 sorry), deterministic rule checks, or clean-room statistical/spatial reruns.", "#0F766E"),
            ("GATE 6", "Stage 2 & Biospheric Check", "Write plain human causal distillation, note tacit limits, and screen physical dual-use synthesis risks.", "#B91C1C"),
        ],
        badge="PASS  /  FAIL-RETURN",
        loop="FAIL-FAST FEEDBACK LOOP: Fix Methodological Flaw or Log Negative Result (No Humiliation)",
        out_h="Outcome — Credential-Blind Merit Evaluation & Open Provenance Deposit",
        out_b="Reviewed strictly on Solution Intelligence with constructive Anti-Humiliation norms; archived openly with tamper-evident provenance and Manifesto Compliance Statement.",
        cap="Source: Author operational specification (docs/DISCIPLINE_CHECKLIST.md); requires prospective field trial under Hypothesis H6.",
    ),
    "tr": dict(
        aria_t="Şekil 5. Egemen Açık Bilim İçin Uygulanabilir Altı Kapılı Doğrulama Boru Hattı",
        aria_d="Otomatik deterministik ön tarama triyajı içeren sıralı geçer/kalır yayım öncesi iş akışı.",
        kicker="UYGULANABİLİR YÖNETİŞİM BORU HATTI · BÖLÜM 7 & DISCIPLINE_CHECKLIST.MD",
        title="Şekil 5. Altı Kapılı Egemen Doğrulama Boru Hattı (Sınanmamış Tasarım Önerisi)",
        subtitle="Otomatik ön tarama triyajını, çekişmeli insan protokollerini ve unvandan bağımsız değerlendirmeyi birleştiren Katman 4 akışı",
        s0_h="Aşama 0: Otomatik Deterministik Ön Tarama (Kıt Hakem Kapasitesini Korur)",
        s0_b="Atıf ve DOI kontrolü · Birebir alıntı uyumu · Bozulmuş ifade / YZ çöp süzgeci [cabanac-2021] · Gizli istem enjeksiyonu temizliği [ec-era-2025] · Kimlik ayıklama",
        gates=[
            ("KAPI 1", "Kapsam, Taban & Ön Analiz", "Olguyu açık değişkenle kur, öncül literatürü bağla, Katman 1–4ü ayır, dışlamaları kaydet.", "#0F766E"),
            ("KAPI 2", "Kriptografik İzlenebilirlik", "Alıntıları birebir doğrula, SHA-256 özetleri al, 3 katmanlı kod şeffaflığı sağla [creel-2020].", "#1D4ED8"),
            ("KAPI 3", "Çoğulcu Sınır Çizimi", "Lakatosçu yardımcıları, çürütme sınırlarını, simülasyon uzlaşmalarını ve eleştirmen alanını yaz.", "#1D4ED8"),
            ("KAPI 4", "Dalkavukluk Kırmızı Takımı", "Taze oturumlu 4A–4C protokolleri koş, başarısız yoklamaları sakla, LLM dışı taban ekle.", "#6D28D9"),
            ("KAPI 5", "Aşama 1 Yinelenebilirlik", "Lean/HOL çekirdeklerini (0 sorry), kural doğrulayıcıları veya temiz oda istatistiklerini geçir.", "#0F766E"),
            ("KAPI 6", "Aşama 2 & Biyosfer Denetimi", "Yalın insan kavramsal damıtması yaz, örtük beceri sınırını ve fiziksel çift kullanım riskini tara.", "#B91C1C"),
        ],
        badge="GEÇER  /  İADE",
        loop="HIZLI GERİ BİLDİRİM DÖNGÜSÜ: Yöntem Kusurunu Onar veya Negatif Sonucu Kaydet (Aşağılama Yok)",
        out_h="Sonuç: Unvandan Bağımsız Liyakat Değerlendirmesi ve Açık Kayıt",
        out_b="Yalnızca Çözüm Zekâsı üzerinden aşağılamasız yapıcı eleştiriyle incelenir; kurcalamaya karşı korumalı iz ve Manifesto Uyum Beyanıyla arşivlenir.",
        cap="Kaynak: Yazarın işlevsel şartnamesi (docs/DISCIPLINE_CHECKLIST.md); Hipotez H6 altında prospektif alan denemesi gerektirir.",
    ),
}


def fig5_six_gates_pipeline(lang="en"):
    d = FIG5_DATA[lang]
    vw, vh = 1280, 680
    s = [svg_header(vw, vh, d["aria_t"], d["aria_d"])]
    s.append(f'<text x="40" y="38" class="kicker">{escape(d["kicker"])}</text>')
    s.append(f'<text x="40" y="66" class="title">{escape(d["title"])}</text>')
    s.append(f'<text x="40" y="88" class="subtitle">{escape(d["subtitle"])}</text>')

    s.append('<rect x="40" y="114" width="1200" height="58" rx="10" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.6"/>')
    s.append(f'<text x="58" y="138" class="h3" style="fill:#1D4ED8;">{escape(d["s0_h"])}</text>')
    s.append(f'<text x="58" y="158" class="small">{escape(d["s0_b"])}</text>')

    gx, gw, gap, gy, gh = 40, 182, 21.6, 205, 270
    gates = d["gates"]
    for i, (gcode, gtitle, gdesc, col) in enumerate(gates):
        x = gx + i * (gw + gap)
        s.append(f'<rect x="{x:.1f}" y="{gy}" width="{gw}" height="{gh}" rx="12" fill="#FFFFFF" stroke="{col}" stroke-width="2"/>')
        s.append(f'<rect x="{x + 12:.1f}" y="{gy + 14}" width="66" height="22" rx="11" fill="{col}"/>')
        s.append(f'<text x="{x + 45:.1f}" y="{gy + 29}" text-anchor="middle" font-family="{FONT_STACK}" font-size="10.5" font-weight="700" fill="#FFFFFF">{escape(gcode)}</text>')
        s.append(draw_lines(wrap_text(gtitle, 20), x + 12, gy + 56, 17, "h3"))
        s.append(draw_lines(wrap_text(gdesc, 24), x + 12, gy + 104, 16, "small"))
        s.append(f'<rect x="{x + 12:.1f}" y="{gy + gh - 34}" width="{gw - 24}" height="22" rx="6" fill="#F1F5F9"/>')
        s.append(f'<text x="{x + gw/2:.1f}" y="{gy + gh - 19}" text-anchor="middle" font-family="{FONT_STACK}" font-size="10" font-weight="700" fill="{col}">{escape(d["badge"])}</text>')
        if i < len(gates) - 1:
            ax1 = x + gw
            ax2 = ax1 + gap - 2
            s.append(f'<line x1="{ax1:.1f}" y1="{gy + gh/2}" x2="{ax2:.1f}" y2="{gy + gh/2}" stroke="#475569" stroke-width="2.2" marker-end="url(#arrowSlate)"/>')

    s.append('<line x1="131" y1="172" x2="131" y2="203" stroke="#1D4ED8" stroke-width="2.2" marker-end="url(#arrowBlue)"/>')
    s.append('<path d="M 1149 475 L 1149 525 L 131 525 L 131 477" fill="none" stroke="#B91C1C" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#arrowRed)"/>')
    s.append('<rect x="315" y="510" width="650" height="28" rx="14" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.3"/>')
    s.append(f'<text x="640" y="528" text-anchor="middle" font-family="{FONT_STACK}" font-size="11" font-weight="700" fill="#991B1B">{escape(d["loop"])}</text>')

    s.append('<rect x="40" y="562" width="1200" height="62" rx="10" fill="#ECFDF5" stroke="#0F766E" stroke-width="1.8"/>')
    s.append(f'<text x="58" y="586" class="h3" style="fill:#0F766E;">{escape(d["out_h"])}</text>')
    s.append(f'<text x="58" y="608" class="small">{escape(d["out_b"])}</text>')

    s.append(f'<text x="40" y="{vh - 18}" class="cap">{escape(d["cap"])}</text>')
    s.append("</svg>")
    return save_svg("fig5-six-gates-pipeline", "\n".join(s), lang)


FIG6_DATA = {
    "en": dict(
        aria_t="Figure 6. Comparative Governance Coverage Matrix Across Seven Frameworks and Twelve Dimensions",
        aria_d="7 by 12 heatmap scoring governance frameworks across 12 dimensions.",
        kicker="COMPARATIVE GOVERNANCE BENCHMARK · SECTION 8",
        title="Figure 6. Comparative Governance Coverage: 7 Frameworks × 12 Analytical Dimensions",
        subtitle="Grounded in synthesis-matrix.md §2 | UNESCO & CoARA scored strictly from indexed abstract-only excerpts; F7 represents untested design spec",
        frameworks=[
            "F1: Leiden\n(2016)",
            "F2: DORA\n(2013)",
            "F3: UNESCO*\n(2021)",
            "F4: CoARA*\n(2022)",
            "F5: EU ERA\n(2026)",
            "F6: Fields\n(2026)",
            "F7: Sovereign*\n(Untested Spec)",
        ],
        dims=[
            "D1. Pedigree / Metric Critique",
            "D2. Independent / Non-Elite Inclusion",
            "D3. Human-AI Authorship Boundary",
            "D4. Two-Stage Verif. vs. Comprehension",
            "D5. Adversarial Anti-Sycophancy Protocol",
            "D6. Anti-Slop Curation Mandate",
            "D7. Open-Weight & Compute Sovereignty",
            "D8. Credential-Blind Review Norms",
            "D9. Embodied Problem-Sensing",
            "D10. Autodidactic Simulated Pedagogy",
            "D11. Executable Pass/Fail Gates",
            "D12. Biospheric & Dual-Use Non-Harm",
        ],
        leg=("Full Coverage", "Partial / Pre-AI Analogue", "Absent / Omitted"),
        labels={"F": "FULL", "P": "PARTIAL", "A": "ABSENT", "F_STAR": "FULL*"},
        tally_lbl="Score Tally (Full / Partial / Absent)",
        cap="*UNESCO & CoARA scored strictly from abstract-only indexed excerpts; all 12 F7 dimensions (12* / 0 / 0) reflect an untested Layer 4 specification awaiting trial (H6). Sources: [@bornmann-2016-leiden-manifesto; @dora-2013-research-assessment; @unesco-2021-open-science; @coara-2022-reforming-assessment; @ec-era-2025-genai-guidelines; @tao-2026-misalignment-math].",
    ),
    "tr": dict(
        aria_t="Şekil 6. Yedi Çerçeve ve On İki Analitik Boyut Genelinde Yönetişim Kapsama Matrisi",
        aria_d="Yedi yönetişim çerçevesini 12 boyutta puanlayan 7x12 ısı haritası.",
        kicker="KARŞILAŞTIRMALI YÖNETİŞİM KIYASLAMASI · BÖLÜM 8",
        title="Şekil 6. Yönetişim Kapsama Matrisi: 7 Çerçeve × 12 Analitik Boyut",
        subtitle="synthesis-matrix.md §2 temelli | UNESCO & CoARA yalnızca özet kayıtlardan puanlanmıştır; F7 sınanmamış şartnamedir",
        frameworks=[
            "F1: Leiden\n(2016)",
            "F2: DORA\n(2013)",
            "F3: UNESCO*\n(2021)",
            "F4: CoARA*\n(2022)",
            "F5: AB ERA\n(2026)",
            "F6: Fields\n(2026)",
            "F7: Egemen*\n(Sınanmamış)",
        ],
        dims=[
            "D1. Soyağacı / Ölçüt Eleştirisi",
            "D2. Bağımsız / Seçkin Dışı Katılım",
            "D3. İnsan-YZ Yazarlık Sınırı",
            "D4. İki Aşamalı Doğrulama vs. Kavrayış",
            "D5. Dalkavukluk Karşıtı Protokol",
            "D6. Çöp Karşıtı Kürasyon Yükümlülüğü",
            "D7. Açık Ağırlık & Hesaplama Egemenliği",
            "D8. Unvandan Bağımsız Değerlendirme",
            "D9. Bedenselleşmiş Sorun Algısı",
            "D10. Simüle Boyut Öğrenme Pedagojisi",
            "D11. Uygulanabilir Geçer/Kalır Kapılar",
            "D12. Biyosferik & Çift Kullanım Kapısı",
        ],
        leg=("Tam Kapsam", "Kısmi / YZ Öncesi Benzer", "Yok / Dışarıda"),
        labels={"F": "TAM", "P": "KISMİ", "A": "YOK", "F_STAR": "TAM*"},
        tally_lbl="Puan Dökümü (Tam / Kısmi / Yok)",
        cap="*UNESCO & CoARA yalnızca özet kayıtlardan puanlanmıştır; tüm F7 boyutları (12* / 0 / 0) deneme bekleyen Katman 4 şartnamesidir (H6). Kaynaklar: [@bornmann-2016-leiden-manifesto; @dora-2013-research-assessment; @unesco-2021-open-science; @coara-2022-reforming-assessment; @ec-era-2025-genai-guidelines; @tao-2026-misalignment-math].",
    ),
}


def fig6_governance_matrix(lang="en"):
    d = FIG6_DATA[lang]
    vw, vh = 1280, 815
    s = [svg_header(vw, vh, d["aria_t"], d["aria_d"])]
    s.append(f'<text x="40" y="36" class="kicker">{escape(d["kicker"])}</text>')
    s.append(f'<text x="40" y="64" class="title">{escape(d["title"])}</text>')
    s.append(f'<text x="40" y="86" class="subtitle">{escape(d["subtitle"])}</text>')

    grid = [
        ["F", "F", "P", "P", "P", "P", "F"],
        ["P", "A", "F", "A", "P", "A", "F"],
        ["A", "A", "A", "A", "F", "P", "F"],
        ["A", "A", "A", "A", "P", "F", "F"],
        ["A", "A", "A", "A", "P", "A", "F"],
        ["P", "A", "A", "A", "F", "F", "F"],
        ["P", "P", "P", "A", "P", "P", "F"],
        ["P", "P", "A", "P", "P", "A", "F"],
        ["P", "P", "P", "P", "A", "A", "F"],
        ["A", "A", "P", "A", "P", "P", "F"],
        ["A", "A", "A", "A", "P", "A", "F"],
        ["A", "A", "A", "A", "P", "A", "F"],
    ]

    lx = 40
    s.append(f'<rect x="{lx}" y="102" width="18" height="14" rx="3" fill="#0F766E"/>')
    s.append(f'<text x="{lx + 24}" y="113" class="small" style="font-weight:700;">{escape(d["leg"][0])}</text>')
    s.append(f'<rect x="{lx + 145}" y="102" width="18" height="14" rx="3" fill="#F59E0B"/>')
    s.append(f'<text x="{lx + 169}" y="113" class="small" style="font-weight:700;">{escape(d["leg"][1])}</text>')
    s.append(f'<rect x="{lx + 355}" y="102" width="18" height="14" rx="3" fill="#E2E8F0"/>')
    s.append(f'<text x="{lx + 379}" y="113" class="small" style="font-weight:700;">{escape(d["leg"][2])}</text>')

    x0, y0, col_w, row_h = 338, 132, 128, 44
    for j, fw in enumerate(d["frameworks"]):
        cx = x0 + j * col_w
        fill_hdr = "#EFF6FF" if j == 6 else "#F1F5F9"
        stroke_hdr = "#1D4ED8" if j == 6 else "#CBD5E1"
        s.append(f'<rect x="{cx + 3}" y="{y0}" width="{col_w - 6}" height="46" rx="8" fill="{fill_hdr}" stroke="{stroke_hdr}" stroke-width="1.4"/>')
        lines = fw.split("\n")
        s.append(f'<text x="{cx + col_w/2}" y="{y0 + 19}" text-anchor="middle" class="h3">{escape(lines[0])}</text>')
        s.append(f'<text x="{cx + col_w/2}" y="{y0 + 36}" text-anchor="middle" class="cap">{escape(lines[1])}</text>')

    colors = {
        "F": ("#0F766E", "#FFFFFF", d["labels"]["F"]),
        "P": ("#FEF3C7", "#92400E", d["labels"]["P"]),
        "A": ("#F1F5F9", "#64748B", d["labels"]["A"]),
    }

    for i, dim in enumerate(d["dims"]):
        ry = y0 + 54 + i * row_h
        s.append(f'<rect x="40" y="{ry + 2}" width="{x0 - 50}" height="{row_h - 6}" rx="6" fill="#F8FAFC" stroke="#E2E8F0"/>')
        s.append(f'<text x="52" y="{ry + 25}" class="small" style="font-weight:700;fill:#0F172A;">{escape(dim)}</text>')
        for j in range(len(d["frameworks"])):
            cx = x0 + j * col_w
            code = grid[i][j]
            bg, fg, txt = colors[code]
            label = d["labels"]["F_STAR"] if (j == 6 and code == "F") else txt
            s.append(f'<rect x="{cx + 5}" y="{ry + 3}" width="{col_w - 10}" height="{row_h - 8}" rx="6" fill="{bg}" stroke="#CBD5E1" stroke-width="0.9"/>')
            s.append(f'<text x="{cx + col_w/2}" y="{ry + 25}" text-anchor="middle" font-family="{FONT_STACK}" font-size="11" font-weight="700" fill="{fg}">{escape(label)}</text>')

    ty = y0 + 54 + len(d["dims"]) * row_h + 8
    s.append(f'<text x="52" y="{ty + 21}" class="h3">{escape(d["tally_lbl"])}</text>')
    tallies = ["1 / 5 / 6", "1 / 3 / 8", "1 / 4 / 7", "0 / 3 / 9", "2 / 9 / 1", "2 / 4 / 6", "12* / 0 / 0"]
    for j, tal in enumerate(tallies):
        cx = x0 + j * col_w
        s.append(f'<rect x="{cx + 5}" y="{ty + 2}" width="{col_w - 10}" height="28" rx="6" fill="#0F172A"/>')
        s.append(f'<text x="{cx + col_w/2}" y="{ty + 20}" text-anchor="middle" font-family="{FONT_STACK}" font-size="11" font-weight="700" fill="#FFFFFF">{tal}</text>')

    cap = wrap_text(d["cap"], 172)
    s.append(draw_lines(cap, 40, vh - 36, 14, "cap"))
    s.append("</svg>")
    return save_svg("fig6-governance-matrix", "\n".join(s), lang)


FIG7_DATA = {
    "en": dict(
        aria_t="Figure 7. Empirical Evidence Status and Epistemic Verdicts Across Hypotheses H1 to H6",
        aria_d="Horizontal diverging bar chart showing verified evidence counts for H1 through H6.",
        kicker="HYPOTHESIS EVALUATION · SECTION 9",
        title="Figure 7. Evidence Balance & Epistemic Verdicts Across Hypotheses H1–H6",
        subtitle="176 proposition-tag assignments across 134 verified claims (Grade A=37, B=33, C=59, D=5) | Unit: Verified Evidence Row Assignments",
        leg=[("Supports (Right)", "#0F766E"), ("Qualifies (Left)", "#F59E0B"), ("Contradicts (Left)", "#DC2626")],
        leg_note="(Contextual rows noted numerically per row label)",
        rows=[
            ("H1", "Status Bias & Institutional Umbrella", 26, 4, 2, 2, "A:20 B:8 C:6 D:0", "SUPPORTED", "#0F766E"),
            ("H2", "Historical Resistance & Instruments", 15, 7, 1, 4, "A:5 B:4 C:14 D:4", "QUALIFIED", "#B45309"),
            ("H3", "Problem-Sensing vs. Psychometrics", 15, 7, 7, 3, "A:9 B:11 C:10 D:2", "QUALIFIED", "#B45309"),
            ("H4", "AI Dual-Edge (Equalizer vs. Slop)", 18, 4, 0, 0, "A:6 B:8 C:7 D:1", "SUPPORTED", "#0F766E"),
            ("H5", "Compute Divide & Feudalism", 11, 4, 1, 1, "A:0 B:5 C:11 D:1", "QUALIFIED", "#B45309"),
            ("H6", "Two-Stage & Six-Gate Governance", 24, 12, 7, 1, "A:5 B:8 C:29 D:2", "NEEDS TRIAL", "#1D4ED8"),
        ],
        meta_fmt="Assignments={tot} | Grades [{gstr}] | Context={ctx}",
        sup_fmt="+{sup} supports",
        cap="Source: Exact multi-tag tallies from synthesis-matrix.md §1.1 across all 5 verified evidence ledgers (n=134 unique claims, 176 assignments).",
    ),
    "tr": dict(
        aria_t="Şekil 7. Hipotez H1–H6 Arası Ampirik Kanıt Dengesi ve Epistemik Kararlar",
        aria_d="H1 ile H6 arasındaki doğrulanmış kanıt sayılarını gösteren yatay ıraksak çubuk grafik.",
        kicker="HİPOTEZ DEĞERLENDİRMESİ · BÖLÜM 9",
        title="Şekil 7. Hipotez H1–H6 Genelinde Kanıt Dengesi ve Epistemik Kararlar",
        subtitle="134 doğrulanmış kayıttan 176 önerme ataması (Derece A=37, B=33, C=59, D=5) | Birim: Doğrulanmış Kanıt Satırı Ataması",
        leg=[("Destekler (Sağ)", "#0F766E"), ("Nitelendirir (Sol)", "#F59E0B"), ("Çelişir (Sol)", "#DC2626")],
        leg_note="(Bağlamsal satırlar her satır etiketinde sayısal olarak verilir)",
        rows=[
            ("H1", "Statü Yanlılığı & Kurumsal Şemsiye", 26, 4, 2, 2, "A:20 B:8 C:6 D:0", "DESTEKLENDİ", "#0F766E"),
            ("H2", "Tarihsel Direnç & Araçlar", 15, 7, 1, 4, "A:5 B:4 C:14 D:4", "NİTELENDİRİLDİ", "#B45309"),
            ("H3", "Sorun Algısı vs. Psikometri", 15, 7, 7, 3, "A:9 B:11 C:10 D:2", "NİTELENDİRİLDİ", "#B45309"),
            ("H4", "YZ Çifte Keskinliği (Eşitleyici/Çöp)", 18, 4, 0, 0, "A:6 B:8 C:7 D:1", "DESTEKLENDİ", "#0F766E"),
            ("H5", "Hesaplama Uçurumu & Feodalizm", 11, 4, 1, 1, "A:0 B:5 C:11 D:1", "NİTELENDİRİLDİ", "#B45309"),
            ("H6", "İki Aşamalı & Altı Kapılı Yönetişim", 24, 12, 7, 1, "A:5 B:8 C:29 D:2", "DENEME GEREKLİ", "#1D4ED8"),
        ],
        meta_fmt="Atamalar={tot} | Derece [{gstr}] | Bağlam={ctx}",
        sup_fmt="+{sup} destekler",
        cap="Kaynak: Beş doğrulanmış kanıt defterinden synthesis-matrix.md §1.1 kesin çoklu etiket dökümleri (n=134 benzersiz kayıt, 176 atama).",
    ),
}


def fig7_hypotheses_verdicts(lang="en"):
    d = FIG7_DATA[lang]
    vw, vh = 1280, 690
    s = [svg_header(vw, vh, d["aria_t"], d["aria_d"])]
    s.append(f'<text x="40" y="36" class="kicker">{escape(d["kicker"])}</text>')
    s.append(f'<text x="40" y="64" class="title">{escape(d["title"])}</text>')
    s.append(f'<text x="40" y="86" class="subtitle">{escape(d["subtitle"])}</text>')

    lx = 40
    for k, (lbl, col) in enumerate(d["leg"]):
        s.append(f'<rect x="{lx + k*180}" y="102" width="16" height="14" rx="3" fill="{col}"/>')
        s.append(f'<text x="{lx + k*180 + 22}" y="113" class="small" style="font-weight:700;">{escape(lbl)}</text>')
    s.append(f'<text x="{lx + 545}" y="113" class="cap">{escape(d["leg_note"])}</text>')

    x_zero, scale, y0, rh = 670, 10.5, 152, 76
    s.append(f'<line x1="{x_zero}" y1="{y0 - 15}" x2="{x_zero}" y2="{y0 + 6*rh - 10}" stroke="#0F172A" stroke-width="2"/>')
    for tick in (-20, -10, 0, 10, 20, 30):
        tx = x_zero + tick * scale
        s.append(f'<line x1="{tx}" y1="{y0 - 10}" x2="{tx}" y2="{y0 + 6*rh - 10}" stroke="#E2E8F0" stroke-width="1"/>')
        s.append(f'<text x="{tx}" y="{y0 + 6*rh + 8}" text-anchor="middle" class="cap">{abs(tick)}</text>')

    for idx, (hid, htitle, sup, qual, con, ctx, gstr, verd, vcol) in enumerate(d["rows"]):
        y = y0 + idx * rh
        s.append(f'<rect x="40" y="{y}" width="1200" height="62" rx="10" fill="#F8FAFC" stroke="#E2E8F0"/>')
        s.append(f'<text x="56" y="{y + 24}" class="h2">{hid}: {escape(htitle)}</text>')
        meta_line = d["meta_fmt"].format(tot=sup + qual + con + ctx, gstr=gstr, ctx=ctx)
        s.append(f'<text x="56" y="{y + 44}" class="cap">{escape(meta_line)}</text>')

        w_q, w_c = qual * scale, con * scale
        if w_q > 0:
            s.append(f'<rect x="{x_zero - w_q}" y="{y + 18}" width="{w_q}" height="24" fill="#F59E0B"/>')
        if w_c > 0:
            s.append(f'<rect x="{x_zero - w_q - w_c}" y="{y + 18}" width="{w_c}" height="24" fill="#DC2626"/>')
        if qual + con > 0:
            s.append(f'<text x="{x_zero - w_q - w_c - 8}" y="{y + 34}" text-anchor="end" class="small" style="font-weight:700;fill:#991B1B;">-{qual+con} (Q:{qual}, C:{con})</text>')

        w_s = sup * scale
        s.append(f'<rect x="{x_zero}" y="{y + 18}" width="{w_s}" height="24" fill="#0F766E"/>')
        sup_lbl = d["sup_fmt"].format(sup=sup)
        s.append(f'<text x="{x_zero + w_s + 8}" y="{y + 34}" class="small" style="font-weight:700;fill:#0F766E;">{escape(sup_lbl)}</text>')

        s.append(f'<rect x="1080" y="{y + 16}" width="144" height="28" rx="14" fill="{vcol}"/>')
        s.append(f'<text x="1152" y="{y + 34}" text-anchor="middle" font-family="{FONT_STACK}" font-size="11" font-weight="700" fill="#FFFFFF">{escape(verd)}</text>')

    s.append(f'<text x="40" y="{vh - 18}" class="cap">{escape(d["cap"])}</text>')
    s.append("</svg>")
    return save_svg("fig7-hypotheses-verdicts", "\n".join(s), lang)


FIG8_DATA = {
    "en": dict(
        aria_t="Figure 8. Structural Bifurcation: Neo-Academic Feudalism versus Sovereign Open Science",
        aria_d="Two-branch system diagram contrasting Neo-Academic Feudalism against Sovereign Open Science.",
        kicker="STRATEGIC TRAJECTORY · SECTION 11",
        title="Figure 8. Structural Bifurcation: Neo-Academic Feudalism vs. Sovereign Open Science",
        subtitle="Author systemic synthesis of 2023–2026 empirical trends [besiroglu-2024; kapoor-2024; seger-2023; deepseek-2025; leanfro-2026; tao-2026] | Scope: Paths",
        inf_h="2026 Inflection Point",
        inf_b="AI lowers drafting cost while compute & formal-proof scale surge (17M lines Lean; 81% industry ML share).",
        pa_pill="PATH A: NEO-ACADEMIC FEUDALISM", pa_w=270,
        path_a=[
            ("1. Closed Compute & Model Monopoly", "Frontier RL & verification run behind private APIs ($6M+ training; 5x GPU gap); academia sidelined to 10% [besiroglu-2024]."),
            ("2. Entrenched Pedigree & Slop Flood", "Corporate outputs chase benchmarks [tao-2026] while AI-modified reviews (16.9%) & monocultures erode peer review."),
            ("3. Marginalization of Outsiders", "Non-elite problem-solvers face APC fees, English rejection penalties (38.1%), and sycophancy traps without verification."),
        ],
        pb_pill="PATH B: SOVEREIGN OPEN SCIENCE", pb_w=275,
        path_b=[
            ("1. Tiered Compute & Open Commons", "Distilled math/symbolic utilities (1.5B class) + public compute; frontier dual-use gated with synthesis screening."),
            ("2. Six-Gate Methodological Discipline", "Automated Stage 0 + pluralist demarcation + anti-sycophancy Simulated Dimension red-teaming (untested spec)."),
            ("3. Formal & Observational Inclusion", "Credential-blind triage + Anti-Humiliation norms empower formal, computational, and calibrated inquiry."),
        ],
        cap="Source: Author governance bifurcation synthesis grounded in [@besiroglu-2024-compute-divide; @kapoor-2024-open-foundation; @seger-2023-open-sourcing-models; @deepseek-2025-r1-reasoning; @leanfro-2026-rh-verification; @tao-2026-misalignment-math].",
    ),
    "tr": dict(
        aria_t="Şekil 8. Yapısal Çatallanma: Yeni Akademik Feodalizme Karşı Egemen Açık Bilim",
        aria_d="Yeni Akademik Feodalizmi Egemen Açık Bilim ile karşılaştıran iki kollu sistem diyagramı.",
        kicker="STRATEJİK YÖRÜNGE · BÖLÜM 11",
        title="Şekil 8. Yapısal Çatallanma: Yeni Akademik Feodalizm vs. Egemen Açık Bilim",
        subtitle="2023–2026 ampirik eğilimlerinin sistemik sentezi [besiroglu-2024; kapoor-2024; seger-2023; deepseek-2025; leanfro-2026; tao-2026] | Yollar",
        inf_h="2026 Kırılma Noktası",
        inf_b="YZ yazım maliyetini düşürürken hesaplama ve biçimsel kanıt ölçeği sıçramakta (17M Lean satırı; %81 endüstri payı).",
        pa_pill="YOL A: YENİ AKADEMİK FEODALİZM", pa_w=282,
        path_a=[
            ("1. Kapalı Hesaplama & Model Tekeli", "Öncü RL & doğrulama özel API arkasında ($6M+ eğitim; 5x GPU); akademi %10 paya geriler [besiroglu-2024]."),
            ("2. Kemikleşen Soyağacı & Çöp Akını", "Şirketler kıyaslama kovalarken [tao-2026], YZ müdahaleli hakemlik (%16.9) ve tek kültür değerlendirmeyi aşındırır."),
            ("3. Çevrenin Dışlanması", "Seçkin dışı düşünürler APC ücreti, İngilizce ret cezası (%38.1) ve dalkavukluk tuzaklarıyla karşılaşır."),
        ],
        pb_pill="YOL B: AÇIK BİLİM EGEMENLİĞİ", pb_w=282,
        path_b=[
            ("1. Katmanlı Hesaplama & Açık Müşterek", "Damıtık matematik/sembolik araçlar (1.5B) + kamusal hesaplama; öncü çift kullanım sentez taramasıyla kapılanır."),
            ("2. Altı Kapılı Yöntemsel Disiplin", "Otomatik Aşama 0 + çoğulcu sınır çizimi + dalkavukluk karşıtı Simüle Boyut testi (sınanmamış şartname)."),
            ("3. Biçimsel & Gözlemsel Kapsama", "Unvandan bağımsız triyaj + Aşağılamasız normlar biçimsel, hesaplamalı ve kalibre araştırmayı güçlendirir."),
        ],
        cap="Kaynak: [@besiroglu-2024-compute-divide; @kapoor-2024-open-foundation; @seger-2023-open-sourcing-models; @deepseek-2025-r1-reasoning; @leanfro-2026-rh-verification; @tao-2026-misalignment-math] temelli yazar sentezi.",
    ),
}


def fig8_two_futures_bifurcation(lang="en"):
    d = FIG8_DATA[lang]
    vw, vh = 1200, 695
    s = [svg_header(vw, vh, d["aria_t"], d["aria_d"])]
    s.append(f'<text x="40" y="38" class="kicker">{escape(d["kicker"])}</text>')
    s.append(f'<text x="40" y="66" class="title">{escape(d["title"])}</text>')
    s.append(f'<text x="40" y="88" class="subtitle">{escape(d["subtitle"])}</text>')

    s.append('<rect x="40" y="265" width="240" height="140" rx="14" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="2.2"/>')
    s.append(f'<text x="160" y="295" text-anchor="middle" class="h2" style="fill:#1D4ED8;">{escape(d["inf_h"])}</text>')
    s.append(draw_lines(wrap_text(d["inf_b"], 30), 160, 320, 16, "small", 'text-anchor="middle"'))

    s.append('<rect x="360" y="120" width="800" height="215" rx="14" fill="#FEF2F2" stroke="#B91C1C" stroke-width="2"/>')
    s.append(f'<rect x="380" y="136" width="{d["pa_w"]}" height="24" rx="12" fill="#B91C1C"/>')
    s.append(f'<text x="{380 + d["pa_w"]/2}" y="152" text-anchor="middle" font-family="{FONT_STACK}" font-size="11" font-weight="700" fill="#FFFFFF">{escape(d["pa_pill"])}</text>')
    ax = 380
    for pt, pd in d["path_a"]:
        s.append(f'<rect x="{ax}" y="174" width="244" height="142" rx="10" fill="#FFFFFF" stroke="#FCA5A5" stroke-width="1.3"/>')
        s.append(draw_lines(wrap_text(pt, 25), ax + 12, 195, 16, "h3", 'style="fill:#991B1B;"'))
        s.append(draw_lines(wrap_text(pd, 32), ax + 12, 236, 16, "small"))
        ax += 258

    s.append('<rect x="360" y="365" width="800" height="235" rx="14" fill="#ECFDF5" stroke="#0F766E" stroke-width="2"/>')
    s.append(f'<rect x="380" y="381" width="{d["pb_w"]}" height="24" rx="12" fill="#0F766E"/>')
    s.append(f'<text x="{380 + d["pb_w"]/2}" y="397" text-anchor="middle" font-family="{FONT_STACK}" font-size="11" font-weight="700" fill="#FFFFFF">{escape(d["pb_pill"])}</text>')
    bx = 380
    for pt, pd in d["path_b"]:
        s.append(f'<rect x="{bx}" y="421" width="244" height="158" rx="10" fill="#FFFFFF" stroke="#5EEAD4" stroke-width="1.3"/>')
        s.append(draw_lines(wrap_text(pt, 25), bx + 12, 442, 16, "h3", 'style="fill:#0F766E;"'))
        s.append(draw_lines(wrap_text(pd, 32), bx + 12, 483, 16, "small"))
        bx += 258

    s.append('<path d="M 280 310 C 315 310, 320 225, 358 225" fill="none" stroke="#B91C1C" stroke-width="3" marker-end="url(#arrowRed)"/>')
    s.append('<path d="M 280 360 C 315 360, 320 480, 358 480" fill="none" stroke="#0F766E" stroke-width="3" marker-end="url(#arrowTeal)"/>')

    cap8 = wrap_text(d["cap"], 155)
    s.append(draw_lines(cap8, 40, vh - 36, 14, "cap"))
    s.append("</svg>")
    return save_svg("fig8-two-futures-bifurcation", "\n".join(s), lang)


def export_highres_pngs(svg_dims):
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    if not chrome:
        raise RuntimeError("google-chrome / chromium not found for PNG visual QA export.")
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
    specs = [
        (fig1_demarcation_architecture, 1160, 700),
        (fig2_historical_revolutions, 1240, 725),
        (fig3_gatekeeping_evidence, 1280, 770),
        (fig4_simulated_dimension, 1200, 680),
        (fig5_six_gates_pipeline, 1280, 680),
        (fig6_governance_matrix, 1280, 815),
        (fig7_hypotheses_verdicts, 1280, 690),
        (fig8_two_futures_bifurcation, 1200, 695),
    ]
    svg_dims = [(fn(lang), vw, vh) for lang in ("en", "tr") for fn, vw, vh in specs]
    pngs = export_highres_pngs(svg_dims)
    print(f"Regenerated {len(svg_dims)} pure-vector SVGs (EN+TR) and {len(pngs)} 2x HiDPI PNGs.")


if __name__ == "__main__":
    main()
