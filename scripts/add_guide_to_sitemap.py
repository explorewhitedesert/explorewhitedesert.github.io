#!/usr/bin/env python3
"""Add /your-guide/ and /ar/murshidak/ to the sitemap, and link the guide page from /about/."""
import re

ROOT = '/tmp/site'

# ---- sitemap
sm = ROOT + '/sitemaps/sitemap-5.xml'
x = open(sm, encoding='utf-8').read()
if '/your-guide/' not in x:
    block = """<url>
  <loc>https://explorewhitedesert.com/your-guide/</loc>
  <lastmod>2026-12-19</lastmod>
  <xhtml:link rel="alternate" hreflang="en" href="https://explorewhitedesert.com/your-guide/"/>
  <xhtml:link rel="alternate" hreflang="ar" href="https://explorewhitedesert.com/ar/murshidak/"/>
  <xhtml:link rel="alternate" hreflang="x-default" href="https://explorewhitedesert.com/your-guide/"/>
 </url>
<url>
  <loc>https://explorewhitedesert.com/ar/murshidak/</loc>
  <lastmod>2026-12-19</lastmod>
  <xhtml:link rel="alternate" hreflang="ar" href="https://explorewhitedesert.com/ar/murshidak/"/>
  <xhtml:link rel="alternate" hreflang="en" href="https://explorewhitedesert.com/your-guide/"/>
  <xhtml:link rel="alternate" hreflang="x-default" href="https://explorewhitedesert.com/your-guide/"/>
 </url>
</urlset>"""
    x = x.replace('</urlset>', block)
    open(sm, 'w', encoding='utf-8').write(x)
    print('sitemap-5: added 2 urls')

idx = ROOT + '/sitemap.xml'
y = open(idx, encoding='utf-8').read()
y = y.replace('<loc>https://explorewhitedesert.com/sitemaps/sitemap-5.xml</loc>\n  <lastmod>2026-12-17</lastmod>',
              '<loc>https://explorewhitedesert.com/sitemaps/sitemap-5.xml</loc>\n  <lastmod>2026-12-19</lastmod>')
open(idx, 'w', encoding='utf-8').write(y)
print('sitemap index bumped')

# ---- link from /about/
ab = ROOT + '/about/index.html'
h = open(ab, encoding='utf-8').read()
needle = ('<p>Explore White Desert is run by Kareem (Kimo) Nasr, born and raised in Bawiti, the main village of '
          'Bahariya Oasis, at the edge of the Black Desert.</p>')
add = ('<p>Explore White Desert is run by Kareem (Kimo) Nasr, born and raised in Bawiti, the main village of '
       'Bahariya Oasis, at the edge of the Black Desert. He has his own page, in his own words: '
       '<a href="/your-guide/">I&rsquo;m your guide in the White Desert</a>.</p>')
if needle in h and '/your-guide/' not in h:
    h = h.replace(needle, add, 1)
    open(ab, 'w', encoding='utf-8').write(h)
    print('about page: link added')
else:
    print('about page: needle missing or link present', needle in h, '/your-guide/' in h)
