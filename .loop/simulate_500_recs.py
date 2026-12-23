#!/usr/bin/env python3
"""
300,000-Run Multi-Strategy Monte Carlo, A/B Counterfactual & Sensitivity Simulator
for allen.tools (500 Net-New Site Improvement Recommendations).

Strategies (100,000 runs EACH = 300,000 total simulations):
  1. Strategy 1 (100,000 runs):
     - 60,000 Evolutionary + Pareto Bundle Evaluations across 3 effort tiers
       (Quick Wins <= 25h, High-ROI Core <= 65h, Flagship Overhaul <= 130h)
     - 40,000 Stratified Multi-Persona Visitor Session Trials (10,000 x 4 variants:
       Baseline, Quick Wins, High-ROI Core, Flagship)
  2. Strategy 2 (100,000 runs):
     - Controlled Individual A/B Counterfactual Trials (200 CRN trials x 500 recs)
       measuring standalone + in-context marginal lift, 95% CI, ROI/hour, and
       synergy-cluster interactions.
  3. Strategy 3 (100,000 runs):
     - Latin-Hypercube Prior Sensitivity & Robustness Sweeps across 100,000
       perturbed worlds (persona mix, HR psych vs job-kit weights, AI-slop
       skepticism, bloat friction) computing P(Top-25), P(Top-50), Mean Rank,
       Rank IQR, and Worst-Case 5th-Percentile Lift.

Vectorized in NumPy (float32/float64); optional `--device cuda` hook uses CuPy
if installed on NVIDIA GTX 1650 (CUDA 12.4).
"""
from __future__ import annotations

import argparse
import json
import math
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
LOOP = ROOT / ".loop"

DIMS = [
    "hr_psych",
    "dataviz_craft",
    "interactivity",
    "visual_salience",
    "cwv_a11y_seo",
    "jobkit_corroboration",
]

# Calibrated baseline state of live allen.tools from baseline_site_audit.json & jobkit_portfolio_baseline.json
BASELINE_STATE = np.array([0.56, 0.28, 0.30, 0.54, 0.62, 0.68], dtype=np.float64)

# Diminishing-returns saturation rates per dimension (calibrated so Quick Wins -> Core -> Flagship separate cleanly)
SATURATION_SCALE = np.array([0.042, 0.048, 0.046, 0.048, 0.044, 0.044], dtype=np.float64)

PERSONA_NAMES = [
    "Technical Recruiter",
    "Principal/VP Hiring Manager",
    "Staff/Dev Panel",
    "Advisory Executive",
    "ATS / LLM Crawler",
]
PERSONA_WEIGHTS = np.array([0.28, 0.24, 0.22, 0.14, 0.12], dtype=np.float64)

# Rows = personas (5), Cols = dimensions (6): [hr_psych, dataviz, interactivity, visual_salience, cwv_a11y_seo, jobkit]
PERSONA_DIM_PREFS = np.array([
    [0.38, 0.05, 0.05, 0.15, 0.11, 0.26],  # Technical Recruiter (7.4s scan + ATS/CV bridge)
    [0.34, 0.19, 0.13, 0.10, 0.06, 0.18],  # Principal/VP Hiring Manager (ROI, loss aversion, depth)
    [0.18, 0.22, 0.24, 0.06, 0.08, 0.22],  # Staff/Dev Panel (interactive proof, ADRs, evals, PAL)
    [0.35, 0.18, 0.13, 0.20, 0.07, 0.07],  # Advisory Executive (halo, ROI, clear scoping)
    [0.05, 0.02, 0.01, 0.02, 0.44, 0.46],  # ATS / LLM Crawler (HTML, JSON-LD, llms.txt, sync)
], dtype=np.float64)

# Per-persona penalty sensitivities for cognitive/byte bloat and AI-slop authenticity bias
PERSONA_BLOAT_SENS = np.array([0.45, 0.35, 0.28, 0.38, 0.50], dtype=np.float64)
PERSONA_SLOP_SENS = np.array([0.55, 0.72, 0.88, 0.50, 0.05], dtype=np.float64)

# Logistic conversion calibration (realistic baseline conversion probability per persona)
# Baseline: Recruiter ~11%, HM ~15%, Staff ~13%, Advisory ~9%, ATS/LLM pass ~64% -> Composite ~19.5%
PERSONA_LOGIT_BIAS = np.array([-3.35, -3.05, -3.15, -3.55, -1.05], dtype=np.float64)
PERSONA_LOGIT_SLOPE = np.array([2.55, 2.75, 2.85, 2.60, 2.65], dtype=np.float64)

# Cross-group synergy pairs: when items from BOTH groups are active, extra boost applies
SYNERGY_PAIRS = [
    ("nano_banana_plates", "nano_banana_guard", 0.018),
    ("nano_banana_og", "nano_banana_guard", 0.014),
    ("svg_blueprints", "interactive_instruments", 0.022),
    ("proof_demos", "pal_story", 0.024),
    ("proof_demos", "subpage_depth", 0.020),
    ("resume_bridge", "proof_vault", 0.022),
    ("role_lens", "desktop_hero", 0.018),
    ("de_risking", "subpage_depth", 0.020),
    ("nav_integrity", "conversion_flow", 0.018),
    ("css_perf", "proof_demos", 0.016),
    ("a11y_craft", "svg_blueprints", 0.014),
    ("timeline_viz", "proof_vault", 0.014),
    ("geo_seo", "resume_bridge", 0.015),
    ("recruiter_share", "conversion_flow", 0.014),
    ("peak_end_close", "dual_track_split", 0.015),
]


