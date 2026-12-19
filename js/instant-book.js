/* Instant date booking, beside the existing WhatsApp route.
   The WhatsApp link stays untouched: this adds a second, optional door.
   Live for guests. The endpoint is fixed here on purpose: a link must not be able to
   point a guest's booking somewhere else. */
(function () {
  var API = 'https://ewd-visits.touroperator256.workers.dev';
  /* the business WhatsApp line, defined once: every link in this widget is built from it */
  var WA = '201278220004';
  var host = document.querySelector('[data-cal]');
  if (!host) return;
  /* 2026-12-19: no date field on the site should offer a day that has already gone. A guest who
     picks one used to get "we could not hold the date"; now the picker will not let them. */
  try {
    var t0 = new Date();
    var iso = t0.getFullYear() + '-' + String(t0.getMonth() + 1).padStart(2, '0') + '-' + String(t0.getDate()).padStart(2, '0');
    [].slice.call(document.querySelectorAll('input[type="date"]')).forEach(function (el) {
      if (!el.getAttribute('min')) el.setAttribute('min', iso);
    });
  } catch (e) {}
  /* true when the closed-date lookup could not be trusted: a date must then be confirmed on
     WhatsApp, never presented as open (main, 2026-12-17 00:07) */
  var availUnknown = false;
  var L = (document.documentElement.lang || 'en').slice(0, 2);
  var T = {
    en: {cta:'Hold this date', name:'Your name', phone:'WhatsApp number', group:'People',
         send:'Hold my date', busy:'Holding your date...', ok:'Your date is held. Reference ',
         next:'We will message you on WhatsApp to confirm the details. Nothing to pay now: you pay after the trip.', bad:'We could not hold the date. Message us on WhatsApp instead.', tmp:'Something went wrong on our side, not with your date. Try again in a minute, or message us on WhatsApp.', past:'That date has passed. Pick a date from today onwards.',
         pick:'Choose a date first.', fill:'Please add your name and WhatsApp number.', na:'That date is not available.', ask:'Ask us about this date on WhatsApp', done:'Your date is requested', ref:'Reference', dt:'Date', wa2:'Message us about this date', reach:'A person from our team will message you on WhatsApp on the number you gave us ({p}), usually within a few minutes. Have your pickup address in Cairo ready.'},
    de: {cta:'Dieses Datum vormerken', name:'Ihr Name', phone:'WhatsApp-Nummer', group:'Personen',
         send:'Datum vormerken', busy:'Termin wird vorgemerkt...', ok:'Ihr Termin ist vorgemerkt. Referenz ',
         next:'Wir melden uns per WhatsApp, um die Details zu bestätigen. Jetzt nichts zahlen: Zahlung nach der Reise.', bad:'Wir konnten den Termin nicht reservieren. Schreiben Sie uns auf WhatsApp.', tmp:'Auf unserer Seite ist etwas schiefgelaufen, nicht mit Ihrem Termin. Versuchen Sie es in einer Minute noch einmal oder schreiben Sie uns auf WhatsApp.', past:'Dieses Datum liegt in der Vergangenheit. Bitte wählen Sie ein Datum ab heute.',
         pick:'Bitte zuerst ein Datum wählen.', fill:'Bitte Name und WhatsApp-Nummer ergänzen.', na:'Dieser Termin ist nicht verfügbar.', ask:'Fragen Sie uns zu diesem Termin auf WhatsApp', done:'Ihr Termin ist angefragt', ref:'Referenz', dt:'Datum', wa2:'Schreiben Sie uns zu diesem Termin', reach:'Jemand aus unserem Team schreibt Ihnen auf WhatsApp auf die Nummer, die Sie angegeben haben ({p}), meist innerhalb weniger Minuten. Halten Sie Ihre Abholadresse in Kairo bereit.'},
    ar: {cta:'احفظ هذا التاريخ', name:'اسمك', phone:'رقم واتساب', group:'عدد الأشخاص',
         send:'احفظ تاريخي', busy:'جارٍ حفظ تاريخك...', ok:'تم حفظ تاريخك مؤقتًا. رقم الحجز ',
         next:'سنراسلك على واتساب لتأكيد التفاصيل. لا تدفع شيئًا الآن: الدفع بعد الرحلة.', bad:'تعذّر حجز التاريخ. راسلنا على واتساب.', tmp:'حصلت مشكلة عندنا احنا، مش في التاريخ. جرّب تاني بعد دقيقة، أو راسلنا على واتساب.', past:'التاريخ ده عدّى. اختر تاريخ من النهارده وطالع.',
         pick:'اختر تاريخًا أولًا.', fill:'أضف اسمك ورقم واتساب.', na:'التاريخ ده مش متاح.', ask:'اسألنا عن التاريخ ده على واتساب', done:'تم تسجيل طلبك', ref:'رقم الحجز', dt:'التاريخ', wa2:'كلّمنا على واتساب عن التاريخ ده', reach:'حد من الفريق هيراسلك على واتساب على الرقم اللي كتبته ({p})، عادة في خلال كام دقيقة. جهّز عنوان الاستلام في القاهرة.'},
    cs: {cta:'Podržet toto datum', name:'Jméno', phone:'Číslo WhatsApp', group:'Počet osob',
         send:'Podržet datum', busy:'Datum se podržuje...', ok:'Datum je podrženo. Reference ',
         next:'Ozveme se na WhatsAppu a potvrdíme podrobnosti. Nic neplatíte teď: platba po cestě.', bad:'Datum se nepodařilo rezervovat. Napište nám na WhatsApp.', tmp:'Něco se pokazilo na naší straně, ne s vaším datem. Zkuste to za minutu znovu nebo nám napište na WhatsApp.', past:'Toto datum už uplynulo. Vyberte datum ode dneška.',
         pick:'Nejprve vyberte datum.', fill:'Doplňte jméno a číslo WhatsApp.', na:'Toto datum není dostupné.', ask:'Zeptejte se nás na tento termín na WhatsAppu', done:'Váš termín je poptán', ref:'Reference', dt:'Datum', wa2:'Napište nám k tomuto termínu', reach:'Někdo z našeho týmu vám napíše na WhatsApp na číslo, které jste zadali ({p}), obvykle do několika minut. Připravte si adresu vyzvednutí v Káhiře.'},
    da: {cta:'Reserver denne dato', name:'Dit navn', phone:'WhatsApp-nummer', group:'Antal personer',
         send:'Reserver dato', busy:'Reserverer din dato...', ok:'Din dato er holdt. Reference ',
         next:'Vi skriver til dig på WhatsApp for at bekræfte detaljerne. Intet at betale nu: du betaler efter turen.', bad:'Vi kunne ikke holde datoen. Skriv til os på WhatsApp.', tmp:'Noget gik galt hos os, ikke med din dato. Prøv igen om et minut, eller skriv til os på WhatsApp.', past:'Den dato er passeret. Vælg en dato fra i dag.',
         pick:'Vælg først en dato.', fill:'Tilføj dit navn og WhatsApp-nummer.', na:'Denne dato er ikke ledig.', ask:'Spørg os om denne dato på WhatsApp', done:'Din dato er anmodet om', ref:'Reference', dt:'Dato', wa2:'Skriv til os om denne dato', reach:'En fra vores team skriver til dig på WhatsApp på det nummer, du har angivet ({p}), normalt inden for få minutter. Hav din afhentningsadresse i Cairo klar.'},
    es: {cta:'Retener esta fecha', name:'Tu nombre', phone:'Número de WhatsApp', group:'Personas',
         send:'Retener la fecha', busy:'Reteniendo tu fecha...', ok:'Tu fecha está retenida. Referencia ',
         next:'Te escribimos por WhatsApp para confirmar los detalles. No pagas nada ahora: pagas después del viaje.', bad:'No pudimos reservar la fecha. Escríbenos por WhatsApp.', tmp:'Algo ha fallado de nuestro lado, no con tu fecha. Inténtalo otra vez en un minuto o escríbenos por WhatsApp.', past:'Esa fecha ya pasó. Elige una fecha a partir de hoy.',
         pick:'Elige una fecha primero.', fill:'Añade tu nombre y tu número de WhatsApp.', na:'Esa fecha no está disponible.', ask:'Pregúntanos por esta fecha en WhatsApp', done:'Tu fecha está solicitada', ref:'Referencia', dt:'Fecha', wa2:'Escríbenos sobre esta fecha', reach:'Alguien de nuestro equipo te escribirá por WhatsApp al número que nos diste ({p}), normalmente en pocos minutos. Ten lista tu dirección de recogida en El Cairo.'},
    fr: {cta:'Pré-réserver cette date', name:'Votre nom', phone:'Numéro WhatsApp', group:'Personnes',
         send:'Pré-réserver la date', busy:'Pré-réservation de votre date...', ok:'Votre date est pré-réservée. Référence ',
         next:'Nous vous écrivons sur WhatsApp pour confirmer les détails. Rien à payer maintenant : vous payez après le voyage.', bad:'Nous n\'avons pas pu réserver la date. Écrivez-nous sur WhatsApp.', tmp:'Un problème est survenu de notre côté, pas avec votre date. Réessayez dans une minute ou écrivez-nous sur WhatsApp.', past:'Cette date est passée. Choisissez une date à partir d\'aujourd\'hui.',
         pick:'Choisissez d\'abord une date.', fill:'Ajoutez votre nom et votre numéro WhatsApp.', na:'Cette date n\'est pas disponible.', ask:'Demandez-nous cette date sur WhatsApp', done:'Votre date est demandée', ref:'Référence', dt:'Date', wa2:'Écrivez-nous pour cette date', reach:'Une personne de notre équipe vous écrira sur WhatsApp au numéro que vous nous avez donné ({p}), généralement en quelques minutes. Ayez votre adresse de prise en charge au Caire prête.'},
    it: {cta:'Tieni da parte questa data', name:'Il tuo nome', phone:'Numero WhatsApp', group:'Persone',
         send:'Tieni da parte la data', busy:'Teniamo da parte la data...', ok:'La tua data è tenuta da parte. Riferimento ',
         next:'Ti scriviamo su WhatsApp per confermare i dettagli. Niente da pagare ora: paghi dopo il viaggio.', bad:'Non siamo riusciti a prenotare la data. Scrivici su WhatsApp.', tmp:'Qualcosa non ha funzionato dalla nostra parte, non con la tua data. Riprova tra un minuto o scrivici su WhatsApp.', past:'Questa data è passata. Scegli una data da oggi in poi.',
         pick:'Scegli prima una data.', fill:'Aggiungi nome e numero WhatsApp.', na:'Questa data non è disponibile.', ask:'Chiedici di questa data su WhatsApp', done:'La tua data è richiesta', ref:'Riferimento', dt:'Data', wa2:'Scrivici per questa data', reach:'Una persona del nostro team ti scriverà su WhatsApp al numero che ci hai dato ({p}), di solito in pochi minuti. Tieni pronto l\'indirizzo di prelievo al Cairo.'},
    ja: {cta:'この日付を押さえる', name:'お名前', phone:'WhatsApp番号', group:'人数',
         send:'日付を押さえる', busy:'日付を押さえています...', ok:'日付を押さえました。参照番号 ',
         next:'WhatsAppで詳細をご連絡します。今はお支払い不要です。お支払いは旅行後です。', bad:'日付を押さえられませんでした。WhatsAppでご連絡ください。', tmp:'日付ではなく、こちら側で問題が起きました。1分ほどしてからもう一度お試しいただくか、WhatsAppでご連絡ください。', past:'その日付は過ぎています。今日以降の日付を選んでください。',
         pick:'先に日付を選んでください。', fill:'お名前とWhatsApp番号をご入力ください。', na:'この日付はご利用いただけません。', ask:'この日程についてWhatsAppでお問い合わせ', done:'日程を承りました', ref:'参照番号', dt:'日付', wa2:'この日程についてWhatsAppで連絡', reach:'担当者から、ご記入いただいた番号（{p}）のWhatsAppへ数分以内にご連絡します。カイロの送迎先住所をご用意ください。'},
    ko: {cta:'이 날짜 잡아 두기', name:'이름', phone:'WhatsApp 번호', group:'인원',
         send:'날짜 잡아 두기', busy:'날짜를 잡는 중...', ok:'날짜를 잡아 두었습니다. 참조 번호 ',
         next:'WhatsApp으로 세부 내용을 확인해 드립니다. 지금은 결제가 없습니다. 결제는 여행 후에 합니다.', bad:'날짜를 잡지 못했습니다. WhatsApp으로 연락해 주세요.', tmp:'날짜가 아니라 저희 쪽에서 문제가 생겼습니다. 1분 후에 다시 시도하시거나 WhatsApp으로 연락해 주세요.', past:'지난 날짜입니다. 오늘 이후 날짜를 선택해 주세요.',
         pick:'먼저 날짜를 선택하세요.', fill:'이름과 WhatsApp 번호를 입력해 주세요.', na:'이 날짜는 예약할 수 없습니다.', ask:'이 날짜에 대해 WhatsApp으로 문의하기', done:'날짜 요청이 접수되었습니다', ref:'참조 번호', dt:'날짜', wa2:'이 날짜로 WhatsApp 문의', reach:'담당자가 입력하신 번호({p})의 WhatsApp으로 보통 몇 분 안에 연락드립니다. 카이로 픽업 주소를 준비해 주세요.'},
    nl: {cta:'Deze datum vasthouden', name:'Je naam', phone:'WhatsApp-nummer', group:'Personen',
         send:'Datum vasthouden', busy:'Je datum wordt vastgehouden...', ok:'Je datum is vastgehouden. Referentie ',
         next:'We sturen je op WhatsApp om de details te bevestigen. Nu niets betalen: je betaalt na de reis.', bad:'We konden de datum niet reserveren. Stuur ons een bericht op WhatsApp.', tmp:'Er ging iets mis aan onze kant, niet met je datum. Probeer het over een minuut opnieuw of stuur ons een bericht op WhatsApp.', past:'Die datum is verstreken. Kies een datum vanaf vandaag.',
         pick:'Kies eerst een datum.', fill:'Vul je naam en WhatsApp-nummer in.', na:'Die datum is niet beschikbaar.', ask:'Vraag ons naar deze datum op WhatsApp', done:'Je datum is aangevraagd', ref:'Referentie', dt:'Datum', wa2:'Stuur ons een bericht over deze datum', reach:'Iemand van ons team stuurt je op WhatsApp op het nummer dat je hebt opgegeven ({p}), meestal binnen een paar minuten. Houd je ophaaladres in Caïro bij de hand.'},
    pl: {cta:'Wstępnie zarezerwuj datę', name:'Imię', phone:'Numer WhatsApp', group:'Liczba osób',
         send:'Zarezerwuj wstępnie datę', busy:'Rezerwujemy wstępnie datę...', ok:'Twoja data jest wstępnie zarezerwowana. Numer ',
         next:'Napiszemy na WhatsAppie, żeby potwierdzić szczegóły. Teraz nic nie płacisz: płatność po wyjeździe.', bad:'Nie udało się zarezerwować daty. Napisz do nas na WhatsAppie.', tmp:'Coś poszło nie tak po naszej stronie, nie z Twoją datą. Spróbuj ponownie za minutę lub napisz do nas na WhatsAppie.', past:'Ta data już minęła. Wybierz datę od dziś.',
         pick:'Najpierw wybierz datę.', fill:'Podaj imię i numer WhatsApp.', na:'Ta data jest niedostępna.', ask:'Zapytaj nas o tę datę na WhatsAppie', done:'Twoja data jest zgłoszona', ref:'Numer', dt:'Data', wa2:'Napisz do nas o tej dacie', reach:'Ktoś z naszego zespołu napisze do Ciebie na WhatsApp na numer, który podałeś ({p}), zwykle w ciągu kilku minut. Przygotuj adres odbioru w Kairze.'},
    pt: {cta:'Guardar esta data', name:'O teu nome', phone:'Número de WhatsApp', group:'Pessoas',
         send:'Guardar a data', busy:'A guardar a data...', ok:'A tua data está guardada. Referência ',
         next:'Escrevemos-te no WhatsApp para confirmar os detalhes. Nada a pagar agora: pagas depois da viagem.', bad:'Não conseguimos reservar a data. Fala connosco no WhatsApp.', tmp:'Algo falhou do nosso lado, não com a sua data. Tente outra vez dentro de um minuto ou escreva-nos no WhatsApp.', past:'Essa data já passou. Escolha uma data a partir de hoje.',
         pick:'Escolhe primeiro uma data.', fill:'Indica o teu nome e o número de WhatsApp.', na:'Essa data não está disponível.', ask:'Pergunta-nos sobre esta data no WhatsApp', done:'A tua data está pedida', ref:'Referência', dt:'Data', wa2:'Fala connosco sobre esta data', reach:'Alguém da nossa equipa vai escrever-te no WhatsApp para o número que nos deste ({p}), normalmente em poucos minutos. Tem o endereço de recolha no Cairo pronto.'},
    ru: {cta:'Придержать дату', name:'Ваше имя', phone:'Номер WhatsApp', group:'Человек',
         send:'Придержать дату', busy:'Придерживаем дату...', ok:'Дата предварительно забронирована. Номер ',
         next:'Мы напишем в WhatsApp, чтобы подтвердить детали. Сейчас платить не нужно: оплата после поездки.', bad:'Не удалось забронировать дату. Напишите нам в WhatsApp.', tmp:'Что-то пошло не так на нашей стороне, а не с вашей датой. Попробуйте ещё раз через минуту или напишите нам в WhatsApp.', past:'Эта дата уже прошла. Выберите дату начиная с сегодняшнего дня.',
         pick:'Сначала выберите дату.', fill:'Укажите имя и номер WhatsApp.', na:'Эта дата недоступна.', ask:'Спросите нас об этой дате в WhatsApp', done:'Ваша дата запрошена', ref:'Номер', dt:'Дата', wa2:'Напишите нам об этой дате', reach:'Наш сотрудник напишет вам в WhatsApp на номер, который вы указали ({p}), обычно в течение нескольких минут. Подготовьте адрес встречи в Каире.'},
    sv: {cta:'Håll datumet åt dig', name:'Ditt namn', phone:'WhatsApp-nummer', group:'Antal personer',
         send:'Håll datumet', busy:'Håller datumet åt dig...', ok:'Ditt datum är hållet åt dig. Referens ',
         next:'Vi hör av oss på WhatsApp för att bekräfta detaljerna. Inget att betala nu: du betalar efter resan.', bad:'Vi kunde inte reservera datumet. Skriv till oss på WhatsApp.', tmp:'Något gick fel hos oss, inte med ditt datum. Försök igen om en minut eller skriv till oss på WhatsApp.', past:'Det datumet har passerat. Välj ett datum från och med idag.',
         pick:'Välj ett datum först.', fill:'Fyll i namn och WhatsApp-nummer.', na:'Det datumet är inte tillgängligt.', ask:'Fråga oss om detta datum på WhatsApp', done:'Ditt datum är efterfrågat', ref:'Referens', dt:'Datum', wa2:'Skriv till oss om detta datum', reach:'Någon i vårt team skriver till dig på WhatsApp på numret du angav ({p}), oftast inom några minuter. Ha din upphämtningsadress i Kairo redo.'},
    tr: {cta:'Bu tarihi tut', name:'Adınız', phone:'WhatsApp numarası', group:'Kişi sayısı',
         send:'Tarihi tut', busy:'Tarihiniz tutuluyor...', ok:'Tarihiniz tutuldu. Referans ',
         next:'Ayrıntıları onaylamak için WhatsApp\'tan yazacağız. Şimdi ödeme yok: ödemeyi geziden sonra yaparsınız.', bad:'Tarih tutulamadı. WhatsApp\'tan bize yazın.', tmp:'Sorun sizin tarihinizde değil, bizim tarafımızda. Bir dakika sonra tekrar deneyin ya da WhatsApp\'tan yazın.', past:'Bu tarih geçmiş. Bugünden itibaren bir tarih seçin.',
         pick:'Önce bir tarih seçin.', fill:'Adınızı ve WhatsApp numaranızı ekleyin.', na:'Bu tarih müsait değil.', ask:'Bu tarihi WhatsApp\'tan sorun', done:'Tarihiniz talep edildi', ref:'Referans', dt:'Tarih', wa2:'Bu tarih için bize yazın', reach:'Ekibimizden biri size verdiğiniz numaradan ({p}) WhatsApp\'tan yazacak, genellikle birkaç dakika içinde. Kahire\'deki alım adresinizi hazır tutun.'},
    zh: {cta:'锁定这个日期', name:'您的姓名', phone:'WhatsApp 号码', group:'人数',
         send:'锁定日期', busy:'正在锁定您的日期...', ok:'日期已为您锁定。编号 ',
         next:'我们会在 WhatsApp 上确认细节。现在无需付款：行程结束后付款。', bad:'未能锁定日期，请在 WhatsApp 上联系我们。', tmp:'我们这边出了点问题，不是您的日期问题。请过一分钟再试，或在 WhatsApp 上联系我们。', past:'这个日期已经过去了。请选择今天或之后的日期。',
         pick:'请先选择日期。', fill:'请填写姓名和 WhatsApp 号码。', na:'该日期不可预订。', ask:'在 WhatsApp 上咨询这个日期', done:'您的日期已提交', ref:'编号', dt:'日期', wa2:'在 WhatsApp 上联系我们', reach:'我们团队的同事会通过 WhatsApp 联系您提供的号码（{p}），通常几分钟内。请准备好开罗的接送地址。'}
  };
  var t = T[L] || T.en;

  /* mark the dates Kareem has closed, in every month the guest pages to: hand the list to the
     calendar so its own render applies it, and mark whatever is on screen right now */
  /* A failed or stale-empty lookup is not "everything is open": it means we do not know, so no day
     is offered as bookable and the guest is sent to WhatsApp to confirm. */
  function markUnknown() {
    availUnknown = true;
    var st = host.querySelector('[data-cal-status]');
    if (st) st.textContent = t.bad;
    [].slice.call(host.querySelectorAll('.cal-day')).forEach(function (b) {
      if (b.classList.contains('cal-free')) {
        b.disabled = true;
        b.classList.remove('cal-free');
        b.classList.add('cal-unknown');
        b.setAttribute('aria-label', (b.textContent || '') + ' - ' + t.ask);
      }
    });
    var send = host.querySelector('[data-cal-send]');
    if (send) { send.textContent = t.ask; send.style.display = 'block'; }
    var open = host.querySelector('.ewd-book-open');
    if (open) { open.disabled = true; open.style.opacity = '.55'; }
    try { closedNotice(); } catch (e) {}
  }
  /* 20261217c: one honest end state for "you cannot book online right now": the form goes away and
     the WhatsApp door takes its place, with the words the page already carries in this language. */
  var closedShown = false;
  function closedNotice() {
    if (closedShown || !wrap) return;
    closedShown = true;
    form.hidden = true;
    /* the button carries display:inline-flex from a stylesheet, so hiding it needs !important */
    openBtn.style.setProperty('display', 'none', 'important');
    var cs = wrap.querySelector('.cal-send');
    if (cs) cs.style.setProperty('display', 'none', 'important');
    var ds = wrap.querySelector('[data-cal-send]');
    if (ds) ds.style.setProperty('display', 'none', 'important');
    var box = document.createElement('div');
    box.setAttribute('role', 'status');
    box.style.cssText = 'margin-top:12px;padding:16px;border:1px solid rgba(43,28,16,.18);border-radius:12px;background:#fffdf9';
    box.innerHTML = '<b style="display:block;font-size:1.02rem;line-height:1.45;margin-bottom:10px">' + t.bad + '</b>' +
      '<a target="_blank" rel="noopener" style="display:block;padding:13px 16px;border-radius:999px;background:#1faa55!important;background-image:none!important;color:#fff!important;font-weight:800;font-size:1rem;text-decoration:none;text-align:center;box-shadow:0 6px 18px rgba(31,170,85,.32)" href="https://wa.me/' + WA + '">' + t.wa2 + '</a>';
    wrap.appendChild(box);
  }
  fetch(API + '/booked?from=' + new Date().toISOString().slice(0,10) + '&to=' + new Date(Date.now()+400*864e5).toISOString().slice(0,10), {cache:'no-store'})
    .then(function (r) { if (!r.ok) throw new Error('booked ' + r.status); return r.json(); })
    .then(function (j) {
      var list = (j && j.dates) || [];
      /* 20261217c: the calendar is closed by a data flag, not by our code. An empty list used to
         disable nothing, so every day stayed bookable, the guest filled the form and only the last
         click returned 409. Any signal that online booking is not open - open:false, closed, not
         bookable, an empty list that comes with a reason, or a stale empty list - now closes the
         form up front and offers WhatsApp instead. */
      var closed = !j || j.unavailable === true || j.open === false || j.closed === true ||
                   j.bookable === false || (list.length === 0 && (j.reason || j.stale === true));
      if (closed) { markUnknown(); return; }
      if (window.ewdCalBlock) { window.ewdCalBlock(list); return; }
      list.forEach(function (d) {
        var b = host.querySelector('.cal-day[data-date="' + d + '"]');
        if (b) { b.disabled = true; b.classList.remove('cal-free'); b.className += ' cal-taken'; }
      });
    }).catch(function () { markUnknown(); });

  var statusEl = host.querySelector('[data-cal-status]');
  var chosen = null;
  host.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('.cal-day');
    if (b && !b.disabled) chosen = b.getAttribute('data-date');
  });

  var wrap = document.createElement('div');
  wrap.className = 'ewd-book';
  /* no panel around it: the primary action should sit on the page like the page's own button */
  wrap.style.cssText = 'margin-top:10px';
  wrap.innerHTML =
    '<button type="button" class="btn btn-wa ewd-book-open" style="width:100%;background:#1faa55;border-color:#1faa55;color:#fff!important">' + t.cta + '</button>' +
    '<div class="ewd-book-form" hidden style="margin-top:10px">' +
      '<label style="display:block;font-size:.85rem;font-weight:600;margin-bottom:6px">' + t.name +
      '<input type="text" class="ewd-b-name" autocomplete="name" style="width:100%;padding:9px;margin-top:4px;border:1px solid rgba(43,28,16,.25);border-radius:8px"></label>' +
      '<label style="display:block;font-size:.85rem;font-weight:600;margin-bottom:6px">' + t.phone +
      '<input type="tel" class="ewd-b-phone" autocomplete="tel" style="width:100%;padding:9px;margin-top:4px;border:1px solid rgba(43,28,16,.25);border-radius:8px"></label>' +
      '<label style="display:block;font-size:.85rem;font-weight:600;margin-bottom:6px">' + t.group +
      '<select class="ewd-b-group" style="width:100%;padding:9px;margin-top:4px;border:1px solid rgba(43,28,16,.25);border-radius:8px">' +
      '<option>1</option><option selected>2</option><option>3</option><option>4</option><option>5</option><option>6</option><option>7</option><option>8</option><option>9</option><option>10</option></select></label>' +
      '<button type="button" class="btn btn-wa ewd-b-go" style="width:100%;margin-top:6px;background:#1faa55;border-color:#1faa55;color:#fff!important">' + t.send + '</button>' +
      '<p class="ewd-b-msg" role="status" style="margin:10px 0 0;font-size:.9rem"></p>' +
    '</div>';
  host.appendChild(wrap);

  var form = wrap.querySelector('.ewd-book-form'), msg = wrap.querySelector('.ewd-b-msg');
  /* One primary action (main, 2026-12-12 02:28): the calendar's own WhatsApp bar becomes a quiet
     secondary link under the primary button, and the status line stays empty until a date is picked,
     because "Choose a date first" reads as an error before the guest has done anything. */
  var calSend = host.querySelector('.cal-send');
  var calStatus = host.querySelector('.cal-status');
  if (calStatus) calStatus.textContent = '';
  if (calSend) {
    calSend.style.cssText = 'display:block!important;width:auto!important;margin:8px auto 0!important;padding:6px 0!important;background:none!important;border:0!important;box-shadow:none!important;color:#5a5044!important;font-weight:600!important;font-size:.9rem!important;text-align:center!important;text-decoration:underline';
    wrap.insertBefore(calSend, form);
  }
  var openBtn = wrap.querySelector('.ewd-book-open');
  openBtn.disabled = true;
  openBtn.style.opacity = '.55';
  host.addEventListener('click', function (e) {
    var d = e.target.closest && e.target.closest('.cal-day');
    if (d && !d.disabled) { openBtn.disabled = false; openBtn.style.opacity = '1'; }
  });

  wrap.querySelector('.ewd-book-open').addEventListener('click', function () {
    if (!chosen) { msg.textContent = t.pick; form.hidden = false; return; }
    form.hidden = false;
  });
  wrap.querySelector('.ewd-b-go').addEventListener('click', function () {
    if (!chosen) { msg.textContent = t.pick; return; }
    /* 2026-12-19 (main): a failed closed-date lookup is not a reason to refuse the guest. Nothing is
       closed by rule, the worker refuses only a past date, and a written request the owner can see
       beats a guest silently turned away. If a closed date ever gets through on a failed lookup he
       sees the row and can refuse it - a far cheaper failure than a lost booking. */
    var name = wrap.querySelector('.ewd-b-name').value.trim();
    var phone = wrap.querySelector('.ewd-b-phone').value.trim();
    var group = parseInt(wrap.querySelector('.ewd-b-group').value, 10) || 1;
    if (!name || !phone) { msg.textContent = t.fill; return; }
    /* 2026-12-19: a date in the past is its own answer - never "we could not hold it" */
    var now = new Date();
    var today = now.getFullYear() + '-' + String(now.getMonth() + 1).padStart(2, '0') + '-' + String(now.getDate()).padStart(2, '0');
    if (chosen < today) { msg.textContent = t.past; return; }
    msg.textContent = t.busy;
    fetch(API + '/book', {method:'POST', headers:{'Content-Type':'application/json'},
      body: JSON.stringify({date: chosen, name: name, phone: phone, group: group, locale: L, page: location.pathname, device: (/Mobi|Android|iPhone|iPad/i.test(navigator.userAgent) ? 'mobile' : 'desktop')})})
      .then(function (r) {
        if (r.status === 200) return r.json().then(function (j) {
          /* The guest has just committed: tell them what happens next, show the reference large enough
             to screenshot, and give them the WhatsApp door with everything already in the message. */
          var lab = chosen;
          try { lab = new Date(chosen + 'T12:00:00').toLocaleDateString(L, {weekday:'long', day:'numeric', month:'long', year:'numeric'}); } catch (e) {}
          var wamsg = (L === 'ar')
            ? ('مرحبًا، طلبت رحلة اليومين في الصحراء البيضاء من القاهرة يوم ' + lab + ' لعدد ' + group + ' أشخاص. رقم الحجز ' + j.ref + '.')
            : ('Hi, I requested the 2-day White Desert trip from Cairo on ' + lab + ' for ' + group + ' people. My reference is ' + j.ref + '.');
          var box = document.createElement('div');
          box.setAttribute('role', 'status');
          box.style.cssText = 'margin-top:12px;padding:16px;border:1px solid rgba(43,28,16,.18);border-radius:12px;background:#fffdf9;text-align:left';
          box.innerHTML =
            '<b style="display:block;font-size:1.02rem;margin-bottom:8px">' + t.done + '</b>' +
            '<div style="font-size:1.35rem;font-weight:800;letter-spacing:.04em;padding:8px 10px;border:1px dashed rgba(43,28,16,.35);border-radius:8px;text-align:center;background:#fff">' +
              '<span style="display:block;font-size:.72rem;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#5a5044">' + t.ref + '</span>' + j.ref + '</div>' +
            '<div style="margin:10px 0 0;font-size:.95rem;line-height:1.5">' + t.dt + ': <b>' + lab + '</b><br>' + t.group + ': <b>' + group + '</b></div>' +
            '<p style="margin:10px 0 0;font-size:.93rem;line-height:1.5">' + t.reach.replace('{p}', '<b>' + phone + '</b>') + '</p>' +
            '<a target="_blank" rel="noopener" style="display:block;margin-top:12px;padding:13px 16px;border-radius:999px;background:#1faa55!important;background-image:none!important;color:#fff!important;opacity:1!important;filter:none!important;font-weight:800;font-size:1rem;text-decoration:none;text-align:center;box-shadow:0 6px 18px rgba(31,170,85,.32)" href="https://wa.me/' + WA + '?text=' + encodeURIComponent(wamsg) + '">' + t.wa2 + '</a>' +
            '<p style="margin:10px 0 0;font-size:.9rem;line-height:1.5;color:#5a5044">' + t.next + '</p>';
          wrap.appendChild(box);
          /* the phone layout has a fixed bar at the bottom: leave room to scroll past it */
          var spacer = document.createElement('div');
          spacer.setAttribute('aria-hidden', 'true');
          spacer.style.cssText = 'height:130px';
          wrap.appendChild(spacer);
          form.hidden = true;
          openBtn.style.display = 'none';
          var calSend2 = wrap.querySelector('.cal-send');
          if (calSend2) calSend2.style.display = 'none';
          try { box.scrollIntoView({ block: 'center' }); } catch (e) {}
        });
        if (r.status === 400) return r.json().then(function (j) {
          /* the worker is the authority on a date it will not take: say which case it is */
          msg.textContent = (j && j.field === 'date') ? t.past : t.bad;
          closedNotice();
        }, function () { msg.textContent = t.bad; closedNotice(); });
        if (r.status === 409) {
          /* the date is one Kareem closed: never a dead end, always the WhatsApp door */
          var lab = chosen;
          try { lab = new Date(chosen + 'T12:00:00').toLocaleDateString(L, {weekday:'long', day:'numeric', month:'long'}); } catch (e) {}
          var txt = (L === 'ar') ? ('مرحبًا، هل تاريخ ' + lab + ' متاح لرحلة اليومين في الصحراء البيضاء؟')
                                 : ('Hi, is ' + lab + ' available for the 2-day White Desert trip?');
          msg.innerHTML = '<b>' + t.na + '</b><br><a href="https://wa.me/' + WA + '?text=' + encodeURIComponent(txt) + '" target="_blank" rel="noopener" style="color:#1faa55;font-weight:700">' + t.ask + '</a>';
          chosen = null;
          closedNotice();
          return;
        }
        /* 20261217c: anything other than a held date means the online door is not open. Do not leave
           a form the guest can fill again and lose the lead at the same click. */
        /* 2026-12-19: a temporary problem on our side must never read as "this date is unavailable".
           The guest keeps the form, is told to try again, and still has the WhatsApp door. */
        msg.textContent = (r.status === 429 || r.status >= 500) ? t.tmp : t.bad;
        closedNotice();
      })
      .catch(function () { msg.textContent = t.tmp; closedNotice(); });
  });
})();
