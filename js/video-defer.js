/* Defer decorative video until the page has painted and settled, or the visitor interacts. */
(function(){
  function start(v){
    if(v.dataset.deferred)return;v.dataset.deferred='1';
    if(v.dataset.src&&!v.src)v.src=v.dataset.src;
    var p=v.play();if(p&&p.catch)p.catch(function(){});
  }
  var vs=[].slice.call(document.querySelectorAll('video[data-defer]'));
  if(!vs.length)return;
  var go=function(){vs.forEach(start);};
  var cleanup=function(){['pointerdown','touchstart','keydown','scroll'].forEach(function(t){window.removeEventListener(t,once);});};
  var once=function(){go();cleanup();};
  ['pointerdown','touchstart','keydown','scroll'].forEach(function(t){window.addEventListener(t,once,{passive:true,once:true});});
  var idle=function(){if(window.requestIdleCallback)requestIdleCallback(go,{timeout:3000});else setTimeout(go,2000);};
  if(document.readyState==='complete')idle();else window.addEventListener('load',idle,{once:true});
})();
