/* Load below-the-fold images only when they come near the viewport.
   The markup carries data-src / data-srcset; width and height stay on the tag
   so the layout does not move. */
(function(){
  var imgs=[].slice.call(document.querySelectorAll('img[data-src],img[data-srcset]'));
  if(!imgs.length)return;
  function show(img){
    if(img.dataset.loaded)return;
    img.dataset.loaded='1';
    if(img.dataset.srcset){img.srcset=img.dataset.srcset;}
    if(img.dataset.src){img.src=img.dataset.src;}
  }
  function check(){
    var vh=window.innerHeight||document.documentElement.clientHeight;
    for(var i=0;i<imgs.length;i++){
      var img=imgs[i];
      if(img.dataset.loaded)continue;
      var r=img.getBoundingClientRect();
      if(r.bottom>-600&&r.top<vh+600) show(img);
    }
  }
  var queued=false;
  function onScroll(){
    if(queued)return;queued=true;
    (window.requestAnimationFrame||function(f){setTimeout(f,16)})(function(){queued=false;check();});
  }
  window.addEventListener('scroll',onScroll,{passive:true});
  window.addEventListener('resize',onScroll,{passive:true});
  window.addEventListener('load',check,{once:true});
  check();
})();
