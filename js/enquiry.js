(function(){var f=document.getElementById('enqForm');if(!f)return;var m=document.getElementById('enqMsg');
var OK=f.getAttribute('data-ok')||'Thank you. We got your enquiry and will reply on WhatsApp, usually within a few hours.';
var ERR=f.getAttribute('data-err')||'Sorry, that did not send. Please message us on WhatsApp +20 127 822 0004 instead.';
f.addEventListener('submit',function(e){e.preventDefault();var b=f.querySelector('button');b.disabled=true;m.style.color='';m.textContent='...';
fetch(f.action,{method:'POST',headers:{'Accept':'application/json'},body:new FormData(f)})
.then(function(r){return r.json()}).then(function(j){if(j.ok||j.success){f.reset();m.style.color='#158443';m.textContent=OK;if(window.gtag)gtag('event','generate_lead',{method:'enquiry_form'});}else{throw 0}})
.catch(function(){m.style.color='#b3261e';m.textContent=ERR;}).then(function(){b.disabled=false})});})();
