---
layout: article
title: Optimizing a Zero-Build Executive CV with 300,000 Monte Carlo Simulations
short_title: 300k CV Simulations
eyebrow: Architecture Note 05 / Quantitative UX Meta-Case Study
subtitle: Treating this very portfolio overhaul as a data science problem—evaluating 500 net-new recommendations across Pareto bundle evolution, A/B counterfactuals, and Latin-Hypercube prior sensitivity.
description: Meta-case study documenting the 500-recommendation and 300,000-simulation optimization of allen.tools.
topic: Data Science
read_time: 5 min
date_iso: 2026-12-23
date_label: Dec 2026
---

> **TL;DR:** Instead of guessing which portfolio improvements matter, I modeled 5 hiring personas, generated 500 net-new recommendations (including 7 negative-control anti-patterns), and ran **300,000 vectorized NumPy simulations** in 9.17 seconds to isolate the highest-ROI, rank-stable upgrades.

## Experimental Design (3 Strategies &times; 100,000 Runs)
- **Strategy 1 (100,000 runs):** 60,000 evolutionary Pareto bundle evaluations across 3 effort tiers (`<=25h`, `<=65h`, `<=130h`) + 40,000 stratified visitor session trials (10,000 per variant across Technical Recruiters, Hiring Managers, Staff Panels, Advisory Executives, and ATS/LLM Crawlers).
- **Strategy 2 (100,000 runs):** Controlled individual A/B counterfactuals (200 Common Random Numbers trials &times; 500 recs) estimating marginal basis-point lift, 95% CIs, and ROI/hour.
- **Strategy 3 (100,000 runs):** Latin-Hypercube prior sensitivity sweeps perturbing dimension weights, persona mix, bloat friction, and AI-slop skepticism (`0.4&times;` to `2.2&times;`).

## Key Findings That Shaped This Site
1. **Interactive proof dominates:** Pure-JS/Canvas proof micro-demos (PAL yield/COGS, OpenJarvis cooldown, Jessie Colors geometry, CareerScout tracer) and the client-side JD-to-Proof Matcher swept ranks `#1–#8` with `100%` P(Top-50) stability.
2. **Negative controls validated the model (`7/7` rejected `#494–#500`):** AI headshots (`-554 bps`), cyberpunk banners (`-522 bps`), floating sales banners (`-450 bps`), and Calendly/newsletter popups (`-400 bps`) were decisively punished by recruiter/engineer authenticity and cognitive-load penalties.
3. **Editorial restraint beats spectacle:** Guardrailed 2-ink archival plates + bespoke 1200&times;630 Open Graph cards paired with crisp HTML captions consistently scored positive while keeping zero-build sub-second load speeds.

*Epistemic note:* Simulated conversion percentages calibrate decision-support rankings under empirical psychology priors (Lindgaard 50ms halo, TheLadders 7.4s scan, Kahneman loss aversion &amp; Peak-End, Borkin memorability, Cleveland-McGill encoding)&mdash;never claimed as guaranteed real-world hiring rates.
