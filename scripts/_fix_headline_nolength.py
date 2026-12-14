# -*- coding: utf-8 -*-
"""The headline carries the promise, not the length: the display line above it is
the one place the first screen states how long the trip is. Each language keeps its
own sentence and only drops the duration clause. Also drops the "1 night" that
repeated the length in the English sticky bar.

Run from the repo root: python3 scripts/_fix_headline_nolength.py
"""
import io, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

H1 = {
 'index.html': 'Sleep under the stars in the White Desert.',
 'ar/index.html': 'نم تحت النجوم في الصحراء البيضاء.',
 'cs/index.html': 'Spěte pod hvězdami v Bílé poušti.',
 'da/index.html': 'Sov under stjernerne i Den Hvide Ørken.',
 'de/index.html': 'Unter den Sternen der Weißen Wüste schlafen.',
 'es/index.html': 'Duerme bajo las estrellas en el Desierto Blanco.',
 'fr/index.html': 'Dormez sous les étoiles dans le Désert Blanc.',
 'it/index.html': 'Dormi sotto le stelle nel Deserto Bianco.',
 'ja/index.html': '白い砂漠の星空の下で眠る旅。',
 'ko/index.html': '화이트 데저트의 별 아래에서 잠들다.',
 'nl/index.html': 'Slaap onder de sterren in de Witte Woestijn.',
 'pl/index.html': 'Śpij pod gwiazdami na Białej Pustyni.',
 'pt/index.html': 'Durma sob as estrelas no Deserto Branco.',
 'ru/index.html': 'Спите под звёздами в Белой пустыне.',
 'sv/index.html': 'Sov under stjärnorna i Vita öknen.',
 'tr/index.html': "Beyaz Çöl'de yıldızların altında uyuyun.",
 'zh/index.html': '在白沙漠的星空下入睡。',
}


def main():
    for rel, h1 in sorted(H1.items()):
        p = os.path.join(ROOT, rel)
        s = io.open(p, encoding='utf-8').read()
        s2, n = re.subn(r'(<h1[^>]*>).*?(</h1>)', lambda m: m.group(1) + h1 + m.group(2), s, count=1, flags=re.S)
        # the English sticky bar repeated the length right next to the display line
        s3, k = re.subn(r'<span class="pp">[^<]*</span>', '', s2, count=1)
        io.open(p, 'w', encoding='utf-8').write(s3)
        print('%-18s h1:%d pp-removed:%d' % (rel, n, k))


if __name__ == '__main__':
    main()
