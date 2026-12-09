/* Defer decorative video (and its poster) until the page has painted and settled,
   the visitor interacts, or the clip nears the viewport. */
(function(){
  function start(v){
    if(v.dataset.deferred)return;v.dataset.deferred='1';
    if(v.dataset.poster&&!v.poster)v.poster=v.dataset.poster;
    if(v.dataset.src&&!v.src)v.src=v.dataset.src;
    if(v.hasAttribute('data-autoplay')){var p=v.play();if(p&&p.catch)p.catch(function(){});}
  }
  var vs=[].slice.call(document.querySelectorAll('video[data-defer]'));
  if(!vs.length)return;
  var go=function(){vs.forEach(start);};
  var once=function(){go();};
  ['pointerdown','touchstart','keydown','scroll'].forEach(function(t){window.addEventListener(t,once,{passive:true,once:true});});
  if('IntersectionObserver'in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){start(e.target);io.unobserve(e.target);}});},{rootMargin:'600px'});
    vs.forEach(function(v){io.observe(v);});
  }
  var idle=function(){if(window.requestIdleCallback)requestIdleCallback(go,{timeout:3000});else setTimeout(go,2000);};
  if(document.readyState==='complete')idle();else window.addEventListener('load',idle,{once:true});
})();
