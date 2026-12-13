#!/usr/bin/env python3
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import TH, TD, TDB, TBL, hero, our_pick_de

URL = 'https://explorewhitedesert.com/de/guides/weisse-wueste-oder-fayoum/'
EN = 'https://explorewhitedesert.com/guides/white-desert-or-fayoum/'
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
body.append('<div class="crumbs"><a href="/de/">Startseite</a> &rsaquo; <a href="/de/guides/">Ratgeber</a> &rsaquo; Weiße Wüste oder Fayoum?</div>')
body.append(hero('/img/mushroom-chicken-golden-wide.webp', 'Kreideformationen im goldenen Abendlicht in der Weißen Wüste', 1080, 810))
body.append('<h1>Weiße Wüste oder Fayoum: zwei Tage gegen einen</h1>')
body.append('<p class="meta">Explore White Desert &middot; Dezember 2026</p>')
body.append('<p class="lede">Fayoum ist die Wüste, die man ab Kairo an einem Tag schafft. Die Weiße Wüste braucht eine Nacht. Wenn es bei Ihrer Entscheidung vor allem um Zeit geht, ist das hier der ehrliche Vergleich: was jede Tour gibt, wie viel Fahrt jede kostet und wann die andere die bessere Wahl ist.</p>')
body.append(ASK)
body.append(WAINLINE)

body.append('<h2>Die kurze Antwort</h2>')
body.append(TBL + '<thead><tr><th style="%s"></th><th style="%s">Fayoum</th><th style="%s">Weiße Wüste</th></tr></thead><tbody>' % (TH, TH, TH)
    + '<tr><td style="%s">Entfernung ab Kairo</td><td style="%s">Rund 100 km bis Fayoum-Stadt, 130 bis 170 km bis Wadi El Rayan</td><td style="%s">Rund 570 km, davon 370 km bis Bahariya</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">Fahrzeit je Richtung</td><td style="%s">2 bis 3 Stunden</td><td style="%s">4 bis 5 Stunden</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">Benötigte Zeit</td><td style="%s">Ein langer Tag</td><td style="%s">Zwei Tage, eine Nacht</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">Was es ist</td><td style="%s">Eine Oase mit Seen, Wasserfällen, Töpferdorf und Fossilienfeldern</td><td style="%s">Ein Nationalpark aus Kreideformationen, leer in jede Richtung</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">Wo Sie schlafen</td><td style="%s">In Kairo, noch am selben Abend</td><td style="%s">Im Zelt im Camp zwischen der Kreide</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">Passt zu</td><td style="%s">Einem freien Tag, gemischten Altersgruppen, niemandem, der campen will</td><td style="%s">Einer Nacht außerhalb der Stadt und einer Landschaft, die es sonst nicht gibt</td></tr>' % (TDB, TD, TD)
    + '</tbody></table>')

body.append('<h2>Was Fayoum gibt</h2>')
body.append('<p>Fayoum liegt rund 100 km südwestlich von Kairo und ist die nächste echte Wüste zur Stadt. Darin: der Karun-See mit seinen Vögeln, die Wasserfälle von Wadi El Rayan, die Dünen und der Magic Lake, die Töpferwerkstätten im Dorf Tunis und Wadi El Hitan, das Tal der Wale, wo die Skelette von Walen offen liegen, die vor vierzig Millionen Jahren hier schwammen. Seit 2005 ist es UNESCO-Welterbe.</p>')
body.append('<p>Der Haken ist die Größe. Die Ziele liegen über ein Schutzgebiet verteilt, die letzte Strecke nach Wadi El Hitan ist eine Piste, für die man einen 4x4 will, und ein Tagesausflug, der alles sehen möchte, verbringt viel davon im Auto. Zwei oder drei Stopps in Ruhe sind besser als sechs in Eile.</p>')

body.append('<h2>Was die Weiße Wüste gibt</h2>')
body.append('<p>Die Weiße Wüste ist etwas anderes: Kreide, die der Wind zu Pilzen und Bögen geschliffen hat, ein Park ohne Dörfer und eine Nacht, die Fayoum nicht bietet. Sonnenuntergang auf der Kreide, Abendessen im Camp, ein Himmel ohne Stadtlicht, Sonnenaufgang über den Formationen und am nächsten Abend zurück nach Kairo.</p>')
body.append('<p>Es sind 370 km Schnellstraße bis Bahariya und dann Pisten, rund 570 km insgesamt. Diese Entfernung ist der Grund, warum es zwei Tage braucht und warum es sich so leer anfühlt.</p>')
body.append(WAINLINE)