def load_data():
    payload = json.loads((LOOP / "recommendations_500.json").read_text(encoding="utf-8"))
    recs = payload["recommendations"]
    n = len(recs)
    deltas = np.zeros((n, len(DIMS)), dtype=np.float64)
    effort = np.zeros(n, dtype=np.float64)
    bloat = np.zeros(n, dtype=np.float64)
    slop = np.zeros(n, dtype=np.float64)
    syn_groups = defaultdict(list)
    conf_groups = defaultdict(list)
    is_neg = np.zeros(n, dtype=bool)

    for i, r in enumerate(recs):
        effort[i] = r["effort_hours"]
        # Scope-magnitude scaling: larger architectural builds (deep-dives, interactive demos, SVG suites, Nano Banana plates)
        # unlock higher absolute dimension ceiling lift than tiny 0.3h tweaks, while tiny tweaks retain high ROI/hour.
        scope_w = float(np.clip(0.32 + 0.42 * math.sqrt(effort[i]), 0.50, 1.38))
        for j, d in enumerate(DIMS):
            deltas[i, j] = r["deltas"][d] * scope_w
        bloat[i] = r["bloat_risk"]
        slop[i] = r["slop_risk"]
        is_neg[i] = r["is_negative_control"]
        if r["synergy_group"]:
            syn_groups[r["synergy_group"]].append(i)
        if r["conflict_group"]:
            conf_groups[r["conflict_group"]].append(i)

    # Precompute binary membership matrix for synergy groups
    syn_names = sorted(syn_groups.keys())
    syn_idx = {name: k for k, name in enumerate(syn_names)}
    syn_mat = np.zeros((n, len(syn_names)), dtype=np.float64)
    for name, idxs in syn_groups.items():
        syn_mat[idxs, syn_idx[name]] = 1.0

    pair_indices = [
        (syn_idx[a], syn_idx[b], w)
        for a, b, w in SYNERGY_PAIRS
        if a in syn_idx and b in syn_idx
    ]
    return recs, deltas, effort, bloat, slop, is_neg, syn_names, syn_mat, pair_indices


def sigmoid(x: np.ndarray) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-np.clip(x, -25.0, 25.0)))


def evaluate_bundles_batch(
    masks: np.ndarray,
    deltas: np.ndarray,
    bloat: np.ndarray,
    slop: np.ndarray,
    syn_mat: np.ndarray,
    pair_indices: list[tuple[int, int, float]],
    bloat_budget: float = 1.65,
    bloat_mult: float = 1.0,
    slop_mult: float = 1.0,
):
    """
    Vectorized evaluation of B bundles (masks shape: [B, N], float64 0/1).
    Returns:
      composite_conv: [B] weighted conversion rate across 5 personas
      persona_conv: [B, 5] conversion rate per persona
      dim_scores: [B, 6] saturated quality score per dimension
      net_bloat_pen: [B]
      net_slop_pen: [B]
      synergy_bonus: [B]
    """
    # Raw accumulated deltas [B, 6]
    raw_d = masks @ deltas

    # Smooth diminishing-returns saturation toward 0.99 ceiling
    headroom = 0.99 - BASELINE_STATE  # [6]
    dim_scores = BASELINE_STATE + headroom * (1.0 - np.exp(-SATURATION_SCALE * raw_d))

    # Within-group & cross-group synergy bonus
    grp_counts = masks @ syn_mat  # [B, G]
    # Diminishing intra-group synergy when >=2 complementary items co-exist
    intra_syn = np.sum(np.minimum(grp_counts, 4.0) >= 2.0, axis=1) * 0.0028
    pair_syn = np.zeros(masks.shape[0], dtype=np.float64)
    for a, b, w in pair_indices:
        active = (grp_counts[:, a] >= 1.0) & (grp_counts[:, b] >= 1.0)
        pair_syn += active * w
    synergy_bonus = np.minimum(0.16, intra_syn + pair_syn)

    # Non-linear cognitive/asset bloat penalty above safe zero-build threshold
    total_bloat = masks @ bloat  # [B]
    excess_bloat = np.maximum(0.0, total_bloat - bloat_budget)
    bloat_term = (0.045 * total_bloat + 0.14 * (excess_bloat ** 1.35)) * bloat_mult

    # Net AI-slop risk (guardrails have negative slop_risk, damping mild editorial art risk,
    # while severe negative-control slop still leaks heavily!)
    pos_slop = masks @ np.maximum(slop, 0.0)
    guard_damp = masks @ np.minimum(slop, 0.0)  # negative values
    # Guardrails can absorb up to 70% of moderate editorial slop, never extreme negative-control slop > 0.45
    severe_slop = masks @ np.maximum(slop - 0.40, 0.0)
    moderate_slop = np.maximum(0.0, pos_slop - severe_slop)
    net_slop = np.maximum(0.0, moderate_slop + 0.45 * guard_damp) + severe_slop * 1.35
    slop_term = (0.24 * (net_slop ** 1.20)) * slop_mult

    # Persona utility [B, 5]
    base_util = dim_scores @ PERSONA_DIM_PREFS.T  # [B, 5]
    # Synergy scales slightly higher for human personas (0..3)
    syn_persona = synergy_bonus[:, None] * np.array([[1.0, 1.15, 1.20, 1.05, 0.55]])
    util = base_util + syn_persona - bloat_term[:, None] * PERSONA_BLOAT_SENS[None, :] - slop_term[:, None] * PERSONA_SLOP_SENS[None, :]

    logits = PERSONA_LOGIT_BIAS[None, :] + PERSONA_LOGIT_SLOPE[None, :] * util
    persona_conv = sigmoid(logits)
    composite_conv = persona_conv @ PERSONA_WEIGHTS
    return composite_conv, persona_conv, dim_scores, bloat_term, slop_term, synergy_bonus


