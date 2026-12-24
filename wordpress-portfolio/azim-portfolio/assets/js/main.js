/* Azim Khan portfolio — theme scripts, assembled from the original static site.
   Shared behaviour first; page-specific blocks only run when their elements exist. */


/* Shared behaviour: header state, mobile menu, scroll reveals, image fallbacks, year. */
(function () {
  'use strict';
  var doc = document.documentElement;
  var reduceMotion = !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);

  /* Header scroll state */
  var header = document.querySelector('.site-header');
  var ticking = false;
  function updateHeader() {
    ticking = false;
    if (header) header.classList.toggle('is-scrolled', (window.scrollY || window.pageYOffset) > 12);
  }
  updateHeader();
  window.addEventListener('scroll', function () {
    if (!ticking) { ticking = true; window.requestAnimationFrame(updateHeader); }
  }, { passive: true });

  /* Mobile navigation */
  var toggle = document.querySelector('.menu-toggle');
  var menu = document.getElementById('mobile-menu');
  function isOpen() { return toggle && toggle.getAttribute('aria-expanded') === 'true'; }
  function setMenu(open, restoreFocus) {
    if (!toggle || !menu) return;
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    toggle.setAttribute('aria-label', open ? 'Close navigation menu' : 'Open navigation menu');
    menu.classList.toggle('is-open', open);
    menu.setAttribute('aria-hidden', open ? 'false' : 'true');
    if (open) { menu.removeAttribute('inert'); } else { menu.setAttribute('inert', ''); }
    document.body.classList.toggle('menu-open', open);
    if (open) {
      var first = menu.querySelector('a');
      if (first) window.setTimeout(function () { first.focus({ preventScroll: true }); }, 60);
    } else if (restoreFocus) {
      toggle.focus();
    }
  }
  if (toggle && menu) {
    toggle.addEventListener('click', function () { setMenu(!isOpen()); });
    menu.addEventListener('click', function (e) {
      if (e.target.closest && e.target.closest('a')) setMenu(false);
    });
    document.addEventListener('keydown', function (e) {
      if (!isOpen()) return;
      if (e.key === 'Escape') { setMenu(false, true); return; }
      if (e.key === 'Tab') {
        var focusables = [toggle].concat(Array.prototype.slice.call(menu.querySelectorAll('a')));
        var idx = focusables.indexOf(document.activeElement);
        if (e.shiftKey && (idx <= 0)) { e.preventDefault(); focusables[focusables.length - 1].focus(); }
        else if (!e.shiftKey && idx === focusables.length - 1) { e.preventDefault(); focusables[0].focus(); }
      }
    });
    window.addEventListener('resize', function () {
      if (window.innerWidth > 1200 && isOpen()) setMenu(false);
    });
  }

  /* Staggered children */
  Array.prototype.forEach.call(document.querySelectorAll('[data-stagger]'), function (group) {
    var step = parseFloat(group.getAttribute('data-stagger')) || 0.08;
    Array.prototype.forEach.call(group.children, function (child, i) {
      if (!child.hasAttribute('data-reveal')) child.setAttribute('data-reveal', '');
      child.style.setProperty('--d', (i * step).toFixed(2) + 's');
    });
  });

  /* Scroll reveals (IntersectionObserver) */
  var revealItems = document.querySelectorAll('[data-reveal]');
  if (reduceMotion || !('IntersectionObserver' in window)) {
    Array.prototype.forEach.call(revealItems, function (el) { el.classList.add('is-in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add('is-in'); io.unobserve(entry.target); }
      });
    }, { threshold: 0.12, rootMargin: '120px 0px -6% 0px' });
    Array.prototype.forEach.call(revealItems, function (el) { io.observe(el); });
  }

  /* Image fallbacks: never leave a broken-image icon */
  function markMissing(img) {
    var holder = img.closest('.frame, .project-media, .media-fallback') || img.parentElement;
    if (holder) {
      holder.classList.add('img-missing');
      if (!holder.getAttribute('data-fallback')) holder.setAttribute('data-fallback', img.getAttribute('alt') || 'Image unavailable');
    }
  }
  Array.prototype.forEach.call(document.images, function (img) {
    if (img.complete && img.naturalWidth === 0 && img.getAttribute('src')) markMissing(img);
    else img.addEventListener('error', function () { markMissing(img); }, { once: true });
  });

  /* Footer year */
  Array.prototype.forEach.call(document.querySelectorAll('[data-year]'), function (el) {
    el.textContent = String(new Date().getFullYear());
  });

  /* Back to top */
  Array.prototype.forEach.call(document.querySelectorAll('.to-top'), function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' });
      var skip = document.querySelector('.brand');
      if (skip) skip.focus({ preventScroll: true });
    });
  });

  /* Inner-page hero reveal (the homepage waits for its intro instead) */
  if (!document.getElementById('intro')) {
    window.requestAnimationFrame(function () {
      window.requestAnimationFrame(function () { doc.classList.add('is-ready'); });
    });
  }
})();

