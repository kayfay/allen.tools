# Skills Audit & Build-Out Map (`allen.tools` 500-Rec & 300k-Sim Overhaul)

## 1. Existing Installed Skills Activated
| Skill | Role in This Build-Out |
| :--- | :--- |
| `modern-web-guidance` | Mandatory Baseline check for modern HTML/CSS/Vanilla JS patterns (`:has()`, popover/dialog, scroll-driven effects, `content-visibility`, `fetchpriority`, progressive enhancement fallbacks). |
| `web-perf` | Core Web Vitals (LCP, INP, CLS, TTFB), network request chain analysis, asset sizing, and accessibility tree checks. |
| `critic-review` | Read-only Tier 3 adversarial audit (`>= 9.0/10`, `>= 3` concrete findings) before shipping approved changes. |
| `sdd-scaffold` | Specification-Driven Development (`SPEC.md` / `PLAN.md` EARS invariants) for the approved implementation phase. |
| `skill-creator` & `writing-for-agents` | Progressive disclosure, tight trigger descriptions, and checkable completion criteria for our custom local skills. |
| `stitch` MCP | Optional layout exploration and design system token alignment when prototyping new editorial modules. |
| `image-generator` (Nano Banana) | Bespoke editorial technical art (warm archival plates, spot vignettes, OG cards) after approval gate. |

## 2. External Sibling Toolkit Bridged (`../ai-era-job-kit`)
| Toolkit Skill / Script | Role in This Build-Out |
| :--- | :--- |
| `portfolio-scorer` (`portfolio_audit.py`) | Automated HTML/SEO/proof-of-work/artifact/contact checks + quote-backed portfolio checklist rubric. |
| `resume-scorer` (`resume_score.py`, `screen_grade.py`) | Parse gate, O*NET/BLS demand-weighted lane scoring, `proven (1.0) / applied (0.7) / listed (0.4)` evidence ladder. |
| `github-scorer` (`github_score.py`) & `sync_check.py` | Cross-surface signal consistency between portfolio, GitHub (`@kayfay`), and tailored resumes. |
| `composite-scorer` (`scorecard.py`) | Dual machine-read vs. human-read funnel calibration (`AI-ATS -> Hiring Manager -> Dev Panel`). |

## 3. Newly Authored Custom Project Skills (`.agents/skills/`)
| Custom Skill | Path | Why It Was Created |
| :--- | :--- | :--- |
| `editorial-cv-psychology` | `.agents/skills/editorial-cv-psychology/SKILL.md` | Encodes empirical HR/hiring psychology (7.4s scan, 50ms halo, loss aversion, AI-slop authenticity penalty, dual-track full-time + advisory framing) missing from generic web/ATS tools. |
| `editorial-dataviz-interactivity` | `.agents/skills/editorial-dataviz-interactivity/SKILL.md` | Codifies NYT/FT/Tufte data-ink ratio, Cleveland-McGill encoding, semantic no-JS fallbacks, and zero-build Vanilla JS/SVG/Canvas proof micro-demos. |
| `nano-banana-editorial-art` | `.agents/skills/nano-banana-editorial-art/SKILL.md` | Enforces strict Warm Editorial art direction (`#FBF9F5`/`#1B1A19`/`#943820`), anti-slop guardrails, byte budgets, and human preview sign-off for Nano Banana assets. |
| `cv-monte-carlo-sim` | `.agents/skills/cv-monte-carlo-sim/SKILL.md` | Formalizes the calibrated `3 x 100,000` (300,000-run) simulation protocol across multi-persona visitor trials, controlled A/B counterfactuals, evolutionary Pareto bundles, and Latin-Hypercube sensitivity sweeps. |
