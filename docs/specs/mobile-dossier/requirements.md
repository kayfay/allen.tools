# Requirements Specification — Mobile-Only Interactive Dossier (`allen.tools`)

## 1. Scope & Isolation
- **REQ-MOB-01:** All mobile-specific layout, components, and interactions SHALL be isolated inside `@media (max-width: 767px)` so desktop (`>= 768px`) renders identically to the current Warm Editorial dossier.
- **REQ-MOB-02:** The implementation SHALL use pure static HTML/CSS (plus existing minimal vanilla JS for clipboard copy if needed) with zero build pipeline.

## 2. Core Mobile Dossier Components
1. **Bento-Grid Hero:** Scannable card layout displaying name (`Allen C. Tools`), role (`Principal Data Scientist & Agentic Systems Architect`), live availability status, and real quick-hit metrics (`15+ yrs` systems/ML, `4` production systems, `0-token` telemetry).
2. **Tap-to-Expand Experience:** Pure HTML `<details>`/`<summary>` role cards for `Allen.Tools`, `Kemper`, `Mercedes-Benz`, `Florida Blue`, and `BestBuy`.
3. **Horizontal Swipe Showcase:** Projects & skills in `scroll-snap-type: x mandatory` cards with `touch-action: pan-y`.
4. **Sticky Thumb-Zone Dock:** Floating mobile bottom bar (`env(safe-area-inset-bottom)`) with `>= 48px` one-tap actions: **Email (`mr@allen.tools`), GitHub (`@kayfay`), and Download PDF CV**.

## 3. Ergonomics, Accessibility & Anti-Slop
- **REQ-ERG-01:** Zero horizontal page overflow (`scrollWidth <= clientWidth`) at `320px`, `375px`, and `390px`.
- **REQ-ERG-02:** All interactive targets SHALL be `>= 48px` in tap height/width.
- **REQ-ERG-03:** Motion SHALL respect `@media (prefers-reduced-motion: reduce)`.
- **REQ-PRIV-01:** Strictly zero private hospitality brand names (`yellow[ -]?rose|yrbbq`).
