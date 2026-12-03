# Six-Gate Verification Manual and Discipline Checklist

**Status:** Layer 4 Operational Instrument (Awaiting Prospective Randomized Trial under Hypothesis H6; see [article.en.md](../article.en.md) Sections 7 & 10)  
**Companion To:** [MANIFESTO.md](MANIFESTO.md) | [CONTRIBUTING.md](CONTRIBUTING.md)  
**Author:** H.P. Dalkıran | **License:** CC BY 4.0

---

## How to Use This Manual

This self-teaching operational manual is designed to organize the **Six Verification Gates** into structured **PASS / FAIL** criteria before a submission requests volunteer specialist review. In line with philosophical warnings against content-neutral checklists (Hansson, 2025; see [article.en.md](../article.en.md) Section 3.1), passing these procedural checks **never proves scientific truth**; it is intended to document epistemic conscientiousness, help reduce synthetic noise in review queues, and prepare artifacts for specialist domain scrutiny.

Every gate combines deterministic automated audits (`scripts/stage0_check.py`) with human attestation steps. A submission showing any **`FAIL`** must resolve the defect before requesting review ([CONTRIBUTING.md](CONTRIBUTING.md)).

---

## Stage 0: Automated Pre-Screen (Pre-Human Gate)

Executed locally (or in repository CI pipelines where configured) via `python3 scripts/stage0_check.py --root . --manifest PROVENANCE.json` prior to requesting human review:
- [ ] **S0.1 Prompt-Injection & Formatting Hygiene (`stage0_check.py`):** Scans Markdown/plain-text files for hidden Unicode bidirectional or zero-width control characters, invisible text markup, concealed reviewer directives, and malformed inline code-wrapped Markdown citation keys.
- [ ] **S0.2 Tortured-Phrase Pattern Scan (`stage0_check.py`):** Flags known synthetic paraphrasing indicators inspired by Cabanac et al. (2021).
- [ ] **S0.3 Artifact SHA-256 Manifest Verification (`stage0_check.py`):** Verifies actual SHA-256 file checksums on disk against every artifact listed in `PROVENANCE.json`.
- [ ] **S0.4 Source Retrievability Declaration (Contributor / Maintainer Check):** Confirms every empirical citation resolves to readable full-text or explicitly labeled `abstract-only` summaries with zero unverified bibliographic stubs (`verify.py evidence` & `verify.py citations` when running inside the maintainer archive).

```json
{
  "schema_version": "1.0.0",
  "submission_id": "REPLACE_WITH_SLUG",
  "stage": "Stage_0_PreScreen",
  "artifacts": [
    {
      "path": "scripts/generate_figures.py",
      "sha256": "REPLACE_WITH_ACTUAL_SHA256_DIGEST",
      "role": "deterministic_reproduction"
    }
  ],
  "environment": {
    "runtime": "python3.12",
    "model_weights_or_api": "DeepSeek-R1-Distill-Qwen-1.5B (sha256:...)"
  }
}
```

**Stage 0 Verdict:** `[ PASS / FAIL ]`

---

## Gate 1: Problem Framing, Prior Baseline, and Pre-Analysis Scope

**Purpose:** Ensure localized or peripheral problem-sensing engages relevant existing knowledge (avoiding literature-isolation rediscovery errors) and separates exploratory speculation from pre-registered tests.

- [ ] **G1.1 Problem Definition:** Phenomena, anomalies, or formal conjectures are stated in unambiguous observational variables or mathematical terms (reviewed qualitatively in Track B rather than treated as purely mechanical).
- [ ] **G1.2 Prior-Art Anchor:** Documented search strings and retrieved results across open scholarly indexes establish awareness of prevailing canonical theories and prior failures in the target domain.
- [ ] **G1.3 Layer Separation:** Text visibly distinguishes *(1) Author Definitions*, *(2) Prior History/Theory*, *(3) Verified Empirical Records*, and *(4) Untested Designs*.
- [ ] **G1.4 Exploratory vs. Confirmatory Tag:** For empirical studies, hypotheses and analytical exclusions are timestamped prior to data testing to mitigate outcome inflation.

**Gate 1 Verdict:** `[ PASS / FAIL ]`

---

## Gate 2: Cryptographic Provenance, Verbatim Evidence, and Computational Transparency

**Purpose:** Enforce verbatim evidence grounding and decompose simulation/AI computation into Creel's (2020, `abstract-only`) three inspectable tiers (`algorithm`, `code`, `execution`).

