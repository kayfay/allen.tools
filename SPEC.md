# SPEC.md — Functional & Non-Functional Specification (`allen.tools`)

**Status:** Draft (Pending Phase 5 Approval)  
**Format:** EARS (Easy Approach to Requirements Syntax)  
**Target Branch:** `feature/agentic-ds-cv-overhaul`

---

## 1. Executive Positioning & Narrative Requirements

- **REQ-POS-01 (Ubiquitous):** THE SYSTEM SHALL position Allen Christopher Tools as a **Principal Data Scientist, Autonomous Agentic Systems Architect, and Specification-Driven Engineering Lead** across `index.md`, `resume.md`, and all compiled CV deliverables.
- **REQ-POS-02 (Ubiquitous):** THE SYSTEM SHALL structure core technical capabilities around the **3-Pillar Competency Triad**:
  1. **Autonomous AI Agents & Multi-Agent Harness Architecture** (state machine loops, FreeLLMAPI local routing, MCP tool contracts, FSRS power-law memory decay, SQLite cooldown firewalls, zero-token-waste background telemetry daemons, adversarial maker-checker verification).
  2. **Quantitative Data Science & Deterministic ML (PAL)** (econometric depletion/yield modeling, time-series forecasting, CIE-LAB / bilateral / EDT computer vision, statistical hypothesis testing offloaded strictly to deterministic Python: `scipy`, `sklearn`, `numpy`, `pandas`).
  3. **Specification-Driven Development (SDD) & Systems Reliability** (EARS requirements, behavioral invariants, 3-tier deterministic testing gates, `AGENTS.md` blueprints, zero-trust permission boundaries, Unix/Linux runtime administration).
- **REQ-POS-03 (Unwanted Behavior):** THE SYSTEM SHALL NOT contain generic "vibe coding" clichés, unsupported buzzwords, or links to deactivated accounts (LinkedIn, `science.allen.tools`).

---

## 2. Privacy & Anonymization Invariants

- **REQ-PRIV-01 (Unwanted Behavior):** THE SYSTEM SHALL NOT contain any occurrence of private hospitality client brand names, trade marks, or abbreviations (regex `yellow[ -]?rose|yrbbq`, case-insensitive) in `index.md`, `resume.md`, `_layouts/`, `assets/`, `generate_resume.py`, `read_resume_source.py`, or any compiled PDF/TXT output.
- **REQ-PRIV-02 (Ubiquitous):** THE SYSTEM SHALL describe the commercial hospitality engagement strictly as **Commercial Hospitality & Smokehouse POS/COGS Platform (Confidential Commercial Client)**.
- **REQ-PRIV-03 (Event-Driven):** WHEN `generate_resume.py` or `read_resume_source.py` executes, THE SYSTEM SHALL run an automated privacy regex assertion over source and generated files and exit with a non-zero status code if any forbidden token is detected.

---

## 3. Production Case Studies & Expandable Architecture Diagrams

- **REQ-CASE-01 (Ubiquitous):** THE SYSTEM SHALL present four evidence-grounded production case studies on `index.md` (with synchronized summaries in `resume.md`):
  1. **Commercial Hospitality Operations & POS/COGS Platform (Confidential Commercial Client)** — Live Clover POS transaction streaming, raw-to-cooked yield degradation modeling (44–52% brisket shrink & trim loss), US Foods MOXE electronic invoice COGS reconciliation & price-spike anomaly detection, and autonomous multi-agent Telegram supervisor alert loop.
  2. **OpenJarvis Multi-Agent Telemetry & Persona Harness** — Air-gapped zero-cost LLM gateway router (`FreeLLMAPI`) with automatic backoff/jitter, Dr. Cox analytics agent with 7-day rolling SQLite semantic deduplication firewall and deterministic Python ML tool execution, and 15-minute background telemetry daemon consuming zero LLM tokens during nominal operations.
  3. **Jessie Colors Sensory-Safe Computer Vision Pipeline** — Native Android graphics app backed by an offline Python v5 facial-attention vectorizer: bilateral edge filtering, 5× facial-attention CIE-LAB color quantization, crack-free Bezier splines (+0.55px outward normal shift), and Euclidean Distance Transform (EDT) Pole of Inaccessibility number badging.
  4. **CareerScout Automated Employer Intelligence Engine** — High-yield multi-lane job scraping architecture reverse-engineering Workday CXS JSON endpoints, parametric local Firecrawl browser crawls, and automated ATS detection across 140+ enterprise employers.
