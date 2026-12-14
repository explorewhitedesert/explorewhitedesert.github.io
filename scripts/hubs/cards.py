# -*- coding: utf-8 -*-
"""What the hubs list. English copy is written here; the builder copies the
localized title and description from the localized page each card links to,
so no card text is invented in a language we did not write it in.

Prices are never typed here: the builder reads the target page and only shows a
price on a card when that page already shows one.
"""

EN = dict(
    nav_tours='Tours', nav_dest='Destinations', all='All', days='days',
    tours_h1='White Desert tours from Cairo',
    tours_lede='Every trip we run, in one place: what each one includes, how long it takes, and which part of the desert it goes to. All of them start with pickup at any address in Cairo, and you pay after the trip.',
    dest_h1='Places we go: the White Desert and Bahariya',
    dest_lede='The places our trips actually visit, with what you see at each one and where it fits in the day.',
    types_h1='Ways to see the White Desert',
    types_lede='The same desert for different trips: a honeymoon, a photography weekend, a night of stargazing, a family trip, or a date that matters.',
    dests=['The White Desert', 'Bahariya Oasis', 'The Black Desert', 'Crystal Mountain',
           'The Gara Cave', 'The Agabat Valley', 'Hot springs'],
)

# language code -> URL prefix for the three hubs (English has none)
PREFIX = {'en': '', 'de': 'de/', 'fr': 'fr/', 'es': 'es/', 'it': 'it/', 'pt': 'pt/',
          'nl': 'nl/', 'ar': 'ar/', 'ru': 'ru/', 'pl': 'pl/', 'sv': 'sv/', 'da': 'da/',
          'cs': 'cs/', 'tr': 'tr/', 'ja': 'ja/', 'ko': 'ko/', 'zh': 'zh/'}

ORDER = ['en', 'de', 'fr', 'es', 'it', 'pt', 'nl', 'ar', 'ru', 'pl', 'sv', 'da', 'cs', 'tr', 'ja', 'ko', 'zh']

# key: (english page path, days, destination keys, english card title, english card text, image)
TRIPS = [
    ('safari-2', '/white-desert-safari-2-days/', 2,
     ['white-desert', 'black-desert', 'crystal-mountain', 'agabat-valley', 'springs'],
     'White Desert Safari, 2 days',
     'The core trip: the Black Desert, Crystal Mountain, the Agabat Valley, and a night in the white chalk field.',
     '/img/mushroom-rock-sunset-pano.webp'),
    ('explorer-3', '/white-desert-explorer-3-days/', 3,
     ['white-desert'],
     'White Desert Explorer, 3 days',
     'Adds a second night in the desert and a whole day among the formations.',
     '/img/white-chalk-field-mounds.webp'),
    ('bahariya-3', '/white-desert-bahariya-adventure-3-days/', 3,
     ['white-desert', 'bahariya', 'springs'],
     'White Desert and Bahariya, 3 days',
     'Adds the oasis on the way home: palm grove, old oasis, salt lake and English Mountain.',
     '/img/golden-sky-oasis-view.webp'),
    ('gara-3', '/white-desert-safari-3-days-gara-cave/', 3,
     ['white-desert', 'gara-cave'],
     'White Desert and Gara Cave, 3 days',
     'Adds the Gara Cave expedition on day two, and a second night in the desert.',
     '/img/p07-gara-cave.webp'),
    ('nye', '/nye/', 2,
     ['white-desert'],
     "New Year's Eve in the desert",
     '31 December into 1 January around the campfire, with the countdown under a dark sky.',
     '/img/camp-night-fire.webp'),
    ('valentines', '/valentines/', 2,
     ['white-desert'],
     "Valentine's Day in the desert",
     '13-15 February, a private camp for two among the chalk formations.',
     '/img/couple-giant-mushroom-formation.webp'),
    ('christmas', '/christmas-new-year-white-desert/', 2,
     ['white-desert'],
     'Christmas and New Year',
     'Christmas Eve and Christmas Day around the campfire, 21C by day while Europe freezes.',
     '/img/camp-dusk-bluehour.webp'),
    ('orthodox', '/orthodox-christmas/', 2,
     ['white-desert'],
     'Orthodox Christmas, 7 January',
     'On a new moon: the darkest, starriest sky of the month.',
     '/img/camp-tents-starry-night.webp'),
]

