# -*- coding: utf-8 -*-
"""Publish first-screen variant A (Kareem's pick) on all seventeen homepages.

The heavy display line goes; in its place a small facts kicker and the review line,
then one serif headline in mixed case, in warm white with the copy shadow kept.
The photo, the header pill and everything below the hero are untouched.

Run from the repo root: python3 scripts/_publish_hero_a.py
"""
import io, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# language -> (kicker, headline)
V = {
 'index.html': ('2 days &middot; 1 night &middot; camping', 'Two days under the desert stars'),
 'ar/index.html': ('يومان &middot; ليلة واحدة &middot; تخييم', 'يومان تحت نجوم الصحراء'),
 'cs/index.html': ('2 dny &middot; 1 noc &middot; kempování', 'Dva dny pod hvězdami pouště'),
 'da/index.html': ('2 dage &middot; 1 nat &middot; camping', 'To dage under ørkenens stjerner'),
 'de/index.html': ('2 Tage &middot; 1 Nacht &middot; Camping', 'Zwei Tage unter den Sternen der Wüste'),
 'es/index.html': ('2 días &middot; 1 noche &middot; camping', 'Dos días bajo las estrellas del desierto'),
 'fr/index.html': ('2 jours &middot; 1 nuit &middot; camping', 'Deux jours sous les étoiles du désert'),
 'it/index.html': ('2 giorni &middot; 1 notte &middot; campeggio', 'Due giorni sotto le stelle del deserto'),
 'ja/index.html': ('2日間 &middot; 1泊 &middot; キャンプ', '砂漠の星の下で過ごす二日間'),
 'ko/index.html': ('2일 &middot; 1박 &middot; 캠핑', '사막의 별 아래에서 보내는 이틀'),
 'nl/index.html': ('2 dagen &middot; 1 nacht &middot; kamperen', 'Twee dagen onder de sterren van de woestijn'),
 'pl/index.html': ('2 dni &middot; 1 noc &middot; kemping', 'Dwa dni pod gwiazdami pustyni'),
 'pt/index.html': ('2 dias &middot; 1 noite &middot; camping', 'Dois dias sob as estrelas do deserto'),
 'ru/index.html': ('2 дня &middot; 1 ночь &middot; кемпинг', 'Два дня под звёздами пустыни'),
 'sv/index.html': ('2 dagar &middot; 1 natt &middot; camping', 'Två dagar under öknens stjärnor'),
 'tr/index.html': ('2 gün &middot; 1 gece &middot; kamp', 'Çölün yıldızları altında iki gün'),
 'zh/index.html': ('两天 &middot; 一晚 &middot; 露营', '沙漠星空下的两天'),
}

CSS = """
/* 20261214: Kareem picked variant A. The heavy display line is gone; a small facts
   kicker and the review line carry the numbers, and one serif headline in mixed case
   carries the promise. Warm white with the copy shadow, over the phone scrim. */
.hero-kicker{margin:0 0 .5em;font-size:.8rem;font-weight:700;letter-spacing:.12em;color:rgba(255,255,255,.94);
  text-shadow:0 1px 10px rgba(0,0,0,.62)}
.hero-rev{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:0 0 1em;font-size:.95rem;color:#fffdf7;
  text-shadow:0 1px 10px rgba(0,0,0,.62)}
.hero-rev .hero-rev-stars{color:#f2b01e;letter-spacing:.06em;font-size:1rem}
.hero-rev a{color:inherit;text-decoration:underline;text-underline-offset:3px;font-weight:600}
.hero-home h1.hero-h1-a{font-family:var(--serif,Georgia,"Times New Roman",serif);font-weight:500;letter-spacing:-.015em;
  line-height:1.08;color:#fffdf7;margin:0 0 .55em;font-size:clamp(2.05rem,8.2vw,3.4rem);
  text-shadow:0 2px 18px rgba(0,0,0,.58),0 1px 3px rgba(0,0,0,.42)}
@media (max-width:779px){.hero-home h1.hero-h1-a{font-size:clamp(1.95rem,7.8vw,2.6rem)}}
"""


def main():
    css_path = os.path.join(ROOT, 'css/site-home.css')
    css = io.open(css_path, encoding='utf-8').read()
    if '.hero-h1-a' not in css:
        io.open(css_path, 'a', encoding='utf-8').write(CSS)
        print('css: headline rules added')
    for rel, (kicker, headline) in sorted(V.items()):
        p = os.path.join(ROOT, rel)
        s = io.open(p, encoding='utf-8').read()
        m = re.search(r'<p class="hero-price">.*?</p>', s, re.S)
        assert m, rel
        block = m.group(0)
        rev = re.search(r'<i class="hp-l2">(.*?)</i>', block, re.S)
        rev_html = re.sub(r'<span class="stars">[^<]*</span>\s*', '', rev.group(1) if rev else '').strip()
        rev_html = re.sub(r'^\s*(?:&#9733;|★)\s*', '', rev_html)
        review = ('<p class="hero-rev"><span class="hero-rev-stars" aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span>'
                  ' <a href="https://www.tripadvisor.com/Attraction_Review-g303850-d32977405-Reviews-Explore_White_Desert_Bawiti-Bawiti_Giza_Governorate.html"'
                  ' rel="noopener" target="_blank">%s</a></p>' % rev_html)
        s = s.replace(block, '<p class="hero-kicker">%s</p>%s' % (kicker, review), 1)
        s = re.sub(r'<h1[^>]*>.*?</h1>', '<h1 class="hero-h1-a">%s</h1>' % headline, s, count=1, flags=re.S)
        io.open(p, 'w', encoding='utf-8').write(s)
        print('%-18s %s' % (rel, headline))


if __name__ == '__main__':
    main()
