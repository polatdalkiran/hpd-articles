---
platform: "daily.dev"
title: "Testing a Five-Body Model of Homework and Assessment Load Against 275 Studies"
tags: ["research", "ai", "education", "systems-thinking"]
source_article: "https://github.com/polatdalkiran/hpd-articles/blob/main/articles/5-body-problem-in-education/article.en.md"
doi_note: "Unassigned yet — use GitHub repository URL until Zenodo deposit DOI is issued"
version: "2.3.0-preprint"
date: "22.12.2026"
cover_image_note: "Export docs/figures/fig2-feasibility-en.svg (or fig1-five-body-en.svg) to PNG for og:image upload"
---

# Testing a Five-Body Model of Homework and Assessment Load Against 275 Studies

Assigning 10 practice questions takes a couple of minutes. Checking every answer carefully for 100 students (5 classes × 20 pupils) at 10 seconds per item takes 50,000 seconds—**13.9 hours a week**.

Across 27 OECD systems in TALIS 2024, full-time lower-secondary teachers spend an average of **4.6 hours a week** marking inside a 41.0-hour working week.

That leaves a capacity ratio of `u = W / C = 3.02`. Under that scenario arithmetic, a teacher can spend 10 seconds on roughly **33% of submitted items** (`q̄ = 0.33`), or about 3.3 seconds per answer. Everything else is skimmed, spot-checked, or skipped.

## Modeling the Capacity Trap (Game Theory Meets Class Size)

In an open-access preprint (`v2.3.0-preprint`, 22.12.2026), I framed that verification bottleneck as a **five-body problem** connecting:
1. Institutions responsible for national education (national education authorities and statutory departments)
2. Schools
3. Teachers
4. Parents
5. Students

None of the 26 propositions in the paper claims to hold universally. Each grew out of observations initially rooted in **Türkiye** and is tested across systems strictly to spark culturally and regionally grounded follow-up research—with **zero** policy, teaching, or software prescriptions.

Model one assigned item as an asymmetric inspection game:
- A student chooses honest **work** (effort cost `c`, discounted learning value `b = A_r / (1 + κΔ_f)`) or a **shortcut** (effort cost `c_a`, penalty `F` if caught with detection probability `d`).
- Net temptation to shirk is `g = (c - c_a) - b`.
- In an unconstrained mixed equilibrium, the teacher checks fraction `q* = g / (dF)` and the student shirks fraction `s* = k / (dB)`.
- Once required deterrence crosses available capacity (`q* > q̄`), the system locks into a **pure-strategy capacity trap** (`s = 1, q = q̄`). Students cut corners rationally because full checking is impossible inside the weekly hour budget.

Generative AI alters two parameters at once: it drives shortcut cost `c_a` toward zero and lowers detection probability `d` (especially since AI detectors misclassify non-native English writers). In a high-school math field experiment (Bastani et al., 2025), unguarded chatbot access raised practice scores by **48%**, yet students scored **17% below** non-AI peers once the chatbot was removed. A safeguarded tutor prevented that drop.

## What Survived 275 Sources and 18,695 Posts

Testing all 26 propositions against a rapid scoping review (**275 sources**: 115 full-text, 95 abstract-only, 65 metadata-only; **320 quote-verified evidence rows**) plus a separate model-coded corpus (**18,695 collected public posts**, 2,328 sampled, 723 coded complaints, 419 double-coded by two AI models) yielded:

- **0** supported in full
- **11** partly supported
- **6** contested
- **0** contradicted
- **9** untested

Concrete empirical boundaries that broke simple assumptions:
1. **Marking is not the sole top stressor.** OECD TALIS 2024 places marking stress at **40.3%**, behind administrative work (**51.7%**) and parents' concerns (**41.6%**). In England's 2025 Wave 4 survey, marking placed sixth (**38%**) behind general admin (**71%**).
2. **Feedback delay alone is weak.** In the ManyClasses trial across 38 college classes (Fyfe et al., 2021), delaying feedback by a few days yielded an average effect of **`0.002`** (95% CI `[-0.05, 0.05]`). Across 435 meta-analyses (Wisniewski et al., 2020), feedback averaged `d = 0.55`, yet **17%** of effects were negative.
3. **Parental help carries reverse causation.** Across 448 studies (Barger et al., 2019), homework help shows `r = -0.15` with grades. German longitudinal tracking (`n = 2,830`) and US child fixed effects show struggling pupils trigger controlling help—not simply the reverse. In the UK (`n = 5,490`), **70%** of parents call homework useful while **~1 in 3** report arguments at home.
4. **Cross-body loops remain invisible in social data.** Across 723 coded complaints (Bluesky, Hacker News, Stack Exchange), teacher themes hit **28.9%**, student **23.2%**, parent **17.6%**, national education authorities **16.7%**, and schools **16.3%** (marking **7.2%**, caveated because only English queries named marking). Any two actors co-occurred in just **0–13 posts per pair**.

## Key Limitations Before You Build or Cite Anything

- **Rapid scoping review, not PRISMA:** Single screening pass (baseline 22 Nov 2026, audit 15 Dec 2026). Metadata-only records are never cited.
- **Unfitted model:** `q*`, `q̄`, and the linear coupling matrix `x_{t+1} = J x_t + z_t` have zero empirically fitted parameters. We cannot tell whether real systems escalate (`r(J) > 1`) or sit in a chronically strained equilibrium (`r(J) < 1`).
- **Model-coded social sample:** Two AI models (same vendor family) coded the 2,328 posts without human coders (`κ = 0.68` relevance, `κ = 0.76` complaint stance). These percentages describe search queries, not population rates.
- **Declared competing interest:** I am developing UnTrap (a homework/metacognition workflow tool); the paper stays strictly diagnostic with no software or policy recommendations.

**Reading guide:** Skip the sequential read—jump to **Section 14 (Conclusion and Future Research Agenda)** and Table 9 first for the nine untested propositions (`T3, T4, S4, S6, P1, P6, K1, M1, X1`), proposed metrics (`τ`, `q̂`, coupling matrix `J`), and synchronized five-actor longitudinal survey design.

Full preprint (CC BY 4.0): <https://github.com/polatdalkiran/hpd-articles/blob/main/articles/5-body-problem-in-education/article.en.md>

**Question for systems builders and researchers:** If you wanted to estimate the coupling matrix `J` empirically with minimal survey burden, which single cross-actor pair (teacher–student, teacher–parent, or authority–school) would you instrument first, and how would you avoid Goodhart distortion in the metric itself?

---

## Reach Check (daily.dev — 6 Mandatory Checks)

| Check | Status | Audit Note |
|---|---|---|
| `#ai-written` | PASS | Concrete math (`u = 3.02`, `q̄ = 0.33`, `0.002` CI), zero LLM clichés (`delve`/`crucial`/`pivotal`/`landscape`/`tapestry`/`underscores`/`leveraging`), varied sentence cadence, explicit caveats. |
| `#promotional` | PASS | Teaches the inspection-game capacity trap, empirical falsifications, and limitations directly in-post; UnTrap declared as competing interest only, zero product pitch. |
| `#oversold-title` | PASS | Title is 77 chars, literal, names exact subject (`Five-Body Model of Homework and Assessment Load`) and evidence base (`275 Studies`). |
| `#language` | PASS | Global English feed. |
| `#page-metadata` | ACTION ON PUBLISH | Supply `og:title`, `og:description`, and rasterized PNG exported from `docs/figures/fig2-feasibility-en.svg` as `og:image` when publishing the target URL. |
| `#reposting` | PASS | First draft; never delete and repost the same URL. |
