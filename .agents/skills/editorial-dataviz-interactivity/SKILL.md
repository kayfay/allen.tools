---
name: editorial-dataviz-interactivity
description: >-
  Design, audit, or implement zero-build editorial data visualizations,
  interactive SVG architecture explorers, and vanilla JS/Canvas proof
  micro-demos for allen.tools (NYT Graphics / Financial Times / Tufte style).
  Activate before authoring charts, interactive widgets, role-lens switchers,
  or Canvas/SVG diagrams on static Jekyll pages.
---

# Editorial Data Visualization & Zero-Build Interactivity

Build publication-grade interactive CV instruments and visualizations using **zero-build Jekyll + Vanilla JS + Inline SVG/Canvas** in the Warm Editorial palette (`#FBF9F5`, `#F3EFE7`, `#EAE5DB`, `#1B1A19`, `#5D5953`, `#DFD8CC`, `#943820`).

## Visual Encoding & Tufte Craft Standards

1. **Cleveland & McGill Perceptual Hierarchy**:
   - Encode primary quantitative comparisons via **position on a common aligned scale** (dot plots, slopegraphs, aligned small-multiples, timeline Gantt tracks) or **length**—avoid pie charts, radar/spider charts, 3D perspectives, and arbitrary skill-percentage bars.
2. **High Data-Ink Ratio (Tufte)**:
   - Eliminate chartjunk, boxed legends when direct labeling fits, heavy gridlines, and decorative shadows. Use hairline `1px` rules (`#DFD8CC`), `tabular-nums` in `JetBrains Mono`, and direct callout annotations in `#943820`.
3. **Interactive Proof Over Decorative Motion**:
   - Every interactive widget must answer a real hiring-manager or technical-panel question in <= 3 clicks:
     - **Role-Lens Switcher**: Highlights relevant evidence for Recruiter, Hiring Manager, Staff Panel, or Advisory Executive without hiding crawlable semantic HTML.
     - **Interactive Architecture Explorers**: Clickable SVG nodes revealing invariants, failure modes, latency/cost bounds, and PAL boundaries.
     - **Pure-JS/Canvas Proof Micro-Demos**: Deterministic client-side simulations grounded in real `allen.tools` systems (e.g., 44–52% brisket yield/COGS curve, OpenJarvis 7-day SQLite cooldown & 0-token gate, CIE-LAB/EDT quantization preview).
4. **Progressive Enhancement & Core Web Vitals**:
   - Render meaningful semantic HTML/SVG fallback with JavaScript disabled (so ATS crawlers, `portfolio_audit.py`, and print/PDF see complete evidence).
   - Keep client JS lightweight, modular, deferred, and event-delegated (`INP < 100ms`, `CLS = 0`, explicit `width`/`height` or `viewBox` on every SVG/Canvas).
   - Provide full keyboard navigation (`tabindex`, `aria-controls`, `aria-live="polite"`), WCAG AA/AAA contrast (`>= 4.5:1`), `>= 48px` mobile touch targets, and instant state transitions under `@media (prefers-reduced-motion: reduce)`.

## Completion Criteria

- Zero external build tools or heavy chart libraries required; works cleanly under `preview.py` and GitHub Pages Jekyll.
- Semantic HTML fallback verified without JS; keyboard, contrast, `prefers-reduced-motion`, and zero horizontal overflow verified at `320px`, `375px`, `768px`, and `1280px`.
