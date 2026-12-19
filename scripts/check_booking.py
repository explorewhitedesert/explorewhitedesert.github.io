#!/usr/bin/env python3
"""One sandbox hold against the booking worker, after every deploy.

The site's booking box posts to a Cloudflare Worker. On 19 December a one-line bug
there turned every hold into "we could not hold the date" and no deploy check
noticed, because the check only looked at pages. This closes that gap.

The worker answers a sandbox request with a fake reference prefixed TEST- and logs
the row as action "test". It never enters the bookings table, so this can never
create a booking, never block a date and never disturb a real guest: it sends its
own request and reads only its own answer.

Exit 0 only when the worker answers 200 with a sandbox status and a TEST- reference.
"""
import datetime
import json
import sys
import urllib.request

API = "https://ewd-visits.touroperator256.workers.dev/book"


def main():
    date = (datetime.date.today() + datetime.timedelta(days=400)).isoformat()
    body = {
        "sandbox": True,
        "date": date,
        "name": "Deploy check",
        "phone": "+201000000000",
        "group": 1,
        "locale": "en",
        "page": "/deploy-check/",
        "device": "check",
    }
    req = urllib.request.Request(
        API,
        data=json.dumps(body).encode(),
        method="POST",
        headers={"Content-Type": "application/json", "User-Agent": "explorewhitedesert deploy check"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            status = r.status
            answer = json.loads(r.read().decode())
    except Exception as e:
        print(f"BOOKING CHECK FAILED: {type(e).__name__} {getattr(e, 'code', '')}".rstrip())
        return 1

    ref = str(answer.get("ref") or "")
    ok = status == 200 and answer.get("status") == "sandbox" and ref.startswith("TEST-")
    print(("BOOKING OK " if ok else "BOOKING CHECK FAILED ") + json.dumps(answer))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
