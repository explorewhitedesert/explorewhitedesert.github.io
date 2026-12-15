#!/usr/bin/env python3
"""Submit changed page URLs to IndexNow.

By default this sends only the URLs whose page content changed since the last
submission, recorded in scripts/indexnow-state.json. A quiet day submits
nothing. That is deliberate: the sitemap is already submitted and accepted by
the engines, and repeating the whole list is hammering, not indexing.

Asset version bumps (?v=20261215ef) are stripped before hashing, so a deploy
that only re-stamps the CSS/JS query strings submits nothing. New pages are
always submitted, and a single run is capped at MAX_PER_RUN URLs so that a
site-wide edit cannot turn into a full-site push.

    python3 scripts/indexnow.py            # only URLs whose content changed
    python3 scripts/indexnow.py --dry-run  # list them, send nothing
    python3 scripts/indexnow.py --all      # every sitemap URL, on purpose

Commit scripts/indexnow-state.json after a run so the next run knows what was
already sent. Each run also writes scripts/indexnow-last-run.json with the
counts and the URLs it submitted.
"""
import datetime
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
LAST_RUN = os.path.join(os.path.dirname(__file__), "indexnow-last-run.json")
BATCH = 500  # IndexNow accepts up to 10,000; keep each request modest
MAX_PER_RUN = 300  # never push the whole site in one deploy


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
            raw = fh.read()
    except OSError:
        return None
    # A version bump rewrites every page without changing what it says. Hashing
    # that would make each deploy look like a full-site change.
    raw = re.sub(rb"\?v=[0-9A-Za-z._-]+", b"", raw)
    return hashlib.sha256(raw).hexdigest()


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


def write_last_run(submitted, changed, skipped):
    record = {
        "at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "changed": changed,
        "submitted": len(submitted),
        "skipped_over_cap": skipped,
        "urls": submitted,
    }
    with open(LAST_RUN, "w", encoding="utf-8") as fh:
        json.dump(record, fh, indent=0, sort_keys=True)
        fh.write("\n")


def main(argv):
    send_all = "--all" in argv
    dry = "--dry-run" in argv
    state = load_state()
    new, changed, seen = [], [], {}
    for url in sitemap_urls():
        h = digest(page_path(url))
        if h is None:
            continue
        seen[url] = h
        if send_all or state.get(url) != h:
            (new if url not in state else changed).append(url)
    queue = new + changed
    if not queue:
        print("IndexNow: nothing changed since the last submission, sent nothing")
        return 0
    skipped = max(0, len(queue) - MAX_PER_RUN)
    queue = queue[:MAX_PER_RUN]
    print(f"IndexNow: {len(new)} new, {len(changed)} changed, "
          f"sending {len(queue)} of {len(seen)} URLs"
          + (f", {skipped} held back for the next run" if skipped else ""))
    for url in queue[:20]:
        print("  ", url)
    if dry:
        return 0
    sent = send(queue)
    if sent:
        state.update({u: seen[u] for u in queue})
        save_state(state)
        write_last_run(queue, len(new) + len(changed), skipped)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
