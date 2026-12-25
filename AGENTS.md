# AGENTS.md — Cross-Harness Router (`allen.tools` Mobile Dossier)

## 1. Project Overview & Zero-Build Invariant
- **Repository:** `kayfay/allen.tools` (GitHub Pages static site: `_layouts/default.html`, `index.md`, `resume.md`, `assets/css/style.css`).
- **Zero-Build Invariant:** Static HTML/CSS only. No bundlers, no React/Next.js, no Node/npm build pipeline.
- **Desktop Sacred Invariant:** All mobile dossier UI MUST be isolated behind `@media (max-width: 767px)`. Desktop (`>= 768px`) remains completely untouched.

## 2. Design & Anti-Slop Rules (Restrained Editorial Craft)
- **Surface & Palette:** Warm-neutral near-white (`#FBF9F5` / `#F3EFE7`) or refined dark if chosen in Phase 1, high-contrast ink (`#1B1A19`), **one** restrained accent (`#943820`). Never pure `#FFFFFF` page background.
- **Typography:** Hierarchy via typography, spacing, and alignment (`Newsreader`, system sans, `JetBrains Mono` for code/metrics). **Never** use Inter, Geist, Space Grotesk, or Lucide defaults.
- **Real Content Only:** Source all copy, metrics, roles, and case studies strictly from `index.md` / `resume.md`. Never invent testimonials, logos, or metrics.
- **Mobile Ergonomics:** `>= 48px` touch targets, `touch-action: pan-y` on horizontal swipe containers, `env(safe-area-inset-bottom)` on the Sticky Thumb-Zone Dock, `prefers-reduced-motion` respected.
- **Forbidden Clutter:** No harsh gradients, neon/purple-black themes, radial orbs, dot grids, liquid glass, decorative stripes, sparkle icons, emojis, animated arrows, or heavy drop shadows.

## 3. Google Stitch MCP Protocol
- Config: `.agents/mcp_config.json` (`https://stitch.googleapis.com/mcp`, `X-Goog-Api-Key: ${STITCH_API_KEY}`).
- Workflow: `generate_screen_from_text` → `extract_design_context` (save to `DESIGN.md`) → `fetch_screen_code` & `fetch_screen_image` (save to `.loop/stitch_exports/`).

## 4. Reference Routing Table (Route, Don't Dump)
- **Design DNA:** `DESIGN.md`
- **Active Specs:** `docs/specs/mobile-dossier/{requirements.md, design.md, tasks.md}`
- **Loop State & Catalog:** `.loop/{contract.json, patterns.md, log.md, recommendations_300.md, stitch_exports/}`
- **Deterministic Guardrails:** `.agents/mcp_config.json`, `.agents/hooks.json`, `.claude/settings.json`, `.agents/hooks/`
- **Resume Compiler & Parity:** `generate_resume.py`, `read_resume_source.py`
- **Human-Voice & EditLens Guardrail:** `.agents/skills/human-voice-audit/SKILL.md`, `.loop/score_human_signal.py`

## 5. Verification & Anti-Scope-Creep Guardrails
- Always diff changes against `docs/specs/mobile-dossier/tasks.md` before finishing.
- `.agents/hooks/` and `.github/` are strictly read-only after Phase 0.
- `PostToolUse` sensors verify `@media (max-width: 767px)` isolation and zero horizontal overflow (`320px`, `375x812`, `390x844`, `1280x800`).
- **Privacy Invariant:** Zero mentions of private hospitality brand names (`yellow[ -]?rose|yrbbq`). Refer solely to **Commercial Hospitality & Smokehouse POS/COGS Platform (Confidential Commercial Client)**.
