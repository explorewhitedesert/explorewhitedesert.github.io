#!/usr/bin/env python3
"""Ensure every actual localized HTML page has the shared enquiry form.

Run from the repository root. The operation is idempotent. It preserves existing
forms, moves homepage #askForm blocks directly after #programmes, and inserts the
shared form before the page footer (or at the end of the content when no footer
exists). Redirect stubs and HTML verification files without a language are left
alone.
"""
from html.parser import HTMLParser
from pathlib import Path
import re

VERSION = '20261223a'
LANGS = {
    'en': dict(h='Plan your trip', name='Your name', date='Your date', people='People', phone='Phone', email='Your email (optional)', pickup='Pickup area in Cairo (optional)', notes='Anything else (optional)', send='Send enquiry'),
    'ar': dict(h='خطّط رحلتك', name='اسمك', date='تاريخك', people='عدد الأشخاص', phone='رقم التليفون', email='بريدك الإلكتروني (اختياري)', pickup='مكان التوصيل في القاهرة (اختياري)', notes='أي شيء آخر (اختياري)', send='ابعت الطلب'),
    'cs': dict(h='Naplánujte si cestu', name='Vaše jméno', date='Vaše datum', people='Osoby', phone='Telefon', email='Váš e-mail (nepovinné)', pickup='Místo vyzvednutí v Káhiře (nepovinné)', notes='Ještě něco (nepovinné)', send='Odeslat poptávku'),
    'da': dict(h='Planlæg din rejse', name='Dit navn', date='Din dato', people='Personer', phone='Telefon', email='Din e-mail (valgfrit)', pickup='Afhentningssted i Kairo (valgfrit)', notes='Andet (valgfrit)', send='Send forespørgsel'),
    'de': dict(h='Planen Sie Ihre Reise', name='Ihr Name', date='Ihr Datum', people='Personen', phone='Telefon', email='Ihre E-Mail (optional)', pickup='Abholort in Kairo (optional)', notes='Sonst noch etwas (optional)', send='Anfrage senden'),
    'es': dict(h='Planifica tu viaje', name='Tu nombre', date='Tu fecha', people='Personas', phone='Teléfono', email='Tu correo (opcional)', pickup='Lugar de recogida en El Cairo (opcional)', notes='Algo más (opcional)', send='Enviar consulta'),
    'fr': dict(h='Préparez votre voyage', name='Votre nom', date='Votre date', people='Personnes', phone='Téléphone', email='Votre e-mail (facultatif)', pickup='Lieu de prise en charge au Caire (facultatif)', notes='Autre chose (facultatif)', send='Envoyer la demande'),
    'id': dict(h='Rencanakan perjalanan Anda', name='Nama Anda', date='Tanggal perjalanan', people='Jumlah orang', phone='Nomor telepon', email='Email Anda (opsional)', pickup='Lokasi penjemputan di Kairo (opsional)', notes='Ada hal lain? (opsional)', send='Kirim pertanyaan'),
    'it': dict(h='Pianifica il tuo viaggio', name='Il tuo nome', date='La tua data', people='Persone', phone='Telefono', email='La tua email (facoltativa)', pickup='Luogo di prelievo al Cairo (facoltativo)', notes='Altro (facoltativo)', send='Invia richiesta'),
    'ja': dict(h='旅行を計画しましょう', name='お名前', date='ご希望日', people='人数', phone='電話番号', email='メールアドレス（任意）', pickup='カイロでの乗車場所（任意）', notes='ご要望など（任意）', send='問い合わせを送信'),
    'ko': dict(h='여행을 계획하세요', name='이름', date='날짜', people='인원', phone='전화번호', email='이메일 (선택)', pickup='카이로 픽업 장소 (선택)', notes='추가 요청 (선택)', send='문의 보내기'),
    'nl': dict(h='Plan je reis', name='Je naam', date='Je datum', people='Personen', phone='Telefoon', email='Je e-mail (optioneel)', pickup='Ophaalplek in Caïro (optioneel)', notes='Nog iets (optioneel)', send='Aanvraag versturen'),
    'no': dict(h='Planlegg turen din', name='Navnet ditt', date='Datoen din', people='Antall personer', phone='Telefonnummer', email='E-posten din (valgfritt)', pickup='Hentested i Kairo (valgfritt)', notes='Noe annet? (valgfritt)', send='Send forespørsel'),
    'pl': dict(h='Zaplanuj swoją podróż', name='Twoje imię', date='Twoja data', people='Liczba osób', phone='Telefon', email='Twój e-mail (opcjonalnie)', pickup='Miejsce odbioru w Kairze (opcjonalnie)', notes='Coś jeszcze (opcjonalnie)', send='Wyślij zapytanie'),
    'pt': dict(h='Planeia a tua viagem', name='O teu nome', date='A tua data', people='Pessoas', phone='Telefone', email='O teu email (opcional)', pickup='Local de recolha no Cairo (opcional)', notes='Mais alguma coisa? (opcional)', send='Enviar pedido'),
    'ru': dict(h='Спланируйте поездку', name='Ваше имя', date='Ваша дата', people='Человек', phone='Телефон', email='Ваша почта (необязательно)', pickup='Место встречи в Каире (необязательно)', notes='Что-то ещё (необязательно)', send='Отправить заявку'),
    'sv': dict(h='Planera din resa', name='Ditt namn', date='Ditt datum', people='Personer', phone='Telefon', email='Din e-post (valfritt)', pickup='Upphämtningsplats i Kairo (valfritt)', notes='Något annat? (valfritt)', send='Skicka förfrågan'),
    'tr': dict(h='Gezinizi planlayın', name='Adınız', date='Tarihiniz', people='Kişi sayısı', phone='Telefon', email='E-postanız (isteğe bağlı)', pickup='Kahire’de alınma yeri (isteğe bağlı)', notes='Başka bir şey? (isteğe bağlı)', send='Talep gönder'),
    'zh': dict(h='规划您的行程', name='姓名', date='日期', people='人数', phone='电话', email='您的邮箱（选填）', pickup='开罗接送地点（选填）', notes='其他说明（选填）', send='发送咨询'),
}

