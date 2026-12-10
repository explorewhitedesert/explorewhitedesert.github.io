/* Defer decorative video until the visitor interacts, the clip nears the viewport,
   or the page has painted and settled. Hero band videos wait for interaction only. */
(function(){
  function play(v){if(v.hasAttribute('data-autoplay')){var p=v.play();if(p&&p.catch)p.catch(function(){});}}
  function start(v){
    if(v.dataset.deferred)return;v.dataset.deferred='1';
    if(v.dataset.poster&&!v.poster)v.poster=v.dataset.poster;
    if(v.dataset.src&&!v.src)v.src=v.dataset.src;
    play(v);
  }
  window.ewdStartVideo=start;
  var vs=[].slice.call(document.querySelectorAll('video[data-defer]'));
  var heroes=[].slice.call(document.querySelectorAll('video[data-defer-hero]'));
  function go(){vs.forEach(start);}
  function goHero(){
    if(window.ewdPickHero)window.ewdPickHero();
    heroes.forEach(function(v){v.dataset.deferred='1';play(v);});
  }
  ['pointerdown','touchstart','keydown','scroll'].forEach(function(t){
    window.addEventListener(t,function(){go();goHero();},{passive:true,once:true});
  });
  if(vs.length&&'IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){start(e.target);io.unobserve(e.target);}});},{rootMargin:'600px'});
    vs.forEach(function(v){io.observe(v);});
  }
  var near=[].slice.call(document.querySelectorAll('video[data-defer-near]'));
  if(near.length&&'IntersectionObserver' in window){
    var io2=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){start(e.target);io2.unobserve(e.target);}});},{rootMargin:'600px'});
    near.forEach(function(v){io2.observe(v);});
  }
  var idle=function(){go();};
  if(vs.length){
    if(document.readyState==='complete'){if(window.requestIdleCallback)requestIdleCallback(idle,{timeout:3000});else setTimeout(idle,2000);}
    else window.addEventListener('load',function(){if(window.requestIdleCallback)requestIdleCallback(idle,{timeout:3000});else setTimeout(idle,2000);},{once:true});
  }

  /* landscape band video: play as soon as it is near the viewport or the visitor touches the page */
  var bands=[].slice.call(document.querySelectorAll('.vband video'));
  if(bands.length){
    function bandPlay(v){var p=v.play();if(p&&p.catch)p.catch(function(){});}
    ['pointerdown','touchstart','scroll','keydown'].forEach(function(t){window.addEventListener(t,function(){bands.forEach(bandPlay);},{passive:true,once:true});});
    if('IntersectionObserver' in window){
      var io3=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){bandPlay(e.target);io3.unobserve(e.target);}});},{rootMargin:'200px'});
      bands.forEach(function(v){io3.observe(v);});
    } else { bands.forEach(bandPlay); }
  }
})();

/* Never show a black box: if the band video has no frame after 1.5s, keep the poster. */
(function () {
  function guard(v) {
    var band = v.closest ? v.closest('.vband') : null;
    if (!band) return;
    var painted = false;
    function ok() { painted = true; band.classList.remove('vband-novideo'); }
    ['loadeddata', 'playing', 'timeupdate'].forEach(function (e) { v.addEventListener(e, ok, { once: true }); });
    if (v.readyState >= 2) ok();
    setTimeout(function () { if (!painted) band.classList.add('vband-novideo'); }, 1500);
  }
  function run() { [].slice.call(document.querySelectorAll('.vband video')).forEach(guard); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run);
  else run();
})();
