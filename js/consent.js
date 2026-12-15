/* 20261215a: the consent object the older template's cookie bar calls.
   The newer template carries this inline on 710 pages; the 58 pages on the older one called
   window.wdConsent without ever defining it, so Accept and Decline threw "wdConsent is not
   defined" and the bar could not be dismissed. Same storage key and same values as the inline
   copy, so a choice made on one template is honoured on the other. These 58 pages load no
   Google Analytics tag, so there is nothing to switch on here - the object stores the choice
   and closes the bar, which is all the buttons do. */
(function(){
  var K='wd_consent';
  function hide(){
    var b=document.getElementById('wdCookie');
    if(b){b.hidden=true;b.setAttribute('hidden','');}
    document.documentElement.classList.remove('wd-cookie-open');
  }
  function store(v){
    try{localStorage.setItem(K,v)}catch(e){}
    hide();
  }
  /* 20261215b: GoatCounter is gated on the same choice as everything else. These 58 pages have
     no inline copy of the consent object, so the gate lives here: nothing third-party loads until
     wd_consent is 1, and a visitor who already accepted gets it on the next page. The first-party
     visit counter is untouched and keeps counting everyone. */
  function loadGC(){
    if(location.search.indexOf('noga=1')>-1) return;
    if(document.getElementById('ewd-gc')) return;
    var g=document.createElement('script');
    g.id='ewd-gc'; g.async=1;
    g.setAttribute('data-goatcounter','https://explorewhitedesert-github.goatcounter.com/count');
    g.src='//gc.zgo.at/count.js';
    document.head.appendChild(g);
  }
  var c=null; try{c=localStorage.getItem(K)}catch(e){}
  if(c==='1') loadGC();
  window.wdConsent={
    accept:function(){store('1');loadGC()},
    decline:function(){store('0')}
  };
})();
