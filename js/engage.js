/* EWD engagement: visible time-on-page + pages-per-session -> leads sheet (our own Google Form).
   2026-12-08: repointed from a second form whose owner we could not name. Free, no cookies. */
(function () {
  /* v8 (2026-12-10): write only from a production host. Local previews, file:// renders and
     the netlify copy must never reach the leads sheet or the visit counters. */
  var EWD_HOSTS = ['explorewhitedesert.com', 'www.explorewhitedesert.com', 'explorewhitedesert.github.io'];
  if (EWD_HOSTS.indexOf(location.hostname) === -1) return;
  if (/[?&]skipgc/.test(location.search)) return; /* agent QA exclusion */
  var EP = "https://docs.google.com/forms/d/e/1FAIpQLSf-ukbLXpC4UqQMBjHrF0pYpE0o9QTgnPGENGoKSvuEMXvgEA/formResponse";
  var F_PAGE = "entry.1115922708", F_SRC = "entry.2127690704", F_CTY = "entry.587235531", F_DET = "entry.155425549";
  try {
    var t0 = performance.now(), vis = document.visibilityState === "visible", acc = 0, last = t0;
    function tick() { var n = performance.now(); if (vis) acc += n - last; last = n; }
    document.addEventListener("visibilitychange", function () { tick(); vis = document.visibilityState === "visible"; });
    var pc = 1;
    try { pc = (+sessionStorage.getItem("ewd_pc") || 0) + 1; sessionStorage.setItem("ewd_pc", pc); } catch (e) {}
    var cty = ""; /* no third-party IP country lookup (removed 2026-12-05); language travels in the details */
    var sent = false;
    function send() {
      tick();
      if (sent) return; sent = true;
      var sec = Math.round(acc / 1000);
      var src = "direct", m = location.search.match(/utm_source=([^&]+)/);
      if (m) src = decodeURIComponent(m[1]);
      else if (document.referrer) { try { src = new URL(document.referrer).hostname; } catch (e) {} }
      var mob = /Mobi|Android/i.test(navigator.userAgent) ? "mobile" : "desktop";
      var det = "engagement | " + sec + "s visible | page " + pc + " in session | " + mob + " | lang=" + navigator.language;
      try {
        var fd = new FormData();
        fd.append(F_PAGE, location.pathname);
        fd.append(F_SRC, src);
        fd.append(F_CTY, cty);
        fd.append(F_DET, det);
        navigator.sendBeacon(EP, fd);
      } catch (e) {}
    }
    window.addEventListener("pagehide", send);
  } catch (e) {}
})();

/* EWD conversion events: form_start (first interaction with a booking or enquiry form) and form_submit.
   Fire-and-forget to GA4; no field values are read or sent. */
