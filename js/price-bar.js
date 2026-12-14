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
    bar.innerHTML = '<span class="ewd-pb-p"><span class="ewd-pb-in"><span class="ewd-pb-price">from <b>$125</b> per person</span>' +
      '<a class="ewd-pb-d" href="' + dateHref + '" rel="noopener">Ask about your date</a></span></span>' +
      '<a class="ewd-pb-b" href="' + target + '">See dates and book</a>';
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
