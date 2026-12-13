#!/usr/bin/env python3
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import TH, TD, TDB, TBL, hero, our_pick_de

URL = 'https://explorewhitedesert.com/de/guides/weisse-wueste-oder-siwa/'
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
body.append('<div class="crumbs"><a href="/de/">Startseite</a> &rsaquo; <a href="/de/guides/">Ratgeber</a> &rsaquo; Weiße Wüste oder Siwa?</div>')
body.append(hero('/img/chalk-sunset-wide-1200.webp', 'Kreideformationen der Weißen Wüste im Sonnenuntergang', 1200, 920))
body.append('<h1>Weiße Wüste oder Siwa: welche Wüstentour passt zu Ihrer Reise?</h1>')
body.append('<p class="meta">Explore White Desert &middot; Dezember 2026</p>')
body.append('<p class="lede">Zwei verschiedene Reisen, nicht zwei Varianten derselben. Die Weiße Wüste ist eine Zweitagestour ab Kairo in ein Feld aus Kreideformationen. Siwa ist eine viertägige Reise in eine Oasenstadt mit Quellen, Salzseen und einem Tempel, den Alexander der Große besucht hat. Entscheidend ist, wie viele Tage Sie haben und was Sie dort tun wollen.</p>')
body.append(ASK)
body.append(WAINLINE)

body.append('<h2>Die kurze Antwort</h2>')
body.append(TBL + '<thead><tr><th style="%s"></th><th style="%s">Weiße Wüste</th><th style="%s">Siwa</th></tr></thead><tbody>' % (TH, TH, TH)
    + '<tr><td style="%s">Entfernung ab Kairo</td><td style="%s">Rund 570 km, davon 370 km bis Bahariya</td><td style="%s">Rund 750 km auf der Straße</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">Fahrzeit je Richtung</td><td style="%s">4 bis 5 Stunden</td><td style="%s">9 bis 10 Stunden</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">Benötigte Zeit</td><td style="%s">2 Tage, 1 Nacht</td><td style="%s">4 Tage, 3 Nächte</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">Wo Sie schlafen</td><td style="%s">Im Zelt im Camp zwischen der Kreide</td><td style="%s">Hotel, Lodge oder Öko-Camp in der Oase</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">Was in Erinnerung bleibt</td><td style="%s">Sonnenuntergang und Sonnenaufgang auf der Kreide, der Sternenhimmel</td><td style="%s">Die Quellen, die Salzseen, die Altstadt</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">Passt zu</td><td style="%s">Einer kurzen Reise mit Landschaft und Camping</td><td style="%s">Einer ruhigeren Reise mit einer Oasenstadt</td></tr>' % (TDB, TD, TD)
    + '</tbody></table>')

body.append('<h2>Was die Weiße Wüste ist</h2>')
body.append('<p>Die Weiße Wüste ist ein Nationalpark in der Westlichen Wüste zwischen Bahariya und Farafra. Der Wind hat die Kreide zu Pilzen, Bögen und Formen geschliffen, die es sonst nirgends in Ägypten gibt. Ab Kairo sind es rund 370 km Schnellstraße bis Bahariya, dann Pisten mit dem 4x4 in den Park: rund 570 km insgesamt, vier bis fünf Stunden je Richtung.</p>')
body.append('<p>Unsere Tour macht das in zwei Tagen. Abholung in Kairo am Morgen, dann Schwarze Wüste, kalte Quelle, Kristallberg und Agabat-Tal auf dem Weg hinein. Sie schlafen im Camp zwischen den Formationen, mit Zelt, Matratze und dicken Decken und einem privaten Toilettenzelt wenige Schritte entfernt. Am zweiten Tag Sonnenaufgang, die Kreide im Morgenlicht und die Rückfahrt nach Kairo am Abend. Es ist ein Camp, kein Hotel, und genau das ist der Punkt.</p>')

