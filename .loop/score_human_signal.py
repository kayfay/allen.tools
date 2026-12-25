#!/usr/bin/env python3
"""HSPRI (Human-Signal & Public-Readiness Index, 0-100) deterministic scorer.

Calibrated directly against Allen Christopher Tools' authentic historical corpus:
  - 97 Grammarly docs (54,505 words): 0.00 em-dashes/1k, 6.33 contractions/1k,
    27.17 first-person/1k, 0.17 AI-tell words/1k.
  - 11 historical hand-written resumes (4,963 words): 0.00 em-dashes/1k,
    20.55 first-person/1k, 0.40 AI-tell words/1k.
Zero tokens, zero network calls, Python 3 stdlib only.
"""
import json
import os
import re
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_JSON = ROOT / ".loop" / "hspri_baseline.json"

AI_TELL_WORDS = [
    "strictly", "eliminates", "eliminate", "silent", "silently", "seamless",
    "seamlessly", "robust", "leverage", "leveraging", "delve", "underscore",
    "underscores", "pivotal", "testament", "comprehensive", "orchestrate",
    "orchestrating", "cutting-edge", "streamline", "empower", "holistic",
    "synergy", "foster", "elevate", "meticulous", "deterministic",
]

CONTRACTIONS = [
    "don't", "can't", "won't", "i'm", "it's", "that's", "you're", "didn't",
    "wasn't", "isn't", "aren't", "we're", "i've", "i'd", "wouldn't", "couldn't",
    "shouldn't", "haven't", "hasn't", "there's", "what's",
]

FIRST_PERSON_RE = re.compile(r"\b(i|my|me|i'm|i've|i'd|myself)\b", re.I)
TRADEOFF_RE = re.compile(
    r"\b(trade-?off|mistake|failed|broke|dead-?end|instead of|over postgres|"
    r"wrong first|backed out|workaround|gotcha|lesson|why not)\b",
    re.I,
)
PRIVACY_RE = re.compile(r"yellow[ -]?rose|yrbbq", re.I)


