/* Explore White Desert - sitewide conversion layer (no dependencies) */
(function(){
"use strict";
var WA = "201278220004";
var lang = (document.documentElement.lang || "en").slice(0,2);
var T = {
 en:{fab:"WhatsApp",title:"Plan your trip",sub:"Tell us your dates - we reply the same day.",date:"Your dates (e.g. 12-13 December)",size:"Group size",send:"Send on WhatsApp",msg:"Hi Explore White Desert! I'd like to book the 2-day White Desert safari from Cairo.",when:"Dates",people:"people",share:"Share this page:",price:"Please send me the price and available dates."},
 de:{fab:"WhatsApp",title:"Plane deine Tour",sub:"Sag uns deine Termine - wir antworten noch am selben Tag.",date:"Deine Termine (z.B. 12.-13. Dezember)",size:"Gruppengroesse",send:"Auf WhatsApp senden",msg:"Hallo Explore White Desert! Ich moechte die 2-Tage-Safari in die Weisse Wueste ab Kairo buchen.",when:"Termine",people:"Personen",share:"Seite teilen:",price:"Bitte senden Sie mir den Preis und freie Termine."},
 fr:{fab:"WhatsApp",title:"Planifiez votre voyage",sub:"Donnez-nous vos dates - nous repondons le jour meme.",date:"Vos dates (ex. 12-13 decembre)",size:"Taille du groupe",send:"Envoyer sur WhatsApp",msg:"Bonjour Explore White Desert ! Je voudrais reserver le safari de 2 jours dans le Desert Blanc au depart du Caire.",when:"Dates",people:"personnes",share:"Partager cette page :",price:"Merci de m'envoyer le prix et les dates disponibles."},
 es:{fab:"WhatsApp",title:"Planifica tu viaje",sub:"Dinos tus fechas - respondemos el mismo dia.",date:"Tus fechas (ej. 12-13 de diciembre)",size:"Tamano del grupo",send:"Enviar por WhatsApp",msg:"Hola Explore White Desert! Me gustaria reservar el safari de 2 dias al Desierto Blanco desde El Cairo.",when:"Fechas",people:"personas",share:"Compartir esta pagina:",price:"Por favor envienme el precio y las fechas disponibles."},
 it:{fab:"WhatsApp",title:"Pianifica il tuo viaggio",sub:"Dicci le tue date - rispondiamo lo stesso giorno.",date:"Le tue date (es. 12-13 dicembre)",size:"Dimensione del gruppo",send:"Invia su WhatsApp",msg:"Ciao Explore White Desert! Vorrei prenotare il safari di 2 giorni nel Deserto Bianco dal Cairo.",when:"Date",people:"persone",share:"Condividi questa pagina:",price:"Per favore inviatemi il prezzo e le date disponibili."},
 pt:{fab:"WhatsApp",title:"Planeje sua viagem",sub:"Diga-nos suas datas - respondemos no mesmo dia.",date:"Suas datas (ex. 12-13 de dezembro)",size:"Tamanho do grupo",send:"Enviar no WhatsApp",msg:"Ola Explore White Desert! Gostaria de reservar o safari de 2 dias no Deserto Branco saindo do Cairo.",when:"Datas",people:"pessoas",share:"Compartilhar esta pagina:",price:"Por favor enviem-me o preco e as datas disponiveis."},
 nl:{fab:"WhatsApp",title:"Plan je trip",sub:"Vertel ons je data - we reageren dezelfde dag.",date:"Je data (bijv. 12-13 december)",size:"Groepsgrootte",send:"Verstuur via WhatsApp",msg:"Hoi Explore White Desert! Ik wil graag de 2-daagse Witte Woestijn safari vanuit Caïro boeken.",when:"Data",people:"personen",share:"Deel deze pagina:",price:"Stuur me de prijs en beschikbare data."},
 sv:{fab:"WhatsApp",title:"Planera din resa",sub:"Berätta dina datum - vi svarar samma dag.",date:"Dina datum (t.ex. 12-13 december)",size:"Gruppstorlek",send:"Skicka via WhatsApp",msg:"Hej Explore White Desert! Jag vill gärna boka 2-dagars safarin i Vita öknen från Kairo.",when:"Datum",people:"personer",share:"Dela den här sidan:",price:"Skicka mig priset och lediga datum."},
 pl:{fab:"WhatsApp",title:"Zaplanuj wyprawę",sub:"Podaj nam swoje daty - odpowiadamy tego samego dnia.",date:"Twoje daty (np. 12-13 grudnia)",size:"Wielkość grupy",send:"Wyślij przez WhatsApp",msg:"Cześć Explore White Desert! Chcę zarezerwować 2-dniowe safari na Białej Pustyni z Kairu.",when:"Daty",people:"osoby",share:"Udostępnij tę stronę:",price:"Proszę o cenę i dostępne terminy."},
 da:{fab:"WhatsApp",title:"Planlæg din tur",sub:"Fortæl os dine datoer - vi svarer samme dag.",date:"Dine datoer (f.eks. 12-13 december)",size:"Gruppestørrelse",send:"Send via WhatsApp",msg:"Hej Explore White Desert! Jeg vil gerne booke 2-dages safarituren i Den Hvide Ørken fra Kairo.",when:"Datoer",people:"personer",share:"Del denne side:",price:"Send mig prisen og ledige datoer."},
 cs:{fab:"WhatsApp",title:"Naplánujte si výlet",sub:"Řekněte nám své termíny - odpovídáme ještě ten samý den.",date:"Vaše termíny (např. 12.-13. prosince)",size:"Velikost skupiny",send:"Odeslat přes WhatsApp",msg:"Dobrý den, Explore White Desert! Rád bych si rezervoval 2denní safari do Bílé pouště z Káhiry.",when:"Termíny",people:"osoby",share:"Sdílet tuto stránku:",price:"Prosím pošlete mi cenu a volné termíny."},
 ru:{fab:"WhatsApp",title:"Спланируйте тур",sub:"Напишите ваши даты - отвечаем в тот же день.",date:"Ваши даты (напр. 12-13 декабря)",size:"Размер группы",send:"Отправить в WhatsApp",msg:"Здравствуйте, Explore White Desert! Хочу забронировать 2-дневное сафари по Белой пустыне из Каира.",when:"Даты",people:"человек",share:"Поделиться страницей:",price:"Пришлите, пожалуйста, цену и свободные даты."},
 ja:{fab:"WhatsApp",title:"旅行を計画",sub:"ご希望の日程をお知らせください。当日中に返信します。",date:"ご希望の日程（例：12月12-13日）",size:"グループ人数",send:"WhatsAppで送信",msg:"こんにちはExplore White Desert！カイロ発の白砂漠1泊2日サファリを予約したいです。",when:"日程",people:"名",share:"このページを共有:",price:"料金と空き日程を送ってください。"},
 ko:{fab:"WhatsApp",title:"여행 계획하기",sub:"원하시는 날짜를 알려 주세요. 당일 답변드립니다.",date:"원하시는 날짜 (예: 12월 12-13일)",size:"그룹 인원",send:"WhatsApp으로 보내기",msg:"안녕하세요 Explore White Desert! 카이로 출발 화이트 사막 1박 2일 사파리를 예약하고 싶습니다.",when:"날짜",people:"명",share:"이 페이지 공유:",price:"가격과 예약 가능한 날짜를 보내 주세요."}
};
var t = T[lang] || T.en; window.__EWD_T = T;
function countBookingWa(){ try{ if (window.goatcounter && window.goatcounter.count) window.goatcounter.count({path: "booking-whatsapp", event: true}); }catch(e){} }
function openWa(text){ countBookingWa(); try{ if (window.goatcounter && window.goatcounter.count){ window.goatcounter.count({path:"whatsapp-click", title:location.pathname, event:true}); window.goatcounter.count({path:"wa-click:"+location.pathname, title:location.pathname, event:true}); } }catch(e){} window.open("https://wa.me/"+WA+"?text="+encodeURIComponent(text), "_blank", "noopener"); }

/* Floating WhatsApp button + inquiry panel */
var fab = document.createElement("button");
fab.className = "ewd-wa-fab";
fab.setAttribute("aria-label","WhatsApp");
fab.innerHTML = '<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5.1-1.3A10 10 0 1 0 12 2zm0 18.2c-1.6 0-3.1-.4-4.4-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.6-6.1c-.3-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1-.2.3-.6.8-.8 1-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4 0-.5.2-.7l.4-.5c.1-.2.1-.3 0-.5l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.3-.9.9-1.1 2.2-.2 3.6 1.2 1.9 2.7 3.4 4.7 4.4 1.6.8 2.4.9 3.2.8.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2-.1-.1-.3-.2-.6-.3z"/></svg><span>'+t.fab+'</span>';
var panel = document.createElement("div");
panel.className = "ewd-panel";
panel.innerHTML = '<button class="ewd-close" aria-label="close">&times;</button><h3>'+t.title+'</h3><p>'+t.sub+'</p>'+
 '<label for="ewd-dates">'+t.date+'</label><input id="ewd-dates" type="text">'+
 '<label for="ewd-size">'+t.size+'</label><select id="ewd-size"><option>1</option><option selected>2</option><option>3</option><option>4</option><option>5</option><option>6+</option></select>'+
 '<a class="ewd-send" href="#" rel="noopener">'+t.send+'</a>';
fab.addEventListener("click", function(){ panel.classList.toggle("ewd-open"); });
panel.querySelector(".ewd-close").addEventListener("click", function(){ panel.classList.remove("ewd-open"); });
panel.querySelector(".ewd-send").addEventListener("click", function(e){
 e.preventDefault();
 var d = panel.querySelector("#ewd-dates").value.trim();
 var n = panel.querySelector("#ewd-size").value;
 var msg = t.msg + " " + t.price + (d ? " " + t.when + ": " + d + "." : "") + " " + n + " " + t.people + ".";
 openWa(msg);
});
/* one sticky CTA per page: skip the FAB when the page has a sticky bottom bar */
var sticky = document.querySelector(".sticky");
if (!sticky) {
 document.body.appendChild(fab);
 document.body.appendChild(panel);
}

/* Language switcher (built from hreflang alternates) */
var alts = document.querySelectorAll('link[rel="alternate"][hreflang]');
if (alts.length > 1) {
 var names = {en:"EN",de:"DE",fr:"FR",es:"ES",it:"IT",pt:"PT",ru:"RU",ja:"JA",ko:"KO"};
 var sel = document.createElement("select");
 sel.className = "ewd-lang";
 sel.setAttribute("aria-label","Language");
 alts.forEach(function(l){
   var hl = l.getAttribute("hreflang");
   if (hl === "x-default") return;
   var o = document.createElement("option");
   o.value = l.href; o.textContent = names[hl] || hl.toUpperCase();
   if (hl === lang) o.selected = true;
   sel.appendChild(o);
 });
 sel.addEventListener("change", function(){ location.href = sel.value; });
 if (sticky) { sel.style.bottom = (sticky.offsetHeight || 64) + 28 + "px"; if (window.innerWidth < 900 && document.documentElement.dir !== "rtl") { sel.style.left = "auto"; sel.style.right = "12px"; } }
 document.body.appendChild(sel);
}

/* Analytics: count taps on direct wa.me booking anchors (share link wa.me/?text= carries no number and is not counted) */
document.addEventListener("click", function(ev){
 var a = ev.target && ev.target.closest ? ev.target.closest('a[href*="wa.me/201278220004"]') : null;
 if (a) countBookingWa();
}, true);

/* Share buttons after the main article/trip content */
var art = document.querySelector("article");
if (art) {
 var sh = document.createElement("p");
 sh.className = "ewd-share";
 var u = location.href;
 var ttl = document.title;
 sh.innerHTML = t.share + ' <a href="https://wa.me/?text='+encodeURIComponent(ttl+" "+u)+'" rel="noopener">WhatsApp</a>'+
  '<a href="https://www.facebook.com/sharer/sharer.php?u='+encodeURIComponent(u)+'" rel="noopener">Facebook</a>'+
  '<a href="https://twitter.com/intent/tweet?text='+encodeURIComponent(ttl)+'&url='+encodeURIComponent(u)+'" rel="noopener">X</a>'+
  '<a href="mailto:?subject='+encodeURIComponent(ttl)+'&body='+encodeURIComponent(u)+'" rel="noopener">Email</a>';
 art.appendChild(sh);
}
})();


