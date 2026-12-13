#!/usr/bin/env python3
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import TH, TD, TDB, TBL, hero, our_pick_de

URL = 'https://explorewhitedesert.com/de/guides/weisse-wueste-veranstalter-waehlen/'
EN = 'https://explorewhitedesert.com/guides/how-to-choose-white-desert-operator/'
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
body.append('<div class="crumbs"><a href="/de/">Startseite</a> &rsaquo; <a href="/de/guides/">Ratgeber</a> &rsaquo; Veranstalter auswählen</div>')
body.append(hero('/img/guests-landcruiser.webp', 'Gäste mit unserem 4x4 und Campinggepäck in der Weißen Wüste', 928, 1238))
body.append('<h1>Wie Sie einen Veranstalter für die Weiße Wüste auswählen, und wie Sie einen schlechten erkennen</h1>')
body.append('<p class="meta">Explore White Desert &middot; Dezember 2026</p>')
body.append('<p class="lede">Fast jede Tour in die Weiße Wüste wird über WhatsApp verkauft, von jemandem, den Sie erst am Morgen der Abfahrt treffen. Das ist hier normal, und genau deshalb zählen die fünf Fragen unten mehr als die Fotos auf einer Website.</p>')
body.append(ASK)
body.append(WAINLINE)

body.append('<h2>Die fünf Fragen, die entscheiden</h2>')
body.append('<p>Stellen Sie sie, bevor Sie etwas bezahlen, und hören Sie darauf, wie konkret die Antwort ist. Ein Team, das jede Woche fährt, antwortet ohne Zögern. Ein Vermittler wird still oder nennt einen Firmennamen.</p>')
body.append('<ol>'
    '<li><b>Wer fährt mich, und ist er auch der Guide?</b> Ein lokales Team nennt den Namen und sagt, dass beides derselbe Mann ist. Gehören Fahrer und Guide zu zwei verschiedenen Firmen, fragen Sie, wer in der Wüste das Sagen hat.</li>'
    '<li><b>Auf welchen Namen läuft die Genehmigung, und über wen?</b> Touren in Bahariya laufen über Genehmigungen, die der örtliche Tourismusverband für einen registrierten Guide und ein registriertes Fahrzeug ausstellt. Fragen Sie nach dem Verband und danach, was an den Kontrollpunkten verlangt wird. Mehr dazu im Ratgeber, wie Sie die Tour <a href="/de/guides/weisse-wueste-tour-buchen/">buchen</a>.</li>'
    '<li><b>Was genau steht im Camp?</b> Zelte, Matratzen, Decken, Abendessen, Wasser, Frühstück, und ob der Guide die Nacht bei Ihnen bleibt. Eine echte Antwort enthält alles, ohne Nachfrage.</li>'
    '<li><b>Welches Fahrzeug, und wie viele Mitfahrer?</b> Ein 4x4 hat eine bestimmte Zahl Sitze. Genau hier wird eine billige Tour billig: acht Gäste in einem Auto mit sieben Plätzen.</li>'
    '<li><b>Wann zahle ich?</b> In Bahariya ist es üblich, nach der Tour zu zahlen, nicht Wochen vorher. Wer den vollen Betrag im Voraus will, sollte erklären, wofür und an wen.</li>'
    '</ol>')

body.append('<h2>Die Warnzeichen</h2>')
body.append('<ul>'
    '<li><b>Ein Preis weit unter allen anderen Angeboten.</b> Irgendetwas ist kleiner: das Auto, das Essen, die Zeit im Park oder die Genehmigung.</li>'
    '<li><b>Vollständige Zahlung im Voraus</b>, während alle anderen nach der Tour abrechnen.</li>'
    '<li><b>Kein Name, nur eine Seite.</b> Ein Instagram-Konto mit Fotos und keiner Antwort auf die Frage, wer fährt, ist kein Team, auf das man sich berufen kann.</li>'
    '<li><b>Eine Route, die „ganz wie Sie wollen" beschrieben wird</b>, ohne ein Wort zu Genehmigungen. Das ist das ernste Warnzeichen: wer sie nie erwähnt, hat es entweder noch nie gemacht oder will etwas überspringen.</li>'
    '<li><b>Erfundene Knappheit.</b> „Nur noch ein Zelt frei" für ein Datum in drei Monaten, in einer Wüste ohne feste Kapazität.</li>'
    '<li><b>Fotos, die nicht seine sind.</b> Prüfen Sie eines mit der Rückwärtssuche. Stockfotos ohne Menschen, ohne Auto und ohne Camp sind der Hinweis.</li>'
    '<li><b>Nur Fünf-Sterne-Bewertungen</b> aus den letzten drei Wochen.</li>'
    '</ul>')
