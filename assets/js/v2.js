(function(){
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function(s, c){ return (c || document).querySelector(s); };
  var $$ = function(s, c){ return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  requestAnimationFrame(function(){ document.body.classList.add('loaded'); });

  // nav + progress
  var nav = $('.v-nav'), bar = $('.v-progress');
  var burger = $('.v-burger');
  if (burger) burger.addEventListener('click', function(){ nav.classList.toggle('open'); });
  $$('.v-links a').forEach(function(a){ a.addEventListener('click', function(){ nav.classList.remove('open'); }); });

  // reveal on scroll
  var io = 'IntersectionObserver' in window ? new IntersectionObserver(function(es){
    es.forEach(function(e){ if (e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -80px 0px' }) : null;
  $$('.rv').forEach(function(el){ io ? io.observe(el) : el.classList.add('in'); });

  // hero mouse parallax
  var art = $('.v-art');
  if (art && !reduce && window.matchMedia('(pointer:fine)').matches){
    var layers = $$('[data-depth]', art);
    window.addEventListener('mousemove', function(e){
      var x = e.clientX / window.innerWidth - .5, y = e.clientY / window.innerHeight - .5;
      layers.forEach(function(l){ var d = +l.dataset.depth; l.style.transform = 'translate(' + (x * d) + 'px,' + (y * d) + 'px)'; });
    });
  }

  // magnetic buttons
  if (!reduce && window.matchMedia('(pointer:fine)').matches){
    $$('.mag').forEach(function(b){
      b.addEventListener('mousemove', function(e){
        var r = b.getBoundingClientRect();
        b.style.transform = 'translate(' + ((e.clientX - r.left - r.width / 2) * .25) + 'px,' + ((e.clientY - r.top - r.height / 2) * .35) + 'px)';
      });
      b.addEventListener('mouseleave', function(){ b.style.transform = ''; });
    });
  }

  // problem picker
  var pills = $$('.pb-pill'), cards = $$('.pb-card'), auto = null, idx = 0;
  function pick(i){
    idx = i;
    pills.forEach(function(p, j){ p.classList.toggle('on', j === i); p.setAttribute('aria-pressed', j === i); });
    var key = pills[i].dataset.card;
    cards.forEach(function(c){ c.classList.toggle('on', c.dataset.card === key); });
    var desc = $('.pb-card[data-card="' + key + '"] .pd');
    if (desc) desc.textContent = pills[i].dataset.desc;
    var ttl = $('.pb-card[data-card="' + key + '"] small');
    if (ttl) ttl.textContent = pills[i].dataset.title;
  }
  if (pills.length){
    pills.forEach(function(p, i){ p.addEventListener('click', function(){ clearInterval(auto); auto = null; pick(i); }); });
    pick(0);
    if (!reduce) auto = setInterval(function(){ pick((idx + 1) % pills.length); }, 3200);
  }

  // count up
  var counted = false;
  function countUp(){
    $$('[data-count]').forEach(function(el){
      var end = +el.dataset.count, t0 = null, dur = 1800;
      function step(t){ if (!t0) t0 = t; var p = Math.min((t - t0) / dur, 1), v = Math.round(end * (1 - Math.pow(1 - p, 3)));
        el.textContent = v.toLocaleString('en-AU'); if (p < 1) requestAnimationFrame(step); }
      reduce ? el.textContent = end.toLocaleString('en-AU') : requestAnimationFrame(step);
    });
  }
  var stats = $('.v-stats');
  if (stats && io){ new IntersectionObserver(function(es, o){ if (es[0].isIntersecting && !counted){ counted = true; countUp(); o.disconnect(); } }, { threshold: .35 }).observe(stats); }
  else countUp();

  // horizontal services
  var hs = $('.v-hs'), track = $('.hs-track'), hbar = $('.hs-bar span');
  function sizeHS(){
    if (!hs) return;
    if (window.innerWidth <= 900){ hs.style.height = ''; return; }
    var extra = track.scrollWidth - window.innerWidth + parseInt(getComputedStyle(track).paddingLeft) ;
    hs.style.height = (window.innerHeight + Math.max(extra, 0)) + 'px';
    hs.dataset.extra = Math.max(extra, 0);
  }

  // steps
  var stp = $$('.stp'), sline = $('.stp-line span'), stpWrap = $('.stp-r');
  var ghost = $('.v-stats .ghost');

  function onScroll(){
    var y = window.scrollY, h = document.documentElement.scrollHeight - window.innerHeight;
    if (bar) bar.style.transform = 'scaleX(' + (h > 0 ? y / h : 0) + ')';
    if (nav) nav.classList.toggle('solid', y > 30);
    if (hs && window.innerWidth > 900){
      var r = hs.getBoundingClientRect(), extra = +hs.dataset.extra || 0;
      var p = Math.min(Math.max(-r.top / (r.height - window.innerHeight), 0), 1);
      track.style.transform = 'translate3d(' + (-extra * p) + 'px,0,0)';
      if (hbar) hbar.style.width = (p * 100) + '%';
    }
    if (stpWrap){
      var sr = stpWrap.getBoundingClientRect(), mid = window.innerHeight * .55;
      var sp = Math.min(Math.max((mid - sr.top) / sr.height, 0), 1);
      if (sline) sline.style.height = (sp * 100) + '%';
      stp.forEach(function(s){ var b = s.getBoundingClientRect(); s.classList.toggle('on', b.top < mid); });
    }
    if (ghost && stats){ var gr = stats.getBoundingClientRect(); ghost.style.transform = 'translateX(' + (gr.top * .4 - 100) + 'px)'; }
  }
  sizeHS(); onScroll();
  window.addEventListener('scroll', function(){ requestAnimationFrame(onScroll); }, { passive: true });
  window.addEventListener('resize', function(){ sizeHS(); onScroll(); });
  window.addEventListener('load', function(){ sizeHS(); onScroll(); });

  // suburb checker
  var inp = $('#ar-in'), out = $('.ar-out');
  var subs = (window.FY_SUBURBS || []).map(function(s){ return s.toLowerCase(); });
  function check(v){
    v = (v || '').trim();
    if (!v){ out.className = 'ar-out'; out.innerHTML = ''; return; }
    var hit = subs.indexOf(v.toLowerCase()) > -1;
    out.className = 'ar-out' + (hit ? ' ok' : '');
    out.innerHTML = hit
      ? '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M20 6 9 17l-5-5"/></svg> Yes, we come to ' + v.replace(/[<>&]/g, '') + '. Call 0401 756 670 to book.'
      : 'We cover all of Canberra. Call <a href="tel:+61401756670" style="color:var(--orange-d);margin-left:6px">0401 756 670</a>&nbsp;to confirm.';
  }
  if (inp){
    inp.addEventListener('input', function(){ if (subs.indexOf(inp.value.trim().toLowerCase()) > -1) check(inp.value); else if (!inp.value) check(''); });
    $('.ar-check').addEventListener('submit', function(e){ e.preventDefault(); check(inp.value); });
    $$('.ar-row button').forEach(function(b){ b.addEventListener('click', function(){ inp.value = b.textContent; check(b.textContent); }); });
  }

  // reviews carousel
  var trk = $('.rv-trk'), slides = $$('.rv-slide'), dots = $('.rv-dots'), cur = 0, rvTimer;
  function go(i){
    cur = (i + slides.length) % slides.length;
    var s = slides[cur], off = s.offsetLeft - (trk.parentElement.clientWidth - s.offsetWidth) / 2;
    trk.style.transform = 'translateX(' + (-off) + 'px)';
    slides.forEach(function(x, j){ x.classList.toggle('on', j === cur); });
    $$('button', dots).forEach(function(d, j){ d.classList.toggle('on', j === cur); });
  }
  if (trk && slides.length){
    slides.forEach(function(_, i){ var d = document.createElement('button'); d.setAttribute('aria-label', 'Review ' + (i + 1)); d.addEventListener('click', function(){ go(i); }); dots.appendChild(d); });
    $('.rv-prev').addEventListener('click', function(){ go(cur - 1); });
    $('.rv-next').addEventListener('click', function(){ go(cur + 1); });
    var sx = null;
    trk.addEventListener('touchstart', function(e){ sx = e.touches[0].clientX; }, { passive: true });
    trk.addEventListener('touchend', function(e){ if (sx === null) return; var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 40) go(cur + (dx < 0 ? 1 : -1)); sx = null; });
    go(0);
    window.addEventListener('resize', function(){ go(cur); });
    if (!reduce){ rvTimer = setInterval(function(){ go(cur + 1); }, 7000); trk.parentElement.addEventListener('pointerenter', function(){ clearInterval(rvTimer); }); }
  }

  // quote form -> email
  $$('form.v-q').forEach(function(f){
    f.addEventListener('submit', function(ev){
      ev.preventDefault(); if (!f.reportValidity()) return;
      var d = new FormData(f), lines = [];
      ['name','phone','suburb','appliance','message'].forEach(function(k){ var v = d.get(k); if (v) lines.push(k.charAt(0).toUpperCase() + k.slice(1) + ': ' + v); });
      location.href = 'mailto:bill@fyshwickappliancesrepair.com.au?subject=' + encodeURIComponent('Repair quote request - ' + (d.get('appliance') || 'Appliance') + ' - ' + (d.get('suburb') || 'Canberra')) + '&body=' + encodeURIComponent(lines.join('\n') + '\n\n(Photos can be attached to this email or texted to 0401 756 670.)');
      var ok = $('.ok', f); if (ok) ok.style.display = 'block';
    });
  });
  // why choose us: auto-cycle + click/hover
  var wy = $$('.wy-item'), wyi = 0, wyT = null;
  function wyPick(i){ wyi = i; wy.forEach(function(b, k){ var on = k === i; b.classList.toggle('on', on); b.setAttribute('aria-expanded', on); }); }
  if (wy.length){
    wy.forEach(function(b, i){
      b.addEventListener('click', function(){ clearInterval(wyT); wyPick(i); });
      b.addEventListener('mouseenter', function(){ clearInterval(wyT); wyPick(i); });
    });
    wyPick(0);
    if (!reduce) wyT = setInterval(function(){ wyPick((wyi + 1) % wy.length); }, 3400);
  }
  var yr = $('#yr'); if (yr) yr.textContent = new Date().getFullYear();
})();
