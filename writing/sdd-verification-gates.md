---
layout: article
title: How I Ended Up With Specs and 3-Tier Test Gates (SDD)
short_title: SDD Verification Gates
eyebrow: Architecture Note 04 / Spec-Driven Development
subtitle: Months of reading developer articles, pulling 100 to 200 sources into a RAG notebook, and learning from bad early projects before folding SDD into my workflow.
description: Practical note on how SDD, EARS requirements, and 3-tier verification gates evolved from real agentic failures.
topic: SDD & Gates
read_time: 3 min
date_iso: 2026-12-23
date_label: Dec 2026
authorship: human-drafted
---

> **TL;DR:** I didn't stumble onto specs and 3-tier test gates by accident. I had some pretty terrible projects when I started with prompt engineering and early agentic loops, so I built a steady habit of curating 100 to 200 developer articles and GitHub repos into a Gemini Notebook with RAG and pulled SDD straight into my workflow.

## How This Workflow Grew
My routine is almost always the same: read developer news, study top GitHub repos, and fold the useful pieces into my notebook until I have 100 to 200 solid sources to query. First I learned the hard way on prompt engineering. Then I built early agentic projects that went off the rails. When Spec-Driven Development (SDD) showed up, it clicked right away because I already had the scars.

## The 3-Tier Gate Waterfall I Use Now
1. Tier 1 (0 LLM tokens): static syntax, YAML validity, privacy regex scans, dead-link checks, protected-path guards, and asset size limits.
2. Tier 2 (checks on behavior): unit tests, resume and dossier parity checks (`31/31` tokens), PDF text extraction checks, and mobile overflow checks (`320px` to `1440px`).
3. Tier 3 (read-only critic): an independent review pass that looks for real flaws and has to score at least `9.0/10` before anything closes.

## Why EARS Specs Help
Writing requirements as *"WHEN X happens, the system SHALL Y"* keeps vague prose out of the plan and turns straight into assertions I can test.
