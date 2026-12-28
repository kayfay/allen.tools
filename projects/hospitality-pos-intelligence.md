---
layout: project
title: Commercial Hospitality Operations & POS/COGS Intelligence Platform
short_title: Hospitality POS/COGS
eyebrow: Case 01 / Production Econometrics & PAL Systems
subtitle: Enforcing deterministic Python yield depletion models (44–52% protein shrink), automated electronic invoice reconciliation, and zero-token operational telemetry for high-volume hospitality operations.
description: Deep-dive case study on deterministic Python (PAL) yield depletion models, US Foods MOXE invoice COGS reconciliation, and autonomous Telegram supervisor alerts.
artifact_type: Production System (Live)
role: Sole Architect & Lead DS
visibility: Private Commercial (Sanitized)
read_time: 5 min
prev_url: /projects/careerscout-employer-intelligence
prev_title: CareerScout ATS Intelligence
next_url: /projects/openjarvis-agent-harness
next_title: OpenJarvis Agent Harness
repo_url: https://github.com/kayfay/hospitality-pal-benchmark
repo_label: hospitality-pal-benchmark
---

<div class="key-numbers-strip" id="proof-pal-yield">
  <div><span class="kn-val">44&ndash;52%</span><span class="kn-lbl">Modeled raw-to-cooked brisket shrink corridor</span></div>
  <div><span class="kn-val">0 Tokens</span><span class="kn-lbl">LLM spend during nominal 15-min cycles</span></div>
  <div><span class="kn-val">MOXE</span><span class="kn-lbl">Automated vendor invoice COGS feed</span></div>
  <div><span class="kn-val">PAL</span><span class="kn-lbl">Python owns 100% of math &amp; thresholds</span></div>
</div>

<div class="inspection-strip" aria-label="Public inspection and verification artifacts">
  <div><span class="ins-k">Visibility</span><span class="ins-v">Private Client (NDA) &middot; Synthetic Companion Public</span></div>
  <div><span class="ins-k">Verifiable Proof</span><span class="ins-v">Interactive PAL Model &middot; MathML &middot; 4/4 Benchmark Tests</span></div>
  <div><span class="ins-k">Inspect</span><span class="ins-v"><a href="https://github.com/kayfay/hospitality-pal-benchmark" target="_blank" rel="noopener noreferrer">hospitality-pal-benchmark</a> &middot; <a href="#demo-pos-pal">Run Live Simulator</a></span></div>
</div>

<p class="confidential-note">
  <strong>Confidentiality Notice:</strong> Commercial client trade names and raw proprietary dollar ledgers are redacted under strict NDA hygiene. Architectural invariants, statistical yield corridors, and deterministic verification patterns reflect the real production system.
</p>

<figure class="editorial-plate-fig">
  <img src="/assets/img/plate-pos.webp" alt="Minimalist archival copperplate schematic depicting precision balance scales, thermal flow curves, and structured ledger geometry" class="editorial-plate-img" width="1200" height="675" loading="lazy" decoding="async">
  <figcaption><strong>PLATE I &mdash;</strong> Conceptual editorial schematic representing deterministic yield balance &amp; invoice reconciliation. Live interactive model below.</figcaption>
</figure>

## Business Problem &amp; Operational Stakes
High-volume commercial hospitality kitchens lose margin silently in the gap between raw protein purchases and plated tickets. Raw-to-cooked protein yield variance (44&ndash;52% shrinkage on brisket), unmonitored trim loss, portion creep, and sudden supplier invoice spikes often stay invisible until end-of-month accounting&mdash;weeks too late for floor supervisors to act.

Probabilistic LLM arithmetic is strictly unsuitable for inventory or financial reporting. A single hallucinated yield percentage or mis-summed vendor line item destroys operator trust instantly.

## Architecture: Deterministic PAL Boundary &amp; Interactive Node Explorer

