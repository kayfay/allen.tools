---
name: nano-banana-editorial-art
description: >-
  Art-direct, brief, validate, and preview bespoke editorial illustrations
  generated via the Nano Banana image-generator subagent for allen.tools.
  Activate whenever proposing, prompting, reviewing, or integrating custom
  visual plates, chapter vignettes, architectural diagrams, or Open Graph cards.
---

# Nano Banana Editorial Art Direction (`allen.tools`)

Direct the `image-generator` subagent (Nano Banana) to create restrained, museum-grade editorial technical illustrations that elevate authority without triggering "AI-generated portfolio slop" penalties from senior recruiters and engineers.

## Art Direction & Palette Contract

1. **Approved Asset Classes**:
   - **Archival Architectural Plates**: Warm paper (`#FBF9F5`) technical schematics, isometric mechanical/systems etchings, and monograph plates paired with crisp HTML/SVG text overlays (never rely on rasterized micro-text inside generated pixels).
   - **Chapter Spot Vignettes**: Minimalist 2-ink (`#1B1A19` charcoal ink + `#943820` rust accent) linocut/copperplate/architectural-drafting vignettes for case studies and writing headers.
   - **Open Graph & Social Preview Cards**: Clean `1200x630` editorial masthead plates that look sharp in LinkedIn/Slack/X/iMessage link unfurls.
   - **Subtle Print-Craft Dividers / Paper Plates**: Low-contrast geometric drafting marks that reinforce monograph authority.
2. **Strict Anti-Slop Guardrails**:
   - Keep real portrait photography (`me.jpg`) authentic; avoid AI-generated portraits, glowing brains, neon circuit boards, dark-mode purple/cyan gradients, stock-photo robots, or garbled pseudo-text inside diagrams.
3. **Prompting & Technical Delivery Checklist**:
   - Specify exact hex palette anchors (`#FBF9F5` warm archival paper background, `#1B1A19` fine ink linework, `#943820` restrained burnt-rust highlight), explicit aspect ratio, clean whitespace margins, and "no embedded text or letters" when labels will be rendered crisply in HTML/SVG.
   - Optimize final assets to compressed WebP/AVIF (with clean fallback), set explicit `width` and `height` attributes (`CLS = 0`), lazy-load below-the-fold plates (`loading="lazy" decoding="async"`), and write descriptive `alt` text (or `alt=""` for purely decorative dividers).
4. **Human Preview Gate**:
   - Generate candidate briefs first; present visual previews (via local preview HTML/server or saved image inspection) and obtain user sign-off before committing assets into production templates.

## Completion Criteria

- Every generated asset matches `#FBF9F5`/`#1B1A19`/`#943820`, passes a grayscale hierarchy check, contains zero garbled text, stays under target byte budget (`<= 120 KB` WebP per plate), and passes user visual preview approval.
