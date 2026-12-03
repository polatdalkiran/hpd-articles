# Governance & Contribution Guide (`CONTRIBUTING.md`)

**Status:** Layer 4 Normative Governance (Awaiting Prospective Randomized Trial under Hypothesis H6; see [article.en.md](../article.en.md) Sections 7 & 10)  
**Scope:** Community review, Stage 0 triage, empirical validation tracks (H6), and protocol amendments for **Who You Are vs. What You Solve: Redefining Scientific Merit in the Age of Artificial Intelligence and Academic Sovereign Epistemology** (`ai-assisted-open-science`).  
**Foundational Texts:** [MANIFESTO.md](MANIFESTO.md) | [DISCIPLINE_CHECKLIST.md](DISCIPLINE_CHECKLIST.md) | [article.en.md](../article.en.md)

---

## 1. Core Cultural Norm: Anti-Humiliation + Ruthless Methodological Scrutiny

Scientometric studies show that status signals bias peer evaluation (`Huber et al., 2022`), while peer review exhibits low baseline reliability (`ICC = .23`, Bornmann et al., 2010; see [article.en.md](../article.en.md) Section 5.2) and rising LLM slop floods review queues. This project reconciles openness with rigor through one non-negotiable behavioral standard:

1. **Zero Epistemic Humiliation:** Reviewers shall never dismiss, mock, or deprioritize a submission based on absent institutional credentials, non-native English phrasing, unaffiliated contact addresses, or career stage. Ad hominem remarks, credential gatekeeping, and condescending dismissal violate governance rules immediately.
2. **Ruthless Methodological Scrutiny:** Zero humiliation never implies lowering truth standards. Every premise, statistical denominator, proof tactic, simulation compromise, and empirical boundary faces full Longino-style transformative criticism. Rejecting an invalid proof or biased sample is a scientific obligation, not personal disrespect.
3. **Symmetry of Care:** Contributors who invest effort passing Stage 0 and Gates 1–6 earn attentive, dignified feedback; contributors who submit unverified AI-generated text forfeit review time automatically at Stage 0.

---

## 2. Two-Stage Credential-Blind Workflow: Automated Stage 0 + Anonymized Human Review

To protect scarce specialist volunteer capacity from unverified volume while limiting institutional pre-filtering, contributions flow sequentially through **Stage 0 (Automated Mechanical Pre-Screen)** followed by **Track B (Credential-Blind Human Triage)**:

### Stage 0: Automated Mechanical Pre-Screen (Required Before Reviewer Routing)
1. Contributor runs `python3 scripts/stage0_check.py --root . --manifest PROVENANCE.json` alongside applicable domain checks in [DISCIPLINE_CHECKLIST.md](DISCIPLINE_CHECKLIST.md) (`Stage 0` + `Gate 2`).
2. Submission bundle includes:
   - Updated [DISCIPLINE_CHECKLIST.md](DISCIPLINE_CHECKLIST.md) Sign-Off Sheet under an anonymized submission token.
   - Universal AI Instrument Disclosure block from [MANIFESTO.md](MANIFESTO.md).
   - Deterministic provenance JSON (`sha256` digests) and runnable code/proof scripts.
3. *Implementation boundary note:* `scripts/stage0_check.py` is executable locally today; automated GitHub Actions bot blocking requires configuring a repository CI workflow (`.github/workflows/`, provided as a Layer 4 deployment target rather than active live enforcement in this preprint repository).

### Track B: Anonymized-Relay Credential-Blind Human Review
1. **Identity-Stripping Relay Over Raw GitHub Profiles:** Direct public GitHub Pull Requests expose contributor handles, commit email headers, and fork histories, enabling trivial deanonymization analogous to arXiv preprint leaks (`Bharadhwaj et al., 2020`). Pending a dedicated relay bot or encrypted dropbox issue proxy for formal RCT deployment (H6), maintainers strip author names, emails, and affiliations into a salted submission hash prior to routing review packages. (Even with relay stripping, residual stylistic deanonymization remains an explicit acknowledged limit.)
2. **Domain Critic Assignment & Capacity Protection:** Submissions route strictly to reviewers competent in the declared **Gate 3 Specialist Domain** (acknowledging Polanyi tacit limits where wet-lab or clinical craft applies). To prevent specialist reviewer burnout, active contributors follow a **2-for-1 reciprocal service expectation** (completing two credential-blind Stage-B technical audits per accepted submission where qualified) alongside an explicit monthly triage cap per domain track.
3. **Structured Objection Resolution:** Critics cite explicit failure conditions, missing denominators, or auxiliary flaws; authors respond on substance in commits rather than appeals to rank.

---

## 3. Priority Contribution Tracks

We particularly welcome evidence-backed contributions and Issues in five tracks:

1. **Prospective Validation Pilots for Hypothesis H6:** Randomized or quasi-experimental field trials testing (a) anonymized-relay Six-Gate PR outcomes versus conventional review (`ICC >= 0.38` target), (b) empirical effectiveness of Gate 4 cross-model anti-sycophancy protocols (`>= 20` percentage-point reduction benchmark), and (c) Stage 0 false-positive impact on non-native English authors (`<5%` target).
2. **Upgrading `abstract-only` & Excluded Records:** Providing lawful open-access full-text links (institutional repositories, author-deposited green OA preprints) so verified `abstract-only` entries can be upgraded with full granular statistics, or supplying missing quantitative failure denominators for uncredentialed outsider submissions (closing the H2 survivorship-bias gap).
3. **Adversarial Corrections & Replications:** Documenting factual inaccuracies, number mismatches, or broken claims inside [article.en.md](../article.en.md) or [generate_figures.py](../scripts/generate_figures.py). Confirmed factual corrections receive prompt credit and transparent changelog entries.
4. **Formal Proof & Domain Checklist Modules:** Extending Gate 3 and Gate 5 modules for specialized fields (e.g., Lean 4 tactic auditing, ecological spatial-ignorance estimators, biosecurity physical-screening advisories).
5. **Compute Commons Recipes:** Reproducible open-weight distillation benchmarks enabling low-budget replication without proprietary vendor lock-in.

---

## 4. Prohibited Submissions & Moderation Boundaries

- No copyrighted third-party PDFs, paywalled downloads, or credential-bypass scrapers inside repository commits.
- No undisclosed generative AI prose, unverified synthetic citations, or AI co-authorship listings.
- No hidden prompt-injection strings inside Markdown, YAML, or code comments.
- No actionable wet-lab biological, chemical, radiological, or cyber exploit synthesis payloads.

---

## 5. Amendment Protocol for Manifesto & Checklist

The Seven Articles ([MANIFESTO.md](MANIFESTO.md)) and Six Verification Gates ([DISCIPLINE_CHECKLIST.md](DISCIPLINE_CHECKLIST.md)) are living, falsifiable instruments:
1. Any proposed amendment must open an RFC Issue citing empirical evidence or a formal contradiction, modeled on our own adversarial `skeptic-report.md`.
2. Minor calibration updates (regex improvements, Gate 4 prompt variations validated in pilot benchmarks) advance via documented semantic patch increments (`1.0.x`).
3. Structural changes to the Seven Articles or Rights-Duties compact require public comment, transparent evaluation against empirical failure data, and semantic minor/major versioning (`1.x.0` or `2.0.0`) synchronized across `article.en.md` metadata.

**Maintainer & Correspondence:** H.P. Dalkıran (`polatdalkiran@gmail.com`) | Repository: `https://github.com/polatdalkiran/hpd-articles/`
