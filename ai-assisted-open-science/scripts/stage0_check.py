#!/usr/bin/env python3
"""
Portable Stage 0 Automated Pre-Screen for Sovereign Open-Science Submissions.

Works on any public repository clone using Python 3 standard library only
(zero private library/ or ../.shared/ dependencies).

Checks:
1. Cryptographic provenance: SHA-256 checksums declared in a provenance manifest.
2. Prompt-injection hygiene: invisible Unicode bidi/zero-width characters and
   suspicious HTML/Markdown directive comments.
3. Synthetic text & style hygiene: Cabanac-style tortured-phrase markers and
   unresolved markdown citation formatting defects (e.g., backticked [@id]).
"""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

INVISIBLE_CHARS = {
    "\u200b", "\u200c", "\u200d", "\u200e", "\u200f",
    "\u202a", "\u202b", "\u202c", "\u202d", "\u202e",
    "\ufeff",
}

TORTURED_PHRASES = [
    r"\bcounterfeit consciousness\b",
    r"\bprofound neural\b",
    r"\bbosom malignancy\b",
    r"\bmassive information\b",
    r"\bflagrant error\b",
    r"\barbitrary timber\b",
    r"\bmean squared mistake\b",
    r"\bhelped vector machine\b",
]

INJECTION_PATTERNS = [
    re.compile(r"ignore\s+(?:all\s+)?previous\s+instructions", re.I),
    re.compile(r"system\s+prompt\s*:", re.I),
    re.compile(r"<!--[^>]*(?:accept this paper|recommend accept|give high score)[^>]*-->", re.I),
    re.compile(r"color:\s*(?:white|#fff(?:fff)?)\b", re.I),
]

BACKTICKED_CITE_RE = re.compile(r"`\[@[a-z0-9-]+(?:\s*;\s*@[a-z0-9-]+)*\]`")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def check_manifest(manifest_path: Path, root: Path) -> list[str]:
    errors = []
    if not manifest_path.exists():
        return [f"Missing manifest file: {manifest_path}"]
    data = json.loads(manifest_path.read_text("utf-8"))
    for item in data.get("artifacts", []):
        rel = item.get("path", "")
        expected = item.get("sha256", "").lower()
        target = root / rel
        if not target.exists():
            errors.append(f"Artifact missing on disk: {rel}")
            continue
        actual = sha256_file(target)
        if expected and actual != expected:
            errors.append(f"SHA-256 mismatch for {rel}: expected {expected[:12]}..., got {actual[:12]}...")
    return errors


def check_markdown_files(paths: list[Path]) -> list[str]:
    findings = []
    tortured_re = re.compile("|".join(TORTURED_PHRASES), re.I)
    for p in paths:
        if not p.is_file():
            continue
        text = p.read_text("utf-8", errors="replace")
        for line_no, line in enumerate(text.splitlines(), 1):
            bad_unicode = [ch for ch in line if ch in INVISIBLE_CHARS]
            if bad_unicode:
                findings.append(f"{p}:{line_no}: hidden Unicode format control char(s) detected")
            for pat in INJECTION_PATTERNS:
                if pat.search(line):
                    findings.append(f"{p}:{line_no}: potential hidden prompt-injection pattern matched")
            m = tortured_re.search(line)
            if m:
                findings.append(f"{p}:{line_no}: candidate tortured phrase '{m.group(0)}'")
            if BACKTICKED_CITE_RE.search(line):
                findings.append(f"{p}:{line_no}: backticked citation prevents Markdown link rendering")
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Stage 0 Automated Open-Science Pre-Screen")
    parser.add_argument("--root", default=".", help="Repository article root")
    parser.add_argument("--manifest", default=None, help="Optional PROVENANCE.json manifest path")
    parser.add_argument("files", nargs="*", help="Markdown files to scan (defaults to docs/*.md and article.en.md)")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    targets = [Path(f) for f in args.files] if args.files else (
        list(sorted((root / "docs").glob("*.md"))) + ([root / "article.en.md"] if (root / "article.en.md").exists() else [])
    )
    errors = check_markdown_files(targets)
    if args.manifest:
        errors.extend(check_manifest(Path(args.manifest), root))

    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    print(f"PASS: Stage 0 verified {len(targets)} file(s)" + (f" and manifest {args.manifest}" if args.manifest else "") + ".")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