body.append('<h2>Wann Fayoum die bessere Wahl ist</h2>')
body.append('<ul>'
    '<li><b>Sie haben einen Tag.</b> Fayoum funktioniert als Tagesausflug, die Weiße Wüste ehrlicherweise nicht.</li>'
    '<li><b>Sie wollen Wasser und Grün.</b> Wasserfälle, ein See, Palmen und ein Mittagessen im Dorf gehören dazu.</li>'
    '<li><b>Sie reisen mit Menschen, die nicht campen.</b> Sie schlafen am selben Abend wieder in Kairo.</li>'
    '<li><b>Sie wollen Fossilien.</b> Wadi El Hitan ist einzigartig in Ägypten, und in der Weißen Wüste gibt es nichts Vergleichbares.</li>'
    '<li><b>Sie wollen weniger Fahrt, weniger Zeit, weniger Organisation.</b></li>'
    '</ul>')

body.append('<h2>Wann die Weiße Wüste die bessere Wahl ist</h2>')
body.append('<ul>'
    '<li><b>Sie können eine Nacht freimachen.</b> Die Weiße Wüste ist ein Nachterlebnis, ein Tagesausflug verpasst das meiste.</li>'
    '<li><b>Sie wollen die Landschaft:</b> Kreideformationen, Schwarze Wüste, Kristallberg und Agabat-Tal auf dem Weg hinein.</li>'
    '<li><b>Sie wollen Sterne.</b> Fayoum liegt eine Stunde von einer Stadt mit zwanzig Millionen Menschen, die Weiße Wüste nicht.</li>'
    '<li><b>Sie wollen, dass sich Wüste wie Wüste anfühlt</b>: leer, still und nachts kalt.</li>'
    '</ul>')

body.append('<h2>Geht beides?</h2>')
body.append('<p>Ja, und mit drei Tagen ist es eine gute Kombination. Fayoum als Tagesausflug an einem Tag, die Weiße Wüste als Übernachtung an den zwei folgenden. Beide starten in derselben Stadt und fahren in verschiedene Richtungen, es geht also keine Fahrt verloren. Achten Sie nur auf den Rückkehrtag aus der Weißen Wüste: Sie sind gegen 17 bis 18 Uhr in Kairo, planen Sie danach kein Museum und keinen Flug.</p>')

body.append('<h2>Häufige Fragen</h2>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Fayoum oder Weiße Wüste als Tagesausflug?</h3>')
body.append('<p>Fayoum, ohne Frage. Zwei bis drei Stunden je Richtung statt vier bis fünf, und die Ziele liegen nah genug beieinander für einen Tag. Einen Tagesausflug in die Weiße Wüste gibt es, er bedeutet zehn Stunden Auto für wenige Stunden im Park.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Ist Fayoum eine Wüste?</h3>')
body.append('<p>Teilweise. Es ist eine landwirtschaftliche Senke mit See und Dörfern, von Wüste umschlossen, und das Schutzgebiet um Wadi El Rayan und Wadi El Hitan ist echte Wüste. Wenn Sie das leere Wüstengefühl wollen, ist das die Weiße Wüste.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Wie weit ist Fayoum von Kairo entfernt?</h3>')
body.append('<p>Rund 100 km bis Fayoum-Stadt, eineinhalb bis zwei Stunden. Wadi El Rayan liegt je nach Route bei 130 bis 170 km, Wadi El Hitan bei rund 190 km, etwa drei Stunden mit dem letzten Stück auf der Piste.</p>')
body.append('</div>')

body.append(our_pick_de('Wenn Sie nur einen Tag haben oder jemand in der Gruppe nicht campen will, ist Fayoum die bessere Wahl.'))

body.append('<div class="wrap"><div class="cta"><h2>Die eine Nacht macht den Unterschied</h2>\n'
    '<p style="color:#d8cfc4">Die Weiße Wüste in zwei Tagen ab Kairo, Abholung an Ihrer Adresse, am nächsten Abend zurück. Alles vorab schriftlich auf WhatsApp bestätigt.</p>\n'
    '<a data-placement="in-text" class="btn" href="' + WA + '" rel="noopener">Auf WhatsApp schreiben</a>'
    '<a class="btn btn2" href="/de/weisse-wueste-safari-2-tage/">Das ganze Programm</a></div></div>')

body.append('<div class="wrap"><h2>Weitere Ratgeber</h2>')
body.append(cards([
    ('/de/guides/weisse-wueste-oder-siwa/', '/img/chalk-sunset-wide-1200.webp', 'Kreideformationen der Weißen Wüste im Sonnenuntergang', 1200, 920,
     'Weiße Wüste oder Siwa?', 'Der andere Vergleich: zwei Tage gegen vier, und wann Siwa gewinnt.'),
    ('/de/guides/tagesausflug-oder-uebernachtung-weisse-wueste/', '/img/tent-sunset.webp', 'Zelt im Sonnenuntergang in der Weißen Wüste', 846, 1128,
     'Tagesausflug oder Übernachtung?', 'Was ein Tagesausflug verpasst und warum die Nacht der Punkt ist.'),
    ('/de/guides/beste-reisezeit-weisse-wueste/', '/img/camp-sunrise.webp', 'Zelte im Sonnenaufgang in der Weißen Wüste', 1080, 1350,
     'Die beste Reisezeit', 'Wie sich die Reise mit den Jahreszeiten verändert, Monat für Monat.'),
]))
body.append('</div>')

