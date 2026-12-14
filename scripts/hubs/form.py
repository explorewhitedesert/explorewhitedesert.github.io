# -*- coding: utf-8 -*-
"""One enquiry form, on /book/ and on every tour page, in every language.

It takes a name, an email or WhatsApp number, a date, a party size and a note,
and posts to the same Formspree endpoint /book/ already used, so a visitor who
will not open WhatsApp still leaves contact details. No new backend.

Run from the repo root: python3 scripts/hubs/form.py
"""
import glob, io, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

M = {
 'en': dict(h='Tell us your date', name='Your name', contact='Email or WhatsApp number',
            date='Your date', people='People', note='Anything else (optional)', send='Send',
            sending='Sending...', ok='Thank you. We have your details and we will reply within one working day.',
            err='That did not send. Please message us on WhatsApp +20 127 822 0004.',
            fill='Please add your name and an email or WhatsApp number.', wa='or message us on WhatsApp'),
 'de': dict(h='Sagen Sie uns Ihr Datum', name='Ihr Name', contact='E-Mail oder WhatsApp-Nummer',
            date='Ihr Datum', people='Personen', note='Sonst noch etwas (optional)', send='Senden',
            sending='Wird gesendet...', ok='Danke. Wir haben Ihre Angaben und antworten innerhalb eines Werktags.',
            err='Das hat nicht geklappt. Schreiben Sie uns auf WhatsApp +20 127 822 0004.',
            fill='Bitte Name und E-Mail oder WhatsApp-Nummer ergänzen.', wa='oder schreiben Sie uns auf WhatsApp'),
 'fr': dict(h='Dites-nous votre date', name='Votre nom', contact='E-mail ou numéro WhatsApp',
            date='Votre date', people='Personnes', note='Autre chose (facultatif)', send='Envoyer',
            sending='Envoi...', ok='Merci. Nous avons vos informations et nous répondons sous un jour ouvré.',
            err="L'envoi n'a pas fonctionné. Écrivez-nous sur WhatsApp +20 127 822 0004.",
            fill='Ajoutez votre nom et un e-mail ou un numéro WhatsApp.', wa='ou écrivez-nous sur WhatsApp'),
 'es': dict(h='Dinos tu fecha', name='Tu nombre', contact='Email o número de WhatsApp',
            date='Tu fecha', people='Personas', note='Algo más (opcional)', send='Enviar',
            sending='Enviando...', ok='Gracias. Ya tenemos tus datos y te respondemos en un día laborable.',
            err='No se ha enviado. Escríbenos por WhatsApp +20 127 822 0004.',
            fill='Añade tu nombre y un email o número de WhatsApp.', wa='o escríbenos por WhatsApp'),
 'it': dict(h='Dicci la tua data', name='Il tuo nome', contact='Email o numero WhatsApp',
            date='La tua data', people='Persone', note='Altro (facoltativo)', send='Invia',
            sending='Invio...', ok='Grazie. Abbiamo i tuoi dati e rispondiamo entro un giorno lavorativo.',
            err='Non è partito. Scrivici su WhatsApp +20 127 822 0004.',
            fill='Aggiungi il tuo nome e un email o numero WhatsApp.', wa='oppure scrivici su WhatsApp'),
 'pt': dict(h='Diz-nos a tua data', name='O teu nome', contact='Email ou número de WhatsApp',
            date='A tua data', people='Pessoas', note='Mais alguma coisa (opcional)', send='Enviar',
            sending='A enviar...', ok='Obrigado. Recebemos os teus dados e respondemos num dia útil.',
            err='Não foi enviado. Escreve-nos no WhatsApp +20 127 822 0004.',
            fill='Adiciona o teu nome e um email ou número de WhatsApp.', wa='ou escreve-nos no WhatsApp'),
 'nl': dict(h='Laat je datum weten', name='Je naam', contact='E-mail of WhatsApp-nummer',
            date='Je datum', people='Personen', note='Nog iets (optioneel)', send='Versturen',
            sending='Versturen...', ok='Bedankt. We hebben je gegevens en antwoorden binnen een werkdag.',
            err='Dat is niet verstuurd. Stuur ons een bericht op WhatsApp +20 127 822 0004.',
            fill='Vul je naam en een e-mail of WhatsApp-nummer in.', wa='of stuur ons een bericht op WhatsApp'),
 'ar': dict(h='قل لنا تاريخك', name='اسمك', contact='البريد الإلكتروني أو رقم واتساب',
            date='تاريخك', people='عدد الأشخاص', note='أي شيء آخر (اختياري)', send='إرسال',
            sending='جارٍ الإرسال...', ok='شكرًا. وصلتنا بياناتك وسنرد في خلال يوم عمل.',
            err='لم يتم الإرسال. راسلنا على واتساب +20 127 822 0004.',
            fill='اكتب اسمك وبريدك الإلكتروني أو رقم واتساب.', wa='أو راسلنا على واتساب'),
 'ru': dict(h='Напишите вашу дату', name='Ваше имя', contact='Эл. почта или номер WhatsApp',
            date='Ваша дата', people='Человек', note='Что-то ещё (необязательно)', send='Отправить',
            sending='Отправляем...', ok='Спасибо. Мы получили данные и ответим в течение рабочего дня.',
            err='Не отправилось. Напишите нам в WhatsApp +20 127 822 0004.',
            fill='Укажите имя и эл. почту или номер WhatsApp.', wa='или напишите нам в WhatsApp'),
 'pl': dict(h='Podaj swoją datę', name='Twoje imię', contact='E-mail lub numer WhatsApp',
            date='Twoja data', people='Liczba osób', note='Coś jeszcze (opcjonalnie)', send='Wyślij',
            sending='Wysyłanie...', ok='Dziękujemy. Mamy Twoje dane i odpowiemy w ciągu jednego dnia roboczego.',
            err='Nie udało się wysłać. Napisz do nas na WhatsAppie +20 127 822 0004.',
            fill='Podaj imię oraz e-mail lub numer WhatsApp.', wa='albo napisz do nas na WhatsAppie'),
 'sv': dict(h='Berätta ditt datum', name='Ditt namn', contact='E-post eller WhatsApp-nummer',
            date='Ditt datum', people='Personer', note='Något annat (valfritt)', send='Skicka',
            sending='Skickar...', ok='Tack. Vi har dina uppgifter och svarar inom en arbetsdag.',
            err='Det gick inte att skicka. Skriv till oss på WhatsApp +20 127 822 0004.',
            fill='Fyll i namn och e-post eller WhatsApp-nummer.', wa='eller skriv till oss på WhatsApp'),
 'da': dict(h='Fortæl os din dato', name='Dit navn', contact='E-mail eller WhatsApp-nummer',
            date='Din dato', people='Personer', note='Andet (valgfrit)', send='Send',
            sending='Sender...', ok='Tak. Vi har dine oplysninger og svarer inden for en arbejdsdag.',
            err='Det blev ikke sendt. Skriv til os på WhatsApp +20 127 822 0004.',
            fill='Skriv dit navn og en e-mail eller et WhatsApp-nummer.', wa='eller skriv til os på WhatsApp'),
 'cs': dict(h='Napište nám své datum', name='Vaše jméno', contact='E-mail nebo číslo WhatsApp',
            date='Vaše datum', people='Osoby', note='Ještě něco (nepovinné)', send='Odeslat',
            sending='Odesíláme...', ok='Děkujeme. Máme vaše údaje a ozveme se do jednoho pracovního dne.',
            err='Nepodařilo se odeslat. Napište nám na WhatsApp +20 127 822 0004.',
            fill='Doplňte jméno a e-mail nebo číslo WhatsApp.', wa='nebo nám napište na WhatsApp'),
 'tr': dict(h='Tarihinizi yazın', name='Adınız', contact='E-posta veya WhatsApp numarası',
            date='Tarihiniz', people='Kişi sayısı', note='Başka bir şey (isteğe bağlı)', send='Gönder',
            sending='Gönderiliyor...', ok='Teşekkürler. Bilgileriniz bize ulaştı, bir iş günü içinde yanıt veriyoruz.',
            err='Gönderilemedi. WhatsApp’tan yazın: +20 127 822 0004.',
            fill='Adınızı ve e-posta veya WhatsApp numaranızı ekleyin.', wa='ya da WhatsApp’tan yazın'),
 'ja': dict(h='ご希望の日付をお知らせください', name='お名前', contact='メールまたはWhatsApp番号',
            date='ご希望の日付', people='人数', note='ご要望など（任意）', send='送信',
            sending='送信中...', ok='ありがとうございます。内容を承りました。1営業日以内にご返信します。',
            err='送信できませんでした。WhatsApp（+20 127 822 0004）でご連絡ください。',
            fill='お名前と、メールまたはWhatsApp番号をご記入ください。', wa='またはWhatsAppでご連絡ください'),
 'ko': dict(h='원하시는 날짜를 알려주세요', name='이름', contact='이메일 또는 WhatsApp 번호',
            date='원하시는 날짜', people='인원', note='추가 요청 (선택)', send='보내기',
            sending='보내는 중...', ok='감사합니다. 내용을 받았고 영업일 기준 하루 안에 답변드립니다.',
            err='전송되지 않았습니다. WhatsApp(+20 127 822 0004)으로 연락해 주세요.',
            fill='이름과 이메일 또는 WhatsApp 번호를 입력해 주세요.', wa='또는 WhatsApp으로 연락하기'),
 'zh': dict(h='告诉我们您的日期', name='您的姓名', contact='邮箱或 WhatsApp 号码',
            date='您的日期', people='人数', note='其他说明（可选）', send='发送',
            sending='正在发送...', ok='谢谢，我们已收到您的信息，会在一个工作日内回复。',
            err='发送失败，请在 WhatsApp 上联系我们：+20 127 822 0004。',
            fill='请填写姓名，以及邮箱或 WhatsApp 号码。', wa='或在 WhatsApp 上联系我们'),
}

