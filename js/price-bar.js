/* Mobile price bar: two-day program page and the booking page only.
   Sits above the existing bottom WhatsApp bar, and slides away while the booking form is on screen. */
(function () {
  function ready(fn) {
    if (document.readyState !== 'loading') fn();
    else document.addEventListener('DOMContentLoaded', fn);
  }
  ready(function () {
    var target = document.getElementById('askForm') ? '#askForm' : (document.getElementById('book') ? '#book' : null);
    if (!target) return;
    if (document.querySelector('.ewd-pb')) return;

    var bar = document.createElement('div');
    bar.className = 'ewd-pb';
    var pageName = (document.title || 'White Desert safari').split('|')[0].replace(/\s+/g, ' ').trim();
    var dateMsg = 'Hello! I was reading "' + pageName + '" on explorewhitedesert.com and I would like to ask about dates for this trip.';
    var dateHref = 'https://wa.me/201278220004?text=' + encodeURIComponent(dateMsg) +
      '&utm_source=website&utm_medium=whatsapp&utm_campaign=dates';
    bar.innerHTML = '<div class="ewd-pb-p"><span class="ewd-pb-from">from</span>' +
      '<span class="ewd-pb-amt">$135</span><span class="ewd-pb-per">per person</span></div>' +
      '<a class="ewd-pb-b" href="' + dateHref + '" rel="noopener" data-placement="price-bar"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.7 14.9L2 22l5.3-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3.1.8.8-3-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.6-6.1c-.3-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.4-3c-.3-.4 0-.5.1-.7l.4-.5c.1-.2.1-.3 0-.5l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.9 11.9 0 0 0 4.5 4 5.3 5.3 0 0 0 3.2.7 2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.3-.2-.6-.3z"/></svg>Book on WhatsApp</a>';
    document.body.appendChild(bar);

    function fixedBottom() {
      var best = 0;
      ['.sticky', '.waCta'].forEach(function (sel) {
        var e = document.querySelector(sel);
        if (!e) return;
        var cs = getComputedStyle(e);
        if (cs.position === 'fixed' && cs.display !== 'none' && cs.visibility !== 'hidden') {
          var h = e.getBoundingClientRect().height;
          if (h > best) best = h;
        }
      });
      return best;
    }
    function place() {
      document.documentElement.style.setProperty('--pbB', fixedBottom() + 'px');
    }
    place();
    window.addEventListener('resize', place, { passive: true });
    window.addEventListener('scroll', place, { passive: true });

    /* Hide while the booking form is on screen. Checked on scroll rather than with an
       IntersectionObserver, because the deferred photos above it shift the page as they load. */
    var tgt = document.querySelector(target);
    var ticking = false;
    function inView() {
      if (!tgt) return false;
      var r = tgt.getBoundingClientRect();
      return r.top < window.innerHeight - 120 && r.bottom > 0;
    }
    function sync() {
      bar.classList.toggle('hide', inView());
      ticking = false;
    }
    function queue() {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(sync);
    }
    sync();
    window.addEventListener('scroll', queue, { passive: true });
    window.addEventListener('resize', queue, { passive: true });
  });
})();
