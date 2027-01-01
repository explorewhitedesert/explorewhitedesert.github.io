/* Phone-only companion to the page's own WhatsApp booking link. */
(function () {
  'use strict';
  if (window.__ewdWaBar) return;
  window.__ewdWaBar = true;
  var mobile = window.matchMedia('(max-width: 767px)');
  var initialized = false;
  var hideTimer = null, timerHidden = false;
  function run() {
    if (initialized || !mobile.matches) return;
    var all = [].slice.call(document.querySelectorAll('a[href*="wa.me/"]'));
    function eligible(a) {
      if (a.closest('.sticky,.ewd-wa-fab,#ewdWaBar,footer') || a.dataset.placement === 'guide') return false;
      try { var url = new URL(a.href); return url.protocol === 'https:' && url.hostname === 'wa.me' && /^\/\d+\/?$/.test(url.pathname); } catch (_) { return false; }
    }
    var links = all.filter(eligible);
    var priority = ['#bookblock a, a[data-placement="bookblock"]', '.hero-cta a.btn-wa, a.hero-cta, header.hero a.btn-wa, header.subhero a.btn-wa', '.bookcard a, .cta-band a.btn, .feat-cta a.btn-wa', 'a[data-placement="header"], a.nav-cta'];
    var labelOf = function (a) {
      /* The header button holds two labels, the long phrase and the short one, and CSS shows one of
         them. A hidden element's innerText falls back to all its text, so read the label that is
         actually on screen instead of both run together. */
      var l = a.querySelector && a.querySelector('.cta-l'), s = a.querySelector && a.querySelector('.cta-s');
      if (l && s) {
        var useShort = false;
        try { useShort = getComputedStyle(s).display !== 'none'; } catch (_) {}
        return ((useShort ? s : l).textContent || '').trim().replace(/\s+/g, ' ');
      }
      return (a.innerText || a.textContent || a.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ');
    };
    function readable(a) { var s = labelOf(a); return s && !/^whats\s*app$/i.test(s) && !/^\+?[\d\s-]+$/.test(s); }
    var source;
    priority.some(function (selector) { source = links.find(function (a) { return a.matches(selector) && readable(a); }); return !!source; });
    source = source || links.find(readable) || links[0];
    if (!source || !labelOf(source)) return;
    initialized = true;
    var root = document.documentElement;
    var css = document.createElement('style');
    css.textContent = '#ewdWaBar{display:none}@media(max-width:767px){' +
      'html.ewd-wa-mobile body .sticky{display:none!important}' +
      '#ewdWaBar:not([hidden]){display:block;position:fixed;inset-inline:0;bottom:var(--ewd-wa-bottom,0px);box-sizing:border-box;z-index:9980;background:#f7f1e7;padding:8px 14px calc(8px + env(safe-area-inset-bottom));box-shadow:0 -1px 0 rgba(43,28,16,.16)}' +
      '#ewdWaBar a{box-sizing:border-box!important;display:flex!important;align-items:center!important;justify-content:center!important;gap:9px!important;min-height:52px!important;white-space:nowrap!important;overflow:hidden!important;width:auto!important;margin-left:var(--ewd-btn-left,0px);margin-right:var(--ewd-btn-right,0px);padding:8px 12px!important;border-radius:14px!important;background:#167a43!important;color:#fff!important;font-weight:700!important;font-size:1rem!important;line-height:1.2!important;text-decoration:none!important;text-align:center!important;opacity:1!important}' +
      '#ewdWaBar a span{overflow:hidden;text-overflow:ellipsis;min-width:0}' +
      '#ewdWaBar a:focus-visible{outline:3px solid #25211d;outline-offset:2px}' +
      '#ewdWaBar svg{width:20px;height:20px;flex:none}#ewdWaBar .ewd-wa-context{display:flex;justify-content:center;flex-wrap:wrap;gap:2px 9px;font-size:.75rem;text-align:center;margin:0 var(--ewd-copy-right,0px) 5px var(--ewd-copy-left,0px)}' +
      'html.ewd-wa-space body::after{content:"";display:block;height:var(--ewd-wa-height,84px);pointer-events:none}}';
    document.head.appendChild(css);
    css.textContent += '#ewdWaBar,#kimoPop{transition:opacity .25s ease}' +
      'html.ewd-wa-asleep #ewdWaBar,html.ewd-wa-asleep #kimoPop,html.ewd-wa-asleep #kimoPop .kp-say{opacity:0!important;visibility:hidden!important;pointer-events:none!important}' +
      'html.ewd-wa-asleep.ewd-wa-space body::after{height:0!important}' +
      '@media (prefers-reduced-motion: reduce){#ewdWaBar,#kimoPop{transition:none!important}}';
    var bar = document.createElement('div'); bar.id = 'ewdWaBar'; bar.hidden = true;
    var old = document.querySelector('#stickyBar');
    if (old) {
      var context = document.createElement('div'); context.className = 'ewd-wa-context';
      [].slice.call(old.querySelectorAll('.promise,.sticky-price,.pay')).forEach(function (el) {
        var text = (el.textContent || '').trim(); if (!text) return;
        var span = document.createElement('span'); span.textContent = text; context.appendChild(span);
      });
      if (context.firstChild) bar.appendChild(context);
    }
    var a = document.createElement('a'); a.href = source.href; a.rel = 'noopener'; a.target = '_blank'; a.dataset.placement = 'wa-bar';
    a.innerHTML = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.5 15.3L2 22l4.8-1.4A10 10 0 1 0 12 2zm0 2a8 8 0 1 1-4.1 14.8l-.4-.2-2.6.8.8-2.5-.2-.4A8 8 0 0 1 12 4z"/></svg>';
    var label = document.createElement('span'); label.textContent = labelOf(source); a.appendChild(label); bar.appendChild(a); document.body.appendChild(bar);
    var cookie = document.getElementById('wdCookie');
    var header = document.querySelector('nav.nav,.ewd-nav');
    var pop = document.getElementById('kimoPop');
    function shown(el) {
      if (!el || el.closest('[hidden]')) return false;
      for (var n = el; n && n.nodeType === 1; n = n.parentElement) {
        var s = getComputedStyle(n);
        if (s.display === 'none' || s.visibility !== 'visible' || +s.opacity < 0.08 || s.contentVisibility === 'hidden') return false;
      }
      return true;
    }
    var queued = false;
    function sync() {
      queued = false;
      root.classList.toggle('ewd-wa-mobile', mobile.matches);
      if (!mobile.matches) { bar.hidden = true; root.classList.remove('ewd-wa-space'); return; }
      var v = window.visualViewport;
      var top = v ? v.offsetTop : 0;
      var bottom = v ? top + v.height : innerHeight;
      var cr = shown(cookie) ? cookie.getBoundingClientRect() : null;
      var floor = cr && cr.bottom >= bottom - 8 ? Math.min(bottom, cr.top) : bottom;
      var hr = shown(header) ? header.getBoundingClientRect() : null;
      var ceiling = hr && hr.bottom > top && hr.top <= top + 50 ? Math.max(top, hr.bottom) : top;
      var match = links.some(function (link) {
        var r = link.getBoundingClientRect();
        if (r.width < 180 || r.height < 44 || r.right <= 0 || r.left >= innerWidth) return false;
        if (Math.max(0, Math.min(r.bottom, floor) - Math.max(r.top, ceiling)) < r.height * .7) return false;
        return shown(link);
      });
      var focus = document.activeElement;
      var editing = focus && focus.matches && focus.matches('input,textarea,select,[contenteditable=true]');
      var keyboard = editing && v && v.height < innerHeight * .8;
      var shouldShow = !(match || keyboard || floor - ceiling < 145 || !!(pop && pop.getAttribute('aria-expanded') === 'true'));
      bar.hidden = !shouldShow || asleep;
      /* 2026-12-20: the bar shows on scroll, then steps aside after five seconds so the guest can
         read the page. The next scroll brings it back. */
      if (shouldShow && !asleep) {
        if (hideTimer) clearTimeout(hideTimer);
        hideTimer = setTimeout(sleep, 5000);
      } else if (hideTimer) { clearTimeout(hideTimer); hideTimer = null; }
      bar.style.setProperty('--ewd-wa-bottom', Math.max(0, Math.ceil(innerHeight - floor)) + 'px');
      if (!bar.hidden) {
        // The guide stays where it is. Move the CTA and its text away from its painted boxes,
        // or step aside entirely if the remaining lane is too narrow for a useful button.
        var kit = shown(pop) ? [pop,pop.querySelector('.kp-say')].filter(shown).map(function (el) {return el.getBoundingClientRect();}) : [];
        function reserve(el, prefix) {
          if (!el) return 0;
          var row = el.getBoundingClientRect(), left = 0, right = 0;
          kit.forEach(function (r) {
            if (Math.min(r.bottom,row.bottom) <= Math.max(r.top,row.top) || r.width < 10 || r.right <= 0 || r.left >= innerWidth) return;
            if (r.left + r.width / 2 < innerWidth / 2) left = Math.max(left, Math.ceil(r.right));
            else right = Math.max(right, Math.ceil(innerWidth - r.left));
          });
          bar.style.setProperty('--ewd-' + prefix + '-left', left + 'px');
          bar.style.setProperty('--ewd-' + prefix + '-right', right + 'px');
          return left + right;
        }
        var contextRow = bar.querySelector('.ewd-wa-context');
        reserve(contextRow,'copy');
        if (innerWidth - reserve(a,'btn') - 28 < 185) bar.hidden = true;
        root.style.setProperty('--ewd-wa-height', (bar.offsetHeight + Math.max(0, Math.ceil(innerHeight - floor))) + 'px');
      }
      // Keep the space once measured, avoiding a jump when the CTA appears near the page end.
      // While asleep the bar is gone, so its reserved space goes with it.
      if (asleep) root.classList.remove('ewd-wa-space'); else root.classList.add('ewd-wa-space');
    }
    function queue() { timerHidden = false; if (!queued) { queued = true; requestAnimationFrame(sync); } }
    /* 2027-01-01: five quiet seconds and the bar, the guide and his bubble all fade away together;
       any scroll or touch brings the three back at once and restarts the count. Nothing sleeps while
       the guest is reading the end of the page, filling a form, or has Kareem's chat open. */
    var asleep = false;
    function guarded() {
      var focus = document.activeElement;
      var editing = focus && focus.matches && focus.matches('input,textarea,select,[contenteditable=true]');
      var vv = window.visualViewport;
      var nearBottom = (window.pageYOffset + (vv ? vv.height : innerHeight)) >= (document.documentElement.scrollHeight - 60);
      var popOpen = pop && pop.getAttribute('aria-expanded') === 'true';
      return !!(editing || nearBottom || popOpen);
    }
    function sleep() {
      hideTimer = null;
      if (guarded()) { queue(); return; }
      asleep = true; timerHidden = true;
      root.classList.add('ewd-wa-asleep');
      if (pop) pop.style.setProperty('visibility','hidden','important');
      root.style.removeProperty('--ewd-wa-height');
      setTimeout(function () {
        if (!asleep) return;
        bar.hidden = true;
        if (pop) pop.style.setProperty('display','none','important');
        root.classList.remove('ewd-wa-space');
      }, 260);
    }
    function wake() {
      if (!asleep) { queue(); return; }
      asleep = false; timerHidden = false;
      root.classList.remove('ewd-wa-asleep');
      if (pop) { pop.style.removeProperty('visibility'); pop.style.removeProperty('display'); }
      bar.hidden = false;
      queue();
    }
    sync();
    window.addEventListener('scroll', wake, {passive:true}); window.addEventListener('resize', queue);
    window.addEventListener('touchstart', wake, {passive:true});
    window.addEventListener('pointerdown', wake, {passive:true});
    window.addEventListener('keydown', wake);
    window.addEventListener('load', queue, {once:true}); document.addEventListener('toggle', queue, true);
    document.addEventListener('focusin', queue); document.addEventListener('focusout', queue);
    if (window.visualViewport) { window.visualViewport.addEventListener('resize', queue); window.visualViewport.addEventListener('scroll', queue); }
    var watched = new Set();
    links.forEach(function (link) { for (var n = link; n && n !== root; n = n.parentElement) watched.add(n); });
    if (cookie) watched.add(cookie);
    if (pop) watched.add(pop);
    if (window.MutationObserver) {
      var changes = new MutationObserver(queue);
      watched.forEach(function (n) { changes.observe(n,{attributes:true,attributeFilter:['class','style','hidden','open','aria-expanded']}); });
    }
    function onMotion(e) { if (watched.has(e.target)) queue(); }
    document.addEventListener('transitionend', onMotion, true);
    document.addEventListener('animationend', onMotion, true);
    if (window.IntersectionObserver) { var intersections = new IntersectionObserver(queue,{threshold:[0,.7,1]}); links.forEach(function (l) { intersections.observe(l); }); }
    if (window.ResizeObserver) { var observer = new ResizeObserver(queue); if (cookie) observer.observe(cookie); if (header) observer.observe(header); }
    if (mobile.addEventListener) mobile.addEventListener('change', queue);
  }
  if (mobile.addEventListener) mobile.addEventListener('change', run);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run, {once:true}); else run();
})();


