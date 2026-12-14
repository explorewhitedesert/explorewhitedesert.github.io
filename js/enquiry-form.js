/* Enquiry form: name, email or WhatsApp, date, party size, note.
   Posts to the same Formspree form /book/ already used. Labels follow the page
   language. Nothing here changes the WhatsApp route, which stays beside it. */
(function () {
  var MSGS = {
"en": {
"h": "Tell us your date",
"name": "Your name",
"contact": "Email or WhatsApp number",
"date": "Your date",
"people": "People",
"note": "Anything else (optional)",
"send": "Send",
"sending": "Sending...",
"ok": "Thank you. We have your details and we will reply within one working day.",
"err": "That did not send. Please message us on WhatsApp +20 127 822 0004.",
"fill": "Please add your name and an email or WhatsApp number.",
"wa": "or message us on WhatsApp"
},
"de": {
"h": "Sagen Sie uns Ihr Datum",
"name": "Ihr Name",
"contact": "E-Mail oder WhatsApp-Nummer",
"date": "Ihr Datum",
"people": "Personen",
"note": "Sonst noch etwas (optional)",
"send": "Senden",
"sending": "Wird gesendet...",
"ok": "Danke. Wir haben Ihre Angaben und antworten innerhalb eines Werktags.",
"err": "Das hat nicht geklappt. Schreiben Sie uns auf WhatsApp +20 127 822 0004.",
"fill": "Bitte Name und E-Mail oder WhatsApp-Nummer ergänzen.",
"wa": "oder schreiben Sie uns auf WhatsApp"
},
"fr": {
"h": "Dites-nous votre date",
"name": "Votre nom",
"contact": "E-mail ou numéro WhatsApp",
"date": "Votre date",
"people": "Personnes",
"note": "Autre chose (facultatif)",
"send": "Envoyer",
"sending": "Envoi...",
"ok": "Merci. Nous avons vos informations et nous répondons sous un jour ouvré.",
"err": "L'envoi n'a pas fonctionné. Écrivez-nous sur WhatsApp +20 127 822 0004.",
"fill": "Ajoutez votre nom et un e-mail ou un numéro WhatsApp.",
"wa": "ou écrivez-nous sur WhatsApp"
},
"es": {
"h": "Dinos tu fecha",
"name": "Tu nombre",
"contact": "Email o número de WhatsApp",
"date": "Tu fecha",
"people": "Personas",
"note": "Algo más (opcional)",
"send": "Enviar",
"sending": "Enviando...",
"ok": "Gracias. Ya tenemos tus datos y te respondemos en un día laborable.",
"err": "No se ha enviado. Escríbenos por WhatsApp +20 127 822 0004.",
"fill": "Añade tu nombre y un email o número de WhatsApp.",
"wa": "o escríbenos por WhatsApp"
},
"it": {
"h": "Dicci la tua data",
"name": "Il tuo nome",
"contact": "Email o numero WhatsApp",
"date": "La tua data",
"people": "Persone",
"note": "Altro (facoltativo)",
"send": "Invia",
"sending": "Invio...",
"ok": "Grazie. Abbiamo i tuoi dati e rispondiamo entro un giorno lavorativo.",
"err": "Non è partito. Scrivici su WhatsApp +20 127 822 0004.",
"fill": "Aggiungi il tuo nome e un email o numero WhatsApp.",
"wa": "oppure scrivici su WhatsApp"
},
"pt": {
"h": "Diz-nos a tua data",
"name": "O teu nome",
"contact": "Email ou número de WhatsApp",
"date": "A tua data",
"people": "Pessoas",
"note": "Mais alguma coisa (opcional)",
"send": "Enviar",
"sending": "A enviar...",
"ok": "Obrigado. Recebemos os teus dados e respondemos num dia útil.",
"err": "Não foi enviado. Escreve-nos no WhatsApp +20 127 822 0004.",
"fill": "Adiciona o teu nome e um email ou número de WhatsApp.",
"wa": "ou escreve-nos no WhatsApp"
},
"nl": {
"h": "Laat je datum weten",
"name": "Je naam",
"contact": "E-mail of WhatsApp-nummer",
"date": "Je datum",
"people": "Personen",
"note": "Nog iets (optioneel)",
"send": "Versturen",
"sending": "Versturen...",
"ok": "Bedankt. We hebben je gegevens en antwoorden binnen een werkdag.",
"err": "Dat is niet verstuurd. Stuur ons een bericht op WhatsApp +20 127 822 0004.",
"fill": "Vul je naam en een e-mail of WhatsApp-nummer in.",
"wa": "of stuur ons een bericht op WhatsApp"
},
"ar": {
"h": "قل لنا تاريخك",
"name": "اسمك",
"contact": "البريد الإلكتروني أو رقم واتساب",
"date": "تاريخك",
"people": "عدد الأشخاص",
"note": "أي شيء آخر (اختياري)",
"send": "إرسال",
"sending": "جارٍ الإرسال...",
"ok": "شكرًا. وصلتنا بياناتك وسنرد في خلال يوم عمل.",
"err": "لم يتم الإرسال. راسلنا على واتساب +20 127 822 0004.",
"fill": "اكتب اسمك وبريدك الإلكتروني أو رقم واتساب.",
"wa": "أو راسلنا على واتساب"
},
"ru": {
"h": "Напишите вашу дату",
"name": "Ваше имя",
"contact": "Эл. почта или номер WhatsApp",
"date": "Ваша дата",
"people": "Человек",
"note": "Что-то ещё (необязательно)",
"send": "Отправить",
"sending": "Отправляем...",
"ok": "Спасибо. Мы получили данные и ответим в течение рабочего дня.",
"err": "Не отправилось. Напишите нам в WhatsApp +20 127 822 0004.",
"fill": "Укажите имя и эл. почту или номер WhatsApp.",
"wa": "или напишите нам в WhatsApp"
},
"pl": {
"h": "Podaj swoją datę",
"name": "Twoje imię",
"contact": "E-mail lub numer WhatsApp",
"date": "Twoja data",
"people": "Liczba osób",
"note": "Coś jeszcze (opcjonalnie)",
"send": "Wyślij",
"sending": "Wysyłanie...",
"ok": "Dziękujemy. Mamy Twoje dane i odpowiemy w ciągu jednego dnia roboczego.",
"err": "Nie udało się wysłać. Napisz do nas na WhatsAppie +20 127 822 0004.",
"fill": "Podaj imię oraz e-mail lub numer WhatsApp.",
"wa": "albo napisz do nas na WhatsAppie"
},
"sv": {
"h": "Berätta ditt datum",
"name": "Ditt namn",
"contact": "E-post eller WhatsApp-nummer",
"date": "Ditt datum",
"people": "Personer",
"note": "Något annat (valfritt)",
"send": "Skicka",
"sending": "Skickar...",
"ok": "Tack. Vi har dina uppgifter och svarar inom en arbetsdag.",
"err": "Det gick inte att skicka. Skriv till oss på WhatsApp +20 127 822 0004.",
"fill": "Fyll i namn och e-post eller WhatsApp-nummer.",
"wa": "eller skriv till oss på WhatsApp"
},
"da": {
"h": "Fortæl os din dato",
"name": "Dit navn",
"contact": "E-mail eller WhatsApp-nummer",
"date": "Din dato",
"people": "Personer",
"note": "Andet (valgfrit)",
"send": "Send",
"sending": "Sender...",
"ok": "Tak. Vi har dine oplysninger og svarer inden for en arbejdsdag.",
"err": "Det blev ikke sendt. Skriv til os på WhatsApp +20 127 822 0004.",
"fill": "Skriv dit navn og en e-mail eller et WhatsApp-nummer.",
"wa": "eller skriv til os på WhatsApp"
},
"cs": {
"h": "Napište nám své datum",
"name": "Vaše jméno",
"contact": "E-mail nebo číslo WhatsApp",
"date": "Vaše datum",
"people": "Osoby",
"note": "Ještě něco (nepovinné)",
"send": "Odeslat",
"sending": "Odesíláme...",
"ok": "Děkujeme. Máme vaše údaje a ozveme se do jednoho pracovního dne.",
"err": "Nepodařilo se odeslat. Napište nám na WhatsApp +20 127 822 0004.",
"fill": "Doplňte jméno a e-mail nebo číslo WhatsApp.",
"wa": "nebo nám napište na WhatsApp"
},
"tr": {
"h": "Tarihinizi yazın",
"name": "Adınız",
"contact": "E-posta veya WhatsApp numarası",
"date": "Tarihiniz",
"people": "Kişi sayısı",
"note": "Başka bir şey (isteğe bağlı)",
"send": "Gönder",
"sending": "Gönderiliyor...",
"ok": "Teşekkürler. Bilgileriniz bize ulaştı, bir iş günü içinde yanıt veriyoruz.",
"err": "Gönderilemedi. WhatsApp’tan yazın: +20 127 822 0004.",
"fill": "Adınızı ve e-posta veya WhatsApp numaranızı ekleyin.",
"wa": "ya da WhatsApp’tan yazın"
},
"ja": {
"h": "ご希望の日付をお知らせください",
"name": "お名前",
"contact": "メールまたはWhatsApp番号",
"date": "ご希望の日付",
"people": "人数",
"note": "ご要望など（任意）",
"send": "送信",
"sending": "送信中...",
"ok": "ありがとうございます。内容を承りました。1営業日以内にご返信します。",
"err": "送信できませんでした。WhatsApp（+20 127 822 0004）でご連絡ください。",
"fill": "お名前と、メールまたはWhatsApp番号をご記入ください。",
"wa": "またはWhatsAppでご連絡ください"
},
"ko": {
"h": "원하시는 날짜를 알려주세요",
"name": "이름",
"contact": "이메일 또는 WhatsApp 번호",
"date": "원하시는 날짜",
"people": "인원",
"note": "추가 요청 (선택)",
"send": "보내기",
"sending": "보내는 중...",
"ok": "감사합니다. 내용을 받았고 영업일 기준 하루 안에 답변드립니다.",
"err": "전송되지 않았습니다. WhatsApp(+20 127 822 0004)으로 연락해 주세요.",
"fill": "이름과 이메일 또는 WhatsApp 번호를 입력해 주세요.",
"wa": "또는 WhatsApp으로 연락하기"
},
"zh": {
"h": "告诉我们您的日期",
"name": "您的姓名",
"contact": "邮箱或 WhatsApp 号码",
"date": "您的日期",
"people": "人数",
"note": "其他说明（可选）",
"send": "发送",
"sending": "正在发送...",
"ok": "谢谢，我们已收到您的信息，会在一个工作日内回复。",
"err": "发送失败，请在 WhatsApp 上联系我们：+20 127 822 0004。",
"fill": "请填写姓名，以及邮箱或 WhatsApp 号码。",
"wa": "或在 WhatsApp 上联系我们"
}
};
  var L = (document.documentElement.lang || 'en').slice(0, 2).toLowerCase();
  var T = MSGS[L] || MSGS.en;
  var f = document.getElementById('askForm');
  if (!f) return;
  var msg = document.getElementById('askMsg');
  var btn = f.querySelector('button[type=submit]');
  [].forEach.call(document.querySelectorAll('[data-enq]'), function (el) {
    var k = el.getAttribute('data-enq');
    if (T[k]) el.textContent = T[k];
  });
  function val(n) { var e = f.elements[n]; return e && e.value ? e.value.trim() : ''; }
  function say(text, cls) { if (!msg) return; msg.className = 'enq-msg' + (cls ? ' ' + cls : ''); msg.textContent = text; }
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    if (!val('name') || !val('contact')) { say(T.fill, 'bad'); return; }
    var contact = val('contact');
    var body = {
      name: val('name'), contact: contact,
      contact_type: contact.indexOf('@') > -1 ? 'email' : 'whatsapp',
      date: val('date'), people: val('people'), note: val('note'),
      page: location.pathname,
      tour: (document.body && document.body.getAttribute('data-trip-name')) || document.title
    };
    btn.disabled = true;
    say(T.sending, '');
    fetch('https://formspree.io/f/xpprwpvl', {
      method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
      body: JSON.stringify(body)
    }).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function () {
      try { var g = window.gtag || function () { (window.dataLayer = window.dataLayer || []).push(arguments); };
        g('event', 'generate_lead', { method: 'enquiry_form', page: location.pathname }); } catch (e) {}
      f.reset(); say(T.ok, 'ok');
    }).catch(function () { say(T.err, 'bad'); }).then(function () { btn.disabled = false; });
  });
})();
