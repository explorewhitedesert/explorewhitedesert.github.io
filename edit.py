import os, re, sys, json, glob

DRY = '--dry' in sys.argv
ROOT = '/tmp/site'
LANGDIRS = set('ar de fr es it pt nl pl cs da sv tr ru ja ko zh fa'.split())

REPL = [
    # (pattern, replacement, scope)  scope: 'all' or 'en'
    ("Kimo Nasr", "Kareem (Kimo) Nasr", "all"),
    ("Special offer, December 9: $80 per person", "Special offer for departures up to December 9, 2026: $80 per person", "all"),
    ("عرض خاص، ٩ ديسمبر: ٨٠ دولار للفرد", "عرض خاص للرحلات حتى ٩ ديسمبر ٢٠٢٦: ٨٠ دولار للفرد", "all"),
    ("Four hours from Cairo", "Four to five hours from Cairo", "en"),
    ("roughly four hours by 4x4 with stops", "roughly four to five hours by road with stops", "en"),
    ('<div class="pdate">Dates: you choose</div>', '<div class="pdate">Dates: you choose · private or shared</div>', "en"),
    ("We run small groups only.", "We run small groups: a private trip for your own group, or a shared departure with other travelers, 1 to 10 people.", "en"),
    ("Small groups only, 1 to 10 people", "Private trip or shared departure, 1 to 10 people", "en"),
    (">Small groups only<", ">Private or shared, 1 to 10<", "en"),
    ("Private groups of 1 to 10 people", "Private trips or shared groups, 1 to 10 people", "en"),
    ("Small groups: from 1 to 10 guests per trip.", "Small groups: a private trip for your own group, or a shared departure, 1 to 10 guests per trip.", "en"),
    ("Yes. Trips run in small groups, so solo travelers join a friendly group the whole way. Many of our guests are women traveling solo from Europe.",
     "Yes. Trips run in small groups, so solo travelers join a friendly group the whole way, and a private trip for your own group is also possible. Many of our guests are women traveling solo from Europe.", "en"),
    # booking line on EN trip pages
    ("The date is yours to choose: send us the date and we confirm availability on WhatsApp.",
     "The date is yours to choose: send us the date and we confirm availability on WhatsApp. You can take it as a private trip for your own group or join a shared departure. Nothing is paid in advance, and if you cancel you owe nothing: see our <a href=\"/booking-policy/\" style=\"color:var(--accent-dark);font-weight:700\">booking and cancellation policy</a>.", "en"),
    ("The date is yours to choose: send us the date and we confirm availability.",
     "The date is yours to choose: send us the date and we confirm availability. You can take it as a private trip for your own group or join a shared departure. Nothing is paid in advance, and if you cancel you owe nothing: see our <a href=\"/booking-policy/\" style=\"color:var(--accent-dark);font-weight:700\">booking and cancellation policy</a>.", "en"),
    ("The date is yours to choose: send us the date and group size on WhatsApp and we confirm availability.",
     "The date is yours to choose: send us the date and group size on WhatsApp and we confirm availability. You can take it as a private trip for your own group or join a shared departure. Nothing is paid in advance, and if you cancel you owe nothing.", "en"),
    # Arabic group wording
    ("نعمل بمجموعات صغيرة فقط", "نعمل بمجموعات صغيرة: رحلة خاصة لمجموعتك أو رحلة مشتركة مع مسافرين آخرين", "all"),
    ("ننظم مجموعات صغيرة فقط", "ننظم مجموعات صغيرة: رحلة خاصة لمجموعتك أو رحلة مشتركة مع مسافرين آخرين", "all"),
    ("مجموعات صغيرة فقط، من 1 إلى 10 أشخاص", "رحلة خاصة أو مشتركة، من 1 إلى 10 أشخاص", "all"),
    (">مجموعات صغيرة فقط<", ">خاصة أو مشتركة<", "all"),
    ("الدفع بعد الرحلة. إنت اللي تحدد التاريخ", "الدفع بعد الرحلة، ولا تدفع أي شيء مقدمًا، وإذا ألغيت فلا تدفع شيئًا. إنت اللي تحدد التاريخ", "all"),
]

def files():
    out = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in ('.git', 'img', 'js', 'sitemaps')]
        for fn in filenames:
            if fn.endswith('.html') or fn in ('llms.txt', 'llms-full.txt'):
                p = os.path.join(dirpath, fn)
                rel = os.path.relpath(p, ROOT)
                out.append((p, rel))
    return out

def scope_ok(rel, scope):
    if scope == 'all':
        return True
    top = rel.split('/')[0]
    return top not in LANGDIRS

report = []
for p, rel in files():
    s = open(p, encoding='utf-8').read()
    orig = s
    for pat, rep, scope in REPL:
        if not scope_ok(rel, scope):
            continue
        n = s.count(pat)
        if n:
            if DRY:
                for m in re.finditer(re.escape(pat), s):
                    a = max(0, m.start()-70); b = min(len(s), m.end()+70)
                    report.append(f"{rel}\n    [{pat[:40]}] ...{s[a:b].replace(chr(10),' ')}...")
            s = s.replace(pat, rep)
    if s != orig and not DRY:
        open(p, 'w', encoding='utf-8').write(s)

if DRY:
    print('\n'.join(report))
    print('TOTAL contexts:', len(report))
