#!/usr/bin/env python3
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import TH, TD, TDB, TBL, hero, our_pick_de

URL = 'https://explorewhitedesert.com/de/guides/beste-wuestentouren-ab-kairo/'
EN = 'https://explorewhitedesert.com/guides/best-desert-trips-from-cairo/'
WA = 'https://wa.me/201278220004?text=Hallo%2C%20ich%20m%C3%B6chte%20nach%20einer%20Tour%20in%20die%20Wei%C3%9Fe%20W%C3%BCste%20ab%20Kairo%20fragen.'

ASK = ('<div class="ewd-ask" style="max-width:760px;margin:20px auto;padding:14px 18px;background:#fff;'
       'border:1px solid rgba(43,28,16,.12);border-radius:14px;text-align:center">'
       '<span style="font-weight:700">Fragen? Schreiben Sie uns auf WhatsApp</span> '
       '<a data-placement="in-text" href="' + WA + '" rel="noopener" style="color:#1faa55;font-weight:700;'
       'text-decoration:none">Auf WhatsApp fragen &rarr;</a>'
       '<span style="color:#5a5044;font-size:.9rem;display:block;margin-top:4px">Wir antworten auf WhatsApp. '
       '<span class="ewd-copy" data-num="+201278220004" style="cursor:pointer;text-decoration:underline dotted">'
       '+20 127 822 0004</span></span></div>')

WAINLINE = ('<p class="wa-inline" style="text-align:center;margin:24px 0 4px"><a data-placement="in-text" href="' + WA + '" '
            'rel="noopener" style="display:inline-block;background:#1faa55;color:#fff;text-decoration:none;'
            'padding:10px 22px;border-radius:999px;font-weight:700;font-size:.95rem">Auf WhatsApp fragen &rarr;</a></p>')

def cards(items):
    out = '<div class="cards">'
    for href, rel, alt, w, h, title, blurb in items:
        stem, ext = rel.rsplit('.', 1)
        srcs = []
        for suf, width in (('-480', 480), ('-780', 780)):
            cand = '%s%s.%s' % (stem, suf, ext)
            if os.path.exists('/tmp/w/repo' + cand):
                srcs.append('%s %dw' % (cand, width))
        srcs.append('%s %dw' % (rel, w))
        out += ('<a class="card" href="%s"><img srcset="%s" sizes="(max-width:760px) 46vw, 25vw" width="%d" height="%d" '
                'src="%s" alt="%s" loading="lazy"><div class="b"><h3>%s</h3><p>%s</p></div></a>'
                % (href, ', '.join(srcs), w, h, rel, alt, title, blurb))
    return out + '</div>'

body = []
body.append('<div class="wrap">')
body.append('<div class="crumbs"><a href="/de/">Startseite</a> &rsaquo; <a href="/de/guides/">Ratgeber</a> &rsaquo; Wüstentouren ab Kairo</div>')
body.append(hero('/img/chalk-vista.webp', 'Das Kreidefeld der Weißen Wüste von einem Grat aus gesehen', 1024, 1280))
body.append('<h1>Wüstentouren ab Kairo, ehrlich verglichen</h1>')
body.append('<p class="meta">Explore White Desert &middot; Dezember 2026</p>')
body.append('<p class="lede">Kairo liegt am Rand der Westlichen Wüste, und es gibt vier oder fünf wirklich verschiedene Wüstentage, die man von der Stadt aus erreicht. Sie sind nicht austauschbar: einer dauert einen halben Tag, einer vier. Hier steht, was jede Tour ist, wie lange man dorthin fährt und für wen sie passt.</p>')
body.append(ASK)
body.append(WAINLINE)

