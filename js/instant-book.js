/* Instant date booking, beside the existing WhatsApp route.
   The WhatsApp link stays untouched: this adds a second, optional door.
   Live for guests. The endpoint is fixed here on purpose: a link must not be able to
   point a guest's booking somewhere else. */
(function () {
  var API = 'https://ewd-visits.touroperator256.workers.dev';
  var host = document.querySelector('[data-cal]');
  if (!host) return;
  var L = (document.documentElement.lang || 'en').slice(0, 2);
  var T = {
    en: {cta:'Hold this date', name:'Your name', phone:'WhatsApp number', group:'People',
         send:'Hold my date', busy:'Holding your date...', ok:'Your date is held. Reference ',
         next:'We will message you on WhatsApp to confirm the details. Nothing to pay now: you pay after the trip.',
         taken:'That date has just been taken. Please choose another one.', bad:'We could not hold the date. Message us on WhatsApp instead.',
         pick:'Choose a date first.', fill:'Please add your name and WhatsApp number.'},
    de: {cta:'Dieses Datum reservieren', name:'Ihr Name', phone:'WhatsApp-Nummer', group:'Personen',
         send:'Datum reservieren', busy:'Termin wird reserviert...', ok:'Ihr Termin ist reserviert. Referenz ',
         next:'Wir melden uns per WhatsApp, um die Details zu bestätigen. Jetzt nichts zahlen: Zahlung nach der Reise.',
         taken:'Dieser Termin wurde gerade vergeben. Bitte wählen Sie einen anderen.', bad:'Wir konnten den Termin nicht reservieren. Schreiben Sie uns auf WhatsApp.',
         pick:'Bitte zuerst ein Datum wählen.', fill:'Bitte Name und WhatsApp-Nummer ergänzen.'},
    ar: {cta:'احجز هذا التاريخ', name:'اسمك', phone:'رقم واتساب', group:'عدد الأشخاص',
         send:'احجز تاريخي', busy:'جارٍ حجز تاريخك...', ok:'تم حجز تاريخك. رقم الحجز ',
         next:'سنراسلك على واتساب لتأكيد التفاصيل. لا تدفع شيئًا الآن: الدفع بعد الرحلة.',
         taken:'تم حجز هذا التاريخ للتو. اختر تاريخًا آخر.', bad:'تعذّر حجز التاريخ. راسلنا على واتساب.',
         pick:'اختر تاريخًا أولًا.', fill:'أضف اسمك ورقم واتساب.'},
    cs: {cta:'Rezervovat toto datum', name:'Jméno', phone:'Číslo WhatsApp', group:'Počet osob',
         send:'Rezervovat datum', busy:'Rezervujeme vaše datum...', ok:'Datum je rezervované. Reference ',
         next:'Ozveme se na WhatsAppu a potvrdíme podrobnosti. Nic neplatíte teď: platba po cestě.',
         taken:'Toto datum právě někdo zabral. Vyberte prosím jiné.', bad:'Datum se nepodařilo rezervovat. Napište nám na WhatsApp.',
         pick:'Nejprve vyberte datum.', fill:'Doplňte jméno a číslo WhatsApp.'},
    da: {cta:'Reserver denne dato', name:'Dit navn', phone:'WhatsApp-nummer', group:'Antal personer',
         send:'Reserver dato', busy:'Reserverer din dato...', ok:'Din dato er holdt. Reference ',
         next:'Vi skriver til dig på WhatsApp for at bekræfte detaljerne. Intet at betale nu: du betaler efter turen.',
         taken:'Denne dato er lige blevet taget. Vælg en anden.', bad:'Vi kunne ikke holde datoen. Skriv til os på WhatsApp.',
         pick:'Vælg først en dato.', fill:'Tilføj dit navn og WhatsApp-nummer.'},
    es: {cta:'Reservar esta fecha', name:'Tu nombre', phone:'Número de WhatsApp', group:'Personas',
         send:'Reservar la fecha', busy:'Reservando tu fecha...', ok:'Tu fecha está reservada. Referencia ',
         next:'Te escribimos por WhatsApp para confirmar los detalles. No pagas nada ahora: pagas después del viaje.',
         taken:'Esa fecha acaba de ocuparse. Elige otra.', bad:'No pudimos reservar la fecha. Escríbenos por WhatsApp.',
         pick:'Elige una fecha primero.', fill:'Añade tu nombre y tu número de WhatsApp.'},
    fr: {cta:'Réserver cette date', name:'Votre nom', phone:'Numéro WhatsApp', group:'Personnes',
         send:'Réserver la date', busy:'Réservation de votre date...', ok:'Votre date est réservée. Référence ',
         next:'Nous vous écrivons sur WhatsApp pour confirmer les détails. Rien à payer maintenant : vous payez après le voyage.',
         taken:'Cette date vient d\'être prise. Choisissez-en une autre.', bad:'Nous n\'avons pas pu réserver la date. Écrivez-nous sur WhatsApp.',
         pick:'Choisissez d\'abord une date.', fill:'Ajoutez votre nom et votre numéro WhatsApp.'},
    it: {cta:'Prenota questa data', name:'Il tuo nome', phone:'Numero WhatsApp', group:'Persone',
         send:'Prenota la data', busy:'Prenotazione della data...', ok:'La tua data è prenotata. Riferimento ',
         next:'Ti scriviamo su WhatsApp per confermare i dettagli. Niente da pagare ora: paghi dopo il viaggio.',
         taken:'Questa data è appena stata presa. Scegline un\'altra.', bad:'Non siamo riusciti a prenotare la data. Scrivici su WhatsApp.',
         pick:'Scegli prima una data.', fill:'Aggiungi nome e numero WhatsApp.'},
    ja: {cta:'この日付を押さえる', name:'お名前', phone:'WhatsApp番号', group:'人数',
         send:'日付を押さえる', busy:'日付を押さえています...', ok:'日付を押さえました。参照番号 ',
         next:'WhatsAppで詳細をご連絡します。今はお支払い不要です。お支払いは旅行後です。',
         taken:'この日付はたった今埋まりました。別の日をお選びください。', bad:'日付を押さえられませんでした。WhatsAppでご連絡ください。',
         pick:'先に日付を選んでください。', fill:'お名前とWhatsApp番号をご入力ください。'},
    ko: {cta:'이 날짜 잡아 두기', name:'이름', phone:'WhatsApp 번호', group:'인원',
         send:'날짜 잡아 두기', busy:'날짜를 잡는 중...', ok:'날짜를 잡아 두었습니다. 참조 번호 ',
         next:'WhatsApp으로 세부 내용을 확인해 드립니다. 지금은 결제가 없습니다. 결제는 여행 후에 합니다.',
         taken:'방금 이 날짜가 마감되었습니다. 다른 날짜를 골라 주세요.', bad:'날짜를 잡지 못했습니다. WhatsApp으로 연락해 주세요.',
         pick:'먼저 날짜를 선택하세요.', fill:'이름과 WhatsApp 번호를 입력해 주세요.'},
    nl: {cta:'Deze datum reserveren', name:'Je naam', phone:'WhatsApp-nummer', group:'Personen',
         send:'Datum reserveren', busy:'Je datum wordt gereserveerd...', ok:'Je datum is gereserveerd. Referentie ',
         next:'We sturen je op WhatsApp om de details te bevestigen. Nu niets betalen: je betaalt na de reis.',
         taken:'Die datum is net bezet. Kies een andere.', bad:'We konden de datum niet reserveren. Stuur ons een bericht op WhatsApp.',
         pick:'Kies eerst een datum.', fill:'Vul je naam en WhatsApp-nummer in.'},
    pl: {cta:'Zarezerwuj tę datę', name:'Imię', phone:'Numer WhatsApp', group:'Liczba osób',
         send:'Zarezerwuj datę', busy:'Rezerwujemy datę...', ok:'Twoja data jest zarezerwowana. Numer ',
         next:'Napiszemy na WhatsAppie, żeby potwierdzić szczegóły. Teraz nic nie płacisz: płatność po wyjeździe.',
         taken:'Ta data właśnie została zajęta. Wybierz inną.', bad:'Nie udało się zarezerwować daty. Napisz do nas na WhatsAppie.',
         pick:'Najpierw wybierz datę.', fill:'Podaj imię i numer WhatsApp.'},
    pt: {cta:'Reservar esta data', name:'O teu nome', phone:'Número de WhatsApp', group:'Pessoas',
         send:'Reservar a data', busy:'A reservar a data...', ok:'A tua data está reservada. Referência ',
         next:'Escrevemos-te no WhatsApp para confirmar os detalhes. Nada a pagar agora: pagas depois da viagem.',
         taken:'Esta data acabou de ser ocupada. Escolhe outra.', bad:'Não conseguimos reservar a data. Fala connosco no WhatsApp.',
         pick:'Escolhe primeiro uma data.', fill:'Indica o teu nome e o número de WhatsApp.'},
    ru: {cta:'Забронировать эту дату', name:'Ваше имя', phone:'Номер WhatsApp', group:'Человек',
         send:'Забронировать дату', busy:'Бронируем дату...', ok:'Дата забронирована. Номер ',
         next:'Мы напишем в WhatsApp, чтобы подтвердить детали. Сейчас платить не нужно: оплата после поездки.',
         taken:'Эту дату только что заняли. Выберите другую.', bad:'Не удалось забронировать дату. Напишите нам в WhatsApp.',
         pick:'Сначала выберите дату.', fill:'Укажите имя и номер WhatsApp.'},
    sv: {cta:'Reservera detta datum', name:'Ditt namn', phone:'WhatsApp-nummer', group:'Antal personer',
         send:'Reservera datumet', busy:'Reserverar ditt datum...', ok:'Ditt datum är reserverat. Referens ',
         next:'Vi hör av oss på WhatsApp för att bekräfta detaljerna. Inget att betala nu: du betalar efter resan.',
         taken:'Det datumet blev precis upptaget. Välj ett annat.', bad:'Vi kunde inte reservera datumet. Skriv till oss på WhatsApp.',
         pick:'Välj ett datum först.', fill:'Fyll i namn och WhatsApp-nummer.'},
    tr: {cta:'Bu tarihi tut', name:'Adınız', phone:'WhatsApp numarası', group:'Kişi sayısı',
         send:'Tarihi tut', busy:'Tarihiniz tutuluyor...', ok:'Tarihiniz tutuldu. Referans ',
         next:'Ayrıntıları onaylamak için WhatsApp\'tan yazacağız. Şimdi ödeme yok: ödemeyi geziden sonra yaparsınız.',
         taken:'Bu tarih az önce alındı. Lütfen başka bir tarih seçin.', bad:'Tarih tutulamadı. WhatsApp\'tan bize yazın.',
         pick:'Önce bir tarih seçin.', fill:'Adınızı ve WhatsApp numaranızı ekleyin.'},
    zh: {cta:'锁定这个日期', name:'您的姓名', phone:'WhatsApp 号码', group:'人数',
         send:'锁定日期', busy:'正在锁定您的日期...', ok:'日期已为您锁定。编号 ',
         next:'我们会在 WhatsApp 上确认细节。现在无需付款：行程结束后付款。',
         taken:'这个日期刚被订走，请另选一天。', bad:'未能锁定日期，请在 WhatsApp 上联系我们。',
         pick:'请先选择日期。', fill:'请填写姓名和 WhatsApp 号码。'}
  };
  var t = T[L] || T.en;

  /* grey out dates already held, in every month the guest pages to: hand the list to the
     calendar so its own render applies it, and mark whatever is on screen right now */
  fetch(API + '/booked?from=' + new Date().toISOString().slice(0,10) + '&to=' + new Date(Date.now()+400*864e5).toISOString().slice(0,10), {cache:'no-store'})
    .then(function (r) { return r.json(); })
    .then(function (j) {
      var list = j.dates || [];
      if (window.ewdCalBlock) { window.ewdCalBlock(list); return; }
      list.forEach(function (d) {
        var b = host.querySelector('.cal-day[data-date="' + d + '"]');
        if (b) { b.disabled = true; b.classList.remove('cal-free'); b.className += ' cal-taken'; }
      });
    }).catch(function () {});

  var statusEl = host.querySelector('[data-cal-status]');
  var chosen = null;
  host.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('.cal-day');
    if (b && !b.disabled) chosen = b.getAttribute('data-date');
  });

  var wrap = document.createElement('div');
  wrap.className = 'ewd-book';
  wrap.style.cssText = 'margin-top:12px;padding:12px;border:1px solid rgba(43,28,16,.18);border-radius:10px;background:rgba(255,255,255,.6)';
  wrap.innerHTML =
    '<button type="button" class="btn btn-wa ewd-book-open" style="width:100%;background:#1faa55;border-color:#1faa55;color:#fff">' + t.cta + '</button>' +
    '<div class="ewd-book-form" hidden style="margin-top:10px">' +
      '<label style="display:block;font-size:.85rem;font-weight:600;margin-bottom:6px">' + t.name +
      '<input type="text" class="ewd-b-name" autocomplete="name" style="width:100%;padding:9px;margin-top:4px;border:1px solid rgba(43,28,16,.25);border-radius:8px"></label>' +
      '<label style="display:block;font-size:.85rem;font-weight:600;margin-bottom:6px">' + t.phone +
      '<input type="tel" class="ewd-b-phone" autocomplete="tel" style="width:100%;padding:9px;margin-top:4px;border:1px solid rgba(43,28,16,.25);border-radius:8px"></label>' +
      '<label style="display:block;font-size:.85rem;font-weight:600;margin-bottom:6px">' + t.group +
      '<select class="ewd-b-group" style="width:100%;padding:9px;margin-top:4px;border:1px solid rgba(43,28,16,.25);border-radius:8px">' +
      '<option>1</option><option selected>2</option><option>3</option><option>4</option><option>5</option><option>6</option><option>7</option><option>8</option><option>9</option><option>10</option></select></label>' +
      '<button type="button" class="btn btn-wa ewd-b-go" style="width:100%;margin-top:6px;background:#1faa55;border-color:#1faa55;color:#fff">' + t.send + '</button>' +
      '<p class="ewd-b-msg" role="status" style="margin:10px 0 0;font-size:.9rem"></p>' +
    '</div>';
  host.appendChild(wrap);

  var form = wrap.querySelector('.ewd-book-form'), msg = wrap.querySelector('.ewd-b-msg');
  wrap.querySelector('.ewd-book-open').addEventListener('click', function () {
    if (!chosen) { msg.textContent = t.pick; form.hidden = false; return; }
    form.hidden = false;
  });
  wrap.querySelector('.ewd-b-go').addEventListener('click', function () {
    if (!chosen) { msg.textContent = t.pick; return; }
    var name = wrap.querySelector('.ewd-b-name').value.trim();
    var phone = wrap.querySelector('.ewd-b-phone').value.trim();
    var group = parseInt(wrap.querySelector('.ewd-b-group').value, 10) || 1;
    if (!name || !phone) { msg.textContent = t.fill; return; }
    msg.textContent = t.busy;
    fetch(API + '/book', {method:'POST', headers:{'Content-Type':'application/json'},
      body: JSON.stringify({date: chosen, name: name, phone: phone, group: group, locale: L})})
      .then(function (r) {
        if (r.status === 200) return r.json().then(function (j) {
          msg.innerHTML = '<b>' + t.ok + j.ref + '</b><br>' + t.next;
          form.querySelector('.ewd-b-go').disabled = true;
        });
        if (r.status === 409) { msg.textContent = t.taken; chosen = null; }
        else msg.textContent = t.bad;
      })
      .catch(function () { msg.textContent = t.bad; });
  });
})();
