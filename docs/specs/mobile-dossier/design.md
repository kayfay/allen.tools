# Design Specification — Mobile Dossier Batch 1 (Items 1–100)

**Scope:** Bento-Grid Hero, Editorial Restraint, Hairline Competency Triad, Tap-to-Expand Experience (`<details>`/`<summary>`), and Calm CSS Micro-Interactions.  
**Isolation:** 100% of mobile rules live in `assets/css/mobile-dossier.css` wrapped inside `@media (max-width: 767px)` and linked with `media="(max-width: 767px)"`. Desktop (`>= 768px`) is strictly untouched.

---

## 1. 2D Mobile Structural Blueprint (`375×812`)

```text
+------------------------------------------+  <- 375px viewport
| ALLEN.TOOLS  /  DOSSIER 2026             |  <- Top masthead (0.68rem mono)
+------------------------------------------+
| [me.jpg]  Allen C. Tools                 |  <- Full-width Bento Identity Cell
|  56x56    Principal Data Scientist &     |     (#FBF9F5, 1px hairline frame)
|           Agentic Systems Architect      |
| ● Principal DS / Advisory · Jax, FL      |  <- Quiet static status strip
+--------------------+---------------------+
| TENURE             | PRODUCTION          |  <- 2-col collapsed 1px hairline
| 15+ YRS            | 4 SYSTEMS           |     stat cells (#F3EFE7, tabular)
| Linux, Data & ML   | Shipped End-to-End  |     (collapses to 1-col <= 339px)
+--------------------+---------------------+
| RUNTIME            | BOUNDARY            |
| 0-TOKEN            | PAL                 |
| Nominal Telemetry  | Deterministic Py    |
+--------------------+---------------------+
| "LLMs plan, route, and synthesize;       |  <- Full-width Bento Manifesto Cell
|  deterministic Python, SQL, and gates    |     (Newsreader italic, 0 bars)
|  own every number and action."           |
+------------------------------------------+
| 01 Triad · 02 Systems · 03 History · CV  |  <- 48px horizontal jump strip
+------------------------------------------+
  (Above-the-fold <= 680px — Section 02 peeks in naturally)

02 / CORE COMPETENCY TRIAD
--------------------------------------------  <- Hairline editorial index
I.   Autonomous AI Agents & Multi-Agent       (ZERO shaded cards / left bars)
     MCP · State Graphs · FSRS · 0-Token
--------------------------------------------
II.  Quantitative DS & Deterministic ML
     Python · scipy · sklearn · CIE-LAB
--------------------------------------------
III. Spec-Driven Development & Reliability
     EARS · 3-Tier Gates · AGENTS.md · Linux
--------------------------------------------

04 / FOUNDATIONAL SYSTEMS (5 ROLES · TAP)
--------------------------------------------
| Allen.Tools        2002–Present       −  |  <- <details open> (#F3EFE7 wash,
|   Data Science & Agentic Systems (2015–) |     2px rust active left border)
|   Systems Engineering (2006–Present)     |
--------------------------------------------
  Kemper             2023               +     <- <details> collapsed (>= 56px)
  Enterprise PII Governance
--------------------------------------------
  Mercedes-Benz      2021               +     <- <details> collapsed (>= 56px)
  Supply Chain Workflows
--------------------------------------------
  Florida Blue       2019               +     <- <details> collapsed (>= 56px)
  NLP & Clickstream Analytics
--------------------------------------------
  BestBuy            2014–2015          +     <- <details> collapsed (>= 56px)
  Infrastructure Operations
--------------------------------------------
EDUCATION (Non-collapsible hairline ledger)
  MS Applied Business Analytics · JU (2022)
  BS Information Studies · USF (2018)
```

---

## 2. CSS Isolation & Single-DOM Strategy
- **Dedicated File:** `assets/css/mobile-dossier.css` wrapped completely in `@media (max-width: 767px) { ... }` (enforced by `.agents/hooks/post_edit_verify.sh`).
- **Desktop Protection:** `.mobile-only` elements default to `display: none` in `assets/css/style.css` and are revealed ONLY inside `assets/css/mobile-dossier.css`. Desktop `.sidebar` and desktop `.cta-bar` are hidden inside `@media (max-width: 767px)`.
- **Zero Duplicate IDs:** Existing section anchors (`#positioning`, `#competencies`, `#case-studies`, `#history`, `#contact`) remain single-DOM. Experience items use native `<details class="exp-accordion" name="experience-ledger">` styled as open flat ledger items on desktop (or CSS-forced open) and collapsible `<details>` on mobile (`< 768px`).
- **Calm Micro-Interactions:**
  - `touch-action: manipulation` on all `<summary>`, buttons, and jump links.
  - `180ms cubic-bezier(0.2, 0, 0, 1)` color/background transitions only (no `transition: all`).
  - `@media (prefers-reduced-motion: reduce)` disables all animations and smooth scrolling.
  - Inline copy-email feedback swaps to `Copied ✓` in `#943820` with `aria-live="polite"`.
