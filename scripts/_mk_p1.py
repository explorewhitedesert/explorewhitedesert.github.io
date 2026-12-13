#!/usr/bin/env python3
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import ASK, WAINLINE, TH, TD, TDB, TBL, cards, cta, plan, WACTA, hero, our_pick

URL = 'https://explorewhitedesert.com/guides/white-desert-or-siwa/'

body = []
body.append('<div class="wrap">')
body.append('<div class="crumbs"><a href="/">Home</a> &rsaquo; <a href="/guides/">Guides</a> &rsaquo; White Desert or Siwa?</div>')
body.append(hero('/img/chalk-sunset-wide-1200.webp', 'Chalk formations of the White Desert at sunset', 1200, 920))
body.append('<h1>White Desert or Siwa: which desert trip fits yours?</h1>')
body.append('<p class="meta">Explore White Desert &middot; December 2026</p>')
body.append('<p class="lede">Two different trips, not two versions of one. The White Desert is a two-day loop from Cairo into a field of chalk formations. Siwa is a four-day journey to an oasis town with springs, salt lakes and a temple that Alexander the Great came to consult. Which one is right depends on how many days you have and what you want to do when you get there.</p>')
body.append(ASK)
body.append(WAINLINE)

body.append('<h2>The short answer</h2>')
body.append(TBL + '<thead><tr><th style="%s"></th><th style="%s">White Desert</th><th style="%s">Siwa</th></tr></thead><tbody>' % (TH, TH, TH)
    + '<tr><td style="%s">Distance from Cairo</td><td style="%s">About 570 km, 370 km of it to Bahariya Oasis</td><td style="%s">About 750 km by road</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">Driving, each way</td><td style="%s">4 to 5 hours</td><td style="%s">9 to 10 hours</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">Days you need</td><td style="%s">2 days, 1 night</td><td style="%s">4 days, 3 nights</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">Where you sleep</td><td style="%s">A tent at a camp among the chalk</td><td style="%s">A hotel, lodge or eco-camp in the oasis</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">What you remember</td><td style="%s">Sunset and sunrise on the chalk, the night sky</td><td style="%s">The springs, the salt lakes, the old town</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">Suits</td><td style="%s">A short trip built around landscape and camping</td><td style="%s">A slower trip built around an oasis town</td></tr>' % (TDB, TD, TD)
    + '</tbody></table>')

body.append('<h2>What the White Desert is</h2>')
body.append('<p>The White Desert is a national park in the Western Desert between Bahariya and Farafra. Wind has carved the chalk into mushrooms, arches and shapes that look like nothing else in Egypt. From Cairo it is about 370 km of highway to Bahariya, then 4x4 tracks into the park: about 570 km in all, four to five hours each way.</p>')
body.append('<p>Our trip does it in two days. Pickup in Cairo in the morning, then the Black Desert, the cold spring, Crystal Mountain and Agabat Valley on the way in. You sleep at a camp among the formations, with a tent, a mattress and thick blankets, and a private toilet tent a short walk away. The second day is sunrise, the chalk in morning light, and the drive back to Cairo by evening. It is a camp, not a hotel, and that is the point.</p>')

body.append('<h2>What Siwa is</h2>')
body.append('<p>Siwa is an oasis town in the far west, near the Libyan border and about 18 metres below sea level. It is a working town, not a camp: palms and olive groves around the springs, the ruined mud-and-salt fortress of Shali in the middle, and the Temple of the Oracle at Aghurmi, where Alexander the Great was proclaimed the son of Amun in 331 BC. Around it are the salt lakes people float in, Cleopatra&rsquo;s Pool, the hot spring at Bir Wahed on the edge of the Great Sand Sea, and dunes you can sandboard.</p>')
body.append('<p>Getting there is the project. About 750 km by road: north-west to El Alamein, west along the coast to Marsa Matrouh, then roughly 300 km south across an empty plateau. Nine hours of driving, ten with stops, in each direction. Most of the sights sit within a few kilometres of the market square, but the salt pools need a car and the dunes need a 4x4.</p>')
body.append(WAINLINE)

