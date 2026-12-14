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
    bar.innerHTML = '<span class="ewd-pb-p">from <b>$95</b> per person</span>' +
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

    var tgt = document.querySelector(target);
    if (tgt && 'IntersectionObserver' in window) {
      new IntersectionObserver(function (entries) {
        entries.forEach(function (x) { bar.classList.toggle('hide', x.isIntersecting); });
      }, { threshold: 0.05 }).observe(tgt);
    }
  });
})();
