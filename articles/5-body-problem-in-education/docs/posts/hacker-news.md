---
platform: "Hacker News"
title: "The Five-Body Problem of Schooling: Homework and Assessment Load (Preprint)"
title_length: 75
target_url: "https://github.com/polatdalkiran/hpd-articles/blob/main/articles/5-body-problem-in-education/article.en.md"
version: "2.3.0-preprint"
date: "22.12.2026"
doi_note: "Unassigned yet — links directly to public GitHub manuscript and open research artifacts"
---

# Hacker News Submission Draft

**Title (75 chars, plain factual):**  
`The Five-Body Problem of Schooling: Homework and Assessment Load (Preprint)`

**Target URL:**  
`https://github.com/polatdalkiran/hpd-articles/blob/main/articles/5-body-problem-in-education/article.en.md`

---

## Author First Comment

Hi HN—I wrote this open-access, diagnosis-only preprint (`v2.3.0-preprint`, CC BY 4.0) to stress-test a set of 26 propositions about homework and assessment strain across five connected actors: institutions responsible for national education (national education authorities/departments), schools, teachers, parents, and students.

**Scope & positionality:** None of the 26 propositions claims universal truth. Each originated as an inference from my own life-cycle observations in Türkiye, tested here against international data to examine cross-national parallels and spark culturally grounded follow-up research. If you read it, **start with Section 14 (Conclusion and Future Research Agenda)** and Table 9 rather than reading sequentially from page 1.

**Motivation & arithmetic:** Assigning 10 test items a day to 100 pupils (5 classes × 20) takes minutes; checking them at 10 seconds per item takes 13.9 hours/week. Across 27 OECD systems in TALIS 2024, full-time lower-secondary teachers averaged 4.6 hours/week marking (about one-third of that scenario load, or 3.3 seconds/item). The paper asks who absorbs the rest—and models the interaction as a single-item inspection game with a hard capacity ceiling (`q̄ = min(1, C / (N · n · τ))`) plus a linear coupling matrix (`x_{t+1} = J x_t + z_t`).

**Method & evidence:**
- Structured rapid scoping review (baseline 22 Nov 2026; audit 15 Dec 2026): **275 sources** (115 full-text, 95 abstract-only, 65 metadata-only that are never cited) and **320 verbatim quote-verified evidence rows**.
- National indicators across 9 core systems (US, England, France, China, South Korea, Japan, Norway, Switzerland, Türkiye) and 3 contrasts (Finland, Germany, Singapore).
- Separate primary social corpus: **18,695 public posts** (Bluesky Nov 2024–Oct 2026 across 8 languages + English Hacker News & Stack Exchange), **2,328 sampled**, **723 coded complaints**, **419 double-coded** by two AI models (no human coders; `κ = 0.68` relevance, `κ = 0.76` complaint stance).

**Results:** 0 of 26 propositions held completely—11 partly supported, 6 contested, 0 contradicted, 9 untested. Highlights:
- Marking stress (40.3% OECD TALIS 2024) sits behind administrative work (51.7%) and parents' concerns (41.6%).
- Multi-day feedback delay averaged `0.002` (95% CI `[-0.05, 0.05]`) across 38 college classes.
- US teen ChatGPT schoolwork use doubled from 13% (2023) to 26% (2024); in a math field trial, unguarded AI raised practice scores (+48%) and lowered unassisted exam scores (-17%), while a safeguarded tutor avoided the drop.
- Parental homework help shows `r = -0.15` across 448 studies, heavily shaped by reverse causation when struggling pupils trigger controlling help.

**Trade-offs, limitations & competing interest:**
- Rapid scoping review, not a registered PRISMA systematic review; some portals (OECD full PDFs, RAND, Gallup) blocked automated access.
- Formal model has zero fitted classroom parameters, so whether systems escalate (`r(J) > 1`) or sit in a chronically strained steady state (`r(J) < 1`) remains unmeasured.
- Social-corpus coding used two LLMs from the same vendor family without human validation; only English search queries explicitly named marking (7.2% share), and actor pairs co-occurred in just 0–13 posts per pair.
- I am building UnTrap (a student metacognition/homework workflow tool), disclosed as a material competing interest; the paper recommends zero policy, teaching, or software fixes.

All open manifests, quote-verified JSONL logs, model files, and vector SVGs live under `articles/5-body-problem-in-education/` in https://github.com/polatdalkiran/hpd-articles/. Feedback on the model assumptions, citation audit, or Section 14's proposed five-actor survey design is very welcome.
