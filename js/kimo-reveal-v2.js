/* Hero rope: a hanging three-strand rope simulated as a segmented chain (verlet, free in two
   axes, wind on the tail, secondary motion after a pull) and Kimo's chat reveal.
   No libraries, nothing loads until the rope is pulled. */
(function(){
  var hero=document.querySelector('.hero.hero-home');
  var rope=document.getElementById('kimoRopeBtn');
  var stage=document.getElementById('kimoStage');
  var popEl=document.getElementById('kimoPop');
  if(!hero||!stage) return;

  var stop=function(){}, start=function(){};
  if(rope){
  var cv=rope.querySelector('canvas'), g=cv.getContext('2d');
  var W=132,H=200,L=118,ax=104,N=18,seg=L/N;
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var dpr=Math.min(window.devicePixelRatio||1,2);
  cv.width=W*dpr; cv.height=H*dpr; g.scale(dpr,dpr);

  var pts=[], old=[], dragIdx=-1, dragX=0, dragY=0, grabX=0, grabY=0, dragging=false, revealed=false;
  var t0=performance.now(), raf=null, onScreen=true;
  for(var i=0;i<=N;i++){ pts.push({x:ax,y:i*seg}); old.push({x:ax,y:i*seg}); }

  /* ---------- rope simulation ---------- */
  function simulate(){
    var t=(performance.now()-t0)/1000;
    for(var i=1;i<=N;i++){
      var vx=pts[i].x-old[i].x, vy=pts[i].y-old[i].y;
      old[i].x=pts[i].x; old[i].y=pts[i].y;
      var wind=(Math.sin(t*0.85+i*0.19)*0.07+Math.sin(t*2.05+i*0.43)*0.03)*(i/N);
      pts[i].x+=vx*0.984+wind*0.9;
      pts[i].y+=vy*0.984+0.62;
    }
    for(var it=0;it<6;it++){
      pts[0].x=ax; pts[0].y=0;
      for(var i=0;i<N;i++){
        var a=pts[i], b=pts[i+1];
        var dx=b.x-a.x, dy=b.y-a.y, d=Math.sqrt(dx*dx+dy*dy)||1e-6;
        var f=(d-seg)/d*(i?0.5:1);
        var ox=dx*f, oy=dy*f;
        if(i){ a.x+=ox; a.y+=oy; b.x-=ox; b.y-=oy; } else { b.x-=ox; b.y-=oy; }
      }
      if(dragIdx>=0){ pts[dragIdx].x=dragX; pts[dragIdx].y=dragY; }
    }
    for(var i=1;i<=N;i++){
      pts[i].x=Math.max(9,Math.min(W-9,pts[i].x));
      pts[i].y=Math.min(H-4,pts[i].y);
    }
  }

  function perpAt(i){
    var a=pts[Math.max(0,i-1)], b=pts[Math.min(N,i+1)];
    var dx=b.x-a.x, dy=b.y-a.y, d=Math.sqrt(dx*dx+dy*dy)||1;
    return {x:-dy/d,y:dx/d};
  }
  function strand(off,phase,t,style,width){
    g.beginPath();
    for(var i=0;i<=N;i++){
      var o=off+Math.sin(i/N*11-phase)*2.6;
      var p=perpAt(i), x=pts[i].x+p.x*o, y=pts[i].y+p.y*o;
      i?g.lineTo(x,y):g.moveTo(x,y);
    }
    g.strokeStyle=style; g.lineWidth=width; g.stroke();
  }

  /* ---------- rope drawing: a thin cream curtain cord ---------- */
  function draw(){
    g.clearRect(0,0,W,H);
    var t=(performance.now()-t0)/1000;
    var ph=t*2.4;
    g.lineCap='round'; g.lineJoin='round';

    /* soft dark backing so the cord separates from a bright sky */
    g.beginPath(); g.moveTo(pts[0].x,pts[0].y);
    for(var i=1;i<=N;i++) g.lineTo(pts[i].x,pts[i].y);
    g.strokeStyle='rgba(24,15,7,.34)'; g.lineWidth=10.5; g.stroke();

    var body=['#efe2c6','#cbb08a','#7a6242'];
    var lit=['rgba(255,252,240,','rgba(255,246,224,','rgba(248,236,210,'];
    for(var s2=0;s2<3;s2++){
      var off=(s2-1)*5.0;
      strand(off,ph,t,body[s2],5.0);
      strand(off-1.3,ph,t,lit[s2]+(0.40+0.28*Math.max(0,Math.sin(t*1.5-s2*1.2))).toFixed(2)+')',1.5);
      strand(off+2.0,ph,t,'rgba(26,15,5,.50)',1.5);
    }
    /* glint sliding down the lit strand */
    var j=((t*0.5)%1)*N, i0=Math.floor(j), i1=Math.min(N,i0+2);
    g.beginPath();
    for(var i=i0;i<=i1;i++){
      var p=perpAt(i), o=-4.1;
      var x=pts[i].x+p.x*o, y=pts[i].y+p.y*o;
      i===i0?g.moveTo(x,y):g.lineTo(x,y);
    }
    g.strokeStyle='rgba(255,251,238,.5)'; g.lineWidth=1.8; g.stroke();

    /* brass ferrule at the tip, then a short tassel that lags behind the cord */
    var e=pts[N], tilt=Math.max(-1,Math.min(1,(e.x-ax)/40));
    var pn=perpAt(N);
    var fx=e.x, fy=e.y;
    g.save();
    g.translate(fx,fy);
    g.rotate(Math.atan2(e.x-pts[N-3].x, Math.max(1,(e.y-pts[N-3].y))));
    /* ferrule */
    g.beginPath(); g.rect(-4.6,-2.0,9.2,13.0);
    var fg=g.createLinearGradient(-4.6,0,4.6,0);
    fg.addColorStop(0,'#8d6a24'); fg.addColorStop(.32,'#f6df9a');
    fg.addColorStop(.58,'#c9a34a'); fg.addColorStop(1,'#6f4f16');
    g.fillStyle=fg; g.fill();
    g.strokeStyle='rgba(42,26,8,.7)'; g.lineWidth=1; g.stroke();
    /* tassel: a few short strands fanning out */
    var sway=Math.sin(t*1.6)*1.5+tilt*2.2;
    for(var k=-2;k<=2;k++){
      g.beginPath();
      g.moveTo(k*1.5,10.6);
      g.quadraticCurveTo(k*2.6+sway*0.5,17.5,k*3.4+sway,24.5-Math.abs(k)*1.4);
      g.strokeStyle=k===0?'#efe2c6':(k<0?'#d8c2a0':'#c3aa84');
      g.lineWidth=2.3; g.stroke();
    }
    g.beginPath(); g.rect(-3.4,8.6,6.8,3.4);
    g.fillStyle='#b08a35'; g.fill();
    g.restore();
  }

  function step(){ simulate(); draw(); raf=(onScreen&&!revealed)?requestAnimationFrame(step):null; }
  start=function(){ if(!raf&&!reduce&&!revealed) raf=requestAnimationFrame(step); };
  stop=function(){ if(raf){ cancelAnimationFrame(raf); raf=null; } };

  if('IntersectionObserver' in window){
    new IntersectionObserver(function(es){ onScreen=es[0].isIntersecting; if(onScreen) start(); else stop(); },{threshold:0}).observe(hero);
  }
  document.addEventListener('visibilitychange',function(){ document.hidden?stop():start(); });

  /* ---------- drag ---------- */
  function nearest(x,y){
    var best=1,bd=1e9;
    for(var i=1;i<=N;i++){
      var dx=pts[i].x-x, dy=pts[i].y-y, d=dx*dx+dy*dy;
      if(d<bd){ bd=d; best=i; }
    }
    return best;
  }
  function local(e){
    var r=cv.getBoundingClientRect();
    return {x:(e.clientX-r.left)*(W/r.width), y:(e.clientY-r.top)*(H/r.height)};
  }
  rope.addEventListener('pointerdown',function(e){
    if(rope.parentNode) rope.parentNode.classList.add('kimo-grabbed');
    var p=local(e);
    dragIdx=nearest(p.x,p.y); dragging=true; grabX=p.x; grabY=p.y;
    dragX=Math.max(9,Math.min(W-9,p.x)); dragY=Math.max(0,Math.min(H-4,p.y));
    try{ rope.setPointerCapture(e.pointerId); }catch(err){}
    if(reduce){ simulate(); draw(); }
    e.preventDefault();
  });
  rope.addEventListener('pointermove',function(e){
    if(!dragging) return;
    var p=local(e);
    dragX=Math.max(9,Math.min(W-9,p.x));
    dragY=Math.max(0,Math.min(H-4,p.y));
    if(dragY-grabY>80) reveal();
    if(reduce){ simulate(); draw(); }
    e.preventDefault();
  });
  function release(){
    if(!dragging) return;
    dragging=false;
    var pull=dragY-grabY;
    dragIdx=-1;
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

  }

  /* ---------- the chat reveal: one fixed box, one line at a time ---------- */
  var autoOpen=false;
  var lines=[].slice.call(stage.querySelectorAll('.kimo-line'));
  lines.forEach(function(el){ el.dataset.text=el.textContent.replace(/\s+/g,' ').trim(); el.textContent=''; });
  var timers=[], typing=false, idx=0, hold=null;

  function clearTimers(){ timers.forEach(clearTimeout); timers=[]; }
  function showOnly(n){
    lines.forEach(function(el,i){ el.classList.toggle('show',i<=n); if(i<n){ el.classList.remove('typing'); el.textContent=el.dataset.text; } });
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
          var ch=txt.charAt(c-1), d=55+Math.random()*6-3;
          if(ch===',') d+=170;
          else if(ch==='.'||ch==='!'||ch==='?') d+=290;
          timers.push(setTimeout(tick,d));
        } else {
          typing=false;
          placeChat();
          if(n<lines.length-1) hold=setTimeout(function(){ nextLine(); },1800);
          else hold=setTimeout(showWa,500);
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
    var w,h,bottom,top;
    for(var pass=0;pass<6;pass++){
      w=Math.max(180,Math.min(430,right-(sr.left+12)));
      chat.style.width=w+'px';
      h=chat.offsetHeight||54;
      /* the bubble hangs off his mouth and grows upward: it never drifts down to his feet */
      bottom=Math.round(mouthY);
      top=Math.round(bottom-h);
      /* the bubble's whole height must clear the shoulder: otherwise pull the right edge in */
      var lowEdge=figL+figW*edgeAt(Math.min(0.999,(top+h-figT)/figH));
      if(lowEdge>=right+8||w<=180) break;
      right=Math.round(lowEdge-10);
    }
    /* the bubble hangs off his mouth: it grows upward first, never under the header,
       and never down to his feet */
    var barEl=document.querySelector('.nav')||document.querySelector('header');
    var safeTop=barEl?Math.max(8,Math.round(barEl.getBoundingClientRect().bottom-sr.top+8)):8;
    if(top<safeTop) top=safeTop;
    var maxBottom=Math.round(sr.height*0.78);
    if(top+h>maxBottom) top=Math.max(safeTop,maxBottom-h);
    chat.style.left=Math.round(right-w-sr.left)+'px';
    chat.style.top=Math.round(top-sr.top)+'px';
    var tail=Math.min(h-12,Math.round(mouthY-top));
    chat.style.setProperty('--tail', Math.max(18,tail)+'px');
    chat.setAttribute('data-shoulder', String(Math.round(figL+figW*edgeAt(Math.min(0.999,(top+h-figT)/figH))-right)));
  }

  /* one line at a time: typed, held, erased, then the next one in the same fixed box */
  function runLines(){
    /* the three lines stay on screen and are typed one after the other, so the bubble
       grows to the full message and the WhatsApp button comes after the last line */
    var i=0;
    function step(){
      if(i>=lines.length){ showWa(); return; }
      var el=lines[i];
      el.classList.add('show');
      el.textContent='';
      placeChat();
      var txt=el.dataset.text||'', c=0;
      (function tick(){
        c++;
        el.textContent=txt.slice(0,c);
        if(c%20===0) placeChat();
        if(c<txt.length){ timers.push(setTimeout(tick,22)); }
        else {
          placeChat();
          if(i===lines.length-1){ showWa(); }
          else { timers.push(setTimeout(function(){ i++; step(); },650)); }
        }
      })();
    }
    step();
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
    document.body.classList.add('kimo-open');
    stage.removeAttribute('aria-hidden');
    if(rope) rope.setAttribute('aria-expanded','true');
    if(popEl){ popEl.setAttribute('aria-expanded','true'); stage.querySelector('.kimo-x').focus({preventScroll:true}); }
    placeChat();
    setTimeout(placeChat,60);
    setTimeout(placeChat,1000);
    if(reduce||autoOpen) fillAll(); else { runLines(); }
  }
  function hide(){
    revealed=false;
    clearTimers(); typing=false; idx=0;
    stage.classList.remove('on');
    document.body.classList.remove('kimo-open');
    hero.classList.remove('kimo-on');
    var pin=hero.querySelector('.hc-slide.kimo-pin'); if(pin) pin.classList.remove('kimo-pin');
    stage.setAttribute('aria-hidden','true');
    if(rope) rope.setAttribute('aria-expanded','false');
    if(popEl){ popEl.setAttribute('aria-expanded','false'); schedulePop(); popEl.focus({preventScroll:true}); }
    if(wa) wa.classList.remove('on');
    lines.forEach(function(el){ el.classList.remove('show','typing'); el.textContent=''; });
    start();
  }
  stage.addEventListener('click',function(e){
    if(e.target.closest('.kimo-x')) return;
    if(typing||idx<lines.length-1){ e.preventDefault(); e.stopPropagation(); skip(); return; }
    /* 20261216fm: a tap on the panel's own background used to close it. Kimo's photo is the
       thing the visitor came for, and a stray tap on the photo or on the empty band beside
       it took it away. The X and Escape are the only ways out now. */
  },true);
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(function(){
    if(revealed) placeChat();
  });
  /* the bubble never opens by itself: it waits for a tap on Kimo's photo or a pull on the rope. */
  stage.querySelector('.kimo-x').addEventListener('click',hide);
  document.addEventListener('keydown',function(e){ if(e.key==='Escape'&&revealed) hide(); });

  /* keep the rope hanging in the sky band, clear of the header row, at any width */
  function position(){
    if(!rope) return;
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

  if(rope){ for(var k=0;k<90;k++) simulate(); draw(); start(); }

  /* Keep the closed trigger visible without sitting on the bottom bars or hero links. */
  var popFrame=0, movingBars=new Set();
  var priceCopy=document.querySelector('.price-strip p');
  function schedulePop(){
    if(popEl&&!popFrame) popFrame=requestAnimationFrame(placePop);
  }
  function placePop(){
    popFrame=0;
    var view=document.documentElement.clientHeight;
    var r=popEl.getBoundingClientRect(), bottom=view-12;
    function rect(el){
      if(!el.getClientRects().length) return null;
      var box=el.getBoundingClientRect(), cs=getComputedStyle(el);
      return (box.width&&box.height&&cs.visibility==='visible'&&Number(cs.opacity)>0)?box:null;
    }
    function across(b){ return b.right>r.left-6&&b.left<r.right+6; }
    function textRects(el){
      if(!el) return [];
      var range=document.createRange(); range.selectNodeContents(el);
      return Array.from(range.getClientRects()).filter(function(b){return b.width&&b.height;});
    }
    var priceLines=textRects(priceCopy);
    var cookieOpen=document.documentElement.classList.contains('wd-cookie-open');
    document.querySelectorAll('.sticky,.ewd-pb,.wd-cookie').forEach(function(el){
      var b=el.getBoundingClientRect(), cs=getComputedStyle(el);
      var booking=el.matches('.sticky,.ewd-pb');
      var masked=el.classList.contains('kimo-price-clear');
      var on=(!el.classList.contains('bar-hidden')&&(cs.visibility==='visible'||masked))||(cookieOpen&&el.matches('.sticky,.wd-cookie'));
      var valid=b.width&&b.height&&cs.position==='fixed';
      var dock=valid&&cs.bottom!=='auto'?view-parseFloat(cs.bottom)-b.height:b.top;
      var cover=valid&&booking&&on&&priceLines.some(function(line){
        return line.bottom>Math.min(dock,b.top)-6&&line.top<Math.min(view,Math.max(dock,b.top)+b.height)&&line.right>b.left&&line.left<b.right;
      });
      if(booking&&masked!==Boolean(cover)){ el.classList.toggle('kimo-price-clear',Boolean(cover)); schedulePop(); }
      if(!valid||!across(b)||cover) return;
      /* Reserve the final position while a booking bar slides in, not its first
         frame below the viewport. Also follow the painted bar while it slides out. */
      if(on&&booking) bottom=Math.min(bottom,dock-8);
      if(cs.visibility==='visible'&&Number(cs.opacity)>0&&b.top<view&&b.bottom>view/2) bottom=Math.min(bottom,b.top-8);
    });
    var keepClear=priceLines.filter(across);
    hero.querySelectorAll('h1, .hero-in a, .hero-in button, .hc-dots, .hc-arrow').forEach(function(el){
      var b=rect(el);
      if(b&&across(b)&&b.bottom>0&&b.top<view) keepClear.push(b);
    });
    hero.querySelectorAll('.hero-in p, .hero-in h1').forEach(function(el){
      if(rect(el)) textRects(el).forEach(function(b){ if(across(b)) keepClear.push(b); });
    });
    keepClear.sort(function(a,b){return b.top-a.top;});
    keepClear.forEach(function(b){
      if(b.top-8<bottom&&b.bottom+8>bottom-r.height) bottom=b.top-8;
    });
    popEl.style.setProperty('--kimo-pop-bottom',Math.round(view-bottom)+'px');
    if(movingBars.size) schedulePop();
  }
  if(popEl){
    placePop();
    window.addEventListener('scroll',schedulePop,{passive:true});
    window.addEventListener('resize',schedulePop);
    if(window.visualViewport) window.visualViewport.addEventListener('resize',schedulePop);
    if(document.fonts&&document.fonts.ready) document.fonts.ready.then(schedulePop);
    window.addEventListener('load',schedulePop,{once:true});
    var popObserver=new MutationObserver(schedulePop);
    var popResize=window.ResizeObserver&&new ResizeObserver(schedulePop);
    [document.body,document.documentElement,hero].forEach(function(el){
      popObserver.observe(el,{attributes:true,attributeFilter:['class','style']});
      if(popResize) popResize.observe(el);
    });
    document.querySelectorAll('.sticky,.ewd-pb,.wd-cookie').forEach(function(el){
      popObserver.observe(el,{attributes:true,attributeFilter:['class','hidden','style']});
      if(popResize) popResize.observe(el);
      el.addEventListener('transitionrun',function(e){
        if(e.target===el&&e.propertyName==='transform'){ movingBars.add(el); schedulePop(); }
      });
      function stopTracking(e){
        if(e.target===el&&e.propertyName==='transform'){ movingBars.delete(el); schedulePop(); }
      }
      el.addEventListener('transitionend',stopTracking);
      el.addEventListener('transitioncancel',stopTracking);
    });
    popEl.addEventListener('click',function(){
      /* Open in the hero, even when the guest has scrolled down the page. */
      if(window.pageYOffset>12){
        window.scrollTo({top:0,behavior:'smooth'});
        var opened=false, open=function(){
          if(opened) return; opened=true;
          window.removeEventListener('scrollend',open);
          window.removeEventListener('scroll',onScroll);
          reveal();
        };
        var onScroll=function(){ if(window.pageYOffset<=12) open(); };
        if('onscrollend' in window) window.addEventListener('scrollend',open);
        window.addEventListener('scroll',onScroll,{passive:true});
        setTimeout(open,450);
      } else { reveal(); }
    });
  }
})();

/* 20261215dk: the bubble cycle pauses while the visitor is using the page - chat open, page
   hidden, or a form field focused - and resumes after. */
(function(){
  var pop=document.getElementById('kimoPop'); if(!pop) return;
  var say=pop.querySelector('.kp-say'); if(!say) return;
  var type=say.querySelector('.kp-type');
  function busy(){
    if(document.hidden) return true;
    if(document.body&&document.body.classList.contains('kimo-open')) return true;
    var a=document.activeElement;
    if(a&&/^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName)) return true;
    return false;
  }
  function sync(){
    var st=busy()?'paused':'running';
    say.style.animationPlayState=st;
    if(type) type.style.animationPlayState=st;
  }
  document.addEventListener('visibilitychange',sync);
  document.addEventListener('focusin',sync);
  document.addEventListener('focusout',sync);
  window.addEventListener('pageshow',sync);
  sync();
})();

/* 20261215ds: the fixed bubble and the sticky header both have to cope with the light footer. When
   the footer comes into view the bubble steps aside (it would otherwise sit over a link a visitor
   might tap), and the header takes a solid background once the page is scrolled past the hero, so
   the wordmark and the circles stay readable over cream sections. */
(function(){
  /* 20261215ec: document.querySelector('footer') matched the first <footer> on the page, which on
     the home pages is the attribution inside a review blockquote, so the bubble never learned that
     the real footer had arrived and stayed over its links. Watch the page footer itself, and let the
     observer alone own the class - the scroll handler used to overwrite it. */
  /* 20261215er: the photo and its bubble belong to the hero. They are fixed to the viewport, so
     past the hero they float over whatever is there - an FAQ row, in the 360 sweep. They now live
     and die with the hero: visible while any of it is on screen, faded out once it has gone. */
  (function(){
    var hero=document.querySelector('.hero.hero-home')||document.querySelector('header.hero');
    if(!hero||!('IntersectionObserver' in window)) return;
    new IntersectionObserver(function(es){
      es.forEach(function(e){ document.body.classList.toggle('hero-out', !e.isIntersecting); });
    },{threshold:0}).observe(hero);
  })();
  var foots=document.querySelectorAll('footer');
  var foot=document.querySelector('footer.foot')||foots[foots.length-1]||document.querySelector('.foot');
  if(foot&&'IntersectionObserver' in window){
    new IntersectionObserver(function(es){
      es.forEach(function(e){ document.body.classList.toggle('foot-in', e.isIntersecting); });
    },{rootMargin:'0px 0px -40px 0px',threshold:0}).observe(foot);
  }
  var last=null;
  function hdr(){
    var on=window.scrollY>120;
    if(on!==last){ document.body.classList.toggle('hdr-solid',on); last=on; }
  }
  window.addEventListener('scroll',hdr,{passive:true});
  window.addEventListener('resize',hdr);
  hdr();
})();

/* 20261215du: the bubble is placed against what is actually painted under it. It tries above the
   photo, then left of the photo, and hides if neither band is clear - a bubble that covers content
   is worse than no bubble. */
(function(){
  var pop=document.getElementById('kimoPop'); if(!pop) return;
  var say=pop.querySelector('.kp-say'); if(!say) return;
  function covered(){
    var r=say.getBoundingClientRect();
    if(r.width<8||r.height<8) return true;
    if(CEIL<Infinity&&r.bottom>CEIL) return true;
    var pts=[[r.left+4,r.top+4],[r.right-4,r.top+4],[r.left+4,r.bottom-4],[r.right-4,r.bottom-4],
             [(r.left+r.right)/2,(r.top+r.bottom)/2]];
    for(var i=0;i<pts.length;i++){
      if(pts[i][0]<0||pts[i][1]<0||pts[i][0]>window.innerWidth||pts[i][1]>window.innerHeight) return true;
      var els=document.elementsFromPoint(pts[i][0],pts[i][1]);
      for(var j=0;j<els.length;j++){
        var e=els[j];
        if(e===pop||pop.contains(e)) continue;
        if(e===document.body||e===document.documentElement) continue;
        if(e.getBoundingClientRect().height<1) continue;
        if(e.tagName==='IMG'){
          /* 20261215ed: the hero carousel photo is a backdrop, not content - the bubble sitting on
             it is the whole point - so only a real picture blocks a band. */
          if(!e.alt||e.getAttribute('aria-hidden')==='true'||e.closest('.hero-carousel')) continue;
          return true;
        }
        if(e.tagName==='svg'||e.tagName==='VIDEO') return true;
        for(var n=e.firstChild;n;n=n.nextSibling){
          if(n.nodeType===3&&n.nodeValue.trim()) return true;
        }
      }
    }
    return false;
  }
  /* 20261215ek: the bubble's floor is the top of the price strip or the top of the booking bar,
     whichever is higher, less 8px. The strip is one painted band, so the bubble never dips into it
     at all - dodging individual text fragments let it land on the price line in some cells. */
  var CEIL=Infinity;
  function ceiling(){
    var lim=Infinity;
    var strip=document.querySelector('.price-strip');
    if(strip){
      var sr=strip.getBoundingClientRect();
      if(sr.height>1&&sr.bottom>0) lim=Math.min(lim,sr.top-8);
    }
    var bar=document.querySelector('.sticky.show')||document.querySelector('.ewd-pb.show')||document.querySelector('.sticky');
    if(bar){
      var bs=getComputedStyle(bar);
      var br=bar.getBoundingClientRect();
      if(bs.display!=='none'&&bs.visibility!=='hidden'&&bs.opacity!=='0'&&br.height>1&&br.top<window.innerHeight) lim=Math.min(lim,br.top-8);
    }
    return lim;
  }
  var busy=false;
  function place(){
    if(busy) return; busy=true;
    CEIL=ceiling();
    var modes=['above','above2','left'],ok=null;
    /* 20261215ed: scan the band above Kimo first, from his head upwards, because that is where the
       bubble reads as his; the fixed set of modes stays as the fallback. */
    /* 20261215en: the photo and its bubble are one unit. The photo is lifted until its own bottom
       edge sits on the floor, so the pair stays clear of the price strip and the facts row beneath
       it, and the bubble rides beside the photo rather than floating up the hero on its own. */
    var pr0=pop.getBoundingClientRect();
    if(CEIL<Infinity&&pr0.bottom>CEIL){
      /* set bottom itself, inline and important, because another script owns the variable this
         used to ride on and would put the photo back over the strip */
      pop.style.setProperty('bottom',Math.round(window.innerHeight-CEIL)+'px','important');
    }
    var pr=pop.getBoundingClientRect();
    /* 20261217a: the bubble belongs above Kimo's head, not beside his mouth, in every language.
       So the band above the photo is tried first and lifted in 6px steps until it is clear of the
       words around it; the tail then points down at him. The other positions stay as a fallback for
       a viewport where the band above is genuinely full, and "none" stays the last resort. */
    pop.setAttribute('data-say','above');
    for(var off=10;off<=320&&!ok;off+=6){
      pop.style.setProperty('--kp-above',off+'px');
      void say.offsetHeight;
      if(!covered()){ok='above';break;}
    }
    if(!ok) pop.style.removeProperty('--kp-above');
    if(!ok){ pop.setAttribute('data-say','above2'); void say.offsetHeight; if(!covered()) ok='above2'; }
    if(!ok) pop.setAttribute('data-say','up');
    for(var off2=-18;off2<=340&&!ok;off2+=6){
      pop.style.setProperty('--kp-up',off2+'px');
      void say.offsetHeight;
      if(!covered()){ok='up';break;}
    }
    if(!ok) pop.style.removeProperty('--kp-up');
    if(!ok){ pop.setAttribute('data-say','left'); void say.offsetHeight; if(!covered()) ok='left'; }
    pop.setAttribute('data-say',ok||'none');
    collide();
    busy=false;
  }
  /* 20261215es: the pair is a nice-to-have, the hero's copy and its booking button are the sale, so
     the pair is never allowed to sit on either. If the photo or its bubble would touch any piece of
     hero copy at this viewport, the pair does not show at all - it is not shrunk and not moved
     somewhere else on the page. Re-measured every time place() runs, so a taller window gets it back. */
  /* 20261215ev: the pair is a nice-to-have, the words are the page. The pair may not sit on any word
     it can land on - the hero's copy and its booking button, the price strip's own sentence, or the
     booking bar - so it measures itself against the actual glyph boxes of the text around it, not
     against element boxes (a paragraph's box is the full column and says nothing about where its
     letters end). If it would cover a single word, the pair does not show at all: it is not shrunk
     and not moved elsewhere. A viewport where it does fit brings it straight back. */
  /* 20261215ex: wordsHit measures the bubble against the hero's own words, and the hero lookup it
     called was never defined, so every call threw before it measured anything and the placement
     aborted mid-way. Same lookup the rest of this file already uses for the hero. */
  function heroEl(){
    return document.querySelector('.hero.hero-home')||document.querySelector('header.hero')||document.querySelector('.hero');
  }
  function wordsHit(r){
    if(!r||r.width<1||r.height<1) return false;
    var roots=[heroEl(),document.querySelector('.price-strip'),document.querySelector('.sticky.show'),document.querySelector('.ewd-pb.show')];
    for(var i=0;i<roots.length;i++){
      var root=roots[i];
      if(!root) continue;
      var tw=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,null,false),n;
      while((n=tw.nextNode())){
        if(!n.nodeValue||!n.nodeValue.trim()) continue;
        var par=n.parentNode;
        if(!par||!par.closest||par.closest('#kimoPop')) continue;
        var cs=getComputedStyle(par);
        if(cs.display==='none'||cs.visibility==='hidden'||Number(cs.opacity)===0) continue;
        var rg=document.createRange();
        rg.selectNodeContents(n);
        var rs=rg.getClientRects();
        for(var j=0;j<rs.length;j++){
          var b=rs[j];
          if(b.width<1||b.height<1) continue;
          if(r.left<b.right-2&&r.right>b.left+2&&r.top<b.bottom-2&&r.bottom>b.top+2) return true;
        }
      }
    }
    return false;
  }
  /* 20261215ew: at desktop widths the bubble was pinned to 150px while its own text needed 162, so
     the last words spilled out and the photo covered them. The width lives in a stylesheet that
     loads after this file and wins on equal specificity, so it is set here, inline, where nothing
     can outrank it. Phones keep their own layout. */
  function bubbleWidth(){
    if(window.innerWidth>=901){ say.style.setProperty('max-width','220px','important'); say.style.setProperty('width','max-content','important'); }
    else { say.style.removeProperty('max-width'); say.style.removeProperty('width'); }
  }
  function collide(){
    bubbleWidth();
    var hit=wordsHit(pop.getBoundingClientRect())||wordsHit(say.getBoundingClientRect());
    pop.style.setProperty('visibility',hit?'hidden':'visible','important');
  }
  try{collide();}catch(e){}
  setTimeout(place,500);
  window.addEventListener('load',function(){setTimeout(place,400);});
  window.addEventListener('resize',function(){setTimeout(place,200);});
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(function(){setTimeout(place,120);});
})();

