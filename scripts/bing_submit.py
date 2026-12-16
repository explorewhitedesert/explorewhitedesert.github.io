#!/usr/bin/env python3
"""Submit changed page URLs to Bing Webmaster, one URL per call.

Bing's documented endpoint in the old queue note (api.s3) is dead: it answers
301 and then 404. The JSON endpoint under api.svc still works and returns
{"d":null} with HTTP 200 on success.

    python3 scripts/bing_submit.py --urls-file /tmp/urls.txt --limit 100

Only URLs not already recorded in scripts/bing-state.json are sent, so a run
never spends the daily quota on something it has sent before. Bing allows 100
submissions per site per day; the limit defaults to that.
"""
import datetime
import json
import os
import sys
import urllib.error
import urllib.request

HOST = "explorewhitedesert.com"
SITE = f"https://{HOST}"
ENDPOINT = "https://ssl.bing.com/webmaster/api.svc/json/SubmitUrl"
KEY_FILE = "/tmp/bing.key"
STATE = os.path.join(os.path.dirname(__file__), "bing-state.json")


def load_state():
    if os.path.exists(STATE):
        with open(STATE, encoding="utf-8") as fh:
            return json.load(fh)
    return {"submitted": {}}


def main(argv):
    urls_file = None
    limit = 100
    for i, a in enumerate(argv):
        if a == "--urls-file":
            urls_file = argv[i + 1]
        elif a == "--limit":
            limit = int(argv[i + 1])
    if not urls_file:
        print("need --urls-file", file=sys.stderr)
        return 2
    if not os.path.exists(KEY_FILE):
        print("no Bing key at %s: regenerate it in Bing Webmaster Tools" % KEY_FILE, file=sys.stderr)
        return 2
    key = open(KEY_FILE, encoding="utf-8").read().strip()
    state = load_state()
    urls = [u.strip() for u in open(urls_file, encoding="utf-8") if u.strip()]
    todo = [u for u in urls if u not in state["submitted"]][:limit]
    print("queued %d, already submitted %d, sending %d" % (len(urls), len(urls) - len([u for u in urls if u not in state['submitted']]), len(todo)))
    ok = fail = 0
    for u in todo:
        body = json.dumps({"siteUrl": SITE, "url": u}).encode()
        req = urllib.request.Request(
            ENDPOINT + "?apikey=" + key, data=body,
            headers={"Content-Type": "application/json"}, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                code = resp.status
                resp.read()
        except urllib.error.HTTPError as e:
            code = e.code
        except Exception as e:  # network
            print("ERR %s %s" % (u, e))
            fail += 1
            continue
        if code == 200:
            ok += 1
            state["submitted"][u] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
        else:
            fail += 1
            print("HTTP %s %s" % (code, u))
    with open(STATE, "w", encoding="utf-8") as fh:
        json.dump(state, fh, ensure_ascii=False, indent=0, sort_keys=True)
    print("submitted %d, failed %d, state now holds %d urls" % (ok, fail, len(state["submitted"])))
    return 0 if fail == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
