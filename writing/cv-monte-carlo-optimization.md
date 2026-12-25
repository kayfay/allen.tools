---
layout: article
title: Why I Ran 300,000+ Simulations on My Own Portfolio Site
short_title: 300k CV Simulations
eyebrow: Architecture Note 05 / Quantitative UX Meta-Case Study
subtitle: From a TV show and a dream about a college friend's PhD work to generating 500 to 1,000 improvement ideas and testing them against real metrics.
description: Meta-case study on how and why allen.tools was tested with 500 recommendations, 300,000 vectorized runs, and later 60-second GPU/CPU sweeps.
topic: Data Science
read_time: 4 min
date_iso: 2026-12-23
date_label: Dec 2026
authorship: human-drafted
---

> **TL;DR:** The simulations aren't even the best part to me. The real win was forcing myself to write down 500 to 1,000 concrete ideas and test them against metrics from research and open-source evaluation repos instead of guessing from a template.

## Where the Idea Came From
I'd been watching *VisionQuest* and Vision talk about running simulations, and then I had a dream about a conversation with a friend from college who was talking about running simulations in his PhD program. When I woke up, I thought back on how useful Monte Carlo runs are for ranking messy trade-offs.

For this site overhaul, I built 500 net-new recommendations (including 7 intentionally bad anti-patterns as sanity checks) and ran **300,000 vectorized NumPy simulations** in 9.17 seconds. In follow-up 60-second sweeps, I've pushed millions more evaluations across my local setup to check how ideas hold up when you change the weights and priorities.

## What Actually Helped Shape This Site
- Strategy 1 (100,000 runs): 60,000 Pareto bundle checks across 3 effort tiers (`<=25h`, `<=65h`, `<=130h`) plus 40,000 visitor session trials across 5 hiring personas.
- Strategy 2 (100,000 runs): 200 matched A/B counterfactual trials per idea across all 500 items to measure marginal lift and ROI per hour.
- Strategy 3 (100,000 runs): Latin-Hypercube sensitivity sweeps shifting weights, persona mix, bloat friction, and AI skepticism (`0.4x` to `2.2x`).

## What Surprised Me Most
Interactive demos and the client-side JD-to-Proof matcher swept ranks `#1` to `#8` every time. Meanwhile all 7 bad-idea controls landed dead last at `#494` to `#500` (AI headshots, loud sales banners, popups, heavy clutter).

*Honest note:* Those numbers are decision-support rankings under research priors (Lindgaard 50ms halo, TheLadders 7.4s scan, Kahneman loss aversion, Borkin memorability, Cleveland-McGill encoding). I don't treat them as guaranteed real-world hiring rates.
