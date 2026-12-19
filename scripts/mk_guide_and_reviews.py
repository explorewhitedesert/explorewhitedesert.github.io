#!/usr/bin/env python3
"""Build /your-guide/ and /ar/murshidak/, and complete /reviews/ to all 15 TripAdvisor reviews.

Sources:
  - /tmp/site/about/index.html            (English page shell: head, nav, footer)
  - /tmp/site/ar/men-nahnu/index.html     (Arabic page shell: RTL head, nav, footer)
  - os.path.join(ROOT, 'data/reviews15.json')                   (15 reviews scraped from the live TripAdvisor listing)
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
WA = ('https://wa.me/201278220004?text=Hello%21%20I%20was%20reading%20%22{title}%22%20on%20'
      'explorewhitedesert.com%20and%20I%20would%20like%20to%20ask%20about%20dates%20and%20the%20price.'
      '&utm_source=website&utm_medium=whatsapp&utm_campaign={campaign}')

# ---------------------------------------------------------------- guide page (EN)

EN_TITLE = "Your guide in the White Desert: Kareem (Kimo) Nasr"
EN_DESC = ("I'm Kareem, your Bedouin guide in the White Desert. Born in Bahariya Oasis, from a Bedouin "
           "family living there, guiding for twenty years, and I speak seven languages.")
EN_H1 = "I&rsquo;m your guide in the White Desert"

EN_MAIN = """
<main>

<header class="pg-head wrap">
<p class="kicker">Your guide</p>
<h1>%s</h1>
<p>Kareem Nasr &mdash; Kimo to the guests who have travelled with him. Born in Bahariya Oasis, from a Bedouin family living there, and guiding in the White Desert for twenty years.</p>
</header>
<div class="pg-body wrap">

<div class="kimo-card">
  <img src="/img/kimo-pop-2x.png" width="143" height="196" alt="Kareem, your guide in the White Desert" fetchpriority="high">
  <div class="kimo-say">
    <p>Welcome. I&rsquo;m Kareem, your Bedouin guide, from a Bedouin family living in Bahariya Oasis. I have been a guide for twenty years. My goal is that you enjoy yourself and have a good time, that you live the Bedouin way, and that you discover the beauty of the White Desert. You can talk to me directly on WhatsApp.</p>
  </div>
</div>

<div class="fact-row">
  <div class="fact"><b>20 years</b><span>guiding in the desert</span></div>
  <div class="fact"><b>7 languages</b><span>Arabic, English, French, Italian, German, Korean and Spanish</span></div>
  <div class="fact"><b>5.0 on TripAdvisor</b><span>from 15 reviews</span></div>
</div>

<h2>The family and the oasis</h2>
<p>Kimo was born in Bahariya Oasis, the string of villages at the edge of the Black Desert, and he lives there now. His family is Bedouin and has lived in the oasis for generations. The road out of Cairo through Bahariya towards Farafra and the White Desert is his own country: he grew up in it, and showing it to travellers is the family's work.</p>
<p>More about the family and the business: <a href="/about/">who we are</a>.</p>

<h2>Twenty years of guiding</h2>
<p>He has been a guide for twenty years, and he still takes guests out himself. What that means on the trip is not a script: which formation to stop at for the light, where the camp goes for the quiet, when the moon rises, and what the desert is like in each season.</p>

<h2>Seven languages</h2>
<p>Guests come from everywhere, and the team talks with them in Arabic, English, French, Italian, German, Korean and Spanish. In practice, the language you book in is the language you are looked after in.</p>

<h2>Who runs the trip</h2>
<p>The trips are run by Kimo and by guides from the oasis, people he knows and works with, who know the protected area and take the same care of the guests. You are not handed to a call centre or a middleman: you talk to the guide's own team on WhatsApp, and everything is confirmed with you in writing before you come.</p>

<h2>What the guests say</h2>
<p>Fifteen reviews on TripAdvisor, all five stars, written by the people who took the trip. They are quoted in full on <a href="/reviews/">the reviews page</a>, with names and dates, and the listing itself is linked there so you can check it.</p>