/* FLASH15 banner: keep fixed nav below the (variable-height) offer bar */
(function(){
  function placeNav(){
    var b=document.querySelector('.flash-offer'), n=document.querySelector('.nav');
    if(b&&n){n.style.top=b.offsetHeight+'px';}
  }
  window.addEventListener('load',placeNav);
  window.addEventListener('resize',placeNav);
  placeNav();
})();

/* Copy-number taps: copy the number and count the intent */
document.addEventListener("click", function(ev){
  var el = ev.target && ev.target.closest ? ev.target.closest(".ewd-copy") : null;
  if (!el) return;
  var num = el.getAttribute("data-num") || "+201278220004";
  try { if (navigator.clipboard) navigator.clipboard.writeText(num); } catch(e){}
  try { if (window.goatcounter && window.goatcounter.count) window.goatcounter.count({path:"copy-number", event:true}); } catch(e){}
  var old = el.textContent;
  el.textContent = "\u2713 copied";
  setTimeout(function(){ el.textContent = old; }, 1400);
}, true);

/* close language dropdown on outside tap */
document.addEventListener('click', function(e){
  document.querySelectorAll('details.langdd[open]').forEach(function(d){
    if (!d.contains(e.target)) d.open = false;
  });
}, true);

/* Gallery lightbox: tap a photo to enlarge */
document.addEventListener('click',function(e){
  var f=e.target&&e.target.closest?e.target.closest('figure.gal'):null;
  if(!f)return;var im=f.querySelector('img');if(!im)return;
  var cap=f.querySelector('figcaption'),d=document.createElement('div');
  d.className='lb';d.setAttribute('role','dialog');
  var i=document.createElement('img');i.src=im.getAttribute('src');i.alt=im.alt||'';
  var x=document.createElement('b');x.textContent='\u00d7';
  d.appendChild(i);d.appendChild(x);
  if(cap){var s=document.createElement('span');s.textContent=cap.textContent;d.appendChild(s);}
  function close(){d.remove();document.removeEventListener('keydown',k);}
  function k(ev){if(ev.key==='Escape')close();}
  d.addEventListener('click',close);document.addEventListener('keydown',k);
  document.body.appendChild(d);
});

