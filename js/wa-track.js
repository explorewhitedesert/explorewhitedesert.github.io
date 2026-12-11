/* EWD WhatsApp click counter (GoatCounter events). Counts taps on direct wa.me booking links.
   Event 'whatsapp-click' (total, page path in the title) and 'wa-click-<page path>' (per page). Click-only, no personal data. */
(function () {
  /* v8 (2026-12-10): write only from a production host. Local previews, file:// renders and
     the netlify copy must never reach the leads sheet or the visit counters. */
  var EWD_HOSTS = ['explorewhitedesert.com', 'www.explorewhitedesert.com', 'explorewhitedesert.github.io'];
  if (EWD_HOSTS.indexOf(location.hostname) === -1) return;
  var GC = 'https://explorewhitedesert-github.goatcounter.com/count';
  function optedOut() {
    try {
      if (location.search.indexOf('noga=1') > -1) return true;
      if (localStorage.getItem('wd_noga') === '1') return true;
    } catch (e) {}
    return false;
  }
  function ensure() {
    if (optedOut()) return;
    if (window.goatcounter && window.goatcounter.count) return;
    if (document.querySelector('script[data-goatcounter]') || document.getElementById('ewd-gc')) return;
    var s = document.createElement('script');
    s.id = 'ewd-gc'; s.async = true; s.src = '//gc.zgo.at/count.js'; s.setAttribute('data-goatcounter', GC);
    document.head.appendChild(s);
  }
  function count(p) {
    try { if (window.goatcounter && window.goatcounter.count) { window.goatcounter.count(p); return true; } } catch (e) {}
    return false;
  }
  ensure();
  document.addEventListener('click', function (ev) {
    if (optedOut()) return;
    var a = ev.target && ev.target.closest ? ev.target.closest('a[href*="wa.me/"]') : null;
    if (!a || /wa\.me\/\?/.test(a.getAttribute('href') || '')) return;
    var page = location.pathname;
    count({ path: 'whatsapp-click', title: page, event: true });
    count({ path: 'wa-click-' + page, title: page, event: true });
    if (a.className && /(^|\s)waCta-g(\s|$)/.test(a.className)) {
      count({ path: 'guide-request', title: page, event: true });
    }
  }, true);
})();
