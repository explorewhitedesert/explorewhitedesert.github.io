#!/usr/bin/env python3
"""Rewrite English WhatsApp prefilled messages on non-English pages into the page's own language.

Scope: every <lang>/**/index.html with a wa.me/201278220004?text=... link whose decoded text is
English. The per-language template is the one already used by that language's pages, so no new
translation is invented. The page title used in the message is taken from a link on the same page
that is already localised; if the page has none, from its <title> (site suffix stripped).

Idempotent: only English links are touched. Run with --apply to write, without it to preview.

    python3 scripts/localize_whatsapp_text.py            # preview, prints a change list
    python3 scripts/localize_whatsapp_text.py --apply    # write
"""
import argparse, glob, json, os, re, sys
from urllib.parse import quote, unquote_plus

LANGS = "cs da de es fr id it ja ko nl pl pt ru sv tr zh ar".split()

# The dominant message already in use in each language: {T} is the page title.
WITH_TITLE = {
    "cs": "Dobrý den! Četl jsem stránku „{T}“ na explorewhitedesert.com a chci se zeptat na termíny a cenu.",
    "da": "Hej! Jeg læste siden „{T}“ på explorewhitedesert.com og vil gerne spørge om datoer og pris.",
    "de": "Hallo! Ich habe die Seite „{T}“ auf explorewhitedesert.com gelesen und möchte nach Terminen und Preis fragen.",
    "es": "¡Hola! He leído la página «{T}» en explorewhitedesert.com y quiero preguntar por fechas y precio.",
    "fr": "Bonjour ! J'ai lu la page « {T} » sur explorewhitedesert.com et je voudrais demander les dates et le prix.",
    "id": "Halo! Saya membaca halaman „{T}“ di explorewhitedesert.com dan ingin menanyakan tanggal dan harganya.",
    "it": "Ciao! Ho letto la pagina «{T}» su explorewhitedesert.com e vorrei chiedere date e prezzo.",
    "ja": "こんにちは。explorewhitedesert.comの「{T}」を読みました。日程と料金について伺いたいです。",
    "ko": "안녕하세요. explorewhitedesert.com의 「{T}」 페이지를 읽었습니다. 날짜와 가격을 문의하고 싶습니다.",
    "nl": "Hallo! Ik las de pagina „{T}“ op explorewhitedesert.com en wil graag vragen naar data en prijs.",
    "pl": "Dzień dobry! Przeczytałem stronę „{T}“ na explorewhitedesert.com i chcę zapytać o terminy i cenę.",
    "pt": "Olá! Li a página «{T}» em explorewhitedesert.com e gostaria de perguntar sobre datas e preço.",
    "ru": "Здравствуйте! Я прочитал страницу «{T}» на explorewhitedesert.com и хочу спросить о датах и цене.",
    "sv": "Hej! Jag läste sidan ”{T}” på explorewhitedesert.com och vill fråga om datum och pris.",
    "tr": "Merhaba! explorewhitedesert.com sitesindeki “{T}” sayfasını okudum; tarihler ve fiyat hakkında bilgi almak istiyorum.",
    "zh": "你好！我看了 explorewhitedesert.com 上的「{T}」，想咨询日期和价格。",
    "ar": "مرحبًا! قرأت صفحة «{T}» على explorewhitedesert.com وأرغب في الاستفسار عن التواريخ والسعر.",
}

