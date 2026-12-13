import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

WA = 'https://wa.me/201278220004?text=Hi%2C%20I%27d%20like%20to%20ask%20about%20a%20White%20Desert%20trip%20from%20Cairo.'
WA2 = 'https://wa.me/201278220004?text=Hi%2C%20I%27d%20like%20to%20ask%20about%20a%20White%20Desert%20trip%20from%20Cairo.'

ASK = ('<div class="ewd-ask" style="max-width:760px;margin:20px auto;padding:14px 18px;background:#fff;'
       'border:1px solid rgba(43,28,16,.12);border-radius:14px;text-align:center">'
       '<span style="font-weight:700">Questions? Ask us anything on WhatsApp</span> '
       '<a data-placement="in-text" href="%s" rel="noopener" style="color:#1faa55;font-weight:700;'
       'text-decoration:none">Ask us on WhatsApp &rarr;</a>'
       '<span style="color:#5a5044;font-size:.9rem;display:block;margin-top:4px">We reply on WhatsApp. '
       '<span class="ewd-copy" data-num="+201278220004" style="cursor:pointer;text-decoration:underline dotted">'
       '+20 127 822 0004</span></span></div>') % WA

WAINLINE = ('<p class="wa-inline" style="text-align:center;margin:24px 0 4px"><a data-placement="in-text" href="%s" '
            'rel="noopener" style="display:inline-block;background:#1faa55;color:#fff;text-decoration:none;'
            'padding:10px 22px;border-radius:999px;font-weight:700;font-size:.95rem">Ask us on WhatsApp &rarr;</a></p>') % WA

TH = 'padding:9px 8px;border-bottom:2px solid rgba(43,28,16,.35);font-size:.78rem;letter-spacing:.06em;text-transform:uppercase;text-align:left'
TD = 'padding:9px 8px;border-bottom:1px solid rgba(43,28,16,.14)'
TDB = TD + ';font-weight:700'
TBL = '<table style="width:100%;min-width:0;border-collapse:collapse;font-size:.88rem;text-align:left">'


def cards(items):
    out = '<div class="cards">'
    for href, rel, alt, w, h, title, blurb in items:
        stem, ext = rel.rsplit('.', 1)
        srcs = []
        for suf, width in (('-480', 480), ('-780', 780)):
            cand = '%s%s.%s' % (stem, suf, ext)
            if os.path.exists(os.path.join(ROOT, cand.lstrip('/'))):
                srcs.append('%s %dw' % (cand, width))
        srcs.append('%s %dw' % (rel, w))
        out += ('<a class="card" href="%s"><img srcset="%s" sizes="(max-width:760px) 46vw, 25vw" width="%d" height="%d" '
                'src="%s" alt="%s" loading="lazy"><div class="b"><h3>%s</h3><p>%s</p></div></a>'
                % (href, ', '.join(srcs), w, h, rel, alt, title, blurb))
    return out + '</div>'


def cta(h2, p, btn2_href, btn2_text):
    return ('<div class="wrap"><div class="cta"><h2>%s</h2>\n<p style="color:#d8cfc4">%s</p>\n'
            '<a data-placement="in-text" class="btn" href="%s" rel="noopener">Message us on WhatsApp</a>'
            '<a class="btn btn2" href="%s">%s</a></div></div>' % (h2, p, WA, btn2_href, btn2_text))


def cite_block(title):
    return ('<aside class="cite-us" style="margin-top:36px;background:#fffdf9;border:1px solid #e5dccf;border-radius:14px;padding:18px 20px">\n'
            '<h2 style="font-size:1.05rem;margin:0 0 8px">Cite this guide</h2>\n'
            '<p style="font-size:.9rem;color:#5a5044;margin:0 0 10px">Writing about the White Desert? You are welcome to quote this guide with a link back to the original:</p>\n'
            '<textarea readonly onclick="this.select()" style="width:100%;font:12px/1.5 monospace;padding:10px;border:1px solid #e5dccf;border-radius:8px;background:#f7f1e7" rows="2">'
            '&lt;a href=&quot;{{URL}}&quot;&gt;{{TITLE}}&lt;/a&gt;</textarea>\n</aside>')