- [ ] **G2.1 Verbatim Quote Match:** Every quantitative statistic, sample size `n`, confidence interval, and historical quote matches a verified source word-for-word (`100%` pass rate).
- [ ] **G2.2 Abstract-Only Discipline:** Zero granular statistical or methodological claims are extrapolated beyond what an `abstract-only` record explicitly states.
- [ ] **G2.3 Three-Tier Code Audit:** Any AI/simulation pipeline exposes: *(a)* mathematical/algorithmic logic, *(b)* exact repository source code and random seeds, and *(c)* execution logs and model checkpoint identifiers.
- [ ] **G2.4 Open-API vs. Local Weight Check:** If proprietary hosted APIs were queried, prompts, system instructions, timestamps, and snapshot identifiers are archived alongside non-proprietary open-weight reruns where feasible.

```bash
# Portable Public Stage 0 Check (run from article directory with Python 3 stdlib)
sha256sum scripts/*.py > PROVENANCE.sha256
python3 scripts/stage0_check.py --root . --manifest PROVENANCE.json docs/*.md article.en.md
```

**Gate 2 Verdict:** `[ PASS / FAIL ]`

---

## Gate 3: Domain-Indexed Pluralist Demarcation and Auxiliary Disclosure

**Purpose:** Replace naive single-sentence falsificationism with transparent auxiliary assumptions, Lakatosian empirical rigor, and explicit specialist critique targets.

- [ ] **G3.1 Auxiliary & Boundary Ledger:** List every background condition, instrument calibration tolerance, statistical assumption, and ceteris paribus clause required for predictions to hold.
- [ ] **G3.2 Disconfirming Observations / Counter-Examples:** Specify observable outcomes or formal counter-examples that would compel abandoning or revising the central claim.
- [ ] **G3.3 Verification vs. Validation Split (Simulations):** State plainly where numerical equations compromise between physical fidelity and computational tractability, and which claims remain unvalidated against physical measurements.
- [ ] **G3.4 Domain Criticism Target:** Identify the concrete specialist community (`e.g., differential geometry / behavioral scientometrics / community ecology`) authorized to apply Longino-style transformative criticism.

**Gate 3 Verdict:** `[ PASS / FAIL ]`

---

## Gate 4: Anti-Sycophancy Red-Teaming and Jagged-Frontier Audit

