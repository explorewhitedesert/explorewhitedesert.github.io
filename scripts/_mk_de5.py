#!/usr/bin/env python3
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import TH, TD, TDB, TBL, hero, our_pick_de

URL = 'https://explorewhitedesert.com/de/guides/weisse-wueste-im-winter/'
EN = 'https://explorewhitedesert.com/guides/white-desert-in-winter/'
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
body.append('<div class="crumbs"><a href="/de/">Startseite</a> &rsaquo; <a href="/de/guides/">Ratgeber</a> &rsaquo; Die Weiße Wüste im Winter</div>')
body.append(hero('/img/campfire-night.webp', 'Lagerfeuer und Zelte bei Nacht in der Weißen Wüste', 1200, 1593))
body.append('<h1>Die Weiße Wüste im Winter: was die Kälte wirklich mit der Reise macht</h1>')
body.append('<p class="meta">Explore White Desert &middot; Dezember 2026</p>')
body.append('<p class="lede">Winter ist die Saison, die alle buchen, und die Kälte ist das, was niemand so recht glaubt, bis die Sonne untergeht. Sie verdirbt die Reise nicht, aber sie verändert ihren Ablauf: wann Sie laufen, wann Sie essen und wie lang der Abend ist. Das passiert zwischen Dezember und Februar wirklich.</p>')
body.append(ASK)
body.append(WAINLINE)

body.append('<h2>Die zwei Temperaturen, die zählen</h2>')
body.append(TBL + '<thead><tr><th style="%s"></th><th style="%s">Winter in der Weißen Wüste</th></tr></thead><tbody>' % (TH, TH)
    + '<tr><td style="%s">Tagsüber</td><td style="%s">Sonnig und mild, im Januar um 20 C, im Dezember und Februar wärmer. Am Mittag reicht ein T-Shirt.</td></tr>' % (TDB, TD)
    + '<tr><td style="%s">Nach Sonnenuntergang</td><td style="%s">Es fällt schnell. Im Januar nachts 5 bis 7 C, bei einer Kältewelle weniger. Frost auf dem Zelt vor Sonnenaufgang ist möglich.</td></tr>' % (TDB, TD)
    + '<tr><td style="%s">Regen</td><td style="%s">Fast unbekannt. Der Himmel ist im Winter am klarsten, deshalb kommen Fotografen jetzt.</td></tr>' % (TDB, TD)
    + '</tbody></table>')

body.append('<h2>Was die Kälte einzeln verändert</h2>')
body.append('<p><b>Der Tag dreht sich um.</b> Im Sommer meidet man die Sonne, im Winter folgt man ihr. Mittag ist das beste Laufwetter des Jahres, die Kreide ist hell und die Luft klar, und ein windgeschützter Platz ist kälter als das offene Gelände. Wege zwischen den Formationen, die im Juni hart wären, sind im Januar leicht.</p>')
body.append('<p><b>Der Abend beginnt früher.</b> Die Wintertage sind kurz, das Camp steht also, bevor das Licht geht, und Sie sitzen am Feuer, während der Himmel noch wechselt. Das Abendessen kommt früher als erwartet, und die Nacht davor ist lang.</p>')
body.append('<p><b>Die Kälte kommt schnell, nicht allmählich.</b> Der Abfall beginnt, sobald die Sonne unten ist, und Wind lässt es schärfer wirken, als das Thermometer sagt. Die Regel, die funktioniert: Jacke anziehen, bevor die Sonne untergeht, nicht erst wenn Ihnen kalt ist. Eine Mütze bringt mehr als ein zweiter Pullover.</p>')
body.append('<p><b>Der Morgen ist feucht und kalt.</b> Frost auf dem Zelt, kalte Schuhe, wenn sie draußen standen, ein Telefon, das im Freien beleidigt ist. Schuhe ins Zelt, das Telefon in die Tasche. Der Sonnenaufgang lohnt das Aufstehen, und der Tee ist schon aufgesetzt.</p>')
body.append('<p><b>Die kalte Quelle ist wirklich kalt.</b> Sie liegt auf dem Weg hinein, und im Winter ist sie eher ein Schock als eine Erfrischung. Baden Sie, wenn Sie das mögen, und lassen Sie es ohne Scham aus. Es zählt niemand mit.</p>')
body.append('<p><b>Die Nacht ist lang.</b> Das ist der ehrliche Nachteil. Dreizehn Stunden Dunkelheit sind wunderbar, wenn Sie Feuer, Sterne und Gespräche mögen, und lang, wenn Sie etwas tun müssen. Nehmen Sie ein Buch mit, laden Sie herunter, was Sie brauchen, bevor Sie Kairo verlassen, und denken Sie daran: dort draußen gibt es ohnehin kein Netz.</p>')
body.append(WAINLINE)