body.append('<div class="wrap">')
body.append('<aside class="cite-us" style="margin-top:36px;background:#fffdf9;border:1px solid #e5dccf;border-radius:14px;padding:18px 20px">\n'
    '<h2 style="font-size:1.05rem;margin:0 0 8px">Diesen Ratgeber zitieren</h2>\n'
    '<p style="font-size:.9rem;color:#5a5044;margin:0 0 10px">Sie schreiben über die Weiße Wüste? Sie dürfen aus diesem Ratgeber zitieren, mit einem Link auf das Original:</p>\n'
    '<textarea readonly onclick="this.select()" style="width:100%;font:12px/1.5 monospace;padding:10px;border:1px solid #e5dccf;border-radius:8px;background:#f7f1e7" rows="2">'
    '&lt;a href=&quot;' + URL + '&quot;&gt;Weiße Wüste oder Fayoum: zwei Tage gegen einen - Explore White Desert&lt;/a&gt;</textarea>\n</aside>')
body.append('<div class="ewd-plan" style="max-width:760px;margin:26px auto;padding:16px 20px;background:#fff;'
    'border:1px solid rgba(43,28,16,.12);border-radius:14px"><b>Reise planen:</b> '
    '<a href="/de/weisse-wueste-safari-2-tage/">2-Tage-Safari in die Weiße Wüste ab Kairo</a> &middot; '
    '<a href="/de/guides/weisse-wueste-oder-siwa/">Weiße Wüste oder Siwa</a> &middot; '
    '<a href="/de/faq/">FAQ</a></div>')
body.append('<div class="ewd-wacta" style="max-width:760px;margin:26px auto;padding:18px 20px;background:#fff;'
    'border:1px solid rgba(43,28,16,.12);border-radius:14px;text-align:center">'
    '<p style="margin:0 0 10px;font-weight:700">Bereit für die Weiße Wüste? Schreiben Sie uns auf WhatsApp.</p>'
    '<a data-placement="in-text" href="' + WA + '" rel="noopener" style="display:inline-block;background:#1faa55;'
    'color:#fff;text-decoration:none;padding:12px 26px;border-radius:999px;font-weight:700">Auf WhatsApp buchen</a></div>')
body.append('</div>')

cfg = {
    'url': URL,
    'title': 'Weiße Wüste oder Fayoum? Zwei Tage gegen einen',
    'desc': 'Fayoum ist ein Tagesausflug ab Kairo, die Weiße Wüste braucht eine Nacht. Ein ehrlicher Vergleich: was jede Tour gibt, wie viel Fahrt sie kostet und wann Fayoum gewinnt.',
    'og_image': 'https://explorewhitedesert.com/img/mushroom-chicken-golden-wide.webp',
    'ld_headline': 'Weiße Wüste oder Fayoum: zwei Tage gegen einen',
    'ld_desc': 'Ein ehrlicher Vergleich der beiden Wüstentage ab Kairo: Fayoum an einem Tag, die Weiße Wüste in zwei, was jede gibt und wann welche die bessere Wahl ist.',
    'hreflang': [('de', URL), ('en', EN), ('en-US', EN), ('en-GB', EN), ('en-AU', EN), ('x-default', EN)],
    'faq': [
        ('Fayoum oder Weiße Wüste als Tagesausflug?', 'Fayoum, ohne Frage. Zwei bis drei Stunden je Richtung statt vier bis fünf, und die Ziele liegen nah genug beieinander für einen Tag. Einen Tagesausflug in die Weiße Wüste gibt es, er bedeutet zehn Stunden Auto für wenige Stunden im Park.'),
        ('Ist Fayoum eine Wüste?', 'Teilweise. Es ist eine landwirtschaftliche Senke mit See und Dörfern, von Wüste umschlossen, und das Schutzgebiet um Wadi El Rayan und Wadi El Hitan ist echte Wüste. Wenn Sie das leere Wüstengefühl wollen, ist das die Weiße Wüste.'),
        ('Wie weit ist Fayoum von Kairo entfernt?', 'Rund 100 km bis Fayoum-Stadt, eineinhalb bis zwei Stunden. Wadi El Rayan liegt je nach Route bei 130 bis 170 km, Wadi El Hitan bei rund 190 km, etwa drei Stunden mit dem letzten Stück auf der Piste.'),
        ('Kann man Fayoum und die Weiße Wüste verbinden?', 'Ja, über drei Tage: Fayoum als Tagesausflug, dann die Weiße Wüste als Übernachtung. Beide starten in Kairo in verschiedene Richtungen, es geht also keine Fahrt verloren.'),
    ],
    'body': '\n'.join(body),
    'cite': '',
}
json.dump(cfg, open('/tmp/de2.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('ok', len(cfg['body']))
