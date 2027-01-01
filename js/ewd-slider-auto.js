/* EWD: autoplay for the photo slider (photo strip under the programme cards).
   - advances every 5s, wraps from the last slide to the first
   - stops when the visitor touches the slider or presses an arrow, resumes 8s after the last interaction
   - stops while the slider is off screen (IntersectionObserver) and while the tab is hidden
   - does nothing when the visitor asks for reduced motion
   Safe on every page: it only acts when a .ewd-slider exists. */
(function () {
  'use strict';
  var INTERVAL = 5000;
  var RESUME = 8000;
  var reduce = window.matchMedia ? window.matchMedia('(prefers-reduced-motion: reduce)') : null;

  function initSlider(root) {
    if (root.__ewdAuto) return;
    var track = root.querySelector('.ewd-slides');
    if (!track) return;
    var slides = [].slice.call(track.children).filter(function (el) { return el.nodeType === 1; });
    if (slides.length < 2) return;
    root.__ewdAuto = true;

    var timer = null, paused = false, visible = true, resumeAt = 0;

    function slideWidth() {
      var r = slides[0].getBoundingClientRect().width;
      return r || track.clientWidth;
    }
    function step() {
      var w = slideWidth();
      if (!w) return;
      var i = Math.round(track.scrollLeft / w);
      var n = (i + 1) % slides.length;
      try {
        track.scrollTo({ left: Math.round(n * w), behavior: reduce && reduce.matches ? 'auto' : 'smooth' });
      } catch (e) {
        track.scrollLeft = Math.round(n * w);
      }
    }
    function stop() { if (timer) { clearInterval(timer); timer = null; } }
    function start() {
      stop();
      if (paused || !visible || document.hidden || (reduce && reduce.matches)) return;
      timer = setInterval(step, INTERVAL);
    }
    function hold() {
      paused = true;
      stop();
      resumeAt = Date.now() + RESUME;
      setTimeout(function () {
        if (Date.now() >= resumeAt - 60) { paused = false; start(); }
      }, RESUME + 80);
    }

    root.addEventListener('pointerdown', hold, { passive: true });
    root.addEventListener('touchstart', hold, { passive: true });
    root.addEventListener('wheel', hold, { passive: true });
    root.addEventListener('click', function (e) {
      var t = e.target;
      if (t && t.closest && t.closest('.ewd-nav,button')) hold();
    }, true);

    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          visible = en.isIntersecting;
          if (visible) start(); else stop();
        });
      }, { threshold: 0.2 }).observe(root);
    }
    document.addEventListener('visibilitychange', function () {
      if (document.hidden) stop(); else start();
    });
    if (reduce && reduce.addEventListener) {
      reduce.addEventListener('change', function () { if (reduce.matches) stop(); else start(); });
    }
    start();
  }

  function boot() {
    [].slice.call(document.querySelectorAll('.ewd-slider')).forEach(initSlider);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
  document.addEventListener('ewd:slider-added', boot);
})();
