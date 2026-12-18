#!/usr/bin/env python3
"""Make every content image's alt text describe the picture.

The site already has alt text on every image and already localises it per
language. The defect this fixes is narrower: on a number of pages the alt of a
photo is the page's own title ("Best Time to Visit the White Desert, Egypt" on
a photo of tents at sunrise), which tells Google Images nothing about the
picture and competes with itself across pages.

Rule: if an image's alt is a page title anywhere on the site, replace it with
the descriptive alt that image already carries in the same language elsewhere
on the site. Nothing else is touched - not the src, not the srcset, not the
markup around it, not a single byte outside the alt value.

Only alts that are page titles are changed, plus the handful of images whose
existing descriptions are factually wrong (checked against the image itself)
or that have no clean description in their language yet. Those live in
CANON below, written per language.

Run from the repo root:  python3 scripts/fix_image_alt.py [--dry]
"""
import collections
import os
import re
import sys

LOCALES = {'ar', 'cs', 'da', 'de', 'es', 'fr', 'id', 'it', 'ja', 'ko',
           'nl', 'no', 'pl', 'pt', 'ru', 'sv', 'tr', 'zh'}
CHROME = {'Explore White Desert', 'Tourist.com partner since 2026', ''}
DRY = '--dry' in sys.argv

IMG = re.compile(r'<img\b[^>]*>', re.I | re.S)
SRC = re.compile(r'\bsrc\s*=\s*(["\'])(.*?)\1', re.S)
ALT = re.compile(r'\balt\s*=\s*(["\'])(.*?)\1', re.S)
TITLE = re.compile(r'<title[^>]*>(.*?)</title>', re.S)
TAGS = re.compile(r'<[^>]+>', re.S)
CARD = re.compile(r'<a\b[^>]*class="[^"]*\bcard\b[^"]*"[^>]*>(.*?)</a>', re.S | re.I)
H3 = re.compile(r'<h3[^>]*>(.*?)</h3>', re.S)

