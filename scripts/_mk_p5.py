#!/usr/bin/env python3
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import ASK, WAINLINE, TH, TD, TDB, TBL, cards, cta, plan, WACTA, hero, our_pick

URL = 'https://explorewhitedesert.com/guides/white-desert-in-winter/'

body = []
body.append('<div class="wrap">')
body.append('<div class="crumbs"><a href="/">Home</a> &rsaquo; <a href="/guides/">Guides</a> &rsaquo; The White Desert in winter</div>')
body.append(hero('/img/campfire-night.webp', 'Campfire and tents at night in the White Desert', 1200, 1593))
body.append('<h1>The White Desert in winter: what the cold actually does to the trip</h1>')
body.append('<p class="meta">Explore White Desert &middot; December 2026</p>')
body.append('<p class="lede">Winter is the season everyone books, and the cold is the thing nobody quite believes until the sun goes down. It does not spoil the trip, but it changes its shape: when you walk, when you eat, and how long the evening is. Here is what actually happens between December and February.</p>')
body.append(ASK)
body.append(WAINLINE)

body.append('<h2>The two temperatures you need to know</h2>')
body.append(TBL + '<thead><tr><th style="%s"></th><th style="%s">Winter in the White Desert</th></tr></thead><tbody>' % (TH, TH)
    + '<tr><td style="%s">Daytime</td><td style="%s">Sunny and mild, around 20 C in January, warmer in December and February. T-shirt weather by midday.</td></tr>' % (TDB, TD)
    + '<tr><td style="%s">After sunset</td><td style="%s">It drops fast. Expect 5 to 7 C at night in January, and colder in a snap. Frost on the tent before sunrise is possible.</td></tr>' % (TDB, TD)
    + '<tr><td style="%s">Rain</td><td style="%s">Almost unheard of. The sky is at its clearest in winter, which is why photographers come now.</td></tr>' % (TDB, TD)
    + '</tbody></table>')

body.append('<h2>What the cold changes, one by one</h2>')
body.append('<p><b>The day inverts.</b> In summer you hide from the sun. In winter you follow it. Midday is the best walking weather of the year, the chalk is bright and the air is clean, and a sheltered spot out of the wind is colder than the open ground. Walks among the formations that would be punishing in June are easy in January.</p>')
body.append('<p><b>The evening starts earlier.</b> Winter days are short, so the camp is set before the light goes and you are at the fire while the sky is still changing. Dinner comes earlier than you expect, and the night in front of you is long.</p>')
body.append('<p><b>The cold arrives quickly, not gradually.</b> The drop starts as soon as the sun is down, and wind makes it feel sharper than the thermometer says. The rule that works: put the jacket on before the sun goes, not after you are cold. A hat makes more difference than a second jumper.</p>')
body.append('<p><b>The morning is wet and cold.</b> Frost on the tent, cold boots if you left them outside, a phone that sulks if it slept in the open. Keep boots inside the tent and the phone in a pocket. Sunrise is worth getting up for, and the tea is already on.</p>')
body.append('<p><b>The cold spring is genuinely cold.</b> It is on the route on the way in, and in winter it is a shock rather than a refreshment. Swim if you enjoy that, and skip it without shame. Nobody is counting.</p>')
body.append('<p><b>The night is long.</b> That is the honest downside. Thirteen hours of dark is wonderful if you like fire, stars and talking, and tedious if you need to be doing something. Bring a book, download what you need before you leave Cairo, and remember there is no signal out there anyway.</p>')
body.append(WAINLINE)

body.append('<h2>What the cold does not change</h2>')
body.append('<p>The park stays open and the trips run all winter. There is no rain to cancel anything, the days are the most comfortable of the year for walking, and the sky is the clearest it gets. December to February is high season for a reason.</p>')
body.append('<p>What it does change is what you carry. Winter is the one season where the packing list matters: a real jacket, a hat, warm socks and closed shoes for the evening. The full list is in <a href="/guides/what-to-wear-white-desert-winter/">what to wear in winter</a>.</p>')

body.append('<h2>What we do about it at camp</h2>')
body.append('<p>The tents go up in a spot sheltered from the wind, before you arrive. Inside there is a mattress and thick blankets, and extra bedding if you want it. Dinner is cooked on the fire at camp, the fire is kept going through the evening, and there is hot Bedouin tea in your hand within a minute of you sitting down. You do not need expedition kit; you need layers.</p>')
body.append('<p>If you are choosing a month, the honest guide to each one is in <a href="/guides/best-time-to-visit-white-desert/">the best time to visit</a>. January is the coldest and clearest, December has the shortest days, February is the mildest of the three.</p>')