<figure class="viz-figure">
  <div class="viz-title">Every Dollar &amp; Yield Ratio Is Computed in Deterministic Python Before Any Agent Wakes</div>
  <div class="viz-sub">FIG 1.1 &bull; CLICK OR TAB ANY NODE TO INSPECT CONTRACT, FAILURE MODE &amp; STACK</div>
  <div class="svg-explorer" data-explorer="pos">
    <svg viewBox="0 0 760 220" role="img" aria-label="Architecture diagram of Hospitality POS and COGS PAL pipeline">
      <defs>
        <marker id="arr-ink-p" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#1B1A19"/></marker>
        <marker id="arr-rust-p" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#943820"/></marker>
      </defs>
      <rect x="8" y="10" width="166" height="198" fill="#F3EFE7" stroke="#DFD8CC" stroke-dasharray="4,3"/>
      <text x="91" y="26" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" fill="#5D5953">RAW CLIENT FEEDS (NDA)</text>
      <g class="arch-node is-selected" tabindex="0" role="button" data-node="ingest" aria-label="Inspect Clover POS and MOXE Ingestion node">
        <rect x="20" y="42" width="142" height="58" rx="2" fill="#FBF9F5" stroke="#1B1A19" stroke-width="1.5"/>
        <text x="91" y="67" text-anchor="middle" font-family="Newsreader, Georgia, serif" font-size="13" font-weight="600" fill="#1B1A19">Clover POS Stream</text>
        <text x="91" y="85" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#5D5953">Live ticket events</text>
      </g>
      <g class="arch-node" tabindex="0" role="button" data-node="moxe" aria-label="Inspect US Foods MOXE Billing node">
        <rect x="20" y="124" width="142" height="58" rx="2" fill="#FBF9F5" stroke="#1B1A19" stroke-width="1.5"/>
        <text x="91" y="149" text-anchor="middle" font-family="Newsreader, Georgia, serif" font-size="13" font-weight="600" fill="#1B1A19">US Foods MOXE</text>
        <text x="91" y="167" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#5D5953">Electronic invoices</text>
      </g>
      <line x1="162" y1="71" x2="212" y2="100" stroke="#1B1A19" stroke-width="1.5" marker-end="url(#arr-ink-p)"/>
      <line x1="162" y1="153" x2="212" y2="124" stroke="#1B1A19" stroke-width="1.5" marker-end="url(#arr-ink-p)"/>
      <g class="arch-node" tabindex="0" role="button" data-node="pal" aria-label="Inspect Deterministic Python PAL Engine node">
        <rect x="215" y="54" width="180" height="112" rx="2" fill="#FBF9F5" stroke="#943820" stroke-width="2"/>
        <text x="305" y="76" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" fill="#943820">PAL MATH BOUNDARY</text>
        <text x="305" y="101" text-anchor="middle" font-family="Newsreader, Georgia, serif" font-size="14" font-weight="600" fill="#1B1A19">Python Yield &amp; COGS</text>
        <text x="305" y="121" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#5D5953">44-52% shrink curves</text>
        <text x="305" y="137" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#5D5953">Rolling z-score baseline</text>
        <text x="305" y="153" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#5D5953">numpy / pandas / scipy</text>
      </g>
      <line x1="395" y1="110" x2="438" y2="110" stroke="#1B1A19" stroke-width="1.5" marker-end="url(#arr-ink-p)"/>
      <g class="arch-node" tabindex="0" role="button" data-node="gate" aria-label="Inspect SQLite Cooldown Firewall node">
        <rect x="441" y="68" width="128" height="84" rx="2" fill="#F3EFE7" stroke="#1B1A19" stroke-width="1.5"/>
        <text x="505" y="96" text-anchor="middle" font-family="Newsreader, Georgia, serif" font-size="13" font-weight="600" fill="#1B1A19">SQLite Gate</text>
        <text x="505" y="116" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" fill="#5D5953">Cooldown firewall</text>
        <text x="505" y="133" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" fill="#943820">0 tokens nominal</text>
      </g>
      <line x1="569" y1="110" x2="608" y2="110" stroke="#943820" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#arr-rust-p)"/>
      <text x="588" y="98" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.5" fill="#943820">breach</text>
      <g class="arch-node" tabindex="0" role="button" data-node="alert" aria-label="Inspect Supervisor Telegram Alert Loop node">
        <rect x="611" y="68" width="138" height="84" rx="2" fill="#FBF9F5" stroke="#1B1A19" stroke-width="1.5"/>
        <text x="680" y="96" text-anchor="middle" font-family="Newsreader, Georgia, serif" font-size="13" font-weight="600" fill="#1B1A19">Supervisor Loop</text>
        <text x="680" y="116" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" fill="#5D5953">Telegram dispatch</text>
        <text x="680" y="133" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" fill="#5D5953">Actionable JSON</text>
      </g>
    </svg>
    <div class="explorer-detail" aria-live="polite"></div>
  </div>
  <figcaption><strong>Legend:</strong> Solid lines = deterministic Python/SQL data flow &middot; Dashed rust line = conditional LLM synthesis triggered strictly after statistical threshold breach.</figcaption>
