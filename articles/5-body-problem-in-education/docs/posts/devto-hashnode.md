---
title: "Testing a Five-Body Model of School Homework and Assessment Load Against 275 Studies"
published: false
description: "Assigning homework takes minutes; inspecting it for 100 pupils takes 13.9 h/week vs. the 4.6 h OECD TALIS 2024 mean. A diagnosis-only audit of 26 propositions."
tags: ["research", "systems", "ai", "education"]
canonical_url: "https://github.com/polatdalkiran/hpd-articles/blob/main/articles/5-body-problem-in-education/article.en.md"
cover_image: "EXPORT_FROM_docs/figures/fig2-feasibility-en.svg"
---

*Metadata note: Preprint `v2.3.0-preprint` (22.12.2026), CC BY 4.0, H.P. Dalkıran. DOI is unassigned yet; canonical URL points to the public GitHub repository (`https://github.com/polatdalkiran/hpd-articles/`). Export a PNG from `docs/figures/fig2-feasibility-en.svg` before setting `cover_image` on Dev.to or Hashnode.*

> **Reading guide:** You do not need to read the full manuscript front to back. Start at **Section 14 (Conclusion and Future Research Agenda)** for the core findings and Table 9's research roadmap, then dip into Sections 2–13 as needed.

> **Scope note:** None of the 26 propositions in this study is claimed to be universally experienced or universally established. Each began as an inference from my own life-cycle observations, rooted initially in **Türkiye**, tested against international data to examine cross-national reflections and spark culturally and regionally grounded follow-up research. This work is strictly diagnosis-only and recommends no policy, teaching, or software fixes.

---

## The Verification-Cost Arithmetic

Start with a simple desk-level calculation. Suppose a teacher runs `K_cls = 5` classes of `M_pup = 20` pupils (`N = 100` total) and assigns `Q_day = 10` test items per pupil daily (`n = 50` weekly). Spending `τ = 10` seconds per item requires:

$$W = N \cdot n \cdot \tau = 100 \times 50 \times 10 = 50{,}000\text{ s/week} \approx 13.9\text{ h/week}.$$

Across 27 OECD systems in TALIS 2024, full-time lower-secondary teachers averaged **`C = 4.6` hours a week** (`16,560 s`) marking inside a 41.0-hour working week.

Comparing the two produces an utilization ratio of **`u = W / C = 3.02`**. At 10 seconds per check, the teacher can cover at most **`q̄ = min(1, C / W) = 0.33`**—roughly one item in three. Dividing 4.6 hours across 5,000 weekly items leaves 3.3 seconds per item.

Those numbers are **scenario arithmetic**, not a claim that every teacher faces 5,000 items a week. Either typical teachers assign far fewer items, or actual checking runs faster and shallower than 10 seconds per answer.

## A Five-Body Inspection Game

The five-body framing follows that checking cost across five linked actors: **institutions responsible for national education** (national education authorities, federal or state departments, and statutory agencies), **schools**, **teachers**, **parents**, and **students**.

Model one item as a single-shot inspection game (`Section 3` of the preprint):

- The **student** picks honest work (effort cost `c`, discounted learning benefit `V(Δ_f) = A_r / (1 + κΔ_f)`) or a shortcut (effort cost `c_a`, expected penalty `dF` if checked and caught). Net temptation to shirk: `g = (c - c_a) - V(Δ_f)`.
- The **teacher** picks check (cost `k`, benefit `dB` when catching a shortcut) or skip (loss `L` if unworked submissions slip through), subject to the hard ceiling `q ≤ q̄`.

Two regimes follow:

1. **Unconstrained mixed equilibrium (`q* ≤ q̄`):** Random checking (`q* = g / (dF)`) keeps shirking at `s* = k / (dB)`.
2. **Capacity trap (`q* > q̄`):** When the checking rate required to deter shortcuts exceeds weekly capacity, shirking strictly dominates (`s = 1`). Teachers check up to their ceiling (`q = q̄`) if `dB > k`, or stop checking (`q = 0`) if `dB ≤ k`.

Generative AI hits both ends of `q*`: it pushes shortcut effort cost `c_a` down while reducing detection odds `d`. In a field experiment with nearly 1,000 high-school math students (Bastani et al., 2025), unguarded chatbot use lifted practice scores by **+48%**, then dragged unassisted exam scores **-17%** below peers who never used it. A safeguarded tutor largely prevented that drop.

## Empirical Scorecard Across 275 Sources

