/* Enquiry form: name, date, people, phone. The form posts to FormSubmit, which
   emails the enquiry to the business inbox. There is no WhatsApp in this flow. */
(function () {
  /* One endpoint on the business's own Google account: it writes the row into the private
     sheet "White Desert enquiries" and emails the same details to whitedesert813. */
  var ENDPOINT = 'https://script.google.com/macros/s/AKfycbwrctf8-XsWrgZsDtJjqMOORTUU5aFPncKMmw8kLhtUIU_471K9rn3pdQBDth_wV9MvkQ/exec';
  /* The same worker the 2-day page's instant booking uses. One press here does both jobs: the email
     still goes to the business inbox, and the same press holds the date and gives the guest its
     reference (main, 2026-12-19: a guest who sends an enquiry expects a number, not just an email). */
  var BOOK = 'https://ewd-visits.touroperator256.workers.dev/book';
  var MIN_MS = 3000; /* four fields cannot be filled faster than this by a person */
  var T0 = Date.now();
  var MSGS = {
"en": {"h":"Plan your trip","name":"Your name","date":"Your date","people":"People","phone":"Phone","email":"Your email (we send you the number)","send":"Send enquiry","sending":"Sending...","ok":"Thank you. Your enquiry has been sent. We answer on WhatsApp within 10 minutes, 24 hours a day.","err":"That did not send. Please try again, or write to us at whitedesert813@gmail.com.","fill":"Please add your name and a phone number.","ref":"Reference"},
"de": {"h":"Planen Sie Ihre Reise","name":"Ihr Name","date":"Ihr Datum","people":"Personen","phone":"Telefon","email":"Ihre E-Mail (wir senden Ihnen die Nummer)","send":"Anfrage senden","sending":"Wird gesendet...","ok":"Danke. Ihre Anfrage ist bei uns. Wir antworten auf WhatsApp innerhalb von 10 Minuten, rund um die Uhr.","err":"Das hat nicht geklappt. Bitte noch einmal versuchen oder an whitedesert813@gmail.com schreiben.","fill":"Bitte Name und Telefonnummer ergänzen.","ref":"Referenz"},
"fr": {"h":"Préparez votre voyage","name":"Votre nom","date":"Votre date","people":"Personnes","phone":"Téléphone","email":"Votre e-mail (nous vous envoyons le numéro)","send":"Envoyer la demande","sending":"Envoi...","ok":"Merci. Votre demande nous est parvenue. Nous répondons sur WhatsApp en moins de 10 minutes, 24 heures sur 24.","err":"L'envoi n'a pas fonctionné. Réessayez, ou écrivez à whitedesert813@gmail.com.","fill":"Ajoutez votre nom et un numéro de téléphone.","ref":"Référence"},
"es": {"h":"Planifica tu viaje","name":"Tu nombre","date":"Tu fecha","people":"Personas","phone":"Teléfono","email":"Tu correo (te enviamos el número)","send":"Enviar consulta","sending":"Enviando...","ok":"Gracias. Hemos recibido tu consulta. Respondemos por WhatsApp en menos de 10 minutos, las 24 horas.","err":"No se ha enviado. Inténtalo otra vez o escribe a whitedesert813@gmail.com.","fill":"Añade tu nombre y un teléfono.","ref":"Referencia"},
"it": {"h":"Pianifica il tuo viaggio","name":"Il tuo nome","date":"La tua data","people":"Persone","phone":"Telefono","email":"La tua email (ti mandiamo il numero)","send":"Invia richiesta","sending":"Invio...","ok":"Grazie. La richiesta è arrivata. Rispondiamo su WhatsApp entro 10 minuti, 24 ore al giorno.","err":"Non è partito. Riprova, oppure scrivi a whitedesert813@gmail.com.","fill":"Aggiungi il tuo nome e un numero di telefono.","ref":"Riferimento"},
"pt": {"h":"Planeia a tua viagem","name":"O teu nome","date":"A tua data","people":"Pessoas","phone":"Telefone","email":"O teu email (enviamos-te o número)","send":"Enviar pedido","sending":"A enviar...","ok":"Obrigado. Recebemos o teu pedido. Respondemos no WhatsApp em menos de 10 minutos, 24 horas por dia.","err":"Não foi enviado. Tenta outra vez ou escreve para whitedesert813@gmail.com.","fill":"Adiciona o teu nome e um telefone.","ref":"Referência"},
"nl": {"h":"Plan je reis","name":"Je naam","date":"Je datum","people":"Personen","phone":"Telefoon","email":"Je e-mail (we sturen je het nummer)","send":"Aanvraag versturen","sending":"Versturen...","ok":"Bedankt. Je aanvraag is binnen. We antwoorden op WhatsApp binnen 10 minuten, 24 uur per dag.","err":"Dat is niet verstuurd. Probeer het nog eens of mail naar whitedesert813@gmail.com.","fill":"Vul je naam en een telefoonnummer in.","ref":"Referentie"},
"ar": {"h":"خطّط رحلتك","name":"اسمك","date":"تاريخك","people":"عدد الأشخاص","phone":"رقم التليفون","email":"بريدك الإلكتروني (هنبعتلك رقم الحجز)","send":"ابعت الطلب","sending":"جارٍ الإرسال...","ok":"شكرًا. وصلنا طلبك، وهنرد عليك على واتساب في خلال ١٠ دقايق، ٢٤ ساعة.","err":"الطلب ما اتبعتش. جرّب تاني أو اكتب على whitedesert813@gmail.com.","fill":"اكتب اسمك ورقم تليفونك.","ref":"رقم الحجز"},
"ru": {"h":"Спланируйте поездку","name":"Ваше имя","date":"Ваша дата","people":"Человек","phone":"Телефон","email":"Ваша почта (мы пришлём номер)","send":"Отправить заявку","sending":"Отправляем...","ok":"Спасибо. Заявка у нас. Ответим на WhatsApp в течение 10 минут, круглосуточно.","err":"Не отправилось. Попробуйте ещё раз или напишите на whitedesert813@gmail.com.","fill":"Укажите имя и номер телефона.","ref":"Номер"},
"pl": {"h":"Zaplanuj swoją podróż","name":"Twoje imię","date":"Twoja data","people":"Liczba osób","phone":"Telefon","email":"Twój e-mail (wyślemy numer)","send":"Wyślij zapytanie","sending":"Wysyłanie...","ok":"Dziękujemy. Zapytanie do nas dotarło. Odpowiemy na WhatsApp w ciągu 10 minut, przez całą dobę.","err":"Nie udało się wysłać. Spróbuj jeszcze raz albo napisz na whitedesert813@gmail.com.","fill":"Podaj imię i numer telefonu.","ref":"Numer"},
"sv": {"h":"Planera din resa","name":"Ditt namn","date":"Ditt datum","people":"Personer","phone":"Telefon","email":"Din e-post (vi skickar numret)","send":"Skicka förfrågan","sending":"Skickar...","ok":"Tack. Din förfrågan är hos oss. Vi svarar på WhatsApp inom 10 minuter, dygnet runt.","err":"Det gick inte att skicka. Försök igen eller mejla whitedesert813@gmail.com.","fill":"Fyll i namn och telefonnummer.","ref":"Referens"},
"da": {"h":"Planlæg din rejse","name":"Dit navn","date":"Din dato","people":"Personer","phone":"Telefon","email":"Din e-mail (vi sender nummeret)","send":"Send forespørgsel","sending":"Sender...","ok":"Tak. Din forespørgsel er hos os. Vi svarer på WhatsApp inden for 10 minutter, døgnet rundt.","err":"Det blev ikke sendt. Prøv igen eller skriv til whitedesert813@gmail.com.","fill":"Skriv dit navn og et telefonnummer.","ref":"Reference"},
"cs": {"h":"Naplánujte si cestu","name":"Vaše jméno","date":"Vaše datum","people":"Osoby","phone":"Telefon","email":"Váš e-mail (pošleme vám číslo)","send":"Odeslat poptávku","sending":"Odesíláme...","ok":"Děkujeme. Poptávka k nám dorazila. Ozveme se na WhatsApp do 10 minut, nonstop.","err":"Nepodařilo se odeslat. Zkuste to znovu nebo napište na whitedesert813@gmail.com.","fill":"Doplňte jméno a telefonní číslo.","ref":"Reference"},
"tr": {"h":"Gezinizi planlayın","name":"Adınız","date":"Tarihiniz","people":"Kişi sayısı","phone":"Telefon","email":"E-postanız (numarayı gönderiyoruz)","send":"Talep gönder","sending":"Gönderiliyor...","ok":"Teşekkürler. Talebiniz bize ulaştı. WhatsApp üzerinden 10 dakika içinde, günün her saati yanıt veriyoruz.","err":"Gönderilemedi. Tekrar deneyin ya da whitedesert813@gmail.com adresine yazın.","fill":"Adınızı ve telefon numaranızı ekleyin.","ref":"Referans"},
"ja": {"h":"旅行を計画しましょう","name":"お名前","date":"ご希望日","people":"人数","phone":"電話番号","email":"メールアドレス（予約番号をお送りします）","send":"問い合わせを送信","sending":"送信中...","ok":"ありがとうございます。お問い合わせを受け付けました。WhatsApp で10分以内に、24時間いつでもお返事します。","err":"送信できませんでした。もう一度お試しいただくか、whitedesert813@gmail.com までご連絡ください。","fill":"お名前と電話番号をご記入ください。","ref":"参照番号"},
"ko": {"h":"여행을 계획하세요","name":"이름","date":"날짜","people":"인원","phone":"전화번호","email":"이메일 (예약 번호를 보내드립니다)","send":"문의 보내기","sending":"보내는 중...","ok":"감사합니다. 문의가 접수되었습니다. WhatsApp으로 10분 이내에, 24시간 언제든 답변드립니다.","err":"전송되지 않았습니다. 다시 시도하시거나 whitedesert813@gmail.com 으로 연락 주세요.","fill":"이름과 전화번호를 입력해 주세요.","ref":"참조 번호"},
"zh": {"h":"规划您的行程","name":"姓名","date":"日期","people":"人数","phone":"电话","email":"您的邮箱（我们会把预订号发给您）","send":"发送咨询","sending":"发送中...","ok":"谢谢。您的咨询已收到。我们会在 10 分钟内通过 WhatsApp 回复，全天 24 小时。","err":"没有发送成功。请再试一次，或发邮件到 whitedesert813@gmail.com。","fill":"请填写姓名和电话号码。","ref":"参考号"},
"no": {"h":"Planlegg turen din","name":"Navnet ditt","date":"Datoen din","people":"Antall personer","phone":"WhatsApp-nummer","email":"E-posten din (vi sender deg nummeret)","send":"Send","sending":"Sender …","ok":"Du får en referanse, og vi bekrefter på WhatsApp. Vi svarer innen 10 minutter, døgnet rundt.","err":"Det ble ikke sendt. Prøv igjen, eller skriv til oss på whitedesert813@gmail.com.","fill":"Legg inn navn og telefonnummer."},
"id": {"h":"Rencanakan perjalanan Anda","name":"Nama Anda","date":"Tanggal perjalanan","people":"Jumlah orang","phone":"Nomor telepon","email":"Email Anda (opsional)","pickup":"Lokasi penjemputan di Kairo (opsional)","notes":"Ada hal lain? (opsional)","send":"Kirim pertanyaan","sending":"Mengirim...","ok":"Terima kasih. Pertanyaan Anda telah terkirim. Kami membalas melalui WhatsApp dalam 10 menit, 24 jam sehari.","err":"Tidak dapat mengirim. Coba lagi atau tulis ke whitedesert813@gmail.com.","fill":"Masukkan nama dan nomor telepon.","ref":"Nomor referensi"}
  };
  var L = (document.documentElement.lang || 'en').slice(0, 2).toLowerCase();
  var T = MSGS[L] || MSGS.en;

  [].forEach.call(document.querySelectorAll('[data-enq]'), function (el) {
    var k = el.getAttribute('data-enq');
    if (T[k]) el.textContent = T[k];
  });

  function val(f, n) { var e = f.elements[n]; return e && e.value ? e.value.trim() : ''; }
  /* A date written 2027-01-14 reads like a form talking to itself; say it in words. */
  function dateText(v, loc) {
    if (!v) return '';
    try { var d = new Date(v + 'T12:00:00'); if (isNaN(d.getTime())) return v;
      return d.toLocaleDateString(loc, { day: 'numeric', month: 'long', year: 'numeric' }); } catch (e) { return v; }
  }
  /* Native date controls keep their picker, but the visible value is shown in the page language.
     This avoids browser-language formatting while preserving the normalized YYYY-MM-DD form value. */
  function localizeDateInputs() {
    var pageLang = document.documentElement.lang || L || 'en';
    function cleanBidi(text) { return String(text).replace(/[\u061c\u200e\u200f\u202a-\u202e\u2066-\u2069]/gi, ''); }
    /* 2027-01-01 (Kareem via main): an empty date field must not show a real-looking date.
       The hint is now a format pattern in the page's own language, never a value. */
    var DATE_FORMAT = {
      'en': 'MM/DD/YYYY', 'en-us': 'MM/DD/YYYY', 'en-gb': 'DD/MM/YYYY', 'en-au': 'DD/MM/YYYY',
      'de': 'TT.MM.JJJJ', 'fr': 'JJ/MM/AAAA', 'es': 'DD/MM/AAAA', 'it': 'GG/MM/AAAA',
      'pt': 'DD/MM/AAAA', 'nl': 'DD-MM-JJJJ', 'ru': '\u0414\u0414.\u041c\u041c.\u0413\u0413\u0413\u0413',
      'pl': 'DD.MM.RRRR', 'sv': '\u00c5\u00c5\u00c5\u00c5-MM-DD', 'da': 'DD-MM-\u00c5\u00c5\u00c5\u00c5',
      'cs': 'DD.MM.RRRR', 'tr': 'GG.AA.YYYY', 'ar': '\u064a\u0648\u0645/\u0634\u0647\u0631/\u0633\u0646\u0629',
      'ja': '\u5e74/\u6708/\u65e5', 'ko': '\ub144/\uc6d4/\uc77c', 'zh': '\u5e74/\u6708/\u65e5',
      'no': 'DD.MM.\u00c5\u00c5\u00c5\u00c5', 'id': 'DD/MM/YYYY'
    };
    var langKey = String(pageLang || 'en').toLowerCase();
    var example = DATE_FORMAT[langKey] || DATE_FORMAT[langKey.split('-')[0]] || 'YYYY-MM-DD';
    [].forEach.call(document.querySelectorAll('input[type="date"]'), function (input, index) {
      var label = input.closest ? input.closest('label') : null;
      if (!label) return;
      label.style.setProperty('position', 'relative', 'important');
      input.setAttribute('lang', pageLang);
      input.setAttribute('data-page-date-display', 'true');
      input.style.setProperty('color', 'transparent', 'important');
      input.style.setProperty('-webkit-text-fill-color', 'transparent', 'important');
      var hint = label.querySelector('.enq-date-hint');
      if (!hint) {
        hint = document.createElement('span');
        hint.className = 'enq-date-hint';
        label.appendChild(hint);
      }
      if (!hint.id) hint.id = 'enq-date-locale-' + (index + 1);
      hint.removeAttribute('aria-hidden');
      hint.style.setProperty('position', 'absolute', 'important');
      hint.style.setProperty('inset-inline-start', '15px', 'important');
      hint.style.setProperty('bottom', '17px', 'important');
      hint.style.setProperty('display', 'block', 'important');
      hint.style.setProperty('font-size', '1rem', 'important');
      hint.style.setProperty('line-height', '1', 'important');
      hint.style.setProperty('color', '#8a7c6b', 'important');
      hint.style.setProperty('pointer-events', 'none', 'important');
      hint.style.setProperty('z-index', '1', 'important');
      hint.style.setProperty('max-width', 'calc(100% - 30px)', 'important');
      hint.style.setProperty('white-space', 'nowrap', 'important');
      hint.style.setProperty('overflow', 'hidden', 'important');
      hint.style.setProperty('text-overflow', 'ellipsis', 'important');
      hint.style.setProperty('unicode-bidi', 'isolate', 'important');
      var described = (input.getAttribute('aria-describedby') || '').split(/\s+/).filter(Boolean);
      if (described.indexOf(hint.id) < 0) described.push(hint.id);
      input.setAttribute('aria-describedby', described.join(' '));
      var labelText = '';
      for (var child = label.firstChild; child && child !== input; child = child.nextSibling) {
        if (child.nodeType === 1 && child.classList && child.classList.contains('enq-date-hint')) continue;
        labelText += child.textContent || child.nodeValue || '';
      }
      labelText = labelText.replace(/\s+/g, ' ').trim().replace(/[:：]\s*$/, '') || T.date || 'Date';
      function update() {
        var selected = input.value ? cleanBidi(dateText(input.value, pageLang)) : '';
        var rtl = window.getComputedStyle(label).direction === 'rtl';
        hint.style.setProperty('direction', selected && rtl ? 'rtl' : 'ltr', 'important');
        hint.style.setProperty('text-align', rtl ? 'right' : 'left', 'important');
        hint.textContent = selected || example;
        hint.title = labelText + ': ' + (selected || example);
        if (selected) input.setAttribute('aria-valuetext', selected);
        else input.removeAttribute('aria-valuetext');
      }
      update();
      input.addEventListener('input', update);
      input.addEventListener('change', update);
    });
  }
  localizeDateInputs();
  /* The subject is read in the business inbox, so it stays short and English. */
  function shortDate(v) {
    if (!v) return 'no date yet';
    try { var d = new Date(v + 'T12:00:00'); if (isNaN(d.getTime())) return v;
      return d.toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' }); } catch (e) { return v; }
  }
  function cairoTime() {
    try {
      return new Intl.DateTimeFormat('en-GB', { timeZone: 'Africa/Cairo', day: 'numeric', month: 'short',
        year: 'numeric', hour: '2-digit', minute: '2-digit' }).format(new Date()) + ' (Cairo)';
    } catch (e) { return new Date().toString(); }
  }

  function bind(form, btn, names) {
    if (!form) return;
    var m = form.querySelector('.enq-msg, .hf-msg');
    function sayMsg(text, cls, focusIt) {
      if (!m) return;
      m.className = (m.classList.contains('hf-msg') ? 'hf-msg' : 'enq-msg') + (cls ? ' ' + cls : '');
      m.textContent = text;
      /* A screen reader has to land on the answer, not stay on a button that no longer exists. */
      if (focusIt) {
        m.setAttribute('tabindex', '-1');
        /* the browser's default ring reads as an error box on a thank-you; colour it by state */
        m.style.outline = (cls === 'ok') ? '2px solid #1faa55' : '2px solid #b3261e';
        m.style.outlineOffset = '3px';
        try { m.focus(); } catch (err) {}
      }
    }
    /* The browser's own validation is off, so mark the field that stopped the send. */
    function flag(field, bad) {
      var el = form.elements[field];
      if (!el) return;
      if (bad) { el.setAttribute('aria-invalid', 'true'); } else { el.removeAttribute('aria-invalid'); }
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var name = val(form, names.name), phone = val(form, names.phone);
      var date = val(form, names.date), people = val(form, names.people);
      var honey = form.elements['_honey'] ? form.elements['_honey'].value : '';
      flag('name', !name); flag('phone', !phone);
      if (!name || !phone) {
        sayMsg(T.fill, 'bad');
        var first = form.elements[!name ? names.name : names.phone];
        if (first) { try { first.focus(); } catch (err) {} }
        return;
      }
      /* A filled honeypot is a bot: show the thank-you and post nothing. A fast submit is NOT
         treated as a bot here any more - autofill plus one click beats any timer, and the guest
         was being told it went through when nothing had been sent. Success is shown only when a
         request was actually sent. */
      if (honey) { done(); return; }
      if (btn) { btn.disabled = true; btn.textContent = T.sending; }
      sayMsg('', '');
      /* the hold runs beside the email; whichever answers first, the guest sees both */
      var refBox = null, pendingRef = null, sent = false;
      function showRef(ref) {
        if (!ref || refBox) return;
        var box = document.createElement('div');
        box.setAttribute('role', 'status');
        box.style.cssText = 'margin-top:12px;padding:14px 16px;border:1px solid rgba(43,28,16,.18);border-radius:12px;background:#fffdf9;text-align:left';
        box.innerHTML = '<span style="display:block;font-size:.72rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#5a5044">' + (T.ref || 'Reference') + '</span>' +
          '<div style="font-size:1.35rem;font-weight:800;letter-spacing:.04em;padding:8px 10px;border:1px dashed rgba(43,28,16,.35);border-radius:8px;text-align:center;background:#fff">' + ref + '</div>';
        if (m && m.parentNode) { m.parentNode.insertBefore(box, m.nextSibling); }
        else { form.appendChild(box); }
        refBox = box;
      }
      /* 2026-12-20 (Kareem via main): the guest who leaves an address gets the booking number
         in writing. Sent only after the worker has answered with a reference, because the number
         is the point of the message. It carries the number, the date in words, how many people
         and the terms, and nothing else: no marketing, no offers, no links. */
      function guestMail(ref) {
        if (SANDBOX) return; /* a sandbox run holds nothing and emails nobody, the guest included */
        var to = val(form, 'email');
        if (!to || to.indexOf('@') < 1) return;
        try {
          fetch(ENDPOINT, {
            method: 'POST',
            mode: 'no-cors',
            headers: { 'Content-Type': 'text/plain;charset=utf-8' },
            body: JSON.stringify({
              _type: 'guest',
              Email: to,
              Ref: ref,
              Lang: L,
              Name: name,
              Date: date ? dateText(date, L) : 'not decided',
              People: people || 'not given',
              Page: location.pathname
            })
          }).catch(function () {});
        } catch (err) {}
      }

      /* 2026-12-20: a test must never hold a date and must never email anyone. Add ?sandbox=1 to
         the page URL and the form asks the worker for its sandbox answer (a TEST- reference that
         is logged as a test and never enters the bookings table) and skips the email entirely. */
      var SANDBOX = /[?&]sandbox=1\b/.test(location.search);
      if (date) {
        var digits = String(phone).replace(/[^\d+]/g, '');
        fetch(BOOK, { method: 'POST', headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ sandbox: SANDBOX || undefined, date: date, name: name, phone: digits,
            group: parseInt(people, 10) || 1, locale: L, page: location.pathname,
            device: (/Mobi|Android|iPhone|iPad/i.test(navigator.userAgent) ? 'mobile' : 'desktop') }) })
          .then(function (r) { return r.ok ? r.json() : null; })
          .then(function (j) { if (j && j.ref) { pendingRef = j.ref; showRef(pendingRef); guestMail(pendingRef); } })
          .catch(function () {});
      }
      if (SANDBOX) {
        if (btn) { btn.disabled = false; btn.textContent = T.send; }
        sayMsg('Sandbox: no hold, no email, no row.', 'ok');
        return;
      }
      var noteValue = val(form, 'notes') || '';
      var pageValue = location.pathname + (noteValue ? ' | Notes: ' + noteValue.replace(/\s+/g, ' ') : '');
      var body = {
        _subject: 'White Desert enquiry - ' + name + ' - ' + shortDate(date),
        _template: 'table',
        _captcha: 'false',
        'Name': name,
        'Date': date ? dateText(date, L) : 'not decided',
        'People': people || 'not given',
        'Phone': phone,
        'Email': val(form, 'email') || 'not given',
        'Pickup area': val(form, 'pickup') || 'not given',
        'Notes': noteValue,
        'Page': pageValue,
        'Sent (Cairo)': cairoTime()
      };
      /* Apps Script answers without CORS headers, so the request is sent opaque:
         it either leaves the browser or it does not. A network failure is the only failure we can see. */
      fetch(ENDPOINT, {
        method: 'POST',
        mode: 'no-cors',
        headers: { 'Content-Type': 'text/plain;charset=utf-8' },
        body: JSON.stringify(body)
      }).then(function () { done(); }).catch(function () {
        /* 2026-12-19: if the date was held, the guest has a reference - never answer that with an
           apology for a failed email. The email is the part that reaches the owner; the reference is
           the part that reaches the guest. */
        if (pendingRef) { done(); return; }
        if (btn) { btn.disabled = false; btn.textContent = T.send; }
        sayMsg(T.err, 'bad', true);
      });
      function done() {
        form.classList.add('enq-sent');
        sent = true;
        sayMsg(T.ok, 'ok', true);
        if (pendingRef) showRef(pendingRef);
        try {
          var g = window.gtag || function () { (window.dataLayer = window.dataLayer || []).push(arguments); };
          g('event', 'generate_lead', { method: 'enquiry_form_email', page: location.pathname });
        } catch (err) {}
      }
    });
  }
  bind(document.getElementById('askForm'), document.querySelector('#askForm button[type=submit]'),
    { name: 'name', date: 'date', people: 'people', phone: 'phone' });
  bind(document.getElementById('heroAsk'), document.querySelector('#heroAsk button[type=submit]'),
    { name: 'hname', date: 'hdate', people: 'hpeople', phone: 'hphone' });

  /* The sticky bar and any other button that says "Send enquiry" take the guest to the form. */
  [].forEach.call(document.querySelectorAll('[data-enq-scroll]'), function (a) {
    a.addEventListener('click', function (e) {
      var f = document.getElementById('askForm');
      if (!f) return;
      e.preventDefault();
      var y = f.getBoundingClientRect().top + window.pageYOffset - 80;
      window.scrollTo({ top: y, behavior: 'smooth' });
      var first = f.querySelector('input[name=name]');
      if (first) setTimeout(function () { try { first.focus({ preventScroll: true }); } catch (err) {} }, 450);
    });
  });
})();
