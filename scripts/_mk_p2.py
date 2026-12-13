#!/usr/bin/env python3
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import ASK, WAINLINE, TH, TD, TDB, TBL, cards, cta, plan, WACTA, hero, our_pick

URL = 'https://explorewhitedesert.com/guides/white-desert-or-fayoum/'

body = []
body.append('<div class="wrap">')
body.append('<div class="crumbs"><a href="/">Home</a> &rsaquo; <a href="/guides/">Guides</a> &rsaquo; White Desert or Fayoum?</div>')
body.append(hero('/img/mushroom-chicken-golden-wide.webp', 'Chalk formations in golden evening light in the White Desert', 1080, 810))
body.append('<h1>White Desert or Fayoum: two days against one</h1>')
body.append('<p class="meta">Explore White Desert &middot; December 2026</p>')
body.append('<p class="lede">Fayoum is the desert you can do in a day from Cairo. The White Desert is the one that needs a night. If your choice is really about how much time you have, this is the honest comparison: what each one gives you, what each one costs you in hours, and when the other is the better pick.</p>')
body.append(ASK)
body.append(WAINLINE)

body.append('<h2>The short answer</h2>')
body.append(TBL + '<thead><tr><th style="%s"></th><th style="%s">Fayoum</th><th style="%s">White Desert</th></tr></thead><tbody>' % (TH, TH, TH)
    + '<tr><td style="%s">Distance from Cairo</td><td style="%s">About 100 km to Fayoum city, 130 to 170 km to Wadi El Rayan</td><td style="%s">About 570 km, 370 km of it to Bahariya Oasis</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">Driving, each way</td><td style="%s">2 to 3 hours</td><td style="%s">4 to 5 hours</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">Time you need</td><td style="%s">One long day</td><td style="%s">Two days, one night</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">What it is</td><td style="%s">A farming oasis with lakes, waterfalls, a pottery village and fossil beds</td><td style="%s">A national park of chalk formations, empty in every direction</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">Where you sleep</td><td style="%s">In Cairo, the same night</td><td style="%s">In a tent at a camp among the chalk</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">Suits</td><td style="%s">One free day, mixed ages, nobody who wants to camp</td><td style="%s">A night out of the city and a landscape you cannot see anywhere else</td></tr>' % (TDB, TD, TD)
    + '</tbody></table>')

body.append('<h2>What Fayoum gives you</h2>')
body.append('<p>Fayoum is a depression about 100 km south-west of Cairo, and it is the closest real desert to the city. Inside it: Lake Qarun with its birdlife, the waterfalls at Wadi El Rayan, the dunes and the Magic Lake, the pottery workshops at Tunis village, and Wadi El Hitan, the Valley of the Whales, where the fossil skeletons of whales that swam here forty million years ago lie in the open. It has been a UNESCO World Heritage site since 2005.</p>')
body.append('<p>The catch is the scale. The sights are spread across a protected area, the last stretch to Wadi El Hitan is a dirt road that wants a 4x4, and a day trip that tries to see everything spends a lot of it in the car. Two or three stops done properly beats six done in a hurry.</p>')

body.append('<h2>What the White Desert gives you</h2>')
body.append('<p>The White Desert is a different thing entirely: chalk that the wind has carved into mushrooms and arches, a park with no villages in it, and a night that Fayoum does not offer. Sunset on the chalk, dinner at the camp, a sky with no town lights, sunrise over the formations, and the drive back to Cairo the next evening.</p>')
body.append('<p>It is 370 km of highway to Bahariya and then 4x4 tracks, about 570 km in all. That distance is why it takes two days and why it feels as empty as it does.</p>')
body.append(WAINLINE)

body.append('<h2>When Fayoum is the better choice</h2>')
body.append('<ul>'
    '<li><b>You have one day.</b> Fayoum works as a day trip; the White Desert does not, honestly.</li>'
    '<li><b>You want water and green.</b> Waterfalls, a lake, palms and a village lunch are part of the day.</li>'
    '<li><b>You are travelling with people who will not camp.</b> You sleep in Cairo the same night.</li>'
    '<li><b>You want fossils.</b> Wadi El Hitan is unique in Egypt and there is nothing like it in the White Desert.</li>'
    '<li><b>You want a shorter, cheaper day out.</b> Less driving, less time, less organisation.</li>'
    '</ul>')

body.append('<h2>When the White Desert is the better choice</h2>')
body.append('<ul>'
    '<li><b>You can free a night.</b> The White Desert is a night experience; a day trip there misses most of it.</li>'
    '<li><b>You want the landscape.</b> Chalk formations, the Black Desert, Crystal Mountain and Agabat Valley on the way in.</li>'
    '<li><b>You want stars.</b> Fayoum is an hour from a city of twenty million. The White Desert is not.</li>'
    '<li><b>You want the desert to feel like desert</b>: empty, quiet, and cold at night.</li>'
    '</ul>')

body.append('<h2>Can you do both?</h2>')
body.append('<p>Yes, and it is a good pairing if you have three days. Fayoum as a day trip on one day, the White Desert as an overnight on the next two. They leave from the same city and go in different directions, so there is no wasted driving between them. The only thing to watch is the day you come back from the White Desert: you are in Cairo around 17:00 to 18:00, so do not put a museum or a flight right after it.</p>')

