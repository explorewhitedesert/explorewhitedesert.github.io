/* Explore White Desert - lightweight gallery lightbox (no dependencies) */
(function () {
  'use strict';
  var css = '#ewd-lb{position:fixed;inset:0;background:rgba(8,6,4,.94);display:none;z-index:9999;align-items:center;justify-content:center;flex-direction:column;padding:20px;box-sizing:border-box}'
    + '#ewd-lb.on{display:flex}'
    + '#ewd-lb img{max-width:94vw;max-height:80vh;border-radius:10px;box-shadow:0 10px 40px rgba(0,0,0,.5)}'
    + '#ewd-lb .ewd-cap{color:#eee;font-size:.9rem;margin-top:12px;text-align:center;max-width:90vw}'
    + '#ewd-lb button{position:absolute;background:rgba(255,255,255,.08);border:0;color:#fff;cursor:pointer;border-radius:50%;width:44px;height:44px;font-size:22px;line-height:44px;text-align:center;padding:0}'
    + '#ewd-lb button:hover{background:rgba(255,255,255,.2)}'
    + '#ewd-lb .ewd-x{top:14px;right:14px}'
    + '#ewd-lb .ewd-p{left:10px;top:50%;transform:translateY(-50%)}'
    + '#ewd-lb .ewd-n{right:10px;top:50%;transform:translateY(-50%)}'
    + '.gal-grid figure>a{cursor:zoom-in}';
  var st = document.createElement('style');
  st.textContent = css;
  document.head.appendChild(st);

  var lb = document.createElement('div');
  lb.id = 'ewd-lb';
  lb.setAttribute('role', 'dialog');
  lb.setAttribute('aria-modal', 'true');
  lb.innerHTML = '<button class="ewd-x" aria-label="Close">&times;</button>'
    + '<button class="ewd-p" aria-label="Previous">&#8249;</button>'
    + '<img alt="">'
    + '<button class="ewd-n" aria-label="Next">&#8250;</button>'
    + '<div class="ewd-cap"></div>';
  document.body.appendChild(lb);

  var img = lb.querySelector('img');
  var cap = lb.querySelector('.ewd-cap');
  var items = [];
  var idx = -1;

  function show(i) {
    if (!items.length) return;
    idx = (i + items.length) % items.length;
    var a = items[idx];
    var im = a.querySelector('img');
    img.src = a.href;
    img.alt = im ? im.alt : '';
    var c = a.parentNode.querySelector('figcaption');
    cap.textContent = c ? c.textContent : (im ? im.alt : '');
  }
  function open(a) {
    items = Array.prototype.slice.call(document.querySelectorAll('.gal-grid a[href*="/img/"]'));
    show(items.indexOf(a));
    lb.classList.add('on');
    document.body.style.overflow = 'hidden';
  }
  function close() {
    lb.classList.remove('on');
    document.body.style.overflow = '';
    img.src = '';
  }

  document.addEventListener('click', function (e) {
    var a = e.target.closest ? e.target.closest('.gal-grid a[href*="/img/"]') : null;
    if (a) { e.preventDefault(); open(a); return; }
    if (!lb.classList.contains('on')) return;
    if (e.target === lb || e.target.closest('.ewd-x')) { close(); return; }
    if (e.target.closest('.ewd-p')) { show(idx - 1); return; }
    if (e.target.closest('.ewd-n')) { show(idx + 1); return; }
  });
  document.addEventListener('keydown', function (e) {
    if (!lb.classList.contains('on')) return;
    if (e.key === 'Escape') close();
    else if (e.key === 'ArrowLeft') show(idx - 1);
    else if (e.key === 'ArrowRight') show(idx + 1);
  });
})();
