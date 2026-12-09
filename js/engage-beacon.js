/* EWD engagement beacon: visible time-on-page + pages-per-session -> leads sheet (our own Google Form).
   Tracker only: reads the clock and posts on pagehide. It never touches links or styling.
   2026-12-08: repointed from a second form whose owner we could not name. Free, no cookies. */
(function () {
  if (/[?&]skipgc/.test(location.search)) return; /* agent QA exclusion */
  var EP = "https://docs.google.com/forms/d/e/1FAIpQLSf-ukbLXpC4UqQMBjHrF0pYpE0o9QTgnPGENGoKSvuEMXvgEA/formResponse";
  var F_PAGE = "entry.1115922708", F_SRC = "entry.2127690704", F_CTY = "entry.587235531", F_DET = "entry.155425549";
  try {
    var t0 = performance.now(), vis = document.visibilityState === "visible", acc = 0, last = t0;
    function tick() { var n = performance.now(); if (vis) acc += n - last; last = n; }
    document.addEventListener("visibilitychange", function () { tick(); vis = document.visibilityState === "visible"; });
    var pc = 1;
    try { pc = (+sessionStorage.getItem("ewd_pc") || 0) + 1; sessionStorage.setItem("ewd_pc", pc); } catch (e) {}
    var cty = ""; /* no third-party IP country lookup (removed 2026-12-05); language travels in the details */
    var sent = false;
    function send() {
      tick();
      if (sent) return; sent = true;
      var sec = Math.round(acc / 1000);
      var src = "direct", m = location.search.match(/utm_source=([^&]+)/);
      if (m) src = decodeURIComponent(m[1]);
      else if (document.referrer) { try { src = new URL(document.referrer).hostname; } catch (e) {} }
      var mob = /Mobi|Android/i.test(navigator.userAgent) ? "mobile" : "desktop";
      var det = "engagement | " + sec + "s visible | page " + pc + " in session | " + mob + " | lang=" + navigator.language;
      try {
        var fd = new FormData();
        fd.append(F_PAGE, location.pathname);
        fd.append(F_SRC, src);
        fd.append(F_CTY, cty);
        fd.append(F_DET, det);
        navigator.sendBeacon(EP, fd);
      } catch (e) {}
    }
    window.addEventListener("pagehide", send);
})();