CSS = """<style id="enq-css">
.enq{background:#fffdf9;border:1px solid rgba(23,19,15,.14);border-radius:18px;padding:22px 20px;margin:34px 0 10px;box-shadow:0 2px 12px rgba(0,0,0,.05)}
.enq h2.enq-h{font-size:clamp(1.2rem,2.4vw,1.5rem);margin:0 0 14px;font-weight:600}
.enq-form{display:flex;flex-wrap:wrap;gap:12px}
.enq-form label{display:flex;flex-direction:column;gap:5px;flex:1 1 220px;font-size:.82rem;font-weight:700;letter-spacing:.02em;color:#5b5245}
.enq-form .enq-wide{flex:1 1 100%}
.enq-form input,.enq-form select{font:inherit;font-size:.98rem;color:#17130f;background:#fbf7f0;border:1px solid rgba(23,19,15,.2);border-radius:10px;padding:11px 12px;min-height:46px;width:100%}
.enq-form input:focus,.enq-form select:focus{outline:2px solid #b8501c;outline-offset:1px}
.enq-actions{flex:1 1 100%;display:flex;flex-wrap:wrap;align-items:center;gap:14px;margin-top:4px}
.enq-actions button{font:inherit;font-weight:800;font-size:1rem;background:#198844;color:#fff;border:0;border-radius:999px;padding:14px 30px;cursor:pointer;min-height:48px}
.enq-actions button[disabled]{opacity:.6;cursor:default}
.enq-wa{font-weight:700;color:#b8501c;text-decoration:none}
.enq-msg{margin:0;font-size:.9rem;color:#5b5245;flex:1 1 100%}
.enq-msg.ok{color:#198844}
.enq-msg.bad{color:#b3261e}
@media(max-width:560px){.enq-form label{flex:1 1 100%}.enq-actions button{width:100%}}
</style>"""

