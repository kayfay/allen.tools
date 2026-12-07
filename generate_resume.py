#!/usr/bin/env python3
"""
Zero-dependency single-source resume compiler for allen.tools.
Compiles resume.md -> assets/downloads/Allen_Tools_Resume.txt
                   -> assets/downloads/Allen_Tools_Resume.pdf (PDF 1.4, Type1 Helvetica)
Enforces strict privacy guardrail before and after compilation.
"""

from __future__ import annotations

import os
import re
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESUME_MD = ROOT / "resume.md"
OUT_DIR = ROOT / "assets" / "downloads"
OUT_TXT = OUT_DIR / "Allen_Tools_Resume.txt"
OUT_PDF = OUT_DIR / "Allen_Tools_Resume.pdf"

PRIVACY_PATTERN = re.compile(r"yellow[ -]?ro" + r"se|yrb" + r"bq", re.IGNORECASE)
FORBIDDEN_LINKS = re.compile(r"linkedin\.com|science\.allen\.tools", re.IGNORECASE)


def strip_front_matter(text: str) -> str:
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            return parts[2].lstrip("\r\n")
    return text


def clean_inline_md(text: str) -> str:
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"\*(.+?)\*", r"\1", text)
    text = re.sub(r"`(.+?)`", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1 (\2)", text)
    replacements = {
        "\u2014": "--",
        "\u2013": "-",
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2022": "|",
        "\u00d7": "x",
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
        if not line or line == "---":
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
        elif line.startswith("**Email:**"):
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
            parts = [p.strip() for p in text.split("|")]
            mid = (len(parts) + 1) // 2
            line1 = " | ".join(parts[:mid])
            line2 = " | ".join(parts[mid:])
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
    """Minimal, deterministic, standards-compliant PDF 1.4 writer (US Letter)."""
    page_w, page_h = 612.0, 792.0
    margin_x = 46.0
    margin_top = 48.0
    margin_bottom = 48.0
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
        return max(30, int((usable_w - indent) / (font_size * 0.51)))

    def draw_text(x: float, y_pos: float, text: str, font: str, size: float, rgb: tuple[float, float, float] = (0.106, 0.102, 0.098)) -> None:
        r, g, b = rgb
        pages[-1].append(
            f"BT {r:.3f} {g:.3f} {b:.3f} rg /{font} {size:.1f} Tf {x:.2f} {y_pos:.2f} Td ({pdf_escape(text)}) Tj ET"
        )

    def draw_centered(y_pos: float, text: str, font: str, size: float, rgb: tuple[float, float, float] = (0.106, 0.102, 0.098)) -> None:
        est_w = len(text) * size * 0.50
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
            ensure_space(26)
            draw_centered(y, text, "F2", 18.0, ink)
            y -= 20.0
        elif kind == "subtitle":
            ensure_space(18)
            draw_centered(y, text, "F2", 11.0, rust)
            y -= 15.0
        elif kind == "contact":
            ensure_space(20)
            draw_centered(y, text, "F1", 8.8, muted)
            y -= 8.0
            draw_rule(y, rust, 1.0)
            y -= 14.0
        elif kind == "section":
            ensure_space(34)
            y -= 6.0
            draw_text(margin_x, y, text.upper(), "F2", 10.5, rust)
            y -= 4.0
            draw_rule(y)
            y -= 13.0
        elif kind == "subhead":
            ensure_space(24)
            y -= 3.0
            for line in textwrap.wrap(text, width=approx_chars(9.8)):
                ensure_space(13)
                draw_text(margin_x, y, line, "F2", 9.8, ink)
                y -= 12.5
        elif kind == "bullet":
            wrapped = textwrap.wrap(text, width=approx_chars(9.0, indent=12.0))
            for idx, line in enumerate(wrapped):
                ensure_space(12.5)
                if idx == 0:
                    draw_text(margin_x + 2.0, y, "-", "F2", 9.0, rust)
                draw_text(margin_x + 12.0, y, line, "F1", 9.0, ink)
                y -= 12.0
            y -= 1.5
        else:
            for line in textwrap.wrap(text, width=approx_chars(9.2)):
                ensure_space(12.5)
                draw_text(margin_x, y, line, "F1", 9.2, ink)
                y -= 12.2
            y -= 3.0

    # Add page footers
    total_pages = len(pages)
    for idx, cmds in enumerate(pages, start=1):
        footer = f"Allen Christopher Tools  |  https://allen.tools  |  Page {idx} of {total_pages}"
        est_w = len(footer) * 7.5 * 0.50
        fx = max(margin_x, (page_w - est_w) / 2.0)
        cmds.append(
            f"BT {muted[0]:.3f} {muted[1]:.3f} {muted[2]:.3f} rg /F1 7.5 Tf {fx:.2f} 24.00 Td ({pdf_escape(footer)}) Tj ET"
        )

    # Assemble PDF objects
    objects: list[bytes] = []

    def add_obj(data: bytes) -> int:
        objects.append(data)
        return len(objects)

    # Reserve IDs: 1=Catalog, 2=Pages, 3=Helvetica, 4=Helvetica-Bold
    add_obj(b"")  # 1
    add_obj(b"")  # 2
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
            f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\n"
            f"startxref\n{xref_pos}\n%%EOF\n"
        ).encode("ascii")
    )
    return bytes(out)


def main() -> int:
    if not RESUME_MD.exists():
        print(f"ERROR: Source file not found: {RESUME_MD}", file=sys.stderr)
        return 1

    raw_md = RESUME_MD.read_text(encoding="utf-8")
    assert_privacy("resume.md", raw_md)

    body = strip_front_matter(raw_md)
    blocks = parse_resume_blocks(body)

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    txt_content = render_txt(blocks)
    assert_privacy("Allen_Tools_Resume.txt", txt_content)
    OUT_TXT.write_text(txt_content, encoding="utf-8")

    pdf_bytes = render_pdf(blocks)
    assert_privacy("Allen_Tools_Resume.pdf", pdf_bytes.decode("latin-1", "ignore"))
    OUT_PDF.write_bytes(pdf_bytes)

    print(f"OK: Generated {OUT_TXT.relative_to(ROOT)} ({len(txt_content)} bytes)")
    print(f"OK: Generated {OUT_PDF.relative_to(ROOT)} ({len(pdf_bytes)} bytes, PDF 1.4)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