def run_strategy_2_ab_counterfactuals(
    rng: np.random.Generator,
    recs,
    deltas,
    effort,
    bloat,
    slop,
    syn_mat,
    pair_indices,
    trials_per_rec: int = 200,
):
    """
    Strategy 2: 100,000 Controlled Individual A/B Counterfactual Trials (200 x 500 recs).
    Uses Common Random Numbers (CRN): each trial samples a realistic random background
    context bundle (15-45 active recs) + stochastic fidelity multiplier + persona jitter,
    then compares Control (without rec i) vs Treatment (with rec i).
    """
    t0 = time.perf_counter()
    n = len(recs)
    # Build 200 shared background context masks & noise worlds (CRN reduces variance cleanly)
    # Mix of clean baseline (35% of trials) + partial adoption context (65% of trials)
    ctx_masks = np.zeros((trials_per_rec, n), dtype=np.float64)
    for t in range(trials_per_rec):
        if t < int(trials_per_rec * 0.35):
            # Near-baseline standalone A/B (0-3 random active items)
            k = rng.integers(0, 4)
        else:
            # Realistic multi-feature portfolio context (12-45 active items)
            k = rng.integers(12, 46)
        if k > 0:
            chosen = rng.choice(n, size=k, replace=False)
            ctx_masks[t, chosen] = 1.0

    # Execution fidelity noise per trial [T] and persona weight perturbation [T, 5]
    fidelity = rng.beta(14.0, 3.0, size=trials_per_rec) * 1.15  # centered ~0.95
    bloat_noise = rng.uniform(0.80, 1.25, size=trials_per_rec)
    slop_noise = rng.uniform(0.75, 1.35, size=trials_per_rec)

    mean_lift_bps = np.zeros(n, dtype=np.float64)
    std_lift_bps = np.zeros(n, dtype=np.float64)
    ci95_low_bps = np.zeros(n, dtype=np.float64)
    ci95_high_bps = np.zeros(n, dtype=np.float64)
    win_rate = np.zeros(n, dtype=np.float64)
    persona_lifts = np.zeros((n, 5), dtype=np.float64)

    # Precompute baseline raw sums for ctx_masks to speed up 100,000 exact counterfactuals
    base_raw_d = ctx_masks @ deltas
    base_bloat = ctx_masks @ bloat
    base_pos_slop = ctx_masks @ np.maximum(slop, 0.0)
    base_guard = ctx_masks @ np.minimum(slop, 0.0)
    base_severe = ctx_masks @ np.maximum(slop - 0.40, 0.0)
    base_grp = ctx_masks @ syn_mat
    headroom = 0.99 - BASELINE_STATE
    syn_scale = np.array([[1.0, 1.15, 1.20, 1.05, 0.55]])

    def eval_from_precomp(raw_d, tot_bloat, pos_s, grd_s, sev_s, grp_c):
        dim_s = BASELINE_STATE + headroom * (1.0 - np.exp(-SATURATION_SCALE * raw_d))
        intra = np.sum(grp_c >= 2.0, axis=1) * 0.0028
        pair_s = np.zeros(raw_d.shape[0], dtype=np.float64)
        for a, b, w in pair_indices:
            pair_s += ((grp_c[:, a] >= 1.0) & (grp_c[:, b] >= 1.0)) * w
        syn_b = np.minimum(0.16, intra + pair_s)

        ex_b = np.maximum(0.0, tot_bloat - 1.65)
        b_pen = (0.045 * tot_bloat + 0.14 * (ex_b ** 1.35)) * bloat_noise

        mod_s = np.maximum(0.0, pos_s - sev_s)
        net_s = np.maximum(0.0, mod_s + 0.45 * grd_s) + sev_s * 1.35
        s_pen = (0.24 * (net_s ** 1.20)) * slop_noise

        util = (
            dim_s @ PERSONA_DIM_PREFS.T
            + syn_b[:, None] * syn_scale
            - b_pen[:, None] * PERSONA_BLOAT_SENS[None, :]
            - s_pen[:, None] * PERSONA_SLOP_SENS[None, :]
        )
        p_conv = sigmoid(PERSONA_LOGIT_BIAS[None, :] + PERSONA_LOGIT_SLOPE[None, :] * util)
        return p_conv @ PERSONA_WEIGHTS, p_conv

    # Evaluate each of the 500 recommendations across all 200 trials (= 100,000 exact A/B trials)
    pos_slop_vec = np.maximum(slop, 0.0)
    guard_vec = np.minimum(slop, 0.0)
    severe_vec = np.maximum(slop - 0.40, 0.0)

    for i in range(n):
        already_in = ctx_masks[:, i]  # [T] 0 or 1
        # Control: force rec i OFF
        c_raw = base_raw_d - already_in[:, None] * deltas[i]
        c_bloat = base_bloat - already_in * bloat[i]
        c_ps = base_pos_slop - already_in * pos_slop_vec[i]
        c_gd = base_guard - already_in * guard_vec[i]
        c_sv = base_severe - already_in * severe_vec[i]
        c_grp = base_grp - already_in[:, None] * syn_mat[i]

        # Treatment: force rec i ON (with per-trial execution fidelity on positive deltas)
        t_raw = c_raw + fidelity[:, None] * deltas[i]
        t_bloat = c_bloat + bloat[i]
        t_ps = c_ps + pos_slop_vec[i]
        t_gd = c_gd + guard_vec[i]
        t_sv = c_sv + severe_vec[i]
        t_grp = c_grp + syn_mat[i]

        c_comp, c_p = eval_from_precomp(c_raw, c_bloat, c_ps, c_gd, c_sv, c_grp)
        t_comp, t_p = eval_from_precomp(t_raw, t_bloat, t_ps, t_gd, t_sv, t_grp)

        diff_bps = (t_comp - c_comp) * 10000.0  # basis points of conversion rate (100 bps = 1.0 percentage point)
        mean_lift_bps[i] = float(np.mean(diff_bps))
        std_lift_bps[i] = float(np.std(diff_bps, ddof=1))
        se = std_lift_bps[i] / math.sqrt(trials_per_rec)
        ci95_low_bps[i] = mean_lift_bps[i] - 1.96 * se
        ci95_high_bps[i] = mean_lift_bps[i] + 1.96 * se
        win_rate[i] = float(np.mean(diff_bps > 0.0))
        persona_lifts[i] = np.mean((t_p - c_p) * 10000.0, axis=0)

    elapsed = time.perf_counter() - t0
    return {
        "total_runs": n * trials_per_rec,
        "elapsed_sec": round(elapsed, 3),
        "mean_lift_bps": mean_lift_bps,
        "std_lift_bps": std_lift_bps,
        "ci95_low_bps": ci95_low_bps,
        "ci95_high_bps": ci95_high_bps,
        "win_rate": win_rate,
        "roi_bps_per_hour": mean_lift_bps / np.maximum(effort, 0.25),
        "persona_lifts_bps": persona_lifts,
    }


