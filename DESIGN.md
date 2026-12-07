# DESIGN.md — Warm Editorial Architecture & Style Guide (`allen.tools`)

**Status:** Draft (Pending Phase 5 Approval)  
**Aesthetic:** Warm Editorial Executive Dossier (ported from `ui-redesign` onto Jekyll)

---

## 1. 2D Structural Layout Blueprint

```text
+--------------------------------------------------------------------------------------+
|                                 allen.tools (1140px)                                 |
+---------------------------+----------------------------------------------------------+
|  STICKY LEFT RAIL (290px) |               FLOWING EDITORIAL DOSSIER                  |
|  -----------------------  |                                                          |
|  [Avatar: me.jpg 72x72]   |  [01 / EXECUTIVE POSITIONING & AGENT PHILOSOPHY]         |
|  Allen Christopher Tools  |  Headline: Principal Data Scientist & Agentic Systems    |
|  Principal DS • Agentic   |            Architect                                     |
|  Systems • Spec-Driven    |  Lead Thesis + Operating Philosophy Blockquote           |
|                           |  Top CTA Bar: [Copy Email] [Download PDF] [TXT] [GitHub] |
|  DOSSIER INDEX            |  ------------------------------------------------------  |
|  01 Executive Thesis      |  [02 / THE CORE COMPETENCY TRIAD]                        |
|  02 Competency Triad      |  3-Pillar Structured Matrix:                             |
|  03 Production Systems    |    I.   Autonomous AI Agents & Multi-Agent Harnesses     |
|  04 Systems Foundation    |    II.  Quantitative Data Science & Deterministic ML     |
|  05 Direct Dialogue       |    III. Specification-Driven Development & Reliability   |
|                           |  ------------------------------------------------------  |
|  DIRECT CHANNELS          |  [03 / PRODUCTION SYSTEMS & CASE STUDIES]                |
|  • mr@allen.tools [Copy]  |  Each Case Study:                                        |
|  • github.com/kayfay      |    - Title, Domain Eyebrow, Quantified Engineering Scope |
|  • Resume: [PDF] [TXT]    |    - Problem / Architecture / Deterministic Outcomes     |
|  • Web CV: [/resume]      |    - <details> [+] View System Architecture Diagram      |
|                           |        └── Crisp Monospace ASCII Pipeline Blueprint      |
|  [●] Open for Principal   |  Case Studies:                                           |
|      DS / Agentic Roles   |    3.1 Commercial Hospitality & Smokehouse POS/COGS      |
|      & Advisory           |    3.2 OpenJarvis Multi-Agent Harness & FreeLLMAPI       |
|                           |    3.3 Jessie Colors Sensory-Safe Vision Pipeline        |
|                           |    3.4 CareerScout Distributed Scraping Engine           |
|                           |  ------------------------------------------------------  |
|                           |  [04 / FOUNDATIONAL SYSTEMS HISTORY (15+ YEARS)]         |
|                           |  Allen.Tools (2002–Present) • Kemper (2023) •            |
|                           |  Mercedes-Benz (2021) • Florida Blue (2019) •            |
|                           |  BestBuy (2014–2015) + Education (MS Analytics, BS IS)   |
|                           |  ------------------------------------------------------  |
|                           |  [05 / DOWNLOADABLE CV & DIRECT DIALOGUE CTA]            |
|                           |  Signoff Box: [Copy mr@allen.tools] [Download PDF]       |
|                           |               [Plain Text CV] [GitHub @kayfay]           |
+---------------------------+----------------------------------------------------------+
  Mobile (<= 860px): Single column; rail stacks cleanly on top; <pre> scrolls X-axis.
```

---

## 2. Design Tokens (Warm Editorial System)

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--bg-paper` | `#FBF9F5` | Primary page canvas (warm archival paper) |
| `--bg-rail` | `#F3EFE7` | Callout boxes, `<details>` panels, signoff box |
| `--text-ink` | `#1B1A19` | Primary body & headings |
| `--text-secondary` | `#5D5953` | Eyebrows, metadata, captions, secondary labels |
| `--border-hairline` | `#DFD8CC` | 1px editorial dividers, table borders, rail border |
| `--accent-rust` | `#943820` | Interactive links, eyebrows, primary hover accent |
| `--code-bg` | `#EAE5DB` | Inline code & ASCII diagram surface |
| `--sidebar-width` | `290px` | Desktop sticky rail width |

### Typography
- **Editorial Display & Body:** `'Newsreader', Georgia, serif` (`19px` desktop / `17px` mobile, `line-height: 1.72`)
- **UI, Navigation, Metadata, Buttons:** `'Inter', -apple-system, BlinkMacSystemFont, sans-serif`
- **Monospace (Code, Stack Tags, ASCII Diagrams):** `'JetBrains Mono', ui-monospace, SFMono-Regular, monospace`

---

## 3. Expandable `<details>` ASCII Architecture Component

Each production case study embeds a native HTML `<details class="arch-diagram">` block (zero JS required, accessible by keyboard):

```html
<details class="arch-diagram">
  <summary>System Architecture Blueprint (Expand ASCII Diagram)</summary>
  <pre><code>...crisp 68-column max ASCII diagram...</code></pre>
</details>
```

- **Styling:** Hairline border (`var(--border-hairline)`), warm rail header (`var(--bg-rail)`), rust caret/indicator (`var(--accent-rust)`), monospace `<pre>` with `font-size: 0.76rem`, `line-height: 1.45`, and `overflow-x: auto` so mobile viewports (`390px`) never experience horizontal page overflow.
- **Width Discipline:** ASCII diagrams target `<= 72` characters per line so they fit cleanly on desktop without horizontal scrolling.

---

## 4. Resume Deliverable Design (`Allen_Tools_Resume.pdf` & `.txt`)

- **Single Source:** `resume.md` (with Jekyll front matter so `/resume` also renders cleanly on the web).
- **PDF Output (`assets/downloads/Allen_Tools_Resume.pdf`):** Generated via pure-Python stdlib PDF 1.4 writer (`generate_resume.py`). Clean US Letter (`612 x 792 pt`), `0.6 in` margins, dark navy/charcoal typographic hierarchy (`Helvetica-Bold` / `Helvetica`), automatic line wrapping and pagination, ATS-selectable text streams.
- **Plain Text Output (`assets/downloads/Allen_Tools_Resume.txt`):** Clean 80-column formatted plaintext CV for direct recruiter/ATS pasting.
