/* Free-date picker. Reads /data/availability.json (dates Kareem has blocked), shows the next
   three months, and puts the chosen date into the page's WhatsApp link. Never says a date is
   confirmed: it says free to request, and the team confirms on WhatsApp. */
(function () {
  var host = document.querySelector('[data-cal]');
  if (!host) return;
  /* The date the guest picked, in the page's own language. %s is the formatted date. */
  var WA = {
  "en": "Hi, I would like the 2-day White Desert trip from Cairo on %s.",
  "ar": "مرحبًا، أريد رحلة يومين وليلة واحدة من القاهرة في %s.",
  "cs": "Dobrý den, mám zájem o dvoudenní zájezd do Bílé pouště z Káhiry dne %s.",
  "da": "Hej, jeg vil gerne booke den todages tur til Den Hvide Ørken fra Cairo den %s.",
  "de": "Hallo, ich möchte die 2-tägige Weiße-Wüste-Tour ab Kairo am %s buchen.",
  "es": "Hola, quiero el viaje de dos días al Desierto Blanco desde El Cairo el %s.",
  "fr": "Bonjour, je voudrais la sortie de deux jours dans le Désert Blanc au départ du Caire le %s.",
  "it": "Ciao, vorrei il viaggio di due giorni nel Deserto Bianco da Il Cairo il %s.",
  "ja": "こんにちは。%sにカイロ発の2日間ホワイトデザートツアーを希望します。",
  "ko": "안녕하세요, %s에 카이로 출발 2일 화이트 데저트 투어를 예약하고 싶습니다.",
  "nl": "Hallo, ik wil graag de tweedaagse Witte Woestijn-tour vanuit Caïro op %s.",
  "pl": "Dzień dobry, chcę wycieczkę na dwa dni na Białą Pustynię z Kairu w dniu %s.",
  "pt": "Olá, quero o passeio de dois dias ao Deserto Branco a partir do Cairo em %s.",
  "ru": "Здравствуйте, хочу двухдневную поездку в Белую пустыню из Каира %s.",
  "sv": "Hej, jag vill boka tvådagarsresan till Vita öknen från Kairo den %s.",
  "tr": "Merhaba, Kahire'den 2 günlük Beyaz Çöl turunu %s tarihinde istiyorum.",
  "zh": "你好，我想预订%s从开罗出发的两天白沙漠行程。",
  "no": "Hei, jeg vil gjerne bestille turen til Den hvite ørkenen fra Kairo den %s."
};
    var L = (document.documentElement.lang || 'en').slice(0, 2);
  var sep = (L === 'ja' || L === 'zh' || L === 'ko') ? '' : ' ';
  var T = {
    en:{pick:'Pick your date',hint:'Pick any date: we check it with the guide and the 4x4 and reply on WhatsApp.',free:'free to request',taken:'closed',choose:'Choose a date first',send:'Send this date on WhatsApp',prev:'Previous month',next:'Next month',err:'Could not load the calendar. Message us your date on WhatsApp instead.'},
    no:{pick:'Velg datoen din',hint:'Velg en dato: vi sjekker den med guiden og 4x4-en og svarer deg pa WhatsApp.',free:'ledig, kan foresporres',taken:'stengt',choose:'Velg en dato forst',send:'Send denne datoen pa WhatsApp',prev:'Forrige maned',next:'Neste maned',err:'Kunne ikke laste kalenderen. Send oss datoen din pa WhatsApp i stedet.'},
    ar:{pick:'اختر تاريخك',hint:'اختر أي تاريخ: نراجعه مع المرشد والسيارة ونرد عليك على واتساب.',free:'متاح للطلب',taken:'مغلق',choose:'اختر تاريخًا أولًا',send:'أرسل هذا التاريخ على واتساب',prev:'الشهر السابق',next:'الشهر التالي',err:'تعذّر تحميل التقويم. أرسل لنا تاريخك على واتساب.'},
    cs:{pick:'Vyberte datum',hint:'Vyberte jakékoli datum: ověříme je u průvodce a u 4x4 a ozveme se na WhatsAppu.',free:'volné k poptávce',taken:'zavřeno',choose:'Nejprve vyberte datum',send:'Poslat tento termín na WhatsApp',prev:'Předchozí měsíc',next:'Další měsíc',err:'Kalendář se nepodařilo načíst. Napište nám termín na WhatsApp.'},
    da:{pick:'Vælg din dato',hint:'Vælg en vilkårlig dato: vi tjekker den med guiden og 4x4\'eren og svarer på WhatsApp.',free:'ledig til forespørgsel',taken:'lukket',choose:'Vælg en dato først',send:'Send denne dato på WhatsApp',prev:'Forrige måned',next:'Næste måned',err:'Kalenderen kunne ikke indlæses. Skriv din dato på WhatsApp.'},
    de:{pick:'Datum wählen',hint:'Wähle ein beliebiges Datum: wir prüfen es mit dem Guide und dem 4x4 und antworten auf WhatsApp.',free:'frei auf Anfrage',taken:'geschlossen',choose:'Bitte zuerst ein Datum wählen',send:'Dieses Datum per WhatsApp senden',prev:'Voriger Monat',next:'Nächster Monat',err:'Der Kalender konnte nicht geladen werden. Schreiben Sie uns Ihr Datum auf WhatsApp.'},
    es:{pick:'Elige tu fecha',hint:'Elige cualquier fecha: la comprobamos con el guía y el 4x4 y te respondemos por WhatsApp.',free:'libre para consultar',taken:'cerrado',choose:'Elige una fecha primero',send:'Enviar esta fecha por WhatsApp',prev:'Mes anterior',next:'Mes siguiente',err:'No se pudo cargar el calendario. Envíanos tu fecha por WhatsApp.'},
    fr:{pick:'Choisissez votre date',hint:'Choisissez n\'importe quelle date : nous la vérifions avec le guide et le 4x4 et répondons sur WhatsApp.',free:'libre à demander',taken:'fermé',choose:'Choisissez d’abord une date',send:'Envoyer cette date sur WhatsApp',prev:'Mois précédent',next:'Mois suivant',err:'Le calendrier n’a pas pu se charger. Envoyez-nous votre date sur WhatsApp.'},
    it:{pick:'Scegli la data',hint:'Scegli una data qualsiasi: la controlliamo con la guida e il 4x4 e rispondiamo su WhatsApp.',free:'libero su richiesta',taken:'chiuso',choose:'Scegli prima una data',send:'Invia questa data su WhatsApp',prev:'Mese precedente',next:'Mese successivo',err:'Impossibile caricare il calendario. Scrivici la data su WhatsApp.'},
    ja:{pick:'日程を選ぶ',hint:'どの日付でも選べます。ガイドと4x4の空きを確認し、WhatsAppでお返事します。',free:'空き（要確認）',taken:'受付終了',choose:'先に日付を選んでください',send:'この日程をWhatsAppで送る',prev:'前の月',next:'次の月',err:'カレンダーを読み込めませんでした。WhatsAppで日程をお送りください。'},
    ko:{pick:'날짜 선택',hint:'어느 날짜든 고를 수 있습니다. 가이드와 4x4 일정을 확인한 뒤 WhatsApp으로 회신드립니다.',free:'가능(확인 필요)',taken:'마감',choose:'먼저 날짜를 선택하세요',send:'이 날짜를 WhatsApp으로 보내기',prev:'이전 달',next:'다음 달',err:'달력을 불러오지 못했습니다. WhatsApp으로 날짜를 보내주세요.'},
    nl:{pick:'Kies je datum',hint:'Kies elke datum: we checken die bij de gids en de 4x4 en antwoorden op WhatsApp.',free:'vrij om aan te vragen',taken:'gesloten',choose:'Kies eerst een datum',send:'Deze datum via WhatsApp sturen',prev:'Vorige maand',next:'Volgende maand',err:'De kalender kon niet laden. Stuur je datum via WhatsApp.'},
    pl:{pick:'Wybierz datę',hint:'Wybierz dowolną datę: sprawdzimy ją u przewodnika i przy 4x4 i odpowiemy na WhatsAppie.',free:'wolne do zapytania',taken:'zamknięte',choose:'Najpierw wybierz datę',send:'Wyślij tę datę na WhatsApp',prev:'Poprzedni miesiąc',next:'Następny miesiąc',err:'Nie udało się wczytać kalendarza. Napisz nam datę na WhatsAppie.'},
    pt:{pick:'Escolha a sua data',hint:'Escolhe qualquer data: confirmamos com o guia e o 4x4 e respondemos no WhatsApp.',free:'livre para pedir',taken:'fechado',choose:'Escolha primeiro uma data',send:'Enviar esta data no WhatsApp',prev:'Mês anterior',next:'Mês seguinte',err:'Não foi possível carregar o calendário. Envie-nos a data no WhatsApp.'},
    ru:{pick:'Выберите дату',hint:'Выберите любую дату: мы сверим её с гидом и с 4x4 и ответим в WhatsApp.',free:'свободно, по запросу',taken:'закрыто',choose:'Сначала выберите дату',send:'Отправить эту дату в WhatsApp',prev:'Предыдущий месяц',next:'Следующий месяц',err:'Не удалось загрузить календарь. Напишите нам дату в WhatsApp.'},
    sv:{pick:'Välj datum',hint:'Välj vilket datum som helst: vi kollar det med guiden och 4x4:an och svarar på WhatsApp.',free:'ledigt att fråga om',taken:'stängt',choose:'Välj ett datum först',send:'Skicka detta datum på WhatsApp',prev:'Föregående månad',next:'Nästa månad',err:'Kalendern kunde inte laddas. Skicka ditt datum på WhatsApp.'},
    tr:{pick:'Tarih seçin',hint:'Herhangi bir tarihi seçin: rehber ve 4x4 ile kontrol edip WhatsApp\'tan yanıt veriyoruz.',free:'talep için boş',taken:'kapalı',choose:'Önce bir tarih seçin',send:'Bu tarihi WhatsApp\'ta gönder',prev:'Önceki ay',next:'Sonraki ay',err:'Takvim yüklenemedi. Tarihinizi WhatsApp\'tan yazın.'},
    zh:{pick:'选择日期',hint:'任意选择日期：我们会和向导、四驱车核对，然后在 WhatsApp 上回复您。',free:'可申请',taken:'已关闭',choose:'请先选择日期',send:'在 WhatsApp 上发送这个日期',prev:'上个月',next:'下个月',err:'日历加载失败。请在 WhatsApp 上告诉我们日期。'}
  };
  var t = T[L] || T.en;
  host.innerHTML = '<div class="cal-head"><button type="button" class="cal-nav" data-cal-prev aria-label="' + t.prev + '">&#8249;</button><strong data-cal-month></strong><button type="button" class="cal-nav" data-cal-next aria-label="' + t.next + '">&#8250;</button></div>' +
    '<div class="cal-dow" data-cal-dow></div><div class="cal-grid" data-cal-grid></div>' +
    '<p class="cal-status" data-cal-status aria-live="polite">' + t.choose + '</p>' +
    '<a class="cal-send" data-cal-send href="#" rel="noopener">' + t.send + '</a>' +
    '<p class="cal-hint">' + t.hint + '</p>';
  var grid = host.querySelector('[data-cal-grid]'), monthEl = host.querySelector('[data-cal-month]'),
      dowEl = host.querySelector('[data-cal-dow]'), statusEl = host.querySelector('[data-cal-status]'),
      sendEl = host.querySelector('[data-cal-send]');
  var blocked = {}, today = new Date(); today.setHours(0, 0, 0, 0);
  var view = new Date(today.getFullYear(), today.getMonth(), 1);
  var selected = null;
  var base = null;
  [].slice.call(document.querySelectorAll('a[href*="wa.me/201278220004"]')).forEach(function (a) { if (!base) base = a.getAttribute('href'); });
  function iso(d) { return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
  function label(d) {
    try { return d.toLocaleDateString(L, { weekday: 'long', day: 'numeric', month: 'long' }); }
    catch (e) { return iso(d); }
  }
  function render() {
    var y = view.getFullYear(), m = view.getMonth();
    try { monthEl.textContent = view.toLocaleDateString(L, { month: 'long', year: 'numeric' }); }
    catch (e) { monthEl.textContent = (m + 1) + '/' + y; }
    dowEl.innerHTML = '';
    var ref = new Date(2024, 0, 1); /* a Monday */
    var firstDow = (new Date(y, m, 1).getDay() + 6) % 7;
    for (var i = 0; i < 7; i++) {
      var d = new Date(ref); d.setDate(ref.getDate() + i);
      var s = document.createElement('span');
      try { s.textContent = d.toLocaleDateString(L, { weekday: 'narrow' }); } catch (e) { s.textContent = 'MTWTFSS'[i]; }
      dowEl.appendChild(s);
    }
    grid.innerHTML = '';
    for (var k = 0; k < firstDow; k++) grid.appendChild(document.createElement('span'));
    var days = new Date(y, m + 1, 0).getDate();
    for (var day = 1; day <= days; day++) {
      (function (day) {
        var date = new Date(y, m, day), key = iso(date);
        var b = document.createElement('button');
        b.type = 'button'; b.className = 'cal-day'; b.textContent = day;
        b.setAttribute('data-date', key);
        if (date < today) { b.disabled = true; b.className += ' cal-past'; }
        else if (blocked[key]) { b.disabled = true; b.className += ' cal-taken'; b.setAttribute('aria-label', day + sep + t.taken); }
        else { b.className += ' cal-free'; b.setAttribute('aria-label', day + sep + t.free); }
        if (selected && key === iso(selected)) b.className += ' cal-sel';
        b.addEventListener('click', function () {
          selected = date;
          [].slice.call(grid.querySelectorAll('.cal-day')).forEach(function (x) { x.classList.remove('cal-sel'); });
          b.classList.add('cal-sel');
          statusEl.textContent = label(date) + ' - ' + t.free;
          var msg = (host.getAttribute('data-cal-wa') || WA[L] || WA.en).replace('%s', label(date));
          sendEl.href = 'https://wa.me/201278220004?text=' + encodeURIComponent(msg);
        });
        grid.appendChild(b);
      })(day);
    }
  }
  host.querySelector('[data-cal-prev]').addEventListener('click', function () {
    var d = new Date(view); d.setMonth(d.getMonth() - 1);
    if (d >= new Date(today.getFullYear(), today.getMonth(), 1)) { view = d; render(); }
  });
  host.querySelector('[data-cal-next]').addEventListener('click', function () {
    var d = new Date(view); d.setMonth(d.getMonth() + 1); view = d; render();
  });
  render();
  /* let the booking module hand over the dates Kareem has closed in the live store, so they stay
     marked in every month the guest pages to, not only the one on screen when the page loaded */
  window.ewdCalBlock = function (list) {
    if (!Array.isArray(list)) return;
    var n = 0;
    list.forEach(function (v) {
      if (typeof v !== 'string') return;
      v = v.trim();
      if (/^[0-9]{4}-[0-9]{2}-[0-9]{2}$/.test(v) && !blocked[v]) { blocked[v] = 1; n++; }
    });
    if (n) render();
  };
  fetch('/data/availability.json', { cache: 'no-store' }).then(function (r) { return r.json(); }).then(function (j) {
    var list = (j && j.blocked) || [];
    if (!Array.isArray(list)) list = [];
    list.forEach(function (d) {
      if (typeof d !== 'string') return;
      var v = d.trim();
      if (/^[0-9]{4}-[0-9]{2}-[0-9]{2}$/.test(v)) blocked[v] = 1;
    });
    render();
  }).catch(function () { statusEl.textContent = t.err; });
})();