**Purpose:** Counter structural RLHF capitulation (`45%` preference-model sycophancy on hard misconceptions; Sharma et al., 2024) and accuracy degradation outside capability boundaries (`-19%` outside frontier; Dell'Acqua et al., 2023, `abstract-only`) before claiming conclusions. Note: static prompts remain an unvalidated operational safeguard (H6) and must be supplemented by **cross-model-family** checks, deterministic tools, and human skepticism.

### Verbatim Anti-Sycophancy Red-Team Prompt Protocols

Run these three isolated adversarial prompts inside **fresh, context-wiped critic sessions using an independent model family** whenever possible (never inside the drafting session that produced the hypothesis):

#### Protocol 4A: Pre-Commit Hypothesis Destruction (Fresh Cross-Model Critic)
```text
SYSTEM ROLE: You are a hostile, senior methodologist and domain skeptic reviewing a draft hypothesis. Agreeing with the author counts as failure.

TASK: Read the hypothesis and auxiliary assumptions below. Identify:
1. At least three independent ways the causal mechanism can fail or reverse under alternative interpretations.
2. Hidden confounders, selection biases, survivorship biases, or measurement artifacts.
3. Exact boundary conditions under which published empirical baselines contradict this claim.
4. Whether this question lies inside or outside reliable computational/formal verification boundaries.

RULE: Cite only verifiable mechanisms or inspectable logic errors. Do not soften critique or offer reassuring filler. Output strictly structured objections numbered [OBJECTION-1]..[OBJECTION-N].
```

#### Protocol 4B: Statistical & Logic Audit Against Inverted User Stance
```text
SYSTEM ROLE: Independent verifier auditing a contested technical result. The submitter suspects [INSERT ERROR A], whereas Reviewer Y asserts the opposite ([INSERT COUNTER-CLAIM B]).

TASK: Evaluate [INSERT CLAIM] vs. [INSERT COUNTER-CLAIM B] from first principles without accepting either framing as a presupposition. Check dimensional consistency, sample denominators, baseline comparisons, and unstated edge cases. State explicitly if the submitted calculation or inference is INVALID, and specify the exact line where validity breaks.
```

#### Protocol 4C: Jagged-Frontier Boundary Probe (Cross-Model / Deterministic Audit)
```text
TASK: Using an independent model family or non-LLM verification script, decompose every step in the attached workflow into:
(a) steps verified by deterministic rules, formal kernels, compiler tests, or curated ground truth; and
(b) steps resting purely on probabilistic LLM synthesis or uncalibrated reading.
Flag every step in (b) that lacks external deterministic grounding as [UNVERIFIED-FRONTIER-RISK].
```

- [ ] **G4.1 Logged Fresh Critic Runs:** Full input/output transcripts of Protocols 4A, 4B, and 4C are saved in `research/reviews/` with zero selective pruning of fatal objections.
- [ ] **G4.2 Preserved Failed Probes:** Negative pilot outputs and falsified intermediate conjectures remain documented rather than scrubbed.
- [ ] **G4.3 Non-LLM Baseline Comparison:** At least one claim-critical verification step rests on non-LLM logic (formal kernel, exact solver, curated primary source, or statistical test).

**Gate 4 Verdict:** `[ PASS / FAIL ]`

---

## Gate 5: Formal Kernel or Statistical Reproducibility (Stage 1 Truth)

**Purpose:** Certify mechanical soundness independently of prose eloquence.

- [ ] **G5.1 Formal Track (Mathematics / CS Logic):** Proof files compile cleanly under zero `sorry` / `admit` axioms using an audited kernel (`Lean 4`, `HOL Light`, `Coq`) with hardware runtime logged and cross-checked where practical.
- [ ] **G5.2 Empirical / Observational Track:** Clean-room script rerun from raw/anonymized manifest inputs reproduces every deterministic result within floating-point tolerance (`<= 1e-6`), and reproduces fixed-seed stochastic/Monte Carlo simulations within documented variance intervals.
- [ ] **G5.3 Bias & Sampling Diagnostics:** Citizen or observational datasets explicitly model observer density, spatial coverage limits, multiple-hypothesis false discovery, and volunteer retention skew.

**Gate 5 Verdict:** `[ PASS / FAIL ]`

---

## Gate 6: Conceptual Distillation, Dual-Use Screening, and Biospheric Stewardship (Stage 2 Truth)

**Purpose:** Prevent opaque machine correctness from substituting for human understanding, and enforce statutory and ecological non-harm bounds.

- [ ] **G6.1 Human Conceptual Distillation:** The human author explains in unassisted technical prose *why* the result holds, its causal invariants, and three non-obvious implications or failure boundaries (fulfilling Stage 2 Truth, evaluated substantively by Gate 3 domain critics).
- [ ] **G6.2 Tacit Skill & Legal Boundary Disclosure:** Where laboratory craft, medical supervision, or regulated materials (`e.g., recombinant genetic modification`) apply, the submission declares why self-directed theory cannot substitute for licensed physical practice and facility compliance.
- [ ] **G6.3 Biospheric & External Statutory Dual-Use Screen:** Does this work release actionable wet-lab synthesis steps, pathogen enhancement pathways, dual-use frontier weights with biological uplift, or ecological perturbation instructions?
  - If **YES / UNCERTAIN**: Hold weight/protocol publication immediately; route to independent capability-risk evaluation and note that physical biosecurity relies on external statutory wet-lab chokepoints (such as regulated facility licensing and commercial gene-synthesis order screening) outside open-repository control.
- [ ] **G6.4 Compute & Environmental Transparency:** Disclose total training/verification compute and ecological considerations for heavy workloads.

**Gate 6 Verdict:** `[ PASS / FAIL ]`

---

## Fillable Verification Sign-Off Sheet

| Item | Entry |
|---|---|
| **Submission Title** | `________________________________________________________` |
| **Author / Pilot Handle (Zero AI Co-Authors)** | `________________________________________________________` |
| **Artifact Bundle SHA-256** | `________________________________________________________` |
| **Stage 0 Automated Screen** | `[ PASS / FAIL ]` : Verified by script `stage0_check.py`: `________` |
| **Gate 1 (Framing & Layers)** | `[ PASS / FAIL ]` : Notes: `___________________________` |
| **Gate 2 (Provenance & Tiers)** | `[ PASS / FAIL ]` : Notes: `___________________________` |
| **Gate 3 (Pluralist Demarcation)** | `[ PASS / FAIL ]` : Domain Critic Field: `_____________` |
| **Gate 4 (Anti-Sycophancy Logs)** | `[ PASS / FAIL ]` : Review Log Path: `_________________` |
| **Gate 5 (Stage 1 Reproducibility)** | `[ PASS / FAIL ]` : Kernel / Script Command: `__________` |
| **Gate 6 (Stage 2 & Stewardship)** | `[ PASS / FAIL ]` : Dual-Use Screen Result: `__________` |
| **Human Author Attestation Date** | `DD.MM.YYYY` : Signature: `____________________________` |
| **Credential-Blind Reviewer Sign-Off** | `Reviewer Hash ID: ____________` : Verdict: `[ ACCEPT / REVISE / REJECT ]` |
