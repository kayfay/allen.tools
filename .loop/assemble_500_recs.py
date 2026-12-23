#!/usr/bin/env python3
"""Assemble, validate, deduplicate (vs recommendations_300.md), and export all 500 net-new recommendations."""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOOP = ROOT / ".loop"
sys.path.insert(0, str(LOOP))

from recs_batch_1 import RECS_BATCH_1
from recs_batch_2 import RECS_BATCH_2
from recs_batch_3 import RECS_BATCH_3
from recs_batch_4 import RECS_BATCH_4
from recs_batch_5 import RECS_BATCH_5

PRIVACY_RE = re.compile(r"yellow[\s\-_]?rose|yrbbq", re.I)
DIMS = ["hr_psych", "dataviz_craft", "interactivity", "visual_salience", "cwv_a11y_seo", "jobkit_corroboration"]


def tokenize(s: str) -> set[str]:
    stop = {"the", "and", "for", "with", "that", "from", "into", "across", "each", "every", "all", "on", "in", "to", "of", "a", "an", "or", "as", "by", "at", "be", "is", "are", "so", "add", "use", "using", "ensure", "clean"}
    return {w for w in re.findall(r"[a-z0-9]+", s.lower()) if len(w) > 2 and w not in stop}


def main() -> None:
    raw = RECS_BATCH_1 + RECS_BATCH_2 + RECS_BATCH_3 + RECS_BATCH_4 + RECS_BATCH_5
    assert len(raw) == 500, f"Expected 500 recommendations, got {len(raw)}"

    seen_ids = set()
    items = []
    for idx, row in enumerate(raw, 1):
        rid, cat, title, mech, target, tags, effort_h, deltas, bloat_risk, slop_risk, syn_grp, conf_grp = row
        expected_id = f"R{idx:03d}"
        assert rid == expected_id, f"ID mismatch at {idx}: got {rid}, expected {expected_id}"
        assert rid not in seen_ids, f"Duplicate ID: {rid}"
        seen_ids.add(rid)

        # Privacy check
        blob = f"{title} {mech} {target}"
        assert not PRIVACY_RE.search(blob), f"PRIVACY VIOLATION in {rid}"

        # Normalize deltas
        norm_deltas = {d: round(float(deltas.get(d, 0.0)), 3) for d in DIMS}
        items.append({
            "id": rid,
            "index": idx,
            "category": cat,
            "title": title,
            "mechanism": mech,
            "target": target,
            "tags": list(tags),
            "effort_hours": round(float(effort_h), 2),
            "deltas": norm_deltas,
            "bloat_risk": round(float(bloat_risk), 3),
            "slop_risk": round(float(slop_risk), 3),
            "synergy_group": syn_grp,
            "conflict_group": conf_grp,
            "is_negative_control": "stress_test" in tags,
        })

    # Deduplication audit vs .loop/recommendations_300.md
    old_md = (LOOP / "recommendations_300.md").read_text(encoding="utf-8")
    old_items = re.findall(r"^\d+\.\s+(.+)$", old_md, re.M)
    old_toks = [tokenize(x) for x in old_items]
    max_old_sim = 0.0
    high_overlap_old = []
    for it in items:
        t = tokenize(it["title"])
        best_s = 0.0
        best_i = -1
        for oi, ot in enumerate(old_toks):
            inter = len(t & ot)
            union = len(t | ot) or 1
            sim = inter / union
            if sim > best_s:
                best_s = sim
                best_i = oi + 1
        if best_s > max_old_sim:
            max_old_sim = best_s
        if best_s >= 0.45:
            high_overlap_old.append((it["id"], best_i, round(best_s, 3), it["title"][:70]))

    # Internal duplicate check among the 500
    toks_500 = [tokenize(it["title"]) for it in items]
    max_self_sim = 0.0
    high_self = []
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            inter = len(toks_500[i] & toks_500[j])
            union = len(toks_500[i] | toks_500[j]) or 1
            sim = inter / union
            if sim > max_self_sim:
                max_self_sim = sim
            if sim >= 0.55:
                high_self.append((items[i]["id"], items[j]["id"], round(sim, 3)))

    cat_counts = Counter(it["category"] for it in items)
    neg_controls = [it["id"] for it in items if it["is_negative_control"]]

    summary = {
        "total_count": len(items),
        "category_counts": dict(cat_counts),
        "negative_controls": neg_controls,
        "privacy_leaks": 0,
        "dedup_vs_300_max_jaccard": round(max_old_sim, 3),
        "dedup_vs_300_flagged_ge_045": high_overlap_old,
        "self_dedup_max_jaccard": round(max_self_sim, 3),
        "self_dedup_flagged_ge_055": high_self,
        "total_effort_hours_all_500": round(sum(it["effort_hours"] for it in items), 1),
    }

    (LOOP / "recommendations_500.json").write_text(
        json.dumps({"metadata": summary, "recommendations": items}, indent=2),
        encoding="utf-8",
    )

    # Render clean Markdown catalog
    md_lines = [
        "# 500 Net-New Full-Site Recommendations (`allen.tools` Editorial-Native Overhaul)",
        "",
        "**Scope:** Full site (desktop + mobile + `/resume`, `/writing`, `/contact`, `/projects/*`) — deduplicated against `.loop/recommendations_300.md`.",
        "**Aesthetic & Stack:** Editorial-Native Upgrade (NYT Graphics / Financial Times / Tufte Interactive) on Zero-Build Jekyll + Vanilla JS + Inline SVG/Canvas.",
        "**Scoring Inputs:** Empirical HR/Hiring Psychology + Data Visualization Principles + Nano Banana Editorial Technical Art (Anti-Slop Guardrailed) + `ai-era-job-kit` Proof-Vault Alignment + Core Web Vitals/WCAG AAA.",
        f"**Audit Check:** `500/500` items validated · `0` privacy leaks · Max Jaccard vs `.loop/recommendations_300.md`: `{summary['dedup_vs_300_max_jaccard']}` · Includes `{len(neg_controls)}` explicit negative-control stress tests (`{', '.join(neg_controls)}`) to calibrate simulator penalty detection.",
        "",
        "---",
        "",
    ]

    current_cat = None
    cat_idx = 0
    for it in items:
        if it["category"] != current_cat:
            current_cat = it["category"]
            cat_idx += 1
            start_n = (cat_idx - 1) * 50 + 1
            end_n = cat_idx * 50
            md_lines.append(f"## Category {cat_idx} (`R{start_n:03d}`–`R{end_n:03d}`): {current_cat}")
            md_lines.append("")
        tag_str = ", ".join(it["tags"])
        ctrl = " **[NEGATIVE-CONTROL STRESS TEST]**" if it["is_negative_control"] else ""
        md_lines.append(
            f"- **{it['id']}**{ctrl} ({it['effort_hours']}h · `{it['target']}` · _{tag_str}_): {it['title']}. — *{it['mechanism']}*"
        )
        if it["index"] % 50 == 0:
            md_lines.append("")

    (LOOP / "recommendations_500.md").write_text("\n".join(md_lines), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