/* 20261215ey: the bubble sat on top of the hero's own WhatsApp button on short viewports, which is
   the worst place it could be - the hero already offers the same action, full width, and the bubble
   covered it. The bubble is a second entry point for people who have scrolled past the hero, so it
   stays hidden while .hero-cta is on screen and appears once it leaves. Pages with no .hero-cta are
   left alone: nothing is hidden that was not hidden before. The display:none is inline here because
   #kimoPop carries !important on visibility, bottom and transform, so display is the only lever that
   wins without fighting the stylesheet that owns those. */
(function(){
  var cta=document.querySelector('.hero-cta');
  if(!cta||!('IntersectionObserver' in window)) return;
  var pop=document.getElementById('kimoPop');
  if(!pop) return;
  var st=document.createElement('style');
  st.textContent='html.kimo-pop-hidden #kimoPop{display:none!important}';
  document.head.appendChild(st);
  var io=new IntersectionObserver(function(entries){
    entries.forEach(function(e){
      document.documentElement.classList.toggle('kimo-pop-hidden',e.isIntersecting);
    });
  },{threshold:0});
  io.observe(cta);
})();

/* 20261217a: content must never depend on a script to be seen. If the observer above never fires -
   a throw earlier in the page, a browser that drops the callback, a very tall document - every
   .reveal block stayed at opacity 0 and the page showed a long white band. This fallback adds the
   class to anything still hidden, shortly after load and once more when the page finishes loading.
   The observer keeps its animation; this only guarantees the text is visible either way. */
(function(){
  function revealAll(){
    var a=document.querySelectorAll('.reveal:not(.in)'),i;
    for(i=0;i<a.length;i++) a[i].classList.add('in');
  }
  setTimeout(revealAll,2000);
  window.addEventListener('load',function(){setTimeout(revealAll,600);});
  document.addEventListener('visibilitychange',function(){if(!document.hidden) setTimeout(revealAll,600);});
})();
