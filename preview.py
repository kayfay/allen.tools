#!/usr/bin/env python3
"""
Zero-dependency local preview server for allen.tools Jekyll site.
Supports /, /resume, /contact, /writing, /writing/*, /projects/*, /llms.txt,
/llms-full.txt, /portfolio.json, /sitemap.xml, /robots.txt, /404.html, and
Jekyll Liquid {% include ... %} / {% if ... %} / relative_url directives.
"""

from __future__ import annotations

import http.server
import re
import socketserver
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PORT = 8787
SITE_URL = "https://allen.tools"
SITE_TITLE = "Allen Christopher Tools — Principal Data Scientist & Agentic Systems Architect"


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
    text = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    return text


def md_to_html(md: str) -> str:
    """Convert Markdown mixed with raw HTML blocks cleanly without wrapping raw HTML in <p> tags."""
    out: list[str] = []
    in_list = False
    in_code = False
    in_table = False
    in_raw_tag: str | None = None
    code_lang = ""
    code_lines: list[str] = []

    def close_list() -> None:
        nonlocal in_list
        if in_list:
            out.append("</ul>")
            in_list = False

    def close_table() -> None:
        nonlocal in_table
        if in_table:
            out.append("</tbody></table></div>")
            in_table = False

    for raw in md.splitlines():
        s = raw.strip()

        if in_raw_tag:
            out.append(raw)
            if f"</{in_raw_tag}>" in s.lower():
                in_raw_tag = None
            continue

        if in_code:
            if s.startswith("```"):
                esc = "\n".join(code_lines).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
                cls = f' class="language-{code_lang}"' if code_lang else ""
                out.append(f'<pre class="code-block" tabindex="0"><code{cls}>{esc}</code></pre>')
                in_code = False
                code_lines = []
                code_lang = ""
            else:
                code_lines.append(raw)
            continue

        if s.startswith("```"):
            close_list()
            close_table()
            in_code = True
            code_lang = s[3:].strip()
            code_lines = []
            continue

        # Raw multiline blocks passed through verbatim (never wrapped in <p>)
        m_raw = re.match(r"^<(svg|math|script|style)\b", s, re.I)
        if m_raw:
            close_list()
            close_table()
            out.append(raw)
            tag_name = m_raw.group(1).lower()
            if f"</{tag_name}>" not in s.lower() and not s.endswith("/>"):
                in_raw_tag = tag_name
            continue

        # Pass through raw HTML blocks (<script>, <svg>, <div...>, <section...>, etc.) verbatim
        if re.match(r"^<(?:!DOCTYPE|!--|div|/div|section|/section|header|/header|footer|/footer|nav|/nav|article|/article|aside|/aside|figure|/figure|figcaption|/figcaption|details|/details|summary|/summary|svg|/svg|canvas|/canvas|form|/form|fieldset|/fieldset|script|/script|ol|/ol|ul|/ul|li|/li|pre|/pre|table|/table|h[1-6]|p\b|blockquote|picture|dialog|/dialog|button|label|input|select|output|hr|br|a\b|span\b|img\b|rect\b|text\b|line\b|circle\b|path\b|g\b|/g|defs\b|/defs|marker\b|/marker|mrow|/mrow|msub|/msub|msup|/msup|mfrac|/mfrac|msqrt|/msqrt|mi\b|mn\b|mo\b|mtext\b|mspace\b|mover|/mover)", s, re.I):
            close_list()
            close_table()
            out.append(raw)
            continue

        if not s:
            close_list()
            close_table()
            continue

        if s == "---":
            close_list()
            close_table()
            out.append("<hr>")
        elif s.startswith("|") and s.endswith("|"):
            close_list()
            cells = [c.strip() for c in s.strip("|").split("|")]
            if all(re.match(r"^:?-{2,}:?$", c) for c in cells):
                continue
            if not in_table:
                out.append('<div class="table-scroll"><table class="editorial-table"><thead><tr>')
                out.append("".join(f'<th scope="col">{inline_md_to_html(c)}</th>' for c in cells))
                out.append("</tr></thead><tbody>")
                in_table = True
            else:
                out.append("<tr>" + "".join(f"<td>{inline_md_to_html(c)}</td>" for c in cells) + "</tr>")
        elif s.startswith("# "):
            close_list(); close_table()
            out.append(f"<h1>{inline_md_to_html(s[2:].strip())}</h1>")
        elif s.startswith("## "):
            close_list(); close_table()
            out.append(f"<h2>{inline_md_to_html(s[3:].strip())}</h2>")
        elif s.startswith("### "):
            close_list(); close_table()
            out.append(f"<h3>{inline_md_to_html(s[4:].strip())}</h3>")
        elif s.startswith("- "):
            close_table()
            if not in_list:
                out.append('<ul class="editorial-list">')
                in_list = True
            out.append(f"<li>{inline_md_to_html(s[2:].strip())}</li>")
        else:
            close_list(); close_table()
            out.append(f"<p>{inline_md_to_html(s)}</p>")

    close_list()
    close_table()
    return "\n".join(out)