VOID = {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}

class Ranges(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=False)
        self.text = text
        self.lines = [0]
        for m in re.finditer('\n', text): self.lines.append(m.end())
        self.stack = []
        self.ranges = {}
        self.feed(text)
    def pos(self):
        line, col = self.getpos()
        return self.lines[line-1] + col
    def handle_starttag(self, tag, attrs):
        start = self.pos()
        raw = self.get_starttag_text() or ''
        d = dict(attrs)
        if tag not in VOID:
            self.stack.append((tag, d.get('id'), start))
        elif d.get('id'):
            self.ranges[d['id']] = (start, start + len(raw))
    def handle_startendtag(self, tag, attrs):
        start = self.pos(); raw = self.get_starttag_text() or ''
        d = dict(attrs)
        if d.get('id'): self.ranges[d['id']] = (start, start + len(raw))
    def handle_endtag(self, tag):
        end = self.pos() + len('</%s>' % tag)
        for i in range(len(self.stack)-1, -1, -1):
            if self.stack[i][0] == tag:
                opened = self.stack[i:]
                self.stack = self.stack[:i]
                for _, eid, start in opened:
                    if eid: self.ranges[eid] = (start, end)
                break

def insert_before_closing(text, tag, fragment):
    m = re.search(r'</%s\s*>' % re.escape(tag), text, re.I)
    if not m: return text, False
    return text[:m.start()] + fragment + '\n' + text[m.start():], True

def form_block(lang):
    t = LANGS.get(lang, LANGS['en'])
    return '''<div class="enq enq-sitewide">
<h2 class="enq-h" data-enq="h">%s</h2>
<form id="askForm" class="enq-form" novalidate>
<label><span data-enq="name">%s</span><input name="name" type="text" autocomplete="name" required></label>
<label><span data-enq="phone">%s</span><input name="phone" type="tel" inputmode="tel" autocomplete="tel" required></label>
<label><span data-enq="date">%s</span><input name="date" type="date"></label>
<label><span data-enq="people">%s</span><select name="people"><option>1</option><option selected>2</option><option>3</option><option>4</option><option>5</option><option>6</option><option>7</option><option>8</option><option>9</option><option>10</option></select></label>
<label><span data-enq="email">%s</span><input name="email" type="email" autocomplete="email"></label>
<label><span data-enq="pickup">%s</span><input name="pickup" type="text" autocomplete="address-level2"></label>
<label class="enq-wide"><span data-enq="notes">%s</span><input name="notes" type="text"></label>
<div class="enq-actions"><button type="submit" data-enq="send">%s</button></div>
<p class="enq-msg" aria-live="polite"></p>
</form>
</div>
''' % (t['h'],t['name'],t['phone'],t['date'],t['people'],t['email'],t['pickup'],t['notes'],t['send'])

def language(text):
    m = re.search(r'<html\b[^>]*\blang=["\']([^"\']+)', text, re.I)
    return (m.group(1).split('-')[0].lower() if m else '')