</figure>

### Deterministic Yield &amp; Anomaly Equation (HTML5 MathML)
<div class="formula-box">
  <math display="block" aria-label="Yield percentage equals cooked weight divided by raw weight; anomaly z-score equals observed cost minus rolling baseline divided by rolling standard deviation">
    <mrow>
      <msub><mi>Y</mi><mtext>cooked</mtext></msub>
      <mo>=</mo>
      <mfrac><msub><mi>W</mi><mtext>plated</mtext></msub><msub><mi>W</mi><mtext>raw</mtext></msub></mfrac>
      <mo>=</mo>
      <mn>1</mn><mo>-</mo><msub><mi>S</mi><mtext>shrink</mtext></msub>
      <mspace width="2em"/>
      <mi>z</mi>
      <mo>=</mo>
      <mfrac><mrow><msub><mi>C</mi><mi>t</mi></msub><mo>-</mo><msub><mi>&mu;</mi><mtext>roll</mtext></msub></mrow><msub><mi>&sigma;</mi><mtext>roll</mtext></msub></mfrac>
    </mrow>
  </math>
  <span class="formula-note">Expected brisket corridor: <em>S</em><sub>shrink</sub> &isin; [0.44, 0.52] (48% nominal yield midpoint = 52% raw-to-cooked). Escalation triggers only when |<em>z</em>| breaches deterministic threshold.</span>
</div>

