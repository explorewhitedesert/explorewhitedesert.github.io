#!/usr/bin/env python3
"""Run every cycle, before anything else is reported.

1. Static: broken internal page links, grouped by language cluster. Any hit is drift.
2. Live: HTTP status of each language's 2-day trip page. Any non-200 goes at the TOP
   of the report to main, above everything else, because a language whose main trip
   link 404s is a lost booking.

Run from the repo root: python3 scripts/langcheck.py
"""
import re,os,glob,subprocess,collections
BASE='https://explorewhitedesert.com'
# 1. static: broken internal page links per language cluster
def lang_of(p):
    d=p.split('/')[0]
    return d if '/' in p else 'en'
bad=collections.defaultdict(set)
for p in glob.glob('**/index.html',recursive=True):
    s=open(p,encoding='utf-8',errors='ignore').read()
    for h in set(re.findall(r'href="(/[^"#?]+)"',s)):
        if h.endswith(('.xml','.txt','.pdf','.jpg','.jpeg','.png','.webp','.svg','.ico','.css','.js','.mp4','.woff2','.webm')): continue
        if not os.path.exists(h.strip('/')+'/index.html'):
            bad[lang_of(p)].add(h)
print('BROKEN INTERNAL LINKS BY LANGUAGE:', {k:len(v) for k,v in bad.items()} or 'none')
for k,v in bad.items(): print('  ',k,sorted(v)[:5])
# 2. live: each language's 2-day trip page
s=open('white-desert-safari-2-days/index.html',encoding='utf-8').read()
alts=[(m.group(1),m.group(2)) for m in re.finditer(r'<link[^>]*rel="alternate"[^>]*hreflang="([^"]+)"[^>]*href="([^"]+)"',s)]
alts=[(c,h) for c,h in alts if not c.lower().startswith('x')]
urls={c:h for c,h in alts if c.lower() in ('en',)}
for c,h in alts:
    base=c.split('-')[0].lower()
    urls.setdefault(base,h)
urls['en']=BASE+'/white-desert-safari-2-days/'
print('\nLIVE TRIP PAGE PER LANGUAGE:')
fails=[]
for lang,u in sorted(urls.items()):
    code=subprocess.run(['curl','-s','-o','/dev/null','-w','%{http_code}','--max-time','20',u+'?v=%d'%os.getpid()],capture_output=True,text=True).stdout.strip()
    print(f'  {lang:3s} {code} {u}')
    if code!='200': fails.append((lang,u,code))
print('NON-200:',fails if fails else 'none')
