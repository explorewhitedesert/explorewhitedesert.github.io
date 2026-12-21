/* EWD exit-intent (desktop) and deep-scroll sheet (mobile): one tap to WhatsApp.
   Copy is taken from the page itself (its own promise line and its own button label),
   so nothing is translated here and nothing is invented. Once per session. */
(function () {
  var HOSTS = ['explorewhitedesert.com', 'www.explorewhitedesert.com', 'explorewhitedesert.github.io'];
  if (HOSTS.indexOf(location.hostname) === -1) return;
   var heroH1=document.querySelector('body.home .hero.hero-home h1.hero-h1-a');if(heroH1)requestAnimationFrame(function(){requestAnimationFrame(function(){heroH1.style.animationPlayState='running';});});
  var KEY = 'wd_conv_shown';
  try { if (sessionStorage.getItem(KEY)) return; } catch (e) {}
  function waHref() {
    var a = document.querySelector('.sticky a[href*="wa.me/"]') || document.querySelector('a[href*="wa.me/"]');
    return a ? a.getAttribute('href') : 'https://wa.me/201278220004';
  }
  function label() {
    var a = document.querySelector('.sticky a[href*="wa.me/"]');
    var t = a ? a.textContent.trim() : '';
    if (!t) { var b = document.querySelector('.waCta-b'); t = b ? b.textContent.trim() : ''; }
    return t || 'WhatsApp';
  }
  function promise() {
    var p = document.querySelector('.promise');
    return p ? p.textContent.trim() : '';
  }
  function confirmText() {
    var c = document.querySelector('.confirm') || document.querySelector('.waCta-p');
    return c ? c.textContent.trim() : '';
  }
  function build() {
    var d = document.createElement('div');
    d.className = 'wdSheet';
    d.setAttribute('role', 'dialog');
    d.innerHTML = '<div class="wdSheet-in"><button class="wdSheet-x" type="button" aria-label="Close">&times;</button>' +
                  '<p class="wdSheet-t"></p><a class="wdSheet-b" rel="noopener"></a></div>';
    var t = promise() || confirmText();
    var tp = d.querySelector('.wdSheet-t');
    if (t) tp.textContent = t; else tp.style.display = 'none';
    var b = d.querySelector('.wdSheet-b');
    b.textContent = label(); b.href = waHref();
    d.querySelector('.wdSheet-x').addEventListener('click', function () { d.remove(); });
    d.addEventListener('click', function (e) { if (e.target === d) d.remove(); });
    document.body.appendChild(d);
    try { sessionStorage.setItem(KEY, '1'); } catch (e) {}
  }
  var done = false;
  function once() { if (done) return; done = true; build(); }
  /* the sheet never opens on its own: no exit intent, no deep-scroll trigger. It only appears
     when something on the page asks for it, through window.ewdOpenSheet(). */
  window.ewdOpenSheet = once;
})();