body.append(WAINLINE)

body.append('<h2>Bewertungen richtig lesen</h2>')
body.append('<p>Eine Bewertung ist ein Durchschnitt, und der nützliche Teil ist die schlechteste. Lesen Sie die Ein- und Zwei-Sterne-Bewertungen und fragen Sie, was schiefging: der Guide, das Auto, das Essen, die Organisation. Prüfen Sie dann, ob die Bewertungen über Monate verteilt sind statt in einer Woche geballt, und ob die Leute, die sie geschrieben haben, weitere Bewertungen auf ihrem Profil haben.</p>')
body.append('<p>Wir stehen bei 5,0 auf TripAdvisor aus 16 Bewertungen. Lesen Sie sie selbst, auch die schwächsten. Nur diese Art Bewertung ist es wert, vertraut zu werden, wem auch immer sie gehört.</p>')

body.append('<h2>Vermittler oder lokales Team: was der Unterschied wirklich ist</h2>')
body.append('<p>Eine Agentur in Kairo, die eine Tour in die Weiße Wüste verkauft, ist kein Betrug. Die meisten geben an ein Team in Bahariya weiter, und Sie bekommen am Ende vielleicht denselben Guide, dasselbe Auto und dasselbe Camp, mit einer Marge obendrauf. Der Unterschied zeigt sich, wenn sich etwas ändert: Wetter, eine gesperrte Straße, ein kranker Guide, ein Gast, der umkehren will. Das Team, das die Tour fährt, entscheidet vor Ort. Ein Vermittler muss jemanden anrufen.</p>')
body.append('<p>Für die Agentur gibt es echte Gründe: eine Firmenrechnung, Kartenzahlung, ein Paket mit Hotels und Flügen oder eine Gruppe von dreißig. Wenn Sie das brauchen, nehmen Sie eine Agentur. Wenn Sie die Wüste selbst wollen, buchen Sie die Leute, die Sie hineinfahren.</p>')

body.append('<h2>Wie wir die fünf Fragen beantworten</h2>')
body.append(TBL + '<thead><tr><th style="%s">Frage</th><th style="%s">Unsere Antwort</th></tr></thead><tbody>' % (TH, TH)
    + '<tr><td style="%s">Wer fährt und führt</td><td style="%s">Derselbe Mann, ein Beduine aus Bawiti, der diese Strecke kennt, auf Arabisch und Englisch. Er bleibt über Nacht im Camp bei Ihnen.</td></tr>' % (TDB, TD)
    + '<tr><td style="%s">Genehmigung</td><td style="%s">Ausgestellt über den örtlichen Tourismusverband für einen registrierten Guide und ein registriertes Fahrzeug. Wir nennen Ihnen den Verband und den Namen Ihres Guides. Eine persönliche Lizenznummer können wir nicht schicken, weil die Genehmigung nicht so ausgestellt wird.</td></tr>' % (TDB, TD)
    + '<tr><td style="%s">Camp</td><td style="%s">Ein Zelt mit Matratze und dicken Decken, aufgebaut bevor Sie ankommen, ein privates Toilettenzelt wenige Schritte entfernt, Abendessen über dem Feuer im Camp, Wasser und Tee über den Tag, Frühstück bei Sonnenaufgang.</td></tr>' % (TDB, TD)
    + '<tr><td style="%s">Fahrzeug</td><td style="%s">Ein 4x4 für die Wüste, mit der Gruppengröße schriftlich bestätigt, bevor Sie Kairo verlassen.</td></tr>' % (TDB, TD)
    + '<tr><td style="%s">Zahlung</td><td style="%s">Nichts im Voraus. Keine Anzahlung, keine Karte, kein Zahlungslink. Sie halten den Termin per WhatsApp und zahlen am Ende der Tour.</td></tr>' % (TDB, TD)
    + '</tbody></table>')

