#!/usr/bin/env python3
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import ASK, WAINLINE, TH, TD, TDB, TBL, cards, cta, plan, WACTA, hero, our_pick

URL = 'https://explorewhitedesert.com/guides/how-to-choose-white-desert-operator/'

body = []
body.append('<div class="wrap">')
body.append('<div class="crumbs"><a href="/">Home</a> &rsaquo; <a href="/guides/">Guides</a> &rsaquo; Choosing an operator</div>')
body.append(hero('/img/guests-landcruiser.webp', 'Guests with our 4x4 and camping gear in the White Desert', 928, 1238))
body.append('<h1>How to choose a White Desert operator, and how to spot a bad one</h1>')
body.append('<p class="meta">Explore White Desert &middot; December 2026</p>')
body.append('<p class="lede">Almost every White Desert trip is sold over WhatsApp by someone you will not meet until the morning of. That is normal here, and it is also why the five questions below matter more than the photos on a website.</p>')
body.append(ASK)
body.append(WAINLINE)

body.append('<h2>The five questions that decide it</h2>')
body.append('<p>Ask these before you pay anything, and listen to how specific the answer is. A team that runs trips every week answers without hesitating. A reseller goes quiet, or answers with a company name.</p>')
body.append('<ol>'
    '<li><b>Who drives me, and is he the guide?</b> A local team will name the man and tell you he is both. If the driver and the guide belong to two different companies, ask who is in charge once you are in the desert.</li>'
    '<li><b>Whose name is on the permit, and through what?</b> Desert trips in Bahariya run on permits issued through the local tourism association for a registered guide and vehicle. Ask which association, and what the checkpoints will ask for. We go through this properly on our page about <a href="/guides/bedouin-operator-licence-number/">licence numbers</a>.</li>'
    '<li><b>What exactly is at camp?</b> Tents, mattresses, blankets, dinner, water, breakfast, and whether the guide sleeps at the camp with you. A real answer covers all of it without a follow-up question.</li>'
    '<li><b>What vehicle, and how many passengers?</b> A 4x4 has a number of seats, and the car will hold a number of people. This is where a cheap trip gets cheap: eight guests in a seven-seat car.</li>'
    '<li><b>When do I pay?</b> The norm in Bahariya is payment after the trip, not weeks before it. If you are asked for the whole amount up front, ask what it covers and who receives it.</li>'
    '</ol>')

body.append('<h2>The red flags</h2>')
body.append('<ul>'
    '<li><b>A quote far below every other quote.</b> Something is smaller: the car, the food, the time in the park, or the permit.</li>'
    '<li><b>Full payment in advance</b> when everyone else takes payment after the trip.</li>'
    '<li><b>No name, only a page.</b> An Instagram account with photos and no answer to "who is driving me" is not a team you can hold to anything.</li>'
    '<li><b>A route described as "wherever you want"</b> with no mention of permits at all. This is the serious one: an operator who never mentions permits has either not done this before or plans to skip something.</li>'
    '<li><b>Invented scarcity.</b> "One tent left" for a date three months away, in a desert with no fixed capacity.</li>'
    '<li><b>Photos that are not theirs.</b> Reverse-image search one. Stock desert photos with no people, no cars and no camp are the tell.</li>'
    '<li><b>Nothing but five-star reviews</b> from the last three weeks.</li>'
    '</ul>')
body.append(WAINLINE)

body.append('<h2>How to read reviews properly</h2>')
body.append('<p>A rating is an average, and the useful part is the worst review. Read the one- and two-star ones and ask what actually went wrong: the guide, the car, the food, the organisation. Then check that the reviews are spread over months rather than clustered in one week, and that the people leaving them have other reviews on their profile.</p>')
body.append('<p>We are at 5.0 on TripAdvisor from 16 reviews. Read them yourself, including the weakest ones. That is the only kind of rating worth trusting, whoever it belongs to.</p>')

