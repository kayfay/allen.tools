---
layout: project
title: OpenJarvis Multi-Agent Telemetry & Persona Harness
short_title: OpenJarvis Harness
eyebrow: Case 02 / Multi-Agent Harnesses & FinOps Routing
subtitle: Sharing 4 GB of local GPU VRAM across embeddings and rerankers, eliminating idle LLM spend with zero-token telemetry daemons, and enforcing calm operator alerts via a 7-day SQLite cooldown firewall.
description: Case study on OpenJarvis local GPU gateway (llama-swap), zero-token telemetry daemon, 7-day SQLite cooldown firewall, backoff/jitter routing, and 76/76 passing tests.
artifact_type: Production Harness
role: Sole Architect
visibility: Sanitized Architecture
read_time: 5 min
prev_url: /projects/hospitality-pos-intelligence
prev_title: Hospitality POS/COGS
next_url: /projects/jessie-colors-vision-pipeline
next_title: Jessie Colors Vision
repo_url: https://github.com/kayfay/agent-harness-core
repo_label: agent-harness-core
---

<div class="key-numbers-strip" id="proof-zero-token">
  <div><span class="kn-val">0 Tokens</span><span class="kn-lbl">LLM spend during nominal 15-min cycles</span></div>
  <div><span class="kn-val">76 / 76</span><span class="kn-lbl">Automated runtime &amp; webhook router tests passing</span></div>
  <div><span class="kn-val">670 MB</span><span class="kn-lbl">Combined VRAM footprint inside 4 GB GPU</span></div>
  <div><span class="kn-val">7 Days</span><span class="kn-lbl">Rolling SQLite semantic cooldown window</span></div>
</div>

<div class="inspection-strip" aria-label="Public inspection and verification artifacts">
  <div><span class="ins-k">Visibility</span><span class="ins-v">Sanitized Core Extracted (<code>agent-harness-core</code>)</span></div>
  <div><span class="ins-k">Verifiable Proof</span><span class="ins-v">76/76 Harness Tests &middot; Live Cooldown Simulator</span></div>
  <div><span class="ins-k">Inspect</span><span class="ins-v"><a href="https://github.com/kayfay/agent-harness-core" target="_blank" rel="noopener noreferrer">agent-harness-core</a> &middot; <a href="#demo-jarvis">Run Live Model</a></span></div>
</div>

<figure class="editorial-plate-fig">
  <img src="/assets/img/plate-jarvis.webp" alt="Minimalist archival copperplate schematic depicting a precision clockwork escapement governor and isolated chambers" class="editorial-plate-img" width="1200" height="675" loading="lazy" decoding="async">
  <figcaption><strong>PLATE II &mdash;</strong> Conceptual editorial plate representing bounded 15-minute daemon cadence &amp; isolated agent chambers. Interactive simulator below.</figcaption>
</figure>

## Problem &amp; Hardware Constraints
Running multiple autonomous agents continuously on constrained local hardware (**4 GB VRAM, 11 GiB RAM**) introduces three failure modes:
1. **GPU Memory Starvation:** Loading embedding, reranking, and inference models concurrently triggers instant OOM crashes.
2. **Runaway Token Spend:** Naively polling an LLM every 15 minutes burns **96 unnecessary API calls per day** per watcher just to report "everything is fine."
3. **Operator Alarm Fatigue:** Repetitive alerts on unchanged issues train humans to mute the channel entirely.

## Architecture: VRAM Budget &amp; Zero-Token Telemetry

<figure class="viz-figure">
  <div class="viz-title">Active Embedding + Reranker Footprint Consumes Only 16.4% of the 4 GB Local GPU Budget</div>
  <div class="viz-sub">FIG 2.1 &bull; CLEVELAND-MCGILL ALIGNED PROPORTIONAL BAR &bull; ZERO BASELINE (4,096 MB ENVELOPE)</div>
  <svg viewBox="0 0 760 118" role="img" aria-label="VRAM allocation bar showing 670 MB combined llama-swap footprint out of 4096 MB total VRAM with 3426 MB headroom">
    <rect x="20" y="34" width="720" height="32" fill="#F3EFE7" stroke="#DFD8CC" stroke-width="1"/>
    <!-- 670 / 4096 = 16.36% -> 117.8px -->
    <rect x="20" y="34" width="118" height="32" fill="#943820"/>
    <!-- OS/CUDA overhead ~380MB illustrative reserve -> 66.8px -->
    <rect x="138" y="34" width="67" height="32" fill="#5D5953"/>
    <text x="20" y="24" font-family="JetBrains Mono, monospace" font-size="10" fill="#1B1A19">0 MB</text>
    <text x="740" y="24" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="10" fill="#1B1A19">4,096 MB (GTX 1650)</text>
    <line x1="79" y1="66" x2="79" y2="86" stroke="#943820" stroke-width="1"/>
    <text x="20" y="102" font-family="JetBrains Mono, monospace" font-size="10" fill="#943820">llama-swap (~670 MB: bge-small + bge-reranker, idle auto-evict)</text>
    <line x1="472" y1="66" x2="472" y2="86" stroke="#5D5953" stroke-width="1"/>
    <text x="740" y="102" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="10" fill="#5D5953">~3,046 MB Headroom + FTS5 Fallback</text>
  </svg>
