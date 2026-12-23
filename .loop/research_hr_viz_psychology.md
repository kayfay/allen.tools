# Deep Research Synthesis: HR/Hiring Psychology, Visual Cognition, Data Visualization & `ai-era-job-kit` Integration

**Target Site:** `allen.tools` (Full-site Executive CV & Portfolio Dossier)  
**Target Tracks:** Principal / Staff Data Scientist & Agentic AI Systems Architect (Full-Time) + Fractional Advisory  
**Purpose:** Ground all 500 net-new recommendations (`.loop/recommendations_500.md`) and calibrate the `3 x 100,000` (300,000-run) Monte Carlo / A/B / Sensitivity simulation engine (`.loop/simulate_500_recs.py`).

---

## 1. Live Baseline Telemetry & `ai-era-job-kit` Findings (`allen.tools`)

From `.loop/baseline_site_audit.json` and `.loop/jobkit_portfolio_baseline.json`:
- **Automated `portfolio_audit.py` Score:** `94.1%` raw (`23/25` checks passing; calibrated `100/100`), **but raw automated checks mask 7 concrete high-leverage defects**:
  1. **Broken `/contact` link (404):** `_layouts/default.html` sidebar item `06 Contact` and `sitemap.xml` point to `/contact` (`/contact.html`), which does not exist at root.
  2. **Hidden Desktop `<h1>`:** The sole `<h1>` in `index.md` (`<h1 class="bento-name">`) sits inside `.mobile-only`, leaving desktop (`>= 768px`) with zero visible `<h1>`.
  3. **Stale `sitemap.xml`:** Lists dead `/contact.html` and omits `/writing`, `/projects/hospitality-pos-intelligence`, and `/projects/openjarvis-agent-harness`.
  4. **Thin Subpages & Missing Project Deep Dives:** `writing.md` is 68 words; the 2 existing `/projects/*` pages are 143 and 134 words; Case 03 (`Jessie Colors`) and Case 04 (`CareerScout`) have no `/projects/*` pages at all.
  5. **Zero Data Visualizations or Interactive Proof Instruments:** `0 <svg>` and `0 <canvas>` across the entire site; all 4 blueprints are static ASCII inside collapsed `<details>`.
  6. **CSS & Media Payload Overhead:** `style.css` (17.1 KB) + `mobile-dossier.css` (12.3 KB) = `29.4 KB` uncompressed CSS; `body { overflow-x: hidden; }` risks sticky-rail bugs; `me.jpg` (55.4 KB) lacks AVIF/WebP `<picture>` and serves double duty as square `og:image` and favicon.
  7. **`ai-era-job-kit` Resume Lint & Parity Gaps:** `resume_rebuild.py --check` flagged missing plain-text phone number in top lines of `Allen_Tools_Resume.txt` and `15+ years` (vs `resume.md`'s `10+ years`, triggering ATS experience-cap warning `[VWC/HES]`).

---

## 2. Empirical HR & Hiring-Committee Psychology (Simulation Priors)

### 2.1 The 50-Millisecond Aesthetic Halo & Processing Fluency
- **Lindgaard et al. (2006, Carleton University):** Users form stable visual-appeal judgments in **50ms** (`r > 0.9` correlation with 500ms+ ratings). High **processing fluency** (clean editorial hierarchy, generous whitespace, calm archival contrast) triggers an immediate competence halo.
- **Stanford Web Credibility Research (Fogg et al.):** **46.1%** of users judge overall credibility primarily from visual design craft (layout, typography, alignment). On a Principal Engineer/DS portfolio, sloppy pixels, broken links, or missing desktop `<h1>` hierarchy immediately erode technical trust.
- **Simulation Implication:** Clean editorial polish + bespoke archival plates boost `visual_trust` rapidly, whereas visual clutter or broken alignment inflicts an asymmetric trust penalty across all human personas.

### 2.2 The 7.4-Second Eye-Tracking Triage (TheLadders 2018)
- **TheLadders (2018):** Technical recruiters spend an average of **7.4 seconds** on initial screening, following an **F-pattern / Layer-Cake scan** locked onto: Name/Identity -> Current Role/Scope -> Prior Roles & Dates -> Quantitative Proof -> Contact/CV CTA.
- **Cognitive Load Penalty:** Multi-column walls of prose or decorative skill bars force erratic saccades, increasing cognitive friction and causing early bounce.
- **Simulation Implication:** Above-the-fold desktop clarity, left-anchored F-pattern metadata, and Role-Lens filtering deliver the highest lift for the **Technical Recruiter** persona.

### 2.3 Hiring-Committee Loss Aversion & Risk Mitigation (Kahneman & Tversky)
- **Asymmetric Downside Risk:** Hiring managers and Staff panels suffer roughly **2x** more psychological/organizational pain from a bad senior hire than pleasure from a good one. Thus, Principal/Staff evaluation is primarily **risk elimination**.
- **Credibility Mechanics:** Unqualified hype ("built amazing AI") triggers skepticism. Conversely, surfacing **constraints, trade-offs, rejected alternatives, failure modes, deterministic invariants (PAL), and verifiable test/eval counts (`76/76 passing tests`, `0 LLM tokens nominal`)** de-risks the candidate decisively.
- **Simulation Implication:** Deep architectural trade-offs, failure-mode ledgers, ADRs, and interactive deterministic micro-demos carry the largest weight for **Hiring Manager** and **Staff/Dev Panel** personas.

### 2.4 Peak-End Rule (Kahneman)
- Evaluators remember a portfolio disproportionately by its **emotional/intellectual peak** (the crown-jewel system or interactive proof moment) and its **end** (the final CTA/closing impression—never a dead `/contact` link or trailing thin section).
- **Simulation Implication:** Fixing `/contact`, structuring a memorable closing signoff + Recruiter Share Kit, and giving each case study a sharp architectural "peak" drives higher callback intent.

### 2.5 AI-Generated Visuals & Authenticity Bias ("AI Slop Penalty")
- **Empirical Duality:** Blind viewers respond positively to crisp visual composition, **but** senior recruiters and engineers exhibit a sharp **authenticity penalty** when imagery reads as generic AI-generated stock art (AI headshots, glowing neon brains, futuristic robots, garbled raster text inside diagrams).
- **Safe High-Lift Zone for Nano Banana (`image-generator`):** Restrained 2-ink archival technical plates, editorial spot vignettes, and clean `1200x630` OG/social cards in `#FBF9F5`/`#1B1A19`/`#943820` with **zero embedded raster text** (crisp HTML/SVG captions instead) and authentic photography (`me.jpg` kept real).
- **Simulation Implication:** Every visual recommendation carries an explicit `slop_risk` parameter in our simulator; Nano Banana plates with strict editorial discipline score high positive Borkin recall with low slop penalty, while flashy/AI-portrait-style or over-dense decorative items get penalized in Strategy 1 & Strategy 3 sensitivity sweeps.

---

## 3. Data Visualization & Interactive Editorial Principles (NYT / FT / Tufte)

1. **Cleveland & McGill (1985) Graphical Perception Hierarchy:**
   - Use **position on a common aligned scale** (aligned dot plots, Gantt career timelines, slopegraphs, small multiples) and **length** for quantitative data. Ban pie charts, 3D graphics, radar/spider skill webs, and uncalibrated "% mastery" bars.
2. **Tufte Data-Ink Ratio & Graphical Integrity:**
   - Eliminate chartjunk, decorative boxes, heavy gridlines, and distorted axes; embed high-density **sparklines**, hairline `1px` rules (`#DFD8CC`), `tabular-nums`, and direct labeling.
3. **Borkin et al. (2013, 2015 — Harvard/MIT) Visualization Memorability:**
   - **Message-driven titles** (stating the architectural takeaway, not a generic label), **redundant direct annotations** (dual-coding text + graphic), and **purposeful human-recognizable visual hooks** (editorial spot marks/schematics) dramatically increase at-a-glance recall compared to unlabeled abstract charts.
4. **Tamara Munzner (*Visualization Analysis & Design*) & Stephen Few (Pre-Attentive Attributes):**
   - Match magnitude channels (position, length) to quantitative proof and identity channels (single rust hue `#943820` vs neutral charcoal/stone) to categorical outliers. Use pre-attentive rust highlights sparingly (< 10% visual area) so anomalies and key proof metrics pop in `< 250ms`.
5. **Guided Interactivity & Active Participation (NYT Graphics / The Pudding):**
   - Active parameter manipulation (e.g., dragging a brisket shrinkage slider to see deterministic PAL COGS output, stepping through OpenJarvis's 0-token nominal vs breach firewall, or toggling Jessie Colors' `+0.55px` outward Bezier seam fix) builds stronger memory traces and proves hands-on engineering mastery far better than prose claims alone—provided every interactive module has a **zero-JS semantic fallback** and stays under strict CWV budgets (`INP < 100ms`, `CLS = 0`).

---

## 4. Dual Scoring Framework: `ai-era-job-kit` + Broader Site Effectiveness Metrics

Because tailored resumes are generated per job description, `allen.tools` serves as both:
1. **The `ai-era-job-kit` Proof Vault & Machine-Readable Authority** (ATS parse compliance, `portfolio.json` / `sync_check.py` parity, `proven 1.0` skill corroboration, quote-backed deep links, `github.com/kayfay` cross-linking, zero broken routes).
2. **A High-Trust Human Decision & Persuasion Engine** measured across 6 non-kit dimensions:
   - `hr_psych` (7.4s scan, 50ms halo, loss-aversion de-risking, Peak-End arc, dual-track clarity)
   - `dataviz_craft` (Cleveland-McGill accuracy, Tufte data-ink, Borkin memorability, pre-attentive clarity)
   - `interactivity` (active proof depth, role-lens personalization, micro-demo stickiness vs cognitive friction)
   - `visual_salience` (Nano Banana editorial plates, OG unfurl authority, typographic polish net of AI-slop risk)
   - `cwv_a11y_seo` (LCP/INP/CLS, zero-build payload, WCAG AA/AAA, keyboard/SR parity, SEO/GEO `llms.txt`)
   - `jobkit_corroboration` (`ai-era-job-kit` ATS parse gate, proof-vault deep links, `proven` evidence quotes, sync parity)

---

## 5. Five Simulated Visitor Personas (Calibrated for 300,000 Runs)

| Persona | Traffic Share | Time Budget | Primary Decision Trigger | Key Penalty / Bounce Trigger |
| :--- | :---: | :---: | :--- | :--- |
| **1. Technical Recruiter** | 28% | 7–20s | Instant role/seniority match, clean CV download, copyable share summary | Clutter, slow load, ambiguous title, buried resume/email |
| **2. Principal / VP Hiring Manager** | 24% | 45–180s | Business ROI, system scope, trade-offs/de-risking, leadership maturity | Marketing fluff, missing constraints, broken links, AI-slop look |
| **3. Staff / Dev Interview Panel** | 22% | 120–360s | Interactive PAL proof demos, ADRs, failure modes, tests/evals, GitHub code | Superficial case studies, unsubstantiated claims, broken diagrams |
| **4. Fractional Advisory Executive** | 14% | 30–120s | Clear problem->outcome framing, confidential client maturity, direct scoping path | Pure job-seeker framing with no advisory track, high visual friction |
| **5. Automated ATS / LLM Crawler** | 12% | < 2s | Raw HTML readability, JSON-LD, `sitemap.xml`, `llms.txt`, `portfolio.json`, resume parse parity | JS-only hidden text, 404 routes, parse-breaking resume syntax |
