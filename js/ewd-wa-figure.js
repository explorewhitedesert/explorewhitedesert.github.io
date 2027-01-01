/* EWD: Kareem's standing photo on the bottom WhatsApp bar.
   Additive: it does not touch wa-bar.js. It waits for #ewdWaBar to appear,
   then puts the cut-out figure on the bar's left edge and shifts the bar's
   text right so nothing sits under it. */
(function () {
  'use strict';
  if (window.__ewdWaFig) return;
  window.__ewdWaFig = true;

  var SRC_NEW = '/img/kareem-fig-2x.webp';
  var SRC_OLD = '/img/kimo-fig-2x.webp';

  function css() {
    if (document.getElementById('ewd-wa-fig-css')) return;
    var st = document.createElement('style');
    st.id = 'ewd-wa-fig-css';
    st.textContent =
      '#ewdWaBar{--ewd-fig-w:78px;--ewd-fig-h:90px}' +
      '@media(min-width:768px){#ewdWaBar{--ewd-fig-w:96px;--ewd-fig-h:110px}}' +
      '#ewdWaBar .ewd-wa-fig{position:absolute;left:12px;bottom:0;height:var(--ewd-fig-h);width:auto;' +
        'max-width:var(--ewd-fig-w);object-fit:contain;object-position:bottom left;pointer-events:none;' +
        'border:0;border-radius:0;box-shadow:none;background:none;z-index:2}' +
      '#ewdWaBar{padding-left:calc(var(--ewd-fig-w) + 18px)!important}' +
      '#ewdWaBar .ewd-wa-context{padding-left:0}' +
      '@media(max-width:359px){#ewdWaBar .ewd-wa-fig{display:none}' +
        '#ewdWaBar{padding-left:14px!important}}';
    document.head.appendChild(st);
  }

  function attach(bar) {
    if (!bar || bar.querySelector('.ewd-wa-fig')) return;
    css();
    var img = document.createElement('img');
    img.className = 'ewd-wa-fig';
    img.alt = '';
    img.setAttribute('aria-hidden', 'true');
    img.decoding = 'async';
    img.src = SRC_NEW;
    img.addEventListener('error', function once() {
      img.removeEventListener('error', once);
      img.src = SRC_OLD;
    });
    bar.appendChild(img);
  }

  function scan() {
    var bar = document.getElementById('ewdWaBar');
    if (bar) attach(bar);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', scan);
  else scan();

  if (window.MutationObserver) {
    new MutationObserver(function (records) {
      for (var i = 0; i < records.length; i++) {
        var added = records[i].addedNodes;
        for (var j = 0; j < added.length; j++) {
          var n = added[j];
          if (n.nodeType !== 1) continue;
          if (n.id === 'ewdWaBar') { attach(n); return; }
          if (n.querySelector && n.querySelector('#ewdWaBar')) { attach(n.querySelector('#ewdWaBar')); return; }
        }
      }
    }).observe(document.documentElement, { childList: true, subtree: true });
  }
})();