/* Homepage: intro sequence + scroll-lit statement */
if (document.getElementById('intro') || document.querySelector('[data-scrolllit]')) {
/* Homepage: intro sequence + scroll-lit statement */
(function () {
  'use strict';
  var doc = document.documentElement;
  var intro = document.getElementById('intro');
  var mode = doc.getAttribute('data-intro') || 'full';
  var holdFor = { full: 1150, quick: 600, reduced: 450 }[mode] || 2350;
  var finished = false;

  function finish() {
    if (finished) return;
    finished = true;
    doc.classList.add('is-ready');
    if (!intro) return;
    intro.classList.add('is-leaving');
    window.setTimeout(function () {
      if (intro && intro.parentNode) intro.parentNode.removeChild(intro);
    }, mode === 'reduced' ? 0 : 900);
  }
  if (intro) {
    window.setTimeout(finish, holdFor);
    intro.addEventListener('click', finish);
    document.addEventListener('keydown', function onKey(e) {
      if (e.key === 'Escape' || e.key === 'Enter' || e.key === ' ') { finish(); document.removeEventListener('keydown', onKey); }
    });
    window.setTimeout(finish, 3500); /* hard fallback — never block the page */
  } else {
    finish();
  }

  /* Statement: words light up with scroll progress (Apple-style) */
  var block = document.querySelector('[data-scrolllit]');
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (block) {
    if (reduce) { doc.classList.add('no-scrolllit'); return; }
    var words = block.querySelectorAll('.w');
    var raf = 0;
    var update = function () {
      raf = 0;
      var r = block.getBoundingClientRect();
      var vh = window.innerHeight || doc.clientHeight;
      var start = vh * 0.85, end = vh * 0.35;
      var p = (start - r.top) / ((start - end) + r.height * 0.6);
      p = Math.max(0, Math.min(1, p));
      var lit = Math.round(p * words.length);
      for (var i = 0; i < words.length; i++) words[i].classList.toggle('on', i < lit);
    };
    var onScroll = function () { if (!raf) raf = window.requestAnimationFrame(update); };
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll);
    update();
  }
})();
}

/* Projects: sector filters */
(function () {
  'use strict';
  var buttons = document.querySelectorAll('.filter-btn');
  var items = document.querySelectorAll('[data-filter]');
  var count = document.getElementById('filter-count');
  var empty = document.getElementById('filter-empty');
  var moreSection = document.getElementById('more-projects');
  if (!buttons.length) return;
  function apply(key) {
    var shown = 0;
    Array.prototype.forEach.call(items, function (el) {
      var match = key === 'all' || el.getAttribute('data-filter') === key;
      el.classList.toggle('is-hidden', !match);
      el.classList.remove('is-entering');
      if (match) {
        shown++;
        void el.offsetWidth; /* restart entrance animation */
        el.classList.add('is-entering');
        el.classList.add('is-in');
      }
    });
    if (moreSection) moreSection.hidden = !moreSection.querySelector('.more-card:not(.is-hidden)');
    if (count) count.textContent = shown + (shown === 1 ? ' project' : ' projects');
    if (empty) empty.classList.toggle('is-show', shown === 0);
  }
  Array.prototype.forEach.call(buttons, function (btn) {
    btn.addEventListener('click', function () {
      Array.prototype.forEach.call(buttons, function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
      apply(btn.getAttribute('data-key'));
    });
  });
  apply('all');
})();

/* Projects: links to a photo collection open it */
(function () {
  'use strict';
  function openFromHash() {
    var id = decodeURIComponent(window.location.hash.slice(1));
    if (id.indexOf('photos-') !== 0) return;
    var set = document.getElementById(id);
    if (set && set.tagName === 'DETAILS') set.open = true;
  }
  window.addEventListener('hashchange', openFromHash);
  Array.prototype.forEach.call(document.querySelectorAll('a[href^="#photos-"]'), function (a) {
    a.addEventListener('click', function () {
      var set = document.getElementById(a.getAttribute('href').slice(1));
      if (set) set.open = true;
    });
  });
  openFromHash();
})();

/* Experience: timeline progress line follows scroll */
(function () {
  'use strict';
  var tl = document.querySelector('.timeline');
  var bar = document.querySelector('.tl-progress');
  if (!tl || !bar) return;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduce) { bar.style.setProperty('--p', 1); return; }
  var raf = 0;
  function update() {
    raf = 0;
    var r = tl.getBoundingClientRect();
    var vh = window.innerHeight || document.documentElement.clientHeight;
    var p = (vh * 0.6 - r.top) / r.height;
    bar.style.setProperty('--p', Math.max(0, Math.min(1, p)).toFixed(3));
  }
  function onScroll() { if (!raf) raf = window.requestAnimationFrame(update); }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  update();
})();

/* Contact: copy-to-clipboard with graceful fallback */
(function () {
  'use strict';
  var toast = document.getElementById('toast');
  var timer = 0;
  function notify(msg) {
    if (!toast) return;
    toast.querySelector('span').textContent = msg;
    toast.classList.add('is-show');
    window.clearTimeout(timer);
    timer = window.setTimeout(function () { toast.classList.remove('is-show'); }, 2200);
  }
  function fallbackCopy(text) {
    var ta = document.createElement('textarea');
    ta.value = text; ta.setAttribute('readonly', '');
    ta.style.position = 'fixed'; ta.style.opacity = '0';
    document.body.appendChild(ta); ta.select();
    var ok = false;
    try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
    document.body.removeChild(ta);
    return ok;
  }
  Array.prototype.forEach.call(document.querySelectorAll('[data-copy]'), function (btn) {
    btn.addEventListener('click', function () {
      var text = btn.getAttribute('data-copy');
      var done = function () { notify('Copied: ' + text); };
      var fail = function () { if (fallbackCopy(text)) done(); else notify('Copy unavailable — ' + text); };
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(done, fail);
      } else { fail(); }
    });
  });
})();