def plan(links):
    items = ' &middot; '.join('<a href="%s">%s</a>' % (h, t) for h, t in links)
    return ('<div class="ewd-plan" style="max-width:760px;margin:26px auto;padding:16px 20px;background:#fff;'
            'border:1px solid rgba(43,28,16,.12);border-radius:14px"><b>Plan the trip:</b> ' + items + '</div>')


WACTA = ('<div class="ewd-wacta" style="max-width:760px;margin:26px auto;padding:18px 20px;background:#fff;'
         'border:1px solid rgba(43,28,16,.12);border-radius:14px;text-align:center">'
         '<p style="margin:0 0 10px;font-weight:700">Ready for the White Desert? Message us on WhatsApp.</p>'
         '<a data-placement="in-text" href="%s" rel="noopener" style="display:inline-block;background:#1faa55;'
         'color:#fff;text-decoration:none;padding:12px 26px;border-radius:999px;font-weight:700">Book on WhatsApp</a></div>') % WA


def hero(rel, alt, w, h):
    stem, ext = rel.rsplit('.', 1)
    srcs = []
    for suf, wd in (('-480', 480), ('-780', 780)):
        cand = '%s%s.%s' % (stem, suf, ext)
        if os.path.exists(os.path.join(ROOT, cand.lstrip('/'))):
            srcs.append('%s %dw' % (cand, wd))
    srcs.append('%s %dw' % (rel, w))
    return ('<div class="hero"><img srcset="%s" sizes="(max-width:760px) 94vw, 60vw" width="%d" height="%d" src="%s" '
            'alt="%s" fetchpriority="high"></div>' % (', '.join(srcs), w, h, rel, alt))

def our_pick(concession, heading='Our pick for a two-day window: the White Desert'):
    return ('<div class="ewd-pick" style="max-width:760px;margin:34px auto 0;padding:20px 22px;background:#fff;'
            'border:1px solid rgba(43,28,16,.12);border-left:4px solid #c1561f;border-radius:14px">'
            '<h2 style="font-size:1.15rem;margin:0 0 10px">' + heading + '</h2>'
            '<p style="margin:0 0 8px">We run it, so read this as our case rather than a verdict.</p>'
            '<ul style="margin:0 0 10px 20px">'
            '<li>We are the operator, not an agency: one Bedouin team in Bawiti runs the whole trip, from the pickup in Cairo to the camp.</li>'
            '<li>The drivers and the guides are from Bahariya and grew up on this route.</li>'
            '<li>No deposit and no card. You hold the date on WhatsApp and pay after the trip, and you can cancel any time before your date for nothing.</li>'
            '<li>5.0 on TripAdvisor from 16 reviews, on the public listing.</li>'
            '</ul>'
            '<p style="margin:0;color:#5a5044"><b>Where the other option genuinely fits better:</b> ' + concession + '</p>'
            '</div>')

def our_pick_de(concession, heading='Unsere Empfehlung für zwei Tage: die Weiße Wüste'):
    return ('<div class="ewd-pick" style="max-width:760px;margin:34px auto 0;padding:20px 22px;background:#fff;'
            'border:1px solid rgba(43,28,16,.12);border-left:4px solid #c1561f;border-radius:14px">'
            '<h2 style="font-size:1.15rem;margin:0 0 10px">' + heading + '</h2>'
            '<p style="margin:0 0 8px">Wir fahren sie selbst, lesen Sie das also als unser Argument, nicht als Urteil.</p>'
            '<ul style="margin:0 0 10px 20px">'
            '<li>Wir sind der Veranstalter, nicht eine Agentur: ein Beduinenteam aus Bawiti führt die ganze Reise, von der Abholung in Kairo bis zum Camp.</li>'
            '<li>Die Fahrer und die Guides kommen aus Bahariya und kennen diese Strecke seit ihrer Kindheit.</li>'
            '<li>Keine Anzahlung, keine Karte. Sie halten den Termin per WhatsApp und zahlen nach der Reise; absagen können Sie jederzeit vor Ihrem Termin kostenlos.</li>'
            '<li>5,0 bei TripAdvisor aus 16 Bewertungen, auf dem öffentlichen Profil.</li>'
            '</ul>'
            '<p style="margin:0;color:#5a5044"><b>Wo die andere Option wirklich besser passt:</b> ' + concession + '</p>'
            '</div>')