body.append('<h2>Was Siwa ist</h2>')
body.append('<p>Siwa ist eine Oasenstadt im äußersten Westen, nahe der libyschen Grenze und etwa 18 Meter unter dem Meeresspiegel. Eine echte Stadt, kein Camp: Palmen und Olivenhaine um die Quellen, die verfallene Lehm- und Salzfestung Schali in der Mitte und der Orakeltempel von Aghurmi, wo Alexander der Große 331 v. Chr. zum Sohn des Amun erklärt wurde. Ringsum die Salzseen, in denen man schwimmt wie im Toten Meer, das Kleopatra-Becken, die heiße Quelle von Bir Wahed am Rand der Großen Sandsee und Dünen zum Sandboarden.</p>')
body.append('<p>Die Anreise ist das eigentliche Projekt. Rund 750 km Straße: nach Nordwesten bis El Alamein, an der Küste entlang bis Marsa Matruh, dann etwa 300 km nach Süden über eine leere Hochebene. Neun Stunden Fahrt, zehn mit Pausen, in jede Richtung. Die meisten Sehenswürdigkeiten liegen wenige Kilometer um den Marktplatz, für die Salzbecken braucht man ein Auto, für die Dünen einen 4x4.</p>')
body.append(WAINLINE)

body.append('<h2>Wann Siwa die bessere Wahl ist</h2>')
body.append('<ul>'
    '<li><b>Sie wollen Wasser.</b> Die Quellen und Salzseen sind der Grund für Siwa, und nichts in der Weißen Wüste kommt daran heran.</li>'
    '<li><b>Sie haben vier Tage oder mehr.</b> Mit weniger sitzen Sie den größten Teil der Reise im Auto.</li>'
    '<li><b>Sie wollen Geschichte.</b> Der Orakeltempel von Aghurmi ist eine echte Ausgrabungsstätte, kein Fotostopp.</li>'
    '<li><b>Sie möchten nicht auf dem Boden schlafen.</b> Siwa hat Hotels und Öko-Lodges, die Weiße Wüste hat Zelte.</li>'
    '<li><b>Sie wollen eine Stadt zum Herumlaufen</b>, zum Essen und für Datteln und Oliven.</li>'
    '<li><b>Sie sind ohnehin im Westen unterwegs</b>, in Alexandria oder an der Nordküste: Siwa liegt an derselben Straße.</li>'
    '</ul>')

body.append('<h2>Wann die Weiße Wüste die bessere Wahl ist</h2>')
body.append('<ul>'
    '<li><b>Sie haben zwei Tage, nicht fünf.</b> Diese Tour passt zwischen Kairo und den Rückflug.</li>'
    '<li><b>Sie wollen die Landschaft.</b> Die Kreideformationen sind das, wofür dieser Teil Ägyptens bekannt ist.</li>'
    '<li><b>Sie wollen campen</b> und einen Himmel ohne Stadtlicht in jeder Richtung sehen.</li>'
    '<li><b>Sie wollen fotografieren:</b> Sonnenuntergang, Feuer, Sterne und Sonnenaufgang in einer Nacht.</li>'
    '<li><b>Sie wollen weniger fahren.</b> Vier bis fünf Stunden je Richtung statt neun oder zehn.</li>'
    '</ul>')

body.append('<h2>Beides in einer Reise?</h2>')
body.append('<p>Nicht als Rundfahrt. Die Straße zwischen Bahariya und Siwa führt durch offene Wüste mit Kontrollpunkten, und sie ist nicht die Straße, die Touren nutzen: die britische Reiseauskunft deckt die Straße von Marsa Matruh nach Siwa und die Oasenstadt ab, nicht die Straße ab Bahariya. Jede Siwa-Reise fährt den langen Weg über die Küste und wieder nach Süden. Beides bedeutet also zwei getrennte Reisen mit Kairo dazwischen.</p>')
body.append('<p>Mit einer Woche passt das gut: zuerst die Weiße Wüste, eine Nacht in Kairo, dann Siwa. Mit zwei oder drei Tagen ist die Weiße Wüste die Tour, die passt.</p>')