To test all 26 propositions without cherry-picking, I combined:
- A structured rapid scoping review (22 Nov 2026 baseline; 15 Dec 2026 audit): **275 sources** (115 full-text, 95 abstract-only, 65 metadata-only—metadata-only never cited), **320 quote-verified evidence rows**.
- National indicators across **9 core systems** (US, England/GB, France, China, South Korea, Japan, Norway, Switzerland, Türkiye) and **3 contrasts** (Finland, Germany, Singapore).
- A **separate** primary social-media corpus: **18,695 public posts** (Bluesky Nov 2024–Oct 2026 across 8 languages + English Hacker News & Stack Exchange), **2,328 sampled**, **723 coded complaints**, **419 double-coded** by two AI models (no human coders; `κ = 0.68` relevance, `κ = 0.76` complaint stance).

Result across the 26 propositions:
- **0** supported in full
- **11** partly supported
- **6** contested
- **0** contradicted
- **9** untested (`T3, T4, S4, S6, P1, P6, K1, M1, X1`)

### Where the Evidence Bites

| Domain | Verified Evidence | What Breaks the Simple Story |
|---|---|---|
| **Teachers** | OECD TALIS 2024: **4.6 h/week** marking; **40.3%** marking stress. England Wave 4 (2025): **38%** too much marking. | Admin stress leads (**51.7%** OECD; **71%** England). Japan works **55.1 h/week** yet reports above-average job satisfaction. |
| **Students & AI** | US teens using ChatGPT for schoolwork: **13% → 26%** (2023–2024); **10%** all/most in autumn 2025. Rutgers homework-exam gap rose **14% → 55%** (2008–2017). | Multi-day feedback delay averaged **`0.002`** across 38 college classes (Fyfe et al., 2021). Smartphone effect explains **~1%–3%** of variance. |
| **Parents** | 448 studies: homework help `r = -0.15` with grades. UK Parentkind (2024): **~1 in 3** report arguments, **70%** say homework is useful. | Longitudinal tracking (Germany `n = 2,830`, US child fixed effects) points to reverse causation: struggling pupils draw controlling help. |
| **Schools & Authorities** | 49 qualitative studies: high-stakes testing narrows teaching. **71%** of US districts cut non-tested subjects (2006 survey). | NCLB also coincided with **`+0.22 SD`** grade-4 math gains (null reading). No evidence in the library links scores to foreign-investor decisions. |
| **Social Corpus** | Teacher themes **28.9%**, student **23.2%**, parent **17.6%**, national education authorities **16.7%**, schools **16.3%** (of 723 coded complaints). | Marking (**7.2%**) appeared explicitly only in English queries. Any two bodies co-occurred in just **0–13 posts per pair**. |

## Limitations & Transparency

- **Rapid scoping review, not PRISMA:** Single screening pass; several portals (OECD full PDFs, RAND, Gallup) blocked automated access, so some figures come from national institute or press extracts and are labeled accordingly.
- **Unfitted system model:** `x_{t+1} = J x_t + z_t` has no measured parameters. Real systems might escalate (`r(J) > 1`) or plateau in a chronically strained steady state (`r(J) < 1`).
- **Automated social coding:** Two AI models from one vendor family coded posts without human review. Counts describe sampled queries, not public prevalence.
- **Competing interest:** I am developing UnTrap, a student metacognition and homework workflow tool. Keeping the manuscript strictly diagnosis-only prevents software advocacy.

## Where Future Scientists Should Look Next (Section 14)

Table 9 of the preprint maps the **9 untested propositions** into five priorities:
1. **New interdisciplinary fields:** multi-body educational systems science, verification-cost economics, household-classroom spillover research, institutional ethnography inside national education authorities, and AI-era assessment deterrence.
2. **New metrics:** time-motion per-item checking (`τ`), reteaching-displacement minutes, cognitive-tracking error rates, pupil perceived-audit probability (`q̂`), post-work homework friction, audited private-vs-public grade drift, and empirical `J` / `r(J)`.
3. **Open puzzles:** separating reverse causation in parental control, isolating daily homework overload from exam-grading errors, separating credential competition from policy mandates, mapping internal incentives inside national education authorities, and testing stability (`r(J)`).
4. **Refined, falsifiable sub-propositions** tailored across cultures and governance systems.
5. **Synchronized five-actor longitudinal surveys** linking officials, principals, teachers, parents, and students inside identical schools and terms.

Read the full open-access preprint and inspect the open logs (`research/sources/`, `research/evidence/`, `docs/figures/*.svg`):  
<https://github.com/polatdalkiran/hpd-articles/blob/main/articles/5-body-problem-in-education/article.en.md>

*If you had to run one linked measurement study next semester—linking just two adjacent groups—which pair would yield the cleanest causal test?*
