#!/usr/bin/env python3
"""Rebuild the homepage #trips block in every locale from the English master.

The English homepage #trips block has one featured card (2 days) and three rows:
Gara Cave three days, Bahariya Oasis four days, Pyramids/GEM four days.
The locale homepages still carry the old three rows (Explorer, Bahariya camping,
Gara). This script re-points the three rows to the right pages and takes each
row's image, duration chip and title from that locale's own #programmes cards,
which are already correct and translated.

The Gara "Adds" line is reused from the row that currently links to the locale's
Gara page (already translated). The Bahariya and GEM "Adds" lines come from a
copy file supplied by the copy lane:

    {"fr": {"bahariya": "...", "gem": "..."}, ...}

Usage:
    python3 scripts/rebuild-trips.py --copy copy.json            # dry run
    python3 scripts/rebuild-trips.py --copy copy.json --write
"""
import argparse
import json
import re
import sys

LOCALES = ["ar", "cs", "da", "es", "fr", "it", "ja", "ko", "nl", "pl", "pt",
           "ru", "sv", "tr", "zh", "de"]

ROW_TMPL = """<a class="row r" href="{href}">
        <img src="{img}" width="524" height="504" loading="lazy" alt="{alt}">
        <div>
          <div class="meta"><span class="tag">{dur}</span></div>
          <h3>{name}</h3>
          <p class="adds">{adds}</p>
        </div>
        <span class="row-go">{go}</span>
      </a>"""


def section_span(s, sid):
    i = s.find('id="%s"' % sid)
    if i < 0:
        return None
    st = s.rfind("<section", 0, i)
    depth = 0
    for m in re.finditer(r"<section\b|</section>", s[st:]):
        if m.group(0).startswith("<section"):
            depth += 1
        else:
            depth -= 1
            if depth == 0:
                return (st, st + m.end())
    return None


def clean(x):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", x)).strip()


def programmes_cards(s):
    span = section_span(s, "programmes")
    if not span:
        return []
    b = s[span[0]:span[1]]
    out = []
    for m in re.finditer(r"<a\b([^>]*)>(.*?)</a>", b, re.S):
        a, inner = m.group(1), m.group(2)
        if "ewd-pc-card" not in a:
            continue
        href = re.search(r'href="([^"]+)"', a)
        name = re.search(r'<span class="ewd-pc-name">(.*?)</span>', inner, re.S)
        dur = re.search(r'<span class="ewd-pc-dur">(.*?)</span>', inner, re.S)
        img = re.search(r'<img[^>]*src="([^"]+)"', inner)
        alt = re.search(r'<img[^>]*alt="([^"]*)"', inner)
        if not (href and name and dur and img):
            continue
        out.append({
            "href": href.group(1),
            "name": clean(name.group(1)),
            "dur": clean(dur.group(1)),
            "img": img.group(1),
            "alt": alt.group(1) if alt else "",
        })
    return out


def trips_rows(s):
    span = section_span(s, "trips")
    if not span:
        return None, []
    b = s[span[0]:span[1]]
    rows = []
    for m in re.finditer(r'<a class="row r" href="([^"]+)">(.*?)</a>', b, re.S):
        inner = m.group(2)
        adds = re.search(r'<p class="adds">(.*?)</p>', inner, re.S)
        lead = re.search(r"<b>(.*?)</b>", inner, re.S)
        go = re.search(r'<span class="row-go">(.*?)</span>', inner, re.S)
        rows.append({
            "href": m.group(1),
            "adds_html": adds.group(1) if adds else "",
            "adds_text": clean(re.sub(r"<b>.*?</b>", "", adds.group(1))) if adds else "",
            "lead": clean(lead.group(1)) if lead else "",
            "go": go.group(1) if go else "See the program &rarr;",
            "start": span[0] + m.start(),
            "end": span[0] + m.end(),
        })
    return span, rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--copy", required=True)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--locales", default=",".join(LOCALES))
    args = ap.parse_args()

    copy = json.load(open(args.copy, encoding="utf-8"))
    report = {}
    problems = []

    for loc in [x for x in args.locales.split(",") if x]:
        path = "%s/index.html" % loc
        s = open(path, encoding="utf-8").read()
        cards = programmes_cards(s)
        span, rows = trips_rows(s)
        if not span or len(rows) != 3:
            problems.append("%s: expected 3 rows, found %d" % (loc, len(rows)))
            continue
        if len(cards) != 4:
            problems.append("%s: expected 4 programme cards, found %d" % (loc, len(cards)))
            continue

        gara_card, bah_card, gem_card = cards[1], cards[2], cards[3]

        # Gara adds line: reuse the translation already on the row that links to the Gara page.
        gara_adds = None
        gara_lead = ""
        for r in rows:
            if r["href"] == gara_card["href"] and r["adds_html"]:
                gara_adds = r["adds_html"]
                gara_lead = r["lead"]
        if not gara_adds:
            problems.append("%s: no existing Gara adds line to reuse" % loc)
            continue

        c = copy.get(loc) or {}
        bah_adds = c.get("bahariya")
        gem_adds = c.get("gem")
        if not (bah_adds and gem_adds):
            problems.append("%s: copy file missing bahariya/gem" % loc)
            continue

        # the Gara row's own lead-in is the block's lead-in; copy values may
        # override it by carrying their own <b> markup
        lead = gara_lead
        go = rows[0]["go"]

        def as_html(v):
            v = v.strip()
            if "<b>" in v:
                return v
            return "<b>%s</b> %s" % (lead, v) if lead else v

        new_rows = []
        for card, adds in ((gara_card, gara_adds), (bah_card, bah_adds), (gem_card, gem_adds)):
            new_rows.append(ROW_TMPL.format(
                href=card["href"], img=card["img"],
                alt=(c.get("alt") or {}).get(card["img"].rsplit("/", 1)[-1], card["alt"]),
                dur=card["dur"], name=card["name"], adds=as_html(adds), go=go))

        # replace the three rows in place, keeping everything between them
        out = s
        for r, new in reversed(list(zip(rows, new_rows))):
            out = out[:r["start"]] + new + out[r["end"]:]

        report[loc] = {
            "rows": [{"href": n["href"], "name": n["name"], "dur": n["dur"]} for n in
                     ({"href": x["href"], "name": x["name"], "dur": x["dur"]}
                      for x in (gara_card, bah_card, gem_card))],
            "lead": lead,
            "changed": out != s,
        }
        if args.write:
            open(path, "w", encoding="utf-8").write(out)

    print(json.dumps({"report": report, "problems": problems}, ensure_ascii=False, indent=1))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
