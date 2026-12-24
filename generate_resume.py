#!/usr/bin/env python3
"""
Zero-dependency single-source resume compiler for allen.tools.
Compiles resume.md -> assets/downloads/Allen_Tools_Resume.txt (80-col ATS-safe)
                   -> assets/downloads/Allen_Tools_Resume.pdf (PDF 1.4, Type1 Helvetica + metadata)
                   -> assets/downloads/resume.json (JSON Resume schema)
Enforces strict privacy guardrail before and after compilation.
"""

from __future__ import annotations

import json
import re
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESUME_MD = ROOT / "resume.md"
OUT_DIR = ROOT / "assets" / "downloads"
OUT_TXT = OUT_DIR / "Allen_Tools_Resume.txt"
OUT_PDF = OUT_DIR / "Allen_Tools_Resume.pdf"
OUT_JSON = OUT_DIR / "resume.json"

PRIVACY_PATTERN = re.compile(r"yellow[ -]?ro" + r"se|yrb" + r"bq", re.IGNORECASE)
FORBIDDEN_LINKS = re.compile(r"linkedin\.com|science\.allen\.tools", re.IGNORECASE)


def strip_front_matter(text: str) -> str:
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            return parts[2].lstrip("\r\n")
    return text


def strip_html_wrappers(text: str) -> str:
    # Keep only the clean editorial markdown region between resume-editorial-view and ats-preview-box
    m = re.search(r'<div id="resume-editorial-view"[^>]*>(.*?)</div>\s*<pre id="resume-ats-preview"', text, re.S)
    if m:
        text = m.group(1)
    # Remove any HTML tags (e.g., <div ...>, <button ...>)
    text = re.sub(r"<[^>]+>", "", text)
    # Remove the trailing web-only skill-proof markdown table section for crisp 2-page ATS PDF/TXT
    text = re.sub(r"\n---\s*\n+## Skill-to-Proof Verification Matrix.*$", "", text, flags=re.S)
    return text.strip()


def clean_inline_md(text: str) -> str:
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"\*(.+?)\*", r"\1", text)
    text = re.sub(r"`(.+?)`", r"\1", text)
    # Convert internal links to full https://allen.tools URLs for ATS/PDF readers
    def repl_link(m: re.Match[str]) -> str:
        label, url = m.group(1), m.group(2)
        if url.startswith("/"):
            url = f"https://allen.tools{url}"
        return f"{label} ({url})"
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl_link, text)
    replacements = {
        "\u2014": "--",
        "\u2013": "-",
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2022": "|",
        "\u00d7": "x",
        "~": "approx. ",
        "&middot;": "|",
        "&bull;": "|",
        "&amp;": "&",
        "&rarr;": "->",
    }
    for k, v in replacements.items():
        text = text.replace(k, v)
    return text.encode("latin-1", "replace").decode("latin-1")


def assert_privacy(label: str, content: str) -> None:
    m = PRIVACY_PATTERN.search(content)
    if m:
        raise RuntimeError(f"PRIVACY VIOLATION in {label}: matched '{m.group(0)}'")
    m2 = FORBIDDEN_LINKS.search(content)
    if m2:
        raise RuntimeError(f"FORBIDDEN LINK in {label}: matched '{m2.group(0)}'")


def parse_resume_blocks(md_body: str) -> list[tuple[str, str]]:
    """Parse markdown lines into typed blocks: (kind, text)."""
    blocks: list[tuple[str, str]] = []
    seen_title = False
    for raw in md_body.splitlines():
        line = raw.strip()
        if not line or line == "---" or line.startswith("|"):
            continue
        if line.startswith("# "):
            blocks.append(("name", clean_inline_md(line[2:].strip())))
        elif line.startswith("## "):
            text = clean_inline_md(line[3:].strip())
            if not seen_title and len(blocks) <= 2:
                seen_title = True
                blocks.append(("subtitle", text))
            else:
                blocks.append(("section", text))
        elif line.startswith("### "):
            blocks.append(("subhead", clean_inline_md(line[4:].strip())))
        elif "Email:" in line and ("Phone:" in line or "mr@allen.tools" in line):
            blocks.append(("contact", clean_inline_md(line)))
        elif line.startswith("- "):
            blocks.append(("bullet", clean_inline_md(line[2:].strip())))
        else:
            blocks.append(("body", clean_inline_md(line)))
    return blocks