# Short message for links that carry no page title (header, booking block).
GENERIC = {
    "cs": "Dobrý den! Chtěl bych se zeptat na termíny a cenu zájezdu do Bílé pouště.",
    "da": "Hej! Jeg vil gerne spørge om datoer og pris på turen til Den Hvide Ørken.",
    "de": "Hallo! Ich möchte nach Terminen und Preis für die Weiße Wüste fragen.",
    "es": "¡Hola! Quiero preguntar por fechas y precio del viaje al Desierto Blanco.",
    "fr": "Bonjour ! Je voudrais demander les dates et le prix du voyage dans le Désert Blanc.",
    "id": "Halo! Saya ingin menanyakan tanggal dan harga tur White Desert.",
    "it": "Ciao! Vorrei chiedere date e prezzo del viaggio nel Deserto Bianco.",
    "ja": "こんにちは。白砂漠ツアーの日程と料金について伺いたいです。",
    "ko": "안녕하세요. 화이트 데저트 투어의 날짜와 가격을 문의하고 싶습니다.",
    "nl": "Hallo! Ik wil graag de data en de prijs van de Witte Woestijn-tour vragen.",
    "pl": "Dzień dobry! Chciałbym zapytać o terminy i cenę wycieczki na Białą Pustynię.",
    "pt": "Olá! Gostaria de perguntar as datas e o preço da viagem ao Deserto Branco.",
    "ru": "Здравствуйте! Хочу узнать о датах и цене поездки в Белую пустыню.",
    "sv": "Hej! Jag vill fråga om datum och pris för resan till Vita öknen.",
    "tr": "Merhaba! Beyaz Çöl turunun tarihleri ve fiyatı hakkında bilgi almak istiyorum.",
    "zh": "你好！我想咨询白沙漠行程的日期和价格。",
    "ar": "مرحبًا! أود أن أسأل عن المواعيد والسعر لرحلة الصحراء البيضاء.",
}

LINK = re.compile(r'wa\.me/201278220004\?text=([^&"]+)')
H1 = re.compile(r'<h1[^>]*>([^<]{3,200})')
TITLE_TAG = re.compile(r'<title>([^<]*)')
TITLE_SUFFIX = re.compile(r'\s*[—|–-]\s*Explore White Desert\s*$')


def is_english(text):
    return text.startswith("Hello") or "I was reading" in text or "I would like to ask about dates" in text


def local_title(body, lang):
    """The page's own name in its own language: its <title> without the site suffix, else its <h1>."""
    m = TITLE_TAG.search(body)
    if m:
        title = TITLE_SUFFIX.sub("", m.group(1)).strip()
        if title and len(title) <= 70:
            return title
    h1s = [x.strip() for x in H1.findall(body) if len(x.strip()) >= 15]
    if h1s:
        return max(h1s, key=len)
    m = TITLE_TAG.search(body)
    if m and m.group(1).strip():
        return TITLE_SUFFIX.sub("", m.group(1)).strip()
    tpl = WITH_TITLE[lang]
    rx = re.compile(re.escape(tpl).replace(re.escape("{T}"), "(.*?)"))
    for m in LINK.finditer(body):
        hit = rx.search(unquote_plus(m.group(1)))
        if hit:
            return hit.group(1)
    return None


def shorten(title, limit=70):
    title = title.strip().rstrip(".。")
    return title if len(title) <= limit else title[:limit - 1].rstrip() + "…"


def rewrite(body, lang):
    title = None
    changes = []

    def repl(m):
        nonlocal title
        decoded = unquote_plus(m.group(1))
        if not is_english(decoded):
            return m.group(0)
        if "I would like to ask about dates" in decoded and "I was reading" not in decoded:
            new = GENERIC[lang]
        else:
            if title is None:
                title = local_title(body, lang) or ""
            new = WITH_TITLE[lang].format(T=shorten(title)) if title else GENERIC[lang]
        changes.append((decoded, new))
        return "wa.me/201278220004?text=" + quote(new, safe="")

    new_body = LINK.sub(repl, body)
    return new_body, changes


def line_of(body, needle):
    return body[:body.find(needle)].count("\n") + 1 if needle in body else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.getcwd())
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    report = []
    for lang in LANGS:
        for path in sorted(glob.glob(os.path.join(args.root, lang, "**", "index.html"), recursive=True)):
            body = open(path, encoding="utf-8").read()
            if "wa.me/201278220004?text=" not in body or 'http-equiv="refresh"' in body:
                continue
            new_body, changes = rewrite(body, lang)
            if not changes:
                continue
            report.append({
                "file": os.path.relpath(path, args.root),
                "lang": lang,
                "line": line_of(body, changes[0][0][:30]) or line_of(body, "wa.me/201278220004"),
                "links": len(changes),
                "sample_before": changes[0][0],
                "sample_after": changes[0][1],
            })
            if args.apply:
                open(path, "w", encoding="utf-8").write(new_body)
    total = sum(r["links"] for r in report)
    print(json.dumps({"pages": len(report), "links": total, "applied": args.apply, "changes": report},
                     ensure_ascii=False, indent=1))


if __name__ == "__main__":
    sys.exit(main())