body.append('<h2>Was wir nicht können</h2>')
body.append('<p>Wir können keine Lizenznummer schicken, weil die Genehmigung nicht so ausgestellt wird. Wir nehmen keine Karten. Für eine Gruppe von dreißig oder für eine Firmenrechnung sind wir nicht die richtige Adresse. Wenn eines davon Bedingung ist, ist eine lizenzierte Agentur in Kairo die richtige Wahl, und das sagen wir lieber vorher, als Sie in der Wüste zu enttäuschen.</p>')

body.append('<h2>Häufige Fragen</h2>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Woran erkenne ich, dass eine Tour seriös ist?</h3>')
body.append('<p>An den fünf Fragen. Ein echter Veranstalter antwortet konkret: wer fährt, auf welchen Namen die Genehmigung läuft, was im Camp ist, welches Fahrzeug und wann gezahlt wird. Unklarheit bei einer der fünf ist die Antwort.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Soll ich im Voraus zahlen?</h3>')
body.append('<p>In Bahariya ist es üblich, nach der Tour zu zahlen. Wer den vollen Betrag Wochen vorher will, sollte erklären, wofür er ist, wer ihn bekommt und was bei einer Absage passiert.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Ist eine billige Tour automatisch schlecht?</h3>')
body.append('<p>Nicht automatisch. Gespart wird an der Zahl der Leute im Auto, am Essen und an der Zeit im Park. Fragen Sie nach diesen drei Dingen, dann sagt Ihnen das billige Angebot selbst, was es ist.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Brauche ich überhaupt eine Tour?</h3>')
body.append('<p>Ja. Der Park verlangt einen Guide, eine Genehmigung und ein registriertes Fahrzeug, allein campen können Sie in der Weißen Wüste nicht. Wählen können Sie, wer Sie hineinfährt.</p>')
body.append('</div>')

body.append(our_pick_de('Wenn Sie eine Firmenrechnung, Kartenzahlung oder eine Gruppe von dreißig brauchen, ist eine lizenzierte Agentur in Kairo die richtige Adresse.',
                        heading='Unsere Empfehlung, wenn die fünf Fragen geklärt sind: die Tour in die Weiße Wüste'))

body.append('<div class="wrap"><div class="cta"><h2>Stellen Sie uns die fünf Fragen</h2>\n'
    '<p style="color:#d8cfc4">Schreiben Sie uns auf WhatsApp, und wir beantworten sie schriftlich, bevor Sie irgendetwas entscheiden. Es wird nichts im Voraus bezahlt.</p>\n'
    '<a data-placement="in-text" class="btn" href="' + WA + '" rel="noopener">Auf WhatsApp schreiben</a>'
    '<a class="btn btn2" href="/de/weisse-wueste-safari-2-tage/">Das ganze Programm</a></div></div>')

body.append('<div class="wrap"><h2>Weitere Ratgeber</h2>')
body.append(cards([
    ('/de/guides/weisse-wueste-tour-buchen/', '/img/black-desert-camp.webp', 'Beduincamp und 4x4 unter den dunklen Hügeln der Schwarzen Wüste', 1080, 810,
     'Die Tour buchen', 'Wie die Buchung abläuft, was vorab geklärt wird und was Sie nicht brauchen.'),
    ('/de/guides/weisse-wueste-oder-siwa/', '/img/chalk-sunset-wide-1200.webp', 'Kreideformationen der Weißen Wüste im Sonnenuntergang', 1200, 920,
     'Weiße Wüste oder Siwa?', 'Zwei Tage gegen vier, und wann Siwa die bessere Reise ist.'),
    ('/de/guides/tagesausflug-oder-uebernachtung-weisse-wueste/', '/img/tent-sunset.webp', 'Zelt im Sonnenuntergang in der Weißen Wüste', 846, 1128,
     'Tagesausflug oder Übernachtung?', 'Was ein Tagesausflug verpasst und warum die Nacht der Punkt ist.'),
]))
body.append('</div>')

