---
name: cv-monte-carlo-sim
description: >-
  Run and interpret calibrated multi-strategy Monte Carlo, A/B counterfactual,
  evolutionary Pareto bundle, and Latin-Hypercube sensitivity simulations
  (300,000+ runs) over candidate CV/portfolio recommendations in .loop/.
  Activate when ranking site improvements, modeling persona conversion lift,
  or checking synergy/cannibalization and rank stability.
---

# Multi-Strategy CV Effectiveness Simulator (`3 x 100,000` Runs)

Quantify and rank site improvement recommendations under uncertainty without fabricating fake "hiring guarantees." Every run outputs transparent, reproducible estimates anchored to measured site telemetry, `ai-era-job-kit` rubrics, and empirical HR/UX psychology priors.

## Simulation Architecture (3 Strategies x 100,000 Runs = 300,000 Total)

1. **Calibration Inputs (Measured First, Never Guessed)**:
   - Live site audit JSON (`allen.tools` DOM, asset weights, broken links, contrast, readability, subpage depth).
   - `ai-era-job-kit` baseline results (run in `/tmp` outside git so resume files never enter version control).
   - Structured recommendation catalog (`.loop/recommendations_500.json`) with per-item category, dimension deltas, effort hours, complexity/bloat risk, AI-slop risk, and pairwise synergy/conflict tags.
2. **Three Vectorized Execution Strategies (NumPy float32/float64 + optional `--device cuda` hook)**:
   - **Strategy 1 — Stratified Multi-Persona Visitor & Evolutionary Pareto Bundle Search (`100,000` runs)**:
     - Simulates 5 personas (**Technical Recruiter**, **Principal/VP Hiring Manager**, **Staff/Dev Panel**, **Advisory Executive**, **ATS/LLM Parser**) with realistic time budgets, attention decay, cognitive-load fatigue, visual-trust thresholds, and bloat/slop penalties.
     - Searches candidate bundles under diminishing-returns saturation, synergy bonuses, and conflict penalties to surface optimal Pareto bundles at 3 effort tiers: **Quick Wins**, **High-ROI Core**, and **Flagship Overhaul**.
   - **Strategy 2 — Controlled Individual A/B Counterfactual Trials (`100,000` runs)**:
     - Runs 200 matched control-vs-treatment counterfactual trials per recommendation (`200 x 500 = 100,000`) isolating marginal expected lift, standard error, 95% CI, ROI-per-effort-hour, and pairwise synergy/conflict lift.
   - **Strategy 3 — Latin-Hypercube Prior Sensitivity Sweeps (`100,000` runs)**:
     - Sweeps pessimistic, baseline, and optimistic priors across HR psychology weights, Nano Banana visual salience vs. AI-slop penalty, interactivity engagement vs. cognitive friction, and `ai-era-job-kit` weights to compute **Top-50 Win Probability**, **Mean Rank**, and **Rank Stability (IQR)**.
3. **Outputs & Interpretability**:
   - Save deterministic seed, full raw summaries (`.loop/simulation_results_500.json`), executive report (`.loop/simulation_report_500.md`), and interactive Editorial-Native HTML dashboard (`.loop/simulation_dashboard.html`) previewable locally.

## Completion Criteria

- Fixed RNG seed produces reproducible 300,000-run metrics with runtime and hardware stats logged.
- Report explicitly flags model assumptions, separates `ai-era-job-kit` metrics from HR/UX/viz metrics, and highlights both highest-ROI winners and high-risk/low-ROI items to reject.