body.append('<h2>Questions people ask</h2>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">How cold is the White Desert at night in winter?</h3>')
body.append('<p>Around 5 to 7 C in January, the coldest month, and colder in a snap. Frost on the tent before sunrise is possible. December and February are usually a little milder at night.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Do I need a sleeping bag?</h3>')
body.append('<p>No. The camp has mattresses, thick blankets and sleeping bags. Bring warm clothes for the evening, which is the part people underestimate.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Is winter the best time to visit the White Desert?</h3>')
body.append('<p>For most people, yes: comfortable days, clear skies, the best stargazing. The trade is cold nights and short days. If you hate the cold, spring and autumn are milder at night.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Does it rain in the White Desert in winter?</h3>')
body.append('<p>Almost never. Rain is rare enough that it is worth mentioning when it happens, and it does not close the park.</p>')
body.append('</div>')

body.append(our_pick('If you hate the cold, spring and autumn are milder at night, at the cost of the clearest skies.'))
body.append(cta('Winter is the season for it',
                'Two days from Cairo, one night at the camp, everything confirmed in writing on WhatsApp before you travel.',
                '/white-desert-safari-2-days/', 'Read the full program'))

body.append('<div class="wrap"><h2>More guides</h2>')
body.append(cards([
    ('/guides/what-to-wear-white-desert-winter/', '/img/campfire-kettle-night.webp', 'Kettle on the campfire at night in the White Desert', 1205, 1600,
     'What to Wear in Winter', 'The honest layering list, and what you can leave at home.'),
    ('/guides/best-time-to-visit-white-desert/', '/img/camp-sunrise.webp', 'Tents at sunrise in the White Desert', 1080, 1350,
     'Best Time to Visit', 'What each month actually feels like, from January to December.'),
    ('/guides/white-desert-in-january/', '/img/camp-tents-starry-night.webp', 'Tents under a starry sky in the White Desert', 1280, 786,
     'The White Desert in January', 'The coldest, clearest month, with the best stargazing of the season.'),
]))
body.append('</div>')

body.append('<div class="wrap">')
body.append('<aside class="cite-us" style="margin-top:36px;background:#fffdf9;border:1px solid #e5dccf;border-radius:14px;padding:18px 20px">\n'
    '<h2 style="font-size:1.05rem;margin:0 0 8px">Cite this guide</h2>\n'
    '<p style="font-size:.9rem;color:#5a5044;margin:0 0 10px">Writing about the White Desert? You are welcome to quote this guide with a link back to the original:</p>\n'
    '<textarea readonly onclick="this.select()" style="width:100%;font:12px/1.5 monospace;padding:10px;border:1px solid #e5dccf;border-radius:8px;background:#f7f1e7" rows="2">'
    '&lt;a href=&quot;' + URL + '&quot;&gt;The White Desert in winter: what the cold actually does to the trip - Explore White Desert&lt;/a&gt;</textarea>\n</aside>')
body.append(plan([('/white-desert-safari-2-days/', '2-day White Desert safari from Cairo'),
                  ('/guides/what-to-wear-white-desert-winter/', 'What to wear in winter'),
                  ('/guides/best-time-to-visit-white-desert/', 'Best time to visit'),
                  ('/faq/', 'FAQ')]))
body.append(WACTA)
body.append('</div>')

cfg = {
    'title': 'White Desert in Winter: What the Cold Does to the Trip',
    'desc': 'Winter days in the White Desert are mild, the nights drop to 5 to 7 C and the evenings are long. What the cold changes about the trip, and what it does not.',
    'og_image': 'https://explorewhitedesert.com/img/campfire-night.webp',
    'ld_headline': 'The White Desert in winter: what the cold actually does to the trip',
    'ld_desc': 'What winter changes about a White Desert trip: the mild days, the 5 to 7 C nights, the early sunset, the long evenings and what the camp does about it.',
    'faq': [
        ('How cold is the White Desert at night in winter?', 'Around 5 to 7 C in January, the coldest month, and colder in a snap. Frost on the tent before sunrise is possible. December and February are usually a little milder at night.'),
        ('Do I need a sleeping bag for the White Desert in winter?', 'No. The camp has mattresses, thick blankets and sleeping bags. Bring warm clothes for the evening, which is the part people underestimate.'),
        ('Is winter the best time to visit the White Desert?', 'For most people, yes: comfortable days, clear skies, the best stargazing. The trade is cold nights and short days. If you hate the cold, spring and autumn are milder at night.'),
        ('Does it rain in the White Desert in winter?', 'Almost never. Rain is rare enough that it is worth mentioning when it happens, and it does not close the park.'),
    ],
    'hreflang': [('en', URL), ('en-US', URL), ('en-GB', URL), ('en-AU', URL),
                 ('de', 'https://explorewhitedesert.com/de/guides/weisse-wueste-im-winter/'),
                 ('ko', 'https://explorewhitedesert.com/ko/guides/hayan-sagmak-gyeoul-yeohaeng/'),
                 ('x-default', URL)],
    'body': '\n'.join(body),
    'cite': '',
}
json.dump(cfg, open('/tmp/p5.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('ok', len(cfg['body']))