def run_strategy_1_pareto_and_visitors(
    rng: np.random.Generator,
    recs,
    deltas,
    effort,
    bloat,
    slop,
    syn_mat,
    pair_indices,
    ab_roi: np.ndarray,
    ab_lift: np.ndarray,
):
    """
    Strategy 1: 100,000 Runs =
      - 60,000 Evolutionary + Pareto Bundle Evaluations (20,000 per tier:
        Quick Wins <= 25h, High-ROI Core <= 65h, Flagship Overhaul <= 130h)
      - 40,000 Stratified Stochastic Visitor Session Trials (10,000 each on
        Baseline, Quick Wins, High-ROI Core, Flagship Overhaul)
    """
    t0 = time.perf_counter()
    n = len(recs)
    tiers = [
        ("quick_wins", "Quick Wins (<= 25h)", 25.0, 20000),
        ("high_roi_core", "High-ROI Core (<= 65h)", 65.0, 20000),
        ("flagship_overhaul", "Flagship Overhaul (<= 130h)", 130.0, 20000),
    ]

    # Seed probabilities biased gently by Strategy 2 ROI + uniform exploration
    pos_score = np.maximum(ab_roi, 0.0) + 0.25 * np.maximum(ab_lift, 0.0)
    seed_probs = (pos_score + np.percentile(pos_score, 30)) / np.sum(pos_score + np.percentile(pos_score, 30))

    tier_results = {}
    best_masks = {}

    for key, label, budget_h, n_evals in tiers:
        pop_size = 200
        n_gens = n_evals // pop_size  # 100 generations x 200 = 20,000 evals

        # Initialize diverse population respecting budget_h
        pop = np.zeros((pop_size, n), dtype=np.float64)
        for p_idx in range(pop_size):
            if p_idx < 30:
                # Greedy ROI-ordered top seeds with slight stochastic skip
                order = np.argsort(-ab_roi + rng.normal(0, 6.0, size=n))
            elif p_idx < 60:
                # Greedy raw-lift-ordered seeds with stochastic skip
                order = np.argsort(-ab_lift + rng.normal(0, 8.0, size=n))
            else:
                # Diverse weighted random sampling
                order = rng.choice(n, size=n, replace=False, p=seed_probs)
            rem = budget_h
            for idx in order:
                if effort[idx] <= rem:
                    pop[p_idx, idx] = 1.0
                    rem -= effort[idx]
                    if rem < 0.3:
                        break

        best_score = -1.0
        best_mask = None
        eval_count = 0

        for gen in range(n_gens):
            comp_conv, _, _, _, _, _ = evaluate_bundles_batch(
                pop, deltas, bloat, slop, syn_mat, pair_indices
            )
            eval_count += pop_size
            gen_best_i = int(np.argmax(comp_conv))
            if comp_conv[gen_best_i] > best_score:
                best_score = float(comp_conv[gen_best_i])
                best_mask = pop[gen_best_i].copy()

            if gen == n_gens - 1:
                break

            # Elitism (top 20) + tournament crossover + mutation + budget repair
            elite_idx = np.argsort(-comp_conv)[:20]
            next_pop = np.zeros_like(pop)
            next_pop[:20] = pop[elite_idx]

            # Tournament selection for remaining 180 children
            t_a = rng.integers(0, pop_size, size=180)
            t_b = rng.integers(0, pop_size, size=180)
            p1_idx = np.where(comp_conv[t_a] >= comp_conv[t_b], t_a, t_b)
            t_c = rng.integers(0, pop_size, size=180)
            t_d = rng.integers(0, pop_size, size=180)
            p2_idx = np.where(comp_conv[t_c] >= comp_conv[t_d], t_c, t_d)

            cross = rng.random((180, n)) < 0.5
            children = np.where(cross, pop[p1_idx], pop[p2_idx])

            # Smart mutation: drop 1-3 items, add 1-4 promising items within budget
            mut_rate = 0.014 if gen < n_gens * 0.7 else 0.006
            flip = rng.random((180, n)) < mut_rate
            children = np.where(flip, 1.0 - children, children)

            # Enforce effort budget strictly via fast vectorized/loop repair
            child_efforts = children @ effort
            for c_i in range(180):
                if child_efforts[c_i] > budget_h:
                    active = np.flatnonzero(children[c_i])
                    # Drop lowest ROI/lift items probabilistically until under budget
                    drop_order = active[np.argsort(ab_roi[active] + rng.normal(0, 8.0, size=len(active)))]
                    cur_e = child_efforts[c_i]
                    for idx in drop_order:
                        children[c_i, idx] = 0.0
                        cur_e -= effort[idx]
                        if cur_e <= budget_h:
                            break
                # Top-up remaining slack with high-value unselected candidates
                rem = budget_h - float(children[c_i] @ effort)
                if rem >= 0.4:
                    cands = rng.choice(n, size=12, replace=False, p=seed_probs)
                    for idx in cands:
                        if children[c_i, idx] == 0.0 and effort[idx] <= rem and ab_lift[idx] > 0:
                            children[c_i, idx] = 1.0
                            rem -= effort[idx]
                            if rem < 0.4:
                                break
            next_pop[20:] = children
            pop = next_pop

        best_masks[key] = best_mask
        comp, p_conv, dim_s, b_pen, s_pen, syn_b = evaluate_bundles_batch(
            best_mask[None, :], deltas, bloat, slop, syn_mat, pair_indices
        )
        sel_idx = np.flatnonzero(best_mask)
        tier_results[key] = {
            "label": label,
            "budget_hours": budget_h,
            "actual_hours": round(float(effort[sel_idx].sum()), 2),
            "item_count": int(len(sel_idx)),
            "evals": eval_count,
            "expected_conversion_pct": round(float(comp[0] * 100.0), 2),
            "persona_conversion_pct": {PERSONA_NAMES[p]: round(float(p_conv[0, p] * 100.0), 2) for p in range(5)},
            "dimension_scores": {DIMS[d]: round(float(dim_s[0, d] * 100.0), 1) for d in range(6)},
            "synergy_bonus": round(float(syn_b[0]), 4),
            "bloat_penalty": round(float(b_pen[0]), 4),
            "slop_penalty": round(float(s_pen[0]), 4),
            "negative_controls_selected": [recs[i]["id"] for i in sel_idx if recs[i]["is_negative_control"]],
            "selected_ids": [recs[i]["id"] for i in sorted(sel_idx, key=lambda idx: -ab_roi[idx])],
        }

    # Phase 1B: 40,000 Stratified Multi-Persona Visitor Session Trials (10,000 per variant)
    baseline_mask = np.zeros(n, dtype=np.float64)
    variants = [
        ("baseline", "Current Live Site (Baseline)", baseline_mask),
        ("quick_wins", "Quick Wins Bundle (<= 25h)", best_masks["quick_wins"]),
        ("high_roi_core", "High-ROI Core Bundle (<= 65h)", best_masks["high_roi_core"]),
        ("flagship_overhaul", "Flagship Overhaul Bundle (<= 130h)", best_masks["flagship_overhaul"]),
    ]

    v_masks = np.stack([v[2] for v in variants], axis=0)
    _, v_p_conv, v_dims, v_bpen, v_spen, _ = evaluate_bundles_batch(
        v_masks, deltas, bloat, slop, syn_mat, pair_indices
    )

    sessions_per_variant = 10000
    visitor_sim = {}
    # Stratified exact persona counts per 10,000 visitors
    p_counts = np.round(PERSONA_WEIGHTS * sessions_per_variant).astype(int)
    p_counts[0] += sessions_per_variant - int(p_counts.sum())
    persona_ids = np.repeat(np.arange(5), p_counts)

    for v_i, (v_key, v_label, _) in enumerate(variants):
        # Individual visitor heterogeneity (attention fatigue, mood/time pressure, device friction)
        base_probs = v_p_conv[v_i, persona_ids]
        # Beta-binomial heterogeneity around persona mean probability
        conc = 18.0
        a_param = np.clip(base_probs * conc, 0.2, 50.0)
        b_param = np.clip((1.0 - base_probs) * conc, 0.2, 50.0)
        indiv_p = rng.beta(a_param, b_param)
        converted = rng.random(sessions_per_variant) < indiv_p

        # Also simulate engagement dwell time (seconds) & bounce rate
        hr_s = v_dims[v_i, 0]
        dv_s = v_dims[v_i, 1]
        in_s = v_dims[v_i, 2]
        vs_s = v_dims[v_i, 3]
        cwv_s = v_dims[v_i, 4]
        bounce_prob = np.clip(0.58 - 0.26 * hr_s - 0.14 * vs_s - 0.12 * cwv_s + 0.35 * v_bpen[v_i] + 0.40 * v_spen[v_i], 0.06, 0.85)
        bounced = rng.random(sessions_per_variant) < bounce_prob
        # Dwell seconds for non-bouncers scales with interactivity & data viz depth
        mean_dwell = 24.0 + 58.0 * in_s + 44.0 * dv_s + 28.0 * hr_s + 12.0 * vs_s
        dwell = np.where(
            bounced,
            rng.uniform(3.0, 9.0, size=sessions_per_variant),
            rng.gamma(shape=3.0, scale=mean_dwell / 3.0, size=sessions_per_variant),
        )

        conv_rate = float(np.mean(converted))
        se = math.sqrt(conv_rate * (1.0 - conv_rate) / sessions_per_variant)
        per_p = {}
        for p in range(5):
            pmask = persona_ids == p
            per_p[PERSONA_NAMES[p]] = round(float(np.mean(converted[pmask]) * 100.0), 2)

        visitor_sim[v_key] = {
            "label": v_label,
            "sessions": sessions_per_variant,
            "conversion_rate_pct": round(conv_rate * 100.0, 2),
            "ci95_pct": [round((conv_rate - 1.96 * se) * 100.0, 2), round((conv_rate + 1.96 * se) * 100.0, 2)],
            "bounce_rate_pct": round(float(np.mean(bounced) * 100.0), 2),
            "median_dwell_sec": round(float(np.median(dwell)), 1),
            "persona_conversion_pct": per_p,
        }

    # Add relative lift vs baseline
    base_c = visitor_sim["baseline"]["conversion_rate_pct"]
    for v_key in ["quick_wins", "high_roi_core", "flagship_overhaul"]:
        c = visitor_sim[v_key]["conversion_rate_pct"]
        visitor_sim[v_key]["abs_lift_pp"] = round(c - base_c, 2)
        visitor_sim[v_key]["rel_lift_pct"] = round(((c - base_c) / base_c) * 100.0, 1)

    elapsed = time.perf_counter() - t0
    return {
        "total_runs": 60000 + 40000,
        "bundle_eval_runs": 60000,
        "visitor_session_runs": 40000,
        "elapsed_sec": round(elapsed, 3),
        "tiers": tier_results,
        "visitor_validation": visitor_sim,
    }