body.append('<h2>Die fünf Möglichkeiten im Vergleich</h2>')
body.append(TBL + '<thead><tr><th style="%s">Tour</th><th style="%s">Ab Kairo</th><th style="%s">Zeit</th><th style="%s">Passt für</th></tr></thead><tbody>' % (TH, TH, TH, TH)
    + '<tr><td style="%s">Wadi Degla</td><td style="%s">Am Stadtrand, bei Maadi</td><td style="%s">Einen halben Tag</td><td style="%s">Eine Schluchtwanderung ohne die Stadt zu verlassen</td></tr>' % (TDB, TD, TD, TD)
    + '<tr><td style="%s">Fayoum</td><td style="%s">Rund 100 km, bis Wadi El Hitan 190 km</td><td style="%s">Einen Tag</td><td style="%s">Wasserfälle, ein See, ein Töpferdorf, Walfossilien</td></tr>' % (TDB, TD, TD, TD)
    + '<tr><td style="%s">Weiße Wüste</td><td style="%s">Rund 570 km, davon 370 km bis Bahariya</td><td style="%s">Zwei Tage, eine Nacht</td><td style="%s">Kreideformationen, Camping, der Sternenhimmel</td></tr>' % (TDB, TD, TD, TD)
    + '<tr><td style="%s">Bahariya als Tagesausflug</td><td style="%s">Rund 370 km</td><td style="%s">Einen langen Tag</td><td style="%s">Ein Vorgeschmack auf die Schwarze Wüste, wenn zwei Tage nicht gehen</td></tr>' % (TDB, TD, TD, TD)
    + '<tr><td style="%s">Siwa</td><td style="%s">Rund 750 km</td><td style="%s">Vier Tage</td><td style="%s">Quellen, Salzseen, eine Oasenstadt und ihr Tempel</td></tr>' % (TDB, TD, TD, TD)
    + '</tbody></table>')

body.append('<h2>Wadi Degla: die Wüste am Stadtrand</h2>')
body.append('<p>Eine Kalksteinschlucht am südlichen Rand der Stadt, bei Maadi, seit 1999 unter Schutz. Rund 30 km Tal mit Felswänden, Meeresfossilien im Gestein und Wegen zum Wandern und Radfahren. Man ist eine Stunde nach der Abfahrt aus einem Hotel in Maadi drin und zum Mittagessen wieder draußen.</p>')
body.append('<p>Es ist eine Schlucht am Stadtrand, nicht die Wüste, für die Menschen nach Ägypten fliegen. Für einen freien Vormittag ist es gut. Als Ersatz für die Weiße Wüste taugt es nicht.</p>')

body.append('<h2>Fayoum: die Wüste für einen Tag</h2>')
body.append('<p>Rund 100 km südwestlich von Kairo, und das Nächste, was einem ganzen Wüstentag an einem Tag entspricht. Der Karun-See, die Wasserfälle von Wadi El Rayan, die Dünen und der Magic Lake, die Töpferwerkstätten in Tunis und Wadi El Hitan, das Tal der Wale, mit Walskeletten, die vierzig Millionen Jahre alt sind. Seit 2005 UNESCO-Welterbe.</p>')
body.append('<p>Ehrliche Nachteile: die Ziele liegen über ein Schutzgebiet verteilt, die letzte Strecke nach Wadi El Hitan ist eine Piste, und ein Tagesausflug, der alles sehen will, verbringt den halben Tag im Auto. Es ist außerdem eine Oase mit Dörfern und einem See und fühlt sich nicht so leer an wie die Weiße Wüste.</p>')
body.append(WAINLINE)

body.append('<h2>Die Weiße Wüste: zwei Tage, und die Tour, die wir fahren</h2>')
body.append('<p>Rund 370 km Schnellstraße bis Bahariya, dann Pisten in einen Nationalpark aus Kreideformationen: rund 570 km insgesamt. Die Tour dauert zwei Tage. Hinaus durch die Schwarze Wüste, an der kalten Quelle, am Kristallberg und durch das Agabat-Tal vorbei, eine Nacht im Camp zwischen der Kreide, dann Sonnenaufgang und die Formationen, bevor es zurück nach Kairo geht.</p>')
body.append('<p>Was sie besser macht als alles andere auf dieser Liste: die Landschaft, die Leere und die Nacht. Was sie kostet: zwei Tage und eine lange Fahrt, und Sie schlafen im Zelt, nicht im Hotel. Wenn eines davon ein Problem ist, ist Fayoum die ehrliche Empfehlung.</p>')

body.append('<h2>Bahariya als Tagesausflug</h2>')
body.append('<p>Es gibt ihn, und wir sagen es lieber direkt: rund 370 km je Richtung bedeuten sieben bis acht Stunden Fahrt für wenige Stunden in der Oase und in der Schwarzen Wüste. Das funktioniert, wenn Sie ohnehin in Bahariya übernachten oder wirklich nur einen Tag haben. Die Weiße Wüste erleben Sie so nicht von ihrer besten Seite, denn die beste Seite beginnt, wenn die Tagesausflüge weg sind.</p>')

