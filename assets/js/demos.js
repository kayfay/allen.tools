/* Zero-build deterministic proof micro-demos for allen.tools (pure JS + HiDPI Canvas + SVG explorers). */
(function () {
  'use strict';

  /* ── 1. Client-Side Private JD-to-Proof Matcher ── */
  var PROOF_CATALOG = [
    { name: 'Hospitality POS/COGS Platform', url: '/projects/hospitality-pos-intelligence#proof-pal-yield', kws: ['python', 'sql', 'numpy', 'pandas', 'scipy', 'econometric', 'time-series', 'forecast', 'pal', 'etl', 'sqlite', 'margin', 'cogs', 'analytics', 'alert', 'data scientist', 'principal', 'yield'] },
    { name: 'OpenJarvis Multi-Agent Harness', url: '/projects/openjarvis-agent-harness#proof-zero-token', kws: ['agent', 'multi-agent', 'agentic', 'llm', 'mcp', 'rag', 'eval', 'evals', 'routing', 'failover', 'sqlite', 'fts5', 'observability', 'telemetry', 'daemon', 'vram', 'gpu', 'python', 'webhook', 'tests', 'ai'] },
    { name: 'Jessie Colors Vision Pipeline', url: '/projects/jessie-colors-vision-pipeline#proof-cv-bezier', kws: ['vision', 'computer vision', 'cv', 'image', 'cie-lab', 'geometry', 'bezier', 'android', 'python', 'ml', 'clustering', 'quantization', 'opencv'] },
    { name: 'CareerScout ATS Engine', url: '/projects/careerscout-employer-intelligence#proof-ats-cxs', kws: ['fastapi', 'api', 'distributed', 'scraping', 'crawler', 'json', 'pipeline', 'etl', 'dedup', 'schema', 'python', 'data engineer', 'acquisition'] },
    { name: 'Allen.Tools Applied ML & Systems (2015–Present)', url: '/#history', kws: ['pytorch', 'tensorflow', 'scikit-learn', 'sklearn', 'linux', 'debian', 'docker', 'git', 'bash', 'gcp', 'aws', 'ci/cd', 'tableau', 'mcp', 'python'] },
    { name: 'Enterprise Governance (Kemper / FL Blue / MBUSA)', url: '/#history', kws: ['oracle', 'mssql', 'postgres', 'postgresql', 'snowflake', 'informatica', 'pii', 'compliance', 'governance', 'nlp', 'mongodb', 'clickstream', 'java', 'selenium', 'supply chain'] }
  ];

  document.addEventListener('click', function (e) {
    var sBtn = e.target.closest('[data-jd-sample]');
    if (sBtn) {
      var ta = document.getElementById('jd-input');
      if (!ta) return;
      ta.value = sBtn.getAttribute('data-jd-sample') === 'agentic'
        ? 'Staff Agentic Systems Architect: multi-agent orchestration, MCP tool contracts, LLM evals, RAG, local GPU routing, Python, SQLite, observability, CI/CD, Linux.'
        : 'Principal Data Scientist: Python, SQL, Snowflake, Postgres, scipy, scikit-learn, forecasting, econometric modeling, NLP, PyTorch, PII governance, deterministic ML.';
      runJdMatch();
      return;
    }
    if (e.target.closest('[data-run-jd-match]')) runJdMatch();
  });

  function runJdMatch() {
    var ta = document.getElementById('jd-input');
    var out = document.getElementById('jd-match-output');
    if (!ta || !out) return;
    var text = ta.value.toLowerCase();
    if (!text.trim()) {
      out.innerHTML = '<p class="meta-label">Paste a few role keywords or click a sample button above.</p>';
      return;
    }
    var ranked = PROOF_CATALOG.map(function (p) {
      var hits = p.kws.filter(function (k) { return text.indexOf(k) >= 0; });
      return { p: p, hits: hits };
    }).filter(function (r) { return r.hits.length > 0; }).sort(function (a, b) { return b.hits.length - a.hits.length; });

    if (!ranked.length) {
      out.innerHTML = '<p class="meta-label">No direct keyword overlap detected &mdash; inspect <a href="/resume">Web CV</a> for full stack coverage.</p>';
      return;
    }
    out.innerHTML = '<ul class="jd-results">' + ranked.map(function (r) {
      return '<li><a href="' + r.p.url + '"><strong>' + r.p.name + '</strong></a> &mdash; <span class="jd-hit-count">' + r.hits.length + ' match' + (r.hits.length === 1 ? '' : 'es') + '</span>: <code>' + r.hits.slice(0, 8).join(', ') + '</code></li>';
    }).join('') + '</ul>';
  }

  /* ── 2. Interactive SVG Architecture Node Explorer ── */
  var NODE_DOCS = {
    ingest: { title: 'Clover POS Ticket Stream', contract: 'Structured ticket JSON (SKU, qty, timestamp, void flags). Zero raw PII persisted.', fail: 'Malformed/delayed ticket bursts buffered locally; stale feed triggers warning.', stack: 'Python ETL • JSON Schema • SQLite WAL' },
    moxe: { title: 'US Foods MOXE Billing Feed', contract: 'Deterministic CSV/EDI invoice parser converting catch-weight, case, and unit prices.', fail: 'Unit-mismatch assertions halt batch before corrupting rolling COGS baseline.', stack: 'Python • pandas • unit assertions' },
    pal: { title: 'Deterministic Python PAL Engine', contract: 'Computes 44–52% brisket shrink curve, trim loss, and rolling z-scores with zero LLM arithmetic.', fail: 'Invalid negative/NaN ratios raise assertion error instead of silent drift.', stack: 'numpy • pandas • scipy • PAL invariant' },
    gate: { title: 'SQLite State Store & Cooldown Gate', contract: 'Logs nominal intervals silently (0 LLM tokens); suppresses repeat anomaly alerts within cooldown window.', fail: 'Severity escalation bypasses duplicate suppression hash immediately.', stack: 'SQLite • SHA hash window' },
    alert: { title: 'Supervisor Telegram Alert Loop', contract: 'LLM receives ONLY verified anomaly JSON after breach; compresses into 3-line shift intervention.', fail: 'Transport retries with exponential backoff; deterministic log remains authoritative.', stack: 'Telegram Bot API • bounded agent synthesis' }
  };
  function showNode(explorer, key) {
    var box = explorer.querySelector('.explorer-detail');
    var d = NODE_DOCS[key];
    if (!box || !d) return;
    explorer.querySelectorAll('.arch-node').forEach(function (n) {
      n.classList.toggle('is-selected', n.getAttribute('data-node') === key);
    });
    box.innerHTML = '<strong>' + d.title + '</strong> &middot; <span class="mono">' + d.stack + '</span><br>' +
      '<span><b>Contract:</b> ' + d.contract + '</span><br>' +
      '<span><b>Failure Guard:</b> ' + d.fail + '</span>';
  }
  document.querySelectorAll('[data-explorer="pos"]').forEach(function (ex) {
    showNode(ex, 'pal');
    ex.addEventListener('click', function (e) {
      var node = e.target.closest('[data-node]');
      if (node) showNode(ex, node.getAttribute('data-node'));
    });
    ex.addEventListener('keydown', function (e) {
      if ((e.key === 'Enter' || e.key === ' ') && e.target.hasAttribute('data-node')) {
        e.preventDefault();
        showNode(ex, e.target.getAttribute('data-node'));
      }
    });
  });

  /* ── 3. Hospitality POS/COGS PAL Yield Simulator (HiDPI Canvas) ── */
  var posCanvas = document.getElementById('canvas-pos-pal');
  if (posCanvas) {
    var rawEl = document.getElementById('pos-raw');
    var shrinkEl = document.getElementById('pos-shrink');
    var invEl = document.getElementById('pos-invoice');
    var alertBox = document.getElementById('pos-alert-preview');
    var llmDriftMode = false;

    function drawPos() {
      var raw = parseFloat(rawEl.value);
      var shrink = parseFloat(shrinkEl.value);
      var inv = parseFloat(invEl.value);
      var baseRawCost = 5.50; // illustrative $/lb raw brisket
      var cooked = raw * (1.0 - shrink / 100.0);
      var baseCooked = raw * (1.0 - 0.48);
      var effCost = (raw * baseRawCost * (1.0 + inv / 100.0)) / Math.max(1, cooked);
      var baseCost = (raw * baseRawCost) / Math.max(1, baseCooked);
      var batchDelta = (effCost - baseCost) * cooked;

      document.getElementById('pos-raw-out').textContent = raw + ' lbs';
      document.getElementById('pos-shrink-out').textContent = shrink.toFixed(1) + '%';
      document.getElementById('pos-invoice-out').textContent = (inv >= 0 ? '+' : '') + inv + '%';
      document.getElementById('pos-cooked-out').textContent = cooked.toFixed(1) + ' lbs';
      document.getElementById('pos-cost-out').textContent = '$' + effCost.toFixed(2);
      document.getElementById('pos-delta-out').textContent = (batchDelta >= 0 ? '+$' : '-$') + Math.abs(batchDelta).toFixed(0);

      var gateEl = document.getElementById('pos-gate-out');
      var breach = shrink < 44 || shrink > 52 || inv >= 8;
      if (llmDriftMode) {
        gateEl.textContent = 'BLOCKED BY 3-TIER PAL GATE';
        gateEl.className = 'gate-alert';
        alertBox.textContent = '> [GATE BLOCKED] Simulated unguarded LLM claim: "Shrink looks normal (~48%), cost variance $0." Deterministic Python caught true shrink=' + shrink.toFixed(1) + '% and cost delta=$' + batchDelta.toFixed(0) + ' -> dispatch rejected & logged.';
      } else if (breach) {
        gateEl.textContent = 'BREACH • WAKE SYNTHESIS AGENT';
        gateEl.className = 'gate-alert';
        var reason = (shrink > 52 ? 'Yield shrink above 52% band' : (shrink < 44 ? 'Yield shrink below 44% (verify trim logging)' : '')) +
          (inv >= 8 ? (shrink < 44 || shrink > 52 ? ' + ' : '') + 'MOXE invoice spike +' + inv + '%' : '');
        alertBox.textContent = '> [TELEGRAM SUPERVISOR DISPATCH] Shift check needed: ' + reason + '. Plated output ' + cooked.toFixed(1) + ' lbs (eff. cost $' + effCost.toFixed(2) + '/lb). Verify pit trim & portioning.';
      } else {
        gateEl.textContent = 'NOMINAL • 0 LLM TOKENS';
        gateEl.className = 'gate-ok';
        alertBox.textContent = '> [15-MIN DAEMON] Shrink ' + shrink.toFixed(1) + '% inside [44%, 52%] corridor; MOXE delta ' + (inv >= 0 ? '+' : '') + inv + '% nominal. Logged silently to SQLite (0 LLM tokens spent).';
      }

      // Draw HiDPI Tufte shrink corridor bar
      var dpr = Math.min(window.devicePixelRatio || 1, 2);
      var boxStyle = getComputedStyle(posCanvas.parentElement);
      var padH = (parseFloat(boxStyle.paddingLeft) || 0) + (parseFloat(boxStyle.paddingRight) || 0);
      var rectW = Math.max(260, Math.min(700, (posCanvas.parentElement.clientWidth - padH - 2) || 680));
      var h = 155;
      posCanvas.style.width = '100%';
      posCanvas.style.height = 'auto';
      posCanvas.width = Math.round(rectW * dpr);
      posCanvas.height = Math.round(h * dpr);
      var ctx = posCanvas.getContext('2d');
      ctx.scale(dpr, dpr);
      ctx.clearRect(0, 0, rectW, h);

      var padL = 42, padR = 24, trackW = rectW - padL - padR, y = 78;
      var toX = function (v) { return padL + ((v - 36) / (62 - 36)) * trackW; };

      // Background rail
      ctx.fillStyle = '#F3EFE7';
      ctx.fillRect(padL, y - 20, trackW, 40);
      // 44-52% expected corridor
      ctx.fillStyle = '#DFD8CC';
      ctx.fillRect(toX(44), y - 20, toX(52) - toX(44), 40);
      ctx.strokeStyle = '#1B1A19';
      ctx.lineWidth = 1;
      ctx.strokeRect(toX(44), y - 20, toX(52) - toX(44), 40);

      // Axis ticks
      ctx.font = '10px "JetBrains Mono", monospace';
      ctx.fillStyle = '#5D5953';
      ctx.textAlign = 'center';
      [36, 40, 44, 48, 52, 56, 60].forEach(function (t) {
        var tx = toX(t);
        ctx.beginPath(); ctx.moveTo(tx, y + 20); ctx.lineTo(tx, y + 26); ctx.strokeStyle = '#DFD8CC'; ctx.stroke();
        ctx.fillText(t + '%', tx, y + 40);
      });
      ctx.fillStyle = '#1B1A19';
      ctx.fillText('Expected 44–52% Brisket Shrink Corridor', (toX(44) + toX(52)) / 2, y - 30);

      // Observed marker
      var ox = toX(shrink);
      ctx.strokeStyle = (shrink < 44 || shrink > 52 || llmDriftMode) ? '#943820' : '#2E7D32';
      ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(ox, y - 26); ctx.lineTo(ox, y + 24); ctx.stroke();
      ctx.fillStyle = ctx.strokeStyle;
      ctx.beginPath(); ctx.arc(ox, y, 6, 0, Math.PI * 2); ctx.fill();
      ctx.font = '500 11px "JetBrains Mono", monospace';
      ctx.fillText('Observed: ' + shrink.toFixed(1) + '%', Math.max(padL + 46, Math.min(rectW - padR - 46, ox)), y + 60);
    }

    [rawEl, shrinkEl, invEl].forEach(function (el) {
      el.addEventListener('input', function () { llmDriftMode = false; requestAnimationFrame(drawPos); });
    });
    document.addEventListener('click', function (e) {
      var btn = e.target.closest('[data-pos-preset]');
      if (!btn) return;
      document.querySelectorAll('[data-pos-preset]').forEach(function (b) { b.classList.toggle('is-active', b === btn); });
      var p = btn.getAttribute('data-pos-preset');
      llmDriftMode = false;
      if (p === 'normal') { rawEl.value = 240; shrinkEl.value = 48; invEl.value = 0; }
      else if (p === 'shrink') { rawEl.value = 240; shrinkEl.value = 57; invEl.value = 2; }
      else if (p === 'spike') { rawEl.value = 240; shrinkEl.value = 48.5; invEl.value = 18; }
      else if (p === 'hallucinate') { rawEl.value = 240; shrinkEl.value = 58; invEl.value = 14; llmDriftMode = true; }
      requestAnimationFrame(drawPos);
    });
    drawPos();
    if ('ResizeObserver' in window) new ResizeObserver(function () { requestAnimationFrame(drawPos); }).observe(posCanvas.parentElement);
  }

  /* ── 4. OpenJarvis 0-Token & 7-Day Cooldown Firewall Simulator ── */
  var jarvisLog = document.getElementById('jarvis-log');
  if (jarvisLog) {
    var jState = { naive: 0, wakes: 0, supp: 0, seenDisk: false };
    function updateJarvis(line) {
      document.getElementById('j-naive-out').textContent = jState.naive + (jState.naive === 1 ? ' call' : ' calls');
      document.getElementById('j-wakes-out').textContent = jState.wakes + (jState.wakes === 1 ? ' call' : ' calls');
      document.getElementById('j-supp-out').textContent = jState.supp + (jState.supp === 1 ? ' event' : ' events');
      var save = jState.naive === 0 ? 100 : Math.round(((jState.naive - jState.wakes) / jState.naive) * 100);
      document.getElementById('j-save-out').textContent = save + '%';
      var div = document.createElement('div');
      div.textContent = '> ' + line;
      jarvisLog.appendChild(div);
      jarvisLog.scrollTop = jarvisLog.scrollHeight;
    }
    document.addEventListener('click', function (e) {
      var btn = e.target.closest('[data-jarvis-event]');
      if (!btn) return;
      var ev = btn.getAttribute('data-jarvis-event');
      if (ev === 'reset') {
        jState = { naive: 0, wakes: 0, supp: 0, seenDisk: false };
        jarvisLog.innerHTML = '';
        updateJarvis('State reset. SQLite cooldown table cleared.');
      } else if (ev === 'nominal') {
        jState.naive++;
        updateJarvis('[NOMINAL] 15-min Python/SQL poll OK -> Logged & slept. 0 LLM tokens spent.');
      } else if (ev === 'disk') {
        jState.naive++; jState.wakes++; jState.seenDisk = true;
        updateJarvis('[BREACH] disk_pct=91% hash NOT in 7-day SQLite window -> Deterministic facts -> Dr. Cox alert sent (1 call).');
      } else if (ev === 'disk_dup') {
        jState.naive++;
        if (jState.seenDisk) {
          jState.supp++;
          updateJarvis('[SUPPRESSED] disk_pct=91% duplicate hash found inside 168h cooldown -> Alarm fatigue prevented (0 calls).');
        } else {
          jState.wakes++; jState.seenDisk = true;
          updateJarvis('[BREACH] No prior disk alert in cooldown window -> Dispatched & inserted 7-day hash (1 call).');
        }
      } else if (ev === 'router429') {
        jState.naive++; jState.wakes++;
        updateJarvis('[FAILOVER] Endpoint A returned HTTP 429 -> backoff 1.4s + jitter -> Endpoint B succeeded cleanly (1 call).');
      }
    });
  }

  /* ── 5. Jessie Colors Geometry Canvas Demo (+0.55px Bezier Shift & EDT Pole) ── */
  var cvCanvas = document.getElementById('canvas-jessie-cv');
  if (cvCanvas) {
    var cvState = { seam: true, edt: true };
    function drawCv() {
      var dpr = Math.min(window.devicePixelRatio || 1, 2);
      var styleW = cvCanvas.parentElement.clientWidth;
      var w = Math.max(260, Math.min(700, styleW > 0 ? styleW - 2 : 440));
      var h = 230;
      cvCanvas.style.width = '100%';
      cvCanvas.style.height = 'auto';
      cvCanvas.width = Math.round(w * dpr);
      cvCanvas.height = Math.round(h * dpr);
      var ctx = cvCanvas.getContext('2d');
      ctx.scale(dpr, dpr);
      ctx.fillStyle = '#FBF9F5';
      ctx.fillRect(0, 0, w, h);

      var cx = w * 0.5, cy = h * 0.54;
      // Draw two adjacent regions: outer crescent + inner facet
      var pad = cvState.seam ? 1.8 : -1.2; // exaggerated visual representation of +0.55px closure vs AA crack
      // Left region (sage stone)
      ctx.fillStyle = '#C9CFC4';
      ctx.beginPath();
      ctx.arc(cx, cy, 78, Math.PI * 0.15, Math.PI * 1.45, false);
      ctx.arc(cx + 26, cy - 10, 48, Math.PI * 1.35, Math.PI * 0.25, true);
      ctx.closePath();
      ctx.fill();
      if (cvState.seam) { ctx.strokeStyle = '#C9CFC4'; ctx.lineWidth = pad * 1.5; ctx.stroke(); }

      // Neighbor region (terracotta)
      ctx.fillStyle = '#B86A52';
      ctx.beginPath();
      ctx.arc(cx + 26, cy - 10, 48 - (cvState.seam ? 0 : 1.5), 0, Math.PI * 2);
      ctx.fill();

      // Subtle hairline contour outlines
      ctx.strokeStyle = '#1B1A19';
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.arc(cx, cy, 78, Math.PI * 0.15, Math.PI * 1.45, false);
      ctx.stroke();

      // White hairline crack indicator when seam closure OFF
      if (!cvState.seam) {
        ctx.strokeStyle = '#FFFFFF';
        ctx.lineWidth = 2.5;
        ctx.beginPath();
        ctx.arc(cx + 26, cy - 10, 48, Math.PI * 0.25, Math.PI * 1.35, false);
        ctx.stroke();
      }

      // Label Badge: EDT Pole (deep inside crescent) vs Naive Centroid (lands on boundary!)
      var bx = cvState.edt ? cx - 44 : cx - 10;
      var by = cvState.edt ? cy + 8 : cy - 36;
      if (cvState.edt) {
        ctx.strokeStyle = '#1B1A19';
        ctx.setLineDash([3, 3]);
        ctx.beginPath(); ctx.arc(bx, by, 21, 0, Math.PI * 2); ctx.stroke();
        ctx.setLineDash([]);
      }
      ctx.fillStyle = cvState.edt ? '#1B1A19' : '#943820';
      ctx.beginPath(); ctx.arc(bx, by, 12, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = '#FBF9F5';
      ctx.font = '600 10px "JetBrains Mono", monospace';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText('14', bx, by);

      ctx.fillStyle = '#5D5953';
      ctx.font = '10px "JetBrains Mono", monospace';
      ctx.fillText(cvState.edt ? 'EDT max-inscribed pole' : 'Naive centroid (hits boundary!)', cx, h - 14);

      document.getElementById('cv-seam-out').textContent = cvState.seam ? 'CLOSED (+0.55px)' : 'AA SEAM CRACK VISIBLE';
      document.getElementById('cv-seam-out').className = cvState.seam ? 'gate-ok' : 'gate-alert';
      document.getElementById('cv-edt-out').textContent = cvState.edt ? 'EDT MAX-INSCRIBED' : 'CENTROID (MISPLACED)';
    }

    document.addEventListener('click', function (e) {
      var btn = e.target.closest('[data-cv-toggle]');
      if (!btn) return;
      var mode = btn.getAttribute('data-cv-toggle');
      if (mode === 'raw') { cvState.seam = false; cvState.edt = false; }
      else if (mode === 'seam') { cvState.seam = !cvState.seam; }
      else if (mode === 'edt') { cvState.edt = !cvState.edt; }
      var seamBtn = document.querySelector('[data-cv-toggle="seam"]');
      seamBtn.classList.toggle('is-active', cvState.seam);
      seamBtn.setAttribute('aria-pressed', cvState.seam ? 'true' : 'false');
      seamBtn.textContent = 'Outward Shift: +0.55px (' + (cvState.seam ? 'ON' : 'OFF') + ')';
      var edtBtn = document.querySelector('[data-cv-toggle="edt"]');
      edtBtn.classList.toggle('is-active', cvState.edt);
      edtBtn.setAttribute('aria-pressed', cvState.edt ? 'true' : 'false');
      edtBtn.textContent = 'Badge Anchor: ' + (cvState.edt ? 'EDT Pole' : 'Naive Centroid');
      requestAnimationFrame(drawCv);
    });
    drawCv();
    if ('ResizeObserver' in window) new ResizeObserver(function () { requestAnimationFrame(drawCv); }).observe(cvCanvas.parentElement);
  }

  /* ── 6. CareerScout Multi-Lane ATS Router Tracer ── */
  var scoutBox = document.getElementById('scout-trace');
  if (scoutBox) {
    var TRACES = {
      workday: '1. Target fingerprinted -> Workday CXS signature matched.\n2. Lane selected: Direct reverse-engineered JSON POST (skips headless browser).\n3. Output: 42 roles parsed in 0.4s -> job-ID SHA hash dedup -> 3 new deltas written.',
      greenhouse: '1. Target fingerprinted -> Public structured JSON board detected.\n2. Lane selected: Direct HTTP GET JSON lane.\n3. Output: Canonical role schema normalized -> FastAPI index updated.',
      spa: '1. Target fingerprinted -> Bespoke JS-heavy SPA (no JSON API exposed).\n2. Lane selected: Parametric local Firecrawl headless fallback.\n3. Output: DOM extracted -> schema validated -> idempotent dedup store.',
      soft200: '1. HTTP 200 OK received, BUT required job-title keys missing & word_count < 40.\n2. Guardrail triggered: Soft-200 error page rejected!\n3. Last known good employer snapshot preserved cleanly; zero silent corruption.'
    };
    function setScout(lane) {
      scoutBox.textContent = TRACES[lane] || TRACES.workday;
      document.querySelectorAll('[data-scout-lane]').forEach(function (b) {
        b.classList.toggle('is-active', b.getAttribute('data-scout-lane') === lane);
      });
    }
    setScout('workday');
    document.addEventListener('click', function (e) {
      var btn = e.target.closest('[data-scout-lane]');
      if (btn) setScout(btn.getAttribute('data-scout-lane'));
    });
  }
})();
