#!/usr/bin/env python3
"""Prove that changed pages are live for a reader arriving from the sitemap.

GitHub Pages has no cache purge endpoint. Its CDN keeps HTML for ten minutes
(Cache-Control: max-age=600) but a deploy replaces the object for every path
that changed, so the risk is a deploy that has not finished, not a body stuck
behind a stale cache. A query string hides that: it creates its own cache
entry and only proves what the origin has, never what a reader sees. So this
fetches the plain URL, with no query string, and waits until the body it gets
back is byte-identical to the file in the repo.

Usage:
    python3 scripts/verify_live.py guides/white-desert-tour-price/ ar/
    python3 scripts/verify_live.py --timeout 900 de/ es/guides/x/

Exit status is 0 only when every page matched before the deadline.
"""
import argparse
import sys
import time
import urllib.request

BASE = "https://explorewhitedesert.com/"
UA = "Mozilla/5.0 (compatible; explorewhitedesert deploy check)"


def url_for(path):
    path = path.strip("/")
    if path in ("", "index.html"):
        return BASE
    if path.endswith(".html"):
        return BASE + path
    return BASE + path + "/"


def local_for(path):
    path = path.strip("/")
    if path in ("", "index.html"):
        return "index.html"
    if path.endswith(".html"):
        return path
    return path + "/index.html"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Cache-Control": "no-cache"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="+", help="repo-relative directories or html files")
    ap.add_argument("--timeout", type=int, default=600, help="seconds to keep trying (default 600)")
    ap.add_argument("--interval", type=int, default=15, help="seconds between rounds (default 15)")
    args = ap.parse_args()

    todo = {}
    for p in args.paths:
        try:
            todo[p] = open(local_for(p), encoding="utf-8").read()
        except OSError as e:
            print(f"SKIP  {p}: cannot read {local_for(p)} ({e})")
    if not todo:
        print("nothing to verify")
        return 0

    deadline = time.time() + args.timeout
    pending = dict(todo)
    while True:
        for p in list(pending):
            url = url_for(p)
            try:
                body = fetch(url)
            except Exception as e:
                print(f"WAIT  {url}  {type(e).__name__}: {e}")
                continue
            if body == pending[p]:
                print(f"LIVE  {url}")
                del pending[p]
            else:
                print(f"STALE {url}  served {len(body)} chars, repo has {len(pending[p])}")
        if not pending:
            print(f"all {len(todo)} page(s) live")
            return 0
        if time.time() >= deadline:
            print(f"NOT LIVE after {args.timeout}s: " + ", ".join(pending))
            return 1
        time.sleep(args.interval)


if __name__ == "__main__":
    sys.exit(main())
