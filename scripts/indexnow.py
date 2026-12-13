#!/usr/bin/env python3
"""Submit every page URL in the sitemaps to IndexNow.

Runs after each push to main (see .github/workflows/indexnow.yml) and can be
run by hand: python3 scripts/indexnow.py
"""
import glob
import json
import re
import sys
import urllib.request

HOST = "explorewhitedesert.com"
KEY = "950abb00c91d6c77d95621a339930f1b"
KEY_LOCATION = f"https://{HOST}/{KEY}.txt"
ENDPOINT = "https://api.indexnow.org/indexnow"


def sitemap_urls():
    urls = set()
    for path in glob.glob("sitemaps/sitemap-*.xml"):
        with open(path, encoding="utf-8") as fh:
            for loc in re.findall(r"<loc>(.*?)</loc>", fh.read()):
                if not loc.endswith(".xml"):
                    urls.add(loc)
    return sorted(urls)


def main():
    urls = sitemap_urls()
    if not urls:
        print("no sitemap URLs found", file=sys.stderr)
        return 1
    body = json.dumps({
        "host": HOST,
        "key": KEY,
        "keyLocation": KEY_LOCATION,
        "urlList": urls,
    }).encode("utf-8")
    req = urllib.request.Request(
        ENDPOINT,
        data=body,
        headers={"Content-Type": "application/json; charset=utf-8"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        print(f"IndexNow: HTTP {resp.status} for {len(urls)} URLs")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
