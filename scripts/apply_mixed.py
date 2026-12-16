#!/usr/bin/env python3
"""Merge a delivered mixed-content translation file into a locale's 2-day key file.

  python3 scripts/apply_mixed.py <locale> <file.json>

The delivered files come in three shapes: {"strings":[{page,key,section,en}]} where 'en' holds the
translation, a flat {key: text} map, or {"keys":[...]}. All three are normalised here, and the key
file is rebuilt from the current English extraction so the mixed keys line up with what the
renderer will find in the composed page.
"""
import json, subprocess, sys, os

EN='/tmp/en_full.json'
def main(loc, path):
    if not os.path.exists(EN):
        subprocess.check_call([sys.executable,'scripts/extract_keys.py',
                               'white-desert-safari-2-days/index.html',EN,'x'])
    new=json.load(open(EN,encoding='utf-8'))['keys']
    d=json.load(open(path,encoding='utf-8'))
    if isinstance(d,dict) and 'strings' in d:
        mix={r['key']: (r.get('t') or r.get('en') or '') for r in d['strings']}
    elif isinstance(d,dict) and 'keys' in d:
        mix={r['key']: (r.get('t') or '') for r in d['keys']}
    elif isinstance(d,dict):
        mix={k:v for k,v in d.items() if isinstance(v,str)}
    else:
        mix={r['key']: (r.get('t') or r.get('en') or '') for r in d}
    kf='content/programme-keys/%s-white-desert-safari-2-days.json'%loc
    old={e['key']:e for e in json.load(open(kf,encoding='utf-8'))['keys']}
    out=[];mf=0;empty=0
    for k in new:
        t = mix.get(k['key'],'') if k['kind']=='mixed' else (old.get(k['key'],{}).get('t') or '')
        if k['kind']=='mixed' and t: mf+=1
        if not t: empty+=1
        out.append({'key':k['key'],'tag':k['tag'],'section':k['section'],'kind':k['kind'],'en':k['en'],'t':t})
    json.dump({'page':'white-desert-safari-2-days','reference':'en','locale':loc,'count':len(out),'keys':out},
              open(kf,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('%s keys %d mixed filled %d empty %d'%(loc,len(out),mf,empty))
if __name__=='__main__':
    main(sys.argv[1], sys.argv[2])
