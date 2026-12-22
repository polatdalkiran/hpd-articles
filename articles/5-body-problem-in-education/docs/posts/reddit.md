---
platform: "Reddit"
version: "2.3.0-preprint"
date: "22.12.2026"
doi_note: "Unassigned yet — use GitHub repository URL until Zenodo DOI is assigned"
suggested_subreddits: ["r/education", "r/Science", "r/Teachers", "r/sociology", "r/complexsystems"]
---

# Reddit Post Drafts

## Variant A — `r/education` / `r/sociology` / `r/complexsystems`

**Title:** `[D] Open-access preprint testing a "five-body problem" model of school homework and assessment load against 275 sources and 18,695 posts`

**Body:**

I recently finished a diagnosis-only preprint (`v2.3.0-preprint`, CC BY 4.0) examining how the uneven time cost of homework and assessment verification moves across five connected groups: **institutions responsible for national education** (national education authorities and departments), **schools**, **teachers**, **parents**, and **students**.

**Scope note:** None of the 26 propositions in the paper claims to hold universally. Each originated from my own life-cycle observations rooted initially in Türkiye, and the paper tests them against cross-national data to see where patterns repeat, bend, or remain unmeasured—aiming to spark culturally and regionally grounded follow-up research.

**Reading guide:** Because the manuscript is long and includes formal modeling, **start with Section 14 (Conclusion and Future Research Agenda)** and Table 9 first, then read Sections 2–13 as needed.

**Core problem:**
In a simple baseline scenario (5 classes × 20 pupils = 100 pupils, 10 test items/day, 10 seconds per check), full checking requires **13.9 hours/week**. Across 27 OECD systems in TALIS 2024, full-time lower-secondary teachers averaged **4.6 hours/week** marking (roughly one-third of that scenario, or 3.3 seconds/item). The model treats each exercise as an inspection game where exceeding feasible capacity (`q̄ < q*`) traps both sides in shallow checks and shortcuts—amplified when generative AI cuts shortcut effort and detection odds.

**Method:**
- Structured rapid scoping review (baseline 22 Nov 2026; audit 15 Dec 2026): **275 sources** (115 full-text, 95 abstract-only, 65 metadata-only never cited), **320 quote-verified evidence rows**.
- Comparative indicators across 9 core systems (US, England, France, China, South Korea, Japan, Norway, Switzerland, Türkiye) and 3 contrasts (Finland, Germany, Singapore).
- Separate primary social corpus: **18,695 public posts** (Bluesky Nov 2024–Oct 2026 across 8 languages + English Hacker News & Stack Exchange), **2,328 sampled**, **723 coded complaints**, **419 double-coded** by two AI models (`κ = 0.68` relevance, `κ = 0.76` complaint stance; no human coders).

**Headline findings (26 propositions):**
- **0** supported in full | **11** partly supported | **6** contested | **0** contradicted | **9** untested (`T3, T4, S4, S6, P1, P6, K1, M1, X1`).
- Marking stress (40.3% OECD TALIS 2024) ranks behind administrative work (51.7%) and parents' concerns (41.6%). England Wave 4 (2025): admin 71% vs. marking 38%.
- Multi-day feedback delay averaged `0.002` across 38 college classes; across 435 meta-analyses, feedback averaged `d = 0.55` with 17% negative effects.
- US teen ChatGPT schoolwork use doubled from 13% (2023) to 26% (2024); in a math field trial, unguarded AI lifted practice (+48%) yet cut unassisted exam scores (-17%), while a safeguarded tutor prevented the drop.
- Parental homework help shows `r = -0.15` across 448 studies, shaped substantially by reverse causation when struggling pupils draw controlling help.

**Limitations & disclosure:**
- Rapid scoping review (not pre-registered PRISMA); unfitted linear coupling model (`r(J)` unknown); model-coded social sample (only English queries named marking, and actor pairs co-occurred in 0–13 posts per pair).
- Competing interest: I am developing UnTrap (a homework/metacognition workflow tool); the paper recommends zero policy, teaching, or software fixes.

**Open manuscript & artifacts (CC BY 4.0, DOI unassigned yet):**  
<https://github.com/polatdalkiran/hpd-articles/blob/main/articles/5-body-problem-in-education/article.en.md>

Would love critique from educators, methodologists, and comparative researchers—especially on Section 14's proposed five-actor longitudinal survey design.

---

## Variant B — `r/Teachers` (Short, Non-Promotional Discussion Framing)

**Title:** `Checking 10 questions/day × 100 students at 10s each = 13.9 hrs/week vs. the 4.6 hr OECD TALIS 2024 mean — testing 26 claims in an open preprint`

**Body:**

Sharing a strictly diagnostic, open-access preprint for anyone interested in how homework and grading workload actually compares across countries—not selling anything, and recommending zero "fix-all" policies or apps (disclosing up front that I am building an education workflow app called UnTrap, which is why I kept this paper strictly diagnosis-only).

The paper started from 26 observations rooted in Türkiye (explicitly non-universal) and checked them against **275 published sources** and **18,695 public posts**.

A few numbers that stood out when comparing surveys honestly:
- In OECD TALIS 2024 (27 systems), lower-secondary teachers averaged **4.6 hrs/week** marking in a 41.0-hour week. Marking stress (**40.3%**) sat behind administrative work (**51.7%**) and parent concerns (**41.6%**).
- In England's 2025 Wave 4 survey, marking ranked sixth (**38%**) behind general admin (**71%**).
- Japan logged **55.1 hrs/week** yet reported above-average work satisfaction. South Korea logged **43.1 hrs/week** (press TALIS 2024 report) alongside **56.9%** citing parent complaints as a stressor.
- Out of 26 propositions, **0 held in full**, 11 partly held, 6 were contested, 0 contradicted, and **9 remain completely untested** (like how much reteaching time is actually lost to checking, or whole-class tracking overload).

If you skim it, jump straight to **Section 14** first. Link (CC BY 4.0):  
<https://github.com/polatdalkiran/hpd-articles/blob/main/articles/5-body-problem-in-education/article.en.md>

Curious for classroom reality checks: in your subject and grade, how many seconds per item does meaningful checking actually take—and what gets cut first when you run out of hours?
