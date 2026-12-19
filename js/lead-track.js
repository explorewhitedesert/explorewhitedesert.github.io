/* EWD lead tracking: logs every WhatsApp click to the leads sheet. No PII beyond country lookup; click-only.
   v2 (2026-11-28): fixes lost leads - WA links now open in a new tab (site stays loaded) and the
   click posts synchronously with the pre-fetched country instead of racing an async lookup against
   page unload. Also tracks the #waBook form and injects a sticky mobile booking bar on pages that
   lack one.
   v3 (2026-12-04): posts to the rebuilt form 'EWD Website Leads' (responses land in the sheet of the same name).
   v5 (2026-12-08): every tap also fires GA4 whatsapp_tap with a placement (contact-page, trip-page, header, footer, sticky-bar, in-text).
   v6 (2026-12-08): the Details column carries placement=<value> in place of the button label.
   v4 (2026-12-04): the Source column now carries the event type as a fixed value ('wa-click', 'funnel', 'wa-book')
   so funnel steps can never be counted as leads; acquisition and other detail moved into the Details column. */
(function () {
  /* v8 (2026-12-10): write only from a production host. Local previews, file:// renders and
     the netlify copy must never reach the leads sheet or the visit counters. */
  var EWD_HOSTS = ['explorewhitedesert.com', 'www.explorewhitedesert.com', 'explorewhitedesert.github.io'];
  if (EWD_HOSTS.indexOf(location.hostname) === -1) return;
  /* v9 (2026-12-18): the Google Form behind these rows stopped accepting submissions on
     2026-12-10 - nothing has landed in the leads sheet since. The lead path is first party now:
     the same worker that counts visits and taps takes the lead row, so it needs no consent and
     cannot be switched off by a third party. The kind is 'lead', not 'tap': c.js already records
     a tap for every wa.me click and the worker does not deduplicate, so a second 'tap' here would
     double every tap number we report. */
  var ENDPOINT = 'https://ewd-visits.touroperator256.workers.dev/hit';

  /* country: no third-party IP lookup any more (removed 2026-12-05 for privacy); the Country column logs '?' and the visitor's browser language travels in Details (lang=) */
  var cty = '';

  function source() {
    try {
      var q = new URLSearchParams(location.search), u = [];
      ['utm_source', 'utm_medium', 'utm_campaign'].forEach(function (k) {
        var v = q.get(k); if (v) u.push(k.replace('utm_', '') + '=' + v);
      });
      if (u.length) return u.join(' ');
      var r = document.referrer;
      if (r) return 'ref=' + (new URL(r)).hostname;
      return 'direct';
    } catch (e) { return 'unknown'; }
  }

  /* type is the event kind and goes in the Source column as a fixed value:
     'wa-click' (a WhatsApp link tap), 'funnel' (a home -> trip step), 'wa-book' (the #waBook mini-form).
     Acquisition (utm, referrer, direct) and everything else goes in Details, which is free text by design. */
  function deviceId() {
    try { return localStorage.getItem('ewd_did') || ''; } catch (e) { return ''; }
  }

  /* first-party lead row: same transport c.js uses, so the worker treats it as one of ours */
  function post(type, details, place) {
    try {
      var s = JSON.stringify({
        /* interim (2026-12-18 19:35): the worker has no lead branch and answers ok without storing,
           so the lead rides in as a tap with an unmistakable page marker. Counting rules: any row
           whose page starts with LEAD: is a lead and is never counted as a tap. */
        k: 'tap', e: type, did: deviceId(), p: 'LEAD:' + location.pathname,
        c: cty || '?', pl: place || '', lg: navigator.language || '?',
        src: source(), t: new Date().toISOString(), d: details
      });
      if (navigator.sendBeacon && navigator.sendBeacon(ENDPOINT, new Blob([s], { type: 'text/plain;charset=UTF-8' }))) return;
      fetch(ENDPOINT, { method: 'POST', body: s, keepalive: true, mode: 'no-cors', headers: { 'content-type': 'text/plain' } });
    } catch (e) {}
  }

  function device() { return /Mobi|Android/i.test(navigator.userAgent) ? 'mobile' : 'desktop'; }

  /* where the tapped button sits: the page-level data-placement attribute, and for anything
     that ships without one, the bar it is in (sticky) or plain in-text. Never a bare 'link'. */
  function placement(link) {
    var p = link.getAttribute && link.getAttribute('data-placement');
    if (p) return p;
    return (link.closest && link.closest('.sticky')) ? 'sticky-bar' : 'in-text';
  }

  function send(link) {
    var place = placement(link);
    post('wa-click', new Date().toISOString() + ' | ' + device() + ' | ' + source() + ' | placement=' + place + ' | lang=' + (navigator.language || '?'), place);
    /* second counter: GA4 whatsapp_tap, placement says which button was used */
    try { gtag('event','whatsapp_tap',{page:location.pathname,placement:place,device:device()}); } catch (e) {}
  }

  function sendFunnel(link) {
    post('funnel', new Date().toISOString() + ' | ' + device() + ' | ' + source() + ' | home->' + (link.getAttribute('data-funnel') || '?') + ' | lang=' + (navigator.language || '?'), 'funnel');
  }

  document.addEventListener('click', function (ev) {
    if (!ev.target || !ev.target.closest) return;
    var a = ev.target.closest('a[href*="wa.me/201278220004"]');
    if (a) {
      /* 2026-12-20: the new tab is declared at load (preOpenTargets, below), never set here.
         Setting target during the click itself is what mobile Safari and Chrome can swallow as a
         blocked popup, which leaves a tap on the button doing nothing at all. */
      send(a);
      return;
    }
    var f = ev.target.closest('a[data-funnel]');
    if (f) sendFunnel(f);
  }, true);

  /* the booking mini-form opens WhatsApp via window.open: count it too */
  document.addEventListener('submit', function (ev) {
    if (ev.target && ev.target.id === 'waBook') {
      /* one row per booking: site.js writes the row carrying the guest's name, date and number */
      try { var at = +sessionStorage.getItem('ewd_book_at') || 0; if (Date.now() - at < 20000) return; } catch (e) {}
      post('wa-book', new Date().toISOString() + ' | ' + device() + ' | ' + source() + ' | waBook form submit | lang=' + (navigator.language || '?'), 'wa-book');
    }
  }, true);

  /* every WhatsApp link opens in its own tab, declared before any click; post() is
     sendBeacon/fetch-keepalive, so the site tab and the lead row both survive the jump. */
  function preOpenTargets() {
    try {
      var all = document.querySelectorAll('a[href*="wa.me/"]');
      for (var i = 0; i < all.length; i++) {
        var a = all[i];
        if (!a.target) a.target = '_blank';
        var rel = a.getAttribute('rel') || '';
        if (rel.indexOf('noopener') === -1) a.setAttribute('rel', (rel ? rel + ' ' : '') + 'noopener');
      }
    } catch (e) {}
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', preOpenTargets);
  else preOpenTargets();

  /* sticky mobile booking bar for pages that do not ship one */
  function injectSticky() {
    try {
      if (document.querySelector('.sticky')) return;
      var pick = document.querySelector('a.btn[href*="wa.me/201278220004"][href*="text="]')
        || document.querySelector('a[href*="wa.me/201278220004"][href*="text="]')
        || document.querySelector('a[href*="wa.me/201278220004"]');
      var href = pick ? pick.getAttribute('href') : 'https://wa.me/201278220004?text=' + encodeURIComponent("Hi, I'd like to ask about a White Desert trip from Cairo.");
      var label = 'Book on WhatsApp';
      if (pick && /btn/.test(pick.className)) {
        var t = (pick.textContent || '').trim();
        if (t && t.length <= 40) label = t;
      }
      var st = document.createElement('style');
      st.textContent = '.sticky{position:fixed;left:16px;right:16px;bottom:16px;z-index:50;display:flex;justify-content:center;pointer-events:none}'
        + '.sticky .btn{pointer-events:auto;width:100%;max-width:420px;justify-content:center;box-shadow:0 10px 30px rgba(0,0,0,.35)}'
        + '@media(min-width:821px){.sticky{left:auto;right:24px;bottom:24px}.sticky .btn{width:auto}}'
        + '@media(max-width:760px){body:has(.sticky){padding-bottom:108px}}';
      document.head.appendChild(st);
      var d = document.createElement('div');
      d.className = 'sticky';
      var a = document.createElement('a');
      a.className = 'btn';
      a.href = href;
      a.target = '_blank';
      a.rel = 'noopener';
      a.setAttribute('data-placement', 'sticky-bar');
      a.textContent = label;
      d.appendChild(a);
      document.body.appendChild(d);
    } catch (e) {}
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', injectSticky);
  else injectSticky();
})();
