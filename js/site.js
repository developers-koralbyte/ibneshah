(function(){
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Header border on scroll and mobile menu
  var header = document.querySelector('.site-header');
  function onScroll(){ if (header) header.classList.toggle('scrolled', window.scrollY > 8); }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  var btn = document.querySelector('.menu-btn'), links = document.querySelector('.nav-links');
  if (btn && links) btn.addEventListener('click', function(){
    var open = links.classList.toggle('open'); btn.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  // Reveal on scroll
  var els = document.querySelectorAll('.reveal');
  if (reduce || !('IntersectionObserver' in window)) { els.forEach(function(el){ el.classList.add('in'); }); }
  else {
    var io = new IntersectionObserver(function(entries){
      entries.forEach(function(e){ if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.12 });
    els.forEach(function(el){ io.observe(el); });
  }

  // Count up the hero numbers once
  document.querySelectorAll('[data-count]').forEach(function(el){
    var end = parseFloat(el.getAttribute('data-count')), pre = el.getAttribute('data-pre') || '', post = el.getAttribute('data-post') || '';
    if (reduce) { el.textContent = pre + end + post; return; }
    var start = null, dur = 1400;
    function step(t){ if (!start) start = t; var p = Math.min((t - start) / dur, 1); var v = Math.round(end * (1 - Math.pow(1 - p, 3))); el.textContent = pre + v + post; if (p < 1) requestAnimationFrame(step); }
    el.textContent = pre + '0' + post; requestAnimationFrame(step);
  });

  // "Who I help" picker
  var picks = document.querySelectorAll('.pick');
  picks.forEach(function(p){
    p.addEventListener('click', function(){
      picks.forEach(function(x){ x.setAttribute('aria-selected', x === p ? 'true' : 'false'); x.tabIndex = x === p ? 0 : -1; });
      document.querySelectorAll('.panel').forEach(function(panel){
        var show = panel.id === p.getAttribute('aria-controls');
        panel.hidden = !show;
        if (show && !reduce) { panel.classList.remove('panel-enter'); void panel.offsetWidth; panel.classList.add('panel-enter'); }
      });
    });
    p.addEventListener('keydown', function(e){
      var list = Array.prototype.slice.call(picks), i = list.indexOf(p);
      if (e.key === 'ArrowDown' || e.key === 'ArrowRight') { e.preventDefault(); list[(i + 1) % list.length].focus(); list[(i + 1) % list.length].click(); }
      if (e.key === 'ArrowUp' || e.key === 'ArrowLeft') { e.preventDefault(); list[(i - 1 + list.length) % list.length].focus(); list[(i - 1 + list.length) % list.length].click(); }
    });
  });

  // Pause the marquee when motion is reduced
  var track = document.querySelector('.track');
  var mq = window.matchMedia('(prefers-reduced-motion: reduce)');
  function motion(){ if (track) track.style.animationPlayState = mq.matches ? 'paused' : 'running'; }
  motion(); if (mq.addEventListener) mq.addEventListener('change', motion);

  // Contact form, posts to Web3Forms
  var form = document.getElementById('contact-form');
  if (form) form.addEventListener('submit', function(e){
    e.preventDefault();
    var status = document.getElementById('form-status'), b = form.querySelector('button[type="submit"]');
    b.disabled = true; status.textContent = 'Sending...'; status.className = 'form-status';
    fetch(form.action, { method: 'POST', headers: { 'Accept': 'application/json' }, body: new FormData(form) })
      .then(function(r){ return r.json(); })
      .then(function(d){
        if (d.success) { status.textContent = 'Thank you. I have your message and will reply within one business day.'; status.className = 'form-status ok'; form.reset(); }
        else { status.textContent = 'That did not send. Please try again or email me directly.'; status.className = 'form-status err'; }
        b.disabled = false;
      })
      .catch(function(){ status.textContent = 'That did not send. Please try again or email me directly.'; status.className = 'form-status err'; b.disabled = false; });
  });
})();