# Descriptions checked against the image itself where the site had none that
# was both clean and true. Key: image path without query, then language.
CANON = {
    'img/fennec-fox-night-800.webp': {
        'en': 'A rounded chalk rock with deep vertical erosion ribs standing on the sand in the White Desert',
    },
    'img/k12-guest-yellow-tent.webp': {
        'en': 'A guest sitting inside a yellow tent on the sand, white chalk formations behind her',
    },
    'img/v4-days-rugs.webp': {
        'en': 'Bowls of soup on a table laid over Bedouin rugs at camp in the evening',
    },
    'img/k1-stars-camp.webp': {
        'en': 'The Milky Way over the lit camp at night in the White Desert',
        'ru': 'Млечный Путь над освещённым лагерем ночью в Белой пустыне',
    },
    'img/k15-white-chalk-ridge.webp': {
        'en': 'A white chalk ridge above the sand in the White Desert, blue sky above',
        'ar': 'حافة طباشيرية بيضاء فوق الرمال في الصحراء البيضاء، والسماء الزرقاء فوقها',
    },
    'img/camp-night-fire.webp': {
        'en': 'Guests sitting around the campfire among the tents under a starry sky in the White Desert',
        'de': 'Gäste sitzen unter einem Sternenhimmel zwischen den Zelten am Lagerfeuer in der Weißen Wüste',
        'es': 'Huéspedes sentados alrededor de la hoguera entre las tiendas bajo un cielo estrellado en el Desierto Blanco',
        'fr': 'Des clients assis autour du feu de camp entre les tentes sous un ciel étoilé dans le Désert Blanc',
        'it': 'Ospiti seduti attorno al falò tra le tende sotto un cielo stellato nel Deserto Bianco',
        'ja': '星空の下、テントの間の焚き火を囲むゲストたち',
        'ko': '별이 총총한 밤, 텐트 사이 모닥불을 둘러싼 게스트들',
        'pt': 'Hóspedes sentados à volta da fogueira entre as tendas sob um céu estrelado no Deserto Branco',
        'ru': 'Гости сидят у костра между палатками под звёздным небом в Белой пустыне',
    },
    'img/k19-sunset-black-tent.webp': {
        'en': 'A black tent on rippled sand at sunset in the White Desert',
        'fr': 'Une tente noire sur le sable ondulé au coucher du soleil dans le Désert Blanc',
        'de': 'Ein schwarzes Zelt auf gewelltem Sand im Sonnenuntergang in der Weißen Wüste',
        'es': 'Una tienda negra sobre arena ondulada al atardecer en el Desierto Blanco',
        'pt': 'Uma tenda preta sobre areia ondulada ao pôr do sol no Deserto Branco',
        'ru': 'Чёрная палатка на волнистом песке на закате в Белой пустыне',
    },
    'img/k19-sunset-black-tent-480.webp': {
        'en': 'A black tent on rippled sand at sunset in the White Desert',
        'fr': 'Une tente noire sur le sable ondulé au coucher du soleil dans le Désert Blanc',
    },
    'img/k27-guests-rock-formation.webp': {
        'en': 'A group of guests posed on and around a big fluted rock in the Black Desert',
        'de': 'Eine Gruppe Gäste posiert auf und um einen großen gerippten Felsen in der Schwarzen Wüste',
        'es': 'Un grupo de huéspedes posando sobre y alrededor de una gran roca estriada en el Desierto Negro',
        'fr': 'Un groupe de clients posant sur et autour d\'un grand rocher strié dans le Désert Noir',
        'it': 'Un gruppo di ospiti in posa su e intorno a una grande roccia striata nel Deserto Nero',
        'ja': '黒砂漠の大きな縞模様の岩の上と周りでポーズをとるゲストのグループ',
        'ko': '흑사막의 커다란 줄무늬 바위 위와 주변에서 포즈를 취한 게스트들',
        'pt': 'Um grupo de hóspedes posando sobre e à volta de uma grande rocha estriada no Deserto Negro',
        'ru': 'Группа гостей позирует на большом ребристом камне и вокруг него в Чёрной пустыне',
    },
    'img/k28-photographer-chalk-rock.webp': {
        'en': 'A photographer standing on a chalk outcrop photographing the White Desert',
        'de': 'Ein Fotograf steht auf einem Kreidefelsen und fotografiert die Weiße Wüste',
        'es': 'Un fotógrafo de pie sobre una roca de creta fotografiando el Desierto Blanco',
        'it': 'Un fotografo in piedi su una roccia di gesso che fotografa il Deserto Bianco',
    },
    'img/k29-chalk-golden-hour-clouds.webp': {
        'en': 'A mushroom-shaped chalk formation against a blue sky with clouds in the White Desert',
        'de': 'Eine pilzförmige Kreideformation vor blauem Himmel mit Wolken in der Weißen Wüste',
        'es': 'Una formación de creta en forma de hongo contra un cielo azul con nubes en el Desierto Blanco',
        'fr': 'Une formation de craie en forme de champignon sur un ciel bleu nuageux dans le Désert Blanc',
        'pt': 'Uma formação de giz em forma de cogumelo contra um céu azul com nuvens no Deserto Branco',
        'ru': 'Меловая формация в форме гриба на фоне синего неба с облаками в Белой пустыне',
        'ar': 'تكوين طباشيري بشكل الفطر أمام سماء زرقاء بها سحب في الصحراء البيضاء',
    },
    'img/k29-chalk-golden-hour-clouds-480.webp': {
        'en': 'A mushroom-shaped chalk formation against a blue sky with clouds in the White Desert',
        'de': 'Eine pilzförmige Kreideformation vor blauem Himmel mit Wolken in der Weißen Wüste',
        'es': 'Una formación de creta en forma de hongo contra un cielo azul con nubes en el Desierto Blanco',
        'fr': 'Une formation de craie en forme de champignon sur un ciel bleu nuageux dans le Désert Blanc',
        'pt': 'Uma formação de giz em forma de cogumelo contra um céu azul com nuvens no Deserto Branco',
        'ru': 'Меловая формация в форме гриба на фоне синего неба с облаками в Белой пустыне',
    },
    # prog-gara.webp is the same sunrise camp photo as camp-sunrise.webp, not a
    # cave picture, so it gets the camp description.
    'img/prog-gara.webp': {
        'en': 'Our camp at sunrise: yellow tents and breakfast tables on rippled sand',
        'cs': 'Náš tábor při východu slunce: žluté stany a snídaňové stoly na zvlněném písku',
        'ru': 'Наш лагерь на рассвете: жёлтые палатки и столы для завтрака на волнистом песке',
        'sv': 'Vårt läger vid soluppgången: gula tält och frukostbord på vågig sand',
    },
    'img/prog-gara-480.webp': {
        'en': 'Our camp at sunrise: yellow tents and breakfast tables on rippled sand',
        'de': 'Unser Camp bei Sonnenaufgang: gelbe Zelte und Frühstückstische auf gewelltem Sand',
        'es': 'Nuestro campamento al amanecer: tiendas amarillas y mesas de desayuno sobre arena ondulada',
        'pt': 'O nosso acampamento ao nascer do sol: tendas amarelas e mesas de pequeno-almoço sobre areia ondulada',
        'ru': 'Наш лагерь на рассвете: жёлтые палатки и столы для завтрака на волнистом песке',
    },
    # The four homepage program cards were built from the English template and
    # kept English alt text on every localized homepage.
    'img/cards/card-2days-524.webp': {
        'zh': '两位客人坐在白沙漠的白垩岩上，面向落日',
        'ko': '하얀 사막의 백악 바위에 앉아 석양을 바라보는 두 게스트',
        'ja': '白砂漠の白亜の岩に座って夕日を眺める二人のゲスト',
        'ru': 'Двое гостей сидят на меловой скале и смотрят на закат в Белой пустыне',
        'tr': 'Beyaz Çöl\'de tebeşir kayanın üzerinde gün batımına bakan iki konuk',
    },
    'img/cards/card-gara-524.webp': {
        'zh': '加拉洞内被暖光照亮的钟乳石和石柱',
        'ko': '가라 동굴 안에서 따뜻한 빛을 받은 종유석과 석순',
        'ja': 'ガラ洞窟の中、暖かい光に照らされた鍾乳石と石柱',
        'ru': 'Сталактиты и колонны в пещере Гара в тёплом свете',
        'tr': 'Gara Mağarası\'nın içinde sıcak ışıkla aydınlanan sarkıtlar ve sütunlar',
    },
    'img/cards/card-bahariya-524.webp': {
        'zh': '一匹骆驼朝巴哈里亚附近的落日走去，身后是一小队驼队',
        'ko': '바하리야 근처에서 지는 해를 향해 걷는 낙타와 뒤따르는 작은 대상',
        'ja': 'バハリヤ近く、沈む夕日へ向かって歩くラクダと、後ろに続く小さなキャラバン',
        'ru': 'Верблюд идёт к заходящему солнцу под Бахарией, позади небольшой караван',
        'tr': 'Bahariya yakınlarında batan güneşe doğru yürüyen bir deve ve arkasında küçük bir kervan',
    },
    'img/cards/card-gem-524.webp': {
        'zh': '一位客人的背影，前方是吉萨三座金字塔',
        'ko': '기자 피라미드 세 개를 앞에 두고 선 게스트의 뒷모습',
        'ja': 'ギザの三つのピラミッドを前にしたゲストの後ろ姿',
        'ru': 'Гостья со спины, впереди три пирамиды Гизы',
        'tr': 'Önünde Giza\'nın üç piramidiyle arkadan görünen bir konuk',
    },
    'img/chalk-sunset-portrait-800.webp': {
        'ar': 'تكوينات الصحراء البيضاء الطباشيرية تحت سماء حمراء عند الغروب',
    },
    'img/camp-tents-starry-night.webp': {
        'ar': 'المخيم تحت النجوم في الصحراء البيضاء',
    },
    'img/chicken-mushroom-daylight.webp': {
        'ar': 'صخرتا الدجاجة والفطر في وضح النهار',
    },
    'img/guest-portrait-agabat-ridge.webp': {
        'ar': 'ضيف على الحافة فوق وادي عجبات',
    },
    'img/camp-tent-4x4-sunset-960.webp': {
        'ar': 'خيمتنا والسيارة الرباعية عند الغروب',
    },
    'img/guest-milkyway.webp': {
        'ar': 'درب التبانة فوق المخيم',
    },
    'img/guest-ridge-agabat-contemplative-480.webp': {
        'tr': 'Agabat yakınlarında bir sırtın üzerinde oturup çölü seyreden bir konuk',
    },
    'img/guest-resting-under-formation-480.webp': {
        'tr': 'Derin mavi bir gökyüzü altında tebeşir kaya oluşumunun yanında dinlenen bir konuk',
    },
    'img/guest-two-palms-oasis-480.webp': {
        'tr': 'Vahada iki uzun hurma ağacının arasında duran bir konuk',
    },
    'img/k8-cave-stalactites.webp': {
        'en': 'Stalactites on the ceiling of the Gara cave',
        'es': 'Estalactitas en el techo de la cueva de Gara',
        'fr': 'Stalactites au plafond de la grotte de Gara',
        'it': 'Stalattiti sul soffitto della grotta di Gara',
        'ru': 'Сталактиты на потолке пещеры Гара',
    },
    'img/agabat-valley-panorama-tiny-people.webp': {
        'zh': '从高处俯瞰阿加巴特山谷，金色的岩石和沙地，两个小小的身影站在沙丘上',
    },
    # The Crystal Mountain page's one photo is a spring pool, and its alt called
    # it generic desert rock. Describe what is actually in the frame.
    'img/cold-spring-480.webp': {
        'en': 'A guest splashing into the cold spring near Bahariya Oasis',
        'ar': 'ضيف يقفز في العين الباردة قرب واحة البحرية',
        'es': 'Un huésped saltando al manantial frío cerca del oasis de Bahariya',
        'ja': 'バハリヤ・オアシス近くの冷たい泉に飛び込むゲスト',
        'ko': '바하리야 오아시스 근처 차가운 샘에 뛰어드는 게스트',
        'zh': '一名游客跳进巴哈里亚绿洲附近的冷泉',
    },
}