FORM = """<div class="enq" id="enq">%s
<h2 class="enq-h" data-enq="h">Tell us your date</h2>
<form id="askForm" class="enq-form" novalidate>
<label><span data-enq="name">Your name</span><input name="name" type="text" autocomplete="name" required></label>
<label><span data-enq="contact">Email or WhatsApp number</span><input name="contact" type="text" autocomplete="email" required></label>
<label><span data-enq="date">Your date</span><input name="date" type="date"></label>
<label><span data-enq="people">People</span><select name="people"><option>1</option><option selected>2</option><option>3</option><option>4</option><option>5</option><option>6</option><option>7</option><option>8</option><option>9</option><option>10</option></select></label>
<label class="enq-wide"><span data-enq="note">Anything else (optional)</span><input name="note" type="text"></label>
<div class="enq-actions"><button type="submit" data-enq="send">Send</button><a class="enq-wa" href="%s" rel="noopener"><span data-enq="wa">or message us on WhatsApp</span></a></div>
<p class="enq-msg" id="askMsg" aria-live="polite"></p>
</form>
</div>
<script src="/js/enquiry-form.js?v=20261214a" defer></script>"""

JS = """/* Enquiry form: name, email or WhatsApp, date, party size, note.
   Posts to the same Formspree form /book/ already used. Labels follow the page
   language. Nothing here changes the WhatsApp route, which stays beside it. */
(function () {
  var MSGS = %s;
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
"""


