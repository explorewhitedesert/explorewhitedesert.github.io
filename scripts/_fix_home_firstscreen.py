# -*- coding: utf-8 -*-
"""Homepage first screen: one booking action in the header, the length stated once,
and a lighter scrim so the desert reads behind the copy on a phone.

The display line "2 Days / One Night Camping" stays the only place that states the
length: the small line under it and the sentence under the headline lose it.
Run from the repo root: python3 scripts/_fix_home_firstscreen.py
"""
import io, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

COPY = {
 'index.html': ('Camping from Cairo',
                'The White Desert lies about four hours south of Cairo. 4x4, Bedouin guide, camp and all meals included.'),
 'ar/index.html': ('تخييم من القاهرة',
                   'الصحراء البيضاء على أربع ساعات جنوب القاهرة. سيارة دفع رباعي، مرشد بدوي، مخيم وكل الوجبات مشمولة.'),
 'cs/index.html': ('Stanování z Káhiry',
                   'Bílá poušť leží čtyři hodiny jižně od Káhiry. 4x4, beduínský průvodce, tábor a všechna jídla v ceně.'),
 'da/index.html': ('Camping fra Kairo',
                   'Den Hvide Ørken ligger fire timer syd for Kairo. 4x4, beduinguide, lejr og alle måltider inkluderet.'),
 'de/index.html': ('Camping ab Kairo',
                   'Die Weiße Wüste liegt vier Stunden südlich von Kairo. 4x4, Beduinenführer, Camp und alle Mahlzeiten inklusive.'),
 'es/index.html': ('Camping desde El Cairo',
                   'El Desierto Blanco está a cuatro horas al sur de El Cairo. 4x4, guía beduino, campamento y todas las comidas incluidos.'),
 'fr/index.html': ('Camping depuis Le Caire',
                   'Le Désert Blanc se trouve à quatre heures au sud du Caire. 4x4, guide bédouin, bivouac et tous les repas inclus.'),
 'it/index.html': ('Campeggio dal Cairo',
                   'Il Deserto Bianco è a quattro ore a sud del Cairo. 4x4, guida beduina, campo e tutti i pasti inclusi. Il prezzo è a persona e si salda dopo il viaggio.'),
 'ja/index.html': ('カイロ発・キャンプ',
                   'カイロから南へ4時間、白い砂漠。4WD、ベドウィンのガイド、キャンプ、食事はすべて込みです。'),
 'ko/index.html': ('카이로 출발 캠핑',
                   '카이로에서 남쪽으로 네 시간. 화이트 데저트, 4WD와 베두인 가이드, 캠프와 모든 식사 포함.'),
 'nl/index.html': ('Kamperen vanuit Caïro',
                   'De Witte Woestijn ligt vier uur ten zuiden van Caïro. 4x4, Bedoeïenengids, kamp en alle maaltijden inbegrepen. De tour wordt per persoon afgerekend, en je betaalt na de reis.'),
 'pl/index.html': ('Camping z Kairu',
                   'Biała Pustynia leży cztery godziny na południe od Kairu. 4x4, przewodnik beduiński, obóz i wszystkie posiłki w cenie. Wycieczka jest liczona od osoby, a płacisz po wycieczce.'),
 'pt/index.html': ('Camping desde o Cairo',
                   'O Deserto Branco fica a quatro horas a sul do Cairo. 4x4, guia beduíno, acampamento e todas as refeições incluídas. A viagem é cobrada por pessoa, e paga depois da viagem.'),
 'ru/index.html': ('Лагерь в пустыне из Каира',
                   'Белая пустыня лежит в четырёх часах к югу от Каира. Внедорожник 4x4, бедуинский гид, лагерь и все приёмы пищи включены.'),
 'sv/index.html': ('Camping från Kairo',
                   'Vita öknen ligger fyra timmar söder om Kairo. 4x4, beduinguide, läger och alla måltider ingår.'),
 'tr/index.html': ('Kahire’den kamp',
                   'Beyaz Çöl, Kahire’nin dört saat güneyinde. 4x4, Bedevi rehber, kamp ve tüm yemekler dahil.'),
 'zh/index.html': ('开罗出发露营',
                   '开罗以南四小时就是白沙漠。四驱车、贝都因向导、营地和全部餐食都包含在内。'),
}


def main():
    for rel, (l1, sub) in sorted(COPY.items()):
        p = os.path.join(ROOT, rel)
        s = io.open(p, encoding='utf-8').read()
        n1 = re.subn(r'(<i class="hp-l1">).*?(</i>)', lambda m: m.group(1) + l1 + m.group(2), s, count=1, flags=re.S)
        s2, c1 = n1
        s3, c2 = re.subn(r'(<p class="hero-sub">).*?(</p>)', lambda m: m.group(1) + sub + m.group(2), s2, count=1, flags=re.S)
        s4, c3 = re.subn(r'<body>', '<body class="home">', s3, count=1)
        io.open(p, 'w', encoding='utf-8').write(s4)
        print('%-18s l1:%d sub:%d body:%d' % (rel, c1, c2, c3))


if __name__ == '__main__':
    main()