def is_redirect(text):
    return bool(re.search(r'<meta\b[^>]*http-equiv=["\']refresh', text, re.I) and
                re.search(r'<meta\b[^>]*name=["\']robots["\'][^>]*content=["\'][^"\']*noindex', text, re.I))

def section_end(text, sid):
    m = re.search(r'<section\b[^>]*\bid=["\']%s["\'][^>]*>' % re.escape(sid), text, re.I)
    if not m: return None
    depth = 1
    for tok in re.finditer(r'<section\b[^>]*>|</section\s*>', text[m.end():], re.I):
        if tok.group(0).lower().startswith('</section'): depth -= 1
        else: depth += 1
        if depth == 0: return m.end() + tok.end()
    return None

def destination(text):
    m = re.search(r'<footer\b', text, re.I)
    if m: return m.start()
    m = re.search(r'</main\s*>', text, re.I)
    if m: return m.end()
    m = re.search(r'</body\s*>', text, re.I)
    return m.start() if m else len(text)

def update_page(path, dry_run=False):
    text = path.read_text(encoding='utf-8', errors='replace')
    lang = language(text)
    if not lang or is_redirect(text): return 'skip-nonpage'
    orig = text
    ids = Ranges(text).ranges
    has_form = bool(re.search(r'<form\b[^>]*\bid=["\'](?:askForm|heroAsk)["\']', text, re.I))
    home = path.name == 'index.html' and (path.parent == Path('.') or path.parent.name in LANGS)
    if home and re.search(r'<form\b[^>]*\bid=["\']askForm["\']', text, re.I):
        end = section_end(text, 'programmes')
        r = Ranges(text).ranges
        block_range = r.get('enq') or r.get('askForm')
        if end is not None and block_range and (block_range[0] < end or block_range[0] - end > 100):
            a,b = block_range
            moved = text[a:b]
            if not re.search(r'class=["\'][^"\']*enq-sitewide', moved):
                text = text[:a] + text[b:]
                end = section_end(text, 'programmes')
                if end is not None:
                    text = text[:end] + '\n' + moved + '\n' + text[end:]
    if not has_form:
        # Use existing page structure: after a homepage programme grid, otherwise before its footer.
        if home and section_end(text, 'programmes') is not None:
            at = section_end(text, 'programmes')
        else:
            at = destination(text)
        text = text[:at] + '\n' + form_block(lang) + text[at:]
        # All localized pages share these existing site assets; no new CSS is added.
        if not re.search(r'<link\b[^>]*href=["\'][^"\']*enq-form\.css', text, re.I):
            link = '<link rel="stylesheet" href="/css/enq-form.css?v=%s">\n' % VERSION
            if re.search(r'</head\s*>', text, re.I): text, _ = insert_before_closing(text, 'head', link)
        if not re.search(r'<script\b[^>]*src=["\'][^"\']*enquiry-form\.js', text, re.I):
            script = '<script src="/js/enquiry-form.js?v=%s" defer></script>\n' % VERSION
            text, _ = insert_before_closing(text, 'body', script)
    # Ensure pages with an existing visible form use the current handler; four hero-only pages had none.
    if re.search(r'<form\b[^>]*\bid=["\'](?:askForm|heroAsk)["\']', text, re.I):
        text = re.sub(r'(/js/enquiry-form\.js\?v=)[^"\']+', r'\g<1>'+VERSION, text)
        if not re.search(r'<script\b[^>]*src=["\'][^"\']*enquiry-form\.js', text, re.I):
            text, _ = insert_before_closing(text, 'body', '<script src="/js/enquiry-form.js?v=%s" defer></script>\n' % VERSION)
    text = re.sub(r'(/css/layout\.css\?v=)[^"\']+', r'\g<1>'+VERSION, text)
    text = re.sub(r'(/css/enq-form\.css\?v=)[^"\']+', r'\g<1>'+VERSION, text)
    changed = text != orig
    if changed and not dry_run: path.write_text(text, encoding='utf-8')
    return 'changed' if changed else ('already-complete' if has_form else 'unchanged')

def main():
    changed = {}
    skip = 0
    for p in sorted(Path('.').rglob('*.html')):
        if '.git' in p.parts: continue
        result = update_page(p)
        if result == 'changed': changed[p.as_posix()] = result
        elif result == 'skip-nonpage': skip += 1
    print('changed pages:', len(changed))
    print('redirect/verification files skipped:', skip)
    for p in changed: print(p)

if __name__ == '__main__': main()
