#!/usr/bin/env python3
"""Remove the per-page inline bottom-bar rules from any page that already links css/system.css.

The bar is defined once, in css/system.css (stacked, full width, promise line, green button
full width). Pages built before that carry the same rules inline in their own <style> block;
while both exist they fight over specificity. This script deletes the inline copy on the
pages the design-system rollout has reached, and leaves every other page alone.

Usage:
  python3 scripts/strip-inline-bar.py            # report only
  python3 scripts/strip-inline-bar.py --apply    # rewrite the pages

Safe to run repeatedly: a page with nothing to strip is skipped.
"""
import glob
import re
import sys

BAR = (
    'body .sticky{display:block!important;visibility:visible!important;position:fixed!important;left:0!important;'
    'right:0!important;bottom:0!important;width:100%!important;transform:none!important;background:#140e08!important;'
    'padding:10px 14px calc(10px + env(safe-area-inset-bottom))!important;box-shadow:0 -8px 24px rgba(0,0,0,.35)!important;'
    'z-index:9980!important;pointer-events:auto!important}'
    'body .sticky .promise,body .sticky .promise-line{display:block!important;font-size:12.5px!important;color:#e8ded0!important;'
    'text-align:center!important;margin:0 0 8px!important;line-height:1.35}'
    'body .sticky .btn{display:flex!important;align-items:center!important;justify-content:center!important;gap:8px!important;'
    'width:100%!important;max-width:none!important;height:auto!important;min-height:52px!important;padding:14px 18px!important;'
    'border-radius:14px!important;font-size:1rem!important;line-height:1!important;box-shadow:none!important}'
    'body .sticky .btn svg{width:20px!important;height:20px!important}'
    'body .sticky .sticky-in{display:flex!important;flex-direction:column!important;align-items:stretch!important;gap:8px!important}'
    'body .sticky .sticky-in small{text-align:center!important;color:#e8ded0!important;font-size:12.5px!important;line-height:1.35}'
    'body .sticky .sticky-in .btn{width:100%!important}'
    'body:has(.sticky){padding-bottom:calc(126px + env(safe-area-inset-bottom))!important}'
    'html.wd-cookie-open body .sticky{bottom:0!important}'
    '.ewd-wa-fab{display:none!important}'
)


def main():
    apply = '--apply' in sys.argv
    rolled, stripped, waiting = [], [], 0
    for path in sorted(glob.glob('**/index.html', recursive=True)):
        src = open(path, encoding='utf-8', errors='ignore').read()
        # Only strip when the page's own markup actually uses the class system.css styles
        # (.sticky-bar). Linking system.css is not enough: while the markup still says
        # class="sticky", the inline rules are the only thing rendering the bar.
        body = src.split('</head>')[-1]
        has_system = 'css/system.css' in src and re.search(r'class="[^"]*\bsticky-bar\b', body) is not None
        if has_system:
            rolled.append(path)
            if BAR in src:
                if apply:
                    open(path, 'w', encoding='utf-8').write(src.replace(BAR, ''))
                stripped.append(path)
        elif BAR in src:
            waiting += 1
    print('pages on system.css: %d' % len(rolled))
    print('inline bar rules found on those pages: %d' % len(stripped))
    print('%s: %d' % ('stripped' if apply else 'would strip', len(stripped)))
    for p in stripped[:20]:
        print('  ', p)
    print('pages still waiting for the rollout (inline rules kept): %d' % waiting)


if __name__ == '__main__':
    main()