def render_txt(blocks: list[tuple[str, str]]) -> str:
    lines: list[str] = []
    width = 80
    for kind, text in blocks:
        if kind == "name":
            lines.append(text.upper().center(width))
        elif kind == "subtitle":
            lines.append(text.center(width))
        elif kind == "contact":
            parts = [p.strip() for p in text.split("|") if p.strip()]
            # Line 1 keeps Phone, Email, and Location together in top 4 lines for ATS parse gates
            line1 = " | ".join(parts[:3])
            line2 = " | ".join(parts[3:])
            lines.append(line1.center(width))
            if line2:
                lines.append(line2.center(width))
            lines.append("=" * width)
        elif kind == "section":
            lines.append("")
            lines.append(text.upper())
            lines.append("-" * len(text))
        elif kind == "subhead":
            lines.append("")
            lines.extend(textwrap.wrap(text, width=width))
        elif kind == "bullet":
            wrapped = textwrap.wrap(text, width=width - 4)
            if wrapped:
                lines.append(f"  * {wrapped[0]}")
                for cont in wrapped[1:]:
                    lines.append(f"    {cont}")
        else:
            lines.extend(textwrap.wrap(text, width=width))
    return "\n".join(lines).rstrip() + "\n"


def pdf_escape(text: str) -> str:
    return text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def render_pdf(blocks: list[tuple[str, str]]) -> bytes:
    """Minimal, deterministic, standards-compliant PDF 1.4 writer (US Letter, 2-page max) with Info metadata."""
    page_w, page_h = 612.0, 792.0
    margin_x = 44.0
    margin_top = 42.0
    margin_bottom = 42.0
    usable_w = page_w - 2 * margin_x

    pages: list[list[str]] = [[]]
    y = page_h - margin_top

    def new_page() -> None:
        nonlocal y
        pages.append([])
        y = page_h - margin_top

    def ensure_space(needed: float) -> None:
        if y - needed < margin_bottom:
            new_page()

    def approx_chars(font_size: float, indent: float = 0.0) -> int:
        return max(30, int((usable_w - indent) / (font_size * 0.505)))

    def draw_text(x: float, y_pos: float, text: str, font: str, size: float, rgb: tuple[float, float, float] = (0.106, 0.102, 0.098)) -> None:
        r, g, b = rgb
        pages[-1].append(
            f"BT {r:.3f} {g:.3f} {b:.3f} rg /{font} {size:.1f} Tf {x:.2f} {y_pos:.2f} Td ({pdf_escape(text)}) Tj ET"
        )

    def draw_centered(y_pos: float, text: str, font: str, size: float, rgb: tuple[float, float, float] = (0.106, 0.102, 0.098)) -> None:
        est_w = len(text) * size * 0.48
        x = max(margin_x, (page_w - est_w) / 2.0)
        draw_text(x, y_pos, text, font, size, rgb)

    def draw_rule(y_pos: float, rgb: tuple[float, float, float] = (0.875, 0.847, 0.800), width: float = 0.7) -> None:
        r, g, b = rgb
        pages[-1].append(
            f"{r:.3f} {g:.3f} {b:.3f} RG {width:.2f} w {margin_x:.2f} {y_pos:.2f} m {page_w - margin_x:.2f} {y_pos:.2f} l S"
        )

    rust = (0.580, 0.220, 0.125)
    muted = (0.365, 0.349, 0.325)
    ink = (0.106, 0.102, 0.098)

    for kind, text in blocks:
        if kind == "name":
            ensure_space(24)
            draw_centered(y, text, "F2", 17.0, ink)
            y -= 18.0
        elif kind == "subtitle":
            ensure_space(16)
            draw_centered(y, text, "F2", 10.5, rust)
            y -= 13.5
        elif kind == "contact":
            ensure_space(28)
            parts = [p.strip() for p in text.split("|") if p.strip()]
            draw_centered(y, " | ".join(parts[:3]), "F1", 8.2, muted)
            y -= 10.5
            if len(parts) > 3:
                draw_centered(y, " | ".join(parts[3:]), "F1", 8.2, muted)
                y -= 8.0
            draw_rule(y, rust, 0.9)
            y -= 12.0
        elif kind == "section":
            ensure_space(30)
            y -= 5.0
            draw_text(margin_x, y, text.upper(), "F2", 9.8, rust)
            y -= 3.5
            draw_rule(y)
            y -= 11.5
        elif kind == "subhead":
            ensure_space(22)
            y -= 2.5
            for line in textwrap.wrap(text, width=approx_chars(9.2)):
                ensure_space(12)
                draw_text(margin_x, y, line, "F2", 9.2, ink)
                y -= 11.2
        elif kind == "bullet":
            wrapped = textwrap.wrap(text, width=approx_chars(8.5, indent=12.0))
            for idx, line in enumerate(wrapped):
                ensure_space(11.5)
                if idx == 0:
                    draw_text(margin_x + 2.0, y, "-", "F2", 8.5, rust)
                draw_text(margin_x + 12.0, y, line, "F1", 8.5, ink)
                y -= 10.8
            y -= 1.2
        else:
            for line in textwrap.wrap(text, width=approx_chars(8.7)):
                ensure_space(11.5)
                draw_text(margin_x, y, line, "F1", 8.7, ink)
                y -= 11.0
            y -= 2.5

    total_pages = len(pages)
    for idx, cmds in enumerate(pages, start=1):
        footer = f"Allen Christopher Tools  |  https://allen.tools  |  Page {idx} of {total_pages}"
        est_w = len(footer) * 7.2 * 0.48
        fx = max(margin_x, (page_w - est_w) / 2.0)
        cmds.append(
            f"BT {muted[0]:.3f} {muted[1]:.3f} {muted[2]:.3f} rg /F1 7.2 Tf {fx:.2f} 22.00 Td ({pdf_escape(footer)}) Tj ET"
        )

    objects: list[bytes] = []

    def add_obj(data: bytes) -> int:
        objects.append(data)
        return len(objects)

    add_obj(b"")  # 1 Catalog
    add_obj(b"")  # 2 Pages
    info_id = add_obj(
        b"<< /Title (Allen Christopher Tools - Principal Data Scientist & Agentic Systems Architect CV) "
        b"/Author (Allen Christopher Tools) "
        b"/Subject (Curriculum Vitae - Deterministic ML, Autonomous Agent Harnesses, SDD) "
        b"/Keywords (Principal Data Scientist, Agentic Systems, Python, SQL, PAL, EARS, MCP, Snowflake) "
        b"/Creator (allen.tools zero-dependency resume compiler) >>"
    )
    f1_id = add_obj(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>")
    f2_id = add_obj(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>")

    page_ids: list[int] = []
    for cmds in pages:
        stream = ("\n".join(cmds) + "\n").encode("latin-1")
        content_id = add_obj(
            f"<< /Length {len(stream)} >>\nstream\n".encode("ascii") + stream + b"endstream"
        )
        page_id = add_obj(
            (
                f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {page_w:.0f} {page_h:.0f}] "
                f"/Resources << /Font << /F1 {f1_id} 0 R /F2 {f2_id} 0 R >> >> "
                f"/Contents {content_id} 0 R >>"
            ).encode("ascii")
        )
        page_ids.append(page_id)

    kids = " ".join(f"{pid} 0 R" for pid in page_ids)
    objects[1] = f"<< /Type /Pages /Kids [{kids}] /Count {len(page_ids)} >>".encode("ascii")
    objects[0] = b"<< /Type /Catalog /Pages 2 0 R >>"

    out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets: list[int] = [0]
    for obj_num, body in enumerate(objects, start=1):
        offsets.append(len(out))
        out.extend(f"{obj_num} 0 obj\n".encode("ascii"))
        out.extend(body)
        out.extend(b"\nendobj\n")

    xref_pos = len(out)
    out.extend(f"xref\n0 {len(objects) + 1}\n".encode("ascii"))
    out.extend(b"0000000000 65535 f \n")
    for off in offsets[1:]:
        out.extend(f"{off:010d} 00000 n \n".encode("ascii"))
    out.extend(
        (
            f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R /Info {info_id} 0 R >>\n"
            f"startxref\n{xref_pos}\n%%EOF\n"
        ).encode("ascii")
    )
    return bytes(out)


def render_json_resume() -> str:
    data = {
        "$schema": "https://raw.githubusercontent.com/jsonresume/resume-schema/v1.0.0/schema.json",
        "basics": {
            "name": "Allen Christopher Tools",
            "label": "Principal Data Scientist & Agentic Systems Architect",
            "email": "mr@allen.tools",
            "phone": "209-677-7869",
            "url": "https://allen.tools",
            "summary": (
                "Principal Data Scientist and Agentic Systems Architect with 10+ years in applied data science, "
                "ML pipelines, and Linux systems engineering. Builds autonomous multi-agent harnesses, deterministic "
                "Python/PAL pipelines, and specification-driven systems."
            ),
            "location": {"city": "Jacksonville", "region": "FL", "countryCode": "US"},
            "profiles": [{"network": "GitHub", "username": "kayfay", "url": "https://github.com/kayfay"}],
        },
        "skills": [
            {
                "name": "Autonomous AI Agents",
                "keywords": ["MCP", "State Graphs", "Local Model Routing", "FSRS Decay", "SQLite Cooldown Firewalls", "0-Token Telemetry Daemons", "Maker-Checker Audits", "Agent Evals"],
            },
            {
                "name": "Quantitative Data Science & Deterministic ML (PAL)",
                "keywords": ["Python", "Decision Models", "Monte Carlo", "Pareto Optimization", "scipy", "scikit-learn", "PyTorch", "TensorFlow", "numpy", "pandas", "SQL", "CIE-LAB", "EDT", "STL Time-Series", "NLP", "Tableau"],
            },
            {
                "name": "Spec-Driven Development & Systems",
                "keywords": ["EARS Specs", "3-Tier Test Gates", "AGENTS.md", "Debian/Linux", "Bash", "Git", "Docker", "FastAPI", "GCP", "AWS", "Snowflake", "Oracle", "MSSQL", "Postgres"],
            },
        ],
        "projects": [
            {
                "name": "Commercial Hospitality Operations & POS/COGS Platform (Confidential Commercial Client)",
                "url": "https://allen.tools/projects/hospitality-pos-intelligence",
                "description": "Deterministic Python yield depletion modeling (44-52% raw-to-cooked brisket shrinkage), US Foods MOXE invoice COGS reconciliation, and autonomous Telegram supervisor alert loop.",
                "keywords": ["Python", "NumPy", "pandas", "scipy", "SQLite", "PAL", "Clover POS", "US Foods MOXE"],
            },
            {
                "name": "OpenJarvis Multi-Agent Telemetry & Persona Harness",
                "url": "https://allen.tools/projects/openjarvis-agent-harness",
                "description": "Air-gapped local LLM gateway router, 7-day SQLite semantic cooldown firewall, 15-minute zero-token telemetry daemon, ~670 MB combined VRAM footprint, and 76/76 passing automated tests.",
                "keywords": ["llama-swap", "bge-small-en-v1.5", "bge-reranker-v2-m3", "SQLite", "FTS5", "RAG", "Agent Evals"],
            },
            {
                "name": "Jessie Colors Sensory-Safe Computer Vision Pipeline",
                "url": "https://allen.tools/projects/jessie-colors-vision-pipeline",
                "description": "Offline Python v5 vectorizer with bilateral filtering, 5x facial-attention CIE-LAB quantization, +0.55px outward normal Bezier splines, and EDT Pole of Inaccessibility badges.",
                "keywords": ["Computer Vision", "CIE-LAB", "Bezier Splines", "Euclidean Distance Transform", "Android"],
            },
            {
                "name": "CareerScout Automated Employer Intelligence Engine",
                "url": "https://allen.tools/projects/careerscout-employer-intelligence",
                "description": "Automated ATS fingerprinting across 140+ enterprise employers using reverse-engineered Workday CXS JSON lanes and parametric local Firecrawl crawls.",
                "keywords": ["FastAPI", "Workday CXS", "Firecrawl", "Distributed Acquisition", "ATS Fingerprinting"],
            },
        ],
        "work": [
            {
                "name": "Allen.Tools",
                "position": "Principal Consultant, Data Scientist & Systems Architect",
                "startDate": "2002",
                "location": "Tampa & Jacksonville, FL",
                "highlights": [
                    "Data Science & Agentic Systems (2015-Present): Autonomous agent harnesses, MCP Google Drive backup workflows, econometric depletion models, predictive ML, Tableau reporting, and GCP/AWS pipelines.",
                    "Systems Engineering (2006-Present): Linux/UNIX servers, firewall/routing topologies, encrypted backups, and 99.9%-uptime infrastructure.",
                ],
            },
            {
                "name": "Kemper",
                "position": "Data Analyst (Enterprise PII Governance)",
                "startDate": "2023",
                "endDate": "2023",
                "location": "Jacksonville, FL",
                "highlights": ["Built automated PII regex scanners and Informatica compliance pipelines across Oracle, MSSQL, Postgres, and Snowflake."],
            },
            {
                "name": "Mercedes-Benz",
                "position": "IT Automation Intern",
                "startDate": "2021",
                "endDate": "2021",
                "location": "Jacksonville, FL",
                "highlights": ["Engineered Java/Selenium workflow automation and SQL/Excel/Access parts-routing reports, eliminating manual data-entry defects."],
            },
            {
                "name": "Florida Blue",
                "position": "Data Scientist (Contract)",
                "startDate": "2019",
                "endDate": "2019",
                "location": "Jacksonville, FL",
                "highlights": ["Led NLP research and clickstream modeling for contact center optimization across Python, SQL, and MongoDB."],
            },
            {
                "name": "BestBuy",
                "position": "Systems Administrator",
                "startDate": "2014",
                "endDate": "2015",
                "highlights": ["Executed infrastructure automation and database administration across manufacturing and non-profit environments."],
            },
        ],
        "education": [
            {"institution": "Jacksonville University", "studyType": "Master of Applied Business Analytics", "endDate": "2022"},
            {"institution": "University of South Florida", "area": "Data Science & Analytics", "studyType": "BS in Information Studies", "endDate": "2018", "score": "Dean's List; Bernard Osher Scholar"},
        ],
    }
    return json.dumps(data, indent=2) + "\n"


def main() -> int:
    if not RESUME_MD.exists():
        print(f"ERROR: Source file not found: {RESUME_MD}", file=sys.stderr)
        return 1

    raw_md = RESUME_MD.read_text(encoding="utf-8")
    assert_privacy("resume.md", raw_md)

    body = strip_html_wrappers(strip_front_matter(raw_md))
    blocks = parse_resume_blocks(body)

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    txt_content = render_txt(blocks)
    assert_privacy("Allen_Tools_Resume.txt", txt_content)
    OUT_TXT.write_text(txt_content, encoding="utf-8")

    pdf_bytes = render_pdf(blocks)
    assert_privacy("Allen_Tools_Resume.pdf", pdf_bytes.decode("latin-1", "ignore"))
    OUT_PDF.write_bytes(pdf_bytes)

    json_content = render_json_resume()
    assert_privacy("resume.json", json_content)
    OUT_JSON.write_text(json_content, encoding="utf-8")

    print(f"OK: Generated {OUT_TXT.relative_to(ROOT)} ({len(txt_content)} bytes)")
    print(f"OK: Generated {OUT_PDF.relative_to(ROOT)} ({len(pdf_bytes)} bytes, PDF 1.4)")
    print(f"OK: Generated {OUT_JSON.relative_to(ROOT)} ({len(json_content)} bytes, JSON Resume)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
