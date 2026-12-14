
/* Article templates at desktop width: the WhatsApp card lives in the right rail as a real sticky
   block, beside the reader from the top of the article, instead of only appearing at the bottom of
   the viewport. It is built from the same card the rest of the site uses, so the label, the number
   and the tracking placement are identical. Below 1200px, and on every non-article template, the
   fixed card is untouched and keeps its show-on-scroll behaviour. */
(function () {
  var timer = null;
  function build() {
    var wide = window.matchMedia('(min-width:1200px)').matches;
    var wrap = document.querySelector('body > article') || document.querySelector('article');
    var src = document.querySelector('.sticky');
    var isArticle = !!wrap && !document.querySelector('.cols') && !!document.querySelector('article, main h1, h1');
    var rail = document.querySelector('.ewd-rail');
    if (!wide || !isArticle || !src || !src.innerHTML) {
      if (rail) rail.parentNode.removeChild(rail);
      document.body.classList.remove('ewd-rail-on');
      return;
    }
    if (rail) return;
    var card = document.createElement('div');
    card.className = 'ewd-rail';
    card.setAttribute('aria-label', 'Book on WhatsApp');
    card.innerHTML = '<div class="ewd-rail-in">' + src.innerHTML + '</div>';
    wrap.appendChild(card);
    document.body.classList.add('ewd-rail-on');
  }
  function go() { clearTimeout(timer); timer = setTimeout(build, 120); }
  if (document.readyState !== 'loading') go(); else document.addEventListener('DOMContentLoaded', go);
  window.addEventListener('resize', go, { passive: true });
})();