def read(p):
    with io.open(os.path.join(ROOT, p), encoding='utf-8') as fh:
        return fh.read()


def write(p, s):
    with io.open(os.path.join(ROOT, p), 'w', encoding='utf-8') as fh:
        fh.write(s)


def sticky_wa(src):
    i = src.find('<div class="sticky"')
    if i < 0:
        return 'https://wa.me/201278220004'
    m = re.search(r'href="(https://wa\.me/201278220004[^"]*)"', src[i:i + 2000])
    return m.group(1) if m else 'https://wa.me/201278220004'


def block(src):
    return FORM % (CSS, sticky_wa(src))


def main():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import build as B
    import cards
    write('js/enquiry-form.js', JS % json.dumps(M, ensure_ascii=False, indent=0))
    tour_en = [t[1] for t in cards.TRIPS] + ['/white-desert-honeymoon/', '/white-desert-photography-tour/',
                                             '/white-desert-stargazing/', '/white-desert-private-tour/']
    targets = set()
    for path in tour_en:
        amap = B.altmap(path)
        for u in amap.values():
            targets.add(u.strip('/') + '/index.html')
        targets.add(path.strip('/') + '/index.html')
    changed, skipped = 0, []
    for p in sorted(targets):
        if not os.path.exists(os.path.join(ROOT, p)):
            skipped.append(p)
            continue
        src = read(p)
        if 'id="enq"' in src or '<div class="sticky"' not in src:
            skipped.append(p)
            continue
        write(p, src.replace('<div class="sticky"', block(src) + '\n<div class="sticky"', 1))
        changed += 1
    bsrc = read('book/index.html')
    if 'id="enq"' in bsrc:
        print('book page already has the form: skipped')
        print('tour pages with the form:', changed)
        return
    a = bsrc.find('<form id="askForm"')
    if a < 0:
        raise SystemExit('book/index.html: no askForm found')
    end = bsrc.find('</script>', a)
    if end < 0:
        raise SystemExit('book/index.html: no script after askForm')
    write('book/index.html', bsrc[:a] + block(bsrc) + bsrc[end + len('</script>'):])
    print('tour pages with the form:', changed)
    print('skipped:', skipped)
    print('book page rewritten: yes')


if __name__ == '__main__':
    main()
