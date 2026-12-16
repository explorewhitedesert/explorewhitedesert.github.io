#!/usr/bin/env python3
"""Extract every translatable string from an English programme page into stable keys.

Usage: python3 scripts/extract_keys.py <page>/index.html <out.json> <page-slug>

Key shape: <section>.<block>[<n>]  e.g. hero.h1[0], day1.li[3], faq.p[5]
<section> is the nearest enclosing element id, else its class name, else "page".
Attributes (alt, aria-label) are keyed as <section>.<tag>[<n>].alt.
"""
import sys, re, json, html

TEXT_TAGS = ('h1','h2','h3','h4','h5','p','li','span','a','button','summary','td','th','figcaption','strong','em','div','b','small')
SECTION_RE = re.compile(r'<(section|div|header|footer|nav|article|aside)\b([^>]*)>')
ID_RE = re.compile(r'\bid="([^"]+)"')
CLS_RE = re.compile(r'\bclass="([^"]+)"')

def clean(s):
    s = re.sub(r'<[^>]+>', '', s)
    s = html.unescape(s)
    return re.sub(r'\s+', ' ', s).strip()

def main(path, out, slug):
    src = open(path, encoding='utf-8').read()
    # sections: record (start_offset, name)
    marks = []
    for m in SECTION_RE.finditer(src):
        attrs = m.group(2)
        i = ID_RE.search(attrs)
        name = i.group(1) if i else None
        if not name:
            c = CLS_RE.search(attrs)
            if c:
                name = c.group(1).split()[0]
        if name:
            marks.append((m.end(), name))
    def section_at(pos):
        name = 'page'
        for off, n in marks:
            if off <= pos:
                name = n
            else:
                break
        return name

    entries = []
    counters = {}

    def add(sec, tag, text, attr=None, span=None):
        key = '%s.%s' % (sec, tag)
        n = counters.get(key, 0)
        counters[key] = n + 1
        full = '%s[%d]' % (key, n) + ('.' + attr if attr else '')
        entries.append({'key': full, 'tag': tag, 'section': sec,
                        'kind': attr or 'text', 'en': text,
                        'span': list(span) if span else None})

    # title + meta
    m = re.search(r'<title>(.*?)</title>', src, re.S)
    if m: add('head', 'title', clean(m.group(1)), None, m.span(1))
    for name in ('description', 'og:title', 'og:description', 'twitter:title', 'twitter:description', 'og:image:alt'):
        m = re.search(r'<meta\s+(?:name|property)="%s"\s+content="([^"]*)"' % re.escape(name), src, re.I)
        if not m:
            m = re.search(r'<meta\s+content="([^"]*)"\s+(?:name|property)="%s"' % re.escape(name), src, re.I)
        if m: add('head', 'meta-' + name.replace(':','-'), clean(m.group(1)), None, m.span(1))

    # alt and aria-label attributes
    for m in re.finditer(r'<img\b[^>]*\balt="([^"]*)"[^>]*>', src):
        t = clean(m.group(1))
        if t: add(section_at(m.start()), 'img', t, 'alt', m.span(1))
    for m in re.finditer(r'<(\w+)\b[^>]*\baria-label="([^"]*)"[^>]*>', src):
        t = clean(m.group(2))
        if t: add(section_at(m.start()), m.group(1), t, 'aria-label', m.span(2))

    # text-bearing elements with no nested tags
    for m in re.finditer(r'<(%s)\b([^>]*)>([^<]+)</\1>' % '|'.join(TEXT_TAGS), src):
        tag, text = m.group(1), clean(m.group(3))
        if not text or len(text) < 2: continue
        if re.fullmatch(r'[\s\d\.,/·|&–—-]+', text): continue
        add(section_at(m.start()), tag, text, None, m.span(3))

    # Mixed content: an element whose text is interrupted by inline markup (a link, a bold
    # phrase, a span) was skipped by the pass above, so whole sentences had no key in any
    # language and no key file could ever translate them. Key those blocks too, with the inline
    # markup kept as {tag}...{/tag} placeholders so a translation can place its own link or bold.
    INLINE = ('a', 'b', 'strong', 'em', 'i', 'span', 'small', 'br')
    INLINE_RE = re.compile(r'<(a|b|strong|em|i|span|small)\b[^>]*>(.*?)</\1>|<br\s*/?>', re.S)
    def placeholder(inner):
        out = inner
        def rep(m):
            if m.group(1) is None:
                return '{br}'
            tag = m.group(1)
            if tag == 'span':
                return '{span}' + placeholder(m.group(2)) + '{/span}'
            return '{%s}%s{/%s}' % (tag, placeholder(m.group(2)), tag)
        out = INLINE_RE.sub(rep, out)
        out = re.sub(r'<[^>]+>', '', out)
        return re.sub(r'\s+', ' ', html.unescape(out)).strip()

    for m in re.finditer(r'<(%s)\b([^>]*)>(.*?)</\1>' % '|'.join(TEXT_TAGS), src, re.S):
        tag, inner = m.group(1), m.group(3)
        if '<' not in inner:
            continue                      # plain text: already keyed above
        if re.search(r'<(section|div|ul|ol|table|details|aside|header|footer|nav|p|li|h[1-6])\b', inner):
            continue                      # block content: not a single translatable sentence
        if not re.search(r'<(%s)\b' % '|'.join(INLINE), inner):
            continue
        text = placeholder(inner)
        plain = clean(inner)
        if not plain or len(plain) < 8:
            continue
        if re.fullmatch(r'[\s\d\.,/·|&–—-]+', plain):
            continue
        add(section_at(m.start()), tag, text, 'mixed', m.span(3))

    # call-to-action labels sit right after an inline icon, so they have a child element and
    # the plain text pass above skips them; an icon followed by text then </a> is a CTA label
    for m in re.finditer(r'</svg>([^<>]{2,})</a>', src):
        text = clean(m.group(1))
        if text:
            add(section_at(m.start()), 'cta', text, 'label', m.span(1))

    # Text runs that no element owns: a sentence split by an inline element ("We are listed on
    # TripAdvisor as <a>Explore White Desert</a> in Bahariya Oasis") leaves the runs on either side
    # of the link with no key at all, because the container holds block content and the mixed pass
    # skips it. Key each such run on its own so it can be translated; the run is a pure text node,
    # so splicing a translation into it cannot break the markup.
    covered = [(e['span'][0], e['span'][1]) for e in entries if e.get('span')]
    covered.sort()
    def is_covered(a, b):
        for x, y in covered:
            if x <= a and b <= y:
                return True
            if x > b:
                break
        return False
    code_spans0 = [m.span() for m in re.finditer(r'<script\b[^>]*>[\s\S]*?</script>|<style\b[^>]*>[\s\S]*?</style>', src)]
    for m in re.finditer(r'>([^<>]{8,})<', src):
        a, b = m.span(1)
        if any(x <= a < y for x, y in code_spans0):
            continue
        text = html.unescape(m.group(1)).strip()
        if not text or not re.search(r'[a-zA-Z]{3}', text):
            continue
        if re.fullmatch(r"[\s\d\.,/·|&–—$%()'-]+", text):
            continue
        if is_covered(a, b):
            continue
        add(section_at(a), 'run', re.sub(r'\s+', ' ', text), 'run', m.span(1))
        covered.append((a, b))
        covered.sort()

    # a span inside <script> or <style> is code, not copy; splicing a translation into it
    # corrupts the page, so those regions are excluded from the key set entirely
    code_spans = [m.span() for m in re.finditer(r'<script\b[^>]*>[\s\S]*?</script>|<style\b[^>]*>[\s\S]*?</style>', src)]
    def in_code(span):
        return any(a <= span[0] < b for a, b in code_spans)
    entries = [e for e in entries if not (e.get('span') and in_code(e['span']))]

    seen, uniq = set(), []
    for e in entries:
        if e['key'] in seen: continue
        seen.add(e['key']); uniq.append(e)
    json.dump({'page': slug, 'reference': 'en', 'source': path, 'count': len(uniq), 'keys': uniq},
              open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(out, len(uniq), 'keys')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3])
