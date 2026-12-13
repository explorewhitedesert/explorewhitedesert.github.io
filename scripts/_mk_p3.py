#!/usr/bin/env python3
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import ASK, WAINLINE, TH, TD, TDB, TBL, cards, cta, plan, WACTA, hero, our_pick

URL = 'https://explorewhitedesert.com/guides/best-desert-trips-from-cairo/'

body = []
body.append('<div class="wrap">')
body.append('<div class="crumbs"><a href="/">Home</a> &rsaquo; <a href="/guides/">Guides</a> &rsaquo; Best desert trips from Cairo</div>')
body.append(hero('/img/chalk-vista.webp', 'The chalk field of the White Desert seen from a ridge', 1024, 1280))
body.append('<h1>Desert trips from Cairo, compared honestly</h1>')
body.append('<p class="meta">Explore White Desert &middot; December 2026</p>')
body.append('<p class="lede">Cairo sits on the edge of the Western Desert, and there are four or five genuinely different desert days you can reach from the city. They are not interchangeable: one takes half a day, one takes four. Here is what each one actually is, how long it takes to get there, and who it suits.</p>')
body.append(ASK)
body.append(WAINLINE)

body.append('<h2>The five options, side by side</h2>')
body.append(TBL + '<thead><tr><th style="%s">Trip</th><th style="%s">From Cairo</th><th style="%s">Time</th><th style="%s">Best for</th></tr></thead><tbody>' % (TH, TH, TH, TH)
    + '<tr><td style="%s">Wadi Degla</td><td style="%s">On the city edge, near Maadi</td><td style="%s">Half a day</td><td style="%s">A canyon walk without leaving Cairo</td></tr>' % (TDB, TD, TD, TD)
    + '<tr><td style="%s">Fayoum</td><td style="%s">About 100 km, up to 190 km for Wadi El Hitan</td><td style="%s">One day</td><td style="%s">Waterfalls, a lake, a pottery village, whale fossils</td></tr>' % (TDB, TD, TD, TD)
    + '<tr><td style="%s">White Desert</td><td style="%s">About 570 km, 370 km of it to Bahariya</td><td style="%s">Two days, one night</td><td style="%s">Chalk formations, camping, the night sky</td></tr>' % (TDB, TD, TD, TD)
    + '<tr><td style="%s">Bahariya day trip</td><td style="%s">About 370 km</td><td style="%s">One long day</td><td style="%s">A taste of the Black Desert if two days is impossible</td></tr>' % (TDB, TD, TD, TD)
    + '<tr><td style="%s">Siwa</td><td style="%s">About 750 km</td><td style="%s">Four days</td><td style="%s">Springs, salt lakes, an oasis town and its temple</td></tr>' % (TDB, TD, TD, TD)
    + '</tbody></table>')

body.append('<h2>Wadi Degla: the desert on Cairo&rsquo;s edge</h2>')
body.append('<p>A limestone canyon on the southern edge of the city, near Maadi, protected since 1999. It is about 30 km of valley with cliffs, marine fossils in the rock and tracks for walking and cycling. You can be in it an hour after leaving a hotel in Maadi and back for lunch.</p>')
body.append('<p>It is a city-edge canyon, not the desert people fly to Egypt for. If you have a spare morning and want to walk somewhere quiet, it is excellent value. If you came for the White Desert, it is not a substitute.</p>')

body.append('<h2>Fayoum: the one-day desert</h2>')
body.append('<p>About 100 km south-west of Cairo, and the closest thing to a full desert day that fits inside one day. Lake Qarun, the waterfalls at Wadi El Rayan, the dunes and the Magic Lake, the pottery workshops at Tunis village, and Wadi El Hitan, the Valley of the Whales, where forty-million-year-old whale skeletons lie in the open. Wadi El Hitan has been a UNESCO World Heritage site since 2005.</p>')
body.append('<p>Honest downsides: the sights are spread across a protected area, the last stretch to Wadi El Hitan is a dirt road, and a day trip that tries to see everything spends half of it in the car. It is also a farming oasis with villages and a lake, so it does not feel empty the way the White Desert does.</p>')
body.append(WAINLINE)

body.append('<h2>The White Desert: two days, and the one we run</h2>')
body.append('<p>About 370 km of highway to Bahariya Oasis, then 4x4 tracks into a national park of chalk formations: about 570 km in all. The trip is two days. Out through the Black Desert, the cold spring, Crystal Mountain and Agabat Valley, a night at a camp among the chalk, then sunrise and the formations before the drive back to Cairo.</p>')
body.append('<p>What it does better than anything else on this list: the landscape, the emptiness and the night. What it costs you: two days and a long drive, and you sleep in a tent, not a hotel. If either of those is a problem, Fayoum is the honest recommendation.</p>')

body.append('<h2>Bahariya as a day trip</h2>')
body.append('<p>It exists, and we would rather be straight about it: about 370 km each way means seven to eight hours of driving for a few hours in the oasis and the Black Desert. It works if you are already staying in Bahariya, or if you truly have only one day and want a taste. It does not give you the White Desert at its best, because the best of it happens after the day trips have gone.</p>')

body.append('<h2>Siwa: the four-day one</h2>')
body.append('<p>About 750 km by road, north-west to El Alamein, west along the coast to Marsa Matrouh, then 300 km south: nine hours of driving, ten with stops, each way. Siwa itself is an oasis town with springs, salt lakes you float in, the ruined fortress of Shali and the temple where Alexander the Great consulted the oracle.</p>')
body.append('<p>It is the richest of these trips and the most expensive in time. Four days is the shortest version that makes sense, and two of those days are mostly driving.</p>')

