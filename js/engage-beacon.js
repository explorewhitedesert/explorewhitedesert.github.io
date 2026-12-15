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

/* hero button gate, for the pages that do not load engage.js (the homepages).
   While the hero's own button is on screen the sticky bar stays out of the way, so the
   same call to action is never offered twice at once (Kareem, 16 Dec). The rule is
   injected here so the gate works without depending on a stylesheet the page may not load. */
(function(){try{
  if(document.getElementById('ewd-gate-css'))return;
  var st=document.createElement('style'); st.id='ewd-gate-css';
  st.textContent='html.hero-cta-onscreen body .sticky:not(.sticky-cover){visibility:hidden!important;opacity:0!important;pointer-events:none!important}';
  document.head.appendChild(st);
  var cta=document.querySelector('header.hero a.hero-cta,header.subhero a.hero-cta,div.hero a.hero-cta,header.hero a.bkbtn,header.subhero a.bkbtn,div.hero a.bkbtn,header.hero a.btn-wa,header.subhero a.btn-wa,div.hero a.btn-wa');
  if(!cta) return;
  var root=document.documentElement;
  function set(on){ if(on) root.classList.add('hero-cta-onscreen'); else root.classList.remove('hero-cta-onscreen'); }
  set(true);
  if('IntersectionObserver' in window){
    new IntersectionObserver(function(es){ for(var i=0;i<es.length;i++) set(es[i].isIntersecting); },{rootMargin:'0px 0px -10% 0px'}).observe(cta);
  }
}catch(e){}})();
