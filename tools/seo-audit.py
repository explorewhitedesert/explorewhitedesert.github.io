import re,glob,os
from collections import Counter,defaultdict
P={}
for f in glob.glob('**/index.html',recursive=True):
    u='/'+f.replace('index.html','')
    P[u]=open(f,encoding='utf-8').read()
def stub(s): return 'http-equiv="refresh"' in s or '<title>Redirecting</title>' in s
real={u:s for u,s in P.items() if not stub(s)}
def one(s,p):
    m=re.search(p,s,re.S); return __import__("html").unescape(m.group(1)).strip() if m else ""
R={}
t={u:one(s,r'<title>(.*?)</title>') for u,s in real.items()}
dup=set(x for x,c in Counter(t.values()).items() if c>1 and x)
bad_t=[u for u,x in t.items() if not x or len(x)>65 or x in dup]
R['titles']=(1-len(bad_t)/len(t), f'{len(t)} real pages, {len(bad_t)} over 65 chars/dupes/missing')
d={u:one(s,r'<meta name="description" content="([^"]*)"') for u,s in real.items()}
dupd=set(x for x,c in Counter(d.values()).items() if c>1 and x)
bad_d=[u for u,x in d.items() if not x or len(x)>165 or x in dupd]
R['descriptions']=(1-len(bad_d)/len(d), f'{len(bad_d)} of {len(d)} missing/over 165/duplicate')
can_ok=0
for u,s in P.items():
    c=one(s,r'<link rel="canonical" href="([^"]+)"')
    if not c: continue
    if c.rstrip('/').endswith(u.rstrip('/')): can_ok+=1
    elif stub(s): can_ok+=1     # redirect stub canonicalising to its target is correct
R['canonicals']=(can_ok/len(P), f'{can_ok}/{len(P)} correct (stubs may point to their target)')
prog=[u for u in P if re.search(r'safari|explorer|bahariya-adventure|gara-cave',u)]
ok=0
for u in prog:
    alts=dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="https://explorewhitedesert\.com(/[^"]*)"',P[u]))
    good='x-default' in alts
    for lg,url in alts.items():
        if lg=='x-default': continue
        if url not in P: good=False; break
        back=dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="https://explorewhitedesert\.com(/[^"]*)"',P[url]))
        if u not in back.values(): good=False; break
    ok+=1 if good else 0
R['hreflang']=(ok/len(prog), f'{ok}/{len(prog)} program pages reciprocal with x-default')
sch=0; keys=prog+['/']
for u in keys:
    if '"@type"' in P[u] and ('BreadcrumbList' in P[u] or 'Product' in P[u] or 'TouristTrip' in P[u]): sch+=1
R['schema']=(sch/len(keys), f'{sch}/{len(keys)} program pages + home carry JSON-LD')
inb=defaultdict(set)
for u,s in P.items():
    for h in re.findall(r'href="(/[^"#?]*)"',s):
        h=h if h.endswith('/') or '.' in h.split('/')[-1] else h+'/'
        if h!=u: inb[h].add(u)
orph=[u for u in real if not inb.get(u)]
R['internal links']=(1-len(orph)/len(real), f'{len(orph)} of {len(real)} real pages have no inbound internal link')
UTIL=re.compile(r'/(booking-policy|contact|contacto|kontakt|kontakty|iletisim|rezervasyon-ve-odeme|om-os|om-oss|o-nas|links|postcard|guides|reviews?|avis|recensioni|recensioner|recenzje|recenze|opiniones|avaliacoes|anmeldelser|bewertungen|taqyimat|otzyvy|galerie|galeria|gallery)/?$')
thin=[]; excluded=[]
for u,s in real.items():
    body=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S)
    txt=re.sub(r'<[^>]+>',' ',body); txt=re.sub(r'\s+',' ',txt).strip()
    lang=one(s,r'<html[^>]*lang="([^"]+)"')[:2].lower()
    if UTIL.search(u):
        excluded.append(u); continue
    if lang in ('zh','ja','ko'):
        if len(re.sub(r'\s','',txt))<600: thin.append(u)
    else:
        if len(txt.split())<300: thin.append(u)
R['thin pages']=(1-len(thin)/max(1,len(real)-len(excluded)), f'{len(thin)} of {len(real)-len(excluded)} content pages below 300 words / 600 chars for CJK; {len(excluded)} utility pages excluded by name (booking-policy, contact, about, reviews, guides index, links, postcard, gallery)')
broken=set()
for u,s in P.items():
    for h in re.findall(r'href="(/[^"#?]*)"',s):
        if h.endswith(('.jpg','.png','.webp','.css','.js','.mp4','.xml','.ico','.pdf','.svg')):
            if not os.path.exists('.'+h): broken.add(h)
        else:
            tgt=('.'+h+'index.html') if h.endswith('/') else ('.'+h if h.endswith('.html') else '.'+h+'/index.html')
            if not os.path.exists(tgt): broken.add(h)
R['broken links']=(1 if not broken else max(0,1-len(broken)/50), f'{len(broken)} missing internal targets {sorted(broken)[:3]}')
tot=noalt=0
for s in P.values():
    for im in re.findall(r'<img[^>]*>',s):
        tot+=1
        if 'alt=' not in im: noalt+=1
R['image alt']=(1-noalt/tot, f'{noalt} of {tot} img tags without alt')
for k,(v,e) in R.items(): print(f'{k:16s} {v*100:6.1f}%  {e}')
print(f'\nSCORE {sum(v for v,_ in R.values())/len(R)*10:.2f}/10')