<h2>The trip he runs</h2>
<p>Two days and one night from Cairo: the Black Desert, Crystal Mountain and the Agabat Valley on the way in, a night camped among the chalk formations of the White Desert, and back to Cairo the next day. The full day-by-day programme is on <a href="/white-desert-safari-2-days/">the 2-day White Desert tour page</a>.</p>

<p class="wa-inline" style="text-align:center;margin:24px 0 4px"><a data-placement="in-text" href="%s" rel="noopener" style="display:inline-block;background:#1faa55;color:#fff;text-decoration:none;padding:10px 22px;border-radius:999px;font-weight:700;font-size:.95rem">Message Kimo on WhatsApp &rarr;</a></p>

</div>
<div class="pg-cta wrap">
<a data-placement="in-text" class="btn" href="%s" rel="noopener">Message us on WhatsApp</a>
<p class="note">Message us on WhatsApp and we will get back to you.</p>
</div>
</main>
""" % (EN_H1, WA.format(title="I%27m%20your%20guide%20in%20the%20White%20Desert", campaign="your-guide"),
       WA.format(title="I%27m%20your%20guide%20in%20the%20White%20Desert", campaign="your-guide"))

EN_STYLE = """<style>
.fact-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:24px 0}
.fact{background:#1d150d;border-radius:10px;padding:14px 16px}
.fact b{display:block;font-size:1.05rem;color:#fff}
.fact span{color:#c9bda9;font-size:.82rem}
.kimo-card{display:flex;gap:22px;align-items:flex-start;flex-wrap:wrap;margin:4px 0 26px;padding:20px;background:#fffdf9;border:1px solid rgba(43,28,16,.14);border-radius:16px}
.kimo-card img{width:143px;height:196px;max-width:100%;height:auto;aspect-ratio:143/196;object-fit:cover;border-radius:12px;flex:0 0 auto}
.kimo-say{flex:1 1 260px;min-width:0}
.kimo-say p{margin:0;font-size:1.06rem;line-height:1.6}
@media (max-width:520px){.kimo-card{flex-direction:column;align-items:center;text-align:left;gap:16px;padding:18px 16px}.kimo-card img{width:143px}}
</style>"""

EN_SCHEMA = {
    "@context": "https://schema.org",
    "@type": "ProfilePage",
    "name": "Your guide in the White Desert: Kareem (Kimo) Nasr",
    "url": "https://explorewhitedesert.com/your-guide/",
    "mainEntity": {
        "@type": "Person",
        "@id": "https://explorewhitedesert.com/your-guide/#kareem",
        "name": "Kareem Nasr",
        "alternateName": "Kimo",
        "jobTitle": "Bedouin guide",
        "description": ("Bedouin guide from a Bedouin family living in Bahariya Oasis, Egypt. "
                        "Guiding in the White Desert for twenty years."),
        "image": "https://explorewhitedesert.com/img/kimo-pop-2x.png",
        "url": "https://explorewhitedesert.com/your-guide/",
        "worksFor": {"@id": "https://explorewhitedesert.com/#business"},
        "homeLocation": {"@type": "Place", "name": "Bahariya Oasis, Giza Governorate, Egypt"},
        "knowsLanguage": ["ar", "en", "fr", "it", "de", "ko", "es"],
    },
}

# ---------------------------------------------------------------- guide page (AR)

AR_TITLE = "أنا مرشدك في الصحراء البيضاء: كريم نصر"
AR_DESC = ("أنا كريم، مرشدك البدوي في الصحراء البيضاء. من عائلة بدوية عائشة في الواحات البحرية، "
           "بشتغل مرشد من 20 سنة، وأتكلم 7 لغات.")
AR_H1 = "أنا مرشدك في الصحراء البيضاء"

AR_MAIN = """
<main>

<header class="pg-head wrap">
<p class="kicker">مرشدك</p>
<h1>%s</h1>
<p>كريم نصر &mdash; كيمو لكل اللي سافروا معاه. اتولد في الواحات البحرية، من عائلة بدوية عايشة هناك، وبيشتغل مرشد في الصحراء البيضاء من 20 سنة.</p>
</header>
<div class="pg-body wrap">

<div class="kimo-card">
  <img src="/img/kimo-pop-2x.png" width="143" height="196" alt="كريم، مرشدك في الصحراء البيضاء" fetchpriority="high">
  <div class="kimo-say">
    <p>أهلاً وسهلاً. أنا كريم، أنا مرشدك البدوي من عائلة بدوية عايشة في الواحات البحرية، بشتغل مرشد من 20 سنة. هدفي إنك تنبسط وتستمتع، تعيش الجو البدوي وتكتشف جمال الصحراء البيضاء. ممكن تكلمني مباشرة على واتساب.</p>
  </div>
</div>

<div class="fact-row">
  <div class="fact"><b>20 سنة</b><span>مرشد في الصحراء</span></div>
  <div class="fact"><b>7 لغات</b><span>العربية والإنجليزية والفرنسية والإيطالية والألمانية والكورية والإسبانية</span></div>
  <div class="fact"><b>5.0 على TripAdvisor</b><span>من 15 تقييمًا</span></div>
</div>

<h2>العائلة والواحة</h2>
<p>كيمو اتولد في الواحات البحرية وعايش فيها. عيلته بدوية وعايشة في الواحة من أجيال. الطريق من القاهرة عن طريق البحرية ناحية الفرافرة والصحراء البيضاء هو بلده: اتربى فيه، وبيوري المسافرين جماله من 20 سنة.</p>
<p>عن العيلة والشغل: <a href="/ar/men-nahnu/">من نحن</a>.</p>

<h2>عشرين سنة في المرشدة</h2>
<p>بيشتغل مرشد من 20 سنة، ولسه بينزل مع الجست بنفسه. اللي بيفرق في الرحلة مش كلام محفوظ: يقف فين عشان النور، وتحط الكامب فين عشان الهدوء، وإمتى يطلع القمر، والصحراء شكلها إيه في كل موسم.</p>

<h2>سبع لغات</h2>
<p>الجست بيجوا من كل حتة، والفريق بيتكلم معاهم بالعربي والإنجليزي والفرنسي والإيطالي والألماني والكوري والإسباني.</p>

<h2>مين اللي بينفذ الرحلة</h2>
<p>الرحلات بينفذها كيمو ومرشدين من الواحة، ناس هو يعرفهم وبيشتغل معاهم، عارفين المحمية وبيراعوا الجست بنفس الطريقة. مش هتتحول لمركز اتصالات ولا لوسيط: بتتكلم مع فريق المرشد على واتساب، وكل حاجة بتتأكد معاك في الكتابة قبل ما تيجي.</p>

<h2>الجست قالوا إيه</h2>
<p>15 تقييم على TripAdvisor، كلهم خمس نجوم، من الناس اللي عملوا الرحلة. التقييمات كاملة بأسماء أصحابها وتواريخها على <a href="/ar/taqyimat/">صفحة التقييمات</a>، وفيها لينك للإعلان نفسه عشان تتأكد بنفسك.</p>

<h2>الرحلة اللي بينفذها</h2>
<p>يومين وليلة من القاهرة: الصحراء السودا وجبل الكريستال ووادي أجبات في الطريق، وليلة في كامب بين تشكيلات الطباشير في الصحراء البيضاء، والعودة للقاهرة تاني يوم. البرنامج يوم بيوم على <a href="/ar/safari-al-sahra-al-bayda-yawman/">صفحة رحلة اليومين</a>.</p>

<p class="wa-inline" style="text-align:center;margin:24px 0 4px"><a data-placement="in-text" href="%s" rel="noopener" style="display:inline-block;background:#1faa55;color:#fff;text-decoration:none;padding:10px 22px;border-radius:999px;font-weight:700;font-size:.95rem">كلم كيمو على واتساب &rarr;</a></p>

</div>
<div class="pg-cta wrap">
<a data-placement="in-text" class="btn" href="%s" rel="noopener">راسلنا عبر واتساب</a>
<p class="note">نرد على واتساب في غضون 10 دقائق، على مدار 24 ساعة.</p>
</div>
</main>
""" % (AR_H1,
       WA.format(title="%D8%A3%D9%86%D8%A7%20%D9%85%D8%B1%D8%B4%D8%AF%D9%83%20%D9%81%D9%8A%20%D8%A7%D9%84%D8%B5%D8%AD%D8%B1%D8%A7%D8%A1%20%D8%A7%D9%84%D8%A8%D9%8A%D8%B6%D8%A7%D8%A1", campaign="ar-murshidak"),
       WA.format(title="%D8%A3%D9%86%D8%A7%20%D9%85%D8%B1%D8%B4%D8%AF%D9%83%20%D9%81%D9%8A%20%D8%A7%D9%84%D8%B5%D8%AD%D8%B1%D8%A7%D8%A1%20%D8%A7%D9%84%D8%A8%D9%8A%D8%B6%D8%A7%D8%A1", campaign="ar-murshidak"))

AR_SCHEMA = {
    "@context": "https://schema.org",
    "@type": "ProfilePage",
    "name": "أنا مرشدك في الصحراء البيضاء: كريم نصر",
    "url": "https://explorewhitedesert.com/ar/murshidak/",
    "inLanguage": "ar",
    "mainEntity": {
        "@type": "Person",
        "@id": "https://explorewhitedesert.com/your-guide/#kareem",
        "name": "كريم نصر",
        "alternateName": "كيمو",
        "jobTitle": "مرشد بدوي",
        "description": "مرشد بدوي من عائلة بدوية عايشة في الواحات البحرية، بيشتغل مرشد في الصحراء البيضاء من 20 سنة.",
        "image": "https://explorewhitedesert.com/img/kimo-pop-2x.png",
        "url": "https://explorewhitedesert.com/ar/murshidak/",
        "worksFor": {"@id": "https://explorewhitedesert.com/#business"},
        "homeLocation": {"@type": "Place", "name": "الواحات البحرية، الجيزة، مصر"},
        "knowsLanguage": ["ar", "en", "fr", "it", "de", "ko", "es"],
    },
}


def replace_head(html, lang, title, desc, canonical, alt_links):
    """Swap the page-specific head tags, leaving the site-wide blocks alone."""
    html = re.sub(r'<title>.*?</title>', '<title>%s</title>' % title, html, count=1)
    html = re.sub(r'<meta name="description" content=".*?">',
                  '<meta name="description" content="%s">' % desc, html, count=1)
    html = re.sub(r'<link rel="canonical" href=".*?">',
                  '<link rel="canonical" href="%s">' % canonical, html, count=1)
    # hreflang cluster: from the first alternate hreflang to the last one
    first = html.find('<link rel="alternate" hreflang=')
    last = html.find('<style>', first)
    cluster = ''.join('<link rel="alternate" hreflang="%s" href="%s">\n' % (l, u) for l, u in alt_links)
    html = html[:first] + cluster + html[last:]
    # og / twitter
    html = re.sub(r'<meta property="og:title" content=".*?">',
                  '<meta property="og:title" content="%s">' % title, html, count=1)
    html = re.sub(r'<meta property="og:description" content=".*?">',
                  '<meta property="og:description" content="%s">' % desc, html, count=1)
    html = re.sub(r'<meta property="og:url" content=".*?">',
                  '<meta property="og:url" content="%s">' % canonical, html, count=1)
    html = re.sub(r'<meta property="og:image:alt" content=".*?">',
                  '<meta property="og:image:alt" content="%s">' % title, html, count=1)
    html = re.sub(r'<meta name="twitter:title" content=".*?">',
                  '<meta name="twitter:title" content="%s">' % title, html, count=1)
    html = re.sub(r'<meta name="twitter:description" content=".*?">',
                  '<meta name="twitter:description" content="%s">' % desc, html, count=1)
    html = re.sub(r'<meta name="twitter:image:alt" content=".*?">',
                  '<meta name="twitter:image:alt" content="%s">' % title, html, count=1)
    # breadcrumb
    bc = ('{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
          '{"@type":"ListItem","position":1,"name":"Home","item":"https://explorewhitedesert.com/"},'
          '{"@type":"ListItem","position":2,"name":"%s","item":"%s"}]}' % (title.replace('"', '\\"'), canonical))
    html = re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema\.org","@type":"BreadcrumbList".*?</script>',
                  '<script type="application/ld+json">%s</script>' % bc, html, flags=re.S)
    if lang == 'ar':
        html = html.replace('<meta property="og:locale" content="en_US">',
                            '<meta property="og:locale" content="ar_EG">')
    return html


def build_guide(src_path, out_path, lang, title, desc, canonical, alt_links, main_html, schema, style):
    html = open(src_path, encoding='utf-8').read()
    html = replace_head(html, lang, title, desc, canonical, alt_links)
    # drop the old page-level ImageGallery/AboutPage schema, add ours
    html = re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema\.org","@type":"(?:ImageGallery|AboutPage)".*?</script>', '', html, flags=re.S)
    html = html.replace('</head>', '<script type="application/ld+json">%s</script>%s</head>'
                        % (json.dumps(schema, ensure_ascii=False, separators=(',', ':')), style))
    # main
    i, j = html.find('<main>'), html.find('</main>') + len('</main>')
    html = html[:i] + main_html.strip() + html[j:]
    # whatsapp campaign + quoted page title in the shared nav/footer links
    html = html.replace('utm_campaign=about', 'utm_campaign=your-guide')
    html = html.replace('utm_campaign=ar-men-nahnu', 'utm_campaign=ar-murshidak')
    # the quoted page title inside every wa.me prefill, nav and footer included
    html = html.replace('%22A%20Bedouin%20family%20from%20Bahariya%2C%20running%20desert%20trips%22',
                        '%22I%27m%20your%20guide%20in%20the%20White%20Desert%22')
    html = html.replace('%C2%AB%D8%B9%D8%A7%D8%A6%D9%84%D8%A9%20%D8%A8%D8%AF%D9%88%D9%8A%D8%A9%20%D9%85%D9%86%20%D8%A7%D9%84%D8%A8%D8%AD%D8%B1%D9%8A%D8%A9%D8%8C%20%D9%86%D9%86%D8%B8%D9%85%20%D8%B1%D8%AD%D9%84%D8%A7%D8%AA%20%D8%A7%D9%84%D8%B5%D8%AD%D8%B1%D8%A7%D8%A1%C2%BB',
                        '%C2%AB%D8%A3%D9%86%D8%A7%20%D9%85%D8%B1%D8%B4%D8%AF%D9%83%20%D9%81%D9%8A%20%D8%A7%D9%84%D8%B5%D8%AD%D8%B1%D8%A7%D8%A1%20%D8%A7%D9%84%D8%A8%D9%8A%D8%B6%D8%A7%D8%A1%C2%BB')
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    open(out_path, 'w', encoding='utf-8').write(html)
    return out_path


ALT = [("en", "https://explorewhitedesert.com/your-guide/"),
       ("ar", "https://explorewhitedesert.com/ar/murshidak/"),
       ("x-default", "https://explorewhitedesert.com/your-guide/")]

p1 = build_guide(os.path.join(ROOT, 'about/index.html'), os.path.join(ROOT, 'your-guide/index.html'),
                 'en', EN_TITLE, EN_DESC, "https://explorewhitedesert.com/your-guide/", ALT,
                 EN_MAIN, EN_SCHEMA, EN_STYLE)
p2 = build_guide(os.path.join(ROOT, 'ar/men-nahnu/index.html'), os.path.join(ROOT, 'ar/murshidak/index.html'),
                 'ar', AR_TITLE, AR_DESC, "https://explorewhitedesert.com/ar/murshidak/", ALT,
                 AR_MAIN, AR_SCHEMA, EN_STYLE)
print("built", p1, p2)

# ---------------------------------------------------------------- reviews page

MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August',
          'September', 'October', 'November', 'December']
TRAVEL = {'Solo': 'traveled solo', 'Friends': 'traveled with friends',
          'Couples': 'traveled as a couple', 'Family': 'traveled with family'}
TRANSLATED = {'Coastal61097400166': 'Korean', 'PARK BUMGYU': 'Korean', 'ALEN C': 'Turkish',
              'Pioneer07045445780': 'Turkish', 'Mehmetcan K': 'Turkish'}


def esc(t):
    return (t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
             .replace('"', '&quot;'))


def plain(t):
    """Unescape the smart quotes we scraped, so we can re-encode them consistently."""
    return t.replace('\u201c', '"').replace('\u201d', '"').strip().strip('"').strip()


reviews = json.load(open(os.path.join(ROOT, 'data/reviews15.json'), encoding='utf-8'))
cards, items = [], []
for n, r in enumerate(reviews, start=1):
    body = plain(r['body'])
    body_html = esc(body).replace('\n', '<br>')
    m = re.match(r'^([A-Z][a-z]+) (\d{1,2}), (\d{4})$', r['written'].replace('Written ', ''))
    written_iso = '%s-%02d-%02d' % (m.group(3), MONTHS.index(m.group(1)) + 1, int(m.group(2)))
    written_txt = '%d %s %s' % (int(m.group(2)), m.group(1), m.group(3))
    visit = r['visit']
    bits = [written_txt]
    kind = visit.split('\u2022')[1].strip() if '\u2022' in visit else ''
    if kind in TRAVEL:
        bits.append(TRAVEL[kind])
    if r['name'] in TRANSLATED:
        bits.append('translated from ' + TRANSLATED[r['name']])
    who = r['name'] + ' &mdash; ' + ' &middot; '.join(bits)
    cards.append('<div class="review-card"><div class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div>'
                 '<p class="rv-h"><b>%s</b></p><p>&ldquo;%s&rdquo;</p><div class="who">%s</div></div>'
                 % (esc(r['title']), body_html, who))
    items.append({"@type": "ListItem", "position": n, "item": {
        "@type": "Review",
        "itemReviewed": {"@id": "https://explorewhitedesert.com/#business"},
        "author": {"@type": "Person", "name": r['name']},
        "datePublished": written_iso,
        "name": r['title'],
        "reviewBody": body,
        "reviewRating": {"@type": "Rating", "ratingValue": 5, "bestRating": 5}}})

schema = {"@context": "https://schema.org", "@type": "ItemList",
          "name": "Reviews of Explore White Desert", "itemListElement": items}

rv_path = os.path.join(ROOT, 'reviews/index.html')
html = open(rv_path, encoding='utf-8').read()

# a light rule between reviews, in the site's own palette (the cards have no styling of their own)
html = html.replace('</style><section class="rv-photos wrap"',
                    '.review-card{border-top:1px solid rgba(43,28,16,.12);padding-top:18px;margin:22px 0}'
                    '.review-card:first-of-type{border-top:0;padding-top:0}'
                    '</style><section class="rv-photos wrap"')

start = html.find('<div class="review-card">')
end = html.find('<p style="margin-top:1.4rem">Twelve of our fifteen reviews')
assert start > 0 and end > start, (start, end)
tail = html.find('</p>', end) + len('</p>')
new_block = ''.join(cards) + ('<p style="margin-top:1.4rem">All fifteen of our reviews, quoted from '
                              '<a href="https://www.tripadvisor.com/Attraction_Review-g303850-d32977405-Reviews-'
                              'Explore_White_Desert_Bawiti-Bawiti_Giza_Governorate.html" rel="noopener">our '
                              'TripAdvisor listing</a>, in the words of the people who wrote them. Nothing edited. '
                              'Five were written in Korean or Turkish and are shown in the English translation '
                              'TripAdvisor displays; those are marked.</p>')
html = html[:start] + new_block + html[tail:]

html = re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema\.org","@type":"ItemList","name":"Reviews of Explore White Desert".*?</script>',
              '<script type="application/ld+json">%s</script>'
              % json.dumps(schema, ensure_ascii=False, separators=(',', ':')), html, flags=re.S)

# a link to the guide page from the reviews intro
html = html.replace('<p>Real words from real travelers, from our TripAdvisor listing "Explore White Desert Bawiti" in Bawiti.</p>',
                    '<p>Real words from real travelers, from our TripAdvisor listing "Explore White Desert Bawiti" in Bawiti. '
                    'The guide most of them are writing about: <a href="/your-guide/">Kareem (Kimo) Nasr, your guide in the White Desert</a>.</p>')

open(rv_path, 'w', encoding='utf-8').write(html)
print("reviews cards:", len(cards), "schema items:", len(items))