(function(){
function paintGreen(a) {
  a.classList.add("wa-green-cta");
  var S = a.style, IMP = "important";
  S.setProperty("display", "inline-flex", IMP);
  S.setProperty("align-items", "center", IMP);
  S.setProperty("justify-content", "center", IMP);
  S.setProperty("min-height", "52px", IMP);
  S.setProperty("padding", "14px 22px", IMP);
  S.setProperty("border", "0", IMP);
  S.setProperty("border-radius", "999px", IMP);
  S.setProperty("background", "#0f7a3d", IMP);
  S.setProperty("color", "#fff", IMP);
  S.setProperty("font-weight", "700", IMP);
  S.setProperty("font-size", ".98rem", IMP);
  S.setProperty("line-height", "1.2", IMP);
  S.setProperty("text-decoration", "none", IMP);
  S.setProperty("box-shadow", "none", IMP);
  S.setProperty("max-width", "100%", IMP);
  S.setProperty("box-sizing", "border-box", IMP);
  S.setProperty("text-align", "center", IMP);
  var pa = a.parentElement ? getComputedStyle(a.parentElement).textAlign : "";
  if (pa === "center") {
    S.setProperty("display", "flex", IMP);
    S.setProperty("width", "max-content", IMP);
    S.setProperty("margin", "10px auto 0", IMP);
  }
  a.setAttribute("data-wa-green", "");
}
function isGreen(c) {
  var m = /rgba?\((\d+), (\d+), (\d+)/.exec(c || "");
  if (!m) return false;
  var r = +m[1], g = +m[2], b = +m[3];
  return g >= 100 && r <= 90 && b <= 140 && g - r >= 40;
}
function offscreen(a) {
  if (!a.getClientRects().length) return true;
  var pos = getComputedStyle(a).position;
  if (pos === "fixed" || pos === "sticky") return true;
  if (a.closest && (a.closest(".sticky") || a.closest("#ewdSticky") || a.closest(".nav") || a.closest("nav") || a.closest(".ewd-top") || a.closest(".topline") || a.closest("#ewdWaBar") || a.closest(".wa-chic"))) return true;
  return false;
}
function ensureGreenWa() {
  function filled(c) { return c && !/rgba\(0, 0, 0, 0\)/.test(c) && !/transparent/.test(c); }
  var card = document.querySelector(".ewd-ask a[href*='wa.me']");
  if (card && !offscreen(card) && !isGreen(getComputedStyle(card).backgroundColor)) paintGreen(card);
  var all = document.querySelectorAll("a[href*='wa.me']"), i, a, cs;
  for (i = 0; i < all.length; i++) {
    a = all[i];
    if (offscreen(a)) continue;
    if (isGreen(getComputedStyle(a).backgroundColor)) return;
  }
  var pick = null, wapick = null, fallback = null, txt, isWa;
  for (i = 0; i < all.length; i++) {
    a = all[i];
    if (offscreen(a)) continue;
    cs = getComputedStyle(a);
    txt = (a.textContent || "") + " " + (a.getAttribute("aria-label") || "");
    isWa = /whatsapp|whats|\u0648\u0627\u062a\u0633/i.test(txt);
    if (!filled(cs.backgroundColor)) {
      if (isWa && !wapick) wapick = a;
      if (!pick) pick = a;
    }
    if (!fallback) fallback = a;
  }
  a = wapick || pick || fallback;
  if (!a) return;
  paintGreen(a);
}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",function(){try{ensureGreenWa()}catch(e){}});else{try{ensureGreenWa()}catch(e){}}
})();
