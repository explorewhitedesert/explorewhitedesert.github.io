/* Hero rope: a photograph of a real hemp rope hung from a fixed point and moved with CSS 3D
   transforms - pendulum sway while it hangs, a lean and a slight stretch while it is pulled, then a
   spring back. Kimo's chat reveal follows the same pull. No canvas, no WebGL, transforms only. */
(function(){
  var hero=document.querySelector('.hero.hero-home');
  var rope=document.getElementById('kimoRopeBtn');
  var stage=document.getElementById('kimoStage');
  if(!hero||!rope||!stage) return;

  var r3d=rope.querySelector('.kimo-rope-3d');
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var raf=null, onScreen=true, revealed=false;
  var rz=0,tz=0,vtz=0, vrz=0, rx=0, vrx=0, sy=1, vsy=0, dragging=false, startX=0, dragDx=0;

  function clamp(v,a,b){ return v<a?a:(v>b?b:v); }
  function setVars(){
    r3d.style.setProperty('--rz',rz.toFixed(3)+'deg');
    r3d.style.setProperty('--rx',rx.toFixed(3)+'deg');
    r3d.style.setProperty('--sy',sy.toFixed(4));
    rope.style.setProperty('--shx',(9+rz*0.62).toFixed(2)+'px');
    rope.style.setProperty('--shrz',(rz*0.45).toFixed(2)+'deg');
    rope.style.setProperty('--shsy',(0.96+(sy-1)*1.4).toFixed(3));
    r3d.style.setProperty('--sheen',(rz*0.30).toFixed(2)+'px');
    // tassel trails the cord: slower spring, fed by the cord's current angle
    vtz=(vtz+(rz-tz)*0.085)*0.875; tz+=vtz;
    rope.style.setProperty('--tz',(tz*1.15).toFixed(3)+'deg');
  }
  /* idle: a slow pendulum. pulled: it leans and stretches with the finger.
     Either way the values are driven by a spring, so the release overshoots and settles. */
  function frame(now){
    var t=now/1000;
    var tRz = dragging ? clamp(dragDx*0.22,-17,17) : 1.7*Math.sin(t*0.62)+0.55*Math.sin(t*1.43+1.1);
    var tRx = dragging ? clamp(Math.abs(dragDx)*0.30,0,14) : 1.0*Math.sin(t*0.47+0.6);
    var tSy = dragging ? 1+clamp(Math.abs(dragDx)/220,0,0.055) : 1;
    vrz=(vrz+(tRz-rz)*0.16)*0.80; rz+=vrz;
    vrx=(vrx+(tRx-rx)*0.16)*0.80; rx+=vrx;
    vsy=(vsy+(tSy-sy)*0.14)*0.74; sy+=vsy;
    setVars();
    raf=(onScreen&&!revealed)?requestAnimationFrame(frame):null;
  }
  function start(){ if(!raf&&!reduce&&!revealed) raf=requestAnimationFrame(frame); }
  function stop(){ if(raf){ cancelAnimationFrame(raf); raf=null; } }
  setVars();

  if('IntersectionObserver' in window){
    new IntersectionObserver(function(es){ onScreen=es[0].isIntersecting; if(onScreen) start(); else stop(); },{threshold:0}).observe(hero);
  }
  document.addEventListener('visibilitychange',function(){ document.hidden?stop():start(); });

  /* ---------- drag ---------- */
  rope.addEventListener('pointerdown',function(e){
    dragging=true; startX=e.clientX; dragDx=0;
    try{ rope.setPointerCapture(e.pointerId); }catch(err){}
    e.preventDefault();
  });
  rope.addEventListener('pointermove',function(e){
    if(!dragging) return;
    dragDx=e.clientX-startX;
    if(reduce){ rz=clamp(dragDx*0.22,-17,17); setVars(); }
    if(Math.abs(dragDx)>34) reveal();
    e.preventDefault();
  });
  function release(){
    if(!dragging) return;
    dragging=false;
    var pull=Math.abs(dragDx);
    dragDx=0;
    if(pull>18) reveal();
    start();
  }
  rope.addEventListener('pointerup',release);
  rope.addEventListener('pointercancel',release);
  rope.addEventListener('lostpointercapture',release);
  rope.addEventListener('click',function(e){ e.preventDefault(); reveal(); });
  rope.addEventListener('keydown',function(e){
    if(e.key==='Enter'||e.key===' '){ e.preventDefault(); reveal(); }
  });

  /* ---------- the chat reveal: one fixed box, one line at a time ---------- */
  var lines=[].slice.call(stage.querySelectorAll('.kimo-line'));
  lines.forEach(function(el){ el.dataset.text=el.textContent.replace(/\s+/g,' ').trim(); el.textContent=''; });
  var timers=[], typing=false, idx=0, hold=null;

  function clearTimers(){ timers.forEach(clearTimeout); timers=[]; }
  function showOnly(n){
    lines.forEach(function(el,i){ el.classList.toggle('show',i===n); });
  }
  function fillLine(n){
    clearTimers(); typing=false;
    var el=lines[n];
    showOnly(n);
    el.classList.remove('typing');
    el.textContent=el.dataset.text;
    placeChat();
  }
  var wa=stage.querySelector('.kimo-wa');
  var waSrc=document.querySelector('.sticky a[href*="wa.me/"]:not(.kimo-wa)')||
            document.querySelector('a[href*="wa.me/"]:not(.kimo-wa)');
  if(wa){ if(waSrc){ wa.setAttribute('href',waSrc.getAttribute('href')); } else { wa.parentNode.removeChild(wa); wa=null; } }
  function showWa(){
    if(!wa||wa.classList.contains('on')) return;
    wa.classList.add('on');
    placeChat();
    timers.push(setTimeout(placeChat,140));
    timers.push(setTimeout(placeChat,400));
  }
  function fillAll(){ fillLine(lines.length-1); idx=lines.length-1; showWa(); }
  function loadPhoto(){
    var img=stage.querySelector('.kimo-fig'), pic=stage.querySelector('.kimo-pic');
    if(pic&&!pic.dataset.loaded){
      pic.dataset.loaded='1';
      var srcs=pic.querySelectorAll('source[data-srcset]');
      for(var i=0;i<srcs.length;i++) srcs[i].setAttribute('srcset',srcs[i].dataset.srcset);
      if(img&&img.dataset.srcset) img.setAttribute('srcset',img.dataset.srcset);
    }
    if(img&&!img.getAttribute('src')&&img.dataset.src) img.src=img.dataset.src;
  }
  function typeLine(n){
    var el=lines[n], lastH=0;
    showOnly(n);
    el.classList.remove('typing');
    el.textContent='';
    el.classList.add('typing');
    el.innerHTML='<span class="kimo-dots"><i></i><i></i><i></i></span>';
    typing=true;
    placeChat();
    timers.push(setTimeout(function(){
      el.classList.remove('typing');
      var txt=el.dataset.text, c=0;
      (function tick(){
        c++;
        el.textContent=txt.slice(0,c);
        var h=el.offsetHeight;
        if(h!==lastH){ lastH=h; placeChat(); }
        if(c<txt.length){
          var ch=txt.charAt(c-1), d=34+Math.random()*16-8;
          if(ch===',') d+=170;
          else if(ch==='.'||ch==='!'||ch==='?') d+=290;
          timers.push(setTimeout(tick,d));
        } else {
          typing=false;
          placeChat();
          if(n<lines.length-1) hold=setTimeout(function(){ nextLine(); },1500+Math.min(1100,txt.length*9));
          else hold=setTimeout(showWa,700);
        }
      })();
    },820));
  }
  function nextLine(){
    if(idx>=lines.length-1) return;
    idx++;
    typeLine(idx);
  }
  function skip(){
    /* tap: finish this line now, then run the rest of the sequence quickly */
    if(typing){ fillLine(idx); }
    if(idx<lines.length-1){ clearTimers(); timers.push(setTimeout(nextLine,700)); }
    else { clearTimers(); showWa(); }
  }
  /* silhouette of the cutout, as fractions of its box: [y, left edge] measured from the alpha channel */
  var EDGE=[[0.008,0.577],[0.038,0.451],[0.086,0.430],[0.124,0.458],[0.144,0.401],[0.153,0.359],
            [0.173,0.261],[0.190,0.204],[0.210,0.148],[0.230,0.120],[0.30,0.052],[0.45,0.020],[1,0.020]];
  function edgeAt(f){
    for(var i=1;i<EDGE.length;i++){
      if(f<=EDGE[i][0]){
        var a=EDGE[i-1],b=EDGE[i],t=(f-a[0])/((b[0]-a[0])||1);
        return a[1]+(b[1]-a[1])*t;
      }
    }
    return EDGE[EDGE.length-1][1];
  }
  function placeChat(){
    var wrap=stage.querySelector('.kimo-figwrap'), chat=stage.querySelector('.kimo-chat');
    if(!wrap||!chat) return;
    var wr=wrap.getBoundingClientRect(), sr=stage.getBoundingClientRect();
    var fig=wrap.querySelector('.kimo-fig');
    var figW=(fig&&fig.offsetWidth)||wr.width, figH=wr.height;
    var figL=wr.right-figW, figT=wr.top;
    var MOUTH=0.126;
    var mouthY=figT+figH*MOUTH;
    var mouthX=figL+figW*edgeAt(MOUTH);
    var minTop=sr.top+58;                            /* 12px clear of the Menu button */
    var right=Math.round(mouthX-34);                 /* fixed edge for every line: no sideways jump */
    var w=Math.max(180,Math.min(430,right-(sr.left+12)));
    chat.style.width=w+'px';
    var h=chat.offsetHeight||54;
    /* the lowest y where his body is still 6px clear of the bubble edge */
    var bottom=Math.round(mouthY);
    for(var y=Math.round(mouthY);y<figT+figH;y++){
      if(figL+figW*edgeAt((y-figT)/figH) < right+6) break;
      bottom=y;
    }
    var top=Math.round(bottom-h);
    if(top<minTop) top=Math.round(minTop);
    chat.style.left=Math.round(right-w-sr.left)+'px';
    chat.style.top=Math.round(top-sr.top)+'px';
    var tail=Math.min(h-12,Math.round(mouthY-top));
    chat.style.setProperty('--tail', Math.max(18,tail)+'px');
    chat.setAttribute('data-shoulder', String(Math.round(figL+figW*edgeAt(Math.min(0.999,(top+h-figT)/figH))-right)));
  }
  function reveal(){
    if(revealed) return;
    revealed=true;
    stop();
    /* freeze the photo that is showing so the hero does not slide to a night frame under the panel */
    var onSlide=hero.querySelector('.hc-slide.is-on');
    if(onSlide) onSlide.classList.add('kimo-pin');
    loadPhoto();
    /* the foreground crest is the same photo, scaled and blurred, so it always matches the frame on screen */
    var fg=stage.querySelector('.kimo-fg'), onImg=onSlide&&onSlide.querySelector('img');
    if(fg&&onImg){ fg.src=onImg.currentSrc||onImg.src; }
    stage.classList.add('on');
    hero.classList.add('kimo-on');
    stage.removeAttribute('aria-hidden');
    rope.setAttribute('aria-expanded','true');
    placeChat();
    setTimeout(placeChat,60);
    setTimeout(placeChat,1000);
    if(reduce) fillAll(); else { idx=0; typeLine(0); }
  }
  function hide(){
    revealed=false;
    clearTimers(); typing=false; idx=0;
    stage.classList.remove('on');
    hero.classList.remove('kimo-on');
    var pin=hero.querySelector('.hc-slide.kimo-pin'); if(pin) pin.classList.remove('kimo-pin');
    stage.setAttribute('aria-hidden','true');
    rope.setAttribute('aria-expanded','false');
    if(wa) wa.classList.remove('on');
    lines.forEach(function(el){ el.classList.remove('show','typing'); el.textContent=''; });
    start();
  }
  stage.addEventListener('click',function(e){
    if(e.target.closest('.kimo-x')) return;
    if(typing||idx<lines.length-1){ e.preventDefault(); e.stopPropagation(); skip(); return; }
    if(e.target===stage) hide();
  },true);
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(function(){
    if(revealed) placeChat();
  });
  stage.querySelector('.kimo-x').addEventListener('click',hide);
  document.addEventListener('keydown',function(e){ if(e.key==='Escape'&&revealed) hide(); });

  /* keep the rope hanging in the sky band, clear of the header row, at any width */
  function position(){
    var bar=document.querySelector('.head-fix')||document.querySelector('.nav');
    if(window.innerWidth>=901&&bar){
      var t=bar.getBoundingClientRect().bottom-hero.getBoundingClientRect().top+12;
      rope.style.top=Math.round(t)+'px';
    } else { rope.style.top=''; }
  }
  position();
  window.addEventListener('resize',position);
  window.addEventListener('resize',function(){ if(revealed) placeChat(); });

  /* the figure is fetched only when the rope is pulled, then kept warm */
  function prefetch(){
    var img=stage.querySelector('.kimo-fig');
    if(img&&!img.getAttribute('src')&&img.dataset.src){ var p=new Image(); p.src=img.dataset.src; }
  }
  if('requestIdleCallback' in window) requestIdleCallback(prefetch,{timeout:3500});
  else setTimeout(prefetch,2500);

  for(var k=0;k<90;k++) simulate();
  draw();
  start();
})();
