import os, re, json

ROOT = '/tmp/site'
os.chdir(ROOT)

CANON = re.compile(r'<link rel="canonical" href="([^"]+)">')
LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)

def canon(s):
    m = CANON.search(s)
    return m.group(1) if m else None

def walk(node, fn):
    if isinstance(node, dict):
        fn(node)
        for v in node.values():
            walk(v, fn)
    elif isinstance(node, list):
        for v in node:
            walk(v, fn)

def fix_offers(path):
    s = open(path, encoding='utf-8').read()
    c = canon(s)
    changed = False
    def rep(m):
        nonlocal changed
        head, body, tail = m.group(1), m.group(2), m.group(3)
        try:
            data = json.loads(body)
        except Exception:
            return m.group(0)
        touched = [False]
        def fn(d):
            if d.get('@type') == 'Offer' and isinstance(d.get('url'), str) and 'wa.me' in d['url'] and c:
                d['url'] = c
                touched[0] = True
        walk(data, fn)
        if touched[0]:
            changed = True
            return head + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + tail
        return m.group(0)
    s2 = LD.sub(rep, s)
    if changed:
        open(path, 'w', encoding='utf-8').write(s2)
        return True
    return False

# 1. offer urls off wa.me
n = 0
for dirpath, dirnames, filenames in os.walk('.'):
    dirnames[:] = [d for d in dirnames if d not in ('.git', 'img', 'js', 'sitemaps')]
    for fn in filenames:
        if fn.endswith('.html'):
            p = os.path.join(dirpath, fn)
            if fix_offers(p):
                n += 1
print('offer-url files changed:', n)

# 2. $80 offer with priceValidUntil on the 2-day trip page
p = 'white-desert-safari-2-days/index.html'
s = open(p, encoding='utf-8').read()
special = {"@type": "Offer", "name": "December special", "price": "80", "priceCurrency": "USD",
           "priceValidUntil": "2026-12-09", "availability": "https://schema.org/InStock",
           "url": "https://explorewhitedesert.com/white-desert-safari-2-days/",
           "description": "80 USD per person for departures up to December 9, 2026: 2 days / 1 night camping, paid after the trip."}
def add_special(m):
    head, body, tail = m.group(1), m.group(2), m.group(3)
    try:
        data = json.loads(body)
    except Exception:
        return m.group(0)
    done = [False]
    def fn(d):
        if d.get('@type') in ('TouristTrip', 'Product') and 'offers' in d and not done[0]:
            off = d['offers']
            if isinstance(off, dict):
                if str(off.get('price')) == '80':
                    return
                d['offers'] = [off, special]
            elif isinstance(off, list):
                d['offers'] = off + [special]
            done[0] = True
    walk(data, fn)
    if done[0]:
        return head + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + tail
    return m.group(0)
s2 = LD.sub(add_special, s)
print('special offer added:', s2 != s)
open(p, 'w', encoding='utf-8').write(s2)

# 3. FAQ additions: visible HTML + JSON-LD
EN_Q = [
    ("Do I pay a deposit, and what if I cancel?",
     "No deposit and no card: nothing is paid before the trip, you pay after it. If you cancel, you owe nothing. If we cancel the trip, you pay nothing for the trip.",
     'Full details in our <a href="/booking-policy/" style="color:var(--accent-dark);font-weight:700">booking and cancellation policy</a>.'),
    ("Can I book a private trip, or do I join a group?",
     "Both are possible. Take the trip as a private trip for your own group on your dates, or join a shared departure with other travelers. Tell us which you prefer on WhatsApp and we confirm what is available for your dates.", None),
]
AR_Q = [
    ("هل أدفع مقدمًا؟ وماذا لو ألغيت؟",
     "لا مقدم ولا بطاقة: لا تدفع أي شيء قبل الرحلة، بل تدفع بعدها. إذا ألغيت، فلا تدفع شيئًا. وإذا ألغينا نحن الرحلة، فلا تدفع شيئًا مقابلها.",
     'التفاصيل الكاملة في <a href="/booking-policy/" style="color:var(--accent-dark);font-weight:700">سياسة الحجز والإلغاء (بالإنجليزية)</a>.'),
    ("هل يمكنني حجز رحلة خاصة أم أنضم إلى مجموعة؟",
     "الاثنان متاحان: رحلة خاصة لمجموعتك في التاريخ الذي تختاره، أو الانضمام إلى رحلة مشتركة مع مسافرين آخرين. أخبرنا بما تفضّل ونؤكد لك المتاح في تواريخك.", None),
]

def add_faq_json(path, Q, link_suffix=''):
    s = open(path, encoding='utf-8').read()
    def rep(m):
        head, body, tail = m.group(1), m.group(2), m.group(3)
        try:
            data = json.loads(body)
        except Exception:
            return m.group(0)
        done = [False]
        def fn(d):
            if d.get('@type') == 'FAQPage' and isinstance(d.get('mainEntity'), list) and not done[0]:
                names = [q.get('name', '') for q in d['mainEntity'] if isinstance(q, dict)]
                if Q[0][0] in names:
                    return
                for name, text, extra in Q:
                    d['mainEntity'].append({"@type": "Question", "name": name,
                                            "acceptedAnswer": {"@type": "Answer", "text": text}})
                done[0] = True
        walk(data, fn)
        if done[0]:
            return head + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + tail
        return m.group(0)
    s2 = LD.sub(rep, s)
    open(path, 'w', encoding='utf-8').write(s2)
    return s2 != s

