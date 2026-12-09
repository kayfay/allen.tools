# allen.tools — Executive Dossier & Specification-Driven Portfolio

Live site: **[https://allen.tools](https://allen.tools)**

A zero-build, specification-driven static portfolio and resume compiler for **Allen Christopher Tools** (Principal Data Scientist & Agentic Systems Architect).

## Architecture & Tradeoffs

- **Zero-Build Static HTML/CSS over SPA Frameworks:** Chose plain Jekyll/Markdown + static CSS (`_layouts/default.html`, `index.md`, `resume.md`, `assets/css/style.css`) instead of React/Next.js. *Tradeoff:* less client-side interactivity in exchange for sub-second HTML loads (`< 0.5s`), 100% crawler/ATS readability without JavaScript, and zero bundler maintenance.
- **Desktop-Sacred Mobile Isolation:** All mobile dossier UI is isolated behind `@media (max-width: 767px)` so desktop (`>= 768px`) remains completely unaffected by mobile layout iterations.
- **Single-Source Resume Compilation:** `generate_resume.py` and `read_resume_source.py` compile `resume.md` into ATS-friendly PDF and plain-text downloads (`assets/downloads/`) so web, PDF, and TXT stay in sync.
- **Deterministic Verification Gates:** GitHub Actions CI (`.github/workflows/ci.yml`) validates Python script compilation, required site artifacts (`index.md`, `resume.md`, `robots.txt`, `sitemap.xml`), and enforces strict privacy invariants on every push.

## Local Preview & Verification

```bash
# Local preview server on http://localhost:8787
python3 preview.py

# Compile PDF & plain-text resume artifacts
python3 generate_resume.py
```

## License

MIT — see [LICENSE](LICENSE).
