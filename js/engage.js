/* EWD engagement: visible time-on-page + pages-per-session -> leads sheet. Free, no cookies. */
(function () {
  if (/[?&]skipgc/.test(location.search)) return; /* agent QA exclusion */
  var EP = "https://docs.google.com/forms/d/e/1FAIpQLSfNq0vO6vQ_xnKRbRfdsKi-5nTCpWVfWoUap0wNBNiPXUkz6g/formResponse";
  var F_PAGE = "entry.1939704440", F_SRC = "entry.1845683284", F_CTY = "entry.1095789539", F_DET = "entry.349734728";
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
  } catch (e) {}
})();

/* EWD conversion events: form_start (first interaction with a booking or enquiry form) and form_submit.
   Fire-and-forget to GA4; no field values are read or sent. */
(function () {
  if (typeof window.gtag !== "function") return;
  var started = {};
  function mark(f, name) {
    var key = f.id || name;
    if (started[key]) return;
    started[key] = 1;
    window.gtag("event", "form_start", { form_id: key, form_name: name });
  }
  function wire(f, name) {
    if (!f) return;
    var onFirst = function () { mark(f, name); };
    f.addEventListener("focusin", onFirst, true);
    f.addEventListener("input", onFirst, true);
    f.addEventListener("submit", function () {
      window.gtag("event", "form_submit", { form_id: f.id || name, form_name: name });
    });
  }
  function init() {
    wire(document.getElementById("waBook"), "booking_whatsapp");
    wire(document.getElementById("enqForm"), "enquiry_email");
    document.querySelectorAll("form").forEach(function (f) {
      if (f.id === "waBook" || f.id === "enqForm") return;
      if (f.querySelector("input[type=date],input[type=email],textarea")) wire(f, f.id || "other_form");
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();

/* EWD conversion layer: page-specific WhatsApp prefill + above-the-fold availability box. */
(function () {
  if (/[?&]skipconv/.test(location.search)) return;
  var NUM = "201278220004";
  function tripName() {
    var h = document.querySelector("h1");
    var t = h ? h.textContent : document.title;
    t = (t || "White Desert trip").replace(/\s+/g, " ").trim();
    return t.length > 90 ? t.slice(0, 90).trim() : t;
  }
  function price() {
    var el = document.querySelector('[data-offer="price"]');
    var src = el ? el.textContent : document.body.textContent.slice(0, 4000);
    var m = src.match(/\$\s?(\d{2,4})/);
    return m ? "$" + m[1] : "";
  }
  function link(text) {
    return "https://wa.me/" + NUM + "?text=" + encodeURIComponent(text);
  }
  function baseMsg() {
    var p = price();
    return "Hi Explore White Desert! I'm looking at " + tripName() + (p ? " (" + p + " per person)" : "") + ". ";
  }
  function initSticky() {
    var a = document.querySelector('.sticky a[href*="wa.me/' + NUM + '"]');
    if (!a) {
      var wrap = document.createElement("div");
      wrap.className = "sticky";
      a = document.createElement("a");
      a.className = "btn";
      a.rel = "noopener";
      a.textContent = "Book on WhatsApp";
      wrap.appendChild(a);
      document.body.appendChild(wrap);
    }
    a.href = link(baseMsg() + "My dates: ");
  }
  function track(name, params) {
    try {
      window.dataLayer = window.dataLayer || [];
      window.dataLayer.push(Object.assign({ event: name }, params || {}));
      if (window.gtag) window.gtag("event", name, params || {});
    } catch (e) {}
  }
  function initWaTracking() {
    document.addEventListener("click", function (e) {
      var a = e.target && e.target.closest ? e.target.closest('a[href*="wa.me"]') : null;
      if (!a) return;
      var placement = a.closest("#ewdAvail") ? "availability_box" : (a.closest("#ewdSticky") || a.closest(".ewd-sticky") ? "sticky" : "inline");
      track("whatsapp_click", { page: location.pathname, placement: placement, link_text: (a.textContent || "").trim().slice(0, 60) });
    }, true);
  }
  function availability() {
    if (document.getElementById("ewdAvail")) return;
    var anchor = document.querySelector('[data-offer="price"]');
    if (!anchor || !anchor.parentNode) return;
    var box = document.createElement("div");
    box.id = "ewdAvail";
    box.style.cssText = "display:flex;flex-wrap:wrap;gap:10px;align-items:end;margin:14px 0 18px;padding:14px;background:#fffdf9;border:1px solid rgba(43,28,16,.18);border-radius:14px;max-width:560px";
    box.innerHTML =
      '<label style="flex:1 1 140px;font-weight:700;font-size:.9rem">Your name<input id="ewdName" type="text" autocomplete="name" placeholder="Name" style="display:block;width:100%;margin-top:6px;padding:11px 12px;border:1px solid rgba(43,28,16,.25);border-radius:10px;font:inherit;background:#fff"></label>' +
      '<label style="flex:1 1 140px;font-weight:700;font-size:.9rem">Your date<input id="ewdDate" type="date" style="display:block;width:100%;margin-top:6px;padding:11px 12px;border:1px solid rgba(43,28,16,.25);border-radius:10px;font:inherit;background:#fff"></label>' +
      '<label style="flex:0 1 110px;font-weight:700;font-size:.9rem">People<select id="ewdPpl" style="display:block;width:100%;margin-top:6px;padding:11px 12px;border:1px solid rgba(43,28,16,.25);border-radius:10px;font:inherit;background:#fff"><option>1</option><option selected>2</option><option>3</option><option>4</option><option>5</option><option>6</option><option>7</option><option>8</option><option>9</option><option>10</option></select></label>' +
      '<a id="ewdGo" class="btn" rel="noopener" style="flex:1 1 100%;justify-content:center">Check availability on WhatsApp</a>' +
      '<div style="flex:1 1 100%;font-size:.9rem;color:#5a5044;line-height:1.55">' +
        '<span id="ewdPriceLine" style="font-weight:700;color:#2b1c10"></span> ' +
        'Everything on the trip is in that price: the 4x4 from Cairo and back, your Bedouin guide, the camp, and all meals. You pay after the trip, and you choose the date.' +
      '</div>' +
      '<div style="flex:1 1 100%;font-size:.9rem;color:#5a5044;line-height:1.55">' +
        'Your guide is from a Bedouin family in Bahariya who has crossed this desert for generations. 5.0 on TripAdvisor, 12 reviews.' +
      '</div>' +
      '<div style="flex:1 1 100%;font-size:.9rem;color:#5a5044;line-height:1.55;border-left:3px solid #e0a94f;padding-left:10px">' +
        '\u201cA beautiful, peaceful, moonlit night in the White Desert, with tea by the fire. Karim was a great guide.\u201d \u2014 Flo K, TripAdvisor, November 2026' +
      '</div>';
    var h1 = document.querySelector("h1");
    if (h1 && h1.parentNode) {
      h1.parentNode.insertBefore(box, h1.nextSibling);
      box.style.margin = "12px 0 16px";
      if (window.innerWidth < 700) box.style.padding = "12px";
    } else {
      anchor.parentNode.insertBefore(box, anchor.nextSibling);
    }
    var go = box.querySelector("#ewdGo");
    var pl = box.querySelector("#ewdPriceLine");
    if (pl) pl.textContent = price() ? price() + " per person." : "The price is on this page.";
    function refresh() {
      var d = box.querySelector("#ewdDate").value;
      var p = box.querySelector("#ewdPpl").value;
      var n = box.querySelector("#ewdName").value.trim();
      var when = d ? " on " + d : "";
      go.href = link(baseMsg() + (n ? "Name: " + n + ". " : "") + "Date" + when + ", " + p + " " + (p === "1" ? "person" : "people") + ". Is it available?");
    }
    box.querySelector("#ewdName").addEventListener("input", refresh);
    box.querySelector("#ewdDate").addEventListener("change", function () { refresh(); track("availability_box_used", { page: location.pathname, field: "date", has_date: !!this.value }); });
    box.querySelector("#ewdPpl").addEventListener("change", function () { refresh(); track("availability_box_used", { page: location.pathname, field: "people", people: this.value }); });
    box.querySelector("#ewdGo").addEventListener("click", function () {
      track("availability_submit", {
        page: location.pathname,
        has_date: !!box.querySelector("#ewdDate").value,
        has_name: !!box.querySelector("#ewdName").value.trim(),
        people: box.querySelector("#ewdPpl").value
      });
    });
    refresh();
  }
  function init() { try { initWaTracking(); initSticky(); availability(); } catch (e) {} }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