</figure>

## Interactive Proof Micro-Demo: 0-Token Daemon &amp; 7-Day Cooldown Firewall
<div class="demo-panel" id="demo-jarvis" data-demo="jarvis">
  <div class="demo-header">
    <div>
      <span class="chapter-eyebrow">Live Stateful Harness Simulator</span>
      <h3 style="margin:0;">Inject Telemetry Events &amp; Watch the Cooldown Firewall</h3>
    </div>
    <span class="demo-badge">Pure JS &bull; Deterministic State Machine</span>
  </div>

  <div class="demo-presets" role="group" aria-label="Inject simulated telemetry events">
    <button type="button" class="demo-preset-btn" data-jarvis-event="nominal">Inject Nominal Tick</button>
    <button type="button" class="demo-preset-btn" data-jarvis-event="disk">Inject Novel Breach (Disk 91%)</button>
    <button type="button" class="demo-preset-btn" data-jarvis-event="disk_dup">Repeat Disk Breach (Day 2)</button>
    <button type="button" class="demo-preset-btn" data-jarvis-event="router429">Inject Provider 429 Failover</button>
    <button type="button" class="demo-preset-btn demo-preset-btn--alert" data-jarvis-event="reset">Reset State</button>
  </div>

  <div class="demo-readout demo-readout--4">
    <div class="readout-row"><span>Naive Polling Tokens</span><output id="j-naive-out">0 calls</output></div>
    <div class="readout-row"><span>OpenJarvis LLM Wakes</span><output id="j-wakes-out">0 calls</output></div>
    <div class="readout-row"><span>Suppressed Duplicates</span><output id="j-supp-out">0 events</output></div>
    <div class="readout-row"><span>Token Savings</span><output id="j-save-out" class="gate-ok">100%</output></div>
  </div>

  <div id="jarvis-log" class="terminal-card" aria-live="polite">
    <div>&gt; Daemon ready (15-min Python/SQL poll). Click an event above to trace firewall routing.</div>
  </div>
  <noscript><p>Static fallback: Nominal checks log silently at 0 LLM tokens. Repeated anomaly hashes inside 10,080 minutes (7 days) are suppressed by SQLite; novel breaches route through exponential backoff/jitter failover to the persona synthesizer.</p></noscript>
</div>

## Maker-Checker Isolation &amp; Anti-Fatigue Human Factors
- **Blast-Radius Separation:** Operational agents remain strictly isolated from general system watchdogs and read-only morning trace auditors. No agent can silently rewrite its own verification gate.
- **Why the *Dr. Cox* Persona Exists:** Distinct, terse, clinically sharp voice cues prevent boilerplate banner blindness during rare legitimate anomalies&mdash;paired with deterministic Python ML facts so humor never replaces accuracy.
- **Graceful Degradation:** If the local GPU gateway evicts or fails, retrieval transparently falls back to SQLite `FTS5` lexical ranking so critical telemetry never drops.

## Engineering Trade-Offs &amp; Verification

| Decision Point | Chosen Approach | Rejected Alternative | Operational Consequence |
| :--- | :--- | :--- | :--- |
| Embedding Hosting | `llama-swap` (`127.0.0.1:8091`) auto-evict | Always-on vLLM / cloud embeddings | ~670 MB peak VRAM, zero per-token cost, air-gapped privacy |
| Alert Deduplication | Rolling 7-day SQLite semantic hash window | Stateless webhook forwarding | Eliminates repeat storm fatigue without external broker |
| Provider Resilience | Exponential backoff + jitter + failover | Single-provider synchronous retry | Survives transient HTTP 429/5xx without stalled loops |
| Verification | **76/76 automated runtime &amp; webhook tests** | Manual smoke checks | Deterministic regression safety on every router edit |

<details class="arch-diagram">
  <summary>Stack Defense Q&amp;A: Questions Technical Panels Usually Ask</summary>
  <div class="faq-body">
    <p><strong>Why FTS5 fallback instead of crashing if the embedding model is unavailable?</strong> On a 4 GB VRAM workstation, competing jobs can momentarily preempt GPU memory. Degrading from dense semantic rerank to exact lexical FTS5 keeps incident alerts reliable under resource pressure.</p>
    <p><strong>How do you prevent alert silence from hiding worsening breaches?</strong> Severe severity-tier escalations bypass the semantic cooldown hash; only equivalent-severity duplicates within the rolling 168-hour window are suppressed.</p>
  </div>
</details>

<div class="related-strip">
  <strong>Related Architecture Notes:</strong> <a href="/writing/zero-token-telemetry">Zero-Token Telemetry &amp; 7-Day Cooldown Firewalls &rarr;</a> &middot; <a href="/writing/local-vram-budgeting">Sharing 4 GB of Local VRAM &rarr;</a>
</div>