def resolve_includes(text: str) -> str:
    def repl(m: re.Match[str]) -> str:
        inc_path = ROOT / "_includes" / m.group(1).strip()
        if inc_path.exists():
            return inc_path.read_text(encoding="utf-8")
        return ""
    return re.sub(r"\{%\s*include\s+([^\s%]+)\s*%\}", repl, text)


def resolve_liquid(s: str, page_url: str, page_title: str, page_desc: str, meta: dict[str, str]) -> str:
    s = resolve_includes(s)
    s = re.sub(r"\{%\s*if page\.title\s*%\}.*?\{%\s*endif\s*%\}", f"{page_title} — " if page_title else "", s, flags=re.S)
    s = re.sub(r"\{%\s*if page\.prev_url\s*%\}(.*?)\{%\s*endif\s*%\}", lambda m: m.group(1) if meta.get("prev_url") else "", s, flags=re.S)
    s = re.sub(r"\{%\s*if page\.next_url\s*%\}(.*?)\{%\s*endif\s*%\}", lambda m: m.group(1) if meta.get("next_url") else "", s, flags=re.S)
    s = re.sub(r"\{%\s*if page\.og_image\s*%\}(.*?)\{%\s*else\s*%\}(.*?)\{%\s*endif\s*%\}", lambda m: m.group(1) if meta.get("og_image") else m.group(2), s, flags=re.S)
    s = re.sub(r"\{%\s*if page\.url == '([^']+)'\s*%\}(.*?)\{%\s*endif\s*%\}", lambda m: m.group(2) if page_url == m.group(1) else "", s, flags=re.S)
    s = re.sub(r"\{\{\s*page\.og_image\s*\}\}", meta.get("og_image", "/me.jpg"), s)
    s = re.sub(r"\{\{\s*page\.url\s*\|\s*absolute_url\s*\}\}", f"{SITE_URL}{page_url}", s)
    s = re.sub(r"\{\{\s*page\.prev_url\s*\|\s*relative_url\s*\}\}", meta.get("prev_url", ""), s)
    s = re.sub(r"\{\{\s*page\.next_url\s*\|\s*relative_url\s*\}\}", meta.get("next_url", ""), s)
    s = re.sub(r"\{\{\s*page\.url\s*\}\}", page_url, s)
    s = re.sub(r"\{\{\s*site\.title\s*\}\}", SITE_TITLE, s)
    s = re.sub(r"\{\{\s*site\.url\s*\}\}", SITE_URL, s)
    s = re.sub(r"\{\{\s*page\.description\s*\|\s*default:\s*site\.description\s*\}\}", page_desc, s)
    s = re.sub(r"\{\{\s*site\.time\s*\|\s*date:\s*'%s'\s*\}\}", "dev", s)
    s = re.sub(r"\{\{\s*'([^']+)'\s*\|\s*relative_url\s*\}\}", r"\1", s)
    s = re.sub(r'\{\{\s*"([^"]+)"\s*\|\s*relative_url\s*\}\}', r"\1", s)
    return s