- **REQ-CASE-02 (Event-Driven):** WHEN a visitor expands a case study's `<details>` architecture block, THE SYSTEM SHALL reveal a crisp, monospace ASCII system architecture diagram illustrating data flow, deterministic boundaries, and agentic/ETL loops without breaking horizontal layout.

---

## 4. Call-to-Action (CTA) & Navigation Requirements

- **REQ-CTA-01 (Ubiquitous):** THE SYSTEM SHALL render primary CTAs at both the top (sticky sidebar + hero action bar) and bottom (`Direct Dialogue` signoff) of `index.md`, offering:
  - Direct email (`mr@allen.tools`) with one-click copy-to-clipboard feedback and `mailto:` fallback
  - Downloadable CV links (`Allen_Tools_Resume.pdf` and `Allen_Tools_Resume.txt`, plus web view `/resume`)
  - GitHub profile link (`https://github.com/kayfay`)
  - Framing oriented toward **Principal Data Science, Agentic Systems Architecture roles, and technical advisory**.
- **REQ-CTA-02 (Event-Driven):** WHEN a user clicks the "Copy Email" button, THE SYSTEM SHALL copy `mr@allen.tools` to the clipboard (with a graceful fallback if `navigator.clipboard` is unavailable) and display a temporary confirmation state (`Copied: mr@allen.tools`).

---

## 5. Site Architecture & Responsive Layout Requirements

- **REQ-ARCH-01 (Ubiquitous):** THE SYSTEM SHALL operate as a root-level Jekyll / GitHub Pages static site (`_config.yml`, `_layouts/default.html`, `assets/css/style.css`, `index.md`, `resume.md`) with zero client-side JavaScript frameworks (only minimal vanilla JS for clipboard copy).
- **REQ-ARCH-02 (Ubiquitous):** THE SYSTEM SHALL remove or supersede any root `index.html` that would shadow Jekyll's `index.md`, and configure `_config.yml` `exclude:` to omit non-site artifacts (`backups/`, `legacy-jekyll/`, `.loop/`, `node_modules/`, `src/`, `SDD.md`, `SPEC.md`, `DESIGN.md`, `PLAN.md`, `AGENTS.md`).
- **REQ-RESP-01 (State-Driven):** WHILE the viewport width is between `390px` and `860px`, THE SYSTEM SHALL collapse the two-column sticky-rail layout into a single vertical column with zero horizontal page overflow (`scrollWidth <= clientWidth`), and ASCII `<pre>` diagrams SHALL scroll cleanly inside their own container (`overflow-x: auto`).
- **REQ-RESP-02 (State-Driven):** WHILE the viewport width is greater than `860px` (up to 4K), THE SYSTEM SHALL render the Warm Editorial two-column layout (`290px` sticky left rail + readable prose measure inside a `1140px` centered container).

---

## 6. Single-Source Resume Compiler & Parity Invariants

- **REQ-GEN-01 (Event-Driven):** WHEN `python3 generate_resume.py` is executed using only the Python 3 standard library, THE SYSTEM SHALL parse `resume.md` and emit:
  - `assets/downloads/Allen_Tools_Resume.txt` (ATS-clean plain text CV)
  - `assets/downloads/Allen_Tools_Resume.pdf` (valid, multi-page-safe, human-readable PDF 1.4 document with clean typography and margins)
  and exit with code `0`.
- **REQ-GEN-02 (Event-Driven):** WHEN `python3 read_resume_source.py --verify-parity` is executed, THE SYSTEM SHALL verify that key entities (contact email, GitHub handle, core triad pillars, all 4 case studies, career roles/years, and degrees) appear consistently across `index.md` and `resume.md` and that zero forbidden privacy tokens exist, exiting `0` on pass and non-zero on drift or leak.
