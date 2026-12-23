---
layout: default
title: Architecture Notes & Writing
description: Technical essays, ADRs, and postmortems on Program-Aided Language (PAL) pipelines, zero-token telemetry, local VRAM budgeting, SDD gates, and Monte Carlo CV optimization.
---

<header class="page-header">
  <span class="chapter-eyebrow">04 / Architecture Notes, ADRs &amp; Research</span>
  <h1>Technical Notes on Deterministic AI &amp; Systems</h1>
  <p class="lead-paragraph">
    Field notes, invariants, and architectural trade-offs from shipping production agent harnesses, econometric engines, and verification-gated workflows.
  </p>
</header>

<div class="topic-filter-bar" role="tablist" aria-label="Filter architecture notes by topic">
  <button type="button" class="is-active" data-writing-filter="all">All Notes (5)</button>
  <button type="button" data-writing-filter="pal">PAL &amp; Math</button>
  <button type="button" data-writing-filter="agents">Agent Harnesses</button>
  <button type="button" data-writing-filter="sdd">SDD &amp; Gates</button>
  <button type="button" data-writing-filter="meta">Data Science</button>
</div>

<div class="writing-list">
  <article class="writing-card" data-topic="pal">
    <span class="case-meta">Note 01 &bull; PAL &amp; Econometrics &bull; 4 min read</span>
    <h3><a href="{{ '/writing/pal-invariants' | relative_url }}">Why LLMs Never Touch Financial Math: Program-Aided Language (PAL) Invariants</a></h3>
    <p>How isolating arithmetic, yield corridors, and invoice z-scores strictly inside deterministic Python eliminates hallucinated margin reports in physical operations.</p>
    <a href="{{ '/projects/hospitality-pos-intelligence' | relative_url }}" class="writing-crosslink">See in production: Hospitality POS/COGS &rarr;</a>
  </article>

  <article class="writing-card" data-topic="agents">
    <span class="case-meta">Note 02 &bull; Agent Harnesses &bull; 4 min read</span>
    <h3><a href="{{ '/writing/zero-token-telemetry' | relative_url }}">Zero-Token Telemetry &amp; 7-Day Cooldown Firewalls: Designing Calm Autonomous Daemons</a></h3>
    <p>Why naive 15-minute LLM polling wastes 96 calls/day and trains humans to mute alerts&mdash;and how pure Python/SQL gates plus rolling SQLite hashes fix both.</p>
    <a href="{{ '/projects/openjarvis-agent-harness' | relative_url }}" class="writing-crosslink">See in production: OpenJarvis Harness &rarr;</a>
  </article>

  <article class="writing-card" data-topic="agents">
    <span class="case-meta">Note 03 &bull; Local AI Infra &bull; 4 min read</span>
    <h3><a href="{{ '/writing/local-vram-budgeting' | relative_url }}">Sharing 4 GB of Local VRAM Across Embeddings, Rerankers, and Deterministic ML</a></h3>
    <p>Practical memory hygiene with <code>llama-swap</code>, idle eviction (~670 MB combined footprint), and graceful SQLite <code>FTS5</code> lexical fallback.</p>
    <a href="{{ '/projects/openjarvis-agent-harness' | relative_url }}" class="writing-crosslink">See in production: OpenJarvis Harness &rarr;</a>
  </article>

  <article class="writing-card" data-topic="sdd">
    <span class="case-meta">Note 04 &bull; SDD &amp; Verification &bull; 4 min read</span>
    <h3><a href="{{ '/writing/sdd-verification-gates' | relative_url }}">Specification-Driven Development: EARS Invariants &amp; 3-Tier Deterministic Test Gates</a></h3>
    <p>Replacing "vibe coding" loops with zero-token static checks, parity sensors, and read-only adversarial critic scoring (&ge;9.0/10).</p>
    <a href="{{ '/#competencies' | relative_url }}" class="writing-crosslink">See Competency Pillar III &rarr;</a>
  </article>

  <article class="writing-card" data-topic="meta">
    <span class="case-meta">Note 05 &bull; Meta Case Study &bull; 5 min read</span>
    <h3><a href="{{ '/writing/cv-monte-carlo-optimization' | relative_url }}">Optimizing a Zero-Build Executive CV with 300,000 Monte Carlo Behavioral Simulations</a></h3>
    <p>How I audited 500 net-new UX, HR psychology, visualization, and ATS improvements across 100k Pareto bundles, 100k A/B counterfactuals, and 100k LHS sensitivity worlds.</p>
    <a href="{{ '/#case-studies' | relative_url }}" class="writing-crosslink">See live result across allen.tools &rarr;</a>
  </article>
</div>

<section class="chapter">
  <span class="chapter-eyebrow">Recommended Reading Order</span>
  <ul class="editorial-list">
    <li><strong>Recruiting Lead (2 min):</strong> Start with Note 05 (Meta Case Study), then jump to <a href="/resume">Web CV</a>.</li>
    <li><strong>VP Engineering / Advisory (4 min):</strong> Read Note 01 (PAL Invariants) and Note 02 (Zero-Token Telemetry).</li>
    <li><strong>Staff / Principal Engineer (8 min):</strong> Read Note 03 (VRAM Budgeting), Note 04 (SDD Gates), and inspect the interactive <a href="/#case-studies">production case studies</a>.</li>
  </ul>
</section>

<section class="chapter" id="glossary">
  <span class="chapter-eyebrow">Glossary of Core Invariants</span>
  <dl class="glossary-grid">
    <div><dt>PAL (Program-Aided Language)</dt><dd>Architecture separating LLM planning/synthesis from deterministic Python/SQL computation.</dd></div>
    <div><dt>EARS Syntax</dt><dd>Easy Approach to Requirements Syntax&mdash;unambiguous structured acceptance invariants (<em>When / If / While &hellip; shall</em>).</dd></div>
    <div><dt>CIE-LAB</dt><dd>Perceptually uniform color space aligning numeric Euclidean distance with human-perceived contrast.</dd></div>
    <div><dt>EDT Pole of Inaccessibility</dt><dd>Euclidean Distance Transform interior point farthest from any polygon boundary&mdash;optimal label placement.</dd></div>
    <div><dt>FSRS Decay</dt><dd>Spaced-repetition retention decay model used to keep agent memory focused on active operational signals.</dd></div>
    <div><dt>MCP (Model Context Protocol)</dt><dd>Typed tool-contract boundary connecting autonomous agents cleanly to external data and runtime actions.</dd></div>
  </dl>
</section>
