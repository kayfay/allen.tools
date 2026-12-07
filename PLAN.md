# PLAN.md — Implementation Milestones & Verification Plan

**Status:** Draft (Pending Phase 5 Approval)  
**Branch:** `feature/agentic-ds-cv-overhaul`

---

## Milestone 1: Jekyll Root Architecture & Warm Editorial Theme (Story S1)
1. Configure root `_config.yml` for GitHub Pages compatibility (title, description, url `https://allen.tools`, markdown `kramdown`, clean `exclude:` list omitting `backups/`, `legacy-jekyll/`, `.loop/`, `node_modules/`, `src/`, and spec docs).
2. Create `_layouts/default.html` implementing the Warm Editorial two-column sticky-rail layout with:
   - Avatar (`me.jpg`), identity block, Dossier Index nav, Direct Channels (`mr@allen.tools` copy button + `mailto:`, GitHub `@kayfay`, PDF/TXT resume download links, `/resume` link), and availability badge.
   - Minimal vanilla JS (~20 lines) for copy-to-clipboard with graceful fallback and live status feedback.
3. Create `assets/css/style.css` porting the Warm Editorial tokens, responsive `<= 860px` / `390px` rules, triad matrix grid, case study cards, `<details class="arch-diagram">` styling, and print stylesheet.
4. Remove root standalone `index.html` (safely archived in `backups/archive_pre_cv_overhaul_20261207.tar.gz`) so GitHub Pages / Jekyll serves `index.md` cleanly.

## Milestone 2: Executive Positioning & 3-Pillar Competency Triad (Story S2)
1. Author `index.md` Chapters 01 & 02:
   - Executive headline: *"Principal Data Scientist & Agentic Systems Architect specializing in autonomous agent harnesses, deterministic machine learning, and specification-driven development."*
   - Operating philosophy blockquote + top CTA bar.
   - 3-Pillar Technical Competency Matrix (Autonomous AI Agents, Quantitative Data Science & Deterministic ML/PAL, Specification-Driven Development & Systems Reliability).
2. Synchronize executive summary and competency triad into `resume.md`.

## Milestone 3: Sanitized Production Case Studies & ASCII Blueprints (Story S3)
1. Author `index.md` Chapter 03 with 4 evidence-grounded case studies, each containing a collapsible `<details class="arch-diagram">` ASCII blueprint:
   - **3.1 Commercial Hospitality Operations & POS/COGS Platform (Confidential Commercial Client)** — Strictly anonymized.
   - **3.2 OpenJarvis Multi-Agent Harness & FreeLLMAPI Routing**
   - **3.3 Jessie Colors Android Vision Engine**
   - **3.4 CareerScout Automated Employer Intelligence Engine**
2. Mirror concise, high-signal project summaries in `resume.md`.

## Milestone 4: Foundational Systems History & Direct Dialogue CTA (Story S4)
1. Author `index.md` Chapters 04 & 05:
   - 15+ years systems foundation (Allen.Tools 2002–Present, Kemper 2023, Mercedes-Benz 2021, Florida Blue 2019, BestBuy 2014–2015) highlighting Unix/Linux, Debian, C, Python, Shell, Git, Docker, and enterprise data governance.
   - Education: Master of Applied Business Analytics (Jacksonville University, 2022) & BS Information Studies — Data Science & Analytics (University of South Florida, 2018).
   - Bottom `Direct Dialogue` signoff CTA box.
2. Synchronize chronological history and education in `resume.md`.

## Milestone 5: Single-Source Resume Compiler & Parity Verifier (Story S5)
1. Implement zero-dependency `generate_resume.py` (Python 3 stdlib only):
   - Strips YAML front matter from `resume.md`.
   - Runs built-in privacy regex check (`yellow[ -]?rose|yrbbq`).
   - Compiles `assets/downloads/Allen_Tools_Resume.txt` and `assets/downloads/Allen_Tools_Resume.pdf`.
2. Implement `read_resume_source.py`:
   - Parses `resume.md` and `index.md` and verifies factual parity (`--verify-parity`), YAML front matter validity, and zero privacy leaks.
3. Run both scripts and commit generated deliverables to `assets/downloads/`.

## Milestone 6: Deterministic Testing Gates & Adversarial Critic Sign-Off (Story S6)
1. **Tier 1 (0 Token Cost):**
   - Privacy grep assertion exits `0` across all site files and generated deliverables.
   - YAML front matter validation via Python `yaml.safe_load` passes on `index.md`, `resume.md`, and `_config.yml`.
   - `python3 generate_resume.py` exits `0` and produces non-empty valid PDF (`%PDF-1.4`) + TXT.
2. **Tier 2 (Formatting, Layout & Parity):**
   - `python3 read_resume_source.py --verify-parity` exits `0`.
   - Verify rendered HTML structure & CSS responsive rules (zero overflow at `390px` mobile width, valid `<details>` blocks, working relative links).
3. **Adversarial Critic Subagent:**
   - Independent review checking credibility, typography, strict privacy compliance, absence of "vibe coding" fluff, and real agentic/DS/SDD depth. Must score **>= 9.5/10**.
4. Update `.loop/prd.json` (`passes: true` only after all gates pass) and append verification evidence to `.loop/log.md`.
5. Enter **Phase 8 Pause Gateway** for final human review.