body.append('<h2>When Siwa is the better choice</h2>')
body.append('<ul>'
    '<li><b>You want water.</b> The springs and the salt lakes are the reason to go, and the White Desert has nothing like them.</li>'
    '<li><b>You have four days or more.</b> With less, you spend most of the trip in a car.</li>'
    '<li><b>You want ancient history.</b> The oracle temple at Aghurmi is a real archaeological site, not a photo stop.</li>'
    '<li><b>You would rather not sleep on the ground.</b> Siwa has hotels and eco-lodges; the White Desert has tents.</li>'
    '<li><b>You want a town to walk around</b>, eat in, and buy dates and olives from.</li>'
    '<li><b>You are already going west.</b> If your trip includes Alexandria or the North Coast, Siwa is on the same road.</li>'
    '</ul>')

body.append('<h2>When the White Desert is the better choice</h2>')
body.append('<ul>'
    '<li><b>You have two days, not five.</b> This is the desert trip that fits between Cairo and a flight home.</li>'
    '<li><b>You want the landscape.</b> The chalk formations are what this part of Egypt is famous for.</li>'
    '<li><b>You want to camp</b>, and to see a sky with no town lights in any direction.</li>'
    '<li><b>You want to photograph</b> sunset, the fire, the stars and sunrise in one night.</li>'
    '<li><b>You want less driving.</b> Four to five hours each way instead of nine or ten.</li>'
    '</ul>')

body.append('<h2>Can you do both in one trip?</h2>')
body.append('<p>Not as a loop. The road between Bahariya and Siwa crosses open desert with checkpoints, and it is not the road trips use: the UK Foreign Office travel advice covers the Marsa Matrouh to Siwa road and the oasis town, not the Bahariya road. Every Siwa trip goes the long way, up to the coast and back south. So doing both means two separate trips with Cairo in between.</p>')
body.append('<p>With a week it works well: the White Desert first, a night in Cairo, then Siwa. With two or three days, the White Desert is the one that fits.</p>')

body.append('<h2>The drives, honestly</h2>')
body.append('<p>Cairo to Bahariya is a good desert highway with a service area on the way, and we stop once. Four to five hours, depending on what Cairo traffic does to you on the way out.</p>')
body.append('<p>Cairo to Siwa is a full day. Toll motorway to El Alamein, the coast road west through Marsa Matrouh, then the long empty run south, where there is one café about halfway and not much else. Most people who make it say the drive is part of the trip, and also the reason to stay four days rather than two.</p>')

body.append('<h2>Questions people ask</h2>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Is Siwa better than the White Desert?</h3>')
body.append('<p>They are not comparable. Siwa is a town with springs and history; the White Desert is a landscape you camp in. If you want to swim and walk around a town, go to Siwa. If you want the chalk formations and a night under the stars, go to the White Desert.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Can you visit Siwa as a day trip from Cairo?</h3>')
body.append('<p>No. It is about 750 km each way, so a day trip means sixteen hours in a car for a few hours in the oasis. Three nights is the shortest version that makes sense.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">How many days do you need in Siwa?</h3>')
body.append('<p>Four days for a comfortable trip, three if you accept two long drives back to back. Two of those days are mostly driving.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Can you combine Siwa and the White Desert?</h3>')
body.append('<p>Only as two separate trips with a night in Cairo between them, because the direct road between Bahariya and Siwa is not the route tourist cars use. Allow a week.</p>')
body.append('</div>')

body.append(our_pick('If you have four days or more and want springs, salt lakes and a town to walk around, Siwa is the better trip.'))
body.append(cta('Two days is enough for the White Desert',
                'Pickup anywhere in Cairo or Giza, one night among the chalk, back the next evening. Everything is confirmed in writing on WhatsApp.',
                '/white-desert-safari-2-days/', 'Read the full program'))