body.append('<h2>Siwa: die Tour für vier Tage</h2>')
body.append('<p>Rund 750 km Straße, nach Nordwesten bis El Alamein, an der Küste entlang bis Marsa Matruh, dann 300 km nach Süden: neun Stunden Fahrt, zehn mit Pausen, je Richtung. Siwa selbst ist eine Oasenstadt mit Quellen, Salzseen zum Treiben, der verfallenen Festung Schali und dem Tempel, in dem Alexander der Große das Orakel befragte.</p>')
body.append('<p>Sie ist die reichste dieser Reisen und die teuerste an Zeit. Vier Tage sind die kürzeste sinnvolle Variante, und zwei davon sind vor allem Fahrt.</p>')

body.append('<h2>Die Wahl in einer Minute</h2>')
body.append('<ul>'
    '<li><b>Einen halben Tag, ohne Planung:</b> Wadi Degla.</li>'
    '<li><b>Einen Tag, gemischte Gruppe, jemand will nicht campen:</b> Fayoum.</li>'
    '<li><b>Zwei Tage, und Sie wollen Landschaft und Sterne:</b> die Weiße Wüste.</li>'
    '<li><b>Vier Tage oder mehr, und Sie wollen Stadt, Wasser und Geschichte:</b> Siwa.</li>'
    '</ul>')
body.append('<p>Wir fahren die Tour in die Weiße Wüste und nichts anderes auf dieser Liste. Lesen Sie den Rest also als Vergleich und nicht als Verkaufsseite. Wenn eine andere Möglichkeit besser zu Ihren Tagen passt, nehmen Sie die.</p>')

body.append('<h2>Häufige Fragen</h2>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Was ist die beste Wüstentour ab Kairo?</h3>')
body.append('<p>Für zwei Tage die Weiße Wüste: es ist die Landschaft, für die man nach Ägypten kommt, und die Nacht ist der Punkt. Für einen Tag Fayoum. Für vier Tage oder mehr Siwa.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Kann man die Wüste an einem Tag ab Kairo sehen?</h3>')
body.append('<p>Ja, in Fayoum, etwa zwei Stunden entfernt, oder in Wadi Degla am Stadtrand für einen halben Tag. Die Weiße Wüste ist keine Tagestour: 570 km, und das Beste passiert nachts.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Welche Wüstentour liegt am nächsten zu Kairo?</h3>')
body.append('<p>Wadi Degla am südlichen Stadtrand. Danach Fayoum mit rund 100 km, dann die Oase Bahariya mit 370 km, dann Siwa mit 750 km.</p>')
body.append('</div>')

body.append(our_pick_de('Wenn eine andere Möglichkeit auf dieser Liste besser zu Ihren Tagen passt, nehmen Sie die; der Vergleich ist zum Nutzen da.'))

body.append('<div class="wrap"><div class="cta"><h2>Die Tour für zwei Tage</h2>\n'
    '<p style="color:#d8cfc4">Weiße Wüste ab Kairo: Abholung an Ihrer Adresse, eine Nacht zwischen der Kreide, am nächsten Abend zurück. Vorab schriftlich auf WhatsApp bestätigt.</p>\n'
    '<a data-placement="in-text" class="btn" href="' + WA + '" rel="noopener">Auf WhatsApp schreiben</a>'
    '<a class="btn btn2" href="/de/weisse-wueste-safari-2-tage/">Das ganze Programm</a></div></div>')

body.append('<div class="wrap"><h2>Weitere Ratgeber</h2>')
body.append(cards([
    ('/de/guides/weisse-wueste-oder-fayoum/', '/img/mushroom-chicken-golden-wide.webp', 'Kreideformationen im goldenen Abendlicht', 1080, 810,
     'Weiße Wüste oder Fayoum?', 'Zwei Tage gegen einen, und wann die Eintagestour die richtige ist.'),
    ('/de/guides/weisse-wueste-oder-siwa/', '/img/chalk-sunset-wide-1200.webp', 'Kreideformationen der Weißen Wüste im Sonnenuntergang', 1200, 920,
     'Weiße Wüste oder Siwa?', 'Zwei Tage gegen vier, und was Siwa gibt, was die Weiße Wüste nicht kann.'),
    ('/de/guides/beste-reisezeit-weisse-wueste/', '/img/camp-sunrise.webp', 'Zelte im Sonnenaufgang in der Weißen Wüste', 1080, 1350,
     'Die beste Reisezeit', 'Wie sich die Reise mit den Jahreszeiten verändert, Monat für Monat.'),
]))
body.append('</div>')

