# DESIGN.md — Stitch Design DNA & Warm Editorial Tokens (`allen.tools`)

**Stitch Project:** `projects/8364753835162326406` (`allen.tools Mobile Dossier`)  
**Stitch Design System:** `assets/3a9ef4d1268e4d32bdef1b1d7d8e4a96`  
**Reference Exports:** `.loop/stitch_exports/batch1_mobile_dossier.{html,png}`  
**Scope:** Mobile-only (`@media (max-width: 767px)`) interactive dossier; desktop (`>= 768px`) untouched.

---

## 1. Color Tokens & WCAG Contrast Matrix

| CSS Custom Property | Value | Role | Contrast on `#FBF9F5` |
| :--- | :--- | :--- | :--- |
| `--bg-paper` | `#FBF9F5` | Primary warm archival canvas (never `#FFFFFF`) | — |
| `--bg-rail` | `#F3EFE7` | Secondary Bento stat cells, `[open]` accordion wash | — |
| `--code-bg` | `#EAE5DB` | Inline `<code>`, ASCII `<pre>`, `:active` tap tint | — |
| `--text-ink` | `#1B1A19` | Primary headings, body, solid primary dock CTA | `16.4:1` (AAA) |
| `--text-secondary` | `#5D5953` | Eyebrows, metadata, stack lines, captions | `6.7:1` (AA+) |
| `--border-hairline` | `#DFD8CC` | `1px` collapsed Bento dividers, ledger rules | — |
| `--accent-rust` | `#943820` | Single restrained accent: numerals, links, `+`/`−` | `6.6:1` (AA+) |
| `--status-green` | `#2E7D32` | Static `6px` availability dot only | `5.1:1` (AA) |

## 2. Typography Tokens (Anti-Template Stack)

- `--font-serif: 'Newsreader', Georgia, 'Times New Roman', serif;` (`font-optical-sizing: auto; font-kerning: normal;`)
- `--font-ui: -apple-system, BlinkMacSystemFont, 'Segoe UI', ui-sans-serif, system-ui, sans-serif;` *(NO Inter, Geist, Space Grotesk, or Lucide)*
- `--font-mono: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace;` (`font-variant-numeric: tabular-nums` on metrics/dates; `font-variant-ligatures: none` on ASCII `<pre>`)

### Mobile Type Scale (`< 768px`)
- Masthead / Eyebrows: `0.68rem` (`10.9px`) `JetBrains Mono`, uppercase, `letter-spacing: 0.1em`
- Bento Display H1: `1.55rem` (`24.8px`) `Newsreader` 600, `line-height: 1.18`, `letter-spacing: -0.025em`, `text-wrap: balance`
- Bento Metric Figures: `1.3rem` (`20.8px`) `JetBrains Mono` 500, `tabular-nums`
- Chapter H2: `1.45rem` (`23.2px`) `Newsreader` 600, `line-height: 1.22`
- Accordion / Card H3: `1.15rem` (`18.4px`) `Newsreader` 600, `line-height: 1.28`
- Body Prose: `1rem` (`16px`–`17px`) `Newsreader` 400, `line-height: 1.6`, `text-wrap: pretty`

## 3. Spatial Scale & Radius
- `8px` rhythm: `--sp-1: 0.25rem`, `--sp-2: 0.5rem`, `--sp-3: 0.75rem`, `--sp-4: 1rem`, `--sp-5: 1.5rem`, `--sp-6: 2rem`
- Unified corner radius: `--radius-editorial: 2px` (zero `16px+` rounded SaaS cards, zero drop shadows, zero glassmorphism).
- Touch target floor: `min-height: 48px` on all links/buttons/jump-tabs; `min-height: 56px` on `<details>` experience summaries.
