/* WhatsApp booking box (#waBook).
   Two jobs, both added 2026-12-21 after the owner reported a form that seemed to do nothing:

   1. Every submit leaves a record with us before the chat opens: name, date, people, pickup,
      page and language go to the same Apps Script the enquiry form uses, so the click lands in
      the enquiries sheet and in whitedesert813's inbox, labelled "WhatsApp booking box" so it is
      never confused with an enquiry-form submission.

   2. If WhatsApp does not open - a desktop with no handler, an in-app browser that blocks the
      jump - the visitor is not left on a dead click. The enquiry form appears in the box, with a
      line saying the chat did not open, and posts to the same place. */
(function () {
  'use strict';
  if (window.__ewdWaBookGuard) return;
  window.__ewdWaBookGuard = true;

  var ENDPOINT = 'https://script.google.com/macros/s/AKfycbwrctf8-XsWrgZsDtJjqMOORTUU5aFPncKMmw8kLhtUIU_471K9rn3pdQBDth_wV9MvkQ/exec';

  var T = {
    en: { line: 'WhatsApp did not open on this device. Send your details here and we will answer on WhatsApp within 10 minutes.',
          name: 'Your name', date: 'Your date', phone: 'Phone', send: 'Send my details',
          ok: 'Thank you. Your details are with us. We answer on WhatsApp within 10 minutes, 24 hours a day.',
          err: 'That did not send. Please try again, or write to whitedesert813@gmail.com.',
          fill: 'Please add your name and a phone number.' },
    ar: { line: 'واتساب لم يفتح على هذا الجهاز. اكتب بياناتك هنا وهنرد عليك على واتساب في خلال ١٠ دقايق.',
          name: 'اسمك', date: 'تاريخك', phone: 'رقم التليفون', send: 'ابعت بياناتي',
          ok: 'شكرًا. وصلتنا بياناتك، وهنرد عليك على واتساب في خلال ١٠ دقايق، ٢٤ ساعة.',
          err: 'ما اتبعتش. جرّب تاني أو اكتب على whitedesert813@gmail.com.',
          fill: 'اكتب اسمك ورقم تليفونك.' },
    de: { line: 'WhatsApp hat sich auf diesem Gerät nicht geöffnet. Schicken Sie uns Ihre Daten hier, wir antworten innerhalb von 10 Minuten auf WhatsApp.',
          name: 'Ihr Name', date: 'Ihr Datum', phone: 'Telefon', send: 'Daten senden',
          ok: 'Danke. Ihre Daten sind bei uns. Wir antworten auf WhatsApp innerhalb von 10 Minuten, rund um die Uhr.',
          err: 'Das hat nicht geklappt. Bitte noch einmal versuchen oder an whitedesert813@gmail.com schreiben.',
          fill: 'Bitte Name und Telefonnummer ergänzen.' },
    fr: { line: "WhatsApp ne s'est pas ouvert sur cet appareil. Envoyez-nous vos informations ici, nous répondons sur WhatsApp en moins de 10 minutes.",
          name: 'Votre nom', date: 'Votre date', phone: 'Téléphone', send: 'Envoyer mes informations',
          ok: 'Merci. Vos informations nous sont parvenues. Nous répondons sur WhatsApp en moins de 10 minutes, 24 heures sur 24.',
          err: "L'envoi n'a pas fonctionné. Réessayez, ou écrivez à whitedesert813@gmail.com.",
          fill: 'Ajoutez votre nom et un numéro de téléphone.' },
    es: { line: 'WhatsApp no se ha abierto en este dispositivo. Envíanos tus datos aquí y te respondemos por WhatsApp en menos de 10 minutos.',
          name: 'Tu nombre', date: 'Tu fecha', phone: 'Teléfono', send: 'Enviar mis datos',
          ok: 'Gracias. Tus datos están con nosotros. Respondemos por WhatsApp en menos de 10 minutos, las 24 horas.',
          err: 'No se ha enviado. Inténtalo otra vez o escribe a whitedesert813@gmail.com.',
          fill: 'Añade tu nombre y un teléfono.' },
    it: { line: 'WhatsApp non si è aperto su questo dispositivo. Mandaci qui i tuoi dati, ti rispondiamo su WhatsApp entro 10 minuti.',
          name: 'Il tuo nome', date: 'La tua data', phone: 'Telefono', send: 'Invia i miei dati',
          ok: 'Grazie. I tuoi dati sono con noi. Rispondiamo su WhatsApp entro 10 minuti, 24 ore al giorno.',
          err: 'Non è partito. Riprova, oppure scrivi a whitedesert813@gmail.com.',
          fill: 'Aggiungi il tuo nome e un numero di telefono.' },
    pt: { line: 'O WhatsApp não abriu neste dispositivo. Envie-nos os seus dados aqui e respondemos no WhatsApp em menos de 10 minutos.',
          name: 'O seu nome', date: 'A sua data', phone: 'Telefone', send: 'Enviar os meus dados',
          ok: 'Obrigado. Os seus dados estão connosco. Respondemos no WhatsApp em menos de 10 minutos, 24 horas por dia.',
          err: 'Não foi enviado. Tenta outra vez ou escreve para whitedesert813@gmail.com.',
          fill: 'Adiciona o teu nome e um telefone.' },
    nl: { line: 'WhatsApp is op dit apparaat niet geopend. Stuur je gegevens hier, we antwoorden binnen 10 minuten op WhatsApp.',
          name: 'Je naam', date: 'Je datum', phone: 'Telefoon', send: 'Mijn gegevens sturen',
          ok: 'Bedankt. Je gegevens zijn binnen. We antwoorden op WhatsApp binnen 10 minuten, 24 uur per dag.',
          err: 'Dat is niet verstuurd. Probeer het nog eens of mail naar whitedesert813@gmail.com.',
          fill: 'Vul je naam en een telefoonnummer in.' },
    pl: { line: 'WhatsApp nie otworzył się na tym urządzeniu. Wyślij nam swoje dane tutaj, odpowiemy na WhatsApp w ciągu 10 minut.',
          name: 'Twoje imię', date: 'Twoja data', phone: 'Telefon', send: 'Wyślij moje dane',
          ok: 'Dziękujemy. Twoje dane do nas dotarły. Odpowiemy na WhatsApp w ciągu 10 minut, przez całą dobę.',
          err: 'Nie udało się wysłać. Spróbuj jeszcze raz albo napisz na whitedesert813@gmail.com.',
          fill: 'Podaj imię i numer telefonu.' },
    sv: { line: 'WhatsApp öppnades inte på den här enheten. Skicka dina uppgifter här, vi svarar på WhatsApp inom 10 minuter.',
          name: 'Ditt namn', date: 'Ditt datum', phone: 'Telefon', send: 'Skicka mina uppgifter',
          ok: 'Tack. Dina uppgifter är hos oss. Vi svarar på WhatsApp inom 10 minuter, dygnet runt.',
          err: 'Det gick inte att skicka. Försök igen eller mejla whitedesert813@gmail.com.',
          fill: 'Fyll i namn och telefonnummer.' },
    da: { line: 'WhatsApp åbnede ikke på denne enhed. Send dine oplysninger her, vi svarer på WhatsApp inden for 10 minutter.',
          name: 'Dit navn', date: 'Din dato', phone: 'Telefon', send: 'Send mine oplysninger',
          ok: 'Tak. Dine oplysninger er hos os. Vi svarer på WhatsApp inden for 10 minutter, døgnet rundt.',
          err: 'Det blev ikke sendt. Prøv igen eller skriv til whitedesert813@gmail.com.',
          fill: 'Skriv dit navn og et telefonnummer.' },
    cs: { line: 'WhatsApp se na tomto zařízení neotevřel. Pošlete nám své údaje zde, ozveme se na WhatsApp do 10 minut.',
          name: 'Vaše jméno', date: 'Vaše datum', phone: 'Telefon', send: 'Odeslat mé údaje',
          ok: 'Děkujeme. Vaše údaje máme. Ozveme se na WhatsApp do 10 minut, nonstop.',
          err: 'Nepodařilo se odeslat. Zkuste to znovu nebo napište na whitedesert813@gmail.com.',
          fill: 'Doplňte jméno a telefonní číslo.' },
    ru: { line: 'WhatsApp не открылся на этом устройстве. Отправьте данные здесь, мы ответим в WhatsApp в течение 10 минут.',
          name: 'Ваше имя', date: 'Ваша дата', phone: 'Телефон', send: 'Отправить мои данные',
          ok: 'Спасибо. Ваши данные у нас. Ответим в WhatsApp в течение 10 минут, круглосуточно.',
          err: 'Не отправилось. Попробуйте ещё раз или напишите на whitedesert813@gmail.com.',
          fill: 'Укажите имя и номер телефона.' },
    tr: { line: 'WhatsApp bu cihazda açılmadı. Bilgilerinizi buradan gönderin, 10 dakika içinde WhatsApp’tan yanıt veriyoruz.',
          name: 'Adınız', date: 'Tarihiniz', phone: 'Telefon', send: 'Bilgilerimi gönder',
          ok: 'Teşekkürler. Bilgileriniz bize ulaştı. WhatsApp üzerinden 10 dakika içinde yanıt veriyoruz, günün her saati.',
          err: 'Gönderilemedi. Tekrar deneyin ya da whitedesert813@gmail.com adresine yazın.',
          fill: 'Adınızı ve telefon numaranızı ekleyin.' },
    ja: { line: 'この端末では WhatsApp が開きませんでした。ここに情報を送っていただければ、10分以内に WhatsApp でお返事します。',
          name: 'お名前', date: 'ご希望日', phone: '電話番号', send: '情報を送る',
          ok: 'ありがとうございます。情報を受け取りました。WhatsApp で10分以内に、24時間いつでもお返事します。',
          err: '送信できませんでした。もう一度お試しいただくか、whitedesert813@gmail.com までご連絡ください。',
          fill: 'お名前と電話番号をご記入ください。' },
    ko: { line: '이 기기에서 WhatsApp이 열리지 않았습니다. 여기에 정보를 보내주시면 10분 이내에 WhatsApp으로 답변드립니다.',
          name: '이름', date: '날짜', phone: '전화번호', send: '정보 보내기',
          ok: '감사합니다. 정보가 접수되었습니다. WhatsApp으로 10분 이내에, 24시간 언제든 답변드립니다.',
          err: '전송되지 않았습니다. 다시 시도하시거나 whitedesert813@gmail.com 으로 연락 주세요.',
          fill: '이름과 전화번호를 입력해 주세요.' },
    zh: { line: '此设备上未能打开 WhatsApp。请在这里留下您的信息，我们会在 10 分钟内通过 WhatsApp 回复。',
          name: '姓名', date: '日期', phone: '电话', send: '发送我的信息',
          ok: '谢谢。您的信息已收到。我们会在 10 分钟内通过 WhatsApp 回复，全天 24 小时。',
          err: '没有发送成功。请再试一次，或发邮件到 whitedesert813@gmail.com。',
          fill: '请填写姓名和电话号码。' },
    no: { line: 'WhatsApp åpnet ikke på denne enheten. Send opplysningene dine her, vi svarer på WhatsApp innen 10 minutter.',
          name: 'Navnet ditt', date: 'Datoen din', phone: 'Telefon', send: 'Send opplysningene mine',
          ok: 'Takk. Opplysningene er hos oss. Vi svarer på WhatsApp innen 10 minutter, døgnet rundt.',
          err: 'Det ble ikke sendt. Prøv igjen, eller skriv til whitedesert813@gmail.com.',
          fill: 'Legg inn navn og telefonnummer.' }
  };

  function lang() {
    return ((document.documentElement.lang || 'en').split('-')[0] || 'en').toLowerCase();
  }
  function words() { return T[lang()] || T.en; }
  function cairoTime() {
    try {
      return new Intl.DateTimeFormat('en-GB', { timeZone: 'Africa/Cairo', day: 'numeric', month: 'short',
        year: 'numeric', hour: '2-digit', minute: '2-digit' }).format(new Date()) + ' (Cairo)';
    } catch (e) { return new Date().toString(); }
  }
  function send(payload) {
    try {
      fetch(ENDPOINT, { method: 'POST', mode: 'no-cors',
        headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(payload) }).catch(function () {});
    } catch (e) {}
  }
  function field(f, n) {
    var e = f && f.elements ? f.elements[n] : null;
    return e && e.value ? String(e.value).trim() : '';
  }

  /* The form that appears when the chat did not open. Built once per box, in the box's own place,
     with the site's own field and button styling so it does not look like an error page. */
  function showFallback(f) {
    var host = f && f.parentNode ? f.parentNode : document.body;
    var old = document.getElementById('ewdWaFallback');
    if (old) { old.hidden = false; return; }
    var t = words();
    var box = document.createElement('div');
    box.id = 'ewdWaFallback';
    box.setAttribute('role', 'region');
    box.style.cssText = 'margin:18px 0 6px;padding:16px;border:1px solid rgba(43,28,16,.18);border-radius:14px;background:#fffdf9;text-align:start';
    var p = document.createElement('p');
    p.textContent = t.line;
    p.style.cssText = 'margin:0 0 12px;font-weight:600;line-height:1.45';
    box.appendChild(p);
    var g = document.createElement('div');
    g.style.cssText = 'display:grid;grid-template-columns:1fr 1fr;gap:10px';
    function mk(labelText, type, name) {
      var l = document.createElement('label');
      l.style.cssText = 'display:flex;flex-direction:column;gap:4px;font-size:.9rem';
      l.textContent = labelText;
      var i = document.createElement('input');
      i.type = type; i.name = name;
      if (type === 'tel') i.inputMode = 'tel';
      i.style.cssText = 'padding:10px;border:1px solid rgba(43,28,16,.25);border-radius:8px;font:inherit;background:#fff';
      l.appendChild(i);
      g.appendChild(l);
      return i;
    }
    var nIn = mk(t.name, 'text', 'name');
    var dIn = mk(t.date, 'date', 'date');
    var pIn = mk(t.phone, 'tel', 'phone');
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.textContent = t.send;
    btn.style.cssText = 'grid-column:1 / -1;min-height:50px;border:0;border-radius:999px;background:#158443;color:#fff;font-weight:800;font-size:1rem;cursor:pointer';
    g.appendChild(btn);
    box.appendChild(g);
    var msg = document.createElement('p');
    msg.style.cssText = 'margin:10px 0 0;font-size:.92rem';
    box.appendChild(msg);
    host.insertBefore(box, f.nextSibling);
    /* One form at a time: the block's own enquiry form steps aside while this one is in use, so the
       guest is never looking at two forms and wondering which one to fill. */
    var other = document.getElementById('enq');
    if (other && other !== box) other.style.display = 'none';
    btn.addEventListener('click', function () {
      var nm = nIn.value.trim(), dt = dIn.value, ph = pIn.value.trim();
      if (!nm || !ph) { msg.style.color = '#8a2b12'; msg.textContent = t.fill; return; }
      btn.disabled = true;
      send({
        _subject: 'WhatsApp box fallback - ' + nm + ' - ' + (dt || 'no date'),
        _template: 'table', _captcha: 'false',
        'Source': 'WhatsApp booking box (chat did not open, sent from the page)',
        'Name': nm, 'Date': dt || 'not given', 'Phone': ph,
        'People': field(f, 'people') || 'not given',
        'Pickup in Cairo': field(f, 'pickup') || 'not given',
        'Page': location.pathname, 'Language': lang(), 'Sent (Cairo)': cairoTime()
      });
      btn.disabled = false;
      msg.style.color = '#158443';
      msg.textContent = t.ok;
      try {
        var gg = window.gtag || function () { (window.dataLayer = window.dataLayer || []).push(arguments); };
        gg('event', 'generate_lead', { method: 'whatsapp_box_fallback', page: location.pathname });
      } catch (e) {}
    });
  }

  /* Called by the box's own submit handler, right after it has set location.href to the wa.me URL.
     It records the click, then watches: if this page is still in front two and a half seconds later,
     the jump did not happen - an in-app browser that blocks it, a desktop with no handler - and the
     guest gets the enquiry form instead of a dead click. */

  /* 2026-12-23: the box's own submit handler never existed. The form posted to a mailto: and
     nothing called the guard above, so a press on "Get my date and price on WhatsApp" opened a
     mail program and lost the enquiry. Bound here: the same wa.me number the rest of the site
     uses, the guest's own details written into the message, the press recorded by the guard, and
     the fallback form above for a device where the chat does not open. */
  function waMessage(f) {
    var d = field(f, 'date'), pp = field(f, 'people'), nm = field(f, 'name'), pk = field(f, 'pickup');
    var s = 'Hello! I would like to book the White Desert trip.';
    s += '\nDate: ' + (d || 'not decided yet');
    if (pp) s += '\nPeople: ' + pp;
    if (nm) s += '\nName: ' + nm;
    if (pk) s += '\nPickup in Cairo: ' + pk;
    s += '\n(explorewhitedesert.com' + location.pathname + ')';
    return s;
  }
  function bindBox() {
    var f = document.getElementById('waBook');
    if (!f || f.__ewdWaBound) return;
    f.__ewdWaBound = true;
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var url = 'https://wa.me/201278220004?text=' + encodeURIComponent(waMessage(f));
      location.href = url;
      window.ewdWaBoxAfter(f);
    });
  }
  if (document.readyState === 'loading') { document.addEventListener('DOMContentLoaded', bindBox); }
  else { bindBox(); }

  window.ewdWaBoxAfter = function (f) {
    f = f || document.getElementById('waBook');
    var nm = field(f, 'name'), dt = field(f, 'date'), pp = field(f, 'people'), pk = field(f, 'pickup');
    send({
      _subject: 'WhatsApp booking box - ' + (nm || 'no name') + ' - ' + (dt || 'no date'),
      _template: 'table', _captcha: 'false',
      'Source': 'WhatsApp booking box (opened chat)',
      'Name': nm || 'not given', 'Date': dt || 'not given', 'People': pp || 'not given',
      'Pickup in Cairo': pk || 'not given',
      'Page': location.pathname, 'Language': lang(), 'Sent (Cairo)': cairoTime()
    });
    var BLOCK = /[?&]blockwa=1\b/.test(location.search); /* test hook: pretend the chat is blocked */
    var before = location.href;
    setTimeout(function () {
      if (BLOCK || location.href === before) showFallback(f);
    }, 2500);
  };
})();