body.append('<h2>Die Fahrten, ehrlich</h2>')
body.append('<p>Kairo nach Bahariya ist eine gute Wüstenstraße mit einem Rastplatz unterwegs, und wir halten einmal. Vier bis fünf Stunden, je nachdem was der Verkehr in Kairo beim Rausfahren macht.</p>')
body.append('<p>Kairo nach Siwa ist ein ganzer Tag. Mautstraße bis El Alamein, Küstenstraße über Marsa Matruh, dann die lange leere Strecke nach Süden, mit einem Café etwa auf halber Strecke und sonst nicht viel. Wer sie fährt, sagt meist, die Fahrt gehöre zur Reise und sei gleichzeitig der Grund, vier Tage zu bleiben statt zwei.</p>')

body.append('<h2>Häufige Fragen</h2>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Ist Siwa besser als die Weiße Wüste?</h3>')
body.append('<p>Sie sind nicht vergleichbar. Siwa ist eine Stadt mit Quellen und Geschichte, die Weiße Wüste eine Landschaft, in der man campt. Wollen Sie schwimmen und durch eine Stadt laufen, fahren Sie nach Siwa. Wollen Sie die Kreideformationen und eine Nacht unter Sternen, in die Weiße Wüste.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Kann man Siwa als Tagesausflug ab Kairo machen?</h3>')
body.append('<p>Nein. Es sind rund 750 km je Richtung, ein Tagesausflug bedeutet sechzehn Stunden im Auto für wenige Stunden in der Oase. Drei Nächte sind die kürzeste sinnvolle Variante.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Wie viele Tage braucht man in Siwa?</h3>')
body.append('<p>Vier Tage für eine bequeme Reise, drei wenn Sie zwei lange Fahrten hintereinander akzeptieren. Zwei dieser Tage sind vor allem Fahrt.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Kann man Siwa und die Weiße Wüste verbinden?</h3>')
body.append('<p>Nur als zwei getrennte Reisen mit einer Nacht in Kairo dazwischen, weil die direkte Straße zwischen Bahariya und Siwa nicht die Strecke für Touristenfahrzeuge ist. Rechnen Sie eine Woche.</p>')
body.append('</div>')

body.append(our_pick_de('Wenn Sie vier Tage oder mehr haben und Quellen, Salzseen und eine Stadt zum Herumlaufen wollen, ist Siwa die bessere Reise.'))
body.append('<div class="wrap"><div class="cta"><h2>Zwei Tage reichen für die Weiße Wüste</h2>\n'
    '<p style="color:#d8cfc4">Abholung überall in Kairo oder Gizeh, eine Nacht zwischen der Kreide, am nächsten Abend zurück. Alles wird vorab schriftlich auf WhatsApp bestätigt.</p>\n'
    '<a data-placement="in-text" class="btn" href="' + WA + '" rel="noopener">Auf WhatsApp schreiben</a>'
    '<a class="btn btn2" href="/de/weisse-wueste-safari-2-tage/">Das ganze Programm</a></div></div>')

body.append('<div class="wrap"><h2>Weitere Ratgeber</h2>')
body.append(cards([
    ('/de/guides/tagesausflug-oder-uebernachtung-weisse-wueste/', '/img/tent-sunset.webp', 'Zelt im Sonnenuntergang in der Weißen Wüste', 846, 1128,
     'Tagesausflug oder Übernachtung?', 'Was ein Tagesausflug verpasst und warum die Nacht der eigentliche Punkt ist.'),
    ('/de/guides/kairo-weisse-wueste-anreise/', '/img/black-landcruiser-valley-overlook.webp', 'Ein 4x4 auf dem Grat über dem Wüstental', 900, 1200,
     'Von Kairo in die Weiße Wüste', 'Die Fahrt Etappe für Etappe und die zwei Wege in den Park.'),
    ('/de/guides/beste-reisezeit-weisse-wueste/', '/img/camp-sunrise.webp', 'Zelte im Sonnenaufgang in der Weißen Wüste', 1080, 1350,
     'Die beste Reisezeit', 'Wie sich die Reise mit den Jahreszeiten verändert, Monat für Monat.'),
]))
body.append('</div>')

