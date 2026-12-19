#!/usr/bin/env python3
"""Compare every localized page against the English page it mirrors.

Flags: (1) unit figures the English page does not state, (2) sentences repeated
inside one page, (3) pages much shorter than their English source.
Usage: python3 scripts/i18n_factcheck.py [--json out.json] [--locale ja ...]
"""
import re, glob, os, sys, json, collections

LOCALES = ['ar','cs','da','de','es','fr','id','it','ja','ko','nl','no','pl','pt','ru','sv','tr','zh']
UNIT = {
 'km':('dist',r'km|キロ|公里|킬로'), 'km2':('area',r'km2|km²|キロ平方'),
 'hour':('dur',r'hours?|hrs?|Stunden?|heures?|horas?|ore|час\w*|godzin\w*|hodin\w*|timmar|timar|timer|timers?|時間|시간|小时|小時|saat|tuntia|saa'),
 'min':('dur',r'min\w*|Minuten|minutes|minutos|minuti|минут\w*|minut\w*|分'),
 'day':('dur',r'days?|Tage[n]?|jours?|días?|giorni|дн\w+|dni|dní|dagar|dage|days?|gün|日|天|박|泊'),
 'temp':('temp',r'°C|°|度'),
 'pct':('pct',r'%'),
}
def strip_chrome(s):
    s = re.sub(r'<script.*?</script>','',s,flags=re.S)
    s = re.sub(r'<style.*?</style>','',s,flags=re.S)
    s = re.sub(r'<nav\b.*?</nav>','',s,flags=re.S)
    s = re.sub(r'<footer\b.*?</footer>','',s,flags=re.S)
    s = re.sub(r'<div class="sticky[^"]*".*?</div>\s*</div>','',s,flags=re.S)
    s = re.sub(r'<div class="bkbar.*?</div>\s*</div>','',s,flags=re.S)
    s = re.sub(r'<div class="waCta.*?</div>','',s,flags=re.S)
    s = re.sub(r'<div class="ewd-ask.*?</div>\s*</div>','',s,flags=re.S)
    s = re.sub(r'<p class="wa-inline".*?</p>','',s,flags=re.S)
    s = re.sub(r'<a\b[^>]*wa\.me[^>]*>.*?</a>','',s,flags=re.S)
    return s
def text(f):
    s = open(f,encoding='utf-8',errors='replace').read()
    s = strip_chrome(s)
    s = re.sub(r'<[^>]+>',' ',s)
    s = s.replace('&deg;','°').replace('&nbsp;',' ').replace('&#176;','°')
    s = re.sub(r'&[a-z#0-9]+;',' ',s)
    s = re.sub(r'[٠-٩]',lambda m:str(ord(m.group(0))-0x660),s)
    s = re.sub(r'[۰-۹]',lambda m:str(ord(m.group(0))-0x6f0),s)
    s = re.sub(r'(\d)-(\d)',r'\1 \2',s)          # 2-day -> 2 day
    s = re.sub(r'(\d)(day|days|night|nights|日|泊|天)',r'\1 \2',s)
    return re.sub(r'\s+',' ',s).strip()
def full(f):
    s=open(f,encoding='utf-8',errors='replace').read()
    s=re.sub(r'<script.*?</script>','',s,flags=re.S); s=re.sub(r'<style.*?</style>','',s,flags=re.S)
    s=re.sub(r'<[^>]+>',' ',s); s=re.sub(r'&[a-z#0-9]+;',' ',s)
    return re.sub(r'\s+',' ',s).strip()

def figs(t):
    out=set()
    for key,(cls,pat) in UNIT.items():
        for m in re.finditer(r'(\d+(?:[.,]\d+)?)\s*(?:'+pat+r')',t,re.I):
            v=m.group(1).replace(',','.')
            if v in ('0','1'): continue
            out.add(cls+':'+v)
    return out
def sents(t):
    parts=re.split(r'(?<=[。．.!?！？])\s*|\n',t)
    c=collections.Counter(p.strip() for p in parts if len(p.strip())>28)
    return {k:v for k,v in c.items() if v>1}
def words(t):
    cjk=len(re.findall(r'[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]',t))
    rest=re.sub(r'[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]',' ',t)
    return len(re.findall(r'\w+',rest))+cjk/2.2
def main():
    locs=[a for a in sys.argv[1:] if a in LOCALES] or LOCALES
    out={'figures':[], 'dupes':[], 'short':[]}
    for loc in locs:
        for f in sorted(glob.glob(loc+'/**/index.html',recursive=True)):
            s=open(f,encoding='utf-8',errors='replace').read()
            m=re.search(r'<link rel="alternate" hreflang="en" href="https://explorewhitedesert\.com(/[^"]*)"',s)
            if not m: continue
            ep=os.path.join(m.group(1).lstrip('/'),'index.html') if m.group(1).strip('/') else 'index.html'
            if not os.path.exists(ep): continue
            lt,et=text(f),text(ep)
            extra=figs(lt)-figs(et)
            if extra: out['figures'].append({'page':f,'en':ep,'extra':sorted(extra)})
            d=sents(lt)
            if d: out['dupes'].append({'page':f,'repeats':{k[:90]:v for k,v in list(d.items())[:4]}})
            lw,ew=words(lt),words(et)
            if ew>150 and lw/ew<0.55: out['short'].append({'page':f,'en':ep,'ratio':round(lw/ew,2),'en_words':int(ew)})
            # second measure on the full visible text, no chrome stripping, to cross-check
            lw2,ew2=words(full(f)),words(full(ep))
            if ew2>150 and lw2/ew2<0.55: out.setdefault('short_full',[]).append({'page':f,'en':ep,'ratio':round(lw2/ew2,2),'en_words':int(ew2)})
    print(json.dumps(out,ensure_ascii=False,indent=1))
if __name__=='__main__': main()
