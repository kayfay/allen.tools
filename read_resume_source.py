#!/usr/bin/env python3
"""
Single-source resume reader & parity/privacy verifier for allen.tools.
Validates YAML front matter, privacy guardrails, ASCII diagram bounds,
and factual parity between index.md and resume.md.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
INDEX_MD = ROOT / "index.md"
RESUME_MD = ROOT / "resume.md"
CONFIG_YML = ROOT / "_config.yml"
LAYOUT_HTML = ROOT / "_layouts" / "default.html"
STYLE_CSS = ROOT / "assets" / "css" / "style.css"
OUT_TXT = ROOT / "assets" / "downloads" / "Allen_Tools_Resume.txt"
OUT_PDF = ROOT / "assets" / "downloads" / "Allen_Tools_Resume.pdf"

PRIVACY_RE = re.compile(r"yellow[ -]?ro" + r"se|yrb" + r"bq", re.IGNORECASE)
FORBIDDEN_LINKS_RE = re.compile(r"linkedin\.com|science\.allen\.tools", re.IGNORECASE)

REQUIRED_PARITY_TOKENS = [
    "mr@allen.tools",
    "github.com/kayfay",
    "Principal Data Scientist",
    "Agentic Systems Architect",
    "FreeLLMAPI",
    "FSRS",
    "PAL",
    "EARS",
    "Confidential Commercial Client",
    "Clover POS",
    "US Foods MOXE",
    "OpenJarvis",
    "Dr. Cox",
    "Jessie Colors",
    "CIE-LAB",
    "+0.55px",
    "Euclidean Distance Transform",
    "CareerScout",
    "Workday CXS",
    "140+",
    "Kemper",
    "2023",
    "Mercedes-Benz",
    "2021",
    "Florida Blue",
    "2019",
    "BestBuy",
    "2014",
    "Jacksonville University",
    "2022",
    "University of South Florida",
    "2018",
]


def check_yaml_front_matter(path: Path) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return [f"{path.name}: missing YAML front matter delimiter"]
    parts = text.split("---", 2)
    if len(parts) < 3:
        return [f"{path.name}: unclosed YAML front matter"]
    try:
        data = yaml.safe_load(parts[1])
        if not isinstance(data, dict) or "layout" not in data:
            errors.append(f"{path.name}: front matter must be a mapping with 'layout'")
    except yaml.YAMLError as exc:
        errors.append(f"{path.name}: invalid YAML front matter: {exc}")
    return errors


def verify_parity() -> int:
    errors: list[str] = []

    # 1. Check required files exist
    for p in [INDEX_MD, RESUME_MD, CONFIG_YML, LAYOUT_HTML, STYLE_CSS, OUT_TXT, OUT_PDF]:
        if not p.exists():
            errors.append(f"Missing required file: {p.relative_to(ROOT)}")

    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1

    # 2. Validate YAML
    try:
        cfg = yaml.safe_load(CONFIG_YML.read_text(encoding="utf-8"))
        if not isinstance(cfg, dict) or "title" not in cfg:
            errors.append("_config.yml: invalid Jekyll configuration")
    except yaml.YAMLError as exc:
        errors.append(f"_config.yml: YAML parse error: {exc}")

    errors.extend(check_yaml_front_matter(INDEX_MD))
    errors.extend(check_yaml_front_matter(RESUME_MD))

    # 3. Privacy & forbidden link scan across all published artifacts
    scan_targets = [
        INDEX_MD,
        RESUME_MD,
        CONFIG_YML,
        LAYOUT_HTML,
        STYLE_CSS,
        OUT_TXT,
        OUT_PDF,
    ]
    for p in scan_targets:
        raw = p.read_bytes().decode("latin-1", "ignore")
        if m := PRIVACY_RE.search(raw):
            errors.append(f"PRIVACY LEAK in {p.relative_to(ROOT)}: '{m.group(0)}'")
        if m2 := FORBIDDEN_LINKS_RE.search(raw):
            errors.append(f"FORBIDDEN LINK in {p.relative_to(ROOT)}: '{m2.group(0)}'")

    # 4. Factual parity between index.md and resume.md
    index_text = INDEX_MD.read_text(encoding="utf-8")
    resume_text = RESUME_MD.read_text(encoding="utf-8")
    for token in REQUIRED_PARITY_TOKENS:
        if token not in index_text:
            errors.append(f"PARITY MISS in index.md: missing '{token}'")
        if token not in resume_text:
            errors.append(f"PARITY MISS in resume.md: missing '{token}'")

    # 5. Verify collapsible ASCII diagrams in index.md
    diagrams = re.findall(r'<details class="arch-diagram">.*?<pre><code>(.*?)</code></pre>.*?</details>', index_text, re.DOTALL)
    if len(diagrams) < 4:
        errors.append(f"Expected >= 4 collapsible <details class='arch-diagram'> blocks in index.md, found {len(diagrams)}")
    for idx, diag in enumerate(diagrams, start=1):
        max_len = max((len(line) for line in diag.splitlines()), default=0)
        if max_len > 74:
            errors.append(f"ASCII diagram #{idx} exceeds 74 chars (max={max_len})")

    # 6. Verify PDF magic header and non-empty TXT
    pdf_head = OUT_PDF.read_bytes()[:8]
    if not pdf_head.startswith(b"%PDF-1.4"):
        errors.append(f"Invalid PDF header in {OUT_PDF.name}: {pdf_head!r}")
    if len(OUT_TXT.read_text(encoding="utf-8").strip()) < 500:
        errors.append(f"{OUT_TXT.name} appears truncated")

    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1

    print(
        f"PASS: YAML valid, 0 privacy leaks, 0 forbidden links, "
        f"{len(REQUIRED_PARITY_TOKENS)}/{len(REQUIRED_PARITY_TOKENS)} parity tokens matched, "
        f"{len(diagrams)} ASCII diagrams verified, PDF + TXT valid."
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Read resume.md and verify allen.tools parity.")
    parser.add_argument("--verify-parity", action="store_true", help="Run full parity, YAML, and privacy verification.")
    args = parser.parse_args()

    if args.verify_parity:
        return verify_parity()

    print(RESUME_MD.read_text(encoding="utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