/* Design v3: top info bar, hero quick-booking bar, welcome bubble */
(function(){
"use strict";
var WA="201278220004";
var lang=(document.documentElement.lang||"en").slice(0,2);
var Tx=window.__EWD_T||null;
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
/* top bar */
if(!document.querySelector(".ewd-top")){
 var top=document.createElement("div");top.className="ewd-top";
 top.innerHTML='<span>&#9733; 5.0 TripAdvisor (12)</span><a href="https://wa.me/'+WA+'" rel="noopener">WhatsApp +20 127 822 0004</a>';
 document.body.insertBefore(top,document.body.firstChild);
}
/* hero quick-booking bar */
var hero=document.querySelector("header.hero");
var Lb={en:["Travel date","Guests","Ask availability"],ar:["تاريخ السفر","عدد الأشخاص","اسأل عن التوفر"],es:["Fecha","Personas","Consultar disponibilidad"],fr:["Date","Personnes","Demander les disponibilites"],de:["Datum","Personen","Verfuegbarkeit anfragen"],it:["Data","Persone","Chiedi disponibilita"],pt:["Data","Pessoas","Consultar disponibilidade"],pl:["Data","Osoby","Zapytaj o termin"],ru:["Дата","Гости","Узнать наличие"],tr:["Tarih","Kisi","Musaitlik sor"],nl:["Datum","Personen","Beschikbaarheid vragen"],zh:["日期","人数","咨询档期"],ja:["日程","人数","空き状況を確認"],ko:["날짜","인원","가능 여부 문의"],cs:["Datum","Osoby","Zjistit termin"],sv:["Datum","Personer","Fraga om datum"],da:["Dato","Personer","Sporg om dato"]};
var L=Lb[lang]||Lb.en;
if(hero&&!document.querySelector(".ewd-bar")){
 var inner=hero.querySelector(".hero-inner")||hero;
 var bar=document.createElement("form");bar.className="ewd-bar";bar.setAttribute("novalidate","");
 var opts="";for(var i=1;i<=10;i++){opts+='<option value="'+i+'"'+(i===2?" selected":"")+'>'+i+'</option>';}
 bar.innerHTML='<label><span>'+esc(L[0])+'</span><input type="date" name="d"></label><label><span>'+esc(L[1])+'</span><select name="g">'+opts+'</select></label><button type="submit">'+esc(L[2])+'</button>';
 bar.addEventListener("submit",function(ev){
  ev.preventDefault();
  var d=bar.d.value,g=bar.g.value;
  var base=/3-days|gara-cave/.test(location.pathname)?"Hi Explore White Desert! I'd like to ask about the 3-day White Desert safari with Gara Cave from Cairo.":((Tx&&(Tx[lang]||Tx.en).msg)||"Hi Explore White Desert! I'd like to ask about the White Desert safari from Cairo.");
  var msg=base+" "+(d?d+", ":"")+g+" ("+((Tx&&(Tx[lang]||Tx.en).people)||"people")+")";
  try{if(window.goatcounter&&window.goatcounter.count){window.goatcounter.count({path:"hero-bar-whatsapp",title:location.pathname,event:true});}}catch(e){}
  window.open("https://wa.me/"+WA+"?text="+encodeURIComponent(msg),"_blank","noopener");
 });
 inner.appendChild(bar);
}
/* welcome bubble next to the WhatsApp button */
var fabEl=document.querySelector(".ewd-fab,.fab,[class*='fab']");
if(fabEl&&Tx&&window.innerWidth>=700&&!sessionStorage.getItem("ewdBub")){
 var b=document.createElement("div");b.className="ewd-bub";
 b.innerHTML='<b>Explore White Desert</b><span>'+esc((Tx[lang]||Tx.en).sub)+'</span><i aria-label="close">&times;</i>';
 b.querySelector("i").addEventListener("click",function(e){e.stopPropagation();b.remove();try{sessionStorage.setItem("ewdBub","1");}catch(x){}});
 setTimeout(function(){document.body.appendChild(b);},2500);
}
})();
