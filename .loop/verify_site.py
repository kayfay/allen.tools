#!/usr/bin/env python3
"""Unified deterministic full-site verification suite for allen.tools (zero-token Tier 1 & Tier 2 checks)."""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import preview  # noqa: E402

PRIVACY_RE = re.compile(r"yellow[\s\-_]?ro" + r"se|yrb" + r"bq", re.I)
FORBIDDEN_RE = re.compile(r"linkedin\.com|science\.allen\.tools|freellmapi", re.I)
INTER_RE = re.compile(r"\bInter\b")

ROUTES = [
    ("/", ROOT / "index.md", False),
    ("/resume", ROOT / "resume.md", True),
    ("/contact", ROOT / "contact.md", True),
    ("/writing", ROOT / "writing.md", True),
    ("/projects/hospitality-pos-intelligence", ROOT / "projects/hospitality-pos-intelligence.md", True),
    ("/projects/openjarvis-agent-harness", ROOT / "projects/openjarvis-agent-harness.md", True),
    ("/projects/jessie-colors-vision-pipeline", ROOT / "projects/jessie-colors-vision-pipeline.md", True),
    ("/projects/careerscout-employer-intelligence", ROOT / "projects/careerscout-employer-intelligence.md", True),
    ("/writing/pal-invariants", ROOT / "writing/pal-invariants.md", True),
    ("/writing/zero-token-telemetry", ROOT / "writing/zero-token-telemetry.md", True),
    ("/writing/local-vram-budgeting", ROOT / "writing/local-vram-budgeting.md", True),
    ("/writing/sdd-verification-gates", ROOT / "writing/sdd-verification-gates.md", True),
    ("/writing/cv-monte-carlo-optimization", ROOT / "writing/cv-monte-carlo-optimization.md", True),
]
VALID_PATHS = {r[0] for r in ROUTES} | {"/404.html"}


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    # 1. Render every route and inspect HTML, links, headings, privacy, forbidden tokens
    for url, md_path, is_md in ROUTES:
        if not md_path.exists():
            errors.append(f"MISSING PAGE: {md_path.relative_to(ROOT)}")
            continue
        html = preview.render_jekyll_page(md_path, is_markdown_only=is_md, page_url=url).decode("utf-8")
        if m := PRIVACY_RE.search(html):
            errors.append(f"PRIVACY LEAK in {url}: {m.group(0)}")
        if m := FORBIDDEN_RE.search(html):
            errors.append(f"FORBIDDEN TOKEN in {url}: {m.group(0)}")
        if len(re.findall(r"<h1\b", html)) != 1:
            errors.append(f"HEADING ERROR in {url}: expected exactly 1 <h1>, found {len(re.findall(r'<h1\b', html))}")
        if "{%" in html or "{{" in html:
            warnings.append(f"Unresolved Liquid marker in preview render of {url}")
        if re.search(r"<p><(?:rect|text|line|circle|path|g|defs|marker|math|mrow|msub|msup|mfrac|msqrt)\b", html, re.I):
            errors.append(f"BROKEN SVG/MATHML PARSE on {url}: element wrapped in <p> tag")

        # Internal href/src existence check
        for m in re.finditer(r'(?:href|src)="(/[^"#?]*)(?:[#?][^"]*)?"', html):
            target = m.group(1).rstrip("/") or "/"
            if target in VALID_PATHS:
                continue
            fs_target = ROOT / target.lstrip("/")
            if not fs_target.exists():
                errors.append(f"BROKEN INTERNAL LINK on {url}: {target}")

        # Duplicate ID check
        ids = re.findall(r'\bid="([^"]+)"', html)
        dupes = sorted({x for x in ids if ids.count(x) > 1})
        if dupes:
            errors.append(f"DUPLICATE IDs on {url}: {dupes}")

    # 2. Check Inter font invariant in CSS/HTML
    for p in [ROOT / "_layouts/default.html", ROOT / "assets/css/style.css", ROOT / "assets/css/mobile-dossier.css"]:
        if INTER_RE.search(p.read_text(encoding="utf-8")):
            warnings.append(f"Check font mention 'Inter' in {p.relative_to(ROOT)}")

    # 3. Validate JSON files
    for jp in [ROOT / "portfolio.json", ROOT / "assets/downloads/resume.json"]:
        try:
            data = json.loads(jp.read_text(encoding="utf-8"))
            if PRIVACY_RE.search(json.dumps(data)):
                errors.append(f"PRIVACY LEAK in {jp.relative_to(ROOT)}")
        except Exception as exc:
            errors.append(f"INVALID JSON {jp.relative_to(ROOT)}: {exc}")

    # 4. Asset byte budgets (<= 120 KB per image in assets/img/)
    for img in (ROOT / "assets/img").iterdir():
        sz = img.stat().st_size
        if sz > 120 * 1024:
            errors.append(f"IMAGE OVER BUDGET: {img.name} = {sz//1024}KB (>120KB)")

    # 5. JavaScript syntax check via node --check if available
    for js in sorted((ROOT / "assets/js").glob("*.js")):
        r = subprocess.run(["node", "--check", str(js)], capture_output=True, text=True)
        if r.returncode != 0:
            errors.append(f"JS SYNTAX ERROR in {js.name}: {r.stderr.strip()}")

    # 6. Check parity script
    rp = subprocess.run(["python3", "read_resume_source.py", "--verify-parity"], cwd=ROOT, capture_output=True, text=True)
    if rp.returncode != 0:
        errors.append(f"PARITY FAIL: {rp.stderr.strip()}")

    # 7. Check sitemap.xml URLs match real routes
    sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    for loc in re.findall(r"<loc>https://allen\.tools([^<]*)</loc>", sitemap):
        clean = loc.rstrip("/") or "/"
        if clean not in VALID_PATHS:
            errors.append(f"DEAD SITEMAP URL: {loc}")

    # 8. Print summary
    js_bytes = sum(p.stat().st_size for p in (ROOT / "assets/js").glob("*.js"))
    css_bytes = sum(p.stat().st_size for p in (ROOT / "assets/css").glob("*.css"))
    img_bytes = sum(p.stat().st_size for p in (ROOT / "assets/img").iterdir())
    print(f"Routes verified: {len(ROUTES)} | CSS: {css_bytes/1024:.1f}KB | JS: {js_bytes/1024:.1f}KB | assets/img: {img_bytes/1024:.1f}KB")
    print(f"Parity check: {rp.stdout.strip()}")
    if warnings:
        print("WARNINGS:")
        for w in warnings:
            print(f"  - {w}")
    if errors:
        print("ERRORS:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print("VERIFY_SITE: ALL CHECKS PASSED (0 errors)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