body.append('<h2>Broker or local team: what the difference really is</h2>')
body.append('<p>A Cairo agency selling a White Desert trip is not a scam. Most of them subcontract to a team in Bahariya, and you may end up with the same guide, the same car and the same camp, with a margin added on top. The difference shows when something changes: weather, a closed road, a guide who falls ill, a guest who wants to turn back. The team that runs the trip can decide on the spot. A broker has to phone someone.</p>')
body.append('<p>There is a real case for the agency: a company invoice, a card payment, a package with hotels and flights, or a group of thirty. If you need any of those, use an agency. If what you want is the desert itself, book the people who take you into it.</p>')

body.append('<h2>How we answer the five questions</h2>')
body.append(TBL + '<thead><tr><th style="%s">Question</th><th style="%s">Our answer</th></tr></thead><tbody>' % (TH, TH)
    + '<tr><td style="%s">Who drives and guides</td><td style="%s">The same man, a Bedouin guide from Bawiti who grew up on this route, in Arabic and English. He stays at the camp overnight with you.</td></tr>' % (TDB, TD)
    + '<tr><td style="%s">Permit</td><td style="%s">Issued through the local tourism association for a registered guide and vehicle. We can tell you the association and who your guide is. We cannot send a personal licence number, because that is not how the permit is issued.</td></tr>' % (TDB, TD)
    + '<tr><td style="%s">Camp</td><td style="%s">A tent with a mattress and thick blankets, set up before you arrive, a private toilet tent a short walk away, dinner cooked on the fire at camp, water and tea through the day, breakfast at sunrise.</td></tr>' % (TDB, TD)
    + '<tr><td style="%s">Vehicle</td><td style="%s">A 4x4 for the desert, with the group size confirmed in writing before you leave Cairo.</td></tr>' % (TDB, TD)
    + '<tr><td style="%s">Payment</td><td style="%s">Nothing in advance. No deposit, no card, no payment link. You hold the date on a WhatsApp message and settle at the end of the trip.</td></tr>' % (TDB, TD)
    + '</tbody></table>')

body.append('<h2>What we cannot do</h2>')
body.append('<p>We cannot send a licence number, because the permit is not issued that way. We do not take cards. We are not the right choice for a group of thirty or for a company invoice. If any of those is a requirement, a licensed Cairo agency is the correct call, and we would rather tell you that than take the booking and disappoint you in the desert.</p>')

body.append('<h2>Questions people ask</h2>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">How do I know a White Desert tour is legitimate?</h3>')
body.append('<p>Ask the five questions. A real operator answers specifically: who drives, whose name is on the permit, what is at camp, which vehicle, and when you pay. Vagueness on any of the five is the answer.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Should I pay in advance?</h3>')
body.append('<p>The norm in Bahariya is payment after the trip. If you are asked for the full amount weeks ahead, ask what it covers, who receives it, and what happens if the trip is cancelled.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Is a cheap White Desert trip a bad one?</h3>')
body.append('<p>Not automatically. The things cut to make a trip cheap are the number of people in the car, the food, and the time in the park. Ask about those three and the cheap quote will tell you what it is.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">Do I need a tour at all?</h3>')
body.append('<p>Yes. The park requires a guide, a permit and a registered vehicle, so you cannot camp in the White Desert on your own. What you can choose is who takes you. See <a href="/guides/camp-white-desert-without-tour/">camping without a tour</a>.</p>')
body.append('</div>')

body.append(our_pick('If you need a company invoice, a card payment or a group of thirty, a licensed Cairo agency is the right call.', 'Our pick, once you have the answers: the White Desert trip'))
body.append(cta('Ask us the five questions',
                'Message us on WhatsApp and we answer them in writing, before you decide anything. Nothing is paid in advance.',
                '/white-desert-safari-2-days/', 'Read the full program'))

