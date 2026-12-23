/* Zero-build editorial interactivity for allen.tools (deferred ES5/ES6, zero deps, accessible). */
(function () {
  'use strict';

  var prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var live = document.getElementById('copy-live-status');
  function announce(msg) {
    if (live) {
      live.textContent = '';
      setTimeout(function () { live.textContent = msg; }, 20);
    }
  }

  function copyText(text, onDone) {
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(onDone).catch(function () { fallbackCopy(text, onDone); });
    } else {
      fallbackCopy(text, onDone);
    }
  }
  function fallbackCopy(text, onDone) {
    var el = document.createElement('textarea');
    el.value = text;
    el.setAttribute('readonly', '');
    el.style.position = 'fixed';
    el.style.top = '0';
    el.style.left = '-9999px';
    document.body.appendChild(el);
    el.select();
    try { document.execCommand('copy'); } catch (e) {}
    document.body.removeChild(el);
    onDone();
  }

  var FORWARD_BRIEF = [
    'Allen Christopher Tools — Principal Data Scientist & Agentic Systems Architect',
    'Location: Jacksonville, FL (US Eastern, Remote US) | Email: mr@allen.tools | Web: https://allen.tools',
    '• Hospitality POS/COGS Platform: Deterministic Python yield depletion (44-52% brisket shrink) + MOXE COGS reconciliation + 0-token nominal telemetry.',
    '• OpenJarvis Multi-Agent Harness: Air-gapped local router (~670 MB VRAM on 4 GB GPU), 7-day SQLite cooldown, 76/76 passing tests.',
    '• Jessie Colors CV & CareerScout: CIE-LAB/+0.55px Bezier + EDT geometry; 140+ employer Workday CXS JSON/Firecrawl engine.',
    'PDF CV: https://allen.tools/assets/downloads/Allen_Tools_Resume.pdf | GitHub: https://github.com/kayfay'
  ].join('\n');

  /* Event-delegated clicks for copy, print, brief, palette, writing filter */
  document.addEventListener('click', function (e) {
    var emailBtn = e.target.closest('[data-copy-email]');
    if (emailBtn) {
      var email = emailBtn.getAttribute('data-copy-email');
      var tag = emailBtn.querySelector('.copy-tag') || emailBtn;
      var orig = tag.textContent;
      copyText(email, function () {
        tag.textContent = 'Copied ✓';
        emailBtn.classList.add('is-copied');
        announce('Copied ' + email + ' to clipboard');
        setTimeout(function () {
          tag.textContent = orig;
          emailBtn.classList.remove('is-copied');
        }, 2200);
      });
      return;
    }

    var fwdBtn = e.target.closest('[data-copy-forward]');
    if (fwdBtn) {
      var origF = fwdBtn.textContent;
      copyText(FORWARD_BRIEF, function () {
        fwdBtn.textContent = 'Brief Copied ✓';
        announce('Copied 5-line recruiter forward brief to clipboard');
        setTimeout(function () { fwdBtn.textContent = origF; }, 2400);
      });
      return;
    }

    var linkBtn = e.target.closest('[data-copy-link]');
    if (linkBtn) {
      var origL = linkBtn.textContent;
      copyText(window.location.href, function () {
        linkBtn.textContent = 'Link Copied ✓';
        announce('Copied page URL to clipboard');
        setTimeout(function () { linkBtn.textContent = origL; }, 2200);
      });
      return;
    }

    var printBtn = e.target.closest('[data-print-page]');
    if (printBtn) {
      window.print();
      return;
    }

    var copyTxtBtn = e.target.closest('[data-copy-resume-txt]');
    if (copyTxtBtn) {
      var origT = copyTxtBtn.textContent;
      fetch('/assets/downloads/Allen_Tools_Resume.txt')
        .then(function (r) { return r.text(); })
        .then(function (txt) {
          copyText(txt, function () {
            copyTxtBtn.textContent = 'TXT Copied ✓';
            announce('Copied plain-text ATS resume to clipboard');
            setTimeout(function () { copyTxtBtn.textContent = origT; }, 2200);
          });
        })
        .catch(function () {});
      return;
    }

    var lensBtn = e.target.closest('[data-lens]');
    if (lensBtn) {
      applyLens(lensBtn.getAttribute('data-lens'), true);
      return;
    }

    var skillBtn = e.target.closest('[data-skill-filter]');
    if (skillBtn) {
      applySkillFilter(skillBtn.getAttribute('data-skill-filter'));
      return;
    }

    var wBtn = e.target.closest('[data-writing-filter]');
    if (wBtn) {
      var topic = wBtn.getAttribute('data-writing-filter');
      document.querySelectorAll('[data-writing-filter]').forEach(function (b) { b.classList.toggle('is-active', b === wBtn); });
      document.querySelectorAll('.writing-card').forEach(function (card) {
        card.hidden = !(topic === 'all' || card.getAttribute('data-topic') === topic);
      });
      return;
    }

    var rBtn = e.target.closest('[data-resume-view]');
    if (rBtn) {
      var view = rBtn.getAttribute('data-resume-view');
      document.querySelectorAll('[data-resume-view]').forEach(function (b) {
        var active = b === rBtn;
        b.classList.toggle('is-active', active);
        b.setAttribute('aria-selected', active ? 'true' : 'false');
      });
      var ed = document.getElementById('resume-editorial-view');
      var ats = document.getElementById('resume-ats-preview');
      if (ed && ats) {
        if (view === 'ats') {
          ed.hidden = true;
          ats.hidden = false;
          if (!ats.textContent.trim()) {
            fetch('/assets/downloads/Allen_Tools_Resume.txt')
              .then(function (r) { return r.text(); })
              .then(function (t) { ats.textContent = t; });
          }
        } else {
          ed.hidden = false;
          ats.hidden = true;
        }
      }
      return;
    }

    var openPal = e.target.closest('[data-open-palette]');
    if (openPal) { openPalette(); return; }
    var closePal = e.target.closest('[data-close-palette]');
    if (closePal) { closePalette(); return; }
  });

  /* Role-Lens Switcher (supports URL hash #lens=hm etc.) */
  var LENS_NOTES = {
    all: 'Showing full Principal Data Scientist & Agentic Systems evidence across all 4 production architectures.',
    recruiter: 'Recruiter 10s lens active: highlighting title level, enterprise tenure (Kemper, FL Blue, Mercedes-Benz), and ATS CV downloads.',
    hm: 'Hiring Manager lens active: emphasizing business ROI (0-token telemetry, 44-52% yield control), trade-offs, and ownership scope.',
    staff: 'Staff / Dev Panel lens active: emphasizing deterministic PAL boundaries, 76/76 passing tests, MathML formulations, and interactive proof sims.',
    advisory: 'Advisory Executive lens active: emphasizing rapid diagnostic clarity, NDA hygiene, unit economics, and 1-2 wk / 4-8 wk sprints.'
  };
  function applyLens(lens, updateHash) {
    if (!LENS_NOTES[lens]) lens = 'all';
    document.querySelectorAll('[data-lens]').forEach(function (b) {
      var active = b.getAttribute('data-lens') === lens;
      b.classList.toggle('is-active', active);
      b.setAttribute('aria-selected', active ? 'true' : 'false');
    });
    var sum = document.getElementById('lens-summary');
    if (sum) sum.textContent = LENS_NOTES[lens];
    document.body.setAttribute('data-active-lens', lens);
    document.querySelectorAll('[data-lens-tags]').forEach(function (el) {
      if (lens === 'all') {
        el.classList.remove('is-dimmed', 'is-emphasized');
      } else {
        var tags = (el.getAttribute('data-lens-tags') || '').split(/\s+/);
        var match = tags.indexOf(lens) >= 0;
        el.classList.toggle('is-emphasized', match);
        el.classList.toggle('is-dimmed', !match);
      }
    });
    if (updateHash && history.replaceState) {
      history.replaceState(null, '', lens === 'all' ? location.pathname : '#lens=' + lens);
    }
    announce(LENS_NOTES[lens]);
  }
  var mLens = location.hash.match(/lens=([a-z]+)/);
  if (mLens) applyLens(mLens[1], false);

  /* Skill-to-Proof Matrix cross-filter */
  function applySkillFilter(skill) {
    document.querySelectorAll('[data-skill-filter]').forEach(function (b) {
      var active = b.getAttribute('data-skill-filter') === skill;
      b.classList.toggle('is-active', active);
      b.setAttribute('aria-pressed', active ? 'true' : 'false');
    });
    document.querySelectorAll('[data-skill-row]').forEach(function (row) {
      var match = skill === 'all' || (row.getAttribute('data-skill-row') || '').split(/\s+/).indexOf(skill) >= 0;
      row.classList.toggle('is-dimmed', !match);
    });
    document.querySelectorAll('.case-study').forEach(function (card) {
      var match = skill === 'all' || (card.getAttribute('data-skills') || '').split(/\s+/).indexOf(skill) >= 0;
      card.classList.toggle('is-dimmed', !match);
      card.classList.toggle('is-emphasized', skill !== 'all' && match);
    });
  }

  /* Quick-Jump Command Palette (<dialog>) */
  var PALETTE_ITEMS = [
    { t: 'Executive Positioning & Proof Bar', u: '/#positioning', k: 'hero home bio summary' },
    { t: 'Competency Triad & Skill Matrix', u: '/#competencies', k: 'skills pal mcp ears sdd' },
    { t: 'Case 01: Hospitality POS/COGS + PAL Demo', u: '/projects/hospitality-pos-intelligence', k: 'brisket moxe yield cogs clover telegram python demo' },
    { t: 'Case 02: OpenJarvis Harness + Cooldown Sim', u: '/projects/openjarvis-agent-harness', k: 'vram llama-swap fts5 sqlite 0-token 76 tests cox demo' },
    { t: 'Case 03: Jessie Colors Vision + Canvas Demo', u: '/projects/jessie-colors-vision-pipeline', k: 'cie-lab bezier 0.55px edt android vision geometry demo' },
    { t: 'Case 04: CareerScout ATS Engine + Tracer', u: '/projects/careerscout-employer-intelligence', k: 'workday cxs firecrawl fastapi 140 employers ats demo' },
    { t: 'JD-to-Proof Client-Side Matcher', u: '/#proof-matcher', k: 'job description match keywords recruiter' },
    { t: 'Career Timeline & Experience History', u: '/#history', k: 'kemper florida blue mercedes bestbuy education usf ju' },
    { t: 'Web CV & ATS Downloads (PDF / TXT / JSON)', u: '/resume', k: 'resume download pdf txt json ats' },
    { t: 'Architecture Notes & Writing Hub (5 Notes)', u: '/writing', k: 'essays blog adr sdd pal vram monte carlo' },
    { t: 'Note 05: 300,000 Monte Carlo CV Simulations', u: '/writing/cv-monte-carlo-optimization', k: 'simulation monte carlo 500 recommendations hr psychology' },
    { t: 'Contact & Engagement Router', u: '/contact', k: 'email advisory full-time inquiry mr@allen.tools' }
  ];
  var dialog = document.getElementById('cmd-palette');
  var cmdInput = document.getElementById('cmd-input');
  var cmdResults = document.getElementById('cmd-results');
  var lastTrigger = null;

  function renderPalette(q) {
    if (!cmdResults) return;
    var needle = (q || '').trim().toLowerCase();
    var hits = PALETTE_ITEMS.filter(function (it) {
      return !needle || it.t.toLowerCase().indexOf(needle) >= 0 || it.k.indexOf(needle) >= 0;
    });
    cmdResults.innerHTML = hits.map(function (it) {
      return '<li><a href="' + it.u + '" class="cmd-item"><span>' + it.t + '</span><span class="cmd-url">' + it.u + '</span></a></li>';
    }).join('') || '<li class="cmd-empty">No matching proof found. Try PAL, VRAM, CIE-LAB, or CV.</li>';
  }
  function openPalette() {
    if (!dialog || !dialog.showModal) return;
    lastTrigger = document.activeElement;
    renderPalette('');
    dialog.showModal();
    if (cmdInput) { cmdInput.value = ''; cmdInput.focus(); }
  }
  function closePalette() {
    if (dialog && dialog.open) {
      dialog.close();
      if (lastTrigger && lastTrigger.focus) lastTrigger.focus();
    }
  }
  if (cmdInput) cmdInput.addEventListener('input', function () { renderPalette(cmdInput.value); });
  if (dialog) {
    dialog.addEventListener('click', function (e) { if (e.target === dialog) closePalette(); });
    dialog.addEventListener('close', function () { if (lastTrigger && lastTrigger.focus) lastTrigger.focus(); });
  }
  document.addEventListener('keydown', function (e) {
    var tag = (e.target && e.target.tagName || '').toLowerCase();
    if ((e.key === '/' && tag !== 'input' && tag !== 'textarea' && tag !== 'select') || ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k')) {
      e.preventDefault();
      openPalette();
    } else if (e.key === 'Escape' && dialog && dialog.open) {
      e.preventDefault();
      closePalette();
    }
  });

  /* Mobile-only exclusive experience accordion & collapse secondary roles */
  if (window.matchMedia && window.matchMedia('(max-width: 767px)').matches) {
    document.querySelectorAll('details.exp-accordion').forEach(function (el) {
      el.setAttribute('name', 'experience-ledger');
      if (el.getAttribute('data-mobile-collapse') === 'true') el.removeAttribute('open');
    });
  }

  /* Desktop sidebar IntersectionObserver scrollspy */
  var sections = document.querySelectorAll('main section[id]');
  var navLinks = document.querySelectorAll('.sidebar-nav a[href*="#"]');
  if (sections.length && navLinks.length && 'IntersectionObserver' in window) {
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          var id = en.target.id;
          navLinks.forEach(function (a) {
            var match = a.getAttribute('href').endsWith('#' + id);
            a.classList.toggle('is-active', match);
          });
        }
      });
    }, { rootMargin: '-18% 0px -65% 0px', threshold: 0 });
    sections.forEach(function (s) { spy.observe(s); });
  }

  /* Mobile horizontal swipe indicator for 4 Case Studies */
  var track = document.querySelector('.case-swipe-track');
  if (track && 'IntersectionObserver' in window) {
    var cards = Array.prototype.slice.call(track.querySelectorAll('.case-study'));
    var counterEl = document.getElementById('case-swipe-counter');
    var obs = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting && entry.target.id) {
          var idx = cards.indexOf(entry.target);
          if (counterEl && idx >= 0) {
            counterEl.innerHTML = '0' + (idx + 1) + ' of 0' + cards.length + ' &bull; Swipe horizontally or tap a tab below';
          }
          document.querySelectorAll('[data-case-tab]').forEach(function (tab) {
            tab.classList.toggle('is-active', tab.getAttribute('data-case-tab') === entry.target.id);
          });
        }
      });
    }, { root: track, threshold: 0.6 });
    cards.forEach(function (card) { obs.observe(card); });

    document.querySelectorAll('[data-case-tab]').forEach(function (tab) {
      tab.addEventListener('click', function (e) {
        var target = document.getElementById(tab.getAttribute('data-case-tab'));
        if (!target) return;
        e.preventDefault();
        var padLeft = parseFloat(getComputedStyle(track).paddingLeft) || 0;
        track.scrollTo({
          left: Math.max(0, target.offsetLeft - track.offsetLeft - padLeft),
          behavior: prefersReduced ? 'auto' : 'smooth'
        });
      });
    });
  }
})();
