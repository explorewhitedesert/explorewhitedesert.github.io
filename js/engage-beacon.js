/* EWD tap counter: WhatsApp and call taps go to the visits Worker, so every tap lands in one dashboard.
   Payload {"k":"tap","t":"wa"|"call","p":"<page path>"}. Fire and forget: the tap is never blocked.
   The floating WhatsApp button is a <button>, not a link, so site.js counts that one itself. */
(function () {
  var EP = "https://ewd-visits.touroperator256.workers.dev/hit";
  function send(t) {
    try {
      var body = JSON.stringify({ k: "tap", t: t, p: location.pathname });
      if (navigator.sendBeacon) {
        navigator.sendBeacon(EP, new Blob([body], { type: "text/plain;charset=UTF-8" }));
        return;
      }
      fetch(EP, { method: "POST", mode: "no-cors", body: body, keepalive: true });
    } catch (e) {}
  }
  document.addEventListener("click", function (ev) {
    var a = ev.target && ev.target.closest ? ev.target.closest("a[href]") : null;
    if (!a) return;
    var h = a.getAttribute("href") || "";
    if (h.indexOf("wa.me/") !== -1 || h.indexOf("api.whatsapp.com") !== -1) send("wa");
    else if (h.indexOf("tel:") === 0) send("call");
  }, true);
})();
