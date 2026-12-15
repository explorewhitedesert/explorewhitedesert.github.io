#!/usr/bin/env python3
"""Submit changed page URLs to IndexNow.

By default this sends only the URLs whose page content changed since the last
submission, recorded in scripts/indexnow-state.json. A quiet day submits
nothing. That is deliberate: the sitemap is already submitted and accepted by
the engines, and repeating the whole list is hammering, not indexing.

    python3 scripts/indexnow.py            # only URLs whose content changed
    python3 scripts/indexnow.py --dry-run  # list them, send nothing
    python3 scripts/indexnow.py --all      # every sitemap URL, on purpose

Commit scripts/indexnow-state.json after a run so the next run knows what was
already sent.
"""
import glob
import hashlib
import json
import os
import re
import sys
import urllib.request

HOST = "explorewhitedesert.com"
KEY = "950abb00c91d6c77d95621a339930f1b"
KEY_LOCATION = f"https://{HOST}/{KEY}.txt"
ENDPOINT = "https://api.indexnow.org/indexnow"
STATE = os.path.join(os.path.dirname(__file__), "indexnow-state.json")
BATCH = 500  # IndexNow accepts up to 10,000; keep each request modest


def sitemap_urls():
    urls = set()
    for path in glob.glob("sitemaps/sitemap-*.xml"):
        with open(path, encoding="utf-8") as fh:
            for loc in re.findall(r"<loc>(.*?)</loc>", fh.read()):
                if not loc.endswith(".xml"):
                    urls.add(loc)
    return sorted(urls)


def page_path(url):
    path = re.sub(r"^https?://[^/]+", "", url).strip("/")
    return "index.html" if not path else path + "/index.html"


def digest(path):
    try:
        with open(path, "rb") as fh:
            return hashlib.sha256(fh.read()).hexdigest()
    except OSError:
        return None


def load_state():
    try:
        with open(STATE, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {}


def save_state(state):
    with open(STATE, "w", encoding="utf-8") as fh:
        json.dump(state, fh, indent=0, sort_keys=True)
        fh.write("\n")


def send(urls):
    sent = 0
    for start in range(0, len(urls), BATCH):
        chunk = urls[start:start + BATCH]
        body = json.dumps({
            "host": HOST,
            "key": KEY,
            "keyLocation": KEY_LOCATION,
            "urlList": chunk,
        }).encode("utf-8")
        req = urllib.request.Request(
            ENDPOINT,
            data=body,
            headers={"Content-Type": "application/json; charset=utf-8"},
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            print(f"IndexNow: HTTP {resp.status} for {len(chunk)} URLs")
            sent += len(chunk)
    return sent


def main(argv):
    send_all = "--all" in argv
    dry = "--dry-run" in argv
    state = load_state()
    changed, seen = [], {}
    for url in sitemap_urls():
        h = digest(page_path(url))
        if h is None:
            continue
        seen[url] = h
        if send_all or state.get(url) != h:
            changed.append(url)
    if not changed:
        print("IndexNow: nothing changed since the last submission, sent nothing")
        return 0
    print(f"IndexNow: {len(changed)} of {len(seen)} URLs changed")
    for url in changed[:20]:
        print("  ", url)
    if dry:
        return 0
    sent = send(changed)
    if sent:
        state.update({u: seen[u] for u in changed})
        save_state(state)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
