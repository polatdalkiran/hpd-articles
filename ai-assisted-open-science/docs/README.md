# Who You Are vs. What You Solve: Documentation & Operational Suite

Welcome to the documentation hub for **`ai-assisted-open-science`**, authored by **H.P. Dalkıran**. This repository operationalizes a four-part publication model separating theoretical synthesis (`article.en.md`) from normative charter rules, executable verification gates, and credential-blind community governance.

> **Epistemic Status Notice:** All conceptual syntheses and `134` verbatim evidence records (`67` citable sources: `48` full-text, `19` abstract-only) are grounded in [article.en.md](../article.en.md). The governance documents below (`MANIFESTO.md`, `DISCIPLINE_CHECKLIST.md`, `CONTRIBUTING.md`) constitute a **Layer 4 operational design** awaiting empirical validation via prospective randomized trials (Hypothesis **H6**).

---

## Four-Part Publication Architecture

1. **Part I (Flagship Academic Preprint):** [article.en.md](../article.en.md)
   - Full theoretical, philosophical, historical, scientometric, and AI-epistemological synthesis (`00-abstract.md` through `11-conclusion-statements.md`) accompanied by `8` pure-vector SVG figures in [figures/](figures/).
2. **Part II (Sovereign Charter):** [MANIFESTO.md](MANIFESTO.md)
   - Seven foundational articles, the Rights-Duties Symmetry compact, explicit red lines on AI authorship and physical dual-use hazards, and copy-pasteable compliance declarations.
3. **Part III (Self-Teaching Checklist & Verification Manual):** [DISCIPLINE_CHECKLIST.md](DISCIPLINE_CHECKLIST.md)
   - Portable Stage 0 deterministic pre-screen rules (`scripts/stage0_check.py`), SHA-256 provenance manifest specification, verbatim Anti-Sycophancy Red-Team Prompt Protocols (`4A`–`4C`), pluralist demarcation ledger, and fillable Sign-Off Sheet.
4. **Part IV (Credential-Blind Governance Rules):** [CONTRIBUTING.md](CONTRIBUTING.md)
   - Stage 0 plus anonymized-relay review workflow, Anti-Humiliation with Ruthless Methodological Scrutiny norms, reciprocal review quotas, and empirical trial tracks for H6.

---

## Public Repository Contents (`ai-assisted-open-science/`)

| Directory / File | Contents | Redistribution & Public Clone Status |
|---|---|---|
| `article.en.md`, `article.en.zip` | Assembled English preprint and self-contained SVG/metadata release archive | Published (**CC BY 4.0**) |
| `docs/` | Manifesto, Checklist Manual, Governance Guide, [metadata.en.yaml](metadata.en.yaml), `figures/*.svg` | Published (**CC BY 4.0**) |
| `research/ai-assisted-open-science/protocol.md` | Preregistered study protocol, constructs, and Hypotheses H1–H6 | Published (**CC BY 4.0**) |
| `research/sources/*.json` | Five thematic source manifests (`75` indexed sources) | Published metadata manifests |
| `research/evidence/*.jsonl` | `134` verbatim quote-verified evidence records (`48` full-text, `19` abstract-only cited) | Published scholarly excerpts |
| `research/reviews/`, `research/brainstorm/` | Adversarial Skeptic report, Synthesis matrix, Fact-Check, and Peer Review logs | Published verification trail |
| `scripts/generate_figures.py`, `scripts/stage0_check.py` | Reproducible Python vector-figure generator and portable Stage 0 pre-screen checker | Published (**CC BY 4.0**) |
| `resources/library/` *(excluded)* | Downloaded third-party full-text PDFs/HTMLs used strictly for local verification | **Never uploaded or redistributed** |

---

## Portable Public Verification Commands

In any public clone of `ai-assisted-open-science/` (using Python 3 standard library only):

```bash
# 1. Run portable Stage 0 hygiene, prompt-injection, citation-syntax, and provenance hash check
python3 scripts/stage0_check.py --root . docs/*.md article.en.md

# 2. Validate SHA-256 checksums against a contributor PROVENANCE.json manifest
python3 scripts/stage0_check.py --root . --manifest PROVENANCE.json

# 3. Inspect or regenerate the 8 pure-vector SVG figures (requires Chromium/Chrome only for PNG export)
python3 scripts/generate_figures.py
```

*Maintainer-only note:* Re-running verbatim substring verification against local full-text copyright downloads (`verify.py evidence`, `verify.py citations en`, `verify.py style en`, `verify.py numbers en`) requires the monorepo maintainer toolkit and the excluded local `resources/library/` archive.

---

## Contact & Open Invitation

Independent scholars, domain researchers, proof engineers, and experimental methodologists are warmly invited to audit, contest, or pilot-test this architecture via [CONTRIBUTING.md](CONTRIBUTING.md) or direct email: `polatdalkiran@gmail.com`.