body.append('<h2>Was die Kälte nicht verändert</h2>')
body.append('<p>Der Park bleibt offen, die Touren fahren den ganzen Winter. Es gibt keinen Regen, der etwas absagt, die Tage sind die bequemsten des Jahres zum Laufen, und der Himmel ist so klar wie sonst nie. Dezember bis Februar ist Hochsaison, und das hat Gründe.</p>')
body.append('<p>Was sich ändert, ist das Gepäck. Winter ist die einzige Saison, in der die Packliste zählt: eine echte Jacke, eine Mütze, warme Socken und geschlossene Schuhe für den Abend. Die ganze Liste steht in <a href="/de/guides/was-anziehen-weisse-wueste-winter/">was Sie im Winter anziehen</a>.</p>')

body.append('<h2>Was wir im Camp dagegen tun</h2>')
body.append('<p>Die Zelte stehen an einem windgeschützten Platz, bevor Sie ankommen. Drinnen gibt es eine Matratze und dicke Decken, und zusätzliche Decken, wenn Sie wollen. Das Abendessen wird über dem Feuer im Camp gekocht, das Feuer bleibt den Abend über an, und heißer Beduinentee steht eine Minute nach dem Hinsetzen vor Ihnen. Sie brauchen keine Expeditionsausrüstung, Sie brauchen Schichten.</p>')
body.append('<p>Wenn Sie einen Monat wählen: der ehrliche Vergleich der Monate steht in <a href="/de/guides/beste-reisezeit-weisse-wueste/">der besten Reisezeit</a>. Januar ist der kälteste und klarste, Dezember hat die kürzesten Tage, Februar ist der mildeste der drei.</p>')

body.append('<h2>Häufige Fragen</h2>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Wie kalt wird es nachts in der Weißen Wüste?</h3>')
body.append('<p>Im Januar, dem kältesten Monat, 5 bis 7 C, bei einer Kältewelle weniger. Frost auf dem Zelt vor Sonnenaufgang ist möglich. Dezember und Februar sind nachts meist etwas milder.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Brauche ich einen Schlafsack?</h3>')
body.append('<p>Nein. Im Camp gibt es Matratzen, dicke Decken und Schlafsäcke. Bringen Sie warme Kleidung für den Abend, das ist der Teil, den die meisten unterschätzen.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Ist der Winter die beste Zeit für die Weiße Wüste?</h3>')
body.append('<p>Für die meisten ja: bequeme Tage, klarer Himmel, die beste Sternenbeobachtung. Der Preis sind kalte Nächte und kurze Tage. Wenn Sie Kälte nicht mögen, sind Frühling und Herbst nachts milder.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Regnet es im Winter in der Weißen Wüste?</h3>')
body.append('<p>Fast nie. Regen ist so selten, dass man ihn erwähnt, wenn er kommt, und er schließt den Park nicht.</p>')
body.append('</div>')

body.append(our_pick_de('Wenn Sie Kälte nicht mögen, sind Frühling und Herbst nachts milder, um den Preis des klarsten Himmels.'))

body.append('<div class="wrap"><div class="cta"><h2>Der Winter ist die Saison dafür</h2>\n'
    '<p style="color:#d8cfc4">Zwei Tage ab Kairo, eine Nacht im Camp, alles vorab schriftlich auf WhatsApp bestätigt.</p>\n'
    '<a data-placement="in-text" class="btn" href="' + WA + '" rel="noopener">Auf WhatsApp schreiben</a>'
    '<a class="btn btn2" href="/de/weisse-wueste-safari-2-tage/">Das ganze Programm</a></div></div>')

body.append('<div class="wrap"><h2>Weitere Ratgeber</h2>')
body.append(cards([
    ('/de/guides/was-anziehen-weisse-wueste-winter/', '/img/campfire-kettle-night.webp', 'Kessel über dem Lagerfeuer bei Nacht in der Weißen Wüste', 1205, 1600,
     'Was Sie im Winter anziehen', 'Die ehrliche Liste mit Schichten und was zu Hause bleiben kann.'),
    ('/de/guides/beste-reisezeit-weisse-wueste/', '/img/camp-sunrise.webp', 'Zelte im Sonnenaufgang in der Weißen Wüste', 1080, 1350,
     'Die beste Reisezeit', 'Wie sich jeder Monat anfühlt, von Januar bis Dezember.'),
    ('/de/guides/weisse-wueste-im-dezember/', '/img/camp-tents-starry-night.webp', 'Zelte unter dem Sternenhimmel in der Weißen Wüste', 1280, 786,
     'Die Weiße Wüste im Dezember', 'Der Monat mit den kürzesten Tagen und den längsten Abenden am Feuer.'),
]))
body.append('</div>')