body.append('<h2>Questions people ask</h2>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Is Fayoum or the White Desert better for a day trip?</h3>')
body.append('<p>Fayoum, without question. It is two to three hours each way instead of four to five, and the sights are close enough to string together in a day. A White Desert day trip exists but spends ten hours in a car for a few hours in the park.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Is Fayoum a desert?</h3>')
body.append('<p>Partly. It is a farming depression with a lake and villages, ringed by desert, and the protected area around Wadi El Rayan and Wadi El Hitan is real desert. If you want the empty-desert feeling, that is the White Desert.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">How far is Fayoum from Cairo?</h3>')
body.append('<p>About 100 km to Fayoum city, an hour and a half to two hours. Wadi El Rayan is around 130 to 170 km depending on the route, and Wadi El Hitan about 190 km, roughly three hours with the last part on a dirt road.</p>')
body.append('</div>')

body.append(our_pick('If you have one day, or someone in the group will not camp, Fayoum is the better call.'))
body.append(cta('One night is what makes it',
                'The White Desert in two days from Cairo, pickup at your address, back the next evening. Everything is confirmed in writing on WhatsApp.',
                '/white-desert-safari-2-days/', 'Read the full program'))

body.append('<div class="wrap"><h2>More guides</h2>')
body.append(cards([
    ('/guides/white-desert-or-siwa/', '/img/chalk-sunset-wide-1200.webp', 'Chalk formations of the White Desert at sunset', 1200, 920,
     'White Desert or Siwa?', 'The other desert comparison: two days against four, and when Siwa wins.'),
    ('/guides/white-desert-day-trip-vs-overnight/', '/img/tent-sunset.webp', 'Tent at sunset in the White Desert', 846, 1128,
     'Day Trip or Overnight?', 'What a day trip to the White Desert misses, and why the night is the point.'),
    ('/guides/how-many-days-white-desert/', '/img/camp-sunrise.webp', 'Tents at sunrise in the White Desert', 1080, 1350,
     'How Many Days Do You Need?', 'Two, three or four: what each version of the trip adds.'),
]))
body.append('</div>')

body.append('<div class="wrap">')
body.append('<aside class="cite-us" style="margin-top:36px;background:#fffdf9;border:1px solid #e5dccf;border-radius:14px;padding:18px 20px">\n'
    '<h2 style="font-size:1.05rem;margin:0 0 8px">Cite this guide</h2>\n'
    '<p style="font-size:.9rem;color:#5a5044;margin:0 0 10px">Writing about the White Desert? You are welcome to quote this guide with a link back to the original:</p>\n'
    '<textarea readonly onclick="this.select()" style="width:100%;font:12px/1.5 monospace;padding:10px;border:1px solid #e5dccf;border-radius:8px;background:#f7f1e7" rows="2">'
    '&lt;a href=&quot;' + URL + '&quot;&gt;White Desert or Fayoum: two days against one - Explore White Desert&lt;/a&gt;</textarea>\n</aside>')
body.append(plan([('/white-desert-safari-2-days/', '2-day White Desert safari from Cairo'),
                  ('/guides/white-desert-or-siwa/', 'White Desert or Siwa'),
                  ('/guides/best-desert-trips-from-cairo/', 'All the desert trips from Cairo'),
                  ('/guides/cairo-to-white-desert/', 'Cairo to the White Desert'),
                  ('/faq/', 'FAQ')]))
body.append(WACTA)
body.append('</div>')

cfg = {
    'title': 'White Desert or Fayoum? Two Days Against One',
    'desc': 'Fayoum is a day trip from Cairo, the White Desert needs a night. An honest comparison of what each gives you, the driving each one costs, and when Fayoum wins.',
    'og_image': 'https://explorewhitedesert.com/img/mushroom-chicken-golden-wide.webp',
    'ld_headline': 'White Desert or Fayoum: two days against one',
    'ld_desc': 'An honest comparison of the two desert days out from Cairo: Fayoum in one day, the White Desert in two, what each gives you and when each is the better pick.',
    'faq': [
        ('Is Fayoum or the White Desert better for a day trip?', 'Fayoum, without question. It is two to three hours each way instead of four to five, and the sights are close enough to string together in a day. A White Desert day trip exists but spends ten hours in a car for a few hours in the park.'),
        ('Is Fayoum a desert?', 'Partly. It is a farming depression with a lake and villages, ringed by desert, and the protected area around Wadi El Rayan and Wadi El Hitan is real desert. If you want the empty-desert feeling, that is the White Desert.'),
        ('How far is Fayoum from Cairo?', 'About 100 km to Fayoum city, an hour and a half to two hours. Wadi El Rayan is around 130 to 170 km depending on the route, and Wadi El Hitan about 190 km, roughly three hours with the last part on a dirt road.'),
        ('Can you do Fayoum and the White Desert in one trip?', 'Yes, over three days: Fayoum as a day trip, then the White Desert as an overnight. They leave Cairo in different directions, so no driving is wasted between them.'),
    ],
    'hreflang': [('en', URL), ('en-US', URL), ('en-GB', URL), ('en-AU', URL),
                 ('de', 'https://explorewhitedesert.com/de/guides/weisse-wueste-oder-fayoum/'),
                 ('ko', 'https://explorewhitedesert.com/ko/guides/hayan-sagmak-okineun-payum/'),
                 ('x-default', URL)],
    'body': '\n'.join(body),
    'cite': '',
}
json.dump(cfg, open('/tmp/p2.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('ok', len(cfg['body']))
