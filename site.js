/* Explore White Desert - sitewide conversion layer (no dependencies) */
function ewdUtm(){try{var p=location.pathname.replace(/^\/|\/$/g,"").replace(/\//g,"-")||"home";return "&utm_source=website&utm_medium=whatsapp&utm_campaign="+encodeURIComponent(p);}catch(e){return "";}}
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
function openWa(text){ countBookingWa(); try{ if (window.goatcounter && window.goatcounter.count){ window.goatcounter.count({path:"whatsapp-click", title:location.pathname, event:true}); window.goatcounter.count({path:"wa-click:"+location.pathname, title:location.pathname, event:true}); } }catch(e){} try{navigator.sendBeacon('https://ewd-visits.touroperator256.workers.dev/hit',new Blob([JSON.stringify({k:'tap',p:location.pathname,m:/Mobi|Android/i.test(navigator.userAgent)?'mobile':'desktop',l:navigator.language})],{type:'text/plain;charset=UTF-8'}));}catch(e){} window.open("https://wa.me/"+WA+"?text="+encodeURIComponent(text)+ewdUtm(), "_blank", "noopener"); }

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
fab.addEventListener("click", function(){ openWa(t.msg); });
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
if (alts.length > 1 && !document.querySelector("details.langdd")) {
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
 top.innerHTML='<span>&#9733; 5.0 TripAdvisor (15)</span><span><a href="tel:+201278220004" style="margin-inline-end:12px">Call +20 127 822 0004</a><a href="https://wa.me/'+WA+'" rel="noopener">WhatsApp</a></span>';
 document.body.insertBefore(top,document.body.firstChild);
}
/* hero quick-booking bar */
var hero=document.querySelector("header.hero");
var Lb={
 en:["Your date","People","Your name","Check availability on WhatsApp","Name","not decided yet, I am flexible","I'm not sure of my date yet","Date","People","Is it available?","Choose your date"],
 de:["Ihr Datum","Personen","Ihr Name","Verfügbarkeit auf WhatsApp prüfen","Name","noch nicht entschieden, ich bin flexibel","Ich kenne mein Datum noch nicht","Datum","Personen","Ist das verfügbar?","Datum wählen"],
 fr:["Votre date","Personnes","Votre nom","Vérifier la disponibilité sur WhatsApp","Nom","pas encore décidé, je suis flexible","Je ne connais pas encore ma date","Date","Personnes","Est-ce disponible ?","Choisir une date"],
 es:["Su fecha","Personas","Su nombre","Consultar disponibilidad en WhatsApp","Nombre","aún no lo he decidido, soy flexible","Todavía no sé mi fecha","Fecha","Personas","¿Está disponible?","Elige tu fecha"],
 it:["La sua data","Persone","Il suo nome","Verifica disponibilità su WhatsApp","Nome","non ancora deciso, sono flessibile","Non ho ancora deciso la data","Data","Persone","È disponibile?","Scegli la data"],
 pt:["A sua data","Pessoas","O seu nome","Ver disponibilidade no WhatsApp","Nome","ainda não decidi, sou flexível","Ainda não sei a minha data","Data","Pessoas","Está disponível?","Escolha a data"],
 nl:["Uw datum","Personen","Uw naam","Beschikbaarheid checken op WhatsApp","Naam","nog niet besloten, ik ben flexibel","Ik weet mijn datum nog niet","Datum","Personen","Is dat beschikbaar?","Kies je datum"],
 pl:["Data","Osoby","Imię","Sprawdź dostępność na WhatsApp","Imię","jeszcze nie wiem, mam elastyczny termin","Nie znam jeszcze daty","Data","Osoby","Czy ten termin jest dostępny?","Wybierz datę"],
 sv:["Ditt datum","Personer","Ditt namn","Kolla tillgänglighet på WhatsApp","Namn","inte bestämt än, jag är flexibel","Jag vet inte mitt datum än","Datum","Personer","Är det tillgängligt?","Välj datum"],
 da:["Din dato","Personer","Dit navn","Tjek ledighed på WhatsApp","Navn","ikke besluttet endnu, jeg er fleksibel","Jeg kender ikke min dato endnu","Dato","Personer","Er det ledigt?","Vælg dato"],
 cs:["Datum","Osoby","Vaše jméno","Ověřit dostupnost na WhatsApp","Jméno","ještě nevím, jsem flexibilní","Termín ještě nevím","Datum","Osoby","Je to dostupné?","Vyberte datum"],
 ru:["Дата","Человек","Ваше имя","Проверить наличие в WhatsApp","Имя","ещё не решил, дата гибкая","Я ещё не знаю дату","Дата","Человек","Этот вариант доступен?","Выберите дату"],
 tr:["Tarih","Kişi","Adınız","WhatsApp'ta müsaitlik sor","Ad","henüz karar vermedim, esnekim","Tarihim henüz belli değil","Tarih","Kişi","Bu tarih müsait mi?","Tarih seç"],
 ar:["التاريخ","عدد الأشخاص","الاسم","تحقق من التوفر على واتساب","الاسم","لم أحدد بعد، أنا مرن في التاريخ","لم أحدد تاريخي بعد","التاريخ","عدد الأشخاص","هل هذا التاريخ متاح؟","اختر التاريخ"],
 ja:["日付","人数","お名前","WhatsAppで空き状況を確認","お名前","まだ未定ですが、日程は柔軟です","日付はまだ未定です","日付","人数","この日程は空いていますか？","日付を選ぶ"],
 ko:["날짜","인원","이름","WhatsApp으로 가능 여부 확인","이름","아직 미정이지만 날짜는 유연합니다","날짜는 아직 미정입니다","날짜","인원","이 날짜에 예약 가능한가요?","날짜 선택"],
 zh:["日期","人数","姓名","在 WhatsApp 查询空位","姓名","还没确定，日期灵活","我的日期还没定","日期","人数","这个日期有空位吗？","选择日期"]
};
var L=Lb[lang]||Lb.en;
var PH={en:"mm/dd/yyyy",de:"dd.mm.yyyy",fr:"dd.mm.yyyy",es:"dd.mm.yyyy",it:"dd.mm.yyyy",nl:"dd.mm.yyyy",pl:"dd.mm.yyyy",pt:"dd.mm.yyyy",ru:"dd.mm.yyyy",sv:"dd.mm.yyyy",cs:"dd.mm.yyyy",da:"dd.mm.yyyy",ar:"dd.mm.yyyy",ja:"yyyy/mm/dd",ko:"yyyy/mm/dd",zh:"yyyy/mm/dd",tr:"dd.mm.yyyy"};
var DAYFIRST=/^(de|fr|es|it|nl|pl|pt|ru|sv|cs|da|ar|tr)$/;
function isoD(y,m,d){var dm=[31,((y%4===0&&y%100!==0)||y%400===0)?29:28,31,30,31,30,31,31,30,31,30,31];if(!(y>2000&&y<2100&&m>=1&&m<=12&&d>=1&&d<=dm[m-1]))return "";return y+"-"+("0"+m).slice(-2)+"-"+("0"+d).slice(-2);}
function parseDate(v,lg){v=(v||"").trim();if(!v)return "";var m;
 if((m=v.match(/^(\d{4})[-\/.](\d{1,2})[-\/.](\d{1,2})$/)))return isoD(+m[1],+m[2],+m[3]);
 if((m=v.match(/^(\d{1,2})[-\/.](\d{1,2})[-\/.](\d{4})$/)))return DAYFIRST.test(lg)?isoD(+m[3],+m[2],+m[1]):isoD(+m[3],+m[1],+m[2]);
 return "";}

if(hero&&!document.querySelector(".ewd-bar")&&!document.querySelector('[data-offer="price"]')){
 var inner=hero.querySelector(".hero-inner")||hero;
 var bar=document.createElement("form");bar.className="ewd-bar";bar.setAttribute("novalidate","");
 var opts="";for(var i=1;i<=10;i++){opts+='<option value="'+i+'"'+(i===2?" selected":"")+'>'+i+'</option>';}
 bar.innerHTML='<label><span>'+esc(L[0])+'</span><span class="ewd-dwrap"><input type="date" name="d"><em class="ewd-dph">'+esc(L[10])+'</em></span></label><label><span>'+esc(L[1])+'</span><select name="g">'+opts+'</select></label><label><span>'+esc(L[2])+'</span><input type="text" name="n" autocomplete="name" placeholder="'+esc(L[4])+'"></label><button type="submit">'+esc(L[3])+'</button>';
 if(!document.getElementById("ewd-bar-css")){var st=document.createElement("style");st.id="ewd-bar-css";st.textContent=".ewd-bar .ewd-dwrap{position:relative;display:block}.ewd-bar .ewd-dph{position:absolute;left:12px;top:50%;transform:translateY(-50%);pointer-events:none;font-style:normal;color:#6f6459;font-size:.92rem;text-transform:none;letter-spacing:0;white-space:nowrap}.ewd-bar .ewd-dwrap.filled .ewd-dph{display:none}.ewd-bar .ewd-dwrap:not(.filled):not(:focus-within) input::-webkit-datetime-edit{color:transparent}";document.head.appendChild(st);}
 var dw=bar.querySelector(".ewd-dwrap");
 function syncD(){dw.classList.toggle("filled",!!bar.d.value);}
 bar.d.addEventListener("input",syncD);bar.d.addEventListener("change",syncD);syncD();
 dw.addEventListener("click",function(){try{bar.d.showPicker();}catch(e){}});
 bar.addEventListener("submit",function(ev){
  ev.preventDefault();
  var rawD=bar.d.value,d=parseDate(rawD,lang)||rawD.trim(),g=bar.g.value,n=(bar.n.value||"").trim();
  var when="";
  if(d&&/^\d{4}-\d{2}-\d{2}$/.test(d)){try{when=new Date(d+"T12:00:00").toLocaleDateString(lang,{day:"numeric",month:"long",year:"numeric"});}catch(e){when=d;}}
  else when=d;
  if(window.ewdLogRequest)window.ewdLogRequest({type:"hero bar",date:rawD,people:g,name:n,page:location.pathname,lang:lang});
  var base=/3-days|gara-cave/.test(location.pathname)?"Hi Explore White Desert! I'd like to ask about the 3-day White Desert safari with Gara Cave from Cairo.":((Tx&&(Tx[lang]||Tx.en).msg)||"Hi Explore White Desert! I'd like to ask about the White Desert safari from Cairo.");
  var msg=base+(n?" "+L[4]+": "+n+".":"")+" "+L[7]+": "+(when||L[5])+". "+L[8]+": "+g+". "+L[9];
  try{if(window.goatcounter&&window.goatcounter.count){window.goatcounter.count({path:"hero-bar-whatsapp",title:location.pathname,event:true});}}catch(e){}
  try{if(window.gtag)window.gtag("event","availability_submit",{page:location.pathname,has_date:!!rawD,has_name:!!n,people:g,placement:"hero_bar"});}catch(e){}
  try{var _dev=/Mobi|Android|iPhone|iPad/i.test(navigator.userAgent)?"mobile":"desktop";var _p={event:"whatsapp_click",page:location.pathname,device:_dev,placement:"quick_bar"};window.dataLayer=window.dataLayer||[];window.dataLayer.push(_p);if(window.gtag)window.gtag("event","whatsapp_click",{page:_p.page,device:_dev,placement:"quick_bar"});}catch(e){}
  window.open("https://wa.me/"+WA+"?text="+encodeURIComponent(msg)+ewdUtm(),"_blank","noopener");
 });
 bar.addEventListener("focusin",function(){try{if(window.gtag)window.gtag("event","availability_box_used",{page:location.pathname,field:"hero_bar"});}catch(e){}},{once:true});
 var _h1=inner.querySelector("h1");if(_h1&&window.matchMedia("(max-width:899px)").matches){var _pr=inner.querySelector("p[data-offer]");var _anc=_h1;if(_pr){inner.insertBefore(_pr,_h1.nextSibling);_anc=_pr;}inner.insertBefore(bar,_anc.nextSibling);}else{inner.appendChild(bar);}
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

/* Design v3: categorised photo mosaic with "+N" and lightbox (own photos) */
(function(){
"use strict";
var lang=(document.documentElement.lang||"en").slice(0,2);
var P=[["k5-chalk-cliff",1000,1272,"l"],["k9-sunlit-chalk-dunes",1000,667,"l"],["k16-mushroom-rock-deep-blue",1000,1250,"l"],["k18-mushroom-rock-rope-fence",960,1280,"l"],["k15-white-chalk-ridge",1000,750,"l"],["k11-chalk-rock-blue-sky",452,768,"l"],["k3-black-desert-stones",964,1280,"l"],["k2-tent-campfire-sunset",964,1280,"c"],["k7-orange-tent-night",576,768,"c"],["k10-campfire-moon-dunes",576,768,"c"],["k17-camp-night-candles",640,640,"c"],["k19-sunset-black-tent",960,1280,"c"],["k20-night-campfire-guests",640,1140,"c"],["k22-bedouin-dinner-table",960,1280,"f"],["k13-sandboards-sunset",626,768,"s"],["k23-red-sandboard-dune",670,446,"s"],["k14-guests-mushroom-rock",614,768,"g"],["k4-guest-on-rocks",964,1280,"g"],["k6-chalk-rock-guests",1000,1250,"g"],["k21-guests-pushing-chalk-rock",1000,750,"g"],["k24-golden-rocks-tire-tracks",960,1280,"l"],["k25-mushroom-rock-sunset",962,1022,"l"],["k8-cave-stalactites",576,768,"l"],["k26-hot-spring-guests",800,750,"g"],["k27-guests-rock-formation",640,640,"g"],["k28-photographer-chalk-rock",612,408,"g"],["k29-chalk-golden-hour-clouds",670,446,"l"],["k30-stars-orange-tents-4x4",669,446,"c"],["k31-milky-way-chalk-hill",768,697,"l"]];
var A={"en":["Chalk cliff and towers in the White Desert","Sunlit chalk formations and dune ripples","Mushroom rock under a deep blue sky","Mushroom rock behind a rope fence under a deep blue sky","White chalk ridge and rock formations in the sun","Chalk rock under a blue sky with clouds","Spiral of stones at the foot of a Black Desert hill","Tent and campfire at sunset on white chalk","Orange camp tent at night with a campfire and moon","Guests at a campfire on white dunes under the moon","Camp at night with candles, a 4x4 and a tent","Sunset over the desert with a black pop-up tent","Guests around a night campfire under the stars","Bedouin dinner table with chicken, rice, salad and candles","Two sandboards standing in the dunes at sunset","A person carrying a red sandboard up a dune","Three guests in front of the mushroom rock","A guest sitting on rocks above the desert","Guests posing with a chalk rock","Guests pretending to push a chalk rock","Golden rock formations and tire tracks in a desert valley","Mushroom rock silhouetted against the sunset","Inside Gara Cave, stalactites and rock formations","Guests at the hot spring stop in the desert","Guests at a desert rock formation","A photographer on a chalk rock in the White Desert","Chalk formations at golden hour under clouds","Stars over orange tents and a 4x4 at the desert camp","The Milky Way over a chalk hill"],"ar":["جرف طباشيري وأبراج في الصحراء البيضاء","تكوينات طباشيرية مضاءة بالشمس وتموجات الكثبان","صخرة الفطر تحت سماء زرقاء داكنة","صخرة الفطر خلف سياج حبل تحت سماء زرقاء داكنة","حافة طباشيرية بيضاء وتكوينات صخرية في الشمس","صخرة طباشيرية تحت سماء زرقاء وغيوم","دوائر من الحجارة عند سفح تل في الصحراء السوداء","خيمة ونار مخيم عند الغروب على الطباشير الأبيض","خيمة برتقالية ليلاً مع نار القمر","ضيوف حول نار على كثبان بيضاء تحت القمر","مخيم ليلي بالشموع وسيارة دفع رباعي وخيمة","غروب الشمس فوق الصحراء مع خيمة سوداء","ضيوف حول نار مخيم ليلاً تحت النجوم","مائدة عشاء بدوية بالدجاج والأرز والسلطة والشموع","لوحان للتزلج على الرمال في الكثبان عند الغروب","شخص يحمل لوح تزلج أحمر صاعداً كثيباً","ثلاثة ضيوف أمام صخرة الفطر","زائرة جالسة على صخور فوق الصحراء","ضيوف مع صخرة طباشيرية","ضيوف يتظاهرون بدفع صخرة طباشيرية","تكوينات صخرية ذهبية وآثار إطارات في وادٍ صحراوي","صخرة الفطر على خلفية الغروب","داخل كهف جارا، هوابط وتكوينات صخرية","ضيوف عند محطة العين الساخنة في الصحراء","ضيوف عند تكوين صخري في الصحراء","مصور فوق صخرة طباشيرية في الصحراء البيضاء","تكوينات طباشيرية وقت الغروب الذهبي تحت السحب","نجوم فوق خيام برتقالية وسيارة دفع رباعي في المخيم","درب التبانة فوق تل طباشيري"],"es":["Acantilado y torres de tiza en el Desierto Blanco","Formaciones de tiza iluminadas y ondas de duna","Roca seta bajo un cielo azul intenso","Roca seta tras una valla de cuerda bajo un cielo azul intenso","Cresta de tiza blanca y formaciones rocosas al sol","Roca de tiza bajo un cielo azul con nubes","Espiral de piedras al pie de una colina del Desierto Negro","Tienda y hoguera al atardecer sobre tiza blanca","Tienda naranja de noche con hoguera y luna","Viajeros junto al fuego en dunas blancas bajo la luna","Campamento de noche con velas, un 4x4 y una tienda","Atardecer en el desierto con una tienda negra","Viajeros junto a una hoguera nocturna bajo las estrellas","Mesa de cena beduina con pollo, arroz, ensalada y velas","Dos tablas de sandboard en las dunas al atardecer","Una persona sube una duna con una tabla de sandboard roja","Tres viajeros frente a la roca seta","Una viajera sentada en las rocas sobre el desierto","Viajeros posando con una roca de tiza","Viajeros fingiendo empujar una roca de tiza","Formaciones rocosas doradas y huellas de neumaticos en un valle del desierto","Roca seta recortada contra el atardecer","Dentro de la cueva de Gara, estalactitas y formaciones rocosas","Huespedes en la parada de aguas termales en el desierto","Huespedes en una formacion rocosa del desierto","Un fotografo sobre una roca de tiza en el Desierto Blanco","Formaciones de tiza en la hora dorada bajo las nubes","Estrellas sobre tiendas naranjas y un 4x4 en el campamento","La Via Lactea sobre una colina de tiza"],"fr":["Falaise et tours de craie dans le Desert Blanc","Formations de craie au soleil et rides de dunes","Rocher champignon sous un ciel bleu profond","Rocher champignon derriere une corde sous un ciel bleu profond","Crete de craie blanche et formations rocheuses au soleil","Rocher de craie sous un ciel bleu avec nuages","Spirale de pierres au pied d'une colline du Desert Noir","Tente et feu de camp au coucher du soleil sur la craie blanche","Tente orange de nuit avec feu et lune","Voyageurs autour du feu sur des dunes blanches sous la lune","Camp de nuit avec bougies, un 4x4 et une tente","Coucher de soleil sur le desert avec une tente noire","Voyageurs autour d'un feu de camp de nuit sous les etoiles","Table de diner bedouin avec poulet, riz, salade et bougies","Deux planches de sandboard dans les dunes au coucher du soleil","Une personne monte une dune avec une planche de sandboard rouge","Trois voyageurs devant le rocher champignon","Une voyageuse assise sur des rochers au-dessus du desert","Voyageurs posant avec un rocher de craie","Voyageurs faisant semblant de pousser un rocher de craie","Formations rocheuses dorees et traces de pneus dans une vallee du desert","Rocher champignon en silhouette au coucher du soleil","Dans la grotte de Gara, stalactites et formations rocheuses","Voyageurs a l'etape de la source chaude dans le desert","Voyageurs devant une formation rocheuse du desert","Un photographe sur un rocher de craie dans le Desert Blanc","Formations de craie a l'heure doree sous les nuages","Etoiles au-dessus de tentes orange et d'un 4x4 au camp","La Voie lactee au-dessus d'une colline de craie"],"de":["Kalkklippe und Türme in der Weißen Wüste","Sonnenbeschienene Kalkformationen und Dünenrippel","Pilzfelsen unter tiefblauem Himmel","Pilzfelsen hinter einem Seilzaun unter tiefblauem Himmel","Weißer Kalkrücken und Felsformationen in der Sonne","Kalkfelsen unter blauem Himmel mit Wolken","Steinspirale am Fuß eines Hügels in der Schwarzen Wüste","Zelt und Lagerfeuer bei Sonnenuntergang auf weißem Kalk","Orangefarbenes Zelt bei Nacht mit Feuer und Mond","Gäste am Lagerfeuer auf weißen Dünen unter dem Mond","Camp bei Nacht mit Kerzen, einem 4x4 und einem Zelt","Sonnenuntergang in der Wüste mit einem schwarzen Zelt","Gäste am nächtlichen Lagerfeuer unter den Sternen","Beduinen-Abendessen mit Hähnchen, Reis, Salat und Kerzen","Zwei Sandboards in den Dünen bei Sonnenuntergang","Eine Person trägt ein rotes Sandboard eine Düne hinauf","Drei Gäste vor dem Pilzfelsen","Eine Besucherin sitzt auf Felsen über der Wüste","Gäste posieren mit einem Kalkfelsen","Gäste tun so, als schöben sie einen Kalkfelsen","Goldene Felsformationen und Reifenspuren in einem Wüstental","Pilzfelsen als Silhouette im Sonnenuntergang","In der Gara-Höhle, Stalaktiten und Felsformationen","Gäste an der heißen Quelle in der Wüste","Gäste an einer Felsformation in der Wüste","Ein Fotograf auf einem Kreidefelsen in der Weißen Wüste","Kreideformationen zur goldenen Stunde unter Wolken","Sterne über orangefarbenen Zelten und einem 4x4 im Camp","Die Milchstraße über einem Kreidehügel"],"it":["Scogliera e torri di gesso nel Deserto Bianco","Formazioni di gesso illuminate e onde di dune","Roccia a fungo sotto un cielo blu intenso","Roccia a fungo dietro una corda sotto un cielo blu intenso","Cresta di gesso bianco e formazioni rocciose al sole","Roccia di gesso sotto un cielo azzurro con nuvole","Spirale di sassi ai piedi di una collina del Deserto Nero","Tenda e falo al tramonto sul gesso bianco","Tenda arancione di notte con fuoco e luna","Ospiti al fuoco su dune bianche sotto la luna","Campo di notte con candele, un 4x4 e una tenda","Tramonto nel deserto con una tenda nera","Ospiti attorno al fuoco di notte sotto le stelle","Tavola per la cena beduina con pollo, riso, insalata e candele","Due tavole da sandboard sulle dune al tramonto","Una persona sale su una duna con una tavola da sandboard rossa","Tre ospiti davanti alla roccia a fungo","Un'ospite seduta sulle rocce sopra il deserto","Ospiti in posa con una roccia di gesso","Ospiti che fingono di spingere una roccia di gesso","Formazioni rocciose dorate e tracce di pneumatici in una valle del deserto","Roccia a fungo in controluce al tramonto","Dentro la grotta di Gara, stalattiti e formazioni rocciose","Ospiti alla sosta alla sorgente calda nel deserto","Ospiti presso una formazione rocciosa del deserto","Un fotografo su una roccia di gesso nel Deserto Bianco","Formazioni di gesso all'ora dorata sotto le nuvole","Stelle su tende arancioni e un 4x4 al campo","La Via Lattea sopra una collina di gesso"],"pt":["Penhasco e torres de giz no Deserto Branco","Formacoes de giz iluminadas e ondulacoes de duna","Rocha cogumelo sob um ceu azul profundo","Rocha cogumelo atras de uma corda sob um ceu azul profundo","Crista de giz branco e formacoes rochosas ao sol","Rocha de giz sob ceu azul com nuvens","Espiral de pedras ao pe de uma colina do Deserto Negro","Tenda e fogueira ao por do sol sobre giz branco","Tenda laranja a noite com fogueira e lua","Viajantes na fogueira em dunas brancas sob a lua","Acampamento a noite com velas, um 4x4 e uma tenda","Por do sol no deserto com uma tenda preta","Viajantes em volta da fogueira a noite sob as estrelas","Mesa de jantar beduina com frango, arroz, salada e velas","Duas pranchas de sandboard nas dunas ao por do sol","Uma pessoa sobe uma duna com uma prancha de sandboard vermelha","Tres viajantes diante da rocha cogumelo","Uma viajante sentada nas rochas sobre o deserto","Viajantes posando com uma rocha de giz","Viajantes fingindo empurrar uma rocha de giz","Formacoes rochosas douradas e marcas de pneus num vale do deserto","Rocha cogumelo em silhueta ao por do sol","Dentro da gruta de Gara, estalactites e formacoes rochosas","Hospedes na paragem da nascente quente no deserto","Hospedes numa formacao rochosa do deserto","Um fotografo numa rocha de giz no Deserto Branco","Formacoes de giz na hora dourada sob as nuvens","Estrelas sobre tendas laranja e um 4x4 no acampamento","A Via Lactea sobre uma colina de giz"],"pl":["Klif i wieze kredowe na Pustyni Bialej","Oswietlone sloncem formacje kredowe i fale wydm","Skala grzyb pod gleboko niebieskim niebem","Skala grzyb za linowym ogrodzeniem pod gleboko niebieskim niebem","Bialy kredowy grzbiet i formacje skalne w sloncu","Skala kredowa pod niebieskim niebem z chmurami","Spirala z kamieni u podnoza wzgorza na Pustyni Czarnej","Namiot i ognisko o zachodzie slonca na bialej kredzie","Pomaranczowy namiot noca z ogniskiem i ksiezycem","Goscie przy ognisku na bialych wydmach pod ksiezycem","Oboz nocą ze swiecami, terenowka i namiot","Zachod slonca na pustyni z czarnym namiotem","Goscie przy ognisku nocą pod gwiazdami","Beduinski stol z kurczakiem, ryzem, salatka i swiecami","Dwie deski do sandboardingu na wydmach o zachodzie slonca","Osoba wchodzi na wydme z czerwona deska do sandboardingu","Troje gosci przed skala grzyb","Turystka siedzaca na skalach nad pustynia","Goscie pozujacy przy skale kredowej","Goscie udajacy, ze pchaja skale kredowa","Zlote formacje skalne i slady opon w dolinie na pustyni","Skala grzyb w sylwetce na tle zachodu slonca","Wewnatrz jaskini Gara, stalaktyty i formacje skalne","Goscie przy goracym zrodle na pustyni","Goscie przy formacji skalnej na pustyni","Fotograf na kredowej skale na Bialej Pustyni","Kredowe formacje o zlotej godzinie pod chmurami","Gwiazdy nad pomaranczowymi namiotami i 4x4 w obozie","Droga Mleczna nad kredowym wzgorzem"]};
var H={"en":["Real moments","From our own trips",["All","Landscapes","Camp","Food","Sandboarding","Guests"]],"ar":["لحظات حقيقية","من رحلاتنا نحن",["الكل","المناظر","المخيم","الطعام","التزلج على الرمال","الضيوف"]],"es":["Momentos reales","De nuestros propios viajes",["Todo","Paisajes","Campamento","Comida","Sandboard","Viajeros"]],"fr":["Moments reels","De nos propres voyages",["Tout","Paysages","Camp","Repas","Sandboard","Voyageurs"]],"de":["Echte Momente","Von unseren eigenen Touren",["Alle","Landschaft","Camp","Essen","Sandboarding","Gäste"]],"it":["Momenti reali","Dai nostri viaggi",["Tutto","Paesaggi","Campo","Cibo","Sandboard","Ospiti"]],"pt":["Momentos reais","Das nossas proprias viagens",["Tudo","Paisagens","Acampamento","Comida","Sandboard","Viajantes"]],"pl":["Prawdziwe chwile","Z naszych wlasnych wypraw",["Wszystko","Krajobrazy","Oboz","Jedzenie","Sandboarding","Goscie"]]};
var CATS=["","l","c","f","s","g"];
var al=A[lang]||A.en, hh=H[lang]||H.en;
var old=document.querySelector('section[aria-label="Trip photos"]');var anchor=old||document.querySelector("#gallery")||document.querySelector("header.hero ~ section");
if(!anchor||document.querySelector(".ewd-mos"))return;
function src(i,s){return "/img/"+P[i][0]+(s?"-480":"")+".webp";}
var sec=document.createElement("section");sec.className="ewd-mos";
var chips="";for(var c=0;c<6;c++){chips+='<button type="button" class="chip'+(c?"":" on")+'" data-c="'+CATS[c]+'">'+hh[2][c]+'</button>';}
sec.innerHTML='<div class="wrap"><div class="eyebrow">'+hh[0]+'</div><h2>'+hh[1]+'</h2><div class="ewd-chips">'+chips+'</div><div class="ewd-mosg"></div></div>';
anchor.parentNode.insertBefore(sec,anchor);if(old)old.style.display="none";
var grid=sec.querySelector(".ewd-mosg"),set=[],cur=0,lb;
var HERO=[1,2,7,8,9,10,16,12,19,14];
function render(cat){
 set=[];
 if(!cat){HERO.forEach(function(i){set.push(i);});}
 else{P.forEach(function(p,i){if(p[3]===cat)set.push(i);});}
 var n=Math.min(5,set.length),h="";
 for(var k=0;k<n;k++){var i=set[k];h+='<button type="button" data-k="'+k+'" class="m'+k+'"><img src="'+src(i,0)+'" srcset="'+src(i,1)+' 480w, '+src(i,0)+' 1000w" sizes="(max-width:700px) 50vw, 25vw" width="'+P[i][1]+'" height="'+P[i][2]+'" alt="'+al[i]+'" loading="lazy">'+(k===4&&set.length>5?'<em>+'+(set.length-5)+'</em>':'')+'</button>';}
 grid.className="ewd-mosg n"+n;grid.innerHTML=h;}
render("");
function show(n){cur=(n+set.length)%set.length;var i=set[cur];var im=lb.querySelector("img");im.src=src(i,0);im.alt=al[i];}
function open(n){lb=document.createElement("div");lb.className="lb ewd-lb";lb.setAttribute("role","dialog");lb.innerHTML='<img alt=""><b>&times;</b><u class="p">&lsaquo;</u><u class="n">&rsaquo;</u>';document.body.appendChild(lb);show(n);
 function close(){lb.remove();document.removeEventListener("keydown",k);}
 function k(e){if(e.key==="Escape")close();if(e.key==="ArrowRight")show(cur+1);if(e.key==="ArrowLeft")show(cur-1);}
 lb.addEventListener("click",function(e){var t=e.target;if(t.className==="n"){e.stopPropagation();show(cur+1);}else if(t.className==="p"){e.stopPropagation();show(cur-1);}else close();});
 document.addEventListener("keydown",k);}
sec.addEventListener("click",function(e){
 var ch=e.target.closest(".chip");
 if(ch){sec.querySelectorAll(".chip").forEach(function(x){x.classList.remove("on");});ch.classList.add("on");render(ch.getAttribute("data-c"));return;}
 var b=e.target.closest("button[data-k]");if(b)open(+b.getAttribute("data-k"));});
})();
/* show the floating WhatsApp button on phones only after the hero button has scrolled out of view */
(function(){var b=document.querySelector("header.hero .btn");if(!b||!("IntersectionObserver" in window)){document.body.classList.add("ewd-pastcta");return;}
new IntersectionObserver(function(e){document.body.classList.toggle("ewd-pastcta",!e[0].isIntersecting&&e[0].boundingClientRect.top<0);}).observe(b);})();
/* headline accent: colour the part of the H1 after the first line break */
(function(){var h=document.querySelector("header.hero h1,.hero h1");if(!h||h.querySelector(".ewd-acc"))return;var br=h.querySelector("br");if(!br)return;var sp=document.createElement("span");sp.className="ewd-acc";var n=br.nextSibling,nodes=[];while(n){nodes.push(n);n=n.nextSibling;}if(!nodes.length)return;nodes.forEach(function(x){sp.appendChild(x);});h.appendChild(sp);})();
(function(){var h=document.querySelector(".subhero h1");if(!h||h.querySelector(".ewd-acc")||h.querySelector("br"))return;var t=h.textContent.trim().split(/\s+/);if(t.length<2)return;var last=t.pop();var node=h.lastChild;while(node&&node.nodeType===3&&!node.textContent.trim()){node=node.previousSibling;}if(!node||node.nodeType!==3)return;var m=node.textContent.match(/^(.*[\s])(\S+\s*)$/);if(!m)return;node.textContent=m[1];var sp=document.createElement("span");sp.className="ewd-acc";sp.textContent=m[2];h.insertBefore(sp,node.nextSibling);})();

/* booking request log -> our own Google Form ('EWD Website Leads', in the site's own Google
   account), fired in the background so the guest never waits.
   WhatsApp opens the moment the button is tapped, with the date and party size already in
   the message. The record post runs alongside it and never blocks or delays the open.
   If the record cannot be sent it is queued in localStorage and re-sent on a later page load.
   (2026-12-08: moved off the old third-party form service to this form, because nobody could
   prove who owns that account.) */
(function () {
  var F = "https://docs.google.com/forms/d/e/1FAIpQLSf-ukbLXpC4UqQMBjHrF0pYpE0o9QTgnPGENGoKSvuEMXvgEA/formResponse";
  var F_PAGE = "entry.1115922708", F_SOURCE = "entry.2127690704", F_COUNTRY = "entry.587235531", F_DETAILS = "entry.155425549";
  var QK = "ewd_q_v1", last = null;
  var realOpen = window.open;
  window.open = function (u, n, f) {
    var w = realOpen.call(window, u, n, f);
    if (!w && typeof u === "string" && u.indexOf("wa.me") > -1) whatsappBlocked(u);
    return w;
  };
  function readQ() { try { return JSON.parse(localStorage.getItem(QK) || "[]"); } catch (e) { return []; } }
  function writeQ(a) { try { localStorage.setItem(QK, JSON.stringify(a.slice(-20))); } catch (e) {} }
  function device() { return /Mobi|Android|iPhone|iPad/i.test(navigator.userAgent) ? "mobile" : "desktop"; }
  function lang() { return document.documentElement.lang || ""; }
  function page() { return location.pathname; }
  /* the form has Page / Source / Country / Details columns: everything the guest typed goes in
     Details, so the name and the WhatsApp number are kept */
  function details(d) {
    var p = ["booking"];
    if (d.type) p.push("type=" + d.type);
    if (d.date) p.push("date=" + d.date);
    if (d.people) p.push("people=" + d.people);
    if (d.name) p.push("name=" + d.name);
    if (d.phone) p.push("phone=" + d.phone);
    p.push("page=" + (d.page || page()));
    p.push("lang=" + (d.lang || lang()));
    p.push("device=" + device());
    p.push("at=" + new Date().toISOString());
    return p.join(" | ");
  }
  function post(d) {
    try {
      var fd = new FormData();
      fd.append(F_PAGE, String(d.page || page()));
      fd.append(F_SOURCE, "wa-book-detail");
      fd.append(F_COUNTRY, "?");
      fd.append(F_DETAILS, details(d));
      /* tell lead-track.js this booking already has a row, so it does not add a second one */
      try { sessionStorage.setItem("ewd_book_at", String(Date.now())); } catch (e) {}
      if (navigator.sendBeacon && navigator.sendBeacon(F, fd)) return Promise.resolve(true);
      return fetch(F, { method: "POST", mode: "no-cors", body: fd, keepalive: true })
        .then(function () { return true; }, function () { return false; });
    } catch (e) { return Promise.resolve(false); }
  }
  function fallback(url) {
    try {
      var box = document.getElementById("ewd-fallback");
      if (!box) {
        box = document.createElement("div");
        box.id = "ewd-fallback";
        box.setAttribute("style", "position:fixed;left:12px;right:12px;bottom:12px;z-index:99999;background:#111;color:#fff;padding:14px 16px;border-radius:12px;font:15px/1.4 system-ui,sans-serif;box-shadow:0 6px 24px rgba(0,0,0,.3)");
        document.body.appendChild(box);
      }
      box.innerHTML = 'Your request is saved. Tap to send it on WhatsApp: <a style="color:#7ee787;font-weight:700" href="' + url + '">open WhatsApp</a>';
    } catch (e) {}
  }
  function whatsappBlocked(url) {
    if (last) { try { post(last); } catch (e) {} }
    fallback(url);
  }
  function flush() {
    var q = readQ();
    if (!q.length) return;
    writeQ([]);
    var again = [], i = 0;
    (function next() {
      if (i >= q.length) { if (again.length) writeQ(again); return; }
      var d = q[i++];
      post(d).then(function (ok) { if (!ok) again.push(d); next(); });
    })();
  }
  window.ewdLogRequest = function (d, cb) {
    last = d;
    var p = post(d).then(function (ok) {
      if (!ok) { var q = readQ(); q.push(d); writeQ(q); }
      return ok;
    });
    if (typeof cb === "function") { p.then(cb); }
    return p;
  };
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", flush); } else { setTimeout(flush, 1200); }
  window.addEventListener("load", function () { setTimeout(flush, 2500); });
})();

/* Article templates at desktop width: the WhatsApp card lives in the right rail as a real sticky
   block, beside the reader from the top of the article, instead of only appearing at the bottom of
   the viewport. It is built from the same card the rest of the site uses, so the label, the number
   and the tracking placement are identical. Below 1200px, and on every non-article template, the
   fixed card is untouched and keeps its show-on-scroll behaviour. */
(function () {
  var timer = null;
  function build() {
    var wide = window.matchMedia('(min-width:1200px)').matches;
    var wrap = document.querySelector('body > article') || document.querySelector('article');
    var src = document.querySelector('.sticky');
    var isArticle = !!wrap && !document.querySelector('.cols') && !!document.querySelector('article, main h1, h1');
    var rail = document.querySelector('.ewd-rail');
    if (!wide || !isArticle || !src || !src.innerHTML) {
      if (rail) rail.parentNode.removeChild(rail);
      document.body.classList.remove('ewd-rail-on');
      return;
    }
    if (rail) return;
    var card = document.createElement('div');
    card.className = 'ewd-rail';
    card.setAttribute('aria-label', 'Book on WhatsApp');
    card.innerHTML = '<div class="ewd-rail-in">' + src.innerHTML + '</div>';
    wrap.appendChild(card);
    document.body.classList.add('ewd-rail-on');
  }
  function go() { clearTimeout(timer); timer = setTimeout(build, 120); }
  if (document.readyState !== 'loading') go(); else document.addEventListener('DOMContentLoaded', go);
  window.addEventListener('resize', go, { passive: true });
})();

/* The guides family and the translated pages still carry the older <nav> markup. Give that nav the
   same green WhatsApp pill the other templates have, built from the page's own WhatsApp link and its
   own button label, so nothing is invented and the tracking placement matches the rest of the site. */
(function () {
  function pill() {
    var nav = document.querySelector('body > nav:not(.nav)');
    if (!nav) return;
    var wrap = nav.querySelector('.wrap');
    if (!wrap || wrap.querySelector('.ewd-hdr-wa')) return;
    var stripLink = document.querySelector('.ewd-top a[href*="wa.me"]');
    var labelSrc = document.querySelector('.waCta-b') || document.querySelector('.waCta a[href*="wa.me"]');
    if (!stripLink || !labelSrc) return;
    var a = document.createElement('a');
    a.className = 'btn btn-sm ewd-hdr-wa';
    a.href = stripLink.getAttribute('href');
    a.setAttribute('data-placement', 'header');
    a.setAttribute('rel', 'noopener');
    a.textContent = (labelSrc.textContent || '').trim() || 'Book on WhatsApp';
    var ld = wrap.querySelector('.langdd');
    if (ld && ld.parentNode === wrap) wrap.insertBefore(a, ld.nextSibling);
    else wrap.appendChild(a);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', pill);
  else pill();
})();

/* Language pills: several nav variants list bare two-letter codes where the rest of the site shows
   native names. Any list inside the nav that spans eight or more locales is a language list - relabel
   it with the same native names and add the two locales it may be missing. Hrefs stay the page's own. */
(function () {
  var NAMES = {en:'English',ar:'\u0627\u0644\u0639\u0631\u0628\u064a\u0629',de:'Deutsch',fr:'Fran\u00e7ais',es:'Espa\u00f1ol',it:'Italiano',pt:'Portugu\u00eas',nl:'Nederlands',da:'Dansk',sv:'Svenska',pl:'Polski',cs:'\u010ce\u0161tina',ru:'\u0420\u0443\u0441\u0441\u043a\u0438\u0439',tr:'T\u00fcrk\u00e7e',ja:'\u65e5\u672c\u8a9e',ko:'\ud55c\uad6d\uc5b4',zh:'\u4e2d\u6587'};
  function codeOf(a) {
    var h = a.getAttribute('href') || '';
    if (h === '/' || h === '' || h === './') return 'en';
    var m = h.match(/^\/([a-z]{2})(\/|$)/);
    return m ? m[1] : null;
  }
  function fill(box) {
    if (!box || box.getAttribute('data-native') === '1') return;
    var links = [].slice.call(box.querySelectorAll('a'));
    var codes = {}, n = 0;
    links.forEach(function (a) { var c = codeOf(a); if (c && !codes[c]) { codes[c] = 1; n++; } });
    if (n < 8) return;
    links.forEach(function (a) {
      var c = codeOf(a);
      if (!c) return;
      if (NAMES[c]) a.textContent = NAMES[c];
      a.setAttribute('hreflang', c);
    });
    ['tr', 'zh'].forEach(function (c) {
      if (codes[c]) return;
      var a = document.createElement('a');
      a.href = '/' + c + '/';
      a.textContent = NAMES[c];
      a.setAttribute('hreflang', c);
      box.appendChild(a);
    });
    box.setAttribute('data-native', '1');
  }
  function run() {
    [].forEach.call(document.querySelectorAll('nav details'), function (d) {
      fill(d.querySelector('.panel.langs') || d.querySelector('.langs') || d.querySelector('.panel') || d);
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run);
  else run();
})();

/* Item 4: on the localized pages the price sits in a beige card inside the hero photo. Lift it out
   and render it as the same full-width cream strip the English template uses below the hero. The
   wording is the page's own; only the position and the styling change. */
(function () {
  function run() {
    var p = document.querySelector('p[data-offer="price"]');
    if (!p || p.closest('.price-strip')) return;
    var hero = p.closest('header');
    /* A page whose price sits in the article body, not in a hero, has nothing to lift out of.
       The strip was still built and the paragraph moved into it, which took the price off the
       page entirely: the strip was never inserted because there is no hero to insert it after.
       Leave those pages alone; their own cream card is the price block. */
    if (!hero || !hero.parentNode) return;
    p.removeAttribute('style');
    var strip = document.createElement('div');
    strip.className = 'price-strip';
    strip.id = 'price';
    var inner = document.createElement('div');
    inner.className = 'wrap';
    inner.appendChild(p);
    strip.appendChild(inner);
    if (hero && hero.parentNode) hero.parentNode.insertBefore(strip, hero.nextSibling);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run);
  else run();
})();

/* the cookie strip's height, so the WhatsApp bar can sit directly above it */
(function(){
  function setCookieH(){
    try{
      var c=document.querySelector('.wd-cookie');
      var h=c?Math.round(c.getBoundingClientRect().height):0;
      document.documentElement.style.setProperty('--cookieH',(h>0?h:56)+'px');
    }catch(e){}
  }
  setCookieH();
  window.addEventListener('resize',setCookieH,{passive:true});
  window.addEventListener('orientationchange',setCookieH,{passive:true});
  document.addEventListener('DOMContentLoaded',setCookieH);
  var n=0,t=setInterval(function(){setCookieH();if(++n>40){clearInterval(t)}},250);
  if(window.MutationObserver){
    try{new MutationObserver(setCookieH).observe(document.documentElement,{attributes:true,attributeFilter:['class']})}catch(e){}
    try{new MutationObserver(setCookieH).observe(document.body,{childList:true,subtree:false})}catch(e){}
  }
})();
