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
  window.wdConsent={
    accept:function(){store('1')},
    decline:function(){store('0')}
  };
})();