body.append('<div class="wrap"><h2>More guides</h2>')
body.append(cards([
    ('/guides/how-many-days-white-desert/', '/img/camp-sunrise.webp', 'Tents at sunrise in the White Desert', 1080, 1350,
     'How Many Days Do You Need?', 'Two, three or four: what each version of the trip actually adds.'),
    ('/guides/cairo-to-white-desert/', '/img/black-landcruiser-valley-overlook.webp', 'A 4x4 on the ridge above the desert valley', 900, 1200,
     'Cairo to the White Desert', 'The drive stage by stage, and the two ways into the park.'),
    ('/guides/white-desert-day-trip-vs-overnight/', '/img/tent-sunset.webp', 'Tent at sunset in the White Desert', 846, 1128,
     'Day Trip or Overnight?', 'What a day trip misses, and why the night is the whole point.'),
]))
body.append('</div>')

body.append('<div class="wrap">')
body.append('<aside class="cite-us" style="margin-top:36px;background:#fffdf9;border:1px solid #e5dccf;border-radius:14px;padding:18px 20px">\n'
    '<h2 style="font-size:1.05rem;margin:0 0 8px">Cite this guide</h2>\n'
    '<p style="font-size:.9rem;color:#5a5044;margin:0 0 10px">Writing about the White Desert? You are welcome to quote this guide with a link back to the original:</p>\n'
    '<textarea readonly onclick="this.select()" style="width:100%;font:12px/1.5 monospace;padding:10px;border:1px solid #e5dccf;border-radius:8px;background:#f7f1e7" rows="2">'
    '&lt;a href=&quot;' + URL + '&quot;&gt;White Desert or Siwa: which desert trip fits yours? - Explore White Desert&lt;/a&gt;</textarea>\n</aside>')
body.append('<p style="margin:18px 0">Weighing it against another Egyptian desert? See <a href="/guides/farafra-vs-bahariya-oasis/">Farafra or Bahariya</a>.</p>')
body.append(plan([('/white-desert-safari-2-days/', '2-day White Desert safari from Cairo'),
                  ('/guides/how-many-days-white-desert/', 'How many days you need'),
                  ('/guides/white-desert-or-fayoum/', 'White Desert or Fayoum'),
                  ('/guides/best-desert-trips-from-cairo/', 'All the desert trips from Cairo'),
                  ('/guides/cairo-to-white-desert/', 'Cairo to the White Desert'),
                  ('/faq/', 'FAQ')]))
body.append(WACTA)
body.append('</div>')

cfg = {
    'title': 'White Desert or Siwa: Which Desert Trip From Cairo Fits Yours',
    'desc': 'Siwa is about 750 km from Cairo and needs four days. The White Desert is 570 km and two. An honest comparison: what each gives you, who each suits, and how the drives differ.',
    'og_image': 'https://explorewhitedesert.com/img/chalk-sunset-wide-1200.webp',
    'ld_headline': 'White Desert or Siwa: which desert trip fits yours?',
    'ld_desc': 'An honest comparison of the two desert trips from Cairo: the White Desert in two days, Siwa in four, what each gives you and how the drives differ.',
    'faq': [
        ('Is Siwa better than the White Desert?', 'They are not comparable. Siwa is a town with springs and history; the White Desert is a landscape you camp in. If you want to swim and walk around a town, go to Siwa. If you want the chalk formations and a night under the stars, go to the White Desert.'),
        ('Can you visit Siwa as a day trip from Cairo?', 'No. It is about 750 km each way, so a day trip means sixteen hours in a car for a few hours in the oasis. Three nights is the shortest version that makes sense.'),
        ('How many days do you need in Siwa?', 'Four days for a comfortable trip, three if you accept two long drives back to back. Two of those days are mostly driving.'),
        ('Can you combine Siwa and the White Desert?', 'Only as two separate trips with a night in Cairo between them, because the direct road between Bahariya and Siwa is not the route tourist cars use. Allow a week.'),
    ],
    'hreflang': [('en', URL), ('en-US', URL), ('en-GB', URL), ('en-AU', URL),
                 ('de', 'https://explorewhitedesert.com/de/guides/weisse-wueste-oder-siwa/'),
                 ('ko', 'https://explorewhitedesert.com/ko/guides/hayan-sagmak-okineun-siwa/'),
                 ('x-default', URL)],
    'body': '\n'.join(body),
    'cite': '',
}
json.dump(cfg, open('/tmp/p1.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('ok', len(cfg['body']))
