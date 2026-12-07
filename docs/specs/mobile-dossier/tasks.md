# Implementation Tasks — Mobile Dossier Batch 1 (Items 1–100)

> Execute strictly in order. Inspect Task 1 at mobile (`375×812`) and desktop (`1280×800`) before extending to Tasks 2–5.

- [ ] **Task 1 (Representative Section — Bento-Grid Hero):**
  - Link `assets/css/mobile-dossier.css` (`media="(max-width: 767px)"`) in `_layouts/default.html` and add `.mobile-only { display: none; }` in `assets/css/style.css`.
  - Build the mobile masthead (`ALLEN.TOOLS / DOSSIER 2026`), hairline-ruled Bento-Grid Hero (identity + `me.jpg`, `15+ YRS`, `4 SYSTEMS`, `0-TOKEN`, `PAL`, manifesto quote), and `48px` horizontal jump-index strip (`01 Triad · 02 Systems · 03 History · CV`).
  - Inspect at `320px`, `375×812`, `390×844`, and `1280×800` (verify `<= 680px` hero height, zero overflow, zero desktop regressions).

- [ ] **Task 2 (Editorial Restraint & Hairline Competency Triad):**
  - Tune Section 02 (`Three Pillars of Production Intelligence`) inside `assets/css/mobile-dossier.css` for crisp mobile typography, `1px` hairline dividers, and muted `JetBrains Mono` stack lines (zero shaded cards, zero left bars).

- [ ] **Task 3 (Tap-to-Expand Experience `<details>`/`<summary>` Ledger):**
  - Convert the 5 career milestones (`Allen.Tools` open by default; `Kemper`, `Mercedes-Benz`, `Florida Blue`, `BestBuy` collapsed) into native `<details class="exp-accordion" name="experience-ledger">` rows on mobile (`>= 56px` tap height, right-aligned tabular years, `+`/`−` rust toggles, `#F3EFE7` wash + `2px` rust left border strictly on `[open]`).
  - Keep desktop (`>= 768px`) experience items permanently expanded and unchanged.
  - Keep Education as a compact non-collapsible hairline ledger + `View Full Web CV →` (`>= 48px`) link.

- [ ] **Task 4 (Calm CSS Micro-Interactions & ASCII Diagram Upgrades):**
  - Upgrade `<details class="arch-diagram">` on mobile (`>= 48px` summary tap bar, crisp `0.65rem` mono `<pre>`, `touch-action: pan-x pan-y`, `font-variant-ligatures: none`).
  - Add `aria-live="polite"` inline `Copied ✓` feedback, `touch-action: manipulation`, `:focus-visible` rings, `@media (prefers-reduced-motion: reduce)` guards, and `Back to Top ↑` (`>= 48px`) footer link.

- [ ] **Task 5 (Batch 1 Verification & Parity Gate):**
  - Run `post_edit_verify.sh`, `python3 read_resume_source.py --verify-parity`, and privacy grep gate.
  - Verify zero horizontal overflow at `320px`, `375×812`, `390×844` and zero desktop regressions at `1280×800`.
