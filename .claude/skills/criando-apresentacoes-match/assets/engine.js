(function(){
  var slides = Array.prototype.slice.call(document.querySelectorAll('.slide'));
  var stage = document.getElementById('stage');
  var deck = document.getElementById('deck');
  var reduce = false;
  try { reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches; } catch(e) {}
  var cur = -1, step = 0;

  function fit(){
    var s = Math.min(deck.clientWidth / 1920, deck.clientHeight / 1080);
    stage.style.transform = 'translate(-50%,-50%) scale(' + s + ')';
  }
  window.addEventListener('resize', fit);
  fit();

  var ICONS = {
    mic:['M60 18a14 14 0 0 1 14 14v26a14 14 0 0 1-28 0V32a14 14 0 0 1 14-14z','M36 56a24 24 0 0 0 48 0','M60 80v22','M44 102h32'],
    doc:['M34 14h40l18 18v74H34z','M74 14v18h18','M46 56h36','M46 72h36','M46 88h22'],
    bell:['M60 16a28 28 0 0 0-28 28c0 26-12 32-12 32h80s-12-6-12-32a28 28 0 0 0-28-28z','M48 90a12 12 0 0 0 24 0'],
    kanban:['M16 22h24v76H16z','M48 22h24v52H48z','M80 22h24v34H80z'],
    clock:['M60 16a44 44 0 1 0 0 88a44 44 0 1 0 0-88z','M60 36v26l18 12'],
    cal:['M18 26h84v78H18z','M18 46h84','M38 14v22','M82 14v22','M36 66h12M54 66h12M72 66h12M36 84h12M54 84h12'],
    bolt:['M70 12L30 66h28l-8 42 40-56H62z'],
    people:['M44 52a14 14 0 1 0 0-28a14 14 0 0 0 0 28z','M16 100c0-18 12-30 28-30s28 12 28 30','M86 56a12 12 0 1 0 0-24a12 12 0 0 0 0 24z','M78 72c14 0 26 10 26 28'],
    check:['M22 62l24 24l52-56'],
    chat:['M18 24h84v58H58l-24 20V82H18z','M36 46h48','M36 62h30'],
    screen:['M14 20h92v62H14z','M60 82v20','M38 104h44','M30 64l20-18l14 12l26-22'],
    grid:['M16 22h88v76H16z','M16 46h88','M16 72h88','M46 22v76','M76 22v76'],
    eye:['M8 60Q60 12 112 60Q60 108 8 60z','M60 44a16 16 0 1 0 0 32a16 16 0 0 0 0-32z'],
    chart:['M16 100h90','M30 100V64','M54 100V38','M78 100V76','M100 100V24'],
    send:['M108 14L14 52l34 14l14 34l14-24l26 20z','M48 66L108 14'],
    app:['M14 20h92v80H14z','M14 40h92','M32 58h24v28H32z','M64 58h24v14H64z'],
    search:['M52 20a32 32 0 1 0 0 64a32 32 0 0 0 0-64z','M76 76l28 28']
  };
  Array.prototype.forEach.call(document.querySelectorAll('[data-icon]'), function(el){
    var name = el.getAttribute('data-icon');
    var paths = ICONS[name] || [];
    var html = '<svg viewBox="0 0 120 120" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">';
    paths.forEach(function(d){ html += '<path class="dp" pathLength="1" d="' + d + '"/>'; });
    html += '</svg>';
    el.classList.add('ico');
    el.innerHTML = html;
  });

  function lumiSVG(draw){
    var j = 0;
    function p(tag, attrs){ return '<' + tag + ' class="lp" pathLength="1" style="--j:' + (j++) + '" ' + attrs + '/>'; }
    return '<svg class="lumi' + (draw ? ' drawn' : '') + '" viewBox="0 0 120 120" role="img" aria-label="Lumi">' +
      '<g fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">' +
      p('path', 'd="M30 42 L37 22 L50 34 Q60 30 70 34 L83 22 L90 42 Q99 62 92 84 Q83 104 60 104 Q37 104 28 84 Q21 62 30 42 Z"') +
      p('circle', 'cx="46" cy="57" r="13"') + p('circle', 'cx="74" cy="57" r="13"') +
      p('path', 'd="M55 71 L60 79 L65 71"') +
      '<path class="lp" pathLength="1" style="--j:4;opacity:.55" d="M48 90 Q54 86 60 90 Q66 86 72 90"/>' +
      '</g><g class="eyes" fill="currentColor"><circle class="pupil" cx="47" cy="58" r="5"/><circle class="pupil" cx="75" cy="58" r="5"/></g></svg>';
  }
  function felixSVG(draw){
    if (window.AGENT_FACE) return window.AGENT_FACE(draw);
    var j = 0;
    function p(tag, attrs){ return '<' + tag + ' class="lp" pathLength="1" style="--j:' + (j++) + '" ' + attrs + '/>'; }
    return '<svg class="lumi' + (draw ? ' drawn' : '') + '" viewBox="0 0 120 120" role="img" aria-label="Félix">' +
      '<g fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">' +
      p('path', 'd="M60 22V9"') + p('circle', 'cx="60" cy="6" r="3.5"') +
      p('rect', 'x="24" y="22" width="72" height="80" rx="30"') +
      p('path', 'd="M17 54V74"') + p('path', 'd="M103 54V74"') +
      p('circle', 'cx="45" cy="58" r="11"') + p('circle', 'cx="75" cy="58" r="11"') +
      p('path', 'd="M46 82Q60 92 74 82"') +
      '</g><g class="eyes" fill="currentColor"><circle class="pupil" cx="45" cy="59" r="5"/><circle class="pupil" cx="75" cy="59" r="5"/></g></svg>';
  }
  Array.prototype.forEach.call(document.querySelectorAll('[data-lumi]'), function(el){
    el.innerHTML = lumiSVG(el.getAttribute('data-lumi') === 'draw');
  });
  Array.prototype.forEach.call(document.querySelectorAll('[data-felix]'), function(el){
    el.innerHTML = felixSVG(el.getAttribute('data-felix') === 'draw');
  });

  slides.forEach(function(s, i){
    if (i === 0) return;
    var b = document.createElement('div');
    b.className = 'brand fade';
    b.style.setProperty('--d', '100');
    b.innerHTML = '<span class="lumi-slot">' + lumiSVG(false) + '</span><span>Match IA</span>';
    s.appendChild(b);
  });

  Array.prototype.forEach.call(document.querySelectorAll('[data-words]'), function(el){
    var idx = 0;
    function walk(node){
      Array.prototype.slice.call(node.childNodes).forEach(function(n){
        if (n.nodeType === 3) {
          var parts = n.nodeValue.split(/(\s+)/);
          var frag = document.createDocumentFragment();
          parts.forEach(function(t){
            if (!t) return;
            if (/^\s+$/.test(t)) { frag.appendChild(document.createTextNode(' ')); return; }
            var w = document.createElement('span');
            w.className = 'w'; w.style.setProperty('--i', idx++); w.textContent = t;
            frag.appendChild(w);
          });
          node.replaceChild(frag, n);
        } else if (n.nodeType === 1 && n.tagName !== 'BR') { walk(n); }
      });
    }
    walk(el);
  });

  function fmt(v, el){
    var r = Math.round(v);
    return el.getAttribute('data-sep') === '1' ? r.toLocaleString('pt-BR') : String(r);
  }
  function runCount(el){
    var to = parseFloat(el.getAttribute('data-to')), dur = parseFloat(el.getAttribute('data-dur') || '1400');
    if (el._raf) cancelAnimationFrame(el._raf);
    if (reduce) { el.textContent = fmt(to, el); return; }
    var t0 = performance.now();
    function f(now){
      var p = Math.min(1, (now - t0) / dur), e = 1 - Math.pow(1 - p, 3);
      el.textContent = fmt(to * e, el);
      if (p < 1) el._raf = requestAnimationFrame(f);
    }
    el._raf = requestAnimationFrame(f);
  }
  function resetCounts(root){
    Array.prototype.forEach.call(root.querySelectorAll('.count'), function(el){
      if (el._raf) cancelAnimationFrame(el._raf);
      el.textContent = fmt(0, el);
    });
  }
  function startCounts(root){
    Array.prototype.forEach.call(root.querySelectorAll('.count'), function(el){
      if (el.closest('.frag')) return;
      runCount(el);
    });
  }

  function maxStep(s){
    var m = 0;
    Array.prototype.forEach.call(s.querySelectorAll('.frag'), function(f){
      m = Math.max(m, parseInt(f.getAttribute('data-step'), 10) || 0);
    });
    return m;
  }
  function setStep(n){
    var s = slides[cur];
    step = n;
    s.setAttribute('data-step', n);
    for (var k = 1; k <= 5; k++) s.classList.toggle('st' + k, n >= k);
    Array.prototype.forEach.call(s.querySelectorAll('.frag'), function(f){
      var on = (parseInt(f.getAttribute('data-step'), 10) || 0) <= n;
      var was = f.classList.contains('on');
      f.classList.toggle('on', on);
      if (on && !was) Array.prototype.forEach.call(f.querySelectorAll('.count'), runCount);
      if (!on && was) resetCounts(f);
    });
  }
  function resetSlide(s){
    s.setAttribute('data-step', 0);
    for (var k = 1; k <= 5; k++) s.classList.remove('st' + k);
    Array.prototype.forEach.call(s.querySelectorAll('.frag'), function(f){ f.classList.remove('on'); });
    resetCounts(s);
  }

  var counter = document.getElementById('counter');
  var progress = document.getElementById('progress');
  var notes = document.getElementById('notes');
  var dots = document.getElementById('dots');
  slides.forEach(function(s, i){
    var b = document.createElement('button');
    b.setAttribute('aria-label', 'Ir para o slide ' + (i + 1));
    b.addEventListener('click', function(e){ e.stopPropagation(); show(i); });
    dots.appendChild(b);
  });

  function show(i, atEnd){
    if (i < 0 || i >= slides.length || i === cur) return;
    var prev = slides[cur];
    if (prev) {
      prev.classList.remove('active');
      prev._t = setTimeout(function(){ if (slides[cur] !== prev) { prev.classList.remove('run'); resetSlide(prev); } }, 750);
    }
    cur = i; step = 0;
    var s = slides[i];
    clearTimeout(s._t);
    resetSlide(s);
    s.classList.remove('run');
    void s.offsetWidth;
    s.classList.add('run', 'active');
    startCounts(s);
    if (atEnd) setStep(maxStep(s));
    counter.textContent = String(i + 1).padStart(2, '0') + ' / ' + slides.length;
    progress.style.width = ((i + 1) / slides.length * 100) + '%';
    Array.prototype.forEach.call(dots.children, function(b, k){ b.classList.toggle('cur', k === i); });
    notes.textContent = s.getAttribute('data-notes') || '';
    try { history.replaceState(null, '', '#s' + (i + 1)); } catch(e) {}
  }
  function next(){
    var s = slides[cur];
    if (step < maxStep(s)) setStep(step + 1); else show(cur + 1);
  }
  function prev(){
    if (step > 0) setStep(step - 1); else show(cur - 1, true);
  }

  document.addEventListener('keydown', function(e){
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    var k = e.key, onBtn = e.target && e.target.closest && e.target.closest('button');
    if (k === 'ArrowRight' || k === 'PageDown' || k === 'ArrowDown' || (!onBtn && (k === ' ' || k === 'Enter'))) { e.preventDefault(); next(); }
    else if (k === 'ArrowLeft' || k === 'PageUp' || k === 'ArrowUp' || k === 'Backspace') { e.preventDefault(); prev(); }
    else if (k === 'Home') { e.preventDefault(); show(0); }
    else if (k === 'End') { e.preventDefault(); show(slides.length - 1, true); }
    else if (k === 'f' || k === 'F') { toggleFull(); }
    else if (k === 'n' || k === 'N') { notes.classList.toggle('show'); }
    else if (k === 'Escape') { notes.classList.remove('show'); }
  });
  stage.addEventListener('click', function(e){
    if (e.target.closest('button,a,input,[data-nointeract]')) return;
    var x = e.clientX / deck.clientWidth;
    if (x < 0.2) prev(); else next();
  });
  var tx = null;
  deck.addEventListener('touchstart', function(e){ tx = e.touches[0].clientX; }, {passive:true});
  deck.addEventListener('touchend', function(e){
    if (tx === null) return;
    var dx = e.changedTouches[0].clientX - tx; tx = null;
    if (Math.abs(dx) > 50) { if (dx < 0) next(); else prev(); }
  }, {passive:true});

  function toggleFull(){
    try {
      if (document.fullscreenElement) { document.exitFullscreen(); }
      else if (deck.requestFullscreen) { deck.requestFullscreen().catch(function(){}); }
    } catch(e) {}
  }
  document.getElementById('bfull').addEventListener('click', function(e){ e.stopPropagation(); toggleFull(); });
  document.getElementById('bprev').addEventListener('click', function(e){ e.stopPropagation(); prev(); });
  document.getElementById('bnext').addEventListener('click', function(e){ e.stopPropagation(); next(); });

  var ctrl = document.getElementById('ctrl'), hideT;
  deck.addEventListener('mousemove', function(e){
    ctrl.classList.add('show'); clearTimeout(hideT);
    hideT = setTimeout(function(){ ctrl.classList.remove('show'); }, 2400);
    Array.prototype.forEach.call(document.querySelectorAll('.slide.active .lumi'), function(svg){
      var eyes = svg.querySelector('.eyes'); if (!eyes) return;
      var r = svg.getBoundingClientRect();
      var dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height / 2);
      var d = Math.sqrt(dx * dx + dy * dy) || 1, m = Math.min(1, d / 350);
      eyes.style.transform = 'translate(' + (dx / d * 5 * m).toFixed(2) + 'px,' + (dy / d * 4 * m).toFixed(2) + 'px)';
    });
  });

  window.__deck = { count: function(){ return slides.length; }, idx: function(){ return cur; }, go: show, step: setStep, next: next, prev: prev, max: function(){ return maxStep(slides[cur]); } };

  // Verificação de encaixe: #sNpc roda checkSlide() e grava o resultado em <pre id="__chk">.
  function checkSlide(slide) {
    var issues = [], sr = slide.getBoundingClientRect(), k = 1920 / sr.width, leaves = [];
    slide.querySelectorAll('*').forEach(function (el) {
      if (el.closest('svg') || /^(STYLE|SCRIPT|SVG)$/i.test(el.tagName) || el.closest('.hint,.counter,.runner,.ctrl')) return;
      var own = '', r = null, rg = document.createRange();
      var lines = [];
      el.childNodes.forEach(function (n) {
        if (n.nodeType !== 3 || !n.textContent.trim()) return;
        own += n.textContent; rg.selectNodeContents(n); var q = rg.getBoundingClientRect();
        Array.prototype.forEach.call(rg.getClientRects(), function (lr) { if (lr.width > 1 && lr.height > 1) lines.push(lr); });
        r = r ? { left: Math.min(r.left, q.left), right: Math.max(r.right, q.right), top: Math.min(r.top, q.top), bottom: Math.max(r.bottom, q.bottom), width: 1, height: 1 } : { left: q.left, right: q.right, top: q.top, bottom: q.bottom, width: q.width, height: q.height };
      });
      if (!own.trim() || !r || r.width < 2 || r.height < 2) return;
      leaves.push({ el: el, lines: lines, t: own.trim().slice(0, 38), l: (r.left - sr.left) * k, r: (r.right - sr.left) * k, tp: (r.top - sr.top) * k, b: (r.bottom - sr.top) * k });
    });
    function card(el) {
      for (var a = el.parentElement; a && a !== slide; a = a.parentElement) {
        var cs = getComputedStyle(a);
        if (parseFloat(cs.borderTopWidth) >= 2 && parseFloat(cs.borderTopLeftRadius) > 10 && cs.borderTopStyle !== 'none') { var r = a.getBoundingClientRect(); return { l: (r.left - sr.left) * k, r: (r.right - sr.left) * k, b: (r.bottom - sr.top) * k }; }
      }
      return null;
    }
    leaves.forEach(function (x) {
      if (x.r > 1835) issues.push('passa da margem direita (x=' + Math.round(x.r) + '): "' + x.t + '"');
      if (x.l < 80) issues.push('passa da margem esquerda (x=' + Math.round(x.l) + '): "' + x.t + '"');
      if (x.b > 1070 && !x.el.closest('.src')) issues.push('muito embaixo (y=' + Math.round(x.b) + '): "' + x.t + '"');
      var c = card(x.el);
      if (c && (x.r > c.r + 2 || x.b > c.b + 2)) issues.push('sai do cartão: "' + x.t + '"');
    });
    slide.querySelectorAll('*').forEach(function (el) {
      var cs = getComputedStyle(el);
      if (!(parseFloat(cs.borderTopWidth) >= 2 && parseFloat(cs.borderTopLeftRadius) > 10 && cs.borderTopStyle !== 'none')) return;
      var c = card(el), r = el.getBoundingClientRect(), rr = (r.right - sr.left) * k;
      if (c && rr > c.r + 2) issues.push('um cartão sai da janela que o contém (x=' + Math.round(rr) + ' contra ' + Math.round(c.r) + ')');
    });
    for (var i = 0; i < leaves.length; i++) for (var j = i + 1; j < leaves.length; j++) {
      var a = leaves[i], b = leaves[j];
      if (a.el.contains(b.el) || b.el.contains(a.el)) continue;
      // a caixa do texto é maior que o desenho das letras: encolhe 22% em cima e embaixo antes de comparar
      if (Math.min(a.r, b.r) - Math.max(a.l, b.l) < 6 || Math.min(a.b, b.b) - Math.max(a.tp, b.tp) < 6) continue;
      var hit = false;
      (a.lines.length ? a.lines : [null]).forEach(function (la) {
        (b.lines.length ? b.lines : [null]).forEach(function (lb) {
          if (hit || !la || !lb) return;
          var A = { l: (la.left - sr.left) * k, r: (la.right - sr.left) * k, t: (la.top - sr.top) * k, b: (la.bottom - sr.top) * k };
          var B = { l: (lb.left - sr.left) * k, r: (lb.right - sr.left) * k, t: (lb.top - sr.top) * k, b: (lb.bottom - sr.top) * k };
          var ia = (A.b - A.t) * 0.22, ib = (B.b - B.t) * 0.22;
          var w = Math.min(A.r, B.r) - Math.max(A.l, B.l), h = Math.min(A.b - ia, B.b - ib) - Math.max(A.t + ia, B.t + ib);
          if (w > 6 && h > 6 && w * h > 0.25 * Math.min((A.r - A.l) * (A.b - A.t), (B.r - B.l) * (B.b - B.t))) hit = true;
        });
      });
      if (hit) issues.push('texto sobreposto: "' + a.t + '" com "' + b.t + '"');
    }
    return issues;
  }

  var start = 0, m = /^#s(\d+)([fp]?)(c?)$/.exec(location.hash || '');
  if (m) start = Math.max(0, Math.min(slides.length - 1, parseInt(m[1], 10) - 1));
  if (m && m[2] === 'p') { deck.classList.add('print'); reduce = true; }
  show(start);
  if (m && m[2]) setStep(maxStep(slides[start]));
  if (m && m[3]) setTimeout(function () {
    var pre = document.createElement('pre'); pre.id = '__chk';
    pre.textContent = JSON.stringify(checkSlide(slides[start]));
    document.body.appendChild(pre);
  }, 700);
})();
