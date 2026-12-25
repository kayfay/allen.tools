---
layout: article
title: Why I Don't Let LLMs Do Financial Math (PAL Invariants)
short_title: PAL Invariants
eyebrow: Architecture Note 01 / Program-Aided Language
subtitle: Keeping Python and SQL in charge of every receipt, yield calculation, and alert threshold after catching LLMs hallucinating numbers on real invoice images.
description: Technical note on why Python and SQL own COGS and yield math while LLMs only summarize verified outputs.
topic: PAL & Econometrics
read_time: 3 min
date_iso: 2026-12-23
date_label: Dec 2026
authorship: human-drafted
---

> **TL;DR:** PAL (Program-Aided Language) just means Python and SQL run all the math, and the LLM only summarizes the JSON result afterward. I don't let a language model sum receipts or guess yield percentages.

## What Actually Broke First
This has been an evolving project where I have to check math and yield numbers over months just to catch every variable, and I'm still refining it. The turning point was receipt images. When I fed receipt images into an LLM for COGS math, it hallucinated wrong numbers. Once a model invents a line item or gets a unit weight wrong, you can't trust the report anymore.

Three everyday problems show up fast when you ask a prompt to do accounting math directly:
- Mixing case weights, raw weights, and cooked portion yields in one prompt.
- Numbers drifting slightly across repeated shift runs, which breaks operator trust.
- No regression test to prove why an alert fired last Tuesday.

## Keeping Python in Charge of the Math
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

The LLM only sees that verified JSON after `breach == True`. It doesn't recalculate anything.

## What That Gives Me
I can track COGS, prime cost, cooked yield, and gross margin every shift with zero LLM token spend during normal intervals and unit tests on the actual math.
