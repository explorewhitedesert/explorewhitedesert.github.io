# ewd-visits Worker - source copies

Cloudflare Worker `ewd-visits` (account 543220bbb74b020737438bf1f624f043) that counts real visits for
explorewhitedesert.com: `c.js` is served from the Worker, hits land in D1 (binding `DB`), and the
dashboard lives at `/d/<key>`.

## Files

- `w.js` - the code deployed now: version 115, id `3797d811-be93-48ae-9aff-dc591ae09494`,
  deployed 2026-12-24 00:02 UTC.
- `w.js.rollback-v114` - the code before that change, byte for byte: version 114,
  id `a222d9b6-6fad-4220-b729-4f41bda144d5`. Copy it over `w.js` and upload to go back exactly.

## What version 115 changed

Every hit now stores its source instead of only a raw referrer:

- a link tagged with `utm_source` / `utm_medium` / `utm_campaign` is stored as `utm:source/medium/campaign`;
- a visit with a referring host is stored as that host, as before;
- a visit with neither is stored as `direct`.

Country is unchanged: it comes from `request.cf` on the same request. The dashboard's
"مصادر الزيارات" list and the instant visit alert line show the new labels, and the rule that treats
"arrived from a referrer" as a real visit ignores the literal `direct`, so direct visits are judged
exactly as before. No database migration: the raw query string was already stored in `hits.q`.

## How to deploy

Uploading is the only step - Cloudflare deploys on upload ("Automatic deployment on upload") and the
new version can take a few seconds to start answering. The D1 binding must travel in the metadata on
every upload; without it the deploy drops `env.DB`:

    PUT /api/v4/accounts/<account>/workers/scripts/ewd-visits   (multipart)
      metadata = {"main_module":"w.js","bindings":[{"type":"d1","name":"DB","id":"0ea88f85-f7ec-44f6-ad3a-d17841a6a730"}]}
      w.js     = the script, content-type application/javascript+module
