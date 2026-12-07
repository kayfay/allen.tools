# AGENTS.md — Standing Blueprint for `allen.tools`

## 1. Mission & Positioning
- **Repository:** `kayfay/allen.tools` (GitHub Pages / Jekyll static site at `https://allen.tools`)
- **Identity:** Allen Christopher Tools — **Principal Data Scientist, Autonomous Agentic Systems Architect, and Specification-Driven Engineering Lead**
- **Core Triad:**
  1. Autonomous AI Agents & Multi-Agent Harness Architecture
  2. Quantitative Data Science & Deterministic ML (PAL boundaries)
  3. Specification-Driven Development (SDD) & Systems Reliability

## 2. Architecture & Asset Directories
- `_config.yml` — Jekyll site configuration (GitHub Pages compatible, zero unsupported plugins)
- `_layouts/default.html` — Warm Editorial two-column sticky-rail layout (responsive 390px–4K)
- `assets/css/style.css` — Design tokens, typography, `<details>` ASCII diagram styling, print/mobile rules
- `assets/downloads/` — Compiled resume deliverables (`Allen_Tools_Resume.pdf`, `Allen_Tools_Resume.txt`)
- `index.md` — Executive portfolio & sanitized production case studies
- `resume.md` — Single-source-of-truth Markdown CV (compiles to PDF + TXT via Python)
- `generate_resume.py` — Zero-external-dependency Python compiler (`resume.md` -> PDF + TXT)
- `read_resume_source.py` — Parser/parity verifier for `resume.md` and `index.md`
- `backups/` — Pre-overhaul baseline archives (excluded from site output)
- `.loop/` — Durable externalized state (`prd.json`, `patterns.md`, `log.md`)

## 3. Build & Verification Commands
- **Jekyll Build (when Ruby/Bundler installed):** `bundle exec jekyll build`
- **Resume Compilation (Tier 1/2):** `python3 generate_resume.py`
- **Source Parity Check:** `python3 read_resume_source.py --verify-parity`
- **Privacy Guardrail (Mandatory Tier 1 Gate):**
  ```bash
  ! grep -riE "yellow[ -]?rose|yrbbq" index.md resume.md _layouts/ assets/ generate_resume.py read_resume_source.py
  ```
  Must exit `0` (zero matches).

## 4. Hard Invariants & Guardrails
- **Privacy Invariant:** Strictly zero mentions of private hospitality/restaurant brand names or trade marks anywhere in published site files, comments, metadata, or generated CV deliverables. Refer solely to **Commercial Hospitality & Smokehouse POS/COGS Platform (Confidential Commercial Client)**.
- **Contact Invariant:** Use `mr@allen.tools` (with copy-to-clipboard UX) and `https://github.com/kayfay`. Do NOT include deactivated LinkedIn or `science.allen.tools` links.
- **No Production Edits Before Spec Approval:** All changes to `_config.yml`, `_layouts/`, `assets/`, `index.md`, `resume.md`, `generate_resume.py`, and `read_resume_source.py` are gated behind user approval of `SPEC.md`, `DESIGN.md`, and `PLAN.md`.
- **Single-Source Parity:** `index.md` and `resume.md` must stay factually aligned on titles, dates, metrics, and case studies.

## 5. Tone, Voice & Engineering Standards
- **Voice:** Quantitative, systems-first, authoritative, and evidence-grounded.
- **Forbidden Fluff:** No generic "vibe coding" hype, no vague "passionate about AI" filler. Foreground concrete mechanisms: latency/token budgets, FSRS decay, SQLite cooldown firewalls, deterministic Python math (`scipy`, `numpy`, `sklearn`, `pandas`), CIE-LAB/EDT vision math, and EARS/3-tier verification gates.
- **Visual Aesthetic:** Warm Editorial (`#FBF9F5` paper, `#F3EFE7` rail, `#1B1A19` ink, `#943820` rust accent, `Newsreader` + `Inter` + `JetBrains Mono`). Zero heavy JS frameworks.