body.append('<div class="wrap">')
body.append('<aside class="cite-us" style="margin-top:36px;background:#fffdf9;border:1px solid #e5dccf;border-radius:14px;padding:18px 20px">\n'
    '<h2 style="font-size:1.05rem;margin:0 0 8px">Diesen Ratgeber zitieren</h2>\n'
    '<p style="font-size:.9rem;color:#5a5044;margin:0 0 10px">Sie schreiben über die Weiße Wüste? Sie dürfen aus diesem Ratgeber zitieren, mit einem Link auf das Original:</p>\n'
    '<textarea readonly onclick="this.select()" style="width:100%;font:12px/1.5 monospace;padding:10px;border:1px solid #e5dccf;border-radius:8px;background:#f7f1e7" rows="2">'
    '&lt;a href=&quot;' + URL + '&quot;&gt;Die Weiße Wüste im Winter: was die Kälte mit der Reise macht - Explore White Desert&lt;/a&gt;</textarea>\n</aside>')
body.append('<div class="ewd-plan" style="max-width:760px;margin:26px auto;padding:16px 20px;background:#fff;'
    'border:1px solid rgba(43,28,16,.12);border-radius:14px"><b>Reise planen:</b> '
    '<a href="/de/weisse-wueste-safari-2-tage/">2-Tage-Safari in die Weiße Wüste ab Kairo</a> &middot; '
    '<a href="/de/guides/was-anziehen-weisse-wueste-winter/">Was anziehen im Winter</a> &middot; '
    '<a href="/de/faq/">FAQ</a></div>')
body.append('<div class="ewd-wacta" style="max-width:760px;margin:26px auto;padding:18px 20px;background:#fff;'
    'border:1px solid rgba(43,28,16,.12);border-radius:14px;text-align:center">'
    '<p style="margin:0 0 10px;font-weight:700">Bereit für die Weiße Wüste? Schreiben Sie uns auf WhatsApp.</p>'
    '<a data-placement="in-text" href="' + WA + '" rel="noopener" style="display:inline-block;background:#1faa55;'
    'color:#fff;text-decoration:none;padding:12px 26px;border-radius:999px;font-weight:700">Auf WhatsApp buchen</a></div>')
body.append('</div>')

cfg = {
    'url': URL,
    'title': 'Weiße Wüste im Winter: was die Kälte mit der Reise macht',
    'desc': 'Milde Wintertage, nachts 5 bis 7 C im Januar und lange Abende. Was die Kälte an der Tour ändert, was nicht, und wie das Camp damit umgeht.',
    'og_image': 'https://explorewhitedesert.com/img/campfire-night.webp',
    'ld_headline': 'Die Weiße Wüste im Winter: was die Kälte wirklich mit der Reise macht',
    'ld_desc': 'Was der Winter an einer Tour in die Weiße Wüste ändert: milde Tage, 5 bis 7 C nachts, früher Sonnenuntergang, lange Abende und was das Camp dagegen tut.',
    'hreflang': [('de', URL), ('en', EN), ('en-US', EN), ('en-GB', EN), ('en-AU', EN), ('x-default', EN)],
    'faq': [
        ('Wie kalt wird es nachts in der Weißen Wüste?', 'Im Januar, dem kältesten Monat, 5 bis 7 C, bei einer Kältewelle weniger. Frost auf dem Zelt vor Sonnenaufgang ist möglich. Dezember und Februar sind nachts meist etwas milder.'),
        ('Brauche ich einen Schlafsack?', 'Nein. Im Camp gibt es Matratzen, dicke Decken und Schlafsäcke. Bringen Sie warme Kleidung für den Abend, das ist der Teil, den die meisten unterschätzen.'),
        ('Ist der Winter die beste Zeit für die Weiße Wüste?', 'Für die meisten ja: bequeme Tage, klarer Himmel, die beste Sternenbeobachtung. Der Preis sind kalte Nächte und kurze Tage. Wenn Sie Kälte nicht mögen, sind Frühling und Herbst nachts milder.'),
        ('Regnet es im Winter in der Weißen Wüste?', 'Fast nie. Regen ist so selten, dass man ihn erwähnt, wenn er kommt, und er schließt den Park nicht.'),
    ],
    'body': '\n'.join(body),
    'cite': '',
}
json.dump(cfg, open('/tmp/de5.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('ok', len(cfg['body']))
