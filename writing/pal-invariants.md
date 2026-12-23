---
layout: article
title: Why LLMs Never Touch Financial Math — PAL Invariants in Physical Operations
short_title: PAL Invariants
eyebrow: Architecture Note 01 / Deterministic ML
subtitle: Separating probabilistic language synthesis from deterministic Python/SQL arithmetic eliminates silent margin drift in live operational analytics.
description: Technical essay explaining Program-Aided Language (PAL) invariants in production hospitality POS/COGS modeling.
topic: PAL & Econometrics
read_time: 4 min
date_iso: 2026-12-23
date_label: Dec 2026
---

> **TL;DR:** LLMs excel at planning, routing, and compressing anomaly narratives for busy floor supervisors. They are strictly banned from summing invoices, computing yield shrinkage, or evaluating alert thresholds.

## The Failure Mode of End-to-End Prompt Math
When teams wire POS tickets or electronic invoices directly into an LLM prompt and ask *"how is brisket margin today?"*, three silent failures emerge:
- **Unit-conversion blindness:** Mixing case weights, raw catch-weights, and cooked portion yields in a single context window.
- **Stochastic rounding:** Subtle floating-point drift across repeated shift reports destroys operator trust.
- **Unfalsifiable outputs:** Without deterministic functions and regression fixtures, nobody can prove why an alert fired last Tuesday.

## The PAL Boundary Invariant
```python
def evaluate_brisket_shift(raw_lbs: float, cooked_lbs: float, unit_cost_delta_pct: float) -> dict:
    assert raw_lbs > 0 and 0 <= cooked_lbs <= raw_lbs
    shrink_pct = 1.0 - (cooked_lbs / raw_lbs)
    breach = (shrink_pct < 0.44 or shrink_pct > 0.52) or (unit_cost_delta_pct >= 8.0)
    return {
        "shrink_pct": round(shrink_pct * 100.0, 2),
        "breach": breach,
        "llm_tokens_required": 0 if not breach else "synthesize_only",
    }
```

The LLM receives **only** the verified JSON summary *after* `breach == True`. It never recalculates a single number.

## Operational Result
Continuous shift-level visibility into COGS, Prime Cost, Cooked Yield, and Gross Margin&mdash;with zero LLM token spend during nominal intervals and deterministic unit-test coverage on every calculation.
