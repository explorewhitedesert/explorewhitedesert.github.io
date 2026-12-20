#!/usr/bin/env python3
"""Show each market page's own currency next to the dollar price it already shows.

Scope: the 5 tour pages in each non-English language (80 pages, 80 price spans). The dollar price
stays exactly as it is; a small, clearly approximate local price is added inside the same span,
marked with class="ewd-local-price" and data-usd so a later run replaces it instead of stacking.

Rates: exchangerate-api (open.er-api.com), USD base, snapshot 2026-12-18 00:02 UTC.
Update RATES_AS_OF and RATES together when you re-run; nothing else in the script needs touching.

    python3 scripts/add_local_currency.py            # preview, prints a change list
    python3 scripts/add_local_currency.py --apply    # write
"""
import argparse, glob, json, os, re, sys

RATES_AS_OF = "2026-12-18"
RATES = {  # USD -> local, open.er-api.com snapshot 2026-12-18 00:02 UTC
    "CZK": 22.860732, "DKK": 6.979619, "EUR": 0.93337, "PLN": 4.153996,
    "RUB": 83.315541, "SEK": 10.558634, "TRY": 51.387427, "JPY": 161.557492,
    "KRW": 1342.947997, "CNY": 6.713024, "EGP": 54.156937,
}

# lang: (currency, rounding step, thousands separator, template around the number)
CURRENCY = {
    "cs": ("CZK", 100, "\u00a0", "(cca {v}\u00a0Kč)"),
    "da": ("DKK", 10, ".", "(ca.\u00a0{v}\u00a0kr.)"),
    "de": ("EUR", 5, ".", "(ca.\u00a0{v}\u00a0€)"),
    "es": ("EUR", 5, ".", "(unos {v}\u00a0€)"),
    "fr": ("EUR", 5, "\u00a0", "(env.\u00a0{v}\u00a0€)"),
    "it": ("EUR", 5, ".", "(circa {v}\u00a0€)"),
    "nl": ("EUR", 5, ".", "(ca.\u00a0€{v})"),
    "pl": ("PLN", 10, "\u00a0", "(ok.\u00a0{v}\u00a0zł)"),
    "pt": ("EUR", 5, ".", "(cerca de {v}\u00a0€)"),
    "ru": ("RUB", 100, "\u00a0", "(около {v}\u00a0₽)"),
    "sv": ("SEK", 10, "\u00a0", "(ca\u00a0{v}\u00a0kr)"),
    "tr": ("TRY", 50, ".", "(yaklaşık\u00a0{v}\u00a0₺)"),
    "ja": ("JPY", 100, ",", "（約{v}円）"),
    "ko": ("KRW", 1000, ",", "(약\u00a0{v}원)"),
    "zh": ("CNY", 10, ",", "（约{v}元）"),
    "ar": ("EGP", 50, ",", "(نحو\u00a0{v}\u00a0ج.م)"),
}

SPAN = re.compile(r'(letter-spacing:-\.01em">)([^<]{0,40}?)(<span class="ewd-local-price".*?</span>)?(</span>)')
STYLE = 'font-size:.95rem;font-weight:600;color:#5b5245;white-space:nowrap'


def local_price(lang, usd):
    code, step, sep, tpl = CURRENCY[lang]
    value = int(round(usd * RATES[code] / step) * step)
    text = f"{value:,}".replace(",", sep)
    return tpl.format(v=text)


def line_of(body, needle):
    return body[:body.find(needle)].count("\n") + 1 if needle in body else None


def rewrite(body, lang):
    changes = []

    def repl(m):
        head, label, _old, tail = m.groups()
        usd_m = re.search(r'(\d{3})', label)
        if not usd_m:
            return m.group(0)
        usd = int(usd_m.group(1))
        paren = local_price(lang, usd)
        new_span = (f'{head}{label}<span class="ewd-local-price" data-usd="{usd}" '
                    f'style="{STYLE}">\u00a0{paren}</span>{tail}')
        changes.append((label, paren, usd))
        return new_span

    new_body = SPAN.sub(repl, body)
    return new_body, changes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.getcwd())
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    report = []
    for lang in CURRENCY:
        for path in sorted(glob.glob(os.path.join(args.root, lang, "**", "index.html"), recursive=True)):
            body = open(path, encoding="utf-8").read()
            if 'letter-spacing:-.01em">' not in body:
                continue
            new_body, changes = rewrite(body, lang)
            if not changes:
                continue
            label, paren, usd = changes[0]
            report.append({"file": os.path.relpath(path, args.root), "lang": lang,
                           "line": line_of(body, label), "usd": usd,
                           "before": label, "after": f"{label} {paren}"})
            if args.apply:
                open(path, "w", encoding="utf-8").write(new_body)
    print(json.dumps({"pages": len(report), "applied": args.apply, "rates_as_of": RATES_AS_OF,
                      "changes": report}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    sys.exit(main())
