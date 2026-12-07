#!/usr/bin/env python3
"""
Zero-dependency local preview server for allen.tools Jekyll site.
Serves `/` (index.md), `/resume` (resume.md), and static assets on http://localhost:8080.
"""

from __future__ import annotations

import http.server
import os
import re
import socketserver
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PORT = 8787


def strip_front_matter(raw: str) -> tuple[dict[str, str], str]:
    meta: dict[str, str] = {}
    if raw.startswith("---"):
        parts = raw.split("---", 2)
        if len(parts) == 3:
            for line in parts[1].splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip().strip('"').strip("'")
            return meta, parts[2].lstrip("\r\n")
    return meta, raw


def inline_md_to_html(text: str) -> str:
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    return text


def simple_md_to_html(md: str) -> str:
    out: list[str] = []
    in_list = False
    for raw in md.splitlines():
        line = raw.strip()
        if not line:
            if in_list:
                out.append("</ul>")
                in_list = False
            continue
        if line == "---":
            if in_list:
                out.append("</ul>")
                in_list = False
            out.append("<hr>")
        elif line.startswith("# "):
            if in_list:
                out.append("</ul>")
                in_list = False
            out.append(f"<h1>{inline_md_to_html(line[2:].strip())}</h1>")
        elif line.startswith("## "):
            if in_list:
                out.append("</ul>")
                in_list = False
            out.append(f"<h2>{inline_md_to_html(line[3:].strip())}</h2>")
        elif line.startswith("### "):
            if in_list:
                out.append("</ul>")
                in_list = False
            out.append(f"<h3>{inline_md_to_html(line[4:].strip())}</h3>")
        elif line.startswith("- "):
            if not in_list:
                out.append('<ul class="editorial-list">')
                in_list = True
            out.append(f"<li>{inline_md_to_html(line[2:].strip())}</li>")
        else:
            if in_list:
                out.append("</ul>")
                in_list = False
            out.append(f"<p>{inline_md_to_html(line)}</p>")
    if in_list:
        out.append("</ul>")
    return "\n".join(out)


def render_jekyll_page(md_path: Path, is_markdown_only: bool) -> bytes:
    layout = (ROOT / "_layouts" / "default.html").read_text(encoding="utf-8")
    raw = md_path.read_text(encoding="utf-8")
    meta, body = strip_front_matter(raw)

    if is_markdown_only:
        body = simple_md_to_html(body)

    # Resolve Liquid {{ '...' | relative_url }} in both layout and body
    def resolve_liquid(s: str) -> str:
        s = re.sub(r"\{\{\s*'([^']+)'\s*\|\s*relative_url\s*\}\}", r"\1", s)
        s = re.sub(r'\{\{\s*"([^"]+)"\s*\|\s*relative_url\s*\}\}', r"\1", s)
        return s

    title = meta.get("title", "Executive Dossier")
    desc = meta.get(
        "description",
        "Principal Data Scientist, Autonomous Agentic Systems Architect, and Specification-Driven Engineering Lead.",
    )
    site_title = "Allen Christopher Tools — Principal Data Scientist & Agentic Systems Architect"

    html = layout
    html = re.sub(
        r"\{%\s*if page\.title\s*%\}.*?\{%\s*endif\s*%\}",
        f"{title} — " if title else "",
        html,
    )
    html = html.replace("{{ site.title }}", site_title)
    html = html.replace("{{ page.description | default: site.description }}", desc)
    html = html.replace("{{ content }}", body)
    html = resolve_liquid(html)
    return html.encode("utf-8")


class PreviewHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_GET(self) -> None:
        clean_path = self.path.split("?", 1)[0].split("#", 1)[0]
        if clean_path in ("/", "/index.html"):
            payload = render_jekyll_page(ROOT / "index.md", is_markdown_only=False)
        elif clean_path in ("/resume", "/resume/", "/resume.html"):
            payload = render_jekyll_page(ROOT / "resume.md", is_markdown_only=True)
        else:
            super().do_GET()
            return

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


def main() -> None:
    socketserver.TCPServer.allow_reuse_address = True
    chosen_port = PORT
    try:
        httpd = socketserver.TCPServer(("127.0.0.1", chosen_port), PreviewHandler)
    except OSError:
        httpd = socketserver.TCPServer(("127.0.0.1", 0), PreviewHandler)
        chosen_port = httpd.server_address[1]
    with httpd:
        print(f"Serving local preview at http://localhost:{chosen_port}", flush=True)
        print(f"Web CV preview at      http://localhost:{chosen_port}/resume", flush=True)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