body.append('<div class="wrap"><h2>More guides</h2>')
body.append(cards([
    ('/guides/bedouin-operator-licence-number/', '/img/black-desert-camp.webp', 'Bedouin camp and 4x4 below the dark hills of the Black Desert', 1080, 810,
     'Do Bedouin Operators Have a Licence Number?', 'Why you rarely get a number when you ask, and what the registration really is.'),
    ('/guides/what-is-included-white-desert-tour/', '/img/food-spread.webp', 'Dinner spread at camp in the White Desert', 960, 1280,
     'What Is Included in a Tour', 'The full list of what a night in the desert covers, and what it does not.'),
    ('/guides/is-white-desert-safe/', '/img/camp-tents-starry-night.webp', 'Tents under a starry sky in the White Desert', 1280, 786,
     'Is the White Desert Safe?', 'The checkpoints, the driving, the cold and the honest answer.'),
]))
body.append('</div>')

body.append('<div class="wrap">')
body.append('<aside class="cite-us" style="margin-top:36px;background:#fffdf9;border:1px solid #e5dccf;border-radius:14px;padding:18px 20px">\n'
    '<h2 style="font-size:1.05rem;margin:0 0 8px">Cite this guide</h2>\n'
    '<p style="font-size:.9rem;color:#5a5044;margin:0 0 10px">Writing about the White Desert? You are welcome to quote this guide with a link back to the original:</p>\n'
    '<textarea readonly onclick="this.select()" style="width:100%;font:12px/1.5 monospace;padding:10px;border:1px solid #e5dccf;border-radius:8px;background:#f7f1e7" rows="2">'
    '&lt;a href=&quot;' + URL + '&quot;&gt;How to choose a White Desert operator - Explore White Desert&lt;/a&gt;</textarea>\n</aside>')
body.append(plan([('/white-desert-safari-2-days/', '2-day White Desert safari from Cairo'),
                  ('/white-desert-tour-operator-bahariya-oasis/', 'About us as an operator'),
                  ('/guides/bedouin-operator-licence-number/', 'Licence numbers, explained'),
                  ('/guides/what-is-included-white-desert-tour/', 'What is included'),
                  ('/faq/', 'FAQ')]))
body.append(WACTA)
body.append('</div>')

cfg = {
    'title': 'How to Choose a White Desert Operator (and Spot a Bad One)',
    'desc': 'Five questions that separate a Bahariya operator from a Cairo broker, the red flags worth walking away from, and how we answer each one ourselves.',
    'og_image': 'https://explorewhitedesert.com/img/guide-standing-pinnacle.webp',
    'ld_headline': 'How to choose a White Desert operator, and how to spot a bad one',
    'ld_desc': 'Five questions that separate a Bahariya operator from a Cairo broker, the red flags worth walking away from, and how we answer each one ourselves.',
    'faq': [
        ('How do I know a White Desert tour is legitimate?', 'Ask the five questions. A real operator answers specifically: who drives, whose name is on the permit, what is at camp, which vehicle, and when you pay. Vagueness on any of the five is the answer.'),
        ('Should I pay in advance for a White Desert trip?', 'The norm in Bahariya is payment after the trip. If you are asked for the full amount weeks ahead, ask what it covers, who receives it, and what happens if the trip is cancelled.'),
        ('Is a cheap White Desert trip a bad one?', 'Not automatically. The things cut to make a trip cheap are the number of people in the car, the food, and the time in the park. Ask about those three and the cheap quote will tell you what it is.'),
        ('Do I need a tour to camp in the White Desert?', 'Yes. The park requires a guide, a permit and a registered vehicle, so you cannot camp in the White Desert on your own. What you can choose is who takes you.'),
    ],
    'hreflang': [('en', URL), ('en-US', URL), ('en-GB', URL), ('en-AU', URL),
                 ('de', 'https://explorewhitedesert.com/de/guides/weisse-wueste-veranstalter-waehlen/'),
                 ('ko', 'https://explorewhitedesert.com/ko/guides/hayan-sagmak-tueo-eopche-seontaek/'),
                 ('x-default', URL)],
    'body': '\n'.join(body),
    'cite': '',
}
json.dump(cfg, open('/tmp/p4.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('ok', len(cfg['body']))