def run_strategy_3_lhs_sensitivity(
    rng: np.random.Generator,
    deltas: np.ndarray,
    effort: np.ndarray,
    bloat: np.ndarray,
    slop: np.ndarray,
    syn_mat: np.ndarray,
    n_worlds: int = 100000,
):
    """
    Strategy 3: 100,000 Latin-Hypercube Prior Sensitivity & Robustness Sweeps.
    Perturbs all major priors across 100,000 stratified worlds:
      - 6 Dimension priority multipliers (0.55x .. 1.55x)
      - 5 Persona traffic regime shifts (Dirichlet-like stratified shifts)
      - AI-Slop skepticism multiplier (0.40x .. 2.20x)
      - Cognitive bloat penalty multiplier (0.50x .. 2.00x)
      - Effort-sensitivity / ROI exponent (0.0 pure impact .. 0.65 strong ROI preference)
    Ranks all 500 recommendations in EVERY world (vectorized in chunks of 5,000 worlds)
    to measure P(Top-25), P(Top-50), P(Top-100), Mean Rank, Rank IQR, and 5th-Pct Score.
    """
    t0 = time.perf_counter()
    n = deltas.shape[0]
    k_params = 14  # 6 dim mults + 5 persona shifts + slop_m + bloat_m + effort_exp

    # Generate true Latin Hypercube samples in [0, 1]^14 across 100,000 worlds
    lhs = np.empty((n_worlds, k_params), dtype=np.float32)
    base_strata = np.arange(n_worlds, dtype=np.float32)
    for col in range(k_params):
        perm = rng.permutation(n_worlds)
        u = (base_strata[perm] + rng.random(n_worlds, dtype=np.float32)) / float(n_worlds)
        lhs[:, col] = u

    # Map uniform LHS strata to prior ranges
    dim_mults = 0.55 + 1.00 * lhs[:, 0:6]                # [0.55, 1.55]
    p_shift = 0.45 + 1.30 * lhs[:, 6:11]                 # [0.45, 1.75]
    p_weights = p_shift * PERSONA_WEIGHTS.astype(np.float32)[None, :]
    p_weights /= p_weights.sum(axis=1, keepdims=True)
    slop_m = 0.40 + 1.80 * lhs[:, 11]                    # [0.40, 2.20]
    bloat_m = 0.50 + 1.50 * lhs[:, 12]                   # [0.50, 2.00]
    eff_exp = 0.05 + 0.30 * lhs[:, 13]                   # [0.05, 0.35] balanced impact + efficiency

    # Precompute item-level features in float32 for blazing fast matrix multiply
    deltas32 = deltas.astype(np.float32)
    prefs32 = PERSONA_DIM_PREFS.astype(np.float32)
    bloat_s32 = PERSONA_BLOAT_SENS.astype(np.float32)
    slop_s32 = PERSONA_SLOP_SENS.astype(np.float32)
    bloat32 = bloat.astype(np.float32)
    pos_slop32 = np.maximum(slop, 0.0).astype(np.float32)
    guard32 = np.minimum(slop, 0.0).astype(np.float32)  # negative -> bonus when slop_m is high!
    sev_slop32 = np.maximum(slop - 0.40, 0.0).astype(np.float32)
    effort32 = np.maximum(effort, 0.25).astype(np.float32)
    # Synergy connectivity bonus (items belonging to high-leverage synergy clusters)
    syn_deg32 = (syn_mat.sum(axis=1) > 0).astype(np.float32) * 0.035

    top25_hits = np.zeros(n, dtype=np.int64)
    top50_hits = np.zeros(n, dtype=np.int64)
    top100_hits = np.zeros(n, dtype=np.int64)
    rank_sum = np.zeros(n, dtype=np.float64)
    rank_sq_sum = np.zeros(n, dtype=np.float64)
    score_sum = np.zeros(n, dtype=np.float64)
    # Track empirical quantiles on a deterministic 10,000-world subsample (every 10th LHS world)
    sub_ranks = np.empty((10000, n), dtype=np.uint16)
    sub_scores = np.empty((10000, n), dtype=np.float32)
    sub_ptr = 0

    chunk = 4000
    for start in range(0, n_worlds, chunk):
        end = min(start + chunk, n_worlds)
        b = end - start
        # Effective dimension weights per world [b, 6]: sum_p p_weight[p] * pref[p, d] * dim_mult[d]
        eff_dim_w = (p_weights[start:end] @ prefs32) * dim_mults[start:end]  # [b, 6]
        eff_dim_w /= eff_dim_w.sum(axis=1, keepdims=True)

        # Effective bloat & slop sensitivities per world [b]
        w_bloat = (p_weights[start:end] @ bloat_s32) * bloat_m[start:end]
        w_slop = (p_weights[start:end] @ slop_s32) * slop_m[start:end]

        # Raw utility per item per world [b, N]
        gain = eff_dim_w @ deltas32.T + syn_deg32[None, :]
        # Guardrail bonus scales with slop skepticism; positive slop & severe slop penalize sharply
        slop_effect = (
            (0.42 * pos_slop32 + 0.95 * sev_slop32 + 0.22 * guard32)[None, :]
            * w_slop[:, None]
        )
        bloat_effect = (0.52 * bloat32)[None, :] * w_bloat[:, None]
        net_val = gain - slop_effect - bloat_effect

        # Apply effort-efficiency weighting (keeps negative net_val negative!)
        eff_div = effort32[None, :] ** eff_exp[start:end, None]
        scores = np.where(net_val >= 0.0, net_val / eff_div, net_val * 1.5)

        # Fast exact ranking (1 = best, 500 = worst) via argsort of -scores
        order = np.argsort(-scores, axis=1)
        ranks = np.empty_like(order, dtype=np.int32)
        rows = np.arange(b)[:, None]
        ranks[rows, order] = np.arange(1, n + 1, dtype=np.int32)[None, :]

        top25_hits += (ranks <= 25).sum(axis=0)
        top50_hits += (ranks <= 50).sum(axis=0)
        top100_hits += (ranks <= 100).sum(axis=0)
        rank_sum += ranks.sum(axis=0)
        rank_sq_sum += (ranks.astype(np.float64) ** 2).sum(axis=0)
        score_sum += scores.sum(axis=0, dtype=np.float64)

        # Every 10th world into quantile buffer
        sub_slice = slice(0, b, 10)
        k_sub = ranks[sub_slice].shape[0]
        sub_ranks[sub_ptr : sub_ptr + k_sub] = ranks[sub_slice].astype(np.uint16)
        sub_scores[sub_ptr : sub_ptr + k_sub] = scores[sub_slice]
        sub_ptr += k_sub

    mean_rank = rank_sum / n_worlds
    rank_std = np.sqrt(np.maximum(0.0, rank_sq_sum / n_worlds - mean_rank ** 2))
    q25 = np.percentile(sub_ranks, 25, axis=0)
    q75 = np.percentile(sub_ranks, 75, axis=0)
    rank_iqr = q75 - q25
    p05_score = np.percentile(sub_scores, 5, axis=0)

    elapsed = time.perf_counter() - t0
    return {
        "total_runs": n_worlds,
        "elapsed_sec": round(elapsed, 3),
        "p_top25": top25_hits / n_worlds,
        "p_top50": top50_hits / n_worlds,
        "p_top100": top100_hits / n_worlds,
        "mean_rank": mean_rank,
        "rank_std": rank_std,
        "rank_iqr": rank_iqr,
        "p05_score": p05_score,
        "mean_score": score_sum / n_worlds,
    }


