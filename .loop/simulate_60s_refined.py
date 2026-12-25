#!/usr/bin/env python3
"""60-second time-budgeted vectorized simulation (calibrated on verified repo facts).

Adds 4 real-world constraints missed in the 2M draft:
  1. Interview Defensibility (can Allen explain every line cold?)
  2. Original-Code Purity (excludes upstream forks like open-jarvis/OpenJarvis)
  3. NDA / Public-Data Exposure Penalty (live COGS JSON, smokehouse references)
  4. Asset Weight / Repo Cleanliness (3.2 GB untracked images, tracked secrets)

Runs as many full Monte Carlo iterations as fit cleanly inside a 60.0s wall-clock budget
using NumPy vectorized float32 chunks (GPU CUDA libs not installed on GTX 1650).
"""
import json
import os
import time
from pathlib import Path
import numpy as np

SEED = 20261225
BUDGET_SEC = 60.0
CHUNK_SIZE = 250_000
OUT_PATH = Path(__file__).resolve().parent / "simulation_60s_refined.json"


def main():
    rng = np.random.default_rng(SEED)

    # Verified real projects from local disk inspection (2026-12-25)
    # Columns: [senior_sig, proof_depth, defensibility, code_purity, uniqueness, safety_score, effort_hrs]
    projects = [
        ("jessie-colors (pipeline/ + tests/ ONLY, ~150 KB)",         0.90, 0.92, 0.92, 0.98, 0.96, 0.96, 3.0),
        ("openjarvis (EXTRACT generic harness ONLY — no upstream!)",  0.94, 0.90, 0.88, 0.92, 0.90, 0.90, 8.0),
        ("yellow-rose-bbq (NEW synthetic PAL benchmark repo)",        0.95, 0.94, 0.96, 0.98, 0.94, 0.97, 6.0),
        ("job_search_app (CareerScout CXS normalizer ONLY)",          0.86, 0.84, 0.90, 0.95, 0.84, 0.88, 4.0),
        ("upside-timeseries (already public R pipeline, polish)",     0.78, 0.80, 0.88, 0.96, 0.72, 0.82, 1.5),
        ("data-viz (AI-scaffolded Dec 14 — REVIEW FIRST!)",           0.84, 0.82, 0.35, 0.92, 0.84, 0.94, 2.5),
        ("lm2tv (clean MPV TUI controller)",                          0.60, 0.66, 0.82, 0.96, 0.66, 0.96, 1.5),
        ("tips-game (Android Kotlin, strip 22 APKs)",                 0.58, 0.64, 0.80, 0.92, 0.74, 0.92, 2.5),
        ("agent-comms (strip .env, audit first)",                     0.76, 0.72, 0.78, 0.90, 0.76, 0.80, 3.0),
        ("weed-site-search (strip .env/.db, cannabis optics)",        0.78, 0.80, 0.86, 0.95, 0.82, 0.58, 4.0),
        ("clover_api_module (Polars SDK, strip .env)",                0.70, 0.68, 0.82, 0.96, 0.64, 0.78, 2.0),
        ("openjarvis RAW (upstream 2.2 GB + smokehouse + dirty!)",    0.90, 0.85, 0.75, 0.18, 0.70, 0.25, 1.0),
        ("yellow-rose-bbq RAW (PUBLIC w/ live COGS JSON!)",           0.92, 0.90, 0.95, 0.96, 0.88, 0.08, 0.0),
        ("business_automation_system (secrets in git history!)",      0.80, 0.76, 0.70, 0.90, 0.78, 0.05, 12.0),
    ]
    names = [p[0] for p in projects]
    attrs = np.array([[p[1], p[2], p[3], p[4], p[5], p[6]] for p in projects], dtype=np.float32)
    efforts = np.maximum(np.array([p[7] for p in projects], dtype=np.float32), 0.5)
    n_p = len(projects)

    # Hosting alternatives for yellow-rose-bbq (sausage.allen.tools)
    # Columns: [data_privacy, free_cost, staff_ux, maintenance_ease, custom_domain]
    hosts = [
        ("Cloudflare Pages + Access Zero Trust (private GH repo)",    0.98, 0.96, 0.90, 0.88, 1.00),
        ("GitHub Pages (keep PUBLIC — current state!)",               0.05, 1.00, 0.95, 0.92, 1.00),
        ("Cloudflare Pages (private GH repo, secret URL/no Access)",  0.58, 1.00, 0.92, 0.94, 1.00),
        ("Self-hosted Debian/Tunnel + Access (private repo)",         0.97, 0.92, 0.82, 0.62, 1.00),
        ("GitHub Enterprise Cloud (true private GH Pages, $$$)",      0.95, 0.10, 0.88, 0.90, 1.00),
    ]
    h_names = [h[0] for h in hosts]
    h_attrs = np.array([[h[1], h[2], h[3], h[4], h[5]] for h in hosts], dtype=np.float32)
    n_h = len(hosts)

    score_sum = np.zeros(n_p, dtype=np.float64)
    roi_sum = np.zeros(n_p, dtype=np.float64)
    rank_sum = np.zeros(n_p, dtype=np.float64)
    top3_sum = np.zeros(n_p, dtype=np.float64)
    h_score_sum = np.zeros(n_h, dtype=np.float64)
    h_win_sum = np.zeros(n_h, dtype=np.float64)

    total_runs = 0
    chunks = 0
    t0 = time.perf_counter()

    while (time.perf_counter() - t0) < BUDGET_SEC:
        m = CHUNK_SIZE
        # Randomize hiring-panel priorities per trial
        w_sig = rng.uniform(0.18, 0.30, m).astype(np.float32)
        w_prf = rng.uniform(0.16, 0.28, m).astype(np.float32)
        w_def = rng.uniform(0.18, 0.32, m).astype(np.float32)  # interview defensibility!
        w_pur = rng.uniform(0.10, 0.22, m).astype(np.float32)  # original code purity!
        w_uni = rng.uniform(0.08, 0.18, m).astype(np.float32)
        ws = w_sig + w_prf + w_def + w_pur + w_uni
        w_sig /= ws; w_prf /= ws; w_def /= ws; w_pur /= ws; w_uni /= ws

        noise = rng.normal(0.0, 0.04, (n_p, m)).astype(np.float32)
        # Hard safety multiplier: public leaks/secrets/NDA slash score severely
        safe = attrs[:, 5:6]
        safety_mult = np.where(safe < 0.30, 0.25, np.where(safe < 0.65, 0.72, 1.0)).astype(np.float32)
        # Upstream-fork penalty
        purity_mult = np.where(attrs[:, 3:4] < 0.40, 0.55, 1.0).astype(np.float32)

        raw = (
            attrs[:, 0:1] * w_sig
            + attrs[:, 1:2] * w_prf
            + attrs[:, 2:3] * w_def
            + attrs[:, 3:4] * w_pur
            + attrs[:, 4:5] * w_uni
            + noise
        ) * safety_mult * purity_mult

        roi = raw / np.sqrt(efforts[:, None])
        score_sum += raw.sum(axis=1)
        roi_sum += roi.sum(axis=1)

        # Top-3 by impact (safe & defensible)
        order = np.argsort(-raw, axis=0)
        ranks = np.empty_like(order)
        ranks[order, np.arange(m)] = np.arange(n_p)[:, None]
        rank_sum += ranks.sum(axis=1) + m
        top3_sum += (ranks < 3).sum(axis=1)

        # Hosting alternatives sub-simulation (coupled each chunk)
        hw = rng.dirichlet(np.array([4.0, 2.5, 1.8, 1.5, 1.2], dtype=np.float32), size=m).T  # (5, m)
        h_noise = rng.normal(0.0, 0.025, (n_h, m)).astype(np.float32)
        h_raw = (h_attrs @ hw) + h_noise
        # Extra privacy breach penalty if public live COGS exposed
        h_raw[1] -= 0.25
        h_score_sum += h_raw.sum(axis=1)
        h_win = np.argmax(h_raw, axis=0)
        for j in range(n_h):
            h_win_sum[j] += np.sum(h_win == j)

        total_runs += m
        chunks += 1

    elapsed = time.perf_counter() - t0
    proj_out = []
    for i in range(n_p):
        proj_out.append({
            "project": names[i],
            "effort_hrs": float(projects[i][7]),
            "impact_score": round(float(score_sum[i] / total_runs * 100.0), 2),
            "roi_score": round(float(roi_sum[i] / total_runs * 100.0), 2),
            "mean_rank": round(float(rank_sum[i] / total_runs), 2),
            "top3_win_pct": round(float(top3_sum[i] / total_runs * 100.0), 2),
        })
    proj_out.sort(key=lambda x: -x["impact_score"])

    host_out = []
    for j in range(n_h):
        host_out.append({
            "option": h_names[j],
            "score": round(float(h_score_sum[j] / total_runs * 100.0), 2),
            "win_pct": round(float(h_win_sum[j] / total_runs * 100.0), 2),
        })
    host_out.sort(key=lambda x: -x["score"])

    payload = {
        "seed": SEED,
        "budget_sec": BUDGET_SEC,
        "actual_runtime_sec": round(elapsed, 2),
        "total_project_trials": int(total_runs),
        "total_hosting_trials": int(total_runs),
        "total_combined_evaluations": int(total_runs * (n_p + n_h)),
        "hardware": f"CPU NumPy 2.5.2 ({os.cpu_count()} cores) — GPU GTX 1650 idle (no CUDA Python lib installed)",
        "projects_ranked_by_impact": proj_out,
        "hosting_ranked": host_out,
    }
    OUT_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print(f"Finished {total_runs:,} Monte Carlo iterations ({total_runs * (n_p + n_h):,} total evaluations) in {elapsed:.2f}s across {chunks} chunks")
    print("\n--- REFINED PROJECT RANKINGS (Impact + Defensibility + Purity + Safety) ---")
    for r in proj_out:
        print(f"  Imp={r['impact_score']:5.1f}  ROI={r['roi_score']:5.1f}  Top3={r['top3_win_pct']:5.1f}%  {r['effort_hrs']:4.1f}h  {r['project']}")

    print("\n--- HOSTING ALTERNATIVES FOR yellow-rose-bbq (sausage.allen.tools) ---")
    for h in host_out:
        print(f"  Score={h['score']:5.1f}  Win={h['win_pct']:5.1f}%  {h['option']}")
    print(f"\nSaved: {OUT_PATH}")


if __name__ == "__main__":
    main()