def html_block(Q, cls='h3'):
    out = ''
    for name, text, extra in Q:
        out += f'<{cls}>{name}</{cls}><p>{text}'
        if extra:
            out += ' ' + extra
        out += '</p>'
    return out

# index.html visible FAQ: insert after the "How do I book?" paragraph
p = 'index.html'
s = open(p, encoding='utf-8').read()
anchor = 'booking, payment and cancellation policy</a>.</p>'
assert s.count(anchor) == 1, s.count(anchor)
s = s.replace(anchor, anchor + html_block(EN_Q))
open(p, 'w', encoding='utf-8').write(s)
print('index faq json:', add_faq_json(p, EN_Q))

# faq page visible
p = 'faq/index.html'
s = open(p, encoding='utf-8').read()
anchor = '<h3>Is one night enough for the White Desert?</h3>'
assert s.count(anchor) == 1, s.count(anchor)
s = s.replace(anchor, html_block(EN_Q) + anchor)
open(p, 'w', encoding='utf-8').write(s)
print('faq page json:', add_faq_json(p, EN_Q))

# ar faq visible
p = 'ar/faq/index.html'
s = open(p, encoding='utf-8').read()
anchor = '<h3>هل تكفي ليلة واحدة للصحراء البيضاء؟</h3>'
print('ar anchor count:', s.count(anchor))
if s.count(anchor) == 1:
    s = s.replace(anchor, html_block(AR_Q) + anchor)
    open(p, 'w', encoding='utf-8').write(s)
print('ar faq json:', add_faq_json(p, AR_Q))

# 4. booking-policy rewrite
p = 'booking-policy/index.html'
s = open(p, encoding='utf-8').read()
start = s.index('<section><div class="wrap">')
end = s.index('</div></section>')
new = '''<section><div class="wrap">

<h2>How to book</h2>
<div class="card"><b class="t">Message us on WhatsApp</b>
Send us your date and group size at <a href="https://wa.me/201278220004" rel="noopener" style="color:var(--accent-dark);font-weight:700">+20 127 822 0004</a>. We reply with the exact price and everything you need. You talk directly with the team that runs the trip, no middlemen, no account, no forms.</div>

<h2>Booking confirmation</h2>
<div class="card"><b class="t">We confirm your date and price on WhatsApp.</b>Everything is agreed in writing on WhatsApp before the trip, so you know the date, the pickup and the price before you travel.</div>

<h2>Price</h2>
<div class="price"><b>Price:</b> The 2-day, 1-night trip is $165 per person and the 3-day, 2-night Gara Cave trip is $265 per person. You pay after the trip. There are no fixed departure dates: you choose the date.</div>
<p>No deposit is required and nothing is paid in advance. There is no card and no payment link.</p>

<h2>Cancellation and refunds</h2>
<div class="card"><b class="t">If you cancel</b>
Nothing is paid in advance, so there is nothing to refund and nothing is owed. Tell us on WhatsApp as early as you can so we can release the date.</div>
<div class="card"><b class="t">If we cancel the trip</b>
You pay nothing for the trip.</div>

<h2>Private trip or shared departure</h2>
<div class="card">You can take any of our trips as a private trip for your own group, on the dates you choose, or join a shared departure with other travelers. Tell us which you prefer on WhatsApp and we confirm what is available for your dates.</div>

<h2>What you arrange yourself</h2>
<p><b>You arrange yourself:</b> your hotel in Cairo before or after the trip, personal extras, tips for the team, and travel insurance.</p>

<h2>Questions?</h2>
<p>Ask us anything on WhatsApp at <a href="https://wa.me/201278220004" rel="noopener" style="color:var(--accent-dark);font-weight:700">+20 127 822 0004</a>. We reply on WhatsApp.</p>
<p style="margin-top:22px"><a class="btn" href="https://wa.me/201278220004?text=Hi%20Explore%20White%20Desert%21%20I%27d%20like%20to%20book%20the%202-day%20White%20Desert%20safari%20from%20Cairo.%0ADate%3A%0ANumber%20of%20people%3A" rel="noopener">Book on WhatsApp</a></p>
'''
s = s[:start] + new + s[end:]
s = s.replace('<title>Booking &amp; Payment Policy | Explore White Desert</title>',
              '<title>Booking, Payment &amp; Cancellation Policy | Explore White Desert</title>')
s = s.replace('content="We confirm your date and price on WhatsApp."',
              'content="How booking works: nothing paid in advance, no deposit, cancel without a fee, private trip or shared departure."')
s = s.replace('<meta property="og:title" content="Booking &amp; Payment Policy">',
              '<meta property="og:title" content="Booking, Payment &amp; Cancellation Policy">')
s = s.replace('"name": "Booking & Payment Policy"', '"name": "Booking, Payment & Cancellation Policy"')
open(p, 'w', encoding='utf-8').write(s)
print('booking-policy rewritten')