body.append('<div class="wrap">')
body.append('<aside class="cite-us" style="margin-top:36px;background:#fffdf9;border:1px solid #e5dccf;border-radius:14px;padding:18px 20px">\n'
    '<h2 style="font-size:1.05rem;margin:0 0 8px">Diesen Ratgeber zitieren</h2>\n'
    '<p style="font-size:.9rem;color:#5a5044;margin:0 0 10px">Sie schreiben über die Weiße Wüste? Sie dürfen aus diesem Ratgeber zitieren, mit einem Link auf das Original:</p>\n'
    '<textarea readonly onclick="this.select()" style="width:100%;font:12px/1.5 monospace;padding:10px;border:1px solid #e5dccf;border-radius:8px;background:#f7f1e7" rows="2">'
    '&lt;a href=&quot;' + URL + '&quot;&gt;Wie Sie einen Veranstalter für die Weiße Wüste auswählen - Explore White Desert&lt;/a&gt;</textarea>\n</aside>')
body.append('<div class="ewd-plan" style="max-width:760px;margin:26px auto;padding:16px 20px;background:#fff;'
    'border:1px solid rgba(43,28,16,.12);border-radius:14px"><b>Reise planen:</b> '
    '<a href="/de/weisse-wueste-safari-2-tage/">2-Tage-Safari in die Weiße Wüste ab Kairo</a> &middot; '
    '<a href="/de/guides/weisse-wueste-tour-buchen/">Tour buchen</a> &middot; '
    '<a href="/de/faq/">FAQ</a></div>')
body.append('<div class="ewd-wacta" style="max-width:760px;margin:26px auto;padding:18px 20px;background:#fff;'
    'border:1px solid rgba(43,28,16,.12);border-radius:14px;text-align:center">'
    '<p style="margin:0 0 10px;font-weight:700">Bereit für die Weiße Wüste? Schreiben Sie uns auf WhatsApp.</p>'
    '<a data-placement="in-text" href="' + WA + '" rel="noopener" style="display:inline-block;background:#1faa55;'
    'color:#fff;text-decoration:none;padding:12px 26px;border-radius:999px;font-weight:700">Auf WhatsApp buchen</a></div>')
body.append('</div>')

cfg = {
    'url': URL,
    'title': 'Veranstalter für die Weiße Wüste auswählen (und schlechte erkennen)',
    'desc': 'Fünf Fragen, die ein Team aus Bahariya von einem Vermittler in Kairo trennen, die Warnzeichen, bei denen man absagt, und wie wir die fünf selbst beantworten.',
    'og_image': 'https://explorewhitedesert.com/img/guests-landcruiser.webp',
    'ld_headline': 'Wie Sie einen Veranstalter für die Weiße Wüste auswählen',
    'ld_desc': 'Fünf Fragen, die ein lokales Team in Bahariya von einem Vermittler unterscheiden, die Warnzeichen und wie wir selbst antworten.',
    'hreflang': [('de', URL), ('en', EN), ('en-US', EN), ('en-GB', EN), ('en-AU', EN), ('x-default', EN)],
    'faq': [
        ('Woran erkenne ich, dass eine Tour seriös ist?', 'An den fünf Fragen. Ein echter Veranstalter antwortet konkret: wer fährt, auf welchen Namen die Genehmigung läuft, was im Camp ist, welches Fahrzeug und wann gezahlt wird. Unklarheit bei einer der fünf ist die Antwort.'),
        ('Soll ich im Voraus zahlen?', 'In Bahariya ist es üblich, nach der Tour zu zahlen. Wer den vollen Betrag Wochen vorher will, sollte erklären, wofür er ist, wer ihn bekommt und was bei einer Absage passiert.'),
        ('Ist eine billige Tour automatisch schlecht?', 'Nicht automatisch. Gespart wird an der Zahl der Leute im Auto, am Essen und an der Zeit im Park. Fragen Sie nach diesen drei Dingen, dann sagt Ihnen das billige Angebot selbst, was es ist.'),
        ('Brauche ich überhaupt eine Tour?', 'Ja. Der Park verlangt einen Guide, eine Genehmigung und ein registriertes Fahrzeug, allein campen können Sie in der Weißen Wüste nicht. Wählen können Sie, wer Sie hineinfährt.'),
    ],
    'body': '\n'.join(body),
    'cite': '',
}
json.dump(cfg, open('/tmp/de3.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('ok', len(cfg['body']))
