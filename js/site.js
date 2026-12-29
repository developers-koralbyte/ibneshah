(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Mobile menu
  var btn = document.querySelector('.menu-btn'), links = document.querySelector('.nav-links');
  if (btn && links) {
    btn.addEventListener('click', function () {
      var open = links.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    links.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') { links.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); }
    });
  }

  // Stagger reveals that share a parent
  var els = document.querySelectorAll('.reveal');
  var seen = new Map();
  els.forEach(function (el) {
    var p = el.parentNode, n = seen.get(p) || 0;
    el.style.setProperty('--i', Math.min(n, 6));
    seen.set(p, n + 1);
  });
  if (reduce || !('IntersectionObserver' in window)) {
    els.forEach(function (el) { el.classList.add('visible'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('visible'); io.unobserve(e.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    els.forEach(function (el) { io.observe(el); });
  }

  // Count up numbers when they come into view
  function countUp(el) {
    var end = parseFloat(el.getAttribute('data-count')), pre = el.getAttribute('data-pre') || '', post = el.getAttribute('data-post') || '';
    if (reduce) { el.textContent = pre + end + post; return; }
    var start = null, dur = 1500;
    function step(t) {
      if (!start) start = t;
      var p = Math.min((t - start) / dur, 1), v = Math.round(end * (1 - Math.pow(1 - p, 3)));
      el.textContent = pre + v + post;
      if (p < 1) requestAnimationFrame(step);
    }
    el.textContent = pre + '0' + post;
    requestAnimationFrame(step);
  }
  var counters = document.querySelectorAll('[data-count]');
  if ('IntersectionObserver' in window) {
    var co = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { countUp(e.target); co.unobserve(e.target); } });
    }, { threshold: 0.6 });
    counters.forEach(function (el) { co.observe(el); });
  }

  // Reading progress bar and process rail
  var bar = document.querySelector('.progress'), rail = document.querySelector('.process-rail');
  var ticking = false;
  function onScroll() {
    var h = document.documentElement, max = h.scrollHeight - h.clientHeight;
    if (bar) bar.style.setProperty('--p', max > 0 ? (h.scrollTop / max).toFixed(4) : 0);
    if (rail) {
      var r = rail.getBoundingClientRect(), vh = window.innerHeight;
      var p = Math.min(Math.max((vh * 0.75 - r.top) / r.height, 0), 1);
      rail.style.setProperty('--rail', p.toFixed(3));
    }
    ticking = false;
  }
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();

  // Pause the marquee on hover
  var track = document.querySelector('.marquee-track');
  if (track) {
    track.addEventListener('mouseenter', function () { track.style.animationPlayState = 'paused'; });
    track.addEventListener('mouseleave', function () { track.style.animationPlayState = 'running'; });
  }


  // Header shadow on scroll
  var nav = document.querySelector('nav');
  function navState() { if (nav) nav.classList.toggle('scrolled', window.scrollY > 10); }
  window.addEventListener('scroll', navState, { passive: true }); navState();

  // Services dropdown (click for touch and keyboard)
  var tog = document.querySelector('.menu-toggle'), dd = document.getElementById('svc-menu');
  if (tog && dd) {
    tog.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = dd.classList.toggle('open'); tog.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.addEventListener('click', function (e) { if (!dd.contains(e.target)) { dd.classList.remove('open'); tog.setAttribute('aria-expanded', 'false'); } });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { dd.classList.remove('open'); tog.setAttribute('aria-expanded', 'false'); } });
  }

  // Highlight the nav link for the section in view
  var spies = document.querySelectorAll('[data-spy]');
  if (spies.length && 'IntersectionObserver' in window) {
    var navLinks = document.querySelectorAll('.nav-links > li > a');
    var so = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        navLinks.forEach(function (a) { a.classList.toggle('active', a.getAttribute('href') === '/#' + en.target.id); });
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    spies.forEach(function (sec) { so.observe(sec); });
  }

  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  // Flowing lines, drawn on canvas, that bend away from the pointer
  document.querySelectorAll('canvas.flow').forEach(function (cv) {
    var ctx = cv.getContext('2d'), light = cv.classList.contains('flow-light');
    var host = cv.parentNode, w = 0, h = 0, dpr = Math.min(window.devicePixelRatio || 1, 2);
    var mx = -9999, my = -9999, tx = -9999, ty = -9999, running = false, t0 = performance.now();
    var LINES = 9;
    function size() { var r = host.getBoundingClientRect(); w = r.width; h = r.height; cv.width = w * dpr; cv.height = h * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); }
    function draw(now) {
      var t = (now - t0) / 1000;
      mx += (tx - mx) * 0.08; my += (ty - my) * 0.08;
      ctx.clearRect(0, 0, w, h);
      for (var i = 0; i < LINES; i++) {
        var base = h * (0.18 + i * 0.085), amp = 18 + i * 4, ph = i * 0.7;
        ctx.beginPath();
        for (var x = -10; x <= w + 10; x += 12) {
          var y = base + Math.sin(x * 0.0042 + t * 0.35 + ph) * amp + Math.sin(x * 0.011 - t * 0.22 + ph * 1.7) * amp * 0.35;
          var dx = x - mx, dy = y - my, d2 = dx * dx + dy * dy;
          y += (dy >= 0 ? 1 : -1) * 46 * Math.exp(-d2 / 16000);
          if (x === -10) ctx.moveTo(x, y); else ctx.lineTo(x, y);
        }
        var a = light ? 0.10 + i * 0.012 : 0.07 + i * 0.016;
        ctx.strokeStyle = light ? 'rgba(255,255,255,' + a + ')' : 'rgba(107,103,168,' + a + ')';
        ctx.lineWidth = 1.2;
        ctx.stroke();
      }
      if (running) requestAnimationFrame(draw);
    }
    size(); window.addEventListener('resize', size);
    if (reduce) { draw(t0); return; }
    host.addEventListener('mousemove', function (e) { var r = host.getBoundingClientRect(); tx = e.clientX - r.left; ty = e.clientY - r.top; });
    host.addEventListener('mouseleave', function () { tx = -9999; ty = -9999; });
    var vis = new IntersectionObserver(function (en) {
      var on = en[0].isIntersecting && !document.hidden;
      if (on && !running) { running = true; requestAnimationFrame(draw); } else if (!on) running = false;
    });
    vis.observe(host);
    document.addEventListener('visibilitychange', function () { if (document.hidden) running = false; else { var r = host.getBoundingClientRect(); if (r.bottom > 0 && r.top < innerHeight && !running) { running = true; requestAnimationFrame(draw); } } });
  });

  if (fine && !reduce) {
    // Cursor ring and dot
    var ring = document.querySelector('.cursor-ring'), dot = document.querySelector('.cursor-dot');
    if (ring && dot) {
      var cx = 0, cy = 0, rx = 0, ry = 0;
      document.addEventListener('mousemove', function (e) {
        cx = e.clientX; cy = e.clientY; document.body.classList.add('has-cursor');
        dot.style.transform = 'translate(' + cx + 'px,' + cy + 'px)';
        var t = e.target.closest ? e.target.closest('a, button, summary, input, select, textarea, label') : null;
        ring.classList.toggle('hover', !!t);
        var dk = e.target.closest ? e.target.closest('.lending-section, .testimonial-section, .cta-section, footer, .marquee-section') : null;
        ring.classList.toggle('dark', !!dk); dot.classList.toggle('dark', !!dk);
      });
      document.addEventListener('mouseleave', function () { document.body.classList.remove('has-cursor'); });
      (function loop() { rx += (cx - rx) * 0.18; ry += (cy - ry) * 0.18; ring.style.transform = 'translate(' + rx + 'px,' + ry + 'px)'; requestAnimationFrame(loop); })();
    }
    // Spotlight position on cards
    document.querySelectorAll('.spot').forEach(function (el) {
      el.addEventListener('mousemove', function (e) {
        var r = el.getBoundingClientRect();
        el.style.setProperty('--mx', (e.clientX - r.left) + 'px'); el.style.setProperty('--my', (e.clientY - r.top) + 'px');
        if (el.classList.contains('tilt') && el.classList.contains('visible')) {
          var px = (e.clientX - r.left) / r.width - 0.5, py = (e.clientY - r.top) / r.height - 0.5;
          el.style.transform = 'perspective(900px) rotateX(' + (-py * 5).toFixed(2) + 'deg) rotateY(' + (px * 5).toFixed(2) + 'deg) translateY(-3px)';
        }
      });
      el.addEventListener('mouseleave', function () { if (el.classList.contains('tilt')) el.style.transform = ''; });
    });
    // Magnetic buttons
    document.querySelectorAll('.magnetic').forEach(function (b) {
      b.addEventListener('mousemove', function (e) {
        var r = b.getBoundingClientRect();
        b.style.transform = 'translate(' + ((e.clientX - r.left - r.width / 2) * 0.25).toFixed(1) + 'px,' + ((e.clientY - r.top - r.height / 2) * 0.35).toFixed(1) + 'px)';
      });
      b.addEventListener('mouseleave', function () { b.style.transform = ''; });
    });
  }

  // Contact form (Web3Forms, with reCAPTCHA)
  var form = document.getElementById('contactForm');
  if (form) {
    var status = document.getElementById('formStatus'), submit = document.getElementById('submitBtn');
    var thanks = document.getElementById('thankYou'), again = document.getElementById('sendAnother');
    form.addEventListener('submit', async function (e) {
      e.preventDefault();
      var captcha = window.grecaptcha ? window.grecaptcha.getResponse() : '';
      if (window.grecaptcha && !captcha) {
        status.textContent = 'Please tick the "I am not a robot" box before sending.';
        status.className = 'form-status error';
        return;
      }
      submit.disabled = true; submit.textContent = 'Sending...';
      status.className = 'form-status';
      var data = Object.fromEntries(new FormData(form));
      delete data['g-recaptcha-response'];
      try {
        var res = await fetch('https://api.web3forms.com/submit', {
          method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data)
        });
        var out = await res.json();
        if (out.success) { form.style.display = 'none'; thanks.classList.add('visible'); }
        else throw new Error('failed');
      } catch (err) {
        status.textContent = 'The message did not send. Please try again, or email ca.ibneali88@yahoo.com.';
        status.className = 'form-status error';
        if (window.grecaptcha) window.grecaptcha.reset();
      }
      submit.disabled = false; submit.textContent = 'Send message';
    });
    if (again) again.addEventListener('click', function () {
      form.reset(); if (window.grecaptcha) window.grecaptcha.reset();
      thanks.classList.remove('visible'); form.style.display = 'block'; status.className = 'form-status';
    });
  }
})();