body.append('<div class="wrap">')
body.append('<aside class="cite-us" style="margin-top:36px;background:#fffdf9;border:1px solid #e5dccf;border-radius:14px;padding:18px 20px">\n'
    '<h2 style="font-size:1.05rem;margin:0 0 8px">Diesen Ratgeber zitieren</h2>\n'
    '<p style="font-size:.9rem;color:#5a5044;margin:0 0 10px">Sie schreiben über die Weiße Wüste? Sie dürfen aus diesem Ratgeber zitieren, mit einem Link auf das Original:</p>\n'
    '<textarea readonly onclick="this.select()" style="width:100%;font:12px/1.5 monospace;padding:10px;border:1px solid #e5dccf;border-radius:8px;background:#f7f1e7" rows="2">'
    '&lt;a href=&quot;' + URL + '&quot;&gt;Weiße Wüste oder Siwa: welche Wüstentour passt zu Ihrer Reise? - Explore White Desert&lt;/a&gt;</textarea>\n</aside>')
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
    'title': 'Weiße Wüste oder Siwa? Welche Wüstentour ab Kairo passt',
    'desc': 'Siwa liegt rund 750 km von Kairo entfernt und braucht vier Tage, die Weiße Wüste 570 km und zwei. Ein ehrlicher Vergleich: was jede Tour gibt und für wen sie passt.',
    'og_image': 'https://explorewhitedesert.com/img/chalk-sunset-wide-1200.webp',
    'ld_headline': 'Weiße Wüste oder Siwa: welche Wüstentour passt zu Ihrer Reise?',
    'ld_desc': 'Ein ehrlicher Vergleich der beiden Wüstentouren ab Kairo: die Weiße Wüste in zwei Tagen, Siwa in vier, was jede gibt und wie die Fahrten sind.',
    'faq': [
        ('Ist Siwa besser als die Weiße Wüste?', 'Sie sind nicht vergleichbar. Siwa ist eine Stadt mit Quellen und Geschichte, die Weiße Wüste eine Landschaft, in der man campt. Wollen Sie schwimmen und durch eine Stadt laufen, fahren Sie nach Siwa. Wollen Sie die Kreideformationen und eine Nacht unter Sternen, in die Weiße Wüste.'),
        ('Kann man Siwa als Tagesausflug ab Kairo machen?', 'Nein. Es sind rund 750 km je Richtung, ein Tagesausflug bedeutet sechzehn Stunden im Auto für wenige Stunden in der Oase. Drei Nächte sind die kürzeste sinnvolle Variante.'),
        ('Wie viele Tage braucht man in Siwa?', 'Vier Tage für eine bequeme Reise, drei wenn Sie zwei lange Fahrten hintereinander akzeptieren. Zwei dieser Tage sind vor allem Fahrt.'),
        ('Kann man Siwa und die Weiße Wüste verbinden?', 'Nur als zwei getrennte Reisen mit einer Nacht in Kairo dazwischen, weil die direkte Straße zwischen Bahariya und Siwa nicht die Strecke für Touristenfahrzeuge ist. Rechnen Sie eine Woche.'),
    ],
    'hreflang': [('de', URL),
                 ('en', 'https://explorewhitedesert.com/guides/white-desert-or-siwa/'),
                 ('en-US', 'https://explorewhitedesert.com/guides/white-desert-or-siwa/'),
                 ('en-GB', 'https://explorewhitedesert.com/guides/white-desert-or-siwa/'),
                 ('en-AU', 'https://explorewhitedesert.com/guides/white-desert-or-siwa/'),
                 ('x-default', 'https://explorewhitedesert.com/guides/white-desert-or-siwa/')],
    'body': '\n'.join(body),
    'cite': '',
}
json.dump(cfg, open('/tmp/de1.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('ok', len(cfg['body']))