DESTS = [
    ('white-desert', '/white-desert/', 'The White Desert',
     'What it is, where it is, how the chalk formed, and how a visit actually works.',
     '/img/chalk-vista.webp'),
    ('bahariya', '/bahariya-oasis-tour/', 'Bahariya Oasis',
     'The green floor of the desert: palm groves, orchards and the springs that water them.',
     '/img/guest-two-palms-oasis.webp'),
    ('black-desert', '/black-desert/', 'The Black Desert',
     'Dark volcanic hills and golden sand on the road south from Bawiti, and no volcano.',
     '/img/black-desert-volcano-wide.webp'),
    ('crystal-mountain', '/crystal-mountain/', 'Crystal Mountain',
     'The quartz hill on the road between Bahariya and the White Desert.',
     '/img/cold-spring.webp'),
    ('gara-cave', '/gara-cave/', 'The Gara Cave',
     'The limestone cave that makes the third day of the Gara trip different from the others.',
     '/img/prog-gara-cave.webp'),
    ('agabat-valley', '/agabat-valley/', 'The Agabat Valley',
     'Where the sand turns gold and the cliffs turn white, before the chalk field.',
     '/img/agabat-valley-panorama-tiny-people.webp'),
    ('hot-springs', '/hot-springs/', 'Hot springs',
     'The warm springs around Bawiti and El Heiz, and the cold spring on the desert route.',
     '/img/k26-hot-spring-guests.webp'),
]

TYPES = [
    ('honeymoon', '/white-desert-honeymoon/', 'Honeymoon',
     'A private camp for the two of you, dinner on the fire, and the brightest sky in Egypt.',
     '/img/couple-giant-mushroom-formation.webp'),
    ('photography', '/white-desert-photography-tour/', 'Photography',
     'Golden hour, then the night sky: a trip built around the light and the tripod.',
     '/img/k28-photographer-chalk-rock.webp'),
    ('stargazing', '/white-desert-stargazing/', 'Stargazing',
     'No city glow and no schedule: one night under the darkest sky most guests have seen.',
     '/img/milky-way-rock-stargazer.webp'),
    ('family', '/guides/white-desert-family-trip-cairo/', 'Family trip',
     'No hiking and a 4x4 between stops: what the trip is like with children, and what to tell us.',
     '/img/sandboarding-couple-dunes.webp'),
    ('private', '/white-desert-private-tour/', 'Private tour',
     'Your group alone in the 4x4 and at the fire, on the dates you choose, one to ten people.',
     '/img/jeep-white-desert.webp'),
    ('shared', '/white-desert-safari-2-days/', 'Shared Thursday departure',
     'The 2-day trip with a small group: shared departures run every Thursday through the season.',
     '/img/white-formations-field-hero.webp'),
]

DATES = [
    ('nye', '/nye/', "New Year's Eve",
     '31 December into 1 January around the campfire.',
     '/img/camp-night-fire.webp'),
    ('valentines', '/valentines/', "Valentine's Day",
     '13-15 February, a private camp for two.',
     '/img/couple-giant-mushroom-formation.webp'),
    ('christmas', '/christmas-new-year-white-desert/', 'Christmas',
     'Christmas Eve and Christmas Day under the stars.',
     '/img/camp-dusk-bluehour.webp'),
    ('orthodox', '/orthodox-christmas/', 'Orthodox Christmas',
     '7 January, on a new moon.',
     '/img/camp-tents-starry-night.webp'),
]