def strip_md_code(text: str) -> str:
    text = re.sub(r"^---\s*\n.*?\n---\s*\n", "", text, flags=re.S)
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"<(svg|math|script|style)[^>]*>.*?</\1>", "", text, flags=re.S | re.I)
    text = text.replace("&mdash;", "—").replace("&ndash;", "–")
    text = re.sub(r"&[a-z]+;", " ", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    return text


def has_colophon_disclosure() -> bool:
    default_layout = ROOT / "_layouts" / "default.html"
    if not default_layout.exists():
        return False
    txt = default_layout.read_text(encoding="utf-8", errors="replace").lower()
    return "authorship" in txt and "ai" in txt and "maintain" in txt


def parse_frontmatter(raw: str) -> dict:
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", raw, flags=re.S)
    if not m:
        return {}
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip().strip('"').strip("'")
    return fm


def measure_page(rel_path: str, colophon_live: bool) -> dict:
    raw = (ROOT / rel_path).read_text(encoding="utf-8", errors="replace")
    fm = parse_frontmatter(raw)
    txt = strip_md_code(raw).replace("\u2019", "'").replace("\u2018", "'")
    words = re.findall(r"[A-Za-z0-9']+", txt)
    n = max(len(words), 1)
    low = txt.lower()

    em_dashes = txt.count("—")
    colons = txt.count(":")
    parens = txt.count("(")
    ai_hits = {}
    for w in AI_TELL_WORDS:
        c = len(re.findall(r"\b" + re.escape(w) + r"\b", low))
        if c:
            ai_hits[w] = c
    ai_total = sum(ai_hits.values())
    ct_total = sum(len(re.findall(r"\b" + re.escape(c) + r"\b", low)) for c in CONTRACTIONS)
    fp_total = len(FIRST_PERSON_RE.findall(txt))

    sent_lens = [
        len(re.findall(r"[A-Za-z0-9']+", s))
        for s in re.split(r"[.!?]+\s+", txt)
    ]
    sent_lens = [l for l in sent_lens if 3 <= l <= 80]
    burstiness = (
        round(statistics.stdev(sent_lens) / statistics.mean(sent_lens), 2)
        if len(sent_lens) > 1
        else 0.0
    )

    code_blocks = len(re.findall(r"```", raw)) // 2
    svg_math_canvas = len(re.findall(r"<(svg|math|canvas)\b", raw, re.I))
    demos = len(re.findall(r"data-demo=", raw))
    numbers = len(re.findall(r"\b\d+(?:[.,–-]\d+)?%?\b", txt))
    has_tradeoff = bool(TRADEOFF_RE.search(low))
    has_eng_log = "tradeoff-log" in raw or "engineering log" in low
    has_inspection = "inspection-strip" in raw
    has_github_repo = bool(re.search(r"github\.com/kayfay/[A-Za-z0-9._-]+", raw))
    privacy_leaks = len(PRIVACY_RE.findall(raw))

    em_1k = round(em_dashes * 1000.0 / n, 2)
    col_1k = round(colons * 1000.0 / n, 2)
    par_1k = round(parens * 1000.0 / n, 2)
    ai_1k = round(ai_total * 1000.0 / n, 2)
    ct_1k = round(ct_total * 1000.0 / n, 2)
    fp_1k = round(fp_total * 1000.0 / n, 2)

    is_project = rel_path.startswith("projects/")
    is_resume = rel_path == "resume.md"
    is_writing = rel_path.startswith("writing/")

    # Pillar 1: Prose Authenticity & EditLens Safety (30 pts)
    p1 = 30.0
    p1 -= min(10.0, em_1k * 2.2)                # Allen's real baseline = 0.00/1k
    p1 -= min(10.0, ai_1k * 0.55)               # Allen's real baseline = 0.17/1k
    p1 -= min(4.0, max(0.0, col_1k - 10.0) * 0.22)
    if len(words) >= 100 and not is_resume:
        if ct_1k < 2.0:
            p1 -= 3.0
        if fp_1k < 6.0:
            p1 -= 3.0
    p1 = max(0.0, p1)

    # Pillar 2: Non-Prose Proof Density (30 pts)
    proof_units = (
        code_blocks * 5.0
        + svg_math_canvas * 5.0
        + demos * 8.0
        + min(12.0, numbers * 0.65)
    )
    if is_resume:
        proof_units += 10.0  # structured ATS bullet ledger
    p2 = min(30.0, proof_units)

    # Pillar 3: Human Provenance & Trade-Off Depth (20 pts)
    p3 = 5.0  # grounded in real projects/metrics
    if has_tradeoff:
        p3 += 5.0
    if has_eng_log:
        p3 += 4.0
    if fm.get("authorship") in ("human-drafted", "human-edited"):
        p3 += 3.0
    if fp_1k >= 8.0 or (is_resume and em_1k == 0.0):
        p3 += 3.0
    p3 = min(20.0, p3)

    # Pillar 4: Public Inspectability & ATS Hygiene (20 pts)
    p4 = 8.0
    if privacy_leaks == 0:
        p4 += 4.0
    if colophon_live:
        p4 += 3.0
    if has_inspection or has_github_repo or is_resume:
        p4 += 3.0
    if (ROOT / "assets" / "downloads" / "Allen_Tools_Resume.pdf").exists():
        p4 += 2.0
    p4 = min(20.0, p4)

    total = round(p1 + p2 + p3 + p4, 1)
    band = (
        "Principal Gold" if total >= 90 else
        "Strong" if total >= 75 else
        "Over-Polished" if total >= 60 else
        "High Friction"
    )
    return {
        "prose_words": len(words),
        "em_dash_per_1k": em_1k,
        "colon_per_1k": col_1k,
        "parens_per_1k": par_1k,
        "contractions_per_1k": ct_1k,
        "first_person_per_1k": fp_1k,
        "ai_words_per_1k": ai_1k,
        "top_ai_words": sorted(ai_hits.items(), key=lambda x: -x[1])[:5],
        "burstiness_cv": burstiness,
        "code_blocks": code_blocks,
        "svg_math_canvas": svg_math_canvas,
        "interactive_demos": demos,
        "numbers_count": numbers,
        "has_tradeoff": has_tradeoff,
        "has_eng_log": has_eng_log,
        "has_inspection_strip": has_inspection,
        "has_repo_link": has_github_repo,
        "privacy_leaks": privacy_leaks,
        "authorship_tag": fm.get("authorship", "untagged"),
        "hspri": {
            "total": total,
            "band": band,
            "p1_voice": round(p1, 1),
            "p2_proof": round(p2, 1),
            "p3_provenance": round(p3, 1),
            "p4_inspect": round(p4, 1),
        },
        "tier": "A-ATS" if is_resume else ("B-Prose" if is_writing or rel_path in ("index.md", "contact.md", "writing.md") else "C-Project"),
    }


def main():
    colophon_live = has_colophon_disclosure()
    pages = ["index.md", "resume.md", "contact.md", "writing.md"]
    for sub in ("projects", "writing"):
        d = ROOT / sub
        if d.exists():
            for p in sorted(d.glob("*.md")):
                pages.append(f"{sub}/{p.name}")

    results = {rel: measure_page(rel, colophon_live) for rel in pages}
    ranked = sorted(results.items(), key=lambda kv: kv[1]["hspri"]["total"])
    avg = round(sum(v["hspri"]["total"] for v in results.values()) / len(results), 1)
    resume_score = results["resume.md"]["hspri"]["total"]

    print(f"HSPRI SCORECARD (Colophon live: {colophon_live})")
    print("-" * 108)
    print(f"{'SCORE':>5}  {'BAND':<14} {'FILE':<44} {'VOICE':>5} {'PROOF':>5} {'PROV':>5} {'INSP':>5} {'EM/1k':>6} {'AI/1k':>6}")
    print("-" * 108)
    for rel, d in ranked:
        h = d["hspri"]
        print(
            f"{h['total']:5.1f}  {h['band']:<14} {rel:<44} "
            f"{h['p1_voice']:5.1f} {h['p2_proof']:5.1f} {h['p3_provenance']:5.1f} {h['p4_inspect']:5.1f} "
            f"{d['em_dash_per_1k']:6.2f} {d['ai_words_per_1k']:6.2f}"
        )
    print("-" * 108)
    print(f"Site average HSPRI: {avg}/100 | resume.md HSPRI: {resume_score}/100")

    out_path = OUT_JSON
    if "--out" in sys.argv:
        out_path = Path(sys.argv[sys.argv.index("--out") + 1])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(
        json.dumps({"colophon_live": colophon_live, "site_avg": avg, "resume_hspri": resume_score, "pages": results}, indent=2),
        encoding="utf-8",
    )
    print(f"Saved: {out_path}")


if __name__ == "__main__":
    main()
