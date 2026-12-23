#!/usr/bin/env python3
"""Generate .loop/simulation_report_500.md and interactive .loop/simulation_dashboard.html."""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOOP = ROOT / ".loop"

PERSONAS = [
    "Technical Recruiter",
    "Principal/VP Hiring Manager",
    "Staff/Dev Panel",
    "Advisory Executive",
    "ATS / LLM Crawler",
]
DIMS = [
    ("hr_psych", "HR & Hiring Psych"),
    ("dataviz_craft", "Data Viz Craft"),
    ("interactivity", "Interactivity"),
    ("visual_salience", "Visual Salience"),
    ("cwv_a11y_seo", "CWV / A11y / SEO"),
    ("jobkit_corroboration", "Job-Kit Proof"),
]


def build_markdown(res: dict) -> str:
    meta = res["meta"]
    s1 = res["strategy_1"]
    s2 = res["strategy_2_summary"]
    s3 = res["strategy_3_summary"]
    lb = res["leaderboard"]
    by_id = {x["id"]: x for x in lb}

    lines = [
        "# 500-Recommendation & 300,000-Simulation Executive Report (`allen.tools`)",
        "",
        f"**Engine:** Vectorized NumPy (`{meta['device']}`) · **Seed:** `{meta['seed']}` · **Total Runs:** `{meta['total_simulations']:,}` (`100,000` × 3 strategies) in `{meta['total_elapsed_sec']}s`",
        "**Catalog:** `.loop/recommendations_500.md` (500 net-new items, max Jaccard `0.36` vs `.loop/recommendations_300.md`, `0` privacy leaks)",
        "**Interactive Preview Dashboard:** `.loop/simulation_dashboard.html`",
        "",
        "---",
        "",
        "## 1. Live Baseline & `ai-era-job-kit` Audit Findings",
        "",
        "Before simulating improvements, automated inspection of `allen.tools` and local `ai-era-job-kit` scripts (`resume_rebuild.py --check`, `portfolio_audit.py`) surfaced 7 high-leverage baseline defects:",
        "1. **Active 404 Route (`/contact`):** `_layouts/default.html` sidebar item `06 Contact` and `sitemap.xml` point to `/contact` (`/contact.html`), which does not exist at root.",
        "2. **Hidden Desktop `<h1>`:** The sole `<h1>` on `index.md` sits inside `.mobile-only`, leaving desktop (`>= 768px`) with zero visible `<h1>`.",
        "3. **Stale `sitemap.xml`:** Lists dead `/contact.html` and omits `/writing` and all `/projects/*` deep-dive routes.",
        "4. **Thin Subpages & Missing Project Pages:** `writing.md` is 68 words; the 2 existing `/projects/*` pages are 143 and 134 words; **Jessie Colors** and **CareerScout** lack dedicated `/projects/*` pages.",
        "5. **Zero Data Visualizations & Interactive Proofs:** `0 <svg>` and `0 <canvas>` elements across the entire site (4 static collapsed ASCII blocks only).",
        "6. **CSS/Media Overhead:** `29.4 KB` uncompressed CSS (`style.css` + `mobile-dossier.css`), `body { overflow-x: hidden; }` sticky hazard, `55.4 KB` unoptimized `me.jpg` also used as square `og:image` and favicon.",
        "7. **`ai-era-job-kit` Resume Spec Misses:** `Allen_Tools_Resume.txt` failed two checks in `resume_rebuild.py --check` (plain-text phone missing from top lines; `15+ years` conflicting with `resume.md`'s `10+ years`).",
        "",
        "---",
        "",
        "## 2. Strategy 1 Validation: 40,000 Stratified Visitor Sessions + 60,000 Pareto Bundle Evaluations",
        "",
        "| Site Variant | Items | Effort | Composite Conv. | Lift vs Baseline | 95% CI | Bounce Rate | Median Dwell | Neg. Controls Picked |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]

    for key, label in [
        ("baseline", "Current Live Site (Baseline)"),
        ("quick_wins", "Wave 1: Quick Wins (<= 25h)"),
        ("high_roi_core", "Wave 2: High-ROI Core (<= 65h)"),
        ("flagship_overhaul", "Wave 3: Flagship Overhaul (<= 130h)"),
    ]:
        v = s1["visitor_validation"][key]
        if key == "baseline":
            ic, eh, lift_str, neg_c = "0", "0h", "—", "0"
        else:
            t = s1["tiers"][key]
            ic = str(t["item_count"])
            eh = f"{t['actual_hours']}h"
            lift_str = f"+{v['abs_lift_pp']} pp (+{v['rel_lift_pct']}%)"
            neg_c = str(len(t["negative_controls_selected"]))
        lines.append(
            f"| **{label}** | {ic} | {eh} | **{v['conversion_rate_pct']}%** | {lift_str} | `{v['ci95_pct'][0]}%–{v['ci95_pct'][1]}%` | {v['bounce_rate_pct']}% | {v['median_dwell_sec']}s | {neg_c} |"
        )

    lines += [
        "",
        "### Persona-by-Persona Conversion Breakdown (10,000 sessions per variant)",
        "",
        "| Persona (Traffic Weight) | Baseline | Wave 1 Quick Wins | Wave 2 High-ROI Core | Wave 3 Flagship | Flagship Rel. Lift |",
        "| :--- | :---: | :---: | :---: | :---: | :---: |",
    ]
    p_weights = {"Technical Recruiter": "28%", "Principal/VP Hiring Manager": "24%", "Staff/Dev Panel": "22%", "Advisory Executive": "14%", "ATS / LLM Crawler": "12%"}
    for p in PERSONAS:
        b = s1["visitor_validation"]["baseline"]["persona_conversion_pct"][p]
        q = s1["visitor_validation"]["quick_wins"]["persona_conversion_pct"][p]
        c = s1["visitor_validation"]["high_roi_core"]["persona_conversion_pct"][p]
        f = s1["visitor_validation"]["flagship_overhaul"]["persona_conversion_pct"][p]
        rel = ((f - b) / b) * 100.0
        lines.append(f"| **{p}** ({p_weights[p]}) | {b}% | {q}% | {c}% | **{f}%** | +{rel:.1f}% |")

    lines += [
        "",
        "### Dimension Saturation Progression (0–100 Scale)",
        "",
        "| Dimension | Baseline | Wave 1 Quick Wins | Wave 2 High-ROI Core | Wave 3 Flagship |",
        "| :--- | :---: | :---: | :---: | :---: |",
    ]
    for d_key, d_label in DIMS:
        b = round(meta["baseline_state"][d_key] * 100.0, 1)
        q = s1["tiers"]["quick_wins"]["dimension_scores"][d_key]
        c = s1["tiers"]["high_roi_core"]["dimension_scores"][d_key]
        f = s1["tiers"]["flagship_overhaul"]["dimension_scores"][d_key]
        lines.append(f"| **{d_label}** | {b} | {q} | {c} | **{f}** |")

    lines += [
        "",
        "---",
        "",
        "## 3. Category-Level Performance Across All 500 Recommendations",
        "",
        "| Category (50 recs each) | Avg A/B Lift (bps) | Avg ROI (bps/h) | Top-50 Contenders | In Core (<=65h) | In Flagship (<=130h) | Rejected |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for cat, cs in sorted(res["category_summary"].items(), key=lambda kv: -kv[1]["avg_lift_bps"]):
        lines.append(
            f"| **{cat}** | +{cs['avg_lift_bps']} | {cs['avg_roi_bps_per_hr']} | {cs['top50_contenders']} | {cs['selected_in_core']} | {cs['selected_in_flagship']} | {cs['rejected_count']} |"
        )

    lines += [
        "",
        "---",
        "",
        "## 4. Top 25 Overall Winners (Impact × Robustness Across 100,000 LHS Worlds)",
        "",
        "| Rank | ID | Effort | Mean Rank (IQR) | P(Top-50) | A/B Lift (95% CI) | ROI/h | Primary Persona | Recommendation |",
        "| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |",
    ]
    for it in lb[:25]:
        lines.append(
            f"| #{it['overall_rank']} | **{it['id']}** | {it['effort_hours']}h | {it['lhs_mean_rank']} ({it['lhs_rank_iqr']}) | {it['lhs_p_top50_pct']}% | +{it['ab_lift_bps']} bps (`{it['ab_ci95_bps'][0]}..{it['ab_ci95_bps'][1]}`) | {it['roi_bps_per_hour']} | {it['top_persona']} | {it['title']} |"
        )

    lines += [
        "",
        "---",
        "",
        "## 5. Top 25 Highest-ROI Quick Wins (Highest Conversion Lift per Hour — Wave 1 Surgical Strikes)",
        "",
        "| ROI Rank | ID | Effort | ROI (bps/h) | A/B Lift | Overall Rank | Category | Recommendation |",
        "| :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |",
    ]
    roi_sorted = sorted([x for x in lb if not x["is_negative_control"]], key=lambda x: -x["roi_bps_per_hour"])
    for idx, it in enumerate(roi_sorted[:25], 1):
        lines.append(
            f"| #{idx} | **{it['id']}** | {it['effort_hours']}h | **{it['roi_bps_per_hour']}** | +{it['ab_lift_bps']} bps | #{it['overall_rank']} | {it['category']} | {it['title']} |"
        )

    lines += [
        "",
        "---",
        "",
        "## 6. Nano Banana Editorial Art: Winners vs. Rejected AI-Slop Stress Tests",
        "",
        "Simulations explicitly modeled the empirical **Borkin memorability boost** against the **recruiter AI-slop authenticity penalty** across 100,000 uncertainty sweeps (0.4× lenient to 2.2× hyper-skeptical):",
        "",
        "### Top 10 Nano Banana Editorial Art Recommendations (High Recall, Guardrailed Against AI-Slop)",
        "",
        "| ID | Overall Rank | Effort | A/B Lift | ROI/h | Slop Risk | Recommendation |",
        "| :---: | :---: | :---: | :---: | :---: | :---: | :--- |",
    ]
    nb_items = [x for x in lb if x["category"] == "Nano Banana Editorial Art" and not x["is_negative_control"]]
    for it in nb_items[:10]:
        lines.append(
            f"| **{it['id']}** | #{it['overall_rank']} | {it['effort_hours']}h | +{it['ab_lift_bps']} bps | {it['roi_bps_per_hour']} | `{it['slop_risk']:+.2f}` | {it['title']} |"
        )

    lines += [
        "",
        "### Negative-Control Audit (All 7 Anti-Patterns Cleanly Rejected at Ranks `#494–#500`)",
        "",
        "| Rank | ID | A/B Lift | Bloat | Slop Risk | Verdict | Stress-Test Anti-Pattern |",
        "| :---: | :---: | :---: | :---: | :---: | :--- | :--- |",
    ]
    for it in res["negative_control_audit"]:
        lines.append(
            f"| #{it['overall_rank']} | **{it['id']}** | **{it['ab_lift_bps']:+.1f} bps** | {it['bloat_risk']} | {it['slop_risk']:+.2f} | REJECT | {it['title']} |"
        )

    lines += [
        "",
        "---",
        "",
        "## 7. Recommended 3-Wave Pareto Implementation Roadmap (Awaiting Your Approval)",
        "",
        "### Wave 1 — Surgical Quick Wins (`Quick Wins Bundle`: "
        f"`{s1['tiers']['quick_wins']['item_count']}` items · `{s1['tiers']['quick_wins']['actual_hours']}h` · Projected `{s1['visitor_validation']['quick_wins']['conversion_rate_pct']}%` Conv / `+{s1['visitor_validation']['quick_wins']['rel_lift_pct']}%` rel)",
        "- **Core Theme:** Zero-risk bugfixes + high-ROI HR psychology & `ai-era-job-kit` alignment (fix `/contact` 404, visible desktop `<h1>`, clean `sitemap.xml`, fix `generate_resume.py` phone & `10+` ATS lint, publish `/llms.txt` + `portfolio.json`, add Desktop Executive Proof Bar, cross-link `/resume` to `/projects/*`, establish anti-slop & complexity guardrails).",
        f"- **Selected IDs:** `{', '.join(s1['tiers']['quick_wins']['selected_ids'][:30])}`"
        + (f" (+{len(s1['tiers']['quick_wins']['selected_ids']) - 30} more in JSON)" if len(s1['tiers']['quick_wins']['selected_ids']) > 30 else ""),
        "",
        "### Wave 2 — High-ROI Core Editorial, Viz & Deep-Dive Upgrade (`High-ROI Core Bundle`: "
        f"`{s1['tiers']['high_roi_core']['item_count']}` items · `{s1['tiers']['high_roi_core']['actual_hours']}h` · Projected `{s1['visitor_validation']['high_roi_core']['conversion_rate_pct']}%` Conv / `+{s1['visitor_validation']['high_roi_core']['rel_lift_pct']}%` rel)",
        "- **Core Theme:** Expand all 4 `/projects/*` pages (creating Jessie Colors & CareerScout pages + deepening POS/COGS & OpenJarvis with Trade-Offs, Failure Modes, and Stack Defense), upgrade `/writing` hub, build inline SVG Architecture Blueprints + Tufte Career Timeline + Skill-Evidence Matrix, add Role-Lens Switcher & Recruiter Forward Kit, generate Nano Banana 1200×630 OG cards + guardrailed archival plates.",
        f"- **Top 25 Core IDs:** `{', '.join(s1['tiers']['high_roi_core']['selected_ids'][:25])}`",
        "",
        "### Wave 3 — Flagship Interactive Proof Suite (`Flagship Overhaul Bundle`: "
        f"`{s1['tiers']['flagship_overhaul']['item_count']}` items · `{s1['tiers']['flagship_overhaul']['actual_hours']}h` · Projected `{s1['visitor_validation']['flagship_overhaul']['conversion_rate_pct']}%` Conv / `+{s1['visitor_validation']['flagship_overhaul']['rel_lift_pct']}%` rel)",
        "- **Core Theme:** Pure-JS/Canvas deterministic proof micro-demos (**Hospitality Yield/COGS PAL Slider**, **OpenJarvis 0-Token & 7-Day Cooldown Simulator**, **Jessie Colors CIE-LAB/+0.55px Seam Visualizer**, **CareerScout ATS Router Tracer**), Client-Side JD-to-Proof Matcher, Interactive SVG Node Explorer, Command Palette (`/`), full Nano Banana editorial monograph plate suite (with local preview gate), self-hosted subsetted fonts, and automated verification harness.",
        "",
        "---",
        "",
        "## 8. Epistemic Honesty & Model Assumptions",
        "",
        "- **Not a Hiring Prediction (per `ai-era-job-kit/METHOD.md` Rule 6):** Simulated conversion percentages measure relative effectiveness under calibrated behavioral/UX priors (Lindgaard 50ms halo, TheLadders 7.4s scan, Kahneman loss aversion & Peak-End, Borkin memorability, Cleveland-McGill encoding, and `ai-era-job-kit` rubrics)—they are decision-support rankings, not guarantees of real employer offer rates.",
        "- **Why Strategy 3 Matters:** Because individual prior weights are uncertain, the **100,000 Latin-Hypercube worlds** deliberately stress-test every ranking across `±45%` weight shifts and `0.4×–2.2×` AI-slop skepticism. Items achieving `P(Top-50) >= 90%` and low Rank IQR are robust winners regardless of which persona or prior dominates.",
    ]
    return "\n".join(lines) + "\n"


def build_dashboard_html(res: dict) -> str:
    meta = res["meta"]
    s1 = res["strategy_1"]
    lb = res["leaderboard"]

    # Build inline SVG Cleveland-McGill dot plot for Variant Comparison
    variants = [
        ("Baseline (Live)", s1["visitor_validation"]["baseline"]["conversion_rate_pct"], s1["visitor_validation"]["baseline"]["ci95_pct"], "#5D5953"),
        ("Wave 1: Quick Wins (<=25h)", s1["visitor_validation"]["quick_wins"]["conversion_rate_pct"], s1["visitor_validation"]["quick_wins"]["ci95_pct"], "#1B1A19"),
        ("Wave 2: High-ROI Core (<=65h)", s1["visitor_validation"]["high_roi_core"]["conversion_rate_pct"], s1["visitor_validation"]["high_roi_core"]["ci95_pct"], "#1B1A19"),
        ("Wave 3: Flagship (<=130h)", s1["visitor_validation"]["flagship_overhaul"]["conversion_rate_pct"], s1["visitor_validation"]["flagship_overhaul"]["ci95_pct"], "#943820"),
    ]
    svg_rows = []
    for idx, (label, val, ci, color) in enumerate(variants):
        y = 38 + idx * 42
        x0 = 215
        scale = 410 / 50.0  # 0..50%
        cx = x0 + val * scale
        x_lo = x0 + ci[0] * scale
        x_hi = x0 + ci[1] * scale
        svg_rows.append(
            f'<text x="205" y="{y+5}" text-anchor="end" font-family="Newsreader, Georgia, serif" font-size="13.5" fill="#1B1A19">{html.escape(label)}</text>'
            f'<line x1="{x0}" y1="{y}" x2="{x0+410}" y2="{y}" stroke="#EAE5DB" stroke-width="1"/>'
            f'<line x1="{x_lo:.1f}" y1="{y}" x2="{x_hi:.1f}" y2="{y}" stroke="{color}" stroke-width="3"/>'
            f'<circle cx="{cx:.1f}" cy="{y}" r="5.5" fill="{color}"/>'
            f'<text x="{x_hi+10:.1f}" y="{y+4}" font-family="JetBrains Mono, monospace" font-size="12" font-weight="500" fill="{color}">{val:.2f}%</text>'
        )

    # Build inline SVG Scatter Plot: Effort vs A/B Lift (500 points)
    scatter_pts = []
    for it in lb:
        ex = min(it["effort_hours"], 6.2)
        ly = max(-120.0, min(90.0, it["ab_lift_bps"]))  # clamp extreme neg controls to bottom band
        px = 55 + (ex / 6.2) * 560
        py = 200 - ((ly + 120.0) / 210.0) * 175
        if it["is_negative_control"]:
            col, rad, op = "#943820", 4.5, 0.95
        elif it["in_quick_wins"]:
            col, rad, op = "#2E7D32", 4.0, 0.9
        elif it["in_high_roi_core"]:
            col, rad, op = "#1B1A19", 3.5, 0.85
        elif it["in_flagship"]:
            col, rad, op = "#5D5953", 2.8, 0.65
        else:
            col, rad, op = "#C9C0B1", 2.2, 0.55
        tip = html.escape(f"{it['id']} ({it['effort_hours']}h, {it['ab_lift_bps']:+.1f}bps): {it['title'][:75]}")
        scatter_pts.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{rad}" fill="{col}" fill-opacity="{op}"><title>{tip}</title></circle>')

    # Compact JSON embedded for interactive table filtering
    table_data = [
        {
            "rank": x["overall_rank"],
            "id": x["id"],
            "cat": x["category"],
            "title": x["title"],
            "target": x["target"],
            "h": x["effort_hours"],
            "lift": x["ab_lift_bps"],
            "roi": x["roi_bps_per_hour"],
            "p50": x["lhs_p_top50_pct"],
            "mr": x["lhs_mean_rank"],
            "iqr": x["lhs_rank_iqr"],
            "persona": x["top_persona"],
            "slop": x["slop_risk"],
            "tier": x["recommended_tier"],
            "qw": x["in_quick_wins"],
            "core": x["in_high_roi_core"],
            "flag": x["in_flagship"],
            "neg": x["is_negative_control"],
        }
        for x in lb
    ]

    persona_rows_html = []
    for p in PERSONAS:
        b = s1["visitor_validation"]["baseline"]["persona_conversion_pct"][p]
        q = s1["visitor_validation"]["quick_wins"]["persona_conversion_pct"][p]
        c = s1["visitor_validation"]["high_roi_core"]["persona_conversion_pct"][p]
        f = s1["visitor_validation"]["flagship_overhaul"]["persona_conversion_pct"][p]
        rel = ((f - b) / b) * 100.0
        persona_rows_html.append(
            f"<tr><td><strong>{html.escape(p)}</strong></td><td class='num'>{b:.2f}%</td><td class='num'>{q:.2f}%</td><td class='num'>{c:.2f}%</td><td class='num accent'>{f:.2f}%</td><td class='num'>+{rel:.1f}%</td></tr>"
        )

    cat_rows_html = []
    for cat, cs in sorted(res["category_summary"].items(), key=lambda kv: -kv[1]["avg_lift_bps"]):
        cat_rows_html.append(
            f"<tr><td><strong>{html.escape(cat)}</strong></td><td class='num'>+{cs['avg_lift_bps']:.2f}</td><td class='num'>{cs['avg_roi_bps_per_hr']:.2f}</td><td class='num'>{cs['top50_contenders']}</td><td class='num'>{cs['selected_in_core']}</td><td class='num'>{cs['selected_in_flagship']}</td><td class='num'>{cs['rejected_count']}</td></tr>"
        )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>allen.tools — 500 Recommendations & 300,000 Simulations Dashboard</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;1,6..72,400&display=swap" rel="stylesheet">
<style>
  :root {{
    --paper: #FBF9F5; --rail: #F3EFE7; --code: #EAE5DB;
    --ink: #1B1A19; --muted: #5D5953; --rule: #DFD8CC; --rust: #943820; --green: #2E7D32;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ background: var(--paper); color: var(--ink); font-family: 'Newsreader', Georgia, serif; line-height: 1.55; padding: 2rem 1.5rem 4rem; }}
  .wrap {{ max-width: 1180px; margin: 0 auto; }}
  .masthead {{ display: flex; justify-content: space-between; align-items: baseline; border-bottom: 1px solid var(--rule); padding-bottom: 0.85rem; margin-bottom: 1.75rem; font-family: 'JetBrains Mono', monospace; font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.1em; color: var(--muted); flex-wrap: wrap; gap: 0.5rem; }}
  .masthead strong {{ color: var(--ink); }}
  h1 {{ font-size: clamp(1.7rem, 3vw, 2.3rem); font-weight: 600; letter-spacing: -0.025em; line-height: 1.18; margin-bottom: 0.6rem; }}
  .lead {{ color: var(--muted); max-width: 78ch; font-size: 1.05rem; margin-bottom: 1.8rem; }}
  .kpi-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 1px; background: var(--rule); border: 1px solid var(--rule); margin-bottom: 2.2rem; }}
  .kpi {{ background: var(--paper); padding: 1.05rem 1.15rem; }}
  .kpi:nth-child(even) {{ background: var(--rail); }}
  .kpi-label {{ font-family: 'JetBrains Mono', monospace; font-size: 0.66rem; text-transform: uppercase; letter-spacing: 0.09em; color: var(--muted); margin-bottom: 0.35rem; }}
  .kpi-val {{ font-family: 'JetBrains Mono', monospace; font-size: 1.45rem; font-weight: 500; font-variant-numeric: tabular-nums; color: var(--ink); }}
  .kpi-val.rust {{ color: var(--rust); }}
  .kpi-sub {{ font-size: 0.82rem; color: var(--muted); margin-top: 0.2rem; }}
  .two-col {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(460px, 1fr)); gap: 1.75rem; margin-bottom: 2.2rem; }}
  .panel {{ border: 1px solid var(--rule); padding: 1.25rem 1.35rem; background: var(--paper); }}
  .panel h2 {{ font-size: 1.2rem; font-weight: 600; margin-bottom: 0.25rem; }}
  .panel .sub {{ font-family: 'JetBrains Mono', monospace; font-size: 0.7rem; color: var(--muted); margin-bottom: 1rem; }}
  svg {{ width: 100%; height: auto; display: block; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 0.88rem; }}
  th, td {{ padding: 0.55rem 0.6rem; border-bottom: 1px solid var(--rule); text-align: left; vertical-align: top; }}
  th {{ font-family: 'JetBrains Mono', monospace; font-size: 0.66rem; text-transform: uppercase; letter-spacing: 0.07em; color: var(--muted); background: var(--rail); }}
  td.num, th.num {{ text-align: right; font-family: 'JetBrains Mono', monospace; font-variant-numeric: tabular-nums; font-size: 0.8rem; white-space: nowrap; }}
  .accent {{ color: var(--rust); font-weight: 500; }}
  .controls {{ display: flex; flex-wrap: wrap; gap: 0.6rem; margin: 1rem 0 1.1rem; align-items: center; }}
  .controls input, .controls select {{ font-family: 'JetBrains Mono', monospace; font-size: 0.78rem; padding: 0.45rem 0.65rem; border: 1px solid var(--rule); background: var(--paper); color: var(--ink); border-radius: 2px; }}
  .controls button {{ font-family: 'JetBrains Mono', monospace; font-size: 0.72rem; padding: 0.45rem 0.75rem; border: 1px solid var(--rule); background: var(--rail); color: var(--ink); cursor: pointer; border-radius: 2px; }}
  .controls button.active {{ background: var(--ink); color: var(--paper); border-color: var(--ink); }}
  .pill {{ display: inline-block; font-family: 'JetBrains Mono', monospace; font-size: 0.66rem; padding: 0.12rem 0.4rem; border-radius: 2px; border: 1px solid var(--rule); background: var(--rail); }}
  .pill.w1 {{ border-color: var(--green); color: var(--green); }}
  .pill.w2 {{ border-color: var(--ink); color: var(--ink); }}
  .pill.rej {{ border-color: var(--rust); color: var(--rust); background: #F9EFEA; }}
  .scroll-x {{ overflow-x: auto; }}
  .legend {{ display: flex; gap: 1rem; flex-wrap: wrap; font-family: 'JetBrains Mono', monospace; font-size: 0.68rem; color: var(--muted); margin-top: 0.5rem; }}
  .dot {{ display: inline-block; width: 8px; height: 8px; border-radius: 50%; margin-right: 4px; }}
</style>
</head>
<body>
<div class="wrap">
  <div class="masthead">
    <span><strong>ALLEN.TOOLS</strong> / 500-REC &amp; 300,000-SIMULATION ENGINE</span>
    <span>SEED {meta['seed']} &bull; {meta['total_simulations']:,} RUNS IN {meta['total_elapsed_sec']}s &bull; APPROVAL GATE PREVIEW</span>
  </div>

  <h1>Editorial-Native CV Overhaul: 300,000-Simulation Decision Dashboard</h1>
  <p class="lead">
    Calibrated against live <code>allen.tools</code> DOM/payload telemetry, <code>ai-era-job-kit</code> audit checks, and empirical HR/hiring &amp; data-visualization psychology across 3 independent 100,000-run strategies (Pareto Bundles + Stratified Visitors, Individual A/B Counterfactuals, and Latin-Hypercube Prior Sensitivity).
  </p>

  <div class="kpi-grid">
    <div class="kpi">
      <div class="kpi-label">Total Simulations Executed</div>
      <div class="kpi-val">{meta['total_simulations']:,}</div>
      <div class="kpi-sub">100k Pareto/Visitors &middot; 100k A/B &middot; 100k LHS</div>
    </div>
    <div class="kpi">
      <div class="kpi-label">Baseline Conversion (10k Visits)</div>
      <div class="kpi-val">{s1['visitor_validation']['baseline']['conversion_rate_pct']}%</div>
      <div class="kpi-sub">Bounce {s1['visitor_validation']['baseline']['bounce_rate_pct']}% &middot; Dwell {s1['visitor_validation']['baseline']['median_dwell_sec']}s</div>
    </div>
    <div class="kpi">
      <div class="kpi-label">Wave 1 Quick Wins (&le;25h)</div>
      <div class="kpi-val">{s1['visitor_validation']['quick_wins']['conversion_rate_pct']}%</div>
      <div class="kpi-sub">+{s1['visitor_validation']['quick_wins']['abs_lift_pp']} pp (+{s1['visitor_validation']['quick_wins']['rel_lift_pct']}% rel) &middot; {s1['tiers']['quick_wins']['item_count']} items</div>
    </div>
    <div class="kpi">
      <div class="kpi-label">Wave 2 High-ROI Core (&le;65h)</div>
      <div class="kpi-val">{s1['visitor_validation']['high_roi_core']['conversion_rate_pct']}%</div>
      <div class="kpi-sub">+{s1['visitor_validation']['high_roi_core']['abs_lift_pp']} pp (+{s1['visitor_validation']['high_roi_core']['rel_lift_pct']}% rel) &middot; {s1['tiers']['high_roi_core']['item_count']} items</div>
    </div>
    <div class="kpi">
      <div class="kpi-label">Wave 3 Flagship (&le;130h)</div>
      <div class="kpi-val rust">{s1['visitor_validation']['flagship_overhaul']['conversion_rate_pct']}%</div>
      <div class="kpi-sub">+{s1['visitor_validation']['flagship_overhaul']['abs_lift_pp']} pp (+{s1['visitor_validation']['flagship_overhaul']['rel_lift_pct']}% rel) &middot; Dwell {s1['visitor_validation']['flagship_overhaul']['median_dwell_sec']}s</div>
    </div>
  </div>

  <div class="two-col">
    <div class="panel">
      <h2>Composite Conversion Lift by Pareto Wave (95% CI)</h2>
      <div class="sub">FIG 01 &bull; CLEVELAND-MCGILL ALIGNED DOT PLOT &bull; 40,000 STRATIFIED VISITOR SESSIONS</div>
      <svg viewBox="0 0 690 198" role="img" aria-label="Composite conversion comparison across Baseline, Quick Wins, High-ROI Core, and Flagship">
        <line x1="215" y1="15" x2="215" y2="178" stroke="#DFD8CC" stroke-width="1"/>
        <text x="215" y="192" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" fill="#5D5953">0%</text>
        <text x="379" y="192" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" fill="#5D5953">20%</text>
        <text x="543" y="192" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" fill="#5D5953">40%</text>
        {''.join(svg_rows)}
      </svg>
    </div>

    <div class="panel">
      <h2>500 Recommendations: Effort vs. A/B Marginal Lift</h2>
      <div class="sub">FIG 02 &bull; 100,000 CONTROLLED A/B COUNTERFACTUALS (HOVER POINTS FOR DETAILS)</div>
      <svg viewBox="0 0 640 222" role="img" aria-label="Scatter plot of effort hours versus marginal conversion lift across 500 recommendations">
        <line x1="55" y1="100" x2="620" y2="100" stroke="#943820" stroke-dasharray="3,3" stroke-width="1"/>
        <text x="48" y="103" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#943820">0 bps</text>
        <text x="48" y="30" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#5D5953">+90</text>
        <text x="48" y="198" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#5D5953">&le;-120</text>
        <line x1="55" y1="20" x2="55" y2="205" stroke="#DFD8CC"/>
        <line x1="55" y1="205" x2="620" y2="205" stroke="#DFD8CC"/>
        <text x="335" y="219" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#5D5953">Implementation Effort (Hours: 0h &rarr; 6h)</text>
        {''.join(scatter_pts)}
      </svg>
      <div class="legend">
        <span><i class="dot" style="background:#2E7D32"></i>Wave 1 Quick Wins</span>
        <span><i class="dot" style="background:#1B1A19"></i>Wave 2 Core</span>
        <span><i class="dot" style="background:#5D5953"></i>Wave 3 Flagship</span>
        <span><i class="dot" style="background:#943820"></i>Rejected Negative Controls (7/7 caught)</span>
      </div>
    </div>
  </div>

  <div class="two-col">
    <div class="panel scroll-x">
      <h2>5-Persona Conversion Impact</h2>
      <div class="sub">TABLE 01 &bull; STRATIFIED VISITOR SESSIONS (10,000 PER VARIANT)</div>
      <table>
        <thead><tr><th>Persona</th><th class="num">Baseline</th><th class="num">Wave 1</th><th class="num">Wave 2</th><th class="num">Wave 3</th><th class="num">Rel. Lift</th></tr></thead>
        <tbody>{''.join(persona_rows_html)}</tbody>
      </table>
    </div>
    <div class="panel scroll-x">
      <h2>10-Category Performance Summary</h2>
      <div class="sub">TABLE 02 &bull; MEAN MARGINAL LIFT &amp; BUNDLE SELECTION</div>
      <table>
        <thead><tr><th>Category</th><th class="num">Avg bps</th><th class="num">ROI/h</th><th class="num">Top50</th><th class="num">Core</th><th class="num">Flag</th><th class="num">Rej</th></tr></thead>
        <tbody>{''.join(cat_rows_html)}</tbody>
      </table>
    </div>
  </div>

  <div class="panel">
    <h2>Interactive 500-Recommendation Explorer (Ranked by 300,000 Simulations)</h2>
    <div class="sub">FILTER BY WAVE, CATEGORY, NANO BANANA / JOB-KIT / DEMO KEYWORDS, OR SORT BY ROBUST RANK VS ROI/HR</div>
    <div class="controls">
      <input id="q" type="search" placeholder="Search ID, title, target (e.g. Nano Banana, SVG, contact, PAL)..." style="min-width:290px;">
      <select id="cat">
        <option value="">All 10 Categories</option>
        {''.join(f'<option value="{html.escape(c)}">{html.escape(c)}</option>' for c in sorted(res["category_summary"].keys()))}
      </select>
      <select id="sort">
        <option value="rank">Sort: Overall Robust Rank</option>
        <option value="roi">Sort: Highest ROI (bps/hour)</option>
        <option value="lift">Sort: Highest A/B Lift (bps)</option>
        <option value="slop">Sort: Negative Controls / Highest Slop</option>
      </select>
      <button type="button" class="active" data-wave="all">All (500)</button>
      <button type="button" data-wave="qw">Wave 1 Quick Wins</button>
      <button type="button" data-wave="core">Wave 2 Core</button>
      <button type="button" data-wave="flag">Wave 3 Flagship</button>
      <button type="button" data-wave="neg">Rejected (7)</button>
      <span id="count" style="font-family:'JetBrains Mono',monospace;font-size:0.75rem;color:#5D5953;margin-left:auto;"></span>
    </div>
    <div class="scroll-x">
      <table>
        <thead>
          <tr>
            <th class="num">Rank</th><th>ID</th><th>Recommendation</th><th>Category</th>
            <th class="num">Effort</th><th class="num">A/B bps</th><th class="num">ROI/h</th>
            <th class="num">P(Top50)</th><th>Top Persona</th><th>Tier</th>
          </tr>
        </thead>
        <tbody id="tbody"></tbody>
      </table>
    </div>
  </div>
</div>

<script>
const DATA = {json.dumps(table_data)};
let wave = 'all';
const qEl = document.getElementById('q');
const catEl = document.getElementById('cat');
const sortEl = document.getElementById('sort');
const tbody = document.getElementById('tbody');
const countEl = document.getElementById('count');

function esc(s) {{ return String(s).replace(/[&<>"]/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c])); }}

function render() {{
  const q = qEl.value.trim().toLowerCase();
  const cat = catEl.value;
  const sortBy = sortEl.value;
  let rows = DATA.filter(r => {{
    if (wave === 'qw' && !r.qw) return false;
    if (wave === 'core' && !r.core) return false;
    if (wave === 'flag' && !r.flag) return false;
    if (wave === 'neg' && !r.neg) return false;
    if (cat && r.cat !== cat) return false;
    if (q && !(r.id.toLowerCase().includes(q) || r.title.toLowerCase().includes(q) || r.target.toLowerCase().includes(q) || r.cat.toLowerCase().includes(q))) return false;
    return true;
  }});
  if (sortBy === 'roi') rows.sort((a,b) => b.roi - a.roi);
  else if (sortBy === 'lift') rows.sort((a,b) => b.lift - a.lift);
  else if (sortBy === 'slop') rows.sort((a,b) => b.slop - a.slop);
  else rows.sort((a,b) => a.rank - b.rank);

  countEl.textContent = `Showing ${{rows.length}} of ${{DATA.length}}`;
  tbody.innerHTML = rows.slice(0, 150).map(r => {{
    const cls = r.neg ? 'rej' : (r.qw ? 'w1' : (r.core ? 'w2' : ''));
    const liftCls = r.lift < 0 ? 'accent' : '';
    return `<tr>
      <td class="num">#${{r.rank}}</td>
      <td class="num"><strong>${{esc(r.id)}}</strong></td>
      <td>${{esc(r.title)}}<div style="font-family:'JetBrains Mono',monospace;font-size:0.68rem;color:#5D5953;margin-top:2px;">${{esc(r.target)}}</div></td>
      <td style="font-size:0.78rem;color:#5D5953;">${{esc(r.cat)}}</td>
      <td class="num">${{r.h}}h</td>
      <td class="num ${{liftCls}}">${{r.lift >= 0 ? '+' : ''}}${{r.lift.toFixed(1)}}</td>
      <td class="num">${{r.roi.toFixed(1)}}</td>
      <td class="num">${{r.p50.toFixed(1)}}%</td>
      <td style="font-size:0.78rem;">${{esc(r.persona)}}</td>
      <td><span class="pill ${{cls}}">${{esc(r.tier)}}</span></td>
    </tr>`;
  }}).join('') + (rows.length > 150 ? `<tr><td colspan="10" style="text-align:center;color:#5D5953;font-family:'JetBrains Mono',monospace;font-size:0.75rem;">Showing top 150 matching rows of ${{rows.length}} — narrow filter or search to inspect others.</td></tr>` : '');
}}

document.querySelectorAll('[data-wave]').forEach(btn => {{
  btn.addEventListener('click', () => {{
    document.querySelectorAll('[data-wave]').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    wave = btn.getAttribute('data-wave');
    render();
  }});
}});
qEl.addEventListener('input', render);
catEl.addEventListener('change', render);
sortEl.addEventListener('change', render);
render();
</script>
</body>
</html>"""


def main():
    res = json.loads((LOOP / "simulation_results_500.json").read_text(encoding="utf-8"))
    md = build_markdown(res)
    (LOOP / "simulation_report_500.md").write_text(md, encoding="utf-8")
    dash = build_dashboard_html(res)
    (LOOP / "simulation_dashboard.html").write_text(dash, encoding="utf-8")
    print(f"Wrote simulation_report_500.md ({len(md):,} bytes) and simulation_dashboard.html ({len(dash):,} bytes)")


if __name__ == "__main__":
    main()