(function () {
  if (typeof window.gtag !== "function") return;
  var started = {};
  function mark(f, name) {
    var key = f.id || name;
    if (started[key]) return;
    started[key] = 1;
    window.gtag("event", "form_start", { form_id: key, form_name: name });
  }
  function wire(f, name) {
    if (!f) return;
    var onFirst = function () { mark(f, name); };
    f.addEventListener("focusin", onFirst, true);
    f.addEventListener("input", onFirst, true);
    f.addEventListener("submit", function () {
      window.gtag("event", "form_submit", { form_id: f.id || name, form_name: name });
    });
  }
  function init() {
    wire(document.getElementById("waBook"), "booking_whatsapp");
    wire(document.getElementById("enqForm"), "enquiry_email");
    document.querySelectorAll("form").forEach(function (f) {
      if (f.id === "waBook" || f.id === "enqForm") return;
      if (f.querySelector("input[type=date],input[type=email],textarea")) wire(f, f.id || "other_form");
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();

/* EWD conversion layer: page-specific WhatsApp prefill + above-the-fold availability box. */
(function () {
  if (/[?&]skipconv/.test(location.search)) return;
  var NUM = "201278220004";
  var L = ((document.documentElement.lang || "en").split("-")[0] || "en").toLowerCase();
  var T = {
    en: { hi: "Hi Explore White Desert!", book: "Book on WhatsApp", look: "I'm looking at ", opt: "optional", name: "Your name", when: "When do you want to go?", ppl: "People", date: "Date", avail: "Is it available?", flex: "not decided yet, I am flexible", go: "Check availability on WhatsApp", unsure: "I'm not sure of my date yet", ph: "Name" , ws: "Your date", dp: "Choose your date"},
    ar: { hi: "مرحبا Explore White Desert!", book: "احجز على واتساب", look: "أنا مهتم بـ ", opt: "اختياري", name: "الاسم", when: "متى تحب أن تذهب؟", ppl: "عدد الأشخاص", date: "التاريخ", avail: "هل هذا التاريخ متاح؟", flex: "لم أحدد بعد، أنا مرن في التاريخ", go: "تحقق من التوفر على واتساب", unsure: "لم أحدد تاريخي بعد", ph: "الاسم" , ws: "التاريخ", dp: "اختر التاريخ"},
    de: { hi: "Hallo Explore White Desert!", book: "Auf WhatsApp buchen", look: "Ich interessiere mich für ", opt: "optional", name: "Ihr Name", when: "Wann möchten Sie fahren?", ppl: "Personen", date: "Datum", avail: "Ist das verfügbar?", flex: "noch nicht entschieden, ich bin flexibel", go: "Verfügbarkeit auf WhatsApp prüfen", unsure: "Ich kenne mein Datum noch nicht", ph: "Name" , ws: "Ihr Datum", dp: "Datum wählen"},
    fr: { hi: "Bonjour Explore White Desert !", book: "Réserver sur WhatsApp", look: "Je regarde ", opt: "facultatif", name: "Votre nom", when: "Quand voulez-vous partir ?", ppl: "Personnes", date: "Date", avail: "Est-ce disponible ?", flex: "pas encore décidé, je suis flexible", go: "Vérifier la disponibilité sur WhatsApp", unsure: "Je ne connais pas encore ma date", ph: "Nom" , ws: "Votre date", dp: "Choisir une date"},
    es: { hi: "¡Hola Explore White Desert!", book: "Reservar por WhatsApp", look: "Estoy viendo ", opt: "opcional", name: "Su nombre", when: "¿Cuándo quiere ir?", ppl: "Personas", date: "Fecha", avail: "¿Está disponible?", flex: "aún no lo he decidido, soy flexible", go: "Consultar disponibilidad en WhatsApp", unsure: "Todavía no sé mi fecha", ph: "Nombre" , ws: "Su fecha", dp: "Elige tu fecha"},
    it: { hi: "Ciao Explore White Desert!", book: "Prenota su WhatsApp", look: "Sto guardando ", opt: "facoltativo", name: "Il suo nome", when: "Quando vuole partire?", ppl: "Persone", date: "Data", avail: "È disponibile?", flex: "non ancora deciso, sono flessibile", go: "Verifica disponibilità su WhatsApp", unsure: "Non ho ancora deciso la data", ph: "Nome" , ws: "La sua data", dp: "Scegli la data"},
    pt: { hi: "Olá Explore White Desert!", book: "Reservar no WhatsApp", look: "Estou a ver ", opt: "opcional", name: "O seu nome", when: "Quando quer ir?", ppl: "Pessoas", date: "Data", avail: "Está disponível?", flex: "ainda não decidi, sou flexível", go: "Ver disponibilidade no WhatsApp", unsure: "Ainda não sei a minha data", ph: "Nome" , ws: "A sua data", dp: "Escolha a data"},
    nl: { hi: "Hallo Explore White Desert!", book: "Boeken via WhatsApp", look: "Ik kijk naar ", opt: "optioneel", name: "Uw naam", when: "Wanneer wilt u gaan?", ppl: "Personen", date: "Datum", avail: "Is dat beschikbaar?", flex: "nog niet besloten, ik ben flexibel", go: "Beschikbaarheid checken op WhatsApp", unsure: "Ik weet mijn datum nog niet", ph: "Naam" , ws: "Uw datum", dp: "Kies je datum"},
    pl: { hi: "Cześć Explore White Desert!", book: "Zarezerwuj przez WhatsApp", look: "Patrzę na ", opt: "opcjonalnie", name: "Imię", when: "Kiedy chcesz jechać?", ppl: "Osoby", date: "Data", avail: "Czy ten termin jest dostępny?", flex: "jeszcze nie wiem, mam elastyczny termin", go: "Sprawdź dostępność na WhatsApp", unsure: "Nie znam jeszcze daty", ph: "Imię" , ws: "Data", dp: "Wybierz datę"},
    sv: { hi: "Hej Explore White Desert!", book: "Boka via WhatsApp", look: "Jag tittar på ", opt: "valfritt", name: "Ditt namn", when: "När vill du åka?", ppl: "Personer", date: "Datum", avail: "Är det tillgängligt?", flex: "inte bestämt än, jag är flexibel", go: "Kolla tillgänglighet på WhatsApp", unsure: "Jag vet inte mitt datum än", ph: "Namn" , ws: "Ditt datum", dp: "Välj datum"},
    da: { hi: "Hej Explore White Desert!", book: "Book via WhatsApp", look: "Jeg kigger på ", opt: "valgfrit", name: "Dit navn", when: "Hvornår vil du afsted?", ppl: "Personer", date: "Dato", avail: "Er det ledigt?", flex: "ikke besluttet endnu, jeg er fleksibel", go: "Tjek ledighed på WhatsApp", unsure: "Jeg kender ikke min dato endnu", ph: "Navn" , ws: "Din dato", dp: "Vælg dato"},
    cs: { hi: "Dobrý den Explore White Desert!", book: "Rezervovat přes WhatsApp", look: "Zajímá mě ", opt: "nepovinné", name: "Vaše jméno", when: "Kdy chcete jet?", ppl: "Osoby", date: "Datum", avail: "Je to dostupné?", flex: "ještě nevím, jsem flexibilní", go: "Ověřit dostupnost na WhatsApp", unsure: "Termín ještě nevím", ph: "Jméno" , ws: "Datum", dp: "Vyberte datum"},
    ru: { hi: "Здравствуйте, Explore White Desert!", book: "Забронировать в WhatsApp", look: "Меня интересует ", opt: "необязательно", name: "Ваше имя", when: "Когда вы хотите поехать?", ppl: "Человек", date: "Дата", avail: "Этот вариант доступен?", flex: "ещё не решил, дата гибкая", go: "Проверить наличие в WhatsApp", unsure: "Я ещё не знаю дату", ph: "Имя" , ws: "Дата", dp: "Выберите дату"},
    tr: { hi: "Merhaba Explore White Desert!", book: "WhatsApp'tan rezervasyon", look: "İlgilendiğim tur: ", opt: "isteğe bağlı", name: "Adınız", when: "Ne zaman gitmek istersiniz?", ppl: "Kişi", date: "Tarih", avail: "Bu tarih müsait mi?", flex: "henüz karar vermedim, esnekim", go: "WhatsApp'ta müsaitlik sor", unsure: "Tarihim henüz belli değil", ph: "Ad" , ws: "Tarih", dp: "Tarih seç"},
    ja: { hi: "こんにちは Explore White Desert です！", book: "WhatsAppで予約", look: "興味があるのは ", opt: "任意", name: "お名前", when: "いつ行きたいですか？", ppl: "人数", date: "日付", avail: "この日程は空いていますか？", flex: "まだ未定ですが、日程は柔軟です", go: "WhatsAppで空き状況を確認", unsure: "日付はまだ未定です", ph: "お名前" , ws: "日付", dp: "日付を選ぶ"},
    ko: { hi: "안녕하세요 Explore White Desert입니다!", book: "WhatsApp으로 예약", look: "관심 있는 투어: ", opt: "선택", name: "이름", when: "언제 가고 싶으세요?", ppl: "인원", date: "날짜", avail: "이 날짜에 예약 가능한가요?", flex: "아직 미정이지만 날짜는 유연합니다", go: "WhatsApp으로 가능 여부 확인", unsure: "날짜는 아직 미정입니다", ph: "이름" , ws: "날짜", dp: "날짜 선택"},
    zh: { hi: "您好 Explore White Desert！", book: "在WhatsApp预订", look: "我感兴趣的是 ", name: "姓名", when: "您想什么时候去？", ppl: "人数", date: "日期", avail: "这个日期有空位吗？", flex: "还没确定，日期灵活", go: "在 WhatsApp 查询空位", unsure: "我的日期还没定", ph: "姓名" , ws: "日期", dp: "选择日期"}
  };
  var t = T[L] || T.en;
  var ART = { en: ["The","A","An"], de: ["Der","Die","Das","Ein","Eine"], fr: ["Le","La","Les","L'","Un","Une","Des"], es: ["El","La","Los","Las","Un","Una"], it: ["Il","Lo","La","L'","I","Gli","Le","Un","Uno","Una"], pt: ["O","A","Os","As","Um","Uma"], nl: ["De","Het","Een"], sv: ["Den","Det","De","En","Ett"], da: ["Den","Det","De","En","Et"] };
  function sentenceName(n) {
    var list = ART[L] || [];
    for (var i = 0; i < list.length; i++) {
      var a = list[i];
      if (n.slice(0, a.length) !== a) continue;
      var next = n.charAt(a.length);
      if (a.charAt(a.length - 1) === "'" || n.length === a.length || /\s/.test(next)) return a.toLowerCase() + n.slice(a.length);
    }
    return n;
  }
  var GEN = {
    en: "Hi, I'd like to ask about a White Desert trip from Cairo.",
    ar: "\u0623\u0647\u0644\u0627\u064b\u060c \u0639\u0627\u064a\u0632 \u0623\u0633\u0623\u0644 \u0639\u0646 \u0631\u062d\u0644\u0629 \u0627\u0644\u0635\u062d\u0631\u0627\u0621 \u0627\u0644\u0628\u064a\u0636\u0627\u0621 \u0645\u0646 \u0627\u0644\u0642\u0627\u0647\u0631\u0629.",
    de: "Hallo, ich m\u00f6chte nach einer Tour in die Wei\u00dfe W\u00fcste ab Kairo fragen.",
    fr: "Bonjour, je voudrais me renseigner sur une excursion dans le D\u00e9sert Blanc au d\u00e9part du Caire.",
    es: "Hola, quiero preguntar por una excursi\u00f3n al Desierto Blanco desde El Cairo.",
    it: "Ciao, vorrei chiedere informazioni su un viaggio nel Deserto Bianco dal Cairo.",
    pt: "Ol\u00e1, gostaria de perguntar sobre uma viagem ao Deserto Branco a partir do Cairo.",
    nl: "Hallo, ik wil graag vragen naar een tocht naar de Witte Woestijn vanuit Ca\u00efro.",
    pl: "Dzie\u0144 dobry, chcia\u0142bym zapyta\u0107 o wycieczk\u0119 na Bia\u0142\u0105 Pustyni\u0119 z Kairu.",
    sv: "Hej, jag skulle vilja fr\u00e5ga om en resa till Vita \u00f6knen fr\u00e5n Kairo.",
    da: "Hej, jeg vil gerne sp\u00f8rge om en tur til Den Hvide \u00d8rken fra Cairo.",
    cs: "Dobr\u00fd den, cht\u011bl bych se zeptat na v\u00fdlet na B\u00edlou pou\u0161\u0165 z K\u00e1hiry.",
    ru: "\u0417\u0434\u0440\u0430\u0432\u0441\u0442\u0432\u0443\u0439\u0442\u0435, \u0445\u043e\u0447\u0443 \u0443\u0437\u043d\u0430\u0442\u044c \u043e \u043f\u043e\u0435\u0437\u0434\u043a\u0435 \u0432 \u0411\u0435\u043b\u0443\u044e \u043f\u0443\u0441\u0442\u044b\u043d\u044e \u0438\u0437 \u041a\u0430\u0438\u0440\u0430.",
    tr: "Merhaba, Kahire'den Beyaz \u00c7\u00f6l turu hakk\u0131nda bilgi almak istiyorum.",
    ja: "\u3053\u3093\u306b\u3061\u306f\u3002\u30ab\u30a4\u30ed\u767a\u306e\u767d\u7802\u6f20\u30c4\u30a2\u30fc\u306b\u3064\u3044\u3066\u8cea\u554f\u3057\u305f\u3044\u3067\u3059\u3002",
    ko: "\uc548\ub155\ud558\uc138\uc694. \uce74\uc774\ub85c \ucd9c\ubc1c \ud654\uc774\ud2b8 \ub370\uc800\ud2b8 \ud22c\uc5b4\uc5d0 \ub300\ud574 \ubb38\uc758\ud558\uace0 \uc2f6\uc2b5\ub2c8\ub2e4.",
    zh: "\u4f60\u597d\uff0c\u6211\u60f3\u54a8\u8be2\u4ece\u5f00\u7f57\u51fa\u53d1\u7684\u767d\u6c99\u6f20\u884c\u7a0b\u3002"
  };
  function tripName() {
    var el = document.querySelector("[data-trip-name]");
    var n = el ? (el.getAttribute("data-trip-name") || "") : "";
    n = n.replace(/\s+/g, " ").trim();
    if (!n) return "";
    return sentenceName(n.length > 90 ? n.slice(0, 90).trim() : n);
  }
  function link(text) {
    return "https://wa.me/" + NUM + "?text=" + encodeURIComponent(text);
  }
  var CJK = (L === "ja" || L === "zh");
  var SEP = CJK ? "\u3002" : ". ";
  function baseMsg() {
    var nm = tripName();
    if (nm) return t.hi + " " + t.look + nm.replace(/[.!\u3002\s]+$/, "") + SEP;
    return (GEN[L] || GEN.en) + (CJK ? "" : " ");
  }
  function initSticky() {
    var a = document.querySelector('.sticky a[href*="wa.me/' + NUM + '"]');
    if (!a) {
      /* The enquiry-form pages carry their own bar ("Send enquiry"): do not stack a second one. */
      if (document.querySelector('.sticky.bkbar') || document.querySelector('.sticky [data-enq-scroll]')) return;
      var wrap = document.createElement("div");
      wrap.className = "sticky";
      a = document.createElement("a");
      a.className = "btn";
      a.rel = "noopener";
      a.textContent = t.book || "Book on WhatsApp";
      wrap.appendChild(a);
      document.body.appendChild(wrap);
    }
    a.href = link(baseMsg() + t.ws + ": ");
  }
  function track(name, params) {
    try {
      window.dataLayer = window.dataLayer || [];
      window.dataLayer.push(Object.assign({ event: name }, params || {}));
      if (window.gtag) window.gtag("event", name, params || {});
    } catch (e) {}
  }
  function initWaTracking() {
    document.addEventListener("click", function (e) {
      var a = e.target && e.target.closest ? e.target.closest('a[href*="wa.me"]') : null;
      if (!a) return;
      var placement = a.closest("#ewdAvail") ? "booking_box" : (a.closest(".ewd-bar") ? "quick_bar" : (a.closest("#ewdSticky") || a.closest(".sticky") ? "sticky" : (a.closest(".cta-row") ? "hero_cta" : (a.closest(".nav-right") ? "nav_button" : (a.closest("#waBook") ? "booking_form" : "inline")))));
      var device = /Mobi|Android|iPhone|iPad/i.test(navigator.userAgent) ? "mobile" : "desktop";
      track("whatsapp_click", { page: location.pathname, device: device, placement: placement, link_text: (a.textContent || "").trim().slice(0, 60) });
    }, true);
  }
  var T2 = {"en": ["Tell us your date and we will send the price and hold the date.", "The 4x4 from Cairo and back, your Bedouin guide, the camp and all meals are all included. You pay after the trip, and you choose the date.", "Your guide is from a Bedouin family in Bahariya who has crossed this desert for generations. 5.0 on TripAdvisor, 15 reviews."], "de": ["Sag uns dein Datum, wir schicken den Preis und halten den Termin frei.", "Der 4x4 von Kairo und zurück, dein Beduinen-Guide, das Camp und alle Mahlzeiten sind inklusive. Du zahlst nach der Tour, und du wählst das Datum.", "Dein Guide stammt aus einer Beduinenfamilie in Bahariya, die diese Wüste seit Generationen durchquert. 5,0 auf TripAdvisor, 15 Bewertungen."], "fr": ["Donnez-nous votre date : nous vous envoyons le prix et bloquons la date.", "Le 4x4 depuis Le Caire et retour, votre guide bédouin, le camp et tous les repas sont inclus. Vous payez après le voyage, et vous choisissez la date.", "Votre guide vient d'une famille bédouine de Bahariya qui traverse ce désert depuis des générations. 5,0 sur TripAdvisor, 15 avis."], "es": ["Dinos tu fecha y te enviamos el precio y te guardamos el día.", "El 4x4 desde El Cairo y vuelta, tu guía beduino, el campamento y todas las comidas están incluidos. Pagas después del viaje y tú eliges la fecha.", "Tu guía es de una familia beduina de Bahariya que ha cruzado este desierto durante generaciones. 5,0 en TripAdvisor, 15 opiniones."], "it": ["Dicci la data: ti mandiamo il prezzo e ti teniamo il posto.", "Il 4x4 da Il Cairo e ritorno, la tua guida beduina, il campo e tutti i pasti sono inclusi. Paghi dopo il viaggio e scegli tu la data.", "La tua guida viene da una famiglia beduina di Bahariya che attraversa questo deserto da generazioni. 5,0 su TripAdvisor, 15 recensioni."], "pt": ["Diga a sua data: enviamos o preço e reservamos o dia.", "O 4x4 do Cairo e volta, o seu guia beduíno, o acampamento e todas as refeições estão incluídos. Paga depois da viagem e é você que escolhe a data.", "O seu guia é de uma família beduína de Bahariya que atravessa este deserto há gerações. 5,0 no TripAdvisor, 15 avaliacoes."], "nl": ["Geef je datum door: wij sturen de prijs en houden de dag vrij.", "De 4x4 van Cairo en terug, je Bedoeïenen-gids, het kamp en alle maaltijden zijn inbegrepen. Je betaalt na de reis en jij kiest de datum.", "Je gids komt uit een Bedoeïenenfamilie in Bahariya die deze woestijn al generaties doorkruist. 5,0 op TripAdvisor, 15 reviews."], "pl": ["Podaj datę: wyślemy cenę i zarezerwujemy termin.", "4x4 z Kairu i z powrotem, beduiński przewodnik, obóz i wszystkie posiłki są w cenie. Płacisz po wyjeździe, a datę wybierasz ty.", "Twój przewodnik pochodzi z beduińskiej rodziny w Bahariya, która przemierza tę pustynię od pokoleń. 5,0 w TripAdvisor, 15 opinii."], "sv": ["Ge oss ditt datum: vi skickar priset och håller dagen.", "4x4 från Kairo och tillbaka, din beduinguide, lägret och alla måltider ingår. Du betalar efter resan och du väljer datumet.", "Din guide kommer från en beduinfamilj i Bahariya som har korsat den här öknen i generationer. 5,0 pa TripAdvisor, 15 omdomen."], "da": ["Giv os din dato: vi sender prisen og holder dagen.", "4x4 fra Kairo og retur, din beduin-guide, lejren og alle måltider er inkluderet. Du betaler efter turen, og du vælger datoen.", "Din guide kommer fra en beduinfamilie i Bahariya, som har krydset denne ørken i generationer. 5,0 pa TripAdvisor, 15 anmeldelser."], "cs": ["Napiš nám datum: pošleme cenu a termín podržíme.", "4x4 z Káhiry a zpět, váš beduínský průvodce, tábor a všechna jídla jsou v ceně. Platíte po výletu a datum si vybíráte vy.", "Váš průvodce pochází z beduínské rodiny v Baharíji, která tuto poušť přechází po generace. 5,0 na TripAdvisoru, 15 recenzi."], "ru": ["Напишите нам дату: мы пришлём цену и придержим день.", "Внедорожник 4x4 из Каира и обратно, ваш бедуинский гид, лагерь и все приёмы пищи включены. Вы платите после поездки, и дату выбираете вы.", "Ваш гид из бедуинской семьи в Бахарии, которая пересекает эту пустыню из поколения в поколение. 5,0 на TripAdvisor, 15 отзывов."], "ar": ["أرسل لنا تاريخك وسنرسل السعر ونحفظ لك اليوم.", "السيارة الدفع الرباعي من القاهرة والعودة، والمرشد البدوي، والمخيم وكل الوجبات مشمولة. تدفع بعد الرحلة، وأنت تختار التاريخ.", "مرشدك من عائلة بدوية في الواحات البحرية تعبر هذه الصحراء منذ أجيال. 5.0 على Tripadvisor، 15 تقييمًا."], "tr": ["Tarihini yaz, fiyatı gönderelim ve günü senin için tutalım.", "Kahire'den gidiş-dönüş 4x4, Bedevi rehberin, kamp ve tüm yemekler dahil. Ödemeyi geziden sonra yapıyorsun ve tarihi sen seçiyorsun.", "Rehberin, bu çölü nesillerdir geçen Bahariye'deki bir Bedevi ailesinden. TripAdvisor'da 5,0, 15 yorum."], "ja": ["ご希望の日付をお知らせください。料金をお送りし、その日を押さえます。", "カイロからの往復4WD、ベドウィンガイド、キャンプ、食事はすべて含まれています。お支払いはツアー後、日付はご自身で選べます。", "ガイドはバハリヤのベドウィン一家の出身で、何世代にもわたりこの砂漠を案内してきました。TripAdvisor 5.0、15件のレビュー。"], "ko": ["희망 날짜를 알려주시면 가격을 보내고 그 날짜를 잡아둡니다.", "카이로 왕복 4WD, 베두인 가이드, 캠프, 모든 식사가 포함됩니다. 결제는 여행 후에 하시고, 날짜는 직접 고르십니다.", "가이드는 바하리야 베두인 가문 출신으로, 여러 세대에 걸쳐 이 사막을 안내해 왔습니다. TripAdvisor 5.0, 리뷰 15개."], "zh": ["告诉我们您的日期，我们会发送价格并为您留位。", "开罗往返的四驱车、贝都因向导、营地和全部餐食都包含在内。行程结束后付款，日期由您选择。", "您的向导来自巴哈里亚的贝都因家族，世代穿越这片沙漠。TripAdvisor 评分 5.0，15 条评价。"]};
  var PH = {
    en: {l:"Your WhatsApp number (with country code)", v:"", e:"Add your WhatsApp number with the country code so we can reply.", r:"required"},
    de: {l:"Ihre WhatsApp-Nummer (mit Ländervorwahl)", v:"+49 ", e:"Bitte tragen Sie Ihre WhatsApp-Nummer mit Ländervorwahl ein, damit wir antworten können.", r:"Pflichtfeld"},
    fr: {l:"Votre numéro WhatsApp (avec indicatif)", v:"+33 ", e:"Merci d'indiquer votre numéro WhatsApp avec l'indicatif, pour que nous puissions répondre.", r:"obligatoire"},
    es: {l:"Su número de WhatsApp (con prefijo)", v:"+34 ", e:"Indique su número de WhatsApp con el prefijo del país para que podamos responder.", r:"obligatorio"},
    it: {l:"Il suo numero WhatsApp (con prefisso)", v:"+39 ", e:"Inserisca il suo numero WhatsApp con il prefisso internazionale, così possiamo rispondere.", r:"obbligatorio"},
    pt: {l:"O seu número de WhatsApp (com indicativo)", v:"+351 ", e:"Indique o seu número de WhatsApp com o indicativo do país, para podermos responder.", r:"obrigatório"},
    nl: {l:"Uw WhatsApp-nummer (met landcode)", v:"+31 ", e:"Vul uw WhatsApp-nummer met landcode in, zodat we kunnen antwoorden.", r:"verplicht"},
    pl: {l:"Twój numer WhatsApp (z kierunkowym)", v:"+48 ", e:"Podaj numer WhatsApp z numerem kierunkowym kraju, żebyśmy mogli odpowiedzieć.", r:"wymagane"},
    sv: {l:"Ditt WhatsApp-nummer (med landskod)", v:"+46 ", e:"Ange ditt WhatsApp-nummer med landskod så att vi kan svara.", r:"obligatoriskt"},
    da: {l:"Dit WhatsApp-nummer (med landekode)", v:"+45 ", e:"Skriv dit WhatsApp-nummer med landekode, så vi kan svare.", r:"påkrævet"},
    cs: {l:"Vaše číslo WhatsApp (s předvolbou)", v:"+420 ", e:"Uveďte své číslo WhatsApp s mezinárodní předvolbou, abychom mohli odpovědět.", r:"povinné"},
    ru: {l:"Ваш номер WhatsApp (с кодом страны)", v:"+7 ", e:"Укажите номер WhatsApp с кодом страны, чтобы мы могли ответить.", r:"обязательно"},
    ar: {l:"رقم واتساب الخاص بك (مع رمز الدولة)", v:"", e:"أضف رقم واتساب مع رمز الدولة حتى نتمكن من الرد.", r:"مطلوب"},
    tr: {l:"WhatsApp numaranız (ülke koduyla)", v:"+90 ", e:"Yanıt verebilmemiz için WhatsApp numaranızı ülke koduyla yazın.", r:"zorunlu"},
    ja: {l:"WhatsAppの電話番号（国番号つき）", v:"+81 ", e:"返信できるよう、国番号つきのWhatsApp番号をご記入ください。", r:"必須"},
    ko: {l:"WhatsApp 전화번호 (국가번호 포함)", v:"+82 ", e:"답변드릴 수 있도록 국가번호를 포함한 WhatsApp 번호를 적어 주세요.", r:"필수"},
    zh: {l:"您的 WhatsApp 号码（含国家代码）", v:"+86 ", e:"请填写含国家代码的 WhatsApp 号码，以便我们回复。"}
  };
  function availability() {
    if (document.getElementById("ewdAvail")) return;
    var t2 = T2[L] || T2.en;
    var ph = PH[L] || PH.en;
    /* A market page can name its own country code, so a Mexican reader is not shown the
       Spanish default +34 and a Brazilian one the Portuguese default +351. Pages that set
       nothing behave exactly as before. */
    var phOv = document.body.getAttribute("data-wa-prefix");
    if (phOv) ph = {l: ph.l, v: phOv + " ", e: ph.e, r: ph.r};
    var anchor = document.querySelector('[data-offer="price"]');
    if (!anchor || !anchor.parentNode) return;
    var box = document.createElement("div");
    box.id = "ewdAvail";
    box.style.cssText = "display:flex;flex-wrap:wrap;gap:10px;align-items:end;margin:14px 0 18px;padding:14px;background:#fffdf9;border:1px solid rgba(43,28,16,.18);border-radius:14px;max-width:560px";
    var FS = "display:block;width:100%;margin-top:6px;padding:11px 12px;border:1px solid rgba(43,28,16,.25);border-radius:10px;font:inherit;background:#fff";
var MORE={en:'Add your date and name (optional)',de:'Datum und Namen erg\u00e4nzen (optional)',fr:'Ajouter votre date et votre nom (facultatif)',es:'A\u00f1adir fecha y nombre (opcional)',it:'Aggiungi data e nome (facoltativo)',pt:'Adicionar data e nome (opcional)',nl:'Datum en naam toevoegen (optioneel)',pl:'Dodaj dat\u0119 i imi\u0119 (opcjonalnie)',sv:'L\u00e4gg till datum och namn (valfritt)',da:'Tilf\u00f8j dato og navn (valgfrit)',cs:'P\u0159idat datum a jm\u00e9no (nepovinn\u00e9)',ru:'\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u0434\u0430\u0442\u0443 \u0438 \u0438\u043c\u044f (\u043d\u0435\u043e\u0431\u044f\u0437\u0430\u0442\u0435\u043b\u044c\u043d\u043e)',ar:'\u0623\u0636\u0641 \u0627\u0644\u062a\u0627\u0631\u064a\u062e \u0648\u0627\u0644\u0627\u0633\u0645 (\u0627\u062e\u062a\u064a\u0627\u0631\u064a)',tr:'Tarih ve isim ekle (iste\u011fe ba\u011fl\u0131)',ja:'\u65e5\u4ed8\u3068\u304a\u540d\u524d\u3092\u8ffd\u52a0\uff08\u4efb\u610f\uff09',ko:'\ub0a0\uc9dc\uc640 \uc774\ub984 \ucd94\uac00 (\uc120\ud0dd)',zh:'\u6dfb\u52a0\u65e5\u671f\u548c\u59d3\u540d\uff08\u53ef\u9009\uff09'};
    var more = MORE[L] || MORE.en;
    box.innerHTML =
      '<label style="flex:0 1 120px;font-weight:700;font-size:.9rem">' + t.ppl + '<select id="ewdPpl" style="' + FS + '"><option>1</option><option selected>2</option><option>3</option><option>4</option><option>5</option><option>6</option><option>7</option><option>8</option><option>9</option><option>10</option></select></label>' +
      '<a id="ewdGo" class="btn" rel="noopener" style="flex:1 1 170px;justify-content:center">' + t.go + '</a>' +
      '<details id="ewdMore" style="flex:1 1 100%;margin:2px 0 0"><summary style="cursor:pointer;font-weight:600;font-size:.9rem;color:#5a5044">' + more + '</summary>' +
      '<div style="display:flex;flex-wrap:wrap;gap:10px;align-items:end;margin-top:10px">' +
      '<label id="ewdDateWrap" style="flex:1 1 140px;font-weight:700;font-size:.9rem">' + t.ws + '<span class="ewd-dwrap"><input id="ewdDate" type="date" style="' + FS + '"><em class="ewd-dph">' + t.dp + '</em></span></label>' +
      '<label style="flex:1 1 100%;font-size:.9rem;color:#5a5044;display:flex;gap:8px;align-items:center;font-weight:600"><input id="ewdUnsure" type="checkbox" style="width:18px;height:18px;accent-color:#1faa55"> ' + t.unsure + '</label>' +
      '<label style="flex:1 1 100%;font-weight:600;font-size:.85rem;color:#5a5044">' + t.name + ' (' + (t.opt||'optional') + ')<input id="ewdName" type="text" autocomplete="name" placeholder="' + t.ph + '" style="' + FS + '"></label>' +
      '</div></details>' +
      '<label style="flex:1 1 100%;font-weight:600;font-size:.85rem;color:#5a5044">' + ph.l + ' <span style="font-weight:400;color:#6f6459">(' + (t.opt||'optional') + ')</span><input id="ewdPhone" type="tel" inputmode="tel" autocomplete="tel" required value="' + ph.v + '" placeholder="+20 1XX XXX XXXX" style="' + FS + '"><em id="ewdPhoneErr" style="display:none;font-style:normal;font-weight:600;color:#b3261e;font-size:.85rem;margin-top:6px">' + ph.e + '</em></label>' +
      '<div style="flex:1 1 100%;font-size:.9rem;color:#5a5044;line-height:1.55">' +
        '<span id="ewdPriceLine" style="font-weight:700;color:#2b1c10"></span>' +
      '</div>' +
      '<div style="flex:1 1 100%;font-size:.9rem;color:#5a5044;line-height:1.55">' +
        t2[2] +
      '</div>';
    if(!document.getElementById("ewd-dcss")){var st=document.createElement("style");st.id="ewd-dcss";st.textContent="#ewdAvail{color:#2b1c10}#ewdAvail details summary::after{left:auto!important;right:auto!important;inset-inline-start:auto!important;inset-inline-end:16px!important;top:50%!important;transform:translateY(-50%)!important}#ewdAvail #ewdGo{background:#e9943a!important;color:#2a1604!important;box-shadow:none!important;border:0!important;border-radius:12px!important;padding:14px 18px!important;font-weight:700!important;font-size:1rem!important;text-decoration:none!important;display:flex!important;align-items:center!important;justify-content:center!important}#ewdAvail #ewdGo:hover{background:#f0a44f!important;transform:none!important}#ewdAvail .ewd-dwrap{position:relative;display:block}#ewdAvail input[type=date]{padding-right:36px!important}#ewdAvail .ewd-dph{position:absolute;left:12px;top:50%;transform:translateY(-50%);pointer-events:none;font-style:normal;font-weight:400;color:#6f6459;font-size:.95rem}#ewdAvail .ewd-dwrap.filled .ewd-dph{display:none}#ewdAvail .ewd-dwrap:not(.filled):not(:focus-within) input::-webkit-datetime-edit{color:transparent}";document.head.appendChild(st);}
    var h1 = document.querySelector("h1");
    var host = (h1 && h1.parentNode) ? h1 : anchor;
    var rp = document.querySelector(".rev-proof");
    if (rp && host && rp.parentNode === host.parentNode) host = rp;
    /* 20261215f: the box used to land straight after the proof line, which split the answer from
       the bullets it introduces. It now has a slot the page can own, and failing that it sits
       after the list that follows the proof, before the trip link and the CTA. */
    var slot = document.querySelector('[data-ewd-widget]');
    if (slot && slot.parentNode) {
      slot.parentNode.insertBefore(box, slot);
      box.style.margin = "12px 0 16px";
      if (window.innerWidth < 700) box.style.padding = "12px";
    } else {
      if (host === rp) {
        var nx = rp.nextElementSibling;
        while (nx && /^(UL|OL)$/.test(nx.tagName)) { host = nx; nx = nx.nextElementSibling; }
      }
    }
    if (!slot && host && host.parentNode) {
      /* answer-first pages: keep the question, the answer and the verdict table together above the form */
      var after = host.nextSibling;
      var nx1 = host.nextElementSibling;
      if (nx1 && nx1.classList && nx1.classList.contains("lede")) {
        var nx2 = nx1.nextElementSibling;
        if (nx2 && nx2.tagName === "TABLE") after = nx2.nextSibling;
      }
      host.parentNode.insertBefore(box, after);
      box.style.margin = "12px 0 16px";
      if (window.innerWidth < 700) box.style.padding = "12px";
    }
    var go = box.querySelector("#ewdGo");
    if (go) go.classList.add("hero-cta"); /* the pinned bar waits while this button is on screen (16 Dec) */
    var pl = box.querySelector("#ewdPriceLine");
    if (pl) pl.textContent = t2[0];
    var unsure = box.querySelector("#ewdUnsure"), dateWrap = box.querySelector("#ewdDateWrap");
    function refresh() {
      var d = box.querySelector("#ewdDate").value;
      var p = box.querySelector("#ewdPpl").value;
      var n = box.querySelector("#ewdName").value.trim();
      var flex = unsure.checked;
      dateWrap.style.opacity = flex ? ".45" : "1";
      box.querySelector("#ewdDate").disabled = flex;
      var dd = d;
      if (/^\d{4}-\d{2}-\d{2}$/.test(d)) { try { dd = new Date(d + "T12:00:00").toLocaleDateString(L, { day: "numeric", month: "long", year: "numeric" }); } catch (e) {} }
      var phv=(box.querySelector("#ewdPhone")&&box.querySelector("#ewdPhone").value||"").replace(/[^\d+]/g,"");var bits=[];if(n)bits.push(t.name+": "+n);if(/^\+\d{7,15}$/.test(phv))bits.push("WhatsApp: "+phv);if(flex)bits.push(t.date+": "+t.flex);else if(dd)bits.push(t.date+": "+dd);bits.push(t.ppl+": "+p);var msg = baseMsg().replace(/[.\u3002\s]+$/, "");
      go.href = link(msg + (bits.length ? SEP + bits.join(SEP) : "") + SEP + ((dd||flex) ? t.avail : ""));
    }
    var _usedOnce=false;
    box.addEventListener("focusin", function (ev) { if(_usedOnce) return; _usedOnce=true; var tg=ev.target||{}; track("availability_box_used", { page: location.pathname, field: "focus", on: (tg.id||tg.name||tg.tagName||"") }); });
    box.addEventListener("click", function (ev) { if(_usedOnce) return; _usedOnce=true; var tg=ev.target||{}; track("availability_box_used", { page: location.pathname, field: "click", on: (tg.id||tg.tagName||"") }); });
    unsure.addEventListener("change", function () { refresh(); track("availability_box_used", { page: location.pathname, field: "unsure", unsure: this.checked }); });
    var _dw=box.querySelector(".ewd-dwrap"), _di=box.querySelector("#ewdDate");
    function _syncD(){ if(_dw) _dw.classList.toggle("filled",!!_di.value); }
    _di.addEventListener("input",_syncD); _di.addEventListener("change",_syncD); _syncD();
    if(_dw)_dw.addEventListener("click",function(){try{_di.showPicker();}catch(e){}});
    box.querySelector("#ewdName").addEventListener("input", refresh);
    box.querySelector("#ewdDate").addEventListener("change", function () { refresh(); track("availability_box_used", { page: location.pathname, field: "date", has_date: !!this.value }); });
    box.querySelector("#ewdPpl").addEventListener("change", function () { refresh(); track("availability_box_used", { page: location.pathname, field: "people", people: this.value }); });
    var _goBusy = false;
    box.querySelector("#ewdGo").addEventListener("click", function (ev) {
      var phEl = box.querySelector("#ewdPhone"), phErr = box.querySelector("#ewdPhoneErr");
      var pv = (phEl && phEl.value || "").replace(/[^\d+]/g, "");
      /* Never block the button on the phone number: the guest goes to WhatsApp with whatever
         they filled in, and their own WhatsApp carries the number. Phone stays an optional helper. */
      if (pv && !/^\+\d{7,15}$/.test(pv)) { track("availability_phone_odd", { page: location.pathname }); }
      if (phErr) phErr.style.display = "none";
      try { var _p = location.pathname; var _d = !box.querySelector("#ewdDate").value, _n = !box.querySelector("#ewdPpl").value;
        if (window.goatcounter && window.goatcounter.count) {
          window.goatcounter.count({ path: "whatsapp-click", title: _p, event: true });
          window.goatcounter.count({ path: "wa-click-" + _p, title: _p, event: true });
          window.goatcounter.count({ path: "box-tap", title: _p, event: true });
          window.goatcounter.count({ path: "box-tap-" + (_d ? "nodate" : "date") + "-" + (_n ? "nopeople" : "people"), title: _p, event: true });
        }
      } catch (e) {}
      track("whatsapp_click", { page: location.pathname, source: "box",
        date_empty: !box.querySelector("#ewdDate").value,
        people_empty: !box.querySelector("#ewdPpl").value });
      if (phErr) phErr.style.display = "none";
      var payload = {type:"availability box",placement:"availability_box",date:box.querySelector("#ewdDate").value,people:box.querySelector("#ewdPpl").value,name:box.querySelector("#ewdName").value,phone:pv,page:location.pathname,lang:L};
      if (window.ewdLogRequest && !_goBusy && go && go.href && /^https?:/.test(go.href)) {
        ev.preventDefault();
        _goBusy = true;
        var url = go.href;
        var gone = false;
        var leave = function () { if (gone) return; gone = true; window.location.href = url; };
        window.ewdLogRequest(payload, leave);
        setTimeout(leave, 1800);
      } else if (window.ewdLogRequest) {
        window.ewdLogRequest(payload);
      }
      track("availability_submit", {
        page: location.pathname,
        placement: "availability_box",
        has_date: !!box.querySelector("#ewdDate").value,
        has_name: !!box.querySelector("#ewdName").value.trim(),
        unsure: !!box.querySelector("#ewdUnsure").checked,
        people: box.querySelector("#ewdPpl").value
      });
    });
    refresh();
    track("availability_box_seen", { page: location.pathname });
  }

  /* one obvious WhatsApp step per page: the box button where a box exists,
     otherwise the hero CTA. Everything else stays, demoted to a text link. */
  function initPrimaryWa() {
    var boxBtn = document.getElementById("ewdGo");
    function notStrip(a) { return !(a.closest && (a.closest(".ewd-top") || a.closest(".nav") || a.closest("nav"))); }
    var candidates = [];
    var all0 = document.querySelectorAll("a[href*='wa.me']");
    for (var k = 0; k < all0.length; k++) { if (notStrip(all0[k])) candidates.push(all0[k]); }
    var primary = boxBtn ||
      (function () {
        var pick = document.querySelector(".ewd-bar a[href*='wa.me']") ||
                   document.querySelector(".cta-row a[href*='wa.me']");
        if (pick) return pick;
        for (var j = 0; j < candidates.length; j++) {
          if (candidates[j].classList.contains("btn") || candidates[j].classList.contains("pwa")) return candidates[j];
        }
        return candidates[0] || null;
      })();
    if (!primary) return;
    primary.setAttribute("data-wa-primary", "");
    var all = document.querySelectorAll("a[href*='wa.me'], #ewdGo");
    for (var i = 0; i < all.length; i++) {
      var a = all[i];
      if (a === primary) continue;
      if (a.closest && (a.closest(".sticky") || a.closest("#ewdSticky"))) continue;
      /* the guides hub top CTA is a real button, not a secondary text link */
      if (a.closest && a.closest(".guides-top-cta")) continue;
      /* the booking page's own button: demoting it left white text on cream */
      if (a.classList && a.classList.contains("bbtn")) continue;
      /* the header Book pill stays a pill on every page */
      if (a.closest && (a.closest(".nav") || a.closest("nav"))) continue;
      a.classList.remove("btn", "btn-sm", "btn-primary", "pwa");
      a.classList.add("wa-secondary");
    }
    if (!document.getElementById("ewd-wa-css")) {
      var st = document.createElement("style");
      st.id = "ewd-wa-css";
      st.textContent = ".wa-secondary{background:none!important;border:0!important;box-shadow:none!important;color:inherit!important;padding:5px 8px!important;margin:0!important;display:inline-block!important;min-height:24px!important;box-sizing:border-box!important;vertical-align:middle!important;font-weight:600!important;font-size:.95em!important;line-height:1.35!important;text-decoration:underline!important;text-underline-offset:3px;transform:none!important;height:auto!important}.wa-secondary:hover{background:none!important;opacity:.85;transform:none!important}.cta-band .wa-secondary,.on-dark .wa-secondary{font-size:1.18rem!important;font-weight:800!important}.wa-secondary svg{width:15px!important;height:15px!important;vertical-align:-3px!important;margin:0 4px 0 0!important}p.wa-inline .wa-secondary,.ewd-ask .wa-secondary,.cta-band .wa-secondary{display:inline-flex!important;align-items:center!important;justify-content:center!important;min-height:44px!important;padding:11px 16px!important;margin:0!important}";
      document.head.appendChild(st);
    }
  }
  /* every page gets one visible green WhatsApp button in the body, in the page's own language.
     If the page already paints one, nothing happens. Otherwise the most prominent body link is
     promoted in place: same words, same href, only the pill changes. */
  function ensureGreenWa() {
    function green(c) {
      var m = /rgba?\((\d+), (\d+), (\d+)/.exec(c || "");
      if (!m) return false;
      var r = +m[1], g = +m[2], b = +m[3];
      return g >= 100 && r <= 90 && b <= 140 && g - r >= 40;
    }
    function filled(c) { return c && !/rgba\(0, 0, 0, 0\)/.test(c) && !/transparent/.test(c); }
    function hidden(a) {
      if (!a.getClientRects().length) return true;
      if (a.closest && (a.closest(".sticky") || a.closest("#ewdSticky") || a.closest(".nav") || a.closest("nav") || a.closest(".ewd-top") || a.closest(".wa-chic"))) return true;
      return false;
    }
    var all = document.querySelectorAll("a[href*='wa.me']"), i, a, cs;
    for (i = 0; i < all.length; i++) {
      a = all[i];
      if (hidden(a)) continue;
      if (green(getComputedStyle(a).backgroundColor)) return;
    }
    var pick = null, wapick = null, fallback = null, txt, isWa;
    for (i = 0; i < all.length; i++) {
      a = all[i];
      if (hidden(a)) continue;
      cs = getComputedStyle(a);
      txt = (a.textContent || "") + " " + (a.getAttribute("aria-label") || "");
      isWa = /whatsapp|whats|\u0648\u0627\u062a\u0633/i.test(txt);
      if (!filled(cs.backgroundColor)) {
        if (isWa && !wapick) wapick = a;
        if (!pick) pick = a;
      }
      if (!fallback) fallback = a;
    }
    a = wapick || pick || fallback;
    if (!a) return;
    a.classList.add("wa-green-cta");
    var S = a.style, IMP = "important";
    S.setProperty("display", "inline-flex", IMP);
    S.setProperty("align-items", "center", IMP);
    S.setProperty("justify-content", "center", IMP);
    S.setProperty("min-height", "52px", IMP);
    S.setProperty("padding", "14px 22px", IMP);
    S.setProperty("border", "0", IMP);
    S.setProperty("border-radius", "999px", IMP);
    S.setProperty("background", "#25d366", IMP);
    S.setProperty("color", "#fff", IMP);
    S.setProperty("font-weight", "700", IMP);
    S.setProperty("font-size", ".98rem", IMP);
    S.setProperty("line-height", "1.2", IMP);
    S.setProperty("text-decoration", "none", IMP);
    S.setProperty("box-shadow", "none", IMP);
    S.setProperty("max-width", "100%", IMP);
    S.setProperty("box-sizing", "border-box", IMP);
    S.setProperty("text-align", "center", IMP);
    var pa = a.parentElement ? getComputedStyle(a.parentElement).textAlign : "";
    if (pa === "center") {
      S.setProperty("display", "flex", IMP);
      S.setProperty("width", "max-content", IMP);
      S.setProperty("margin", "10px auto 0", IMP);
    }
    if (!document.getElementById("ewd-wa-green")) {
      var st = document.createElement("style");
      st.id = "ewd-wa-green";
      st.textContent = "a.wa-green-cta,a.wa-green-cta.wa-secondary{display:inline-flex!important;align-items:center!important;justify-content:center!important;min-height:52px!important;padding:14px 22px!important;margin:6px 0!important;border:0!important;border-radius:999px!important;background:#25d366!important;color:#fff!important;font-weight:700!important;font-size:.98rem!important;line-height:1.2!important;text-decoration:none!important;box-shadow:none!important;max-width:100%!important;box-sizing:border-box!important;text-align:center!important}a.wa-green-cta:hover{opacity:.92}";
      document.head.appendChild(st);
    }
    a.setAttribute("data-wa-green", "");
  }
  function init() { try { initWaTracking(); initSticky(); availability(); initPrimaryWa(); ensureGreenWa(); } catch (e) {} }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();

/* keep the floating CTA from covering anything tappable: lift it clear, hide only as a last resort */
(function(){var s=document.querySelector('.sticky .btn');if(!s)return;
var st=s.closest? s.closest('.sticky') : s.parentNode; if(!st) return;
var t=null,busy=false,hard=false;
var SEL='a,button,input,select,textarea,label,summary,[role=button],[contenteditable=true]';
var HARD=/^(INPUT|SELECT|TEXTAREA|LABEL|SUMMARY)$/;
function goUnder(){var g=document.getElementById('ewdGo');if(!g)return false;var r=s.getBoundingClientRect();if(!r.width)return false;var q=g.getBoundingClientRect();if(q.width<2)return false;return Math.min(q.right,r.right)-Math.max(q.left,r.left)>2&&Math.min(q.bottom,r.bottom)-Math.max(q.top,r.top)>2;}
function overlaps(){var r=s.getBoundingClientRect();if(!r.width)return 0;hard=false;
var lift=0,n=document.querySelectorAll(SEL);
for(var i=0;i<n.length;i++){var e=n[i];if(s.contains(e)||(e.closest&&e.closest('.sticky'))||e.id==='ewdGo')continue;var b=e.getBoundingClientRect();if(b.width<2||b.height<2)continue;if(Math.min(b.right,r.right)-Math.max(b.left,r.left)>2&&Math.min(b.bottom,r.bottom)-Math.max(b.top,r.top)>2){if(HARD.test(e.tagName))hard=true;var need=Math.round(r.bottom-b.top)+14;if(need>lift)lift=need;}}
return lift;}
function chk(){
  if(busy)return;busy=true;
  st.style.transform='';s.classList.remove('sticky-cover');
  var base=0,lift=overlaps(),k=0;
  /* a form field or a summary is not something to climb over: hide instead of lifting */
  if(!hard){while(lift>0&&k<3&&base+lift<=170){base=base+lift;st.style.transform='translateY(-'+base+'px)';lift=overlaps();k++;}}
  if(lift>0||hard||goUnder()){st.style.transform='';s.classList.add('sticky-cover');}
  busy=false;
}
window.addEventListener('scroll',function(){if(t)clearTimeout(t);t=setTimeout(chk,70);},{passive:true});
window.addEventListener('resize',function(){setTimeout(chk,150);});
window.addEventListener('load',function(){setTimeout(chk,300);});
if(window.ResizeObserver){try{new ResizeObserver(function(){setTimeout(chk,120);}).observe(document.body);}catch(e){}}
[400,1200,2600].forEach(function(d){setTimeout(chk,d);});
/* content keeps settling after the first paint (lazy photos, opened accordions): re-check for a while so the bar never ends up parked over something tappable */
var iv=0,ticks=0;try{iv=setInterval(function(){ticks++;chk();if(ticks>40)clearInterval(iv);},1200);}catch(e){}
document.addEventListener('toggle',function(){setTimeout(chk,120);},true);})();

/* EWD real-visit counter loader: the counter itself is served from the worker so it can change without a site commit. */
(function(){function go(){if(document.getElementById('ewd-vc')||document.querySelector('script[src^="https://ewd-visits.touroperator256.workers.dev/c.js"]'))return;var s=document.createElement('script');s.id='ewd-vc';s.defer=true;s.src='https://ewd-visits.touroperator256.workers.dev/c.js';document.head.appendChild(s);}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go,{once:true});else go();})();
(function(){if(document.getElementById('ewd-wa-bar-lib'))return;var s=document.createElement('script');s.id='ewd-wa-bar-lib';s.defer=true;s.src='/js/wa-bar.js?v=20261218a';document.head.appendChild(s);})();

/* hero button gate: while the hero's own button is on screen the sticky bar stays out of the way,
   so the same call to action is never offered twice at once (Kareem, 16 Dec) */
(function(){try{
  /* no early return on a missing .sticky: the bar is injected after this script runs */
  var cta=document.querySelector('header.hero a.hero-cta,header.subhero a.hero-cta,div.hero a.hero-cta,header.hero a.bkbtn,header.subhero a.bkbtn,div.hero a.bkbtn,header.hero a.btn-wa,header.subhero a.btn-wa,div.hero a.btn-wa');
  if(!cta) return;
  var root=document.documentElement;
  function set(on){ if(on) root.classList.add('hero-cta-onscreen'); else root.classList.remove('hero-cta-onscreen'); }
  set(true);
  if('IntersectionObserver' in window){
    new IntersectionObserver(function(es){ for(var i=0;i<es.length;i++) set(es[i].isIntersecting); },{rootMargin:'0px 0px -10% 0px'}).observe(cta);
  } else { set(false); }
}catch(e){}})();