body.append('<h2>How to choose in one minute</h2>')
body.append('<ul>'
    '<li><b>Half a day, no planning:</b> Wadi Degla.</li>'
    '<li><b>One day, mixed group, somebody who will not camp:</b> Fayoum.</li>'
    '<li><b>Two days, and you want the landscape and the stars:</b> the White Desert.</li>'
    '<li><b>Four days or more, and you want a town, water and history:</b> Siwa.</li>'
    '</ul>')
body.append('<p>We run the White Desert trip and nothing else on this list, so read the rest as a comparison rather than a sales page. If another option fits your days better, take it.</p>')

body.append('<h2>Questions people ask</h2>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">What is the best desert trip from Cairo?</h3>')
body.append('<p>For two days, the White Desert: it is the landscape people come to Egypt for, and the night is the point. For one day, Fayoum. For four days or more, Siwa.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Can you see the desert in one day from Cairo?</h3>')
body.append('<p>Yes, in Fayoum, about two hours away, or in Wadi Degla on the city edge for a half day. The White Desert is not a one-day trip: it is 570 km and the best of it happens at night.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Which desert trip is closest to Cairo?</h3>')
body.append('<p>Wadi Degla, on the southern edge of the city. After that, Fayoum at about 100 km, then Bahariya Oasis at 370 km, then Siwa at 750 km.</p>')
body.append('</div>')

body.append(our_pick('If another option on this list fits your days better, take it; the comparison is here to be used.'))
body.append(cta('The two-day one',
                'White Desert from Cairo: pickup at your address, a night among the chalk, back the next evening. Confirmed in writing on WhatsApp.',
                '/white-desert-safari-2-days/', 'Read the full program'))

body.append('<div class="wrap"><h2>More guides</h2>')
body.append(cards([
    ('/guides/white-desert-or-fayoum/', '/img/mushroom-chicken-golden-wide.webp', 'Chalk formations in golden evening light', 1080, 810,
     'White Desert or Fayoum?', 'Two days against one, and when the one-day desert is the right call.'),
    ('/guides/white-desert-or-siwa/', '/img/chalk-sunset-wide-1200.webp', 'Chalk formations of the White Desert at sunset', 1200, 920,
     'White Desert or Siwa?', 'Two days against four, and what Siwa gives you that the White Desert cannot.'),
    ('/guides/how-many-days-white-desert/', '/img/camp-sunrise.webp', 'Tents at sunrise in the White Desert', 1080, 1350,
     'How Many Days Do You Need?', 'Two, three or four: what each version of the trip adds.'),
]))
body.append('</div>')

body.append('<div class="wrap">')
body.append('<aside class="cite-us" style="margin-top:36px;background:#fffdf9;border:1px solid #e5dccf;border-radius:14px;padding:18px 20px">\n'
    '<h2 style="font-size:1.05rem;margin:0 0 8px">Cite this guide</h2>\n'
    '<p style="font-size:.9rem;color:#5a5044;margin:0 0 10px">Writing about the White Desert? You are welcome to quote this guide with a link back to the original:</p>\n'
    '<textarea readonly onclick="this.select()" style="width:100%;font:12px/1.5 monospace;padding:10px;border:1px solid #e5dccf;border-radius:8px;background:#f7f1e7" rows="2">'
    '&lt;a href=&quot;' + URL + '&quot;&gt;Desert trips from Cairo, compared honestly - Explore White Desert&lt;/a&gt;</textarea>\n</aside>')
body.append(plan([('/white-desert-safari-2-days/', '2-day White Desert safari from Cairo'),
                  ('/guides/white-desert-or-fayoum/', 'White Desert or Fayoum'),
                  ('/guides/white-desert-or-siwa/', 'White Desert or Siwa'),
                  ('/faq/', 'FAQ')]))
body.append(WACTA)
body.append('</div>')

cfg = {
    'title': 'Desert Trips From Cairo, Compared Honestly',
    'desc': 'Five desert trips you can reach from Cairo, from a half day at Wadi Degla to four days in Siwa. Distance, time needed, who each one suits and where ours does not fit.',
    'og_image': 'https://explorewhitedesert.com/img/chalk-vista.webp',
    'ld_headline': 'Desert trips from Cairo, compared honestly',
    'ld_desc': 'Five desert trips reachable from Cairo compared by distance, time needed and who each suits, including where the White Desert is not the right choice.',
    'faq': [
        ('What is the best desert trip from Cairo?', 'For two days, the White Desert: it is the landscape people come to Egypt for, and the night is the point. For one day, Fayoum. For four days or more, Siwa.'),
        ('Can you see the desert in one day from Cairo?', 'Yes, in Fayoum, about two hours away, or in Wadi Degla on the city edge for a half day. The White Desert is not a one-day trip: it is 570 km and the best of it happens at night.'),
        ('Which desert trip is closest to Cairo?', 'Wadi Degla, on the southern edge of the city. After that, Fayoum at about 100 km, then Bahariya Oasis at 370 km, then Siwa at 750 km.'),
    ],
    'hreflang': [('en', URL), ('en-US', URL), ('en-GB', URL), ('en-AU', URL),
                 ('de', 'https://explorewhitedesert.com/de/guides/beste-wuestentouren-ab-kairo/'),
                 ('ko', 'https://explorewhitedesert.com/ko/guides/kairo-hayan-sagmak-tueo-bigyo/'),
                 ('x-default', URL)],
    'body': '\n'.join(body),
    'cite': '',
}
json.dump(cfg, open('/tmp/p3.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('ok', len(cfg['body']))