## Interactive Proof Micro-Demo: PAL Yield &amp; COGS Simulator
<div class="demo-panel" id="demo-pos-pal" data-demo="pos-pal">
  <div class="demo-header">
    <div>
      <span class="chapter-eyebrow">Live Zero-Build Deterministic Micro-Demo</span>
      <h3 style="margin:0;">Test Raw-to-Cooked Brisket Yield &amp; MOXE Price-Spike Guardrail</h3>
    </div>
    <span class="demo-badge">Pure JS &bull; Illustrative Model Curve</span>
  </div>

  <div class="demo-presets" role="group" aria-label="Scenario presets">
    <button type="button" class="demo-preset-btn is-active" data-pos-preset="normal">Normal Shift</button>
    <button type="button" class="demo-preset-btn" data-pos-preset="shrink">Yield Drift (-9%)</button>
    <button type="button" class="demo-preset-btn" data-pos-preset="spike">MOXE Beef Spike (+18%)</button>
    <button type="button" class="demo-preset-btn demo-preset-btn--alert" data-pos-preset="hallucinate">Break Invariant (LLM Math Drift)</button>
  </div>

  <div class="demo-grid">
    <div class="demo-controls">
      <label for="pos-raw">Raw Brisket Batch (lbs): <output id="pos-raw-out" for="pos-raw">240</output></label>
      <input id="pos-raw" type="range" min="100" max="500" step="10" value="240">

      <label for="pos-shrink">Observed Shrinkage (%): <output id="pos-shrink-out" for="pos-shrink">48%</output></label>
      <input id="pos-shrink" type="range" min="36" max="62" step="0.5" value="48">

      <label for="pos-invoice">MOXE Unit Price Delta vs Baseline (%): <output id="pos-invoice-out" for="pos-invoice">0%</output></label>
      <input id="pos-invoice" type="range" min="-10" max="25" step="1" value="0">
    </div>

    <div class="demo-readout">
      <div class="readout-row"><span>Cooked Plated Yield</span><output id="pos-cooked-out">124.8 lbs</output></div>
      <div class="readout-row"><span>Effective Cost / Cooked lb</span><output id="pos-cost-out">$10.58</output></div>
      <div class="readout-row"><span>Margin Variance / Batch</span><output id="pos-delta-out">$0.00</output></div>
      <div class="readout-row"><span>Gate Decision</span><output id="pos-gate-out" class="gate-ok">NOMINAL &bull; 0 LLM TOKENS</output></div>
    </div>
  </div>

  <canvas id="canvas-pos-pal" width="700" height="190" aria-label="Yield shrinkage corridor plot comparing observed shrinkage against the 44 to 52 percent baseline band"></canvas>
  <div id="pos-alert-preview" class="terminal-card" aria-live="polite"></div>
  <noscript><p>Static fallback: At 240 lbs raw and 48% midpoint shrink, cooked output is 124.8 lbs. Shifts outside 44&ndash;52% or supplier invoice spikes above +8% wake the supervisor alert loop.</p></noscript>
</div>

## Engineering Trade-Offs &amp; Rejected Alternatives

| Decision Point | Chosen Approach | Rejected Alternative | Operational Consequence |
| :--- | :--- | :--- | :--- |
| Arithmetic Layer | Deterministic Python (`numpy`/`pandas`/`scipy`) | LLM tool-free math / prompt arithmetic | Zero rounding/hallucination risk; auditable regression fixtures |
| State &amp; Cooldown | Single-node SQLite WAL state store | Redis / Kafka cluster | Minimal ops surface, atomic writes, zero idle cloud cost |
| Alert Cadence | 15-min Python check + breach-only LLM wake | Continuous LLM shift polling (96 calls/day) | **0 LLM tokens** during nominal shifts; calm supervisor attention |
| Enterprise Translation | Local Python/SQLite patterns | Snowflake + Airflow/dbt + Slack/PagerDuty | Same PAL boundary maps directly onto cloud data warehouses |

## Failure Modes, Verification &amp; Stack Defense

<details class="arch-diagram">
  <summary>Stack Defense Q&amp;A: Questions Technical Panels Usually Ask</summary>
  <div class="faq-body">
    <p><strong>Why not let an LLM reconcile the US Foods MOXE invoice directly?</strong> Electronic invoices carry line-item unit conversions (case vs lb vs catch-weight). One silent unit error corrupts weekly COGS. Deterministic parsing + unit assertions fail loud and halt bad batches before reporting.</p>
    <p><strong>What breaks at 10x location scale?</strong> SQLite single-writer locks become contention points past dozens of concurrent POS streams. Migration path: keep the exact same pure-Python PAL core, swap the state adapter to Postgres/Snowflake, and partition streams by location ID.</p>
    <p><strong>How is correctness verified?</strong> Every econometric yield calculation, invoice parser, and rolling-baseline z-score function runs behind automated unit and regression fixtures before deployment.</p>
  </div>
</details>

<div class="related-strip">
  <strong>Related Architecture Note:</strong> <a href="/writing/pal-invariants">Why LLMs Never Touch Financial Math &mdash; PAL Invariants in Physical Operations &rarr;</a>
</div>