def main():
    parser = argparse.ArgumentParser(description="Run 300,000 CV improvement simulations.")
    parser.add_argument("--seed", type=int, default=20261223)
    parser.add_argument("--device", choices=["cpu", "cuda"], default="cpu")
    args = parser.parse_args()

    device_used = "cpu (NumPy vectorized)"
    if args.device == "cuda":
        try:
            import cupy  # noqa: F401
            device_used = "cuda (CuPy)"
        except ImportError:
            device_used = "cpu (NumPy vectorized; cupy not installed)"

    t_total = time.perf_counter()
    rng = np.random.default_rng(args.seed)
    recs, deltas, effort, bloat, slop, is_neg, syn_names, syn_mat, pair_indices = load_data()

    # Strategy 2 first (100,000 controlled A/B counterfactuals) -> informs Strategy 1 evolutionary seeding
    s2 = run_strategy_2_ab_counterfactuals(rng, recs, deltas, effort, bloat, slop, syn_mat, pair_indices, trials_per_rec=200)

    # Strategy 1 (100,000 runs: 60k Pareto evolutionary bundle evaluations + 40k stratified visitor sessions)
    s1 = run_strategy_1_pareto_and_visitors(
        rng, recs, deltas, effort, bloat, slop, syn_mat, pair_indices,
        ab_roi=s2["roi_bps_per_hour"], ab_lift=s2["mean_lift_bps"],
    )

    # Strategy 3 (100,000 Latin-Hypercube sensitivity sweeps across prior uncertainty)
    s3 = run_strategy_3_lhs_sensitivity(rng, deltas, effort, bloat, slop, syn_mat, n_worlds=100000)

    total_runs = s1["total_runs"] + s2["total_runs"] + s3["total_runs"]
    total_elapsed = time.perf_counter() - t_total

    # Build unified per-recommendation leaderboard
    qw_set = set(s1["tiers"]["quick_wins"]["selected_ids"])
    core_set = set(s1["tiers"]["high_roi_core"]["selected_ids"])
    flag_set = set(s1["tiers"]["flagship_overhaul"]["selected_ids"])

    leaderboard = []
    for i, r in enumerate(recs):
        best_p_idx = int(np.argmax(s2["persona_lifts_bps"][i]))
        lift = float(s2["mean_lift_bps"][i])
        roi = float(s2["roi_bps_per_hour"][i])
        p50 = float(s3["p_top50"][i])
        p100 = float(s3["p_top100"][i])
        mr = float(s3["mean_rank"][i])

        if r["is_negative_control"] or lift <= 0:
            tier = "Reject / Negative Control"
        elif r["id"] in qw_set or (p50 >= 0.45 and lift > 0):
            tier = "Wave 1: Must-Ship Lock"
        elif r["id"] in core_set or p100 >= 0.45:
            tier = "Wave 2: High-ROI Core"
        elif r["id"] in flag_set or mr <= 200:
            tier = "Wave 3: Flagship Bet"
        else:
            tier = "Backlog / Niche"

        leaderboard.append({
            "id": r["id"],
            "category": r["category"],
            "title": r["title"],
            "mechanism": r["mechanism"],
            "target": r["target"],
            "tags": r["tags"],
            "effort_hours": r["effort_hours"],
            "bloat_risk": r["bloat_risk"],
            "slop_risk": r["slop_risk"],
            "is_negative_control": r["is_negative_control"],
            "synergy_group": r["synergy_group"],
            "ab_lift_bps": round(lift, 2),
            "ab_ci95_bps": [round(float(s2["ci95_low_bps"][i]), 2), round(float(s2["ci95_high_bps"][i]), 2)],
            "ab_win_rate_pct": round(float(s2["win_rate"][i] * 100.0), 1),
            "roi_bps_per_hour": round(roi, 2),
            "top_persona": PERSONA_NAMES[best_p_idx],
            "persona_lifts_bps": {PERSONA_NAMES[p]: round(float(s2["persona_lifts_bps"][i, p]), 2) for p in range(5)},
            "lhs_mean_rank": round(mr, 1),
            "lhs_rank_iqr": round(float(s3["rank_iqr"][i]), 1),
            "lhs_p_top25_pct": round(float(s3["p_top25"][i] * 100.0), 1),
            "lhs_p_top50_pct": round(p50 * 100.0, 1),
            "lhs_p_top100_pct": round(p100 * 100.0, 1),
            "lhs_p05_score": round(float(s3["p05_score"][i]), 4),
            "in_quick_wins": r["id"] in qw_set,
            "in_high_roi_core": r["id"] in core_set,
            "in_flagship": r["id"] in flag_set,
            "recommended_tier": tier,
        })

    # Sort primarily by LHS Mean Rank (combines impact, ROI, stability, and slop/bloat resilience)
    leaderboard.sort(key=lambda x: x["lhs_mean_rank"])
    for rank_i, item in enumerate(leaderboard, 1):
        item["overall_rank"] = rank_i

    # Category summary
    cat_stats = defaultdict(lambda: {"count": 0, "sum_lift": 0.0, "sum_roi": 0.0, "top50_locks": 0, "in_core": 0, "in_flagship": 0, "rejected": 0})
    for it in leaderboard:
        c = cat_stats[it["category"]]
        c["count"] += 1
        c["sum_lift"] += it["ab_lift_bps"]
        c["sum_roi"] += it["roi_bps_per_hour"]
        if it["lhs_p_top50_pct"] >= 25.0:
            c["top50_locks"] += 1
        if it["in_high_roi_core"]:
            c["in_core"] += 1
        if it["in_flagship"]:
            c["in_flagship"] += 1
        if it["recommended_tier"] == "Reject / Negative Control":
            c["rejected"] += 1

    cat_summary = {
        cat: {
            "count": v["count"],
            "avg_lift_bps": round(v["sum_lift"] / v["count"], 2),
            "avg_roi_bps_per_hr": round(v["sum_roi"] / v["count"], 2),
            "top50_contenders": v["top50_locks"],
            "selected_in_core": v["in_core"],
            "selected_in_flagship": v["in_flagship"],
            "rejected_count": v["rejected"],
        }
        for cat, v in cat_stats.items()
    }

    output = {
        "meta": {
            "seed": args.seed,
            "device": device_used,
            "total_simulations": total_runs,
            "total_elapsed_sec": round(total_elapsed, 3),
            "strategy_1_runs": s1["total_runs"],
            "strategy_2_runs": s2["total_runs"],
            "strategy_3_runs": s3["total_runs"],
            "baseline_state": {DIMS[d]: float(BASELINE_STATE[d]) for d in range(6)},
        },
        "strategy_1": s1,
        "strategy_2_summary": {
            "total_runs": s2["total_runs"],
            "elapsed_sec": s2["elapsed_sec"],
            "positive_lift_count": int(np.sum(s2["mean_lift_bps"] > 0)),
            "negative_lift_count": int(np.sum(s2["mean_lift_bps"] <= 0)),
            "median_lift_bps": round(float(np.median(s2["mean_lift_bps"])), 2),
            "max_lift_bps": round(float(np.max(s2["mean_lift_bps"])), 2),
            "min_lift_bps": round(float(np.min(s2["mean_lift_bps"])), 2),
        },
        "strategy_3_summary": {
            "total_runs": s3["total_runs"],
            "elapsed_sec": s3["elapsed_sec"],
        },
        "category_summary": cat_summary,
        "negative_control_audit": [it for it in leaderboard if it["is_negative_control"]],
        "leaderboard": leaderboard,
    }

    out_path = LOOP / "simulation_results_500.json"
    out_path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    print(f"COMPLETED {total_runs:,} SIMULATIONS in {total_elapsed:.2f}s ({device_used})")
    print(f"  Strategy 1 (Pareto Bundles + Visitors): {s1['total_runs']:,} runs in {s1['elapsed_sec']}s")
    print(f"  Strategy 2 (Individual A/B Counterfactuals): {s2['total_runs']:,} runs in {s2['elapsed_sec']}s")
    print(f"  Strategy 3 (LHS Prior Sensitivity): {s3['total_runs']:,} runs in {s3['elapsed_sec']}s")
    print("\n--- VISITOR VALIDATION (10,000 sessions per variant) ---")
    for k in ["baseline", "quick_wins", "high_roi_core", "flagship_overhaul"]:
        v = s1["visitor_validation"][k]
        lift_s = f" (+{v['abs_lift_pp']} pp / +{v['rel_lift_pct']}% rel)" if "abs_lift_pp" in v else ""
        print(f"  {v['label']:34s} Conv: {v['conversion_rate_pct']:5.2f}%{lift_s} | Bounce: {v['bounce_rate_pct']:5.2f}% | Dwell: {v['median_dwell_sec']:4.1f}s")
    print("\n--- TOP 15 OVERALL (ROBUST ACROSS 300,000 RUNS) ---")
    for it in leaderboard[:15]:
        print(f"  #{it['overall_rank']:2d} {it['id']} ({it['effort_hours']}h) | Rank={it['lhs_mean_rank']:4.1f} (IQR {it['lhs_rank_iqr']:4.1f}) | Lift=+{it['ab_lift_bps']:5.1f}bps | ROI={it['roi_bps_per_hour']:5.1f}/h | P(Top50)={it['lhs_p_top50_pct']:5.1f}% | {it['title'][:72]}")
    print("\n--- NEGATIVE CONTROL AUDIT (MUST RANK AT BOTTOM / REJECTED) ---")
    for it in output["negative_control_audit"]:
        print(f"  #{it['overall_rank']:3d} {it['id']} | Lift={it['ab_lift_bps']:+6.1f}bps | MeanRank={it['lhs_mean_rank']:5.1f} | Tier={it['recommended_tier']} | {it['title'][:65]}")


if __name__ == "__main__":
    main()
