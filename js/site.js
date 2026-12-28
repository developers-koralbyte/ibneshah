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
