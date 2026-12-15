#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the Bahariya Oasis destination page in six languages.

Each page is cloned from a live article page in that language, so the shell
(nav, language menu, footer, sticky bar, scripts) and the article rhythm are
the site's own. Only the head's page meta, the hreflang cluster, the JSON-LD,
the article body and the WhatsApp prefill are replaced.

Run from the repo root: python3 scripts/build_bahariya_oasis.py
"""
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://explorewhitedesert.com'
CONTENT = os.path.join(ROOT, 'content', 'bahariya-oasis')
DATE = '2026-12-15'

LANGS = ['en', 'de', 'fr', 'es', 'it', 'nl']

# slug, template page in that language, crumb labels, H1/title, meta description
CFG = {
    'en': dict(
        path='bahariya-oasis',
        template='guides/black-desert-egypt/index.html',
        home='Home', hub='Guides', crumb='Bahariya Oasis',
        title='Bahariya Oasis Egypt: White Desert guide and how to visit',
        h1="Bahariya Oasis: the gateway to Egypt's White Desert",
        desc=("Bahariya Oasis in Egypt: what the oasis is, how you reach it from Cairo, and the eleven places "
              "worth seeing around it, from the Black Desert to Djara Cave, with real photographs."),
        og='/img/hero2026/sunset-orange-purple-928.webp',
        wa='Bahariya Oasis', locale='en_GB',
    ),
    'de': dict(
        path='de/bahariya-oase',
        template='de/guides/bahariya-oase-guide/index.html',
        home='Startseite', hub='Ratgeber', crumb='Oase Bahariya',
        title='Bahariya Oase Ägypten: Weiße Wüste und alle Sehenswürdigkeiten',
        h1='Die Oase Bahariya: das Tor zur Weißen Wüste',
        desc=("Die Oase Bahariya in Ägypten: was die Oase ist, wie Sie von Kairo hinkommen und die elf Orte, "
              "die sich rundherum lohnen, von der Schwarzen Wüste bis zur Djara-Höhle, mit echten Fotos."),
        og='/img/hero2026/sunset-orange-purple-928.webp',
        wa='Oase Bahariya', locale='de_DE',
    ),
    'fr': dict(
        path='fr/oasis-bahariya',
        template='fr/guides/guide-oasis-bahariya/index.html',
        home='Accueil', hub='Guides', crumb='Oasis de Bahariya',
        title="Oasis de Bahariya Égypte : désert Blanc et que voir",
        h1="L'oasis de Bahariya : la porte du désert Blanc",
        desc=("L'oasis de Bahariya en Égypte : ce qu'elle est, comment y aller depuis Le Caire et les onze lieux "
              "à voir autour, du désert Noir à la grotte de Djara, avec de vraies photos."),
        og='/img/hero2026/sunset-orange-purple-928.webp',
        wa='Oasis de Bahariya', locale='fr_FR',
    ),
    'es': dict(
        path='es/oasis-bahariya',
        template='es/guides/guia-oasis-bahariya/index.html',
        home='Inicio', hub='Guías', crumb='Oasis de Bahariya',
        title='Oasis de Bahariya Egipto: Desierto Blanco y qué ver',
        h1='El oasis de Bahariya: la puerta del Desierto Blanco',
        desc=("El oasis de Bahariya en Egipto: qué es, cómo llegar desde El Cairo y los once lugares que merecen "
              "la pena alrededor, del Desierto Negro a la cueva de Djara, con fotos reales."),
        og='/img/hero2026/sunset-orange-purple-928.webp',
        wa='Oasis de Bahariya', locale='es_ES',
    ),
    'it': dict(
        path='it/oasi-bahariya',
        template='it/guides/guida-oasi-bahariya/index.html',
        home='Home', hub='Guide', crumb='Oasi di Bahariya',
        title='Oasi di Bahariya Egitto: Deserto Bianco e cosa vedere',
        h1="L'oasi di Bahariya: la porta del Deserto Bianco",
        desc=("L'oasi di Bahariya in Egitto: cos'è, come arrivare dal Cairo e gli undici luoghi che meritano "
              "intorno, dal Deserto Nero alla grotta di Djara, con foto vere."),
        og='/img/hero2026/sunset-orange-purple-928.webp',
        wa='Oasi di Bahariya', locale='it_IT',
    ),
    'nl': dict(
        path='nl/oase-bahariya',
        template='nl/guides/witte-woestijn-tour-boeken/index.html',
        home='Home', hub='Gidsen', crumb='Bahariya-oase',
        title='Bahariya-oase Egypte: Witte Woestijn en wat je ziet',
        h1='De Bahariya-oase: de poort naar de Witte Woestijn',
        desc=("De Bahariya-oase in Egypte: wat de oase is, hoe je er komt vanuit Caïro en de elf plekken die "
              "de moeite waard zijn, van de Zwarte Woestijn tot de Djaragrot, met echte foto's."),
        og='/img/hero2026/sunset-orange-purple-928.webp',
        wa='Bahariya-oase', locale='nl_NL',
    ),
}

CSS = """
.bwo-hero{position:relative;width:100vw;margin-left:calc(50% - 50vw);height:clamp(240px,36vh,400px);overflow:hidden;background:#0c0a08;grid-column:1/-1}
@media(min-width:780px){.bwo-hero{width:100%;margin-left:0;border-radius:14px;height:clamp(300px,42vh,430px)}}
.bwo-car{position:absolute;inset:0}
.bwo-slide{position:absolute;inset:0;margin:0;opacity:0;transition:opacity 1.6s ease}
.bwo-slide.is-on{opacity:1}
.bwo-slide img{width:100%;height:100%;object-fit:cover;object-position:50% 55%;display:block}
.bwo-cap{max-width:760px;margin:10px auto 0;padding:0 18px;font-size:.78rem;line-height:1.4;color:#7a6d5d;text-align:center;min-height:1.4em}
.bwo-route{max-width:760px;margin:0 auto 12px;font-size:.82rem;line-height:1.45;color:#4d4437;background:#f3ece1;border-radius:8px;padding:8px 12px}
@media (prefers-reduced-motion: reduce){.bwo-slide{transition:none}.bwo-slide:not(.is-on){display:none}}
"""

JS = """
(function(){
  var root=document.getElementById('bwoCar'); if(!root) return;
  var slides=[].slice.call(root.querySelectorAll('.bwo-slide'));
  if(slides.length<2) return;
  var cap=document.getElementById('bwoCap');
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(reduce) return;
  var i=0,timer=null,stopped=false;
  function show(n){
    i=(n+slides.length)%slides.length;
    slides.forEach(function(s,k){ s.classList.toggle('is-on',k===i); });
    if(cap&&slides[i].getAttribute('data-cap')) cap.textContent=slides[i].getAttribute('data-cap');
  }
  function start(){ if(stopped||timer) return; timer=setInterval(function(){ show(i+1); },5000); }
  function pause(){ if(timer){ clearInterval(timer); timer=null; } }
  function stopForGood(){ stopped=true; pause(); }
  root.addEventListener('mouseenter',pause);
  root.addEventListener('mouseleave',function(){ if(!stopped) start(); });
  root.addEventListener('touchstart',stopForGood,{passive:true});
  root.addEventListener('click',stopForGood);
  document.addEventListener('visibilitychange',function(){ if(document.hidden){ pause(); } else if(!stopped){ start(); } });
  function swap(){
    slides.forEach(function(s){
      var im=s.querySelector('img[data-src]'); if(!im) return;
      if(im.getAttribute('data-srcset')){ im.srcset=im.getAttribute('data-srcset'); im.removeAttribute('data-srcset'); }
      im.src=im.getAttribute('data-src'); im.removeAttribute('data-src');
    });
    start();
  }
  if(document.readyState==='complete'){ swap(); }
  else { window.addEventListener('load',swap,{once:true}); }
})();
"""


def read(path):
    with io.open(os.path.join(ROOT, path), encoding='utf-8') as fh:
        return fh.read()


def write(path, text):
    full = os.path.join(ROOT, path)
    d = os.path.dirname(full)
    if d and not os.path.isdir(d):
        os.makedirs(d)
    with io.open(full, 'w', encoding='utf-8') as fh:
        fh.write(text)


def body_for(lang, wa):
    parts = []
    for n in (1, 2):
        parts.append(read(os.path.join('content', 'bahariya-oasis', '%s-%d.html' % (lang, n))))
    return '\n'.join(parts).replace('{{WA}}', wa)


def build(lang):
    c = CFG[lang]
    url = BASE + '/' + c['path'] + '/'
    html = read(c['template'])
    wa = ('https://wa.me/201278220004?text=Hello%21%20I%20was%20reading%20%22'
          + c['wa'].replace(' ', '%20').replace("'", '%27')
          + '%22%20on%20explorewhitedesert.com%20and%20I%20would%20like%20to%20ask%20about%20dates.'
          + '&utm_source=website&utm_medium=whatsapp&utm_campaign=' + c['path'].replace('/', '-'))

    # 1. title / description / og / canonical
    html = re.sub(r'<title>.*?</title>', '<title>%s</title>' % c['title'], html, count=1, flags=re.S)
    for pat in (r'(<meta name="description" content=")[^"]*(")',
                r'(<meta property="og:description" content=")[^"]*(")'):
        html = re.sub(pat, lambda m: m.group(1) + c['desc'] + m.group(2), html, count=1)
    html = re.sub(r'(<meta property="og:title" content=")[^"]*(")',
                  lambda m: m.group(1) + c['title'] + m.group(2), html, count=1)
    html = re.sub(r'(<meta property="og:url" content=")[^"]*(")',
                  lambda m: m.group(1) + url + m.group(2), html, count=1)
    html = re.sub(r'(<meta property="og:image" content=")[^"]*(")',
                  lambda m: m.group(1) + BASE + c['og'] + m.group(2), html, count=1)
    html = re.sub(r'(<link rel="canonical" href=")[^"]*(")',
                  lambda m: m.group(1) + url + m.group(2), html, count=1)

    # 2. hreflang cluster: replace every alternate link with the full six-language set
    alts = []
    for l in LANGS:
        u = BASE + '/' + CFG[l]['path'] + '/'
        alts.append('<link rel="alternate" hreflang="%s" href="%s">' % (l, u))
        if l == 'en':
            for reg in ('en-US', 'en-GB', 'en-AU'):
                alts.append('<link rel="alternate" hreflang="%s" href="%s">' % (reg, u))
        if l == 'de':
            alts.append('<link rel="alternate" hreflang="de-AT" href="%s">' % u)
            alts.append('<link rel="alternate" hreflang="de-CH" href="%s">' % u)
        if l == 'es':
            alts.append('<link rel="alternate" hreflang="es-MX" href="%s">' % u)
        if l == 'fr':
            alts.append('<link rel="alternate" hreflang="fr-BE" href="%s">' % u)
    alts.append('<link rel="alternate" hreflang="x-default" href="%s">' % (BASE + '/bahariya-oasis/'))
    html = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\s*', '', html)
    html = html.replace('<link rel="canonical"', '\n'.join(alts) + '\n<link rel="canonical"', 1)

    # 3. JSON-LD
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": c['h1'], "description": c['desc'], "inLanguage": lang,
         "image": BASE + c['og'], "datePublished": DATE, "dateModified": DATE,
         "author": {"@id": BASE + "/#business"}, "publisher": {"@id": BASE + "/#business"},
         "mainEntityOfPage": {"@type": "WebPage", "@id": url},
         "about": {"@type": "Place", "name": "Bahariya Oasis",
                   "alternateName": "الواحات البحرية",
                   "sameAs": "https://en.wikipedia.org/wiki/Bahariya_Oasis"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": c['home'], "item": BASE + '/' + ('' if lang == 'en' else lang + '/')},
            {"@type": "ListItem", "position": 2, "name": c['hub'], "item": BASE + '/' + ('' if lang == 'en' else lang + '/') + 'guides/'},
            {"@type": "ListItem", "position": 3, "name": c['crumb'], "item": url}]}]}
    html = re.sub(r'<script type="application/ld\+json">.*?</script>',
                  lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>',
                  html, count=1, flags=re.S)

    # 4. article body
    body = body_for(lang, wa)
    html = re.sub(r'<article>.*?</article>',
                  lambda m: '<article><div class="wrap">' + body + '</div></article>',
                  html, count=1, flags=re.S)

    # 5. every WhatsApp link outside the article carries the new page's prefill
    html = re.sub(r'https://wa\.me/201278220004\?text=[^"]*', wa, html)

    # 6. carousel CSS + JS
    if 'bwo-hero' in html and '.bwo-hero{' not in html:
        html = html.replace('</head>', '<style>' + CSS + '</style></head>', 1)
    if 'bwoCar' in html and "getElementById('bwoCar')" not in html:
        html = html.replace('</body>', '<script>' + JS + '</script></body>', 1)

    out = os.path.join(c['path'], 'index.html')
    write(out, html)
    o, cl = html.count('<div'), html.count('</div>')
    print('%-22s %6d bytes  div %d/%d  h2=%d  img=%d' % (out, len(html), o, cl,
                                                         html.count('<h2'), html.count('<img')))


if __name__ == '__main__':
    for l in (sys.argv[1:] or LANGS):
        build(l)