body.append('<div class="wrap">')
body.append('<aside class="cite-us" style="margin-top:36px;background:#fffdf9;border:1px solid #e5dccf;border-radius:14px;padding:18px 20px">\n'
    '<h2 style="font-size:1.05rem;margin:0 0 8px">Diesen Ratgeber zitieren</h2>\n'
    '<p style="font-size:.9rem;color:#5a5044;margin:0 0 10px">Sie schreiben über die Weiße Wüste? Sie dürfen aus diesem Ratgeber zitieren, mit einem Link auf das Original:</p>\n'
    '<textarea readonly onclick="this.select()" style="width:100%;font:12px/1.5 monospace;padding:10px;border:1px solid #e5dccf;border-radius:8px;background:#f7f1e7" rows="2">'
    '&lt;a href=&quot;' + URL + '&quot;&gt;Wüstentouren ab Kairo, ehrlich verglichen - Explore White Desert&lt;/a&gt;</textarea>\n</aside>')
body.append('<div class="ewd-plan" style="max-width:760px;margin:26px auto;padding:16px 20px;background:#fff;'
    'border:1px solid rgba(43,28,16,.12);border-radius:14px"><b>Reise planen:</b> '
    '<a href="/de/weisse-wueste-safari-2-tage/">2-Tage-Safari in die Weiße Wüste ab Kairo</a> &middot; '
    '<a href="/de/guides/beste-reisezeit-weisse-wueste/">Beste Reisezeit</a> &middot; '
    '<a href="/de/faq/">FAQ</a></div>')
body.append('<div class="ewd-wacta" style="max-width:760px;margin:26px auto;padding:18px 20px;background:#fff;'
    'border:1px solid rgba(43,28,16,.12);border-radius:14px;text-align:center">'
    '<p style="margin:0 0 10px;font-weight:700">Bereit für die Weiße Wüste? Schreiben Sie uns auf WhatsApp.</p>'
    '<a data-placement="in-text" href="' + WA + '" rel="noopener" style="display:inline-block;background:#1faa55;'
    'color:#fff;text-decoration:none;padding:12px 26px;border-radius:999px;font-weight:700">Auf WhatsApp buchen</a></div>')
body.append('</div>')

cfg = {
    'url': URL,
    'title': 'Wüstentouren ab Kairo, ehrlich verglichen',
    'desc': 'Fünf Wüstentouren ab Kairo, von einem halben Tag in Wadi Degla bis vier Tagen in Siwa. Entfernung, Zeitbedarf, für wen jede passt und wo unsere nicht passt.',
    'og_image': 'https://explorewhitedesert.com/img/chalk-vista.webp',
    'ld_headline': 'Wüstentouren ab Kairo, ehrlich verglichen',
    'ld_desc': 'Fünf Wüstentouren ab Kairo nach Entfernung, Zeitbedarf und Zielgruppe verglichen, inklusive der Stelle, an der die Weiße Wüste nicht die richtige Wahl ist.',
    'hreflang': [('de', URL), ('en', EN), ('en-US', EN), ('en-GB', EN), ('en-AU', EN), ('x-default', EN)],
    'faq': [
        ('Was ist die beste Wüstentour ab Kairo?', 'Für zwei Tage die Weiße Wüste: es ist die Landschaft, für die man nach Ägypten kommt, und die Nacht ist der Punkt. Für einen Tag Fayoum. Für vier Tage oder mehr Siwa.'),
        ('Kann man die Wüste an einem Tag ab Kairo sehen?', 'Ja, in Fayoum, etwa zwei Stunden entfernt, oder in Wadi Degla am Stadtrand für einen halben Tag. Die Weiße Wüste ist keine Tagestour: 570 km, und das Beste passiert nachts.'),
        ('Welche Wüstentour liegt am nächsten zu Kairo?', 'Wadi Degla am südlichen Stadtrand. Danach Fayoum mit rund 100 km, dann die Oase Bahariya mit 370 km, dann Siwa mit 750 km.'),
    ],
    'body': '\n'.join(body),
    'cite': '',
}
json.dump(cfg, open('/tmp/de4.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('ok', len(cfg['body']))