def locale_of(path):
    p = path.lstrip('./')
    return p.split('/')[0] if p.split('/')[0] in LOCALES else 'en'


def norm_img(u):
    return u.replace('&amp;', '&').split('?')[0].lstrip('/')


def main():
    pages = []
    for root, dirs, files in os.walk('.'):
        if '.git' in root:
            continue
        for f in files:
            if f.endswith('.html'):
                pages.append(os.path.join(root, f))
    pages.sort()

    # 1. Every page title on the site, so an alt can be recognised as one.
    titles = set()
    for h in pages:
        t = open(h, encoding='utf-8', errors='ignore').read()
        m = TITLE.search(t)
        if not m:
            continue
        ti = TAGS.sub('', m.group(1)).strip()
        titles.add(ti)
        titles.add(re.sub(r'\s*[|–-]\s*Explore White Desert.*$', '', ti).strip())
    titles = {x for x in titles if len(x) > 12}

    # A link card's photo is also labelled with the heading of the page it
    # links to, in every language. That label belongs to the link, not to the
    # photo, so it counts as a title here too.
    card_labels = collections.defaultdict(set)
    for h in pages:
        t = open(h, encoding='utf-8', errors='ignore').read()
        for m in CARD.finditer(t):
            h3 = H3.search(m.group(1))
            if h3:
                label = TAGS.sub('', h3.group(1)).strip()
                if len(label) > 8:
                    card_labels[h].add(label)

    def is_title(alt, page=None):
        if alt in titles or (len(alt) > 25 and any(alt in ti for ti in titles)):
            return True
        return bool(page) and alt in card_labels.get(page, ())

    # 2. What each image is already called, per language, ignoring titles.
    pool = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    for h in pages:
        t = open(h, encoding='utf-8', errors='ignore').read()
        lang = locale_of(h)
        for tag in IMG.findall(t):
            s, a = SRC.search(tag), ALT.search(tag)
            if not s or not a:
                continue
            alt = a.group(2).strip()
            if alt in CHROME or is_title(alt, h):
                continue
            pool[norm_img(s.group(2))][lang][alt] += 1

    english = {u: set(c['en']) for u, c in pool.items() if 'en' in c}

    def canonical(img, lang):
        img = norm_img(img)
        if img in CANON and lang in CANON[img]:
            return CANON[img][lang]
        cand = pool.get(img, {}).get(lang)
        if cand:
            # Most used, then longest; never an English string in another language.
            best = sorted(cand.items(), key=lambda kv: (-kv[1], -len(kv[0])))
            for alt, _ in best:
                if lang == 'en' or alt not in english.get(img, ()):
                    return alt
        return None

    # 3. Rewrite only the alt values that are page titles.
    changed = 0
    pages_changed = 0
    unfixed = []
    for h in pages:
        src = open(h, encoding='utf-8', errors='ignore').read()
        lang = locale_of(h)
        out = []
        pos = 0
        touched = 0
        for m in IMG.finditer(src):
            tag = m.group(0)
            a = ALT.search(tag)
            s = SRC.search(tag)
            if not a or not s:
                continue
            alt = a.group(2).strip()
            if alt in CHROME:
                continue
            img = norm_img(s.group(2))
            forced = img in CANON and lang in CANON[img]
            if not forced and not is_title(alt, h):
                continue
            new = canonical(s.group(2), lang)
            if not new or new == alt:
                unfixed.append((h, norm_img(s.group(2)), alt))
                continue
            q = a.group(1)
            esc = new.replace('&', '&amp;').replace(q, '&quot;' if q == '"' else '&#39;')
            newtag = tag[:a.start()] + 'alt=%s%s%s' % (q, esc, q) + tag[a.end():]
            out.append(src[pos:m.start()])
            out.append(newtag)
            pos = m.end()
            touched += 1
        if touched:
            out.append(src[pos:])
            pages_changed += 1
            changed += touched
            if not DRY:
                open(h, 'w', encoding='utf-8').write(''.join(out))

    print('pages scanned %d' % len(pages))
    print('alt values rewritten %d on %d pages%s' % (changed, pages_changed,
                                                     ' (dry run)' if DRY else ''))
    if unfixed:
        print('left alone, no clean description available: %d' % len(unfixed))
        for h, img, alt in unfixed[:20]:
            print('   %s | %s | %s' % (h, img, alt[:60]))


if __name__ == '__main__':
    main()