def render_jekyll_page(md_path: Path, is_markdown_only: bool, page_url: str = "/") -> bytes:
    raw = md_path.read_text(encoding="utf-8")
    meta, body = strip_front_matter(raw)
    layout_name = meta.get("layout", "default")
    layout_path = ROOT / "_layouts" / f"{layout_name}.html"
    if not layout_path.exists():
        layout_path = ROOT / "_layouts" / "default.html"
    layout = layout_path.read_text(encoding="utf-8")
    # Support nested layout inheritance (e.g. project -> default)
    l_meta, l_body = strip_front_matter(layout)
    if l_meta.get("layout") and l_meta["layout"] != layout_name:
        parent_path = ROOT / "_layouts" / f"{l_meta['layout']}.html"
        if parent_path.exists():
            parent_html = parent_path.read_text(encoding="utf-8")
            layout = parent_html.replace("{{ content }}", l_body)
        else:
            layout = l_body
    else:
        layout = l_body

    body = resolve_includes(body)
    if is_markdown_only:
        body = md_to_html(body)

    title = meta.get("title", "Executive Dossier")
    desc = meta.get(
        "description",
        "Principal Data Scientist, Autonomous Agentic Systems Architect, and Specification-Driven Engineering Lead.",
    )
    html = layout.replace("{{ content }}", body)
    html = resolve_liquid(html, page_url, title, desc, meta)
    # Render metadata fields used inside _layouts/project.html and _layouts/article.html
    for k, v in meta.items():
        html = html.replace(f"{{{{ page.{k} }}}}", v)
    html = re.sub(r"\{\{\s*page\.[a-z_]+\s*\}\}", "", html)
    return html.encode("utf-8")


class PreviewHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self) -> None:
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_HEAD(self) -> None:
        self._handle_request(send_body=False)

    def do_GET(self) -> None:
        self._handle_request(send_body=True)

    def _handle_request(self, send_body: bool) -> None:
        clean_path = self.path.split("?", 1)[0].split("#", 1)[0].rstrip("/") or "/"
        status = 200
        if clean_path in ("/", "/index.html"):
            payload = render_jekyll_page(ROOT / "index.md", is_markdown_only=False, page_url="/")
        elif clean_path in ("/resume", "/resume.html"):
            payload = render_jekyll_page(ROOT / "resume.md", is_markdown_only=True, page_url="/resume")
        elif clean_path in ("/contact", "/contact.html"):
            payload = render_jekyll_page(ROOT / "contact.md", is_markdown_only=True, page_url="/contact")
        elif clean_path in ("/writing", "/writing.html"):
            payload = render_jekyll_page(ROOT / "writing.md", is_markdown_only=True, page_url="/writing")
        elif clean_path.startswith("/projects/"):
            slug = clean_path.removeprefix("/projects/").removesuffix(".html")
            target = ROOT / "projects" / f"{slug}.md"
            if target.exists():
                payload = render_jekyll_page(target, is_markdown_only=True, page_url=f"/projects/{slug}")
            else:
                status = 404
                payload = render_jekyll_page(ROOT / "404.html", is_markdown_only=True, page_url=clean_path)
        elif clean_path.startswith("/writing/"):
            slug = clean_path.removeprefix("/writing/").removesuffix(".html")
            target = ROOT / "writing" / f"{slug}.md"
            if target.exists():
                payload = render_jekyll_page(target, is_markdown_only=True, page_url=f"/writing/{slug}")
            else:
                status = 404
                payload = render_jekyll_page(ROOT / "404.html", is_markdown_only=True, page_url=clean_path)
        else:
            candidate = ROOT / clean_path.lstrip("/")
            if candidate.exists() and candidate.is_file():
                if send_body:
                    super().do_GET()
                else:
                    super().do_HEAD()
                return
            status = 404
            payload = render_jekyll_page(ROOT / "404.html", is_markdown_only=True, page_url=clean_path)

        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        if send_body:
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
        print(f"Routes: /, /resume, /contact, /writing, /projects/*, /writing/*, /.loop/simulation_dashboard.html", flush=True)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
