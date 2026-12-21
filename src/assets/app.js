/* 算术张量几何 · 学习地图 — interactions */
(function () {
  'use strict';

  var STORE_KEY = 'atg-progress-v1';
  var store = loadStore();

  function loadStore() {
    try {
      var raw = localStorage.getItem(STORE_KEY);
      var data = raw ? JSON.parse(raw) : {};
      if (!data.gates) data.gates = {};
      if (!data.selfChecks) data.selfChecks = {};
      if (!data.bypassed) data.bypassed = {};
      if (typeof data.freeRead !== 'boolean') data.freeRead = false;
      return data;
    } catch (e) {
      return { gates: {}, selfChecks: {}, bypassed: {}, freeRead: false };
    }
  }
  function saveStore() {
    try { localStorage.setItem(STORE_KEY, JSON.stringify(store)); } catch (e) { /* ignore */ }
  }
  function $(sel, root) { return (root || document).querySelector(sel); }
  function $all(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function on(el, ev, fn) { if (el) el.addEventListener(ev, fn); }

  function updateProgressPill() {
    var ids = $all('.nav-link[data-gate]').map(function (a) { return a.getAttribute('data-gate'); });
    var passed = ids.filter(function (id) { return !!store.gates[id]; }).length;
    $all('[data-progress-pill]').forEach(function (el) {
      el.textContent = '门禁 ' + passed + ' / ' + ids.length;
    });
    $all('[data-progress-fill]').forEach(function (el) {
      el.style.width = (ids.length ? (passed / ids.length) * 100 : 0) + '%';
    });
    $all('[data-progress-text]').forEach(function (el) {
      el.textContent = passed + ' / ' + ids.length;
    });
  }

  function applyNavStatus() {
    $all('.nav-link[data-gate]').forEach(function (a) {
      var id = a.getAttribute('data-gate');
      var passed = !!store.gates[id];
      var status = $('.nav-status', a);
      a.classList.toggle('is-passed', passed);
      if (status) status.textContent = passed ? '✓' : '○';
    });
    updateProgressPill();
  }

  function applyHomeStatus() {
    $all('[data-stage-card]').forEach(function (card) {
      var id = card.getAttribute('data-gate');
      var passed = !!store.gates[id];
      card.classList.toggle('is-passed', passed);
      var st = $('.stage-state', card);
      if (st) st.textContent = passed ? '门禁已通过' : '进入并检查';
    });
  }

  function initContinueButton() {
    var btn = $('#continueBtn');
    if (!btn) return;
    var links = $all('.nav-link[data-gate]');
    var picked = null;
    links.forEach(function (a) {
      if (store.gates[a.getAttribute('data-gate')]) picked = a;
    });
    if (!picked) {
      btn.textContent = '从第 0 章开始';
      btn.setAttribute('href', 'chapters/00-orientation.html');
      return;
    }
    var next = links.filter(function (a) { return !store.gates[a.getAttribute('data-gate')]; })[0];
    if (next) {
      btn.textContent = '继续学习：' + next.getAttribute('data-title');
      btn.setAttribute('href', next.getAttribute('href'));
    } else {
      btn.textContent = '全部门禁已通过 · 去综合验收';
      btn.setAttribute('href', btn.getAttribute('data-finish-href') || 'chapters/09-exam.html');
    }
  }

  function initSidebar() {
    var btn = $('#menuBtn');
    var sidebar = $('#sidebar');
    if (!btn || !sidebar) return;
    on(btn, 'click', function () {
      var open = document.body.classList.toggle('sidebar-open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    on(document, 'click', function (e) {
      if (!document.body.classList.contains('sidebar-open')) return;
      if (sidebar.contains(e.target) || btn.contains(e.target)) return;
      document.body.classList.remove('sidebar-open');
      btn.setAttribute('aria-expanded', 'false');
    });
  }

  function initReadingProgress() {
    var bar = $('#readingProgress');
    if (!bar) return;
    function update() {
      var doc = document.documentElement;
      var max = doc.scrollHeight - window.innerHeight;
      var p = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
      bar.style.width = (p * 100) + '%';
    }
    update();
    window.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
  }

  /* ---------- Gates ---------- */
  function markGateOptions(gate, revealAll) {
    $all('.gate-q', gate).forEach(function (q) {
      var correct = parseInt(q.getAttribute('data-answer'), 10);
      var opts = $all('.gate-opt', q);
      opts.forEach(function (opt, idx) {
        opt.classList.remove('is-correct', 'is-wrong');
        var input = $('input', opt);
        if (revealAll && idx === correct) opt.classList.add('is-correct');
      });
      if (revealAll) q.classList.add('show-why'); else q.classList.remove('show-why');
    });
  }

  function isGateUnlocked(id) {
    return !!(store.gates[id] || store.freeRead || (store.bypassed && store.bypassed[id]));
  }

  function setGatePassedUI(gate, passed, bypassed) {
    var unlocked = !!(passed || bypassed);
    gate.classList.toggle('is-passed', !!passed);
    gate.classList.toggle('is-bypassed', !passed && !!bypassed);
    document.body.classList.toggle('gate-pending', !unlocked);
    var status = $('.gate-status', gate);
    if (status) {
      status.textContent = passed ? '已通过 · 本章解锁' : (bypassed ? '已跳过 · 自由阅读中' : '待检查');
    }
    var bypassBtn = $('.gate-bypass', gate);
    if (bypassBtn) {
      if (passed) {
        bypassBtn.classList.add('hidden');
      } else {
        bypassBtn.classList.remove('hidden');
        bypassBtn.textContent = bypassed ? '恢复门禁锁定' : '跳过门禁 · 直接看正文';
      }
    }
    var result = $('.gate-result', gate);
    if (result) {
      if (passed) {
        result.className = 'gate-result ok';
        result.textContent = gate.getAttribute('data-pass-text') || '先修检查通过。';
      } else if (bypassed) {
        result.className = 'gate-result ok';
        result.textContent = '已开启自由阅读：下方正文、例题与下一页已解锁，仍可随时作答上方自测。';
      } else {
        result.className = 'gate-result';
        result.textContent = '';
      }
    }
  }

  function updateNextCard(gate, passed) {
    var id = gate.getAttribute('data-gate-id');
    var card = $('#nextCard');
    if (!card) return;
    if (card.getAttribute('data-gate-required') !== id) return;
    card.classList.toggle('is-locked', !passed);
    if (passed) {
      card.removeAttribute('aria-disabled');
      card.removeAttribute('tabindex');
      var note = $('.lock-note', card);
      if (note) note.classList.add('hidden');
      if (card.dataset.href) card.setAttribute('href', card.dataset.href);
    } else {
      card.setAttribute('aria-disabled', 'true');
      card.setAttribute('tabindex', '-1');
      var note2 = $('.lock-note', card);
      if (note2) note2.classList.remove('hidden');
    }
  }

  function initGates() {
    $all('.gate').forEach(function (gate) {
      var id = gate.getAttribute('data-gate-id');
      var checkBtn = $('.gate-check', gate);

      var bypassBtn = $('.gate-bypass', gate);
      function refreshGateState() {
        var passed = !!store.gates[id];
        var bypassed = !passed && isGateUnlocked(id);
        if (passed) {
          setGatePassedUI(gate, true, false);
          markGateOptions(gate, true);
          $all('.gate-opt input', gate).forEach(function (inp) { inp.disabled = true; });
          if (checkBtn) { checkBtn.textContent = '门禁已通过'; checkBtn.disabled = true; }
          updateNextCard(gate, true);
        } else {
          setGatePassedUI(gate, false, bypassed);
          updateNextCard(gate, bypassed);
          $all('.gate-opt input', gate).forEach(function (inp) { inp.disabled = false; });
        }
      }
      gate._refreshGateState = refreshGateState;
      refreshGateState();

      on(bypassBtn, 'click', function () {
        if (store.gates[id]) return;
        if (store.freeRead) {
          store.freeRead = false;
          delete store.bypassed[id];
          updateFreeReadButton();
        } else if (store.bypassed[id]) {
          delete store.bypassed[id];
        } else {
          store.bypassed[id] = true;
        }
        saveStore();
        refreshGateState();
        initTOC();
      });

      on(checkBtn, 'click', function () {
        if (gate.classList.contains('is-passed')) return;
        var questions = $all('.gate-q', gate);
        var wrong = 0;
        var unanswered = 0;
        questions.forEach(function (q) {
          var correct = parseInt(q.getAttribute('data-answer'), 10);
          var selected = null;
          var opts = $all('.gate-opt', q);
          opts.forEach(function (opt) {
            var inp = $('input', opt);
            if (inp.checked) selected = opts.indexOf(opt);
            opt.classList.remove('is-correct', 'is-wrong');
          });
          if (selected === null) {
            unanswered++;
            q.classList.remove('show-why');
            return;
          }
          if (selected === correct) {
            opts[selected].classList.add('is-correct');
            q.classList.add('show-why');
          } else {
            wrong++;
            opts[selected].classList.add('is-wrong');
            opts[correct].classList.add('is-correct');
            q.classList.add('show-why');
          }
        });
        var result = $('.gate-result', gate);
        if (wrong === 0 && unanswered === 0) {
          store.gates[id] = { at: new Date().toISOString() };
          saveStore();
          setGatePassedUI(gate, true, false);
          $all('.gate-opt input', gate).forEach(function (inp) { inp.disabled = true; });
          if (checkBtn) { checkBtn.textContent = '门禁已通过'; checkBtn.disabled = true; }
          updateNextCard(gate, true);
          applyNavStatus(); applyHomeStatus(); initContinueButton(); initTOC();
          var next = $('#nextCard');
          if (next && !next.classList.contains('is-locked')) next.classList.add('just-unlocked');
        } else {
          result.className = 'gate-result bad';
          var parts = [];
          if (wrong) parts.push(wrong + ' 题选错');
          if (unanswered) parts.push(unanswered + ' 题未作答');
          result.textContent = parts.join('，') + '。已标出正确选项和原因；请先回补对应先修内容，再重新检查。';
          var review = $('.gate-review', gate);
          if (review) review.open = true;
          gate.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        }
      });

    });
  }

  /* ---------- Example self-checks ---------- */
  function initSelfChecks() {
    $all('input[data-self-check]').forEach(function (inp) {
      var key = inp.getAttribute('data-self-check');
      var card = inp.closest('.example-card');
      var label = inp.closest('.self-check');
      if (store.selfChecks[key]) {
        inp.checked = true;
        if (card) card.classList.add('is-done');
        if (label) label.classList.add('is-done');
      }
      on(inp, 'change', function () {
        if (inp.checked) store.selfChecks[key] = true; else delete store.selfChecks[key];
        saveStore();
        if (card) card.classList.toggle('is-done', inp.checked);
        if (label) label.classList.toggle('is-done', inp.checked);
      });
    });
  }

  /* ---------- TOC ---------- */
  var tocScrollBound = false;
  var tocUpdateFn = null;
  function initTOC() {
    var tocNav = $('#tocNav');
    var toc = $('#toc');
    if (!tocNav || !toc) return;
    if (document.body.classList.contains('gate-pending')) {
      tocNav.innerHTML = '';
      $('.chapter-layout') && $('.chapter-layout').classList.remove('has-toc');
      return;
    }
    var body = $('.chapter-body') || $('.home-body');
    if (!body) return;
    var heads = $all('h2, h3', body).filter(function (h) {
      return !h.closest('details') && h.id;
    });
    var exSec = $('#examples');
    if (exSec && !document.body.classList.contains('gate-pending')) {
      heads.push(exSec);
    }
    if (heads.length < 2) return;
    $('.chapter-layout') && $('.chapter-layout').classList.add('has-toc');
    tocNav.innerHTML = '';
    heads.forEach(function (h) {
      var a = document.createElement('a');
      a.href = '#' + h.id;
      var custom = h.getAttribute('data-toc');
      if (h.id === 'examples') {
        a.textContent = '例题与参考答案';
      } else if (custom) {
        a.textContent = custom;
      } else {
        var clone = h.cloneNode(true);
        $all('.h2-num, .h3-num', clone).forEach(function (el) { el.remove(); });
        if (clone.querySelector('mjx-container') || /\\\(|\\\[/.test(clone.innerHTML)) {
          a.innerHTML = clone.innerHTML.trim();
        } else {
          a.textContent = clone.textContent.replace(/^\s*\d+[A-Za-z]?(?:\.\d+)*\s*/, '').trim();
        }
      }
      if (h.tagName === 'H3') a.className = 'toc-h3';
      tocNav.appendChild(a);
    });
    if (window.MathJax && typeof window.MathJax.typesetPromise === 'function') {
      window.MathJax.typesetPromise([tocNav]).catch(function () {});
    }
    var links = $all('a', tocNav);
    var targets = heads;
    tocUpdateFn = function () {
      var pos = window.scrollY + 110;
      var current = 0;
      targets.forEach(function (h, i) { if (h.offsetTop <= pos) current = i; });
      links.forEach(function (a, i) { a.classList.toggle('is-current', i === current); });
    };
    tocUpdateFn();
    if (!tocScrollBound) {
      tocScrollBound = true;
      window.addEventListener('scroll', function () { if (tocUpdateFn) tocUpdateFn(); }, { passive: true });
    }
  }

  /* ---------- Widget: mean width ---------- */
  function initMeanWidth() {
    var svg = $('#mw-svg');
    if (!svg || !window.SVGGraphicsElement) return;
    var input = $('#mw-angle');
    var out = $('#mw-angle-out');
    var readout = $('#mw-readout');
    var NS = 'http://www.w3.org/2000/svg';
    // Irregular convex polygon in math coordinates.
    var pts = [[-2.2, -0.9], [-0.7, -1.65], [1.65, -1.1], [2.25, 0.45], [0.55, 1.65], [-1.8, 1.15]];
    var cx = 360, cy = 185, scale = 70;
    function toSvg(p) { return [cx + p[0] * scale, cy - p[1] * scale]; }
    function el(name, attrs) {
      var e = document.createElementNS(NS, name);
      Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
      return e;
    }
    // Exact half-perimeter and mean width over 180 samples.
    var per = 0;
    for (var i = 0; i < pts.length; i++) {
      var a = pts[i], b = pts[(i + 1) % pts.length];
      per += Math.hypot(a[0] - b[0], a[1] - b[1]);
    }
    var halfPer = per / 2;
    function widthAt(deg) {
      var t = deg * Math.PI / 180;
      var n = [Math.cos(t), Math.sin(t)];
      var vals = pts.map(function (p) { return p[0] * n[0] + p[1] * n[1]; });
      return Math.max.apply(null, vals) - Math.min.apply(null, vals);
    }
    var samples = 360, sum = 0;
    for (var k = 0; k < samples; k++) sum += widthAt(k * 180 / samples);
    var Wsample = (Math.PI / 2) * (sum / samples);

    var staticG = el('g', {});
    // soft background grid
    for (var gx = 60; gx < 720; gx += 60) staticG.appendChild(el('line', { x1: gx, y1: 0, x2: gx, y2: 370, class: 'grid' }));
    for (var gy = 40; gy < 370; gy += 60) staticG.appendChild(el('line', { x1: 0, y1: gy, x2: 720, y2: gy, class: 'grid' }));
    // polygon
    var polyPts = pts.map(function (p) { return toSvg(p).join(','); }).join(' ');
    staticG.appendChild(el('polygon', { points: polyPts, class: 'fill-teal wire-teal', 'stroke-width': 2.4 }));
    pts.forEach(function (p, idx) {
      var s = toSvg(p);
      staticG.appendChild(el('circle', { cx: s[0], cy: s[1], r: 5, class: 'dot-teal' }));
      var lab = el('text', { x: s[0] + 8, y: s[1] - 8, class: 'lbl-sm', style: 'fill:#0b5954' });
      lab.textContent = String.fromCharCode(65 + idx);
      staticG.appendChild(lab);
    });
    svg.appendChild(staticG);

    var dynamicG = el('g', {});
    var band = el('polygon', { class: 'fill-warm', opacity: .72 });
    var axis = el('line', { class: 'wire-gold', 'stroke-width': 2, opacity: .85 });
    var lmin = el('line', { class: 'wire-accent dash', 'stroke-width': 2.2 });
    var lmax = el('line', { class: 'wire-accent dash', 'stroke-width': 2.2 });
    var tmin = el('text', { class: 'lbl-sm', style: 'fill:#b63d1c' });
    var tmax = el('text', { class: 'lbl-sm', style: 'fill:#b63d1c' });
    dynamicG.appendChild(band); dynamicG.appendChild(axis); dynamicG.appendChild(lmin); dynamicG.appendChild(lmax); dynamicG.appendChild(tmin); dynamicG.appendChild(tmax);
    svg.appendChild(dynamicG);

    function update() {
      var deg = Number(input.value);
      var t = deg * Math.PI / 180;
      var n = [Math.cos(t), Math.sin(t)];
      var pdir = [-Math.sin(t), Math.cos(t)];
      var vals = pts.map(function (p) { return p[0] * n[0] + p[1] * n[1]; });
      var mn = Math.min.apply(null, vals), mx = Math.max.apply(null, vals);
      var w = mx - mn;
      var L = 330;
      // Axis line through center in SVG coords.
      var ns = [n[0], -n[1]], ps = [pdir[0], -pdir[1]];
      axis.setAttribute('x1', cx - ns[0] * L); axis.setAttribute('y1', cy - ns[1] * L);
      axis.setAttribute('x2', cx + ns[0] * L); axis.setAttribute('y2', cy + ns[1] * L);

      function bandLine(mu, lineEl, textEl, label) {
        var base = [cx + ns[0] * mu * scale, cy + ns[1] * mu * scale];
        var x1 = base[0] - ps[0] * L, y1 = base[1] - ps[1] * L;
        var x2 = base[0] + ps[0] * L, y2 = base[1] + ps[1] * L;
        lineEl.setAttribute('x1', x1); lineEl.setAttribute('y1', y1);
        lineEl.setAttribute('x2', x2); lineEl.setAttribute('y2', y2);
        var tx = base[0] + ps[0] * (L - 28), ty = base[1] + ps[1] * (L - 28);
        textEl.setAttribute('x', tx + 6); textEl.setAttribute('y', ty - 4);
        textEl.textContent = label;
        return [x1, y1, x2, y2];
      }
      bandLine(mn, lmin, tmin, 'min');
      bandLine(mx, lmax, tmax, 'max');
      // Shaded strip between min/max lines:
      var b1 = [cx + ns[0] * mn * scale - ps[0] * L, cy + ns[1] * mn * scale - ps[1] * L];
      var b2 = [cx + ns[0] * mn * scale + ps[0] * L, cy + ns[1] * mn * scale + ps[1] * L];
      var b3 = [cx + ns[0] * mx * scale + ps[0] * L, cy + ns[1] * mx * scale + ps[1] * L];
      var b4 = [cx + ns[0] * mx * scale - ps[0] * L, cy + ns[1] * mx * scale - ps[1] * L];
      band.setAttribute('points', [b1, b2, b3, b4].map(function (p) { return p.join(','); }).join(' '));

      out.textContent = deg + '°';
      readout.innerHTML =
        '<span class="readout-pill">当前投影宽度 w(θ) <b>' + w.toFixed(3) + '</b></span>' +
        '<span class="readout-pill">采样归一化均宽 W <b>' + Wsample.toFixed(3) + '</b></span>' +
        '<span class="readout-pill">半周长（精确）<b>' + halfPer.toFixed(3) + '</b></span>';
    }
    on(input, 'input', update);
    update();
  }

  /* ---------- Widget: product formula over Q ---------- */
  function initProductFormula() {
    var root = $('#productFormulaWidget');
    if (!root) return;
    var numEl = $('#pf-num'), denEl = $('#pf-den'), runBtn = $('#pf-run'), barsEl = $('#pf-bars'), resEl = $('#pf-result');
    function gcd(a, b) {
      while (b) { var t = a % b; a = b; b = t; }
      return a;
    }
    function factorize(n) {
      var f = {};
      while (n % 2 === 0) { f[2] = (f[2] || 0) + 1; n /= 2; }
      var d = 3;
      while (d * d <= n) {
        while (n % d === 0) { f[d] = (f[d] || 0) + 1; n /= d; }
        d += 2;
      }
      if (n > 1) f[n] = (f[n] || 0) + 1;
      return f;
    }
    function run() {
      var num = parseInt(numEl.value, 10), den = parseInt(denEl.value, 10);
      if (!isFinite(num) || !isFinite(den) || num <= 0 || den <= 0 || num > 1e12 || den > 1e12) {
        resEl.innerHTML = '<span class="pf-error">请输入两个正整数（建议不超过 10¹²），分母不能为 0。</span>';
        barsEl.innerHTML = ''; return;
      }
      var g = gcd(num, den);
      num /= g; den /= g;
      var fn = factorize(num), fd = factorize(den);
      var primes = {};
      Object.keys(fn).forEach(function (p) { primes[p] = (primes[p] || 0) + fn[p]; });
      Object.keys(fd).forEach(function (p) { primes[p] = (primes[p] || 0) - fd[p]; });
      var rows = [];
      var lnInf = Math.log(num / den);
      rows.push({ place: '∞', absText: num + (den === 1 ? '' : '/' + den), log: lnInf });
      Object.keys(primes).map(Number).sort(function (a, b) { return a - b; }).forEach(function (p) {
        var e = primes[p];
        if (!e) return;
        var abs;
        if (e > 0) abs = '1/' + (e === 1 ? p : p + '^' + e);
        else abs = (e === -1 ? p : p + '^' + (-e));
        rows.push({ place: 'p = ' + p, absText: abs, log: -e * Math.log(p) });
      });
      var maxAbs = Math.max.apply(null, rows.map(function (r) { return Math.abs(r.log); }).concat([1]));
      barsEl.innerHTML = '';
      var total = 0;
      rows.forEach(function (r) {
        total += r.log;
        var w = Math.min(49, Math.abs(r.log) / maxAbs * 49);
        var row = document.createElement('div');
        row.className = 'pf-row';
        var sign = r.log >= 0 ? '+' : '−';
        row.innerHTML = '<div class="pf-place">' + r.place + '</div>' +
          '<div class="pf-track"><span class="pf-zero"></span><div class="pf-bar ' + (r.log >= 0 ? 'pos' : 'neg') + '" style="width:' + w.toFixed(2) + '%"></div></div>' +
          '<div class="pf-val">|x|<sub>' + (r.place === '∞' ? '∞' : r.place.replace('p = ', '')) + '</sub> = ' + r.absText + ' · log = ' + sign + Math.abs(r.log).toFixed(3) + '</div>';
        barsEl.appendChild(row);
      });
      var ok = Math.abs(total) < 1e-9;
      resEl.innerHTML = '所有位的局部对数之和 = <b>' + (Math.abs(total) < 5e-7 ? '0.000000' : total.toFixed(6)) + '</b>' +
        (ok ? '，因此局部绝对值的乘积恰好等于 1。这就是有理数域上的乘积公式。' : '（数值误差；数学上应精确为 0）。');
    }
    on(runBtn, 'click', run);
    on(numEl, 'keydown', function (e) { if (e.key === 'Enter') run(); });
    on(denEl, 'keydown', function (e) { if (e.key === 'Enter') run(); });
    run();
  }

  /* ---------- Widget: rank bound with two errors ---------- */
  function initRankBound() {
    var root = $('#rankBoundWidget');
    if (!root) return;
    var rEl = $('#rb-r'), bEl = $('#rb-b'), qEl = $('#rb-q'), eEl = $('#rb-eps'), outEl = $('#rb-readout');
    function run() {
      var r = Number(rEl.value), b = Number(bEl.value), q = Number(qEl.value), eps = Number(eEl.value);
      var err = '';
      if (!(r >= 1)) err = 'r 必须 ≥ 1';
      if (!(q >= 1)) err = 'q 必须 ≥ 1';
      if (!(b >= 0)) err = 'b 必须 ≥ 0';
      if (!(eps >= 0 && eps < 1)) err = 'ε 必须满足 0 ≤ ε < 1';
      if (err) { outEl.innerHTML = '<span class="pf-error">' + err + '</span>'; return; }
      var logTerm = Math.log2(1 + eps / Math.sqrt(1 - eps * eps));
      var factor = Math.max(0, q - logTerm);
      var bound = (1 - eps * eps) * r * factor / (q + b);
      var ceilR = Math.ceil(bound - 1e-12);
      var beta = b / (b + q);
      outEl.innerHTML =
        '<span class="readout-pill">log₂(1 + ε/√(1−ε²)) <b>' + logTerm.toFixed(3) + '</b></span>' +
        '<span class="readout-pill">β = b/(b+q) <b>' + beta.toFixed(3) + '</b></span>' +
        '<span class="readout-pill">秩下界 R ≥ <b>' + bound.toFixed(3) + '</b></span>' +
        '<span class="readout-pill">R 为整数 ⇒ R ≥ <b>' + ceilR + '</b></span>';
      $all('.rb-r-out', root).forEach(function (el) { el.textContent = r; });
      $all('.rb-b-out', root).forEach(function (el) { el.textContent = b; });
      $all('.rb-q-out', root).forEach(function (el) { el.textContent = q; });
      $all('.rb-e-out', root).forEach(function (el) { el.textContent = eps.toFixed(2); });
    }
    [rEl, bEl, qEl, eEl].forEach(function (el) { on(el, 'input', run); });
    run();
  }

  function initPrintDetails() {
    var openedForPrint = [];
    window.addEventListener('beforeprint', function () {
      openedForPrint = [];
      $all('details.solution').forEach(function (d) {
        if (!d.open) { d.open = true; openedForPrint.push(d); }
      });
    });
    window.addEventListener('afterprint', function () {
      openedForPrint.forEach(function (d) { d.open = false; });
      openedForPrint = [];
    });
  }

  function init() {
    initSidebar();
    initReadingProgress();
    function updateFreeReadButton() {
    var btn = $('#freeReadBtn');
    if (!btn) return;
    var active = !!store.freeRead;
    btn.classList.toggle('is-active', active);
    btn.setAttribute('aria-pressed', active ? 'true' : 'false');
    btn.textContent = active ? '免门禁阅读：开' : '免门禁阅读：关';
  }
  function initFreeReadToggle() {
    updateFreeReadButton();
    var btn = $('#freeReadBtn');
    if (!btn) return;
    on(btn, 'click', function () {
      store.freeRead = !store.freeRead;
      saveStore();
      updateFreeReadButton();
      $all('.gate').forEach(function (g) {
        if (typeof g._refreshGateState === 'function') g._refreshGateState();
      });
      initTOC();
    });
  }
  initGates();
  initFreeReadToggle();
    initSelfChecks();
    applyNavStatus();
    applyHomeStatus();
    initContinueButton();
    initTOC();
    initMeanWidth();
    initProductFormula();
    initRankBound();
    initPrintDetails();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();