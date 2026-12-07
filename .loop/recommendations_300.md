# 300 Spec-Driven Mobile UI/UX Recommendations (`allen.tools` `< 768px` Dossier)

**Grounded in:** `AGENTS.md`, `docs/specs/mobile-dossier/requirements.md`, real `index.md` / `resume.md` content, Warm Editorial palette (`#FBF9F5`, `#F3EFE7`, `#1B1A19`, `#943820`), static HTML/CSS zero-build architecture, and Google Stitch MCP.  
**Isolation Invariant:** Every mobile rule lives strictly inside `@media (max-width: 767px)`. Desktop (`>= 768px`) remains completely untouched.

---

## Category 1 (1–50): Bento-Grid Hero, Visual Hierarchy & Editorial Restraint

1. **[HIGH-IMPACT]** Build the mobile hero (`< 768px`) as an architectural hairline-ruled CSS Grid Bento (`grid-template-columns: repeat(2, minmax(0, 1fr))` with `1px solid #DFD8CC` collapsed cell borders and zero drop shadows) so it reads like a Swiss technical spec sheet rather than generic rounded AI cards.
2. Place the identity header cell spanning full width (`grid-column: 1 / -1`) at the top of the Bento with `me.jpg` (`56px × 56px`, `object-fit: cover`, `border-radius: 3px`) aligned beside `Allen C. Tools` and `Principal Data Scientist & Agentic Systems Architect`.
3. Pair the identity cell with a quiet, single-line availability ledger strip (`Principal DS / Agentic Advisory • Jacksonville, FL`) using a static `6px` muted forest dot (`#2E7D32`) and zero pulsing CSS animations.
4. Dedicate two compact half-width Bento metric cells immediately below the identity block to real verifiable figures: `15+ YRS` (*Linux, Data & ML*) and `4 SYSTEMS` (*Production Shipped*).
5. Add a third full-width or paired half-width Bento cell highlighting `0-TOKEN` (*Nominal Telemetry Daemon*) and `PAL` (*Deterministic Python Boundary*) so recruiters grasp the engineering differentiation in under 3 seconds.
6. Set `font-variant-numeric: tabular-nums` on every Bento metric figure so numbers align vertically across cells without jitter.
7. **[HIGH-IMPACT]** Fit the entire above-the-fold mobile Bento Hero (identity, positioning sentence, core stats, and primary tap cues) comfortably within `375×812` (`<= 680px` vertical height) so the start of the Competency Triad peeks into the initial viewport, signaling scrollability naturally.
8. Replace the desktop sidebar on mobile (`< 768px`) by hiding redundant desktop navigation (`display: none` inside `@media (max-width: 767px)`) and consolidating identity + status into the Bento Hero to eliminate double headers.
9. Use crisp `1px solid var(--border-hairline)` interior grid dividers (`background: var(--border-hairline); gap: 1px;` with cells painted `#FBF9F5` / `#F3EFE7`) to avoid double-thickness borders between adjacent Bento cells.
10. Restrict Bento cell border-radius to `2px` (or `0px` crisp editorial print corners) to reject bubbly `16px`–`24px` SaaS template defaults.
11. Keep every Bento cell padding disciplined (`0.95rem 1rem` at `375px`, tightening to `0.75rem 0.8rem` at `<= 359px`) so long words like `Specification-Driven` never force horizontal overflow.
12. Apply `overflow-wrap: anywhere` and `hyphens: auto` selectively on Bento role subtitles so `320px` viewports wrap cleanly without clipping.
13. Render the hero thesis quote (`"LLMs plan, route, and synthesize; deterministic Python, SQL, and verification gates own every number..."`) inside a dedicated full-width Bento manifesto cell with `Newsreader` italic serif and zero decorative quote icons or colored left bars.
14. **[HIGH-IMPACT]** Enforce strict one-accent restraint in the Bento Hero: reserve `#943820` (rust) exclusively for section index numerals (`01`, `02`), interactive text links, and active state underlines—never flood Bento cells with tinted rust backgrounds.
15. Add subtle uppercase `JetBrains Mono` cell eyebrows (`0.66rem`, `letter-spacing: 0.1em`, `#5D5953`) above each Bento metric (`TENURE`, `ARCHITECTURE`, `RUNTIME`, `FOCUS`) for instant editorial scanning.
16. Differentiate primary hero cells (`#FBF9F5`) from secondary stat cells (`#F3EFE7`) using a barely perceptible 3% warm-paper value shift instead of elevation shadows.
17. Collapse any 2-column Bento row automatically to `1fr` at `@media (max-width: 339px)` so ultra-narrow `320px` devices maintain generous tap and reading width.
18. Remove the duplicate hero CTA button row on mobile (`< 768px`) when the Sticky Thumb-Zone Dock already provides persistent Email, GitHub, and PDF CV access—keeping the hero uncluttered and editorial.
19. Include a compact horizontal jump-index strip (`01 Triad · 02 Systems · 03 History · 04 CV`) directly under the Bento Hero with `48px` tap height so mobile readers can jump sections with one thumb tap.
20. Style jump-index links with `white-space: nowrap` inside a hairline-bordered horizontal row (`overflow-x: auto; scrollbar-width: none`) that respects `touch-action: pan-y`.
21. Align the `me.jpg` avatar flush with the cap-height of `Allen C. Tools` (`align-items: flex-start` + `margin-top: 2px`) for print-grade baseline harmony.
22. Apply subtle warm-neutral photographic integration (`filter: contrast(1.03) saturate(0.92)`) to `me.jpg` inside the mobile hero so it harmonizes with `#FBF9F5` archival paper.
23. Avoid placing any text over images in the Bento Hero; keep photography strictly framed in its own clean container.
24. Use `text-wrap: balance` on the hero headline (`Principal Data Scientist & Agentic Systems Architect`) to prevent orphan words on the final line at `375px` and `390px`.
25. Use `text-wrap: pretty` on the hero manifesto quote and lead sentence to eliminate single-word trailing lines.
26. Keep the hero vertical rhythm anchored to an `8px` spatial baseline (`8px`, `16px`, `24px`, `32px`, `48px`) across margins and cell gaps.
27. Separate the Bento Hero from Section 02 with a crisp `1px` full-bleed hairline rule plus `2.25rem` breathing room instead of heavy colored section banners.
28. **[HIGH-IMPACT]** Render the 3-Pillar Competency Triad on mobile as an editorial numbered index (`I`, `II`, `III`) with hairline dividers and compact 2-line scope summaries—strictly zero shaded cards and zero left accent bars, honoring the user's explicit anti-AI-card directive.
29. Present each Triad pillar's core stack as a single muted `JetBrains Mono` ledger line (`0.72rem`, `#5D5953`, `line-height: 1.55`) separated by middots (`·`) rather than noisy rounded tag pills.
30. Add a subtle `1px solid #DFD8CC` outer frame around the Bento Hero only (`margin: 0` flush to container padding), letting lower prose sections breathe edge-to-edge on `#FBF9F5`.
31. Cap hero prose line length to `<= 42ch`–`50ch` on mobile (`16px`–`17px` body) for effortless vertical eye tracking.
32. Ensure the Bento Hero uses zero CSS `backdrop-filter`, zero radial gradients, and zero background dot/grid patterns.
33. Display `Jacksonville, FL` and `allen.tools` as a single quiet colophon metadata pair inside the Bento footer strip rather than stacking separate icon-labeled rows.
34. Keep all hero visual hierarchy driven strictly by 3 typographic levels: `Newsreader` display (`1.55rem`), `Newsreader` body (`1.02rem`), and `JetBrains Mono` labels (`0.68rem`).
35. Avoid decorative horizontal rules inside Bento cells; let whitespace and `1px` cell edges define structure.
36. Give the Bento availability indicator an explicit semantic `role="status"` and screen-reader-friendly text (`Available for Principal Data Scientist and Agentic Systems Advisory`).
37. Ensure the hero `<h1>` on mobile is visually prominent (`1.55rem`–`1.75rem`, `letter-spacing: -0.025em`) while preserving semantic heading order (`h1` -> `h2` -> `h3`) without skipping levels.
38. Use CSS `contain: layout style` on the Bento Hero container so internal mobile layout never triggers full-document reflow.
39. Keep all Bento cells strictly text-and-hairline based with zero decorative Lucide or sparkle icons.
40. Render real domain scope tags (`POS/COGS`, `Telemetry`, `Computer Vision`, `ATS Intel`) inside a compact Bento "Production Scope" cell as clickable anchor links jumping straight to each case study.
41. Style those 4 Bento anchor links with `min-height: 48px` tap regions (or a `2×2` hairline sub-grid of `48px` rows) so every hero link meets ergonomic thumb-tap minimums.
42. Add a subtle `:active` feedback tint (`background: #EAE5DB`) lasting `120ms` on interactive Bento cells so touch taps feel crisp and responsive on iOS/Android.
43. Ensure `user-select: text` remains enabled on the hero role title, email, and manifesto quote so mobile recruiters can copy phrases natively.
44. Use `scroll-margin-top: 1.25rem` on every major `<section>` anchor (`#positioning`, `#competencies`, `#case-studies`, `#history`, `#contact`) so jump-index taps land cleanly with top breathing room.
45. Strip any excessive top page padding on mobile (`padding-top: 1.25rem` instead of desktop's `3rem`) so the Bento Hero sits confidently near the top edge.
46. Keep the Bento Hero's total DOM weight minimal (pure semantic HTML wrappers hidden on desktop via `.mobile-only { display: none; }` and revealed strictly inside `@media (max-width: 767px)`).
47. Ensure desktop (`>= 768px`) never loads or displays any `.mobile-only` Bento markup, preserving pixel-identical desktop parity.
48. Format the hero's `15+ YRS` stat with a restrained typographic superscript (`15<sup>+</sup>`) aligned optically rather than oversized display numbers.
49. Include a crisp `1px` hairline border directly beneath the mobile viewport's top editorial masthead (`ALLEN.TOOLS  /  DOSSIER 2026`) in `0.66rem` `JetBrains Mono` for genuine print-publication authority.
50. Audit the finished Bento Hero in grayscale to verify that typographic scale, weight, and spacing alone carry 100% of the visual hierarchy before relying on `#943820`.

---

## Category 2 (51–100): Tap-to-Expand Experience (`<details>`/`<summary>`) & Calm CSS Micro-Interactions

51. **[HIGH-IMPACT]** Convert the 5 career milestones (`Allen.Tools`, `Kemper`, `Mercedes-Benz`, `Florida Blue`, `BestBuy`) on mobile (`< 768px`) into native HTML `<details class="exp-accordion">` / `<summary>` rows—defaulting `Allen.Tools (2002–Present)` to `open` and collapsing earlier roles to keep vertical scroll tight and scannable.
52. Size every experience `<summary>` row to at least `min-height: 56px` (`padding: 0.9rem 0`) so thumb taps exceed the `48px` ergonomic floor with zero mis-taps.
53. Structure each `<summary>` in a clean 2-row typographic stack: Role Title (`Newsreader` 600, `1.12rem`) + Company & Date (`JetBrains Mono`, `0.72rem`, `#5D5953` / `#943820`) on the left, paired with a minimal typographic `+` / `−` toggle indicator on the right.
54. Hide the default browser disclosure triangle cleanly (`list-style: none` + `summary::-webkit-details-marker { display: none; }`) and render a crisp CSS pseudo-element `+` (closed) / `−` (open) in `JetBrains Mono` (`#943820`).
55. Keep desktop (`>= 768px`) experience items permanently expanded and non-interactive (via clean CSS or dual-mode markup isolated behind `@media (max-width: 767px)`) so desktop visitors never have to click to read career history.
56. Use `border-bottom: 1px solid #DFD8CC` between collapsed experience rows with zero box borders or drop shadows—maintaining the anti-card editorial ledger aesthetic.
57. Add a subtle `background-color: #F3EFE7` wash (`margin: 0 -0.75rem; padding: 0.9rem 0.75rem`) strictly on the currently `[open]` experience item so the active role stands out calmly from collapsed siblings.
58. Animate the `+` to `−` state transition calmly (`transition: color 180ms ease, opacity 180ms ease`) with zero bouncy spring physics or rotating chevron gimmicks.
59. Provide a clean, subtle reveal for `<details>` inner content using pure CSS `@keyframes fadeSlideIn` (`opacity: 0 -> 1`, `translateY(-4px) -> 0`, `180ms ease-out`) inside `@media (prefers-reduced-motion: no-preference)`.
60. Disable all `<details>` reveal animations completely under `@media (prefers-reduced-motion: reduce)` so expansion is instant and calm.
61. Include a 1-line domain preview tag inside each collapsed `<summary>` (`Enterprise PII Governance`, `Supply Chain Automation`, `NLP & Clickstream`, `Infrastructure Ops`) so recruiters know what's inside before tapping.
62. **[HIGH-IMPACT]** Preserve and upgrade the existing `<details class="arch-diagram">` ASCII architecture drawers on mobile with a dedicated `min-height: 48px` summary tap bar, explicit `Swipe diagram →` horizontal scroll hint when open, and `touch-action: pan-x pan-y` on the inner `<pre>`.
63. Right-align the tenure years (`2002–Present`, `2023`, `2021`, `2019`, `2014–2015`) in `tabular-nums` `JetBrains Mono` so the timeline forms a clean vertical column down the right margin.
64. Add subtle tap feedback (`-webkit-tap-highlight-color: rgba(148, 56, 32, 0.12)` and `summary:active { background: #EAE5DB; }`) so mobile browsers show warm rust-tinted feedback instead of harsh blue highlight boxes.
65. Group the two Education degrees (`MS Applied Business Analytics — Jacksonville University, 2022` and `BS Information Studies — University of South Florida, 2018`) in a compact, non-collapsible hairline-ruled footer ledger right beneath the experience accordions so credentials are always visible without an extra tap.
66. Give every `<summary>` an unmistakable `:focus-visible` outline (`2px solid #943820; outline-offset: 2px`) for external keyboard and Switch Control users on mobile.
67. Format expanded role descriptions with concise 1–2 line technical outcome bullets (`—` rust markers) rather than dense 5-line paragraphs.
68. Highlight concrete enterprise stack keywords (`Oracle`, `Snowflake`, `Informatica`, `Python`, `SQL`, `MongoDB`, `Java/Selenium`, `GCP`) using understated `<code>` inline chips (`#EAE5DB`, `0.78em`) inside expanded experience panels.
69. Keep expanded `<details>` content indented cleanly (`padding-left: 0`, aligned flush with the `<summary>` title text) so narrow `320px`–`375px` viewports do not waste horizontal reading real estate.
70. Add a quiet hairline divider (`border-top: 1px dashed #DFD8CC`) separating the `<summary>` header from the expanded role bullets inside `[open]` experience rows.
71. Use the native HTML `name="experience-ledger"` attribute on the 5 experience `<details>` elements (progressive enhancement supported in modern Safari/Chrome) so opening one role calmly closes the previous one, keeping mobile scroll height compact.
72. Ensure graceful fallback in older mobile browsers that ignore `<details name="...">`—each item still expands/collapses independently with zero JS required.
73. Display a subtle summary count (`5 ROLES · TAP TO EXPAND`) in `0.68rem` `JetBrains Mono` above the experience ledger to cue interactivity without using hand-pointer emojis or animated arrows.
74. Keep the `Allen.Tools (2002–Present)` expanded body clearly split into its two chronological tracks (`Data Science & Agentic Systems, 2015–Present` and `Systems Engineering, 2006–Present`) with crisp bold lead-ins.
75. Set `scroll-margin-top: 1rem` on each `<details>` element so tapping a role near the bottom of the screen never hides its heading under browser chrome.
76. Avoid using `max-height` hacks for CSS accordion animations (which break when font size scales); rely on native `<details>` layout + lightweight opacity fade or modern `interpolate-size: allow-keywords` progressive enhancement.
77. Maintain at least `0.65rem` vertical breathing room between the last bullet of an expanded role and its bottom hairline rule so text never crowds borders.
78. **[HIGH-IMPACT]** Add an inline copy-email micro-interaction (`mr@allen.tools`) that swaps button text cleanly to `Copied ✓` in `#943820` with an `aria-live="polite"` status announcement and `2000ms` reset—requiring zero toast overlays or modal popups.
79. Give every interactive inline link inside expanded roles a generous vertical hit-area (`padding: 0.25rem 0`) while keeping underlined editorial styling (`text-underline-offset: 3px; text-decoration-thickness: 1px`).
80. Prevent double-tap zoom delays on `<summary>` elements and buttons by applying `touch-action: manipulation` across all mobile interactive controls.
81. Keep the `+` / `−` toggle symbol fixed-width (`width: 24px; text-align: right; flex-shrink: 0`) so long job titles wrap cleanly without pushing the toggle off-screen at `320px`.
82. Ensure `summary` uses `display: flex; justify-content: space-between; align-items: flex-start; gap: 0.75rem` so multi-line role titles never collide with the right-hand `+` indicator.
83. Style the `Kemper (2023)` expanded item with clean visual prominence on the 4 database engines (`Oracle`, `MSSQL`, `Postgres`, `Snowflake`) and `Informatica` PII compliance pipeline.
84. Keep `cursor: pointer` on all `<summary>` controls for hybrid tablet/mouse-connected mobile devices.
85. Prevent accidental text selection on rapid `<summary>` taps with `user-select: none` on `<summary>` only, while keeping the expanded detail body selectable (`user-select: text`).
86. Apply `color: var(--accent-rust)` to the role title when `<details[open]>` is active, giving instant visual confirmation of which role is currently being read.
87. Use subtle `border-left: 2px solid #943820` ONLY when a `<details>` drawer is actively `[open]` (never on closed items), turning the accent into a functional state indicator rather than static decoration.
88. Keep total expanded height of any single experience `<details>` item under `220px` at `375px` width so the entire role fits cleanly inside a single mobile screen alongside the Sticky Dock.
89. Add a compact `View Full Web CV →` hairline link (`min-height: 48px`) directly below Education linking to `/resume` for recruiters who prefer a traditional linear CV view.
90. Ensure print media (`@media print`) forces all `<details>` content visible or prints cleanly without hiding experience descriptions.
91. Ensure the 4 case-study ASCII `<details class="arch-diagram">` summaries show concise mobile-friendly titles (`Architecture: Hospitality POS/COGS`, `Architecture: OpenJarvis Telemetry`, `Architecture: Jessie Colors Vision`, `Architecture: CareerScout ATS`) so summaries don't wrap to 3 lines on `320px`.
92. Inside opened `<details class="arch-diagram">` blocks, add a hairline scroll-fade edge gradient ONLY on the right overflow edge (`mask-image` or subtle inset shadow) to signal horizontal scrollability of the ASCII diagram without adding noisy scrollbar chrome.
93. Set `font-size: 0.65rem; line-height: 1.42` on `<details class="arch-diagram"> pre code` at `<= 390px` so most ASCII diagrams require minimal horizontal panning while remaining crisp in `JetBrains Mono`.
94. Ensure expanding an ASCII `<details>` diagram inside a swipe card (if nested) never collapses or glitches parent scroll-snap positioning by keeping `contain: content` on the diagram drawer.
95. Use `transition-property: background-color, border-color, color` (never `transition: all`) on every mobile interactive rule to avoid unintended layout transition jank.
96. Keep all transition durations strictly within `140ms–200ms` (`cubic-bezier(0.2, 0, 0, 1)`) for Apple-like physical immediacy without sluggish drift.
97. Avoid hover-only visual cues on mobile by wrapping `:hover` enhancements in `@media (hover: hover)` so touch taps don't leave sticky hover colors behind on iOS Safari.
98. Test every `<details>`/`<summary>` disclosure with VoiceOver/TalkBack semantics (native `aria-expanded` is handled automatically by HTML5 `<details>`—do not override with broken manual ARIA).
99. Add a hairline `Back to Top ↑` plain text button (`min-height: 48px`, `JetBrains Mono`) at the bottom of the mobile dossier above the dock safe-area clearance so long-scroll readers can return to the Bento Hero cleanly.
100. Verify that toggling any `<details>` open/closed on `320px`, `375px`, and `390px` maintains `document.documentElement.scrollWidth <= document.documentElement.clientWidth`.

---

## Category 3 (101–150): Horizontal Swipe Showcase (`scroll-snap-type: x mandatory`) & Thumb Ergonomics

101. **[HIGH-IMPACT]** Present the 4 Production Case Studies (`Commercial Hospitality POS/COGS`, `OpenJarvis Telemetry`, `Jessie Colors Vision`, `CareerScout ATS`) on mobile (`< 768px`) as a horizontal editorial swipe track using `display: flex; overflow-x: auto; scroll-snap-type: x mandatory; scroll-snap-stop: always; gap: 0.85rem;`.
102. Apply `touch-action: pan-y` on the horizontal swipe container (or `pan-x pan-y` carefully tested so vertical page scrolling is never hijacked when a user flicks vertically across a case study card—strictly fulfilling the `touch-action: pan-y` guardrail).
103. Size each swipe card to `flex: 0 0 86%` (`max-width: 340px`) on `375px–430px` viewports so ~12% of the next case study peeks cleanly on the right edge, visually advertising horizontal swipeability without animated arrows.
104. Size swipe cards to `flex: 0 0 90%` on `320px–359px` viewports so inner typography maintains comfortable line lengths while still peeking the next card's left hairline border.
105. Use `scroll-padding-inline: 1.15rem` paired with `padding-inline: 1.15rem` (negative horizontal bleed `margin-inline: -1.15rem`) so cards swipe smoothly edge-to-edge across the viewport while snapping flush with the editorial content grid.
106. Set `scroll-snap-align: start` on every case study card so each snapped project aligns cleanly with the left typographic margin of the dossier.
107. Display an editorial counter in the section eyebrow (`03 / PRODUCTION SYSTEMS — 01 OF 04 · SWIPE`) in `JetBrains Mono` (`0.68rem`) so readers immediately know 4 case studies live in the horizontal track.
108. Keep each swipe card framed with a crisp `1px solid #DFD8CC` hairline border, `#FBF9F5` paper fill, `2px` corners, and zero heavy drop shadows—maintaining strict anti-template editorial discipline.
109. Add a thin top index bar inside each swipe card (`CASE 01 / 04` left, domain tag right, separated by a `1px solid #DFD8CC` rule on `#F3EFE7`) so every card reads like a numbered engineering field dossier sheet.
110. Equalize visual height rhythm across all 4 swipe cards (`align-items: stretch`) with `display: flex; flex-direction: column;` so the collapsible `<details class="arch-diagram">` button anchors cleanly near the bottom of each card (`margin-top: auto`).
111. Hide ugly desktop scrollbars on the mobile swipe track (`scrollbar-width: none; -ms-overflow-style: none;` + `::-webkit-scrollbar { display: none; }`) while adding a clean, subtle CSS-only position indicator or anchor pill bar underneath.
112. **[HIGH-IMPACT]** Add a 4-item compact pagination/jump bar directly beneath the swipe track (`01 Hospitality`, `02 OpenJarvis`, `03 Vision`, `04 CareerScout`) with `min-height: 48px` tap targets linking to `#case-hospitality`, `#case-openjarvis`, `#case-jessie-colors`, and `#case-careerscout`—giving one-tap direct access alongside swiping.
113. Enable smooth programmatic snap scrolling via `scroll-behavior: smooth` on the swipe container (`@media (prefers-reduced-motion: no-preference)`) so tapping any of the 4 jump labels glides smoothly to that card.
114. Cap each swipe card's metric chips to at most 2–3 high-signal `JetBrains Mono` metadata pills (`44–52% Shrink`, `Live Clover POS`, `US Foods MOXE`) with `flex-wrap: wrap; gap: 0.35rem` so they never overflow or crowd the card title.
115. Keep card titles concise (`1.22rem`, `Newsreader` 600, `line-height: 1.25`) with `(Confidential Commercial Client)` styled on its own subtle `0.72rem` `JetBrains Mono` sub-line on Case 01 so the heading wraps gracefully at `320px`.
116. Keep each swipe card's bullet list ultra-scannable (max 2–3 concise bullets, `0.92rem`, `line-height: 1.52`) so the entire card—including its ASCII blueprint toggle—fits comfortably inside one mobile viewport without awkward nested vertical scrolling.
117. Never nest a vertically scrollable container inside a horizontally scrollable swipe card; let cards size naturally to their compact content height.
118. Use `overscroll-behavior-x: contain` on the swipe track so swiping past Card 01 or Card 04 never accidentally triggers iOS Safari's swipe-back browser history gesture!
119. Add `-webkit-overflow-scrolling: touch` (legacy WebKit polish) alongside native momentum scroll so flicking through the 4 case studies feels silky on every iOS version.
120. Ensure desktop (`>= 768px`) renders all 4 case studies stacked vertically in the classic editorial flow—zero horizontal carousel on desktop!
121. Style Case 01 (`Commercial Hospitality Operations & POS/COGS Platform`) with strict privacy verification: zero client trade names anywhere in visible copy, `id` attributes, `aria-label`s, or comments.
122. Style Case 02 (`OpenJarvis Multi-Agent Telemetry & Persona Harness`) highlighting `0 LLM Tokens Nominal`, `15-Min Daemon`, `7-Day SQLite Cooldown`, and `Air-Gapped Local Router` (strictly omitting `FreeLLMAPI`).
123. Style Case 03 (`Jessie Colors Sensory-Safe Computer Vision Pipeline`) foregrounding `5× Facial CIE-LAB`, `+0.55px Bezier Shift`, and `EDT Pole of Inaccessibility`.
124. Style Case 04 (`CareerScout Automated Employer Intelligence Engine`) foregrounding `140+ Employers`, `Workday CXS JSON`, and `Parametric Local Firecrawl`.
125. **[HIGH-IMPACT]** Provide a secondary compact horizontal swipe strip for the **Core Technical Stack Matrix** (`Agents & MCP` · `Deterministic Python / PAL` · `SDD & Verification` · `Data & Linux Ops`) on mobile if desired, or keep the 3-Pillar Triad hairline-ruled and dedicate horizontal swipe exclusively to the 4 Production Case Studies so swipe interactions stay rare, intentional, and high-signal.
126. Set `min-width: 0` on every flex child inside the swipe cards (`article`, `ul`, `details`, `pre`) to eliminate classic flexbox horizontal-bleed bugs on iOS Safari.
127. Guarantee that opening a `<details class="arch-diagram">` inside a swipe card constrains `<pre>` strictly to `max-width: 100%; overflow-x: auto;` so the card itself never widens past its `86%` flex basis.
128. Add `role="region"` and `aria-label="Production Case Studies — swipe horizontally"` plus `tabindex="0"` on the swipe track so keyboard users can arrow-key scroll horizontally.
129. Render subtle `01`–`04` monospace card markers in `#943820` to create visual rhythm as the user swipes across the 4 cards.
130. Keep horizontal gap between swipe cards tight (`0.85rem` / `14px`) so both the active card and the peeking edge of the next card remain simultaneously legible on `375px`.
131. Add a subtle `border-color: #C7BEB0` distinction on the active/snapped card boundary without adding drop shadows or glow effects.
132. Ensure all metric chips inside swipe cards use `background: #F3EFE7; border: 1px solid #DFD8CC` rather than loud colored badges so the page stays calm and authoritative.
133. Prevent text wrapping mid-token on metrics like `44–52%`, `+0.55px`, `140+`, and `0-Token` by using non-breaking hyphens (`&#8209;`) or `white-space: nowrap` on `.metric-chip`.
134. Keep card internal padding balanced (`1.1rem 1.05rem`) so content breathes nicely inside the `1px` frame without feeling cramped at `320px`.
135. Allow the last card (`Case 04`) to align cleanly with the right edge via `padding-inline-end: 1.15rem` (or an `::after` spacer if needed in older WebKit) so the final card never gets cut off flush against the bezel.
136. Test `scroll-snap-stop: always` so a vigorous thumb flick lands cleanly on the next case study rather than accidentally skipping from Case 01 straight to Case 04.
137. Keep vertical spacing around the swipe showcase generous (`margin: 1rem -1.15rem 1.25rem`) so thumb swipes have a clean horizontal runway away from adjacent interactive rows.
138. Avoid auto-advancing carousels or timed slide rotations—every swipe must be 100% user-initiated.
139. **[HIGH-IMPACT]** Implement a subtle, zero-dependency vanilla JS IntersectionObserver (optional progressive enhancement, `< 15` lines, strictly read-only class toggle) that highlights the currently snapped card's pill in the `01 · 02 · 03 · 04` jump strip with an `#943820` underline as the user swipes—degrading cleanly with zero JS.
140. Ensure the `01 · 02 · 03 · 04` jump strip itself fits cleanly in a single row on `375px` (`display: grid; grid-template-columns: repeat(4, 1fr); gap: 0.35rem;`) with short labels (`01 POS`, `02 Jarvis`, `03 Vision`, `04 ATS`) so it never requires nested horizontal scrolling.
141. Give each jump-strip item `min-height: 48px`, `display: flex; flex-direction: column; align-items: center; justify-content: center;`, and `border-bottom: 2px solid transparent` (switching to `#943820` when active).
142. Ensure the swipe track renders crisp hairline borders on Retina (`2x` / `3x`) screens without sub-pixel blurring by avoiding fractional transforms on card containers.
143. Keep all inline `<code>` elements inside swipe cards styled with `word-break: break-word` so technical identifiers never blow out card widths at `320px`.
144. Place a short 1-sentence editorial lead above the swipe track (`Four production systems—swipe or tap a dossier tab below to inspect architecture blueprints.`) to orient first-time mobile visitors cleanly.
145. Keep swipe card heading hierarchy semantically valid (`<h3>` inside `<section>` headed by `<h2>`) for screen-reader landmark navigation.
146. Ensure clicking a Bento Hero quick-jump anchor (`#case-jessie-colors`) both scrolls vertically to Section 03 AND snaps the horizontal track directly to Card 03.
147. Avoid placing full-bleed heavy borders on individual bullets inside swipe cards; rely on `0.6rem` vertical spacing and subtle `—` rust dashes.
148. Guarantee that tapping inside a swipe card's body text never triggers unintended link navigation—keep only the explicit `<summary>` blueprint drawer interactive inside the card.
149. Verify horizontal swipe container renders with zero horizontal overflow on `document.documentElement` (`html`/`body` overflow stays `0px` because overflow is strictly scoped to `.case-swipe-track`).
150. Test swipe ergonomics one-handed with the right and left thumb on `375×812` and `390×844` viewports to confirm zero conflict between horizontal card snapping and vertical reading scroll.

---

## Category 4 (151–200): Sticky Thumb-Zone Dock & Recruiter Conversion Flows

151. **[HIGH-IMPACT]** Implement the mobile-only (`@media (max-width: 767px)`) **Sticky Thumb-Zone Dock** as a fixed bottom navigation bar (`position: fixed; bottom: 0; left: 0; right: 0; z-index: 50;`) with opaque warm paper `#FBF9F5`, a crisp `1px solid #DFD8CC` top hairline rule, zero glassmorphism/blur, and `padding-bottom: env(safe-area-inset-bottom, 0px)`.
152. Include exactly 3 high-intent recruiter actions inside the dock—**Email** (one-tap copy `mr@allen.tools` with `mailto:` secondary access), **GitHub** (`github.com/kayfay`), and **PDF CV** (`/assets/downloads/Allen_Tools_Resume.pdf`)—honoring `AGENTS.md` by excluding deactivated LinkedIn.
153. Give every dock item a minimum hit target of `>= 48px × 48px` (`min-height: 54px`, equal-width CSS Grid `grid-template-columns: repeat(3, 1fr)`), ensuring effortless thumb reach for both left-handed and right-handed one-hand operation.
154. Differentiate the primary conversion action (**Email**) visually inside the dock using solid `#1B1A19` ink fill with `#FBF9F5` text (transitioning to `#943820` on `:active` / copied state), while **GitHub** and **PDF CV** remain crisp quiet editorial cells separated by `1px solid #DFD8CC` vertical hairlines.
155. Add dedicated bottom body clearance (`padding-bottom: calc(5.25rem + env(safe-area-inset-bottom, 0px))` inside `@media (max-width: 767px)`) so the Sticky Dock never obscures the final Direct Dialogue signoff or copyright footer when scrolled to the bottom.
156. Hide the Sticky Dock completely on desktop (`display: none;` outside `@media (max-width: 767px)`) and in `@media print` so desktop and printed resumes remain 100% untouched.
157. Use crisp, restrained typographic labels inside the dock (`EMAIL`, `GITHUB`, `PDF CV`) paired with a tiny secondary micro-caption (`Copy`, `@kayfay`, `Download`) in `0.62rem` `JetBrains Mono`—avoiding generic Lucide icons or emojis completely!
158. If SVG glyphs are ever chosen for the dock, craft at most 3 ultra-minimal custom `16px` hairline geometric SVGs (`stroke-width: 1.5`, `currentColor`) inline—never import an external icon font or Lucide pack.
159. Ensure tapping **Email** on the Sticky Dock immediately copies `mr@allen.tools` to the clipboard AND reveals an inline confirmation (`COPIED ✓`) inside the button for 2.2 seconds without opening a disruptive modal.
160. Provide a companion `mailto:mr@allen.tools?subject=Principal%20DS%20%2F%20Agentic%20Systems%20Inquiry` link inside the bottom Direct Dialogue chapter so mobile recruiters who prefer launching Apple Mail / Gmail directly have one-tap native launch.
161. Ensure the **PDF CV** dock button includes the `download="Allen_Tools_Resume.pdf"` attribute and links directly to `/assets/downloads/Allen_Tools_Resume.pdf` (2-page ATS-verified PDF).
162. Include a quiet `Plain Text CV (.txt)` and `Web CV (/resume)` link pair inside Section 05 (`Direct Dialogue`) so recruiters pasting into ATS forms can grab `Allen_Tools_Resume.txt` in one tap without crowding the 3-slot dock.
163. Keep the Sticky Dock height compact (`56px` + `env(safe-area-inset-bottom)`) so it consumes `< 8%` of a `375×812` viewport height and never feels heavy or intrusive while reading.
164. **[HIGH-IMPACT]** Eliminate sticky-dock clutter on narrow `320px` viewports by using concise 1-word uppercase labels (`EMAIL`, `GITHUB`, `PDF`) with `font-size: 0.72rem; letter-spacing: 0.06em` so labels never wrap to two lines or clip horizontally.
165. Add a subtle `box-shadow: 0 -1px 0 #DFD8CC, 0 -4px 12px rgba(27, 26, 25, 0.04)` (barely visible whisper separation) rather than heavy dark drop shadows or neon borders on the dock edge.
166. Ensure all dock links opening external sites (`https://github.com/kayfay`) carry `target="_blank" rel="noopener noreferrer"` and clear accessible names (`aria-label="GitHub profile kayfay, opens in new tab"`).
167. Wrap the Sticky Dock in `<nav class="mobile-dock" aria-label="Primary recruiter actions">` so screen-reader users can jump straight to contact/CV actions from any landmark menu.
168. Keep the dock anchored flush to the viewport edges (`left: 0; right: 0; bottom: 0;`) rather than a floating pill with awkward side gaps that leak clipped body text underneath.
169. Add `padding-left: env(safe-area-inset-left, 0px); padding-right: env(safe-area-inset-right, 0px);` on the Sticky Dock so landscape mobile phones with notches/Dynamic Island never clip edge buttons.
170. Give the dock's **Email** button an explicit `type="button"` and `aria-live="polite"` feedback region so iOS VoiceOver announces `"Copied mr@allen.tools"` cleanly on tap.
171. Ensure the dock remains rock-steady during iOS Safari dynamic address bar collapse/expand by avoiding `100vh`-based positioning and relying strictly on `position: fixed; bottom: 0;`.
172. Keep the bottom **Direct Dialogue** section concise on mobile (headline + 1-sentence availability framing + `Open Mail Client` & `Plain Text CV` secondary links) so it complements rather than duplicates the Sticky Dock.
173. Add `scroll-padding-bottom: calc(64px + env(safe-area-inset-bottom, 0px))` on `html` inside `@media (max-width: 767px)` so keyboard Tab focus scrolling never hides a focused link behind the fixed dock.
174. Ensure `:focus-visible` outlines inside the Sticky Dock use `outline-offset: -3px` (inset) so focus rings are never clipped by `bottom: 0` or viewport edges.
175. Add a `1px` crisp active press response (`transform: scale(0.985)` under `prefers-reduced-motion: no-preference`, or subtle color shift under reduced motion) on dock items for tactile confidence.
176. Keep dock typography in the system UI sans / `JetBrains Mono` pairing—never Inter or Space Grotesk.
177. Pre-populate a clean, non-salesy email subject line (`?subject=Principal%20DS%20%2F%20Agentic%20Systems%20Inquiry`) on `mailto:` links to reduce recruiter typing friction on mobile keyboards.
178. Display a subtle status note in Section 05 (`Direct response — Jacksonville, FL (EST)`) so recruiters immediately know timezone and direct-principal responsiveness.
179. **[HIGH-IMPACT]** Audit the mobile recruiter conversion funnel end-to-end: from first paint at `375×812`, a recruiter can verify Seniority (`15+ yrs`), inspect a production architecture diagram, copy `mr@allen.tools`, or download `Allen_Tools_Resume.pdf` in **<= 2 taps** without ever scrolling back to the top.
180. Ensure the Sticky Dock's `z-index` (`50`) stays strictly predictable and never overlaps native iOS/Android system sheets or browser context menus.
181. Keep the dock's CSS surface color synchronized to `var(--bg-paper)` (`#FBF9F5`) with `background-clip: padding-box` so zero background bleed occurs along the `env(safe-area-inset-bottom)` home-indicator zone.
182. Avoid putting a "Call Me" phone number in the mobile dock (protecting privacy and preventing accidental dialer launches while scrolling).
183. Make sure the `/resume` page (`resume.md`) ALSO inherits the Sticky Dock on mobile (`< 768px`), replacing the **Web CV** cue with a quiet `← Dossier` link or keeping **Email / GitHub / PDF CV** consistent across both pages.
184. On `/resume` mobile view, add a clean `← Back to Executive Dossier` hairline link (`min-height: 48px`) at the top so mobile recruiters who tapped into the full Web CV can return effortlessly.
185. Ensure the PDF download link in the dock uses `relative_url` (`{{ '/assets/downloads/Allen_Tools_Resume.pdf' | relative_url }}`) so it works identically on `allen.tools`, `kayfay.github.io`, and `localhost` preview.
186. Verify that clicking **PDF CV** on iOS Safari opens the 2-page PDF natively in Safari's quick-look viewer with zero CORS or content-type errors.
187. Avoid pop-up newsletter forms, chat widgets, calendar embeds, or floating "Hire Me!" badges that violate editorial restraint.
188. Test dock tap accuracy with `touch-action: manipulation` so rapid taps on **Email** never zoom the viewport.
189. Keep the contrast ratio of every dock label `>= 7:1` (`#1B1A19` on `#FBF9F5` is `16.4:1`; `#FBF9F5` on `#1B1A19` is `16.4:1`; `#943820` on `#FBF9F5` is `6.6:1`—use `#1B1A19` for small secondary dock labels and `#943820` for bold/accent cues).
190. Ensure the dock degrades gracefully if a user zooms text to 200%: use `min-height: 54px` (never fixed `height: 54px`) and allow gentle label wrapping if font size doubles.
191. Prevent the dock from flickering during mobile elastic overscroll by avoiding `position: sticky` on the bottom bar (use `position: fixed` with `transform: translateZ(0)` only if Safari repaint glitches appear).
192. Keep dock markup cleanly encapsulated in `_layouts/default.html` directly after `</div>` (`.dossier-wrapper`) so every page gets it automatically without duplicating HTML inside Markdown files.
193. Add a subtle `1px solid #DFD8CC` divider between the 3 dock columns (`border-right: 1px solid #DFD8CC` on items 1 and 2) to mirror the hairline Bento Hero geometry.
194. Include a concise print-safe fallback (`Email: mr@allen.tools · Web: https://allen.tools · GitHub: github.com/kayfay`) inside `@media print` while hiding `.mobile-dock`.
195. Verify that `navigator.clipboard.writeText('mr@allen.tools')` works on HTTPS (`https://allen.tools`) and `localhost`, and that the `textarea` `execCommand('copy')` fallback triggers cleanly on plain HTTP or restricted WebViews.
196. Ensure the dock's **Email** button displays a non-breaking visual confirmation (`Copied ✓`) that fits within the button's exact column width at `320px` without causing any layout shift across the 3 dock columns.
197. Keep every CTA copy string grounded in direct engineering language (`Copy Email`, `GitHub`, `PDF CV`)—avoid vague marketing phrasing (`Let's Connect!`, `Say Hi!`).
198. Place a hairline-bordered `Download Plain Text CV (.txt)` button (`min-height: 48px`) in Section 05 specifically noting `ATS-ready · 80-col` for technical recruiters using mobile ATS tools.
199. Verify zero broken links (`200 OK` on `/`, `/resume`, `/assets/downloads/Allen_Tools_Resume.pdf`, `/assets/downloads/Allen_Tools_Resume.txt`, `/assets/css/style.css`, `/me.jpg`).
200. Confirm that hiding the desktop sidebar on mobile + revealing the Sticky Dock produces zero duplicate focusable elements in the hidden state (`display: none` removes hidden elements from the Tab order cleanly).

---

## Category 5 (201–250): Typography, Warm-Neutral Color Systems & Stitch Design DNA (`DESIGN.md`)

201. **[HIGH-IMPACT]** Remove `Inter` from `_layouts/default.html` and `assets/css/style.css` (honoring the `AGENTS.md` anti-template invariant: no Inter, Geist, Space Grotesk, or Lucide), replacing the UI sans stack with crisp native editorial system sans (`-apple-system, BlinkMacSystemFont, "Segoe UI", ui-sans-serif, system-ui, sans-serif`) alongside `Newsreader` (serif) and `JetBrains Mono` (code/metrics).
202. Codify the complete Stitch-extracted Design DNA into root `DESIGN.md` using CSS custom properties (`--bg-paper`, `--bg-surface`, `--bg-code`, `--ink-primary`, `--ink-secondary`, `--border-hairline`, `--accent-rust`, `--font-serif`, `--font-ui`, `--font-mono`, `--space-1`..`--space-8`).
203. Lock the warm-neutral page surface strictly to `#FBF9F5` (warm archival paper) and secondary surface to `#F3EFE7`—never pure `#FFFFFF` anywhere on the page background.
204. Lock primary body/heading ink strictly to `#1B1A19` (`16.4:1` contrast on `#FBF9F5`, exceeding WCAG AAA) for effortless outdoor mobile readability.
205. Verify secondary ink `#5D5953` on `#FBF9F5` (`6.7:1` contrast, WCAG AA+ even at small sizes) and `#5D5953` on `#F3EFE7` (`6.1:1`), darkening to `#524E49` if any small `0.68rem` label needs extra crispness on `#EAE5DB`.
206. Lock the single restrained accent strictly to `#943820` (editorial rust, `6.6:1` contrast on `#FBF9F5`)—forbidding any secondary brand color, blue link defaults, purple highlights, or gradients.
207. Use fluid clamp-free or carefully bounded mobile typography tokens inside `@media (max-width: 767px)`: Display H1 `1.6rem` (`25.6px`), Chapter H2 `1.45rem` (`23.2px`), Subhead H3 `1.18rem` (`18.9px`), Body `1rem` (`16px`–`17px`), Mono label `0.7rem` (`11.2px`).
208. Set tight, authoritative editorial tracking on `Newsreader` headings (`letter-spacing: -0.025em; line-height: 1.18`) and airy tracking on uppercase `JetBrains Mono` eyebrows (`letter-spacing: 0.1em; line-height: 1.35`).
209. Enable OpenType editorial ligatures and kerning (`font-kerning: normal; font-feature-settings: "kern" 1, "liga" 1;`) on `Newsreader` display and prose blocks.
210. Set `font-optical-sizing: auto` on `Newsreader` so its variable optical-size axis (`opsz 6..72`) automatically thickens hairlines at `16px` mobile body size and sharpens display serifs at `26px+`.
211. Restrict Google Fonts weights loaded in `<head>` strictly to what is rendered (`Newsreader: 400, 600, italic 400` and `JetBrains Mono: 400, 500`)—dropping unused weights and dropping `Inter` entirely to cut mobile font payload by ~45%.
212. Add `&display=swap` on the Google Fonts stylesheet URL and provide tuned fallback metrics (`Georgia, "Times New Roman", serif` and `ui-monospace, SFMono-Regular, Menlo, monospace`) to eliminate invisible-text flashes (FOIT) on 3G/4G mobile connections.
213. Maintain a disciplined `1.58`–`1.64` line-height on mobile body paragraphs (`16px`–`17px`)—slightly tighter than desktop's `1.72` so narrow mobile lines stay visually cohesive without floating apart.
214. Restrict italic `Newsreader` exclusively to the hero manifesto quote and persona proper nouns (*Dr. Cox*) so italics retain genuine editorial emphasis.
215. **[HIGH-IMPACT]** Separate mobile CSS cleanly into a dedicated `assets/css/mobile-dossier.css` (or clearly delineated `@media (max-width: 767px)` section in `assets/css/style.css` wrapped in `@media (max-width: 767px)`) so the `post_edit_verify.sh` hook deterministically guarantees zero bleed into desktop (`>= 768px`).
216. Keep `assets/css/style.css` desktop tokens (`>= 768px`) untouched, overriding only mobile-scoped spacing, typography, Bento, accordion, swipe, and dock properties inside `@media (max-width: 767px)`.
217. Document every color pair's exact WCAG contrast ratio in `DESIGN.md` so any future model switching onto the repo cannot drift into low-contrast pastel grays.
218. Use `#EAE5DB` exclusively for inline `<code>` tokens, ASCII `<pre>` surfaces, and brief `:active` tap states—never as a full-page section background.
219. Style inline `<code>` on mobile with `font-size: 0.8em; padding: 0.1em 0.3em; border-radius: 2px;` so technical tokens (`scipy`, `SQLite`, `CIE-LAB`, `+0.55px`) integrate smoothly into serif sentences without breaking line rhythm.
220. Use proper typographic punctuation throughout (`—` em-dashes, `–` en-dashes for date ranges, `×` multiplication sign in `5×`, curly quotes `“ ”`, apostrophes `’`, and middots `·`).
221. Set `text-underline-offset: 3px; text-decoration-thickness: 1px; text-decoration-color: rgba(148, 56, 32, 0.45);` on prose links so underlines sit below descenders like fine letterpress printing.
222. Style `::selection` with warm rust highlight (`background: rgba(148, 56, 32, 0.16); color: #1B1A19;`) for cohesive brand craft when recruiters highlight text on mobile.
223. Enforce a strict `4px` / `8px` spatial scale in `DESIGN.md` (`--sp-1: 0.25rem`, `--sp-2: 0.5rem`, `--sp-3: 0.75rem`, `--sp-4: 1rem`, `--sp-5: 1.5rem`, `--sp-6: 2rem`, `--sp-8: 3rem`) and ban arbitrary pixel padding offsets.
224. Keep all borders strictly `1px solid var(--border-hairline)` (`#DFD8CC`)—reserve `2px` thickness exclusively for active tab underlines and `:focus-visible` accessibility rings.
225. Use CSS custom property aliases for semantic roles (`--surface-canvas`, `--surface-subtle`, `--ink-strong`, `--ink-muted`, `--accent-primary`) in `DESIGN.md` so Stitch MCP exports map 1:1 into static CSS.
226. When importing Stitch MCP design context (`extract_design_context`), filter out any AI-generated Tailwind utility bloat, pure `#FFFFFF` fills, `Inter` font references, or heavy `box-shadow` tokens before writing `DESIGN.md`.
227. Keep every raw Stitch export (`fetch_screen_code`, `fetch_screen_image`) archived strictly inside `.loop/stitch_exports/` and excluded from GitHub Pages via `_config.yml` (`exclude: [.loop/]`).
228. Use `#2E7D32` (muted forest green, `5.1:1` on `#FBF9F5`) solely for the `6px` availability dot—never for buttons, badges, or text highlights.
229. Keep chapter numbers (`01`, `02`, `03`, `04`, `05`) formatted as zero-padded `tabular-nums` in `JetBrains Mono` (`#943820`) for crisp editorial indexing across mobile sections.
230. Ensure mobile chapter vertical rhythm is tighter and punchier than desktop (`margin-bottom: 2.5rem; padding-top: 2rem;` instead of desktop's `4.2rem` / `3.2rem`) to eliminate dead vertical scrolling on phones.
231. Add `text-rendering: optimizeLegibility` selectively on headings only (avoiding body text performance penalties on older mobile GPUs).
232. **[HIGH-IMPACT]** Configure `<meta name="theme-color" content="#FBF9F5">` in `_layouts/default.html` so iOS Safari and Android Chrome's top status bar and bottom toolbar tint seamlessly to the exact warm archival paper surface—making the dossier feel like a bespoke native editorial app.
233. Keep ASCII architecture diagrams inside `<details class="arch-diagram"> pre` strictly monochrome (`#1B1A19` on `#EAE5DB`) with crisp `1px solid #DFD8CC` outer border—never dark terminal neon green-on-black themes that clash with warm paper.
234. Prevent mobile browser auto-font inflation (`-webkit-text-size-adjust: 100%; text-size-adjust: 100%;`) so landscape rotation on iOS Safari never arbitrarily enlarges ASCII diagrams or Bento labels.
235. Standardize bullet indentation on mobile (`padding-left: 1.05rem` with `—` rust dash at `left: 0`) so bullets align tightly and preserve horizontal reading width on `320px` screens.
236. Keep strong lead-in phrases in bullets (`<strong>Yield Depletion Engine:</strong>`) in `Newsreader` 600 weight (same serif family, zero jarring font switching mid-sentence).
237. Avoid `text-transform: uppercase` on long phrases or full sentences; restrict uppercase strictly to short `1–3` word `JetBrains Mono` eyebrows and 3-word dock buttons.
238. Ensure zero decorative background SVGs, hero blobs, radial glows, diagonal stripes, or CSS noise textures are ever introduced.
239. Use `border-radius: 2px` consistently across avatar, metric chips, buttons, and swipe cards (one unified corner radius token `--radius-editorial: 2px` in `DESIGN.md`).
240. Keep horizontal dividers between major mobile chapters crisp (`1px solid #DFD8CC`), inset to the container margin rather than cluttered with ornaments.
241. Format the mobile `/resume` page (`resume.md`) with matching tight typographic scale (`h1: 1.5rem`, `h2: 1.15rem`, `h3: 1.02rem`, body `0.95rem`) inside `@media (max-width: 767px)` so it reads cleanly without awkward desktop margins.
242. Set `font-variant-ligatures: none` inside `<pre><code>` ASCII architecture diagrams so `->`, `--`, and `==` render as exact literal ASCII characters rather than mutated ligature glyphs.
243. Keep `JetBrains Mono` metrics inside Bento Hero sized at `1.35rem` (`font-weight: 500`) with tight `-0.03em` tracking so `15+` and `0-TOKEN` look engineered and crisp.
244. Pair every Bento metric number with a quiet 1-line `0.72rem` label directly underneath (`#5D5953`, `line-height: 1.3`) so stats never float without context.
245. Use `overflow-wrap: break-word` on `.dossier-content` globally inside `@media (max-width: 767px)` as a defensive floor against long URLs or technical strings.
246. Keep CSS specificity flat (single-class selectors like `.mobile-bento`, `.mobile-dock`, `.case-swipe-track`, `.exp-accordion`) with zero `!important` hacks outside `@media print` or reduced-motion overrides.
247. Document the exact Stitch MCP prompt template in `DESIGN.md` so future design iterations reproduce the identical Warm Editorial aesthetic without drifting into template slop.
248. Ensure every color token in `assets/css/style.css` and `assets/css/mobile-dossier.css` references `:root` CSS variables rather than scattered hardcoded hex codes.
249. Keep `<hr>` elements inside `resume.md` styled identically on mobile (`border: none; border-top: 1px solid var(--border-hairline); margin: 1.25rem 0;`) with zero heavy 3D browser default lines.
250. Verify visual consistency between the mobile web dossier and the compiled `Allen_Tools_Resume.pdf` (same rust `#943820` accent, charcoal `#1B1A19` ink, warm editorial hierarchy).

---

## Category 6 (251–300): Mobile Performance, Accessibility, Safe-Area Insets & Edge Cases

251. **[HIGH-IMPACT]** Update the viewport meta tag in `_layouts/default.html` to `<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">` so `env(safe-area-inset-bottom)`, `env(safe-area-inset-left)`, and `env(safe-area-inset-right)` activate properly on notched iPhones and modern Android edge-to-edge displays.
252. Keep total custom CSS payload (desktop + mobile combined) under `12 KB` uncompressed (`< 3.5 KB` gzipped) with zero external CSS libraries, Tailwind bundles, or icon packs.
253. Keep total client-side JavaScript under `1.5 KB` inline vanilla JS (clipboard copy + optional passive IntersectionObserver for swipe indicator)—guaranteeing near-zero Total Blocking Time (TBT) and instant First Input Delay / INP.
254. Add explicit `width="72" height="72"` and `decoding="async" fetchpriority="high"` attributes to `me.jpg` in the hero so Largest Contentful Paint (LCP) fires cleanly with `0.000` Cumulative Layout Shift (CLS).
255. Ensure zero render-blocking scripts in `<head>`—keep the tiny vanilla JS block at the very end of `<body>`.
256. Keep `preconnect` links strictly to `fonts.googleapis.com` and `fonts.gstatic.com` (`crossorigin`) and remove any unused font families to save an entire TLS + font-file roundtrip on mobile networks.
257. Add a clean `<a href="#main-content" class="skip-link">Skip to dossier content</a>` at the top of `<body>` (visually hidden until `:focus-visible`, styled with `#1B1A19` bg / `#FBF9F5` text, `min-height: 48px`) for mobile keyboard and screen-reader users.
258. Attach `id="main-content"` to `<main class="dossier-content">` so the skip link jumps straight past the sidebar/masthead.
259. Use `min-height: 100dvh` (with `min-height: 100vh` fallback declared immediately prior) only if full-height centering is needed—never trap page height in `height: 100vh; overflow: hidden;` which breaks iOS Safari dynamic address bar scrolling.
260. Never put `overflow-x: hidden` on `html` if it breaks `position: sticky`; use `overflow-x: clip` on `body` (with `overflow-x: hidden` fallback only where sticky isn't affected) so desktop sticky sidebar and mobile layouts both work flawlessly!
261. Verify `scrollWidth <= clientWidth` across all 4 mandatory test viewports: `320×568` (iPhone SE 1st gen / ultra-narrow), `375×812` (iPhone 13 mini / standard), `390×844` (iPhone 14/15), and `1280×800` (desktop regression baseline).
262. Test landscape mobile viewports (`667×375`, `767×390`) where width is still `< 768px` to verify the Bento Hero and Sticky Dock remain comfortable without consuming half the screen height.
263. At `@media (max-width: 767px) and (max-height: 450px)` (mobile landscape), reduce Sticky Dock height slightly (`min-height: 48px`) and hide secondary dock micro-captions so vertical reading room stays generous.
264. Verify zero horizontal overflow when every `<details>` accordion and every `<details class="arch-diagram">` is simultaneously open at `320px` and `375px`.
265. Enforce `@media (prefers-reduced-motion: reduce)` globally: set `scroll-behavior: auto !important;`, `animation-duration: 0.01ms !important;`, and `transition-duration: 0.01ms !important;` so vestibular-sensitive users experience zero motion.
266. **[HIGH-IMPACT]** Build a deterministic headless-browser verification script (stored safely outside `.agents/hooks/` or invoked by `post_edit_verify.sh` if present, e.g., Playwright/Chromium check or Python static + DOM audit) that verifies `scrollWidth <= clientWidth`, `>= 48px` touch targets, zero console errors, and pixel-identical desktop (`1280×800`) layout regression safety.
267. Validate all HTML output (`_layouts/default.html`, `index.md`, `resume.md`) for balanced tags, zero duplicate `id` attributes (critical when adding `.mobile-only` hero markup alongside desktop markup—never duplicate `#positioning` or `#case-hospitality`!), and valid ARIA roles.
268. Ensure no two elements share an `id` between desktop sidebar and mobile Bento Hero; share the exact same semantic DOM sections (`#positioning`, `#competencies`, `#case-studies`, `#history`, `#contact`) and style them responsively inside `@media (max-width: 767px)` whenever possible to avoid content duplication and SEO/screen-reader bloat!
269. Keep semantic single-DOM architecture for Case Studies (`#case-studies`) and Experience (`#history`) so both desktop and mobile read from the exact same HTML source—zero duplicated prose, zero risk of desktop/mobile content drift, and 100% single-source parity with `read_resume_source.py`!
270. Verify `python3 read_resume_source.py --verify-parity` continues to pass (`31/31` tokens, 4 ASCII diagrams, valid YAML, 0 privacy leaks, 0 forbidden links) after every mobile dossier edit.
271. Verify the privacy grep check from `AGENTS.md` (zero private hospitality client names or abbreviations across `index.md`, `resume.md`, `_layouts/`, `assets/`, `generate_resume.py`, `read_resume_source.py`) continues to exit `0` after every edit.
272. Verify `! grep -ri "freellmapi" index.md resume.md _layouts/ assets/` continues to exit `0` after every edit.
273. Test all interactive controls with `forced-colors: active` (Windows High Contrast / Android high-contrast text) by using semantic `<button>`, `<a>`, and `<details>` elements and `1px solid transparent` fallbacks where needed so borders stay visible.
274. Ensure every `<img>` has descriptive `alt` text (`alt="Allen Christopher Tools"`) and decorative status dots use `aria-hidden="true"`.
275. Add `rel="noopener noreferrer"` on every `target="_blank"` link to prevent reverse-tabnabbing on mobile browsers.
276. Ensure CSS never relies on `:hover` to reveal critical information (all case study metrics, architecture summaries, and experience dates are visible by default without hover).
277. Test mobile rendering with JavaScript completely disabled (`noscript` parity): Bento Hero, Tap-to-Expand `<details>`, Horizontal Swipe `scroll-snap`, PDF/TXT downloads, and `mailto:` links must work 100% natively in pure HTML/CSS!
278. When JavaScript IS disabled, ensure the Sticky Dock **Email** action gracefully functions as a real `<a href="mailto:mr@allen.tools">` (progressive enhancement: enhance `<a>` click with `preventDefault()` + clipboard copy in JS, or provide native `mailto:` fallback if clipboard fails) so zero-JS users can still tap Email!
279. Guard the `IntersectionObserver` active-card tracker with `if ('IntersectionObserver' in window)` so older mobile browsers never throw a runtime `ReferenceError`.
280. Set `passive: true` on any touch or scroll event listeners (if ever added) so browser compositor scrolling is never blocked on the main thread.
281. Verify `assets/css/mobile-dossier.css` is linked cleanly in `_layouts/default.html` using `media="(max-width: 767px)"` on the `<link>` tag **AND** wrapped inside `@media (max-width: 767px)` internally—so desktop browsers don't even treat mobile styles as render-blocking!
282. Add `preview.py` support for serving `assets/css/mobile-dossier.css` and `progress.html` cleanly on `localhost` with proper MIME types and `Cache-Control: no-store` during local iteration.
283. Ensure `progress.html` (Phase 5 visual diff gallery) is added to `_config.yml` `exclude:` so internal QA screenshots never deploy publicly to `https://allen.tools`.
284. **[HIGH-IMPACT]** Audit `progress.html` side-by-side at `320px`, `375×812`, `390×844`, and `1280×800` against the Google Stitch reference export (`.loop/stitch_exports/`) to verify visual restraint, crisp hairline alignment, Sticky Dock safe-area clearance, and pixel-identical desktop parity before sign-off.
285. Verify that tapping the mobile browser's "Reader Mode" on iOS Safari renders `index.md` cleanly as a coherent linear executive dossier without duplicating hero stats or dock labels (`nav.mobile-dock` and `aside.sidebar` are cleanly ignored by Reader Mode).
286. Test 200% browser text-zoom at `375px` width to ensure no text overlaps adjacent Bento cells, `<summary>` labels, or dock buttons.
287. Ensure `details.arch-diagram pre` has `tabindex="0"` and `aria-label="ASCII system architecture diagram, scroll horizontally"` so keyboard-only users can scroll wide diagrams horizontally.
288. Verify `CNAME` (`allen.tools`) and Jekyll `_config.yml` remain valid and GitHub Pages-compatible (zero unsupported Jekyll plugins, zero Node/npm build steps required on deploy).
289. Check that `assets/downloads/Allen_Tools_Resume.pdf` and `Allen_Tools_Resume.txt` stay synchronized whenever any wording changes in `index.md` or `resume.md`.
290. Test copy-email button in iOS Safari private browsing and Android Chrome WebView (e.g., opened from Slack/Gmail/Messages) where `navigator.clipboard` may reject—confirming the hidden `textarea` fallback copies reliably without jumping page scroll (`position: fixed; top: 0; opacity: 0;`).
291. Prevent iOS Safari from auto-linking phone-like digit sequences (`44–52%`, `2002–2026`) into ugly blue telephone links by adding `<meta name="format-detection" content="telephone=no">` in `_layouts/default.html`.
292. Verify zero mixed-content warnings under Cloudflare Full SSL (`https://allen.tools`)—all Google Fonts and internal asset links use `https://` or `relative_url`.
293. Keep all CSS selectors free of expensive universal layout thrashing (`* { transition: ... }` is strictly forbidden).
294. Ensure `<details>` open/close state never shifts the fixed Sticky Thumb-Zone Dock by even `1px`.
295. Test tapping jump links (`#case-hospitality`, `#history`, `#contact`) from both top-of-page and mid-scroll to verify smooth, accurate landing offsets on iOS Safari and Chrome Android.
296. Verify the `320px` viewport renders all 4 metric chips cleanly wrapped inside Case 01–04 cards with zero clipping or right-border overlap.
297. Verify `git diff` strictly matches `docs/specs/mobile-dossier/tasks.md` with zero accidental edits to `.agents/hooks/**`, `.github/**`, `legacy-jekyll/**`, or unrelated desktop CSS rules.
298. Run the 3-Reviewer Read-Only Critic Panel (Recruiter UX & Thumb Ergonomics, Editorial Craft & Anti-Slop, Technical & Accessibility) requiring `>= 3` concrete flaws surfaced per round until every lens scores `>= 9/10`.
299. Record every test run, viewport measurement, and Critic score with timestamps inside `.loop/log.md` so no unverified claim enters final sign-off.
300. Keep `AGENTS.md` under 200 lines and `.loop/patterns.md` under 40 lines after all phases complete so future model switches remain fast, clean, and deterministic.
