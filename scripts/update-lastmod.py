#!/usr/bin/env python3
"""Rewrite every sitemap <lastmod> from the real git commit date of the page it points at,
and set the sitemap index lastmod to today. Run after any page build, before commit."""
import subprocess, re, datetime, glob, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

out = subprocess.run(['git','log','--format=COMMIT %cs','--name-only'],capture_output=True,text=True).stdout.splitlines()
cur=None; dates={}
for line in out:
    if line.startswith('COMMIT '): cur=line.split()[1]
    elif line.strip() and cur: dates.setdefault(line.strip(), cur)

today=datetime.date.today().isoformat()
tot=0
for p in sorted(glob.glob('sitemaps/sitemap-*.xml')):
    s=open(p,encoding='utf-8').read()
    parts=s.split('<url>'); outp=[parts[0]]
    for blk in parts[1:]:
        m=re.search(r'<loc>([^<]+)</loc>', blk)
        if not m: outp.append(blk); continue
        path=m.group(1).replace('https://explorewhitedesert.com/','')
        if path=='' or path.endswith('/'): path=(path or '')+'index.html'
        d=dates.get(path)
        if d and '<lastmod>' in blk:
            blk=re.sub(r'<lastmod>[^<]*</lastmod>','<lastmod>%s</lastmod>'%d, blk, count=1); tot+=1
        outp.append(blk)
    open(p,'w',encoding='utf-8').write('<url>'.join(outp))

idx=open('sitemap.xml',encoding='utf-8').read()
idx=re.sub(r'<lastmod>[^<]*</lastmod>','<lastmod>%s</lastmod>'%today,idx)
open('sitemap.xml','w',encoding='utf-8').write(idx)
print('lastmod updated on %d entries, index set to %s' % (tot, today))
