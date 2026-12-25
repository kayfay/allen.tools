---
name: human-voice-audit
description: >-
  Audit allen.tools, resume.md, cover letters, and README drafts against Allen
  Christopher Tools' authentic historical voice baseline and EditLens/Pangram
  AI-assistance signals. Activate before editing resume.md, index.md,
  contact.md, projects/*.md, writing/*.md, or .loop/templates/*. Enforces a
  Human-First Lock (never generates fresh ATS narrative from scratch or uses
  AI "humanizer" paraphrasing tricks).
---

# Human-Voice Audit & EditLens-Safe Editing

Measure every prose change with the deterministic zero-token scorer (`.loop/score_human_signal.py`) before and after editing. Target: **site average HSPRI >= 85/100** and **`resume.md` HSPRI >= 90/100**.

See [references/voice_rubric.md](references/voice_rubric.md) for the exact empirical baseline and AI-tell banlist.

## Hard Guardrails (Human-First Lock)

1. **Tier A (ATS-submitted: `resume.md`, cover letters, outreach, portal answers):**
   - **Never** generate fresh narrative paragraphs from scratch.
   - EditLens-safe editing only: fix typos, broken grammar, formatting, factual parity, and missing JD keywords while keeping Allen's original phrasing and sentence rhythm intact.
2. **Tier B (`index.md`, `contact.md`, `writing/*.md`) & Tier C (`projects/*.md`, public `README.md`):**
   - Before rewriting any section scoring **< 75/100**, stop and ask Allen **3–5 plain-English questions** (what broke first, dead-ends tried, why tool X beat tool Y, exact constraint/date).
   - Build prose strictly from Allen's raw notes, dictated bullets, or approved historical voice corpus.
3. **Zero Deceptive "Humanizers":**
   - Never run paraphrasing passes intended to evade AI detectors (Pangram 4.2 / EditLens penalize them and they degrade human trust).

## Workflow

1. Run `python3 .loop/score_human_signal.py` to get the current per-page `HSPRI` breakdown (`VOICE`, `PROOF`, `PROV`, `INSP`, `EM/1k`, `AI/1k`).
2. Compare flagged pages against [references/voice_rubric.md](references/voice_rubric.md) and `.loop/templates/voice_profile.md`.
3. For every page scoring `< 75`, output a short plain-English Q&A prompt list (3–5 questions) rather than inventing prose.
4. Apply light edits once Allen answers, preserving contractions, natural first-person voice, and zero em-dashes.
5. Re-run `python3 .loop/score_human_signal.py`, `python3 read_resume_source.py --verify-parity`, and `python3 .loop/verify_site.py`.
