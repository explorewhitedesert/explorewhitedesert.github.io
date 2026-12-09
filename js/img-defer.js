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
  if(!('IntersectionObserver' in window)){imgs.forEach(show);return;}
  var io=new IntersectionObserver(function(entries){
    entries.forEach(function(e){
      if(e.isIntersecting){show(e.target);io.unobserve(e.target);}
    });
  },{rootMargin:'600px 0px'});
  imgs.forEach(function(img){io.observe(img);});
})();
