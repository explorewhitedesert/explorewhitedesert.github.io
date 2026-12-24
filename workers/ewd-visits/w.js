/* EWD real-visit counter: Cloudflare Worker + D1. Pages load /c.js; nothing else on the site. */
const K = '8a7f65c41b8aa7c9ccbe921f';
/* Kareem, 2026-12-17 02:17: "خلي كل التواريخ متاحه طول الوقت" - every date is available all the time.
   No date is ever blocked, /booked never lists one, and /book never refuses a date. Set this to false
   to bring back the operator-closed dates. */
const ALL_DATES_OPEN = true;
/* bump CACHE_V to purge every cached answer on the next request (main, 2026-12-17 00:16) */
const CACHE_V = 'v4';
const CORS = { 'access-control-allow-origin': '*', 'access-control-allow-headers': 'content-type', 'access-control-allow-methods': 'POST,OPTIONS' };
/* The counter client, served from this script itself (main, 2026-12-17 00:15): /c.js must answer
   even when the database refuses reads, so it never touches D1 on the way out. */
const CLIENT_JS = "/* EWD real-visit counter client. Loaded by every page. Bot-filtered, no cookies, page + dwell + WhatsApp tap only. */\n(function () {\n  try {\n    var q = location.search;\n    if (/[?&]ewdme=1/.test(q)) { localStorage.setItem('ewd_me', '1'); }\n    if (localStorage.getItem('ewd_me') === '1') return;\n    if (/[?&](skipgc|nocount)=1/.test(q)) return;\n    var noga = /[?&]noga=1/.test(q);\n    try { if (localStorage.getItem('wd_noga') === '1') noga = true; if (noga) localStorage.setItem('wd_noga', '1'); } catch (e) { }\n    if (noga) return;\n    if (navigator.webdriver) return;\n    var ua = navigator.userAgent || '';\n    if (/bot|crawl|spider|slurp|headless|lighthouse|pagespeed|semrush|ahrefs|bytespider|petalbot|yandex|baidu|facebookexternalhit|discord|slackbot|twitterbot|applebot|gtmetrix/i.test(ua)) return;\n    var EP = 'https://ewd-visits.touroperator256.workers.dev/hit';\n    var dev = /Mobi|Android/i.test(ua) ? 'mobile' : 'desktop';\n    var ref = document.referrer ? ((document.referrer.split('/')[2]) || '') : '';\n    var id = Date.now().toString(36) + Math.random().toString(36).slice(2, 8);\n    var did = '';\n    try { did = localStorage.getItem('ewd_did') || ''; if (!did) { did = 'd' + Date.now().toString(36) + Math.random().toString(36).slice(2, 10); localStorage.setItem('ewd_did', did); } } catch (e) { }\n    var sc = 0, t0 = Date.now(), done = false;\n    function placeOf(a) {\n      try {\n        var e = a;\n        while (e && e.getAttribute) { var v = e.getAttribute('data-placement'); if (v) return v; e = e.parentElement; }\n        if (a.closest && a.closest('.sticky')) return 'sticky-bar';\n        if (a.closest && a.closest('footer')) return 'footer';\n        if (a.closest && (a.closest('header') || a.closest('.nav-cta'))) return 'header';\n      } catch (e) { }\n      return 'wa';\n    }\n    function send(o) {\n      try {\n        o.m = o.m || dev; o.l = navigator.language;\n        var d = JSON.stringify(o);\n        if (navigator.sendBeacon) { navigator.sendBeacon(EP, new Blob([d], { type: 'text/plain;charset=UTF-8' })); }\n        else { fetch(EP, { method: 'POST', body: d, keepalive: true, mode: 'no-cors', headers: { 'content-type': 'text/plain' } }); }\n      } catch (e) { }\n    }\n    send({ k: 'pv', id: id, did: did, p: location.pathname, r: ref, q: location.search.slice(0, 140) });\n    function engaged() { sc = 1; }\n    addEventListener('scroll', engaged, { passive: true });\n    addEventListener('touchstart', engaged, { passive: true });\n    addEventListener('wheel', engaged, { passive: true });\n    /* window capture, so this fires before the page's own tap beacon: the row that lands carries\n       the placement, the device and the device id, and the page's thinner duplicate is dropped. */\n    addEventListener('click', function (ev) {\n      engaged();\n      var a = ev.target && ev.target.closest ? ev.target.closest('a[href*=\"wa.me/\"]') : null;\n      if (a) send({ k: 'tap', did: did, p: location.pathname, t: placeOf(a) });\n    }, true);\n    /* the date-and-price box is a <form> with a submit <button>, not a wa.me link, so no link\n       listener can see it. It is the strongest tap on the page, so count it as one. */\n    addEventListener('submit', function (ev) {\n      engaged();\n      var f = ev.target;\n      if (f && (f.id === 'waBook' || (f.classList && f.classList.contains('bookform')))) {\n        send({ k: 'tap', did: did, p: location.pathname, t: 'box' });\n      }\n    }, true);\n    var hb = setTimeout(function () {\n      if (!done) send({ k: 'hb', id: id, s: Math.round((Date.now() - t0) / 1000), sc: sc });\n    }, 15000);\n    function bye() {\n      if (done) return; done = true;\n      try { clearTimeout(hb); } catch (e) { }\n      send({ k: 'dwell', id: id, s: Math.round((Date.now() - t0) / 1000), sc: sc });\n    }\n    addEventListener('pagehide', bye);\n    addEventListener('visibilitychange', function () { if (document.visibilityState === 'hidden') bye(); });\n  } catch (e) { }\n})();\n";
const BOT = /bot|crawl|spider|slurp|headless|lighthouse|pagespeed|pingdom|uptime|curl|wget|python-|go-http|axios|node-fetch|phantom|semrush|ahrefs|dotbot|petalbot|bytespider|yandex|baidu|sogou|facebookexternalhit|discord|slackbot|twitterbot|applebot|google-inspectiontool|gtmetrix/i;
const j = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json', 'cache-control': 'no-store', ...CORS } });

async function hex(s) {
  const d = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s));
  return [...new Uint8Array(d)].map(b => b.toString(16).padStart(2, '0')).join('').slice(0, 24);
}

async function hit(req, env, ctx) {
  let b = {};
  try { b = JSON.parse(await req.text()); } catch (e) { return j({ ok: false }, 400); }
  const ua = req.headers.get('user-agent') || '';
  const cf = req.cf || {};
  /* 2026-12-17 13:45 (main, after my own probes reached his chat): a probe I generate carries a
     marker I control - the ewdprobe parameter or a /zzz- path - and is dropped here, before the
     announcement and before the write, whatever the bot and hosting filters think of its source. */
  if (/[?&]ewdprobe=1/.test(String(b.q || '')) || String(b.p || '').startsWith('/zzz-')) return j({ ok: true, skip: 'probe' });
  const kind = b.k === 'tap' ? 'tap' : ((b.k === 'dwell' || b.k === 'hb') ? 'dwell' : 'pv');
  if (kind === 'dwell') {
    const id = String(b.id || '').slice(0, 40);
    if (!id) return j({ ok: true, skip: 'noid' });
    const s = Math.max(0, Math.min(86400, parseInt(b.s, 10) || 0));
    if (b.k === 'hb') {
      // the 15-second heartbeat is a provisional reading: it never marks the row settled
      await env.DB.prepare('UPDATE hits SET sec = ?, scrolled = ? WHERE vid = ? AND kind = ? AND sec IS NULL').bind(s, b.sc ? 1 : 0, id, 'pv').run();
    } else {
      // the pagehide/visibility beacon is the final reading: this is what the alert totals use
      await env.DB.prepare('UPDATE hits SET sec = ?, scrolled = ?, settled = 1 WHERE vid = ? AND kind = ?').bind(s, b.sc ? 1 : 0, id, 'pv').run();
    }
    return j({ ok: true });
  }
  if (BOT.test(ua) || b.w) return j({ ok: true, skip: 'bot' });
  const HOSTORG = /amazon|google llc|google cloud|microsoft|azure|digitalocean|hetzner|ovh|m247|contabo|linode|vultr|oracle|alibaba|tencent|scaleway|leaseweb|colocrossing|choopa|psychz|hostinger|godaddy|ionos|upcloud|akamai|fastly|cloudflare|datacenter|data center|hosting|server|meta platforms|facebook|ahrefs|semrush|bytedance|openai|apple inc|linkedin|twitter|pinterest|telegram|whatsapp/i;
  if (HOSTORG.test(String(cf.asOrganization || ''))) return j({ ok: true, skip: 'hosting' });
  // main, 2026-12-21 19:54: our own cloud-browser lanes are neither visits nor bots. Dropped here, at
  // the counter, by egress organisation and by headless user agent, so a new lane needs no hand-edit.
  const OWNADDR = /aviationai|cirrascale|instinct|anthropic/i;
  if (OWNADDR.test(String(cf.asOrganization || ''))) return j({ ok: true, skip: 'own' });
  if (/headlesschrome|headless_shell|electron\//i.test(ua)) return j({ ok: true, skip: 'own' });
  if (/[?&]noga=1/.test(String(b.q || ''))) return j({ ok: true, skip: 'noga' });
  const bm = cf.botManagement || {};
  if (bm.verifiedBot || (typeof bm.score === 'number' && bm.score < 30)) return j({ ok: true, skip: 'cfbot' });
  const iph = await hex((req.headers.get('cf-connecting-ip') || '') + '|' + ua);
  const now = Date.now();
  const did = String(b.did || '').slice(0, 32);
  const bl = await blockedSet(env);
  if (bl.has('iph:' + iph) || (did && bl.has('did:' + did))) return j({ ok: true, skip: 'blocked' });
  if (did && bl.has('iph:' + iph)) { try { await env.DB.prepare('INSERT OR IGNORE INTO blocked (key, ts) VALUES (?, ?)').bind('did:' + did, now).run(); } catch (e) { } }
  const window = kind === 'tap' ? 10000 : 120000;
  const dev0 = String(b.m || '').slice(0, 10) || (/Mobi|Android/i.test(ua) ? 'mobile' : 'desktop');
  /* 2026-12-24 (Kareem via main): every hit carries its source - a tagged campaign when the link
     had utm_source / utm_medium / utm_campaign, the referring host when there is one, and 'direct'
     when there is neither. Country still comes from request.cf on this same request. */
  const qs = String(b.q || '');
  const utm = ['source', 'medium', 'campaign'].map(function (n) {
    const m = qs.match(new RegExp('[?&]utm_' + n + '=([^&]{1,80})'));
    if (!m) return '';
    let v = m[1].replace(/\+/g, ' ');
    try { v = decodeURIComponent(v); } catch (e) { }
    return String(v).trim();
  });
  let refv = String(b.r || '').trim().slice(0, 120);
  if (utm[0] || utm[1] || utm[2]) refv = ('utm:' + utm.filter(Boolean).join('/')).slice(0, 120);
  else if (!refv) refv = 'direct';
  const vArgs = [String(b.id || '').slice(0, 40), now, kind, String(b.p || '/').slice(0, 180), String(cf.country || ''), dev0, refv, String(b.l || '').slice(0, 12), iph, kind === 'tap' ? String(b.t || 'wa').slice(0, 16) : null, ua.slice(0, 180), String(b.q || '').slice(0, 140), String(cf.asOrganization || '').slice(0, 80), String(cf.asn || '').slice(0, 12), did];
  /* 2026-12-17 16:12 (main): the write comes first and the sheet is the fallback, not the other way
     round. A refused write must never be swallowed - the hit is appended to the sheet in this same
     request, and the answer says which path recorded it. One sheet row per hit, whatever the store
     does. QA paths are not announced. */
  const announce = async () => {
    if (String(b.p || '').startsWith('/__qa')) return false;
    const vBody = JSON.stringify({ _type: 'visit', ts: now, country: String(cf.country || ''), page: String(b.p || '/').slice(0, 180), ref: refv, device: dev0, kind: kind, did: did, ua: ua.slice(0, 120) });
    try {
      const r = await fetch(VISIT_SCRIPT, { method: 'POST', headers: { 'content-type': 'text/plain;charset=utf-8' }, body: vBody, redirect: 'follow' });
      return !!(r && r.ok);
    } catch (e) { return false; }
  };
  let ins, stored = 1;
  try {
    /* 2026-12-17 14:00 (main): the write path is write-only now. The duplicate check used to be a
       SELECT, and that read is exactly what dies when the daily read budget is gone - it took the
       visit with it. Duplicates are collapsed in the watcher instead (same device, same page, two
       minutes), which is where the announcement is decided anyway. */
    ins = await env.DB.prepare('INSERT INTO hits (vid, ts, kind, path, country, device, ref, lang, iph, sub, ua, q, org, asn, did) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)')
      .bind(...vArgs).run();
  } catch (e) { stored = 0; }
  const changed = stored ? ((ins && ins.meta && typeof ins.meta.changes === 'number') ? ins.meta.changes : 1) : 1;
  if (stored) {
    if (ctx && ctx.waitUntil) ctx.waitUntil(announce().catch(() => false));
  } else {
    /* the store refused the write: this hit is appended to the sheet here and now. A tap's thinner
       duplicate (no device id) is not appended again, because the store is not there to collapse it. */
    const thinTap = (kind === 'tap' && !did);
    const ok = thinTap ? true : await announce();
    return j({ ok: true, recorded: 0, sheet: ok ? 'fallback' : 'failed' });
  }
  // two tap beacons can arrive for one click (the counter's own, and the page's). The first row wins;
  // the second fills in the placement, the device or the device id it did not have.
  if (!changed && kind === 'tap') {
    try {
      await env.DB.prepare('UPDATE hits SET sub = CASE WHEN ? NOT IN (\'\',\'wa\') THEN ? ELSE sub END, did = CASE WHEN COALESCE(did,\'\') = \'\' THEN ? ELSE did END, device = CASE WHEN COALESCE(device,\'\') = \'\' THEN ? ELSE device END WHERE iph = ? AND kind = \'tap\' AND path = ? AND ts > ?')
        .bind(String(b.t || ''), String(b.t || ''), did, dev0, iph, String(b.p || '/').slice(0, 180), now - window).run();
    } catch (e) { }
  }
  // a WhatsApp tap is a buyer at the door (main, 2026-12-13 13:11): alert it at once, not on the next
  // tick. Two beacons can describe one click, so read the stored row a couple of seconds later and build
  // the line from it: the placement and the device that the counter's own beacon adds are then included.
  if (kind === 'tap' && ctx && ctx.waitUntil) {
    const rid = changed ? ((ins.meta && ins.meta.last_row_id) || 0) : 0;
    const pth = String(b.p || '/').slice(0, 180);
    ctx.waitUntil((async () => {
      try { await new Promise(res => setTimeout(res, 2500)); } catch (e) { }
      try {
        const row = rid
          ? await env.DB.prepare('SELECT id, ts, path, country, device, ref, ua, org, did, iph, sub, ex FROM hits WHERE id = ?').bind(rid).first()
          : await env.DB.prepare('SELECT id, ts, path, country, device, ref, ua, org, did, iph, sub, ex FROM hits WHERE iph = ? AND kind = ? AND path = ? ORDER BY ts DESC LIMIT 1').bind(iph, 'tap', pth).first();
        if (row) await alertTapNow(env, row);
      } catch (e) { }
    })());
  }
  // 2026-12-13 23:55, main relaying Kareem: the visit alert is written in this request, not by the next
  // cron tick, so a real visit reaches main within seconds of landing.
  if (kind === 'pv' && changed && ctx && ctx.waitUntil) {
    const rid = (ins.meta && ins.meta.last_row_id) || 0;
    if (rid) {
      const row = { id: rid, ts: now, path: String(b.p || '/').slice(0, 180), country: String(cf.country || ''), device: dev0, ref: refv, ua: ua.slice(0, 180), org: String(cf.asOrganization || '').slice(0, 80), did: did, iph: iph, ex: null };
      ctx.waitUntil(alertVisitNow(env, row).catch(() => { }));
    }
  }
  return j({ ok: true, skip: changed ? undefined : 'dup' });
}

async function blockedSet(env) {
  try { const r = await env.DB.prepare('SELECT key FROM blocked').all(); return new Set((r.results || []).map(x => x.key)); } catch (e) { return new Set(); }
}

async function blob(env, name, type, extra) {
  const r = await env.DB.prepare('SELECT body FROM blobs WHERE name = ?').bind(name).first();
  if (!r) return new Response('not ready', { status: 503 });
  return new Response(r.body, { headers: { 'content-type': type, 'cache-control': 'no-store', 'x-robots-tag': 'noindex', ...(extra || {}) } });
}
/* /c.js: the embedded copy is the one served, with no database read at all. ?src=blob still lets a
   deploy check the stored copy, and if the constant were ever emptied the stored copy takes over. */
async function clientJs(env, u) {
  const H = { 'content-type': 'application/javascript;charset=utf-8', 'cache-control': 'public, max-age=300', 'access-control-allow-origin': '*', 'x-robots-tag': 'noindex' };
  const wantBlob = u && u.searchParams && u.searchParams.get('src') === 'blob';
  if (!wantBlob && CLIENT_JS && CLIENT_JS.length > 500) return new Response(CLIENT_JS, { headers: { ...H, 'x-ewd-source': 'embedded' } });
  try {
    const r = await blob(env, 'client', 'application/javascript;charset=utf-8', { 'access-control-allow-origin': '*', 'cache-control': 'public, max-age=300' });
    if (r.status === 200) return r;
  } catch (e) { }
  return new Response(CLIENT_JS || '', { headers: { ...H, 'x-ewd-source': 'embedded-fallback' } });
}

/* Read path (main, 2026-12-17 00:06): the seven-day read on every pass burned D1's daily row
   limit and took the counter and the calendar dark. Now the window is bounded, the answer is kept in
   the colo cache for 45 seconds, and when D1 refuses reads the last good answer is served with a
   stale flag instead of a 500. */
/* main, 2026-12-17 08:18: two behavioural rules that make a landing a machine, applied to the
   rows themselves so the count stays honest. Rule one: three or more different pages from one
   device inside ten minutes, no WhatsApp tap, under fifteen seconds of dwell in total. Rule two:
   the same exact user-agent string on three or more different devices inside fifteen minutes, each
   landing on one deep page from search with little or no dwell. */
function machineIds(rows) {
  const out = new Set();
  const key = r => r.did || r.iph || ('row' + r.id);
  const pv = rows.filter(r => r.kind === 'pv');
  for (const r of pv) {
    const k = key(r);
    const mine = pv.filter(x => key(x) === k && Math.abs(x.ts - r.ts) <= 600000);
    const paths = new Set(mine.map(x => x.path || ''));
    const dwell = mine.reduce((a, x) => a + (x.sec || 0), 0);
    const taps = rows.some(x => x.kind === 'tap' && key(x) === k && Math.abs(x.ts - r.ts) <= 600000);
    if (paths.size >= 3 && dwell < 15 && !taps) for (const x of mine) out.add(x.id);
  }
  const search = /google|bing|yahoo|duckduckgo|yandex/i;
  for (const r of pv) {
    const ua = String(r.ua || '').trim();
    if (!ua) continue;
    if (/\(Windows NT|\(Macintosh|\(iPhone|\(Linux; Android|\(iPad/i.test(ua)) continue;   // a string real visitors carry is no tell
    const fleet = pv.filter(x => String(x.ua || '').trim() === ua && Math.abs(x.ts - r.ts) <= 900000);
    const dids = new Set(fleet.map(key));
    if (dids.size < 3) continue;
    const landing = fleet.filter(x => search.test(String(x.ref || '')) && (x.path || '/') !== '/'
      && (x.sec === null || x.sec === undefined || x.sec <= 3) && !x.scrolled);
    if (new Set(landing.map(key)).size >= 3) for (const x of fleet) out.add(x.id);
  }
  return out;
}

async function data(env, u) {
  const now = Date.now();
  const qp = (u && u.searchParams) ? u.searchParams : new URLSearchParams('');
  const days = Math.min(30, Math.max(1, parseInt(qp.get('days') || '1', 10) || 1));
  const sinceP = parseInt(qp.get('since') || '0', 10) || 0;
  const since = sinceP > 0 ? Math.max(sinceP, now - 30 * 86400000) : now - days * 86400000;
  const CK = 'https://ewd-visits.internal/data-cache-' + CACHE_V;
  /* 2026-12-17 12:10, main: this dump was the largest single reader left (342k rows a day at a 45-second
     cache). Five minutes of staleness on the dashboard is invisible to a person and cuts it to roughly 50k.
     Content and shape unchanged - only how long the same answer is reused. */
  const TTL = 300000;
  const readCache = async () => { try { const c = await caches.default.match(CK); if (!c) return null; return await c.json(); } catch (e) { return null; } };
  const writeCache = async (p) => { try { await caches.default.put(CK, new Response(JSON.stringify(p), { headers: { 'content-type': 'application/json', 'cache-control': 'max-age=86400' } })); } catch (e) { } };
  const shape = (rows, extra) => new Response(JSON.stringify({ rows, now: Date.now(), ...extra }), { headers: { 'content-type': 'application/json', 'cache-control': 'no-store', 'access-control-allow-origin': '*' } });
  /* 2026-12-17 14:02 (main): the sheet is the source of truth and the only thing this reads. The Apps
     Script answers a day's rows from the Visits tab, so the dashboard keeps working on a day when our
     own store refuses every read - which is exactly what today is. Five-minute edge cache, no D1. */
  const SK = 'https://ewd-visits.internal/sheet-stats-' + CACHE_V + '-' + days;
  const readSheet = async () => { try { const c = await caches.default.match(SK); if (!c) return null; return await c.json(); } catch (e) { return null; } };
  if (days === 1) {
    const sc = await readSheet();
    if (sc && sc.rows && (now - (sc.ts || 0)) < TTL) return shape(sc.rows, { cached: true, cached_at: sc.ts, source: 'sheet' });
    try {
      const r = await fetch(VISIT_SCRIPT + '?type=stats&k=' + encodeURIComponent(K));
      const j = await r.json();
      if (j && j.ok && j.rows) {
        const rows = j.rows.map((x, i) => ({
          id: i + 1, ts: Number(x[1]) || 0, kind: x[6] || 'pv', path: x[3] || '/', country: x[2] || '',
          device: x[5] || '', ref: x[4] || '', sec: null, scrolled: null, ok: null, sub: null, ex: null,
          org: '', iph: '', did: x[7] || '', ua: x[8] || '',
          cls: BOT.test(String(x[8] || '')) ? 'bot' : 'real', own: 0
        })).reverse();
        try { await caches.default.put(SK, new Response(JSON.stringify({ ts: Date.now(), rows: rows }), { headers: { 'content-type': 'application/json', 'cache-control': 'max-age=86400' } })); } catch (e) { }
        return shape(rows, { source: 'sheet', sheet_generated: j.generated || null });
      }
    } catch (e) { }
  }
  const cached = await readCache();
  if (cached && cached.rows && cached.ts && (now - cached.ts) < TTL && (cached.since || 0) <= since) {
    return shape(cached.rows, { cached: true, cached_at: cached.ts });
  }
  try {
    const q = await env.DB.prepare('SELECT id, ts, kind, path, country, device, ref, sec, scrolled, ok, sub, ex, org, iph, did, ua FROM hits WHERE ts > ? ORDER BY ts DESC LIMIT 3000').bind(since).all();
    const bl = await blockedSet(env);
    const sets = await ownSkipSets(env);
    Object.assign(sets, await crawlerSets(env));
    const kept = (q.results || []).filter(r => !bl.has('iph:' + (r.iph || '')) && !(r.did && bl.has('did:' + r.did)));
    const machine = machineIds(kept);
    const rows = kept
      .map(r => {
        const cls0 = classifyRow(r, sets);
        const cls = (cls0 === 'skip' || cls0 === 'bot') ? cls0 : (machine.has(r.id) ? 'bot' : cls0);
        return { ...r, cls: cls, own: ownOfRow(r, sets) };
      });
    await writeCache({ ts: Date.now(), since: since, rows: rows });
    return shape(rows, {});
  } catch (e) {
    const detail = String((e && e.message) || e).slice(0, 160);
    if (cached && cached.rows) return shape(cached.rows, { stale: true, cached_at: cached.ts || 0, detail: detail });
    return shape([], { stale: true, cold: true, cached_at: 0, detail: detail });
  }
}


/* ---- instant booking (2026-12-12) -------------------------------------------
   A booking is a record, not a lock. Kareem via main, 2026-12-12 02:11: "لا عادي متحددش عدد" -
   do not set a number. So no date is ever full: POST /book never refuses a busy date, and
   GET /booked only ever lists the dates Kareem closed himself with /book-block.

   POST /book          public, JSON {date,name,phone,group,locale} -> records the booking, returns a ref
   GET  /booked        public, ?from=&to=  -> the dates closed by /book-block (never guest bookings)
   GET  /bookings?k=   keyed  -> every booking, newest first, for the alert check
   POST /book-cancel   keyed  {ref}  -> removes a booking (keeps an audit row)
   POST /book-confirm  keyed  {ref}  -> marks it confirmed
   POST /book-block    keyed  {date,ref?,note?} -> closes a date entirely
   GET  /book-blocked  keyed  -> the closed dates
   ---------------------------------------------------------------------------- */
const BCORS = { 'access-control-allow-origin': '*', 'access-control-allow-headers': 'content-type', 'access-control-allow-methods': 'GET,POST,OPTIONS' };
const REF_A = '23456789ABCDEFGHJKLMNPQRSTUVWXYZ';
const bj = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json', 'cache-control': 'no-store', ...BCORS } });
function newRef() { const b = new Uint8Array(6); crypto.getRandomValues(b); let s = ''; for (const x of b) s += REF_A[x & 31]; return 'WD-' + s; }
function goodDate(s) {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(s)) return false;
  const d = new Date(s + 'T00:00:00Z');
  if (isNaN(d.getTime()) || d.toISOString().slice(0, 10) !== s) return false;
  const t = Date.now();
  if (d.getTime() < t - 86400000) return false;            /* one day of slack for time zones */
  if (d.getTime() > t + 730 * 86400000) return false;
  return true;
}

/* Every booking also lands in the Google Sheet Kareem already reads (main, 2026-12-12 02:38).
   The write runs after the booking is committed, inside ctx.waitUntil, and every failure is swallowed:
   a slow, blocked or broken sheet must never cost a guest their booking or show them an error. */
const SHEET_FORM = 'https://docs.google.com/forms/d/e/1FAIpQLSf-ukbLXpC4UqQMBjHrF0pYpE0o9QTgnPGENGoKSvuEMXvgEA/formResponse';
/* 2026-12-17 12:20, Kareem via main: every visit is announced within seconds, and the announcement
   must not depend on reading the counter's database. The same request that writes the row also posts
   the visit to the business Apps Script, which appends it to the "Visits" tab of the enquiries sheet.
   The enquiry path of that script is untouched: _type=visit writes one row and returns without mail. */
const DASH_HTML = "<!doctype html><html lang=\"ar\" dir=\"rtl\"><head><meta charset=\"utf-8\">\n<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">\n<meta name=\"robots\" content=\"noindex,nofollow\">\n<title>\u0632\u064a\u0627\u0631\u0627\u062a \u0627\u0644\u0645\u0648\u0642\u0639</title>\n<style>\n:root{color-scheme:dark}\n*{box-sizing:border-box}\nbody{margin:0;padding:14px 12px 36px;font:16px/1.5 system-ui,-apple-system,\"Segoe UI\",Roboto,Arial;background:#0d1117;color:#e6edf3}\nh1{font-size:17px;margin:0}\n.sub{color:#8b949e;font-size:12px;margin-top:2px}\n.cards{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:14px 0 6px}\n.card{background:#161b22;border:1px solid #30363d;border-radius:14px;padding:12px 10px;text-align:center}\n.card b{display:block;font-size:30px;line-height:1.1;font-weight:700}\n.card span{font-size:12px;color:#8b949e}\n.card.hi b{color:#3fb950}\n.card.dim b{color:#8b949e;font-size:24px}\nh2{font-size:13px;margin:20px 0 8px;color:#8b949e;font-weight:600}\n.list{background:#161b22;border:1px solid #30363d;border-radius:14px;overflow:hidden}\n.row{display:flex;justify-content:space-between;align-items:flex-start;gap:10px;padding:9px 12px;border-bottom:1px solid #21262d}\n.row:last-child{border-bottom:0}\n.row.sus{opacity:.45}\n.row.sus .p{color:#8b949e}\n.p{font-family:ui-monospace,Menlo,monospace;font-size:12px;color:#79c0ff;word-break:break-all;direction:ltr;text-align:left}\n.meta{color:#8b949e;font-size:11px;margin-top:2px}\n.t{color:#8b949e;font-size:12px;white-space:nowrap}\n.tap{color:#3fb950;font-weight:600}\n.badge{display:inline-block;font-size:10px;border:1px solid #484f58;border-radius:6px;padding:0 4px;color:#8b949e;margin-inline-start:6px}\n.n{font-variant-numeric:tabular-nums;font-weight:600}\na{color:#58a6ff}\n.cf{background:#21262d;color:#3fb950;border:1px solid #2ea043;border-radius:8px;font:inherit;font-size:11px;padding:3px 8px;margin-top:6px;cursor:pointer}\n.rng button{background:#161b22;color:#8b949e;border:1px solid #30363d;border-radius:8px;font:inherit;font-size:11px;padding:3px 8px;margin-inline-start:6px;cursor:pointer}\n.rng button.on{color:#e6edf3;border-color:#58a6ff}\n.foot{margin-top:22px;color:#6e7681;font-size:11px;line-height:1.8}\n.row.live{animation:pop 1.8s ease-out}@keyframes pop{0%{background:#e8f8ee}100%{background:transparent}}#upd{color:#1faa55}</style></head><body>\n<h1>\u0632\u064a\u0627\u0631\u0627\u062a \u0627\u0644\u0645\u0648\u0642\u0639</h1>\n<div class=\"sub\" id=\"upd\">\u2026</div>\n<div class=\"cards\">\n  <div class=\"card\"><b id=\"t\">\u0660</b><span>\u0632\u064a\u0627\u0631\u0627\u062a \u062d\u0642\u064a\u0642\u064a\u0629 \u0627\u0644\u0646\u0647\u0627\u0631\u062f\u0629</span></div>\n  <div class=\"card\"><b id=\"y\">\u0660</b><span>\u0627\u0645\u0628\u0627\u0631\u062d</span></div>\n  <div class=\"card\"><b id=\"w\">\u0660</b><span>\u0622\u062e\u0631 \u0667 \u0623\u064a\u0627\u0645</span></div>\n  <div class=\"card hi\"><b id=\"tp\">\u0660</b><span>\u0636\u063a\u0637\u0627\u062a \u0627\u0644\u062a\u0648\u0627\u0635\u0644 \u0627\u0644\u0646\u0647\u0627\u0631\u062f\u0629</span></div>\n  <div class=\"card dim\"><b id=\"all\">\u0660</b><span>\u0643\u0644 \u062a\u062d\u0645\u064a\u0644\u0627\u062a \u0627\u0644\u0635\u0641\u062d\u0627\u062a</span></div>\n</div>\n<div class=\"sub\" id=\"tapnote\" style=\"margin-top:10px\"></div> <div class=\"sub\" id=\"note\" style=\"margin-top:10px\">\u0627\u0644\u0639\u062f\u0627\u062f \u0628\u062f\u0623 \u064a\u0639\u062f\u0651 \u0645\u0646 \u0627\u0644\u0646\u0647\u0627\u0631\u062f\u0629 \u0669 \u062f\u064a\u0633\u0645\u0628\u0631\u060c \u0639\u0634\u0627\u0646 \u0643\u062f\u0647 \u0622\u062e\u0631 \u0667 \u0623\u064a\u0627\u0645 \u0628\u064a\u0633\u0627\u0648\u064a \u0627\u0644\u0646\u0647\u0627\u0631\u062f\u0629 \u0644\u062d\u062f \u0645\u0627 \u062a\u0643\u0645\u0644 \u0627\u0644\u0623\u064a\u0627\u0645.</div>\n<h2>\u0622\u062e\u0631 \u0627\u0644\u0632\u064a\u0627\u0631\u0627\u062a</h2>\n<div class=\"list\" id=\"feed\"><div class=\"row\"><div class=\"meta\">\u2026</div></div></div>\n<h2>\u0627\u0644\u0635\u0641\u062d\u0627\u062a <span class=\"rng\"><button data-r=\"0\" class=\"on\">\u0627\u0644\u0646\u0647\u0627\u0631\u062f\u0629</button><button data-r=\"1\">\u0622\u062e\u0631 \u0667 \u0623\u064a\u0627\u0645</button></span></h2>\n<div class=\"list\" id=\"pages\"><div class=\"row\"><div class=\"meta\">\u2026</div></div></div>\n<h2>\u0645\u0635\u0627\u062f\u0631 \u0627\u0644\u0632\u064a\u0627\u0631\u0627\u062a</h2>\n<div class=\"list\" id=\"srcs\"><div class=\"row\"><div class=\"meta\">\u2026</div></div></div>\n<div class=\"foot\" id=\"foot\"></div>\n<script>\nvar K=location.pathname.split('/').pop(), GRACE=60000, RNG=0;\nfunction mid(){var d=new Date();d.setHours(0,0,0,0);return d.getTime()}\nfunction ar(n){return Number(n).toLocaleString('ar-EG')}\nfunction tm(ts){return new Date(ts).toLocaleTimeString('ar-EG',{hour:'2-digit',minute:'2-digit'})}\nfunction esc(s){return String(s==null?'':s).replace(/[&<>\"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;'}[c]})}\nfunction srcLab(r){r=String(r==null?'':r).trim();if(!r||r==='direct')return 'مباشر';if(r.indexOf('utm:')===0)return 'حملة: '+r.slice(4);return r}\nvar HOST=/amazon|google llc|google cloud|microsoft|azure|digitalocean|hetzner|ovh|m247|contabo|linode|vultr|oracle|alibaba|tencent|scaleway|leaseweb|colocrossing|choopa|psychz|hostinger|godaddy|ionos|upcloud|akamai|fastly|cloudflare|data center|datacenter|hosting|server|meta platforms|facebook|ahrefs|semrush|bytedance|openai|apple inc|linkedin|twitter|pinterest|telegram|whatsapp|aviationai|bright data|luminati|oxylabs|smartproxy|decodo|soax|iproyal|netnut|raybyte|packetstream|proxyrack|webshare|geosurf|microleaves|hostpapa|proxy|vpn|hostroyale|truview|ipxo|path\\.net|aeza|gcore|selectel|timeweb|ddos-guard|stormwall|kamatera|quadranet|hostwinds|zenlayer|servers\\.com|heficed|interlir|tzulo|serverius|hostkey|proxy-seller|proxyline/i;\nfunction hosting(x){return !!(x.org && HOST.test(x.org))}\n/* org gate, same as the alert path (2026-12-10): an organisation nobody has settled is suspect, not counted */\nvar ORGV={'hostroyale technologies pvt ltd':'rented','truview llc':'rented','ipxo llc':'rented','network assigned ip':'consumer','mml_home customer':'consumer','mass market cable customer ip prefix pool':'consumer'};\nvar CONSUMER=/telecom|telekom|te data|vodafone|vodacom|iliad|wind tre|fastweb|virgin|comcast|charter|cox comm|shaw|rogers|telus|bell canada|at&t|verizon|t-mobile|centurylink|frontier|sky broadband|talktalk|plusnet|kpn|ziggo|proximus|telenet|swisscom|tele2|telia|elisa|telenor|ee ltd|o2 |movistar|claro|vivo|telcel|singtel|starhub|maxis|celcom|ais |true corp|globe telecom|pldt|viettel|vnpt|jio|airtel|bsnl|ptcl|jazz|zong|ufone|turkcell|superonline|beeline|megafon|kyivstar|lifecell|cosmote|orange|etisalat|ooredoo|zain|mtn|safaricom|customer|broadband|cable|fibre|fiber|communications|s\\.p\\.a|mml_home|mms_home|netskope|mass market/i;\nvar INFRA=/(llc|ltd|limited|inc\\b|gmbh|b\\.v|technolog|cloud|host|server|datacenter|data center|digital|solutions|analytics|agency|seo|marketing|consult|proxy|vpn|hosting|colocation)/i;\nfunction verdict(o){o=String(o||'').trim();if(!o)return 'hold';var v=ORGV[o.toLowerCase()];if(v)return v;if(HOST.test(o))return 'rented';if(CONSUMER.test(o))return 'consumer';if(INFRA.test(o))return 'rented';return 'hold';}\nvar DROP={150:1,151:1,152:1,169:1,190:1};\nvar OWN_IPH={'092cea09646b64ad18c96b67':1}, OWN_DID={'dmxgemoufl9qc0bgm':1};\nfunction ours(x){return (x.ex===1)||(String(x.path||'').indexOf('/__qa')===0)||(x.iph&&OWN_IPH[x.iph]===1)||(x.did&&OWN_DID[x.did]===1);}\nvar ARRIVE=/bing|google|facebook|instagram|gmail|yahoo|duckduck|(^|\\.)t\\.co(\\/|$)|linkedin|pinterest|whatsapp|aviationai|bright data|luminati|oxylabs|smartproxy|decodo|soax|iproyal|netnut|raybyte|packetstream|proxyrack|webshare|geosurf|microleaves|hostpapa|proxy|vpn/i;\n/* 2026-12-10 17:01, main: a crawler user agent or an SEO/analytics-tool referrer is never a visit */\nvar SEOREF=/(?:^|\\.)(?:ahrefs|ahrefsbot|semrush|semrushbot|mj12|mj12bot|dotbot|moz|mozbot|majestic|majestic12|seobility|screamingfrog|sitebulb|serpstat|spyfu|similarweb|alexa|gtmetrix|pingdom|uptimerobot|pagespeed|webpagetest|lighthouse|netcraft|urlscan|virustotal|censys|shodan|seranking|seomonitor|seoptimer|woorank|sitechecker|smallseotools|builtwith|w3techs|publicwww|dnslytics|rankwatch|contentking|deepcrawl|botify|oncrawl|lumar|linkody|monitorbacklinks|seoprofiler|nightwatch|siteimprove|statuscake|hetrixtools|site24x7|checkhost|dotcom-tools|seo|seos|serp|serps|backlink|backlinks|siteaudit|seotools|seotool)\\.[a-z]{2,}(?::\\d+)?$/i;\nvar CRAWLUA=/ahrefs|semrush|mj12|dotbot|gptbot|claudebot|ccbot|perplexity|bytespider|bingbot|googlebot|yandex|baidu|sogou|petalbot|applebot|amazonbot|discordbot|telegrambot|facebookexternalhit|slurp|crawl|spider|headless|phantomjs|puppeteer|playwright|selenium|lighthouse|pagespeed|gtmetrix|pingdom|uptime|python-|curl\\/|wget|go-http|node-fetch|axios/i;\nfunction robot(x){ if(x.ua&&CRAWLUA.test(x.ua))return true; var r=String(x.ref||'').trim().toLowerCase().replace(/^https?:\\/\\//,'').split('/')[0]; return !!r&&SEOREF.test(r); }\nfunction human(x,now){\n  if(x.kind!=='pv')return true;\n  if(ours(x))return false;\n  if(robot(x))return false;\n  if(x.ok===1)return true;\n  if(now-x.ts<GRACE)return true;\n  var vd=x.org?verdict(x.org):'nocap';   /* no org recorded: old rows, judged on timing */\n  if(vd!=='consumer'&&vd!=='nocap')return false;\n  /* 2026-12-10, approved by main: desktop search arrivals need a scroll or 20s; mobile stays 10s */\n  var isMob=(x.device==='mobile');\n  var isArr=(x.ref||'')!==''&&x.ref!=='direct';   /* any referrer counts (main, 2026-12-10) */\n  /* 2026-12-10 16:53, main: the same 3-second floor on every scroll path */\n  var scok=(x.scrolled===1)&&(x.sec===null||x.sec===undefined||x.sec>=3);\n  if(isMob&&(((x.sec!==null&&x.sec!==undefined)&&x.sec>=10)||scok))return true;\n  if(!isMob&&(((x.sec!==null&&x.sec!==undefined)&&x.sec>=20)||scok))return true;\n  return false;\n}\nfunction suspect(x,now){return x.kind==='pv'&&!human(x,now);}\nvar SEEN={},BUSY=false;\nfunction tick(){BUSY=true;\n fetch('/data?k='+K,{cache:'no-store'}).then(function(r){return r.json()}).then(function(d){\n  var now=Date.now(), t0=mid(), t1=t0-86400000;\n  d.rows.forEach(function(x){x.sus=suspect(x,now);if(DROP[x.id])x.sus=true;});\n  var seenR={};\n  d.rows.slice().sort(function(a,b){return a.ts-b.ts}).forEach(function(x){\n    if(x.kind!=='pv'||x.sus||!x.did)return;\n    var kk=x.did+'|'+x.path+'|'+(x.ref||'');\n    if(seenR[kk]&&x.ts-seenR[kk]<3600000){x.sus=true;return;}\n    seenR[kk]=x.ts;\n  });\n  var pv=d.rows.filter(function(x){return x.kind==='pv'&&!x.sus});\n  var devOK={};\n  d.rows.forEach(function(x){ if(x.kind==='pv'){ if(!x.sus) devOK[x.iph||x.id]=1; else if(!(x.iph in devOK)) devOK[x.iph]=0; } });\n  var PLACE={'header':'\u0627\u0644\u0634\u0631\u064a\u0637 \u0627\u0644\u0639\u0644\u0648\u064a','sticky-bar':'\u0627\u0644\u0632\u0631 \u0627\u0644\u062b\u0627\u0628\u062a','sticky':'\u0627\u0644\u0632\u0631 \u0627\u0644\u062b\u0627\u0628\u062a','in-text':'\u062f\u0627\u062e\u0644 \u0627\u0644\u0646\u0635','footer':'\u0623\u0633\u0641\u0644 \u0627\u0644\u0635\u0641\u062d\u0629','trip-page':'\u0635\u0641\u062d\u0629 \u0627\u0644\u0631\u062d\u0644\u0629','guide':'\u0637\u0644\u0628 \u062f\u0644\u064a\u0644','box':'\u0635\u0646\u062f\u0648\u0642 \u0627\u0644\u062d\u062c\u0632','call':'\u0627\u062a\u0635\u0627\u0644','kimo':'\u0632\u0631 \u0643\u064a\u0645\u0648','card':'\u0628\u0637\u0627\u0642\u0629 \u0627\u0644\u0631\u062d\u0644\u0629'};\nfunction tapOK(x){return !ours(x)&&!hosting(x)&&!DROP[x.id]}\n  var tap=d.rows.filter(function(x){return x.kind==='tap'&&tapOK(x)});\n  var today=pv.filter(function(x){return x.ts>=t0});\n  var yd=pv.filter(function(x){return x.ts>=t1&&x.ts<t0});\n  var susToday=d.rows.filter(function(x){return x.sus&&x.ts>=t0}).length;\n  document.getElementById('t').textContent=ar(today.length);\n  document.getElementById('y').textContent=ar(yd.length);\n  document.getElementById('w').textContent=ar(pv.length);\n  var tapT=tap.filter(function(x){return x.ts>=t0}); var tapY=tap.filter(function(x){return x.ts>=t1&&x.ts<t0});\ndocument.getElementById('tp').textContent=ar(tapT.length);\nvar tbk={}; tapT.forEach(function(x){var k=(x.path||'/')+' \u00b7 '+(PLACE[x.sub]||'\u0648\u0627\u062a\u0633\u0627\u0628'); tbk[k]=(tbk[k]||0)+1});\nvar tbl=Object.keys(tbk).sort(function(a,b){return tbk[b]-tbk[a]}).slice(0,10).map(function(k){return '<div class=\"row\"><div class=\"p\">'+esc(k)+'</div><div class=\"n\">'+ar(tbk[k])+'</div></div>'}).join('');\nvar tn=document.getElementById('tapnote'); if(tn){ tn.innerHTML='\u0636\u063a\u0637\u0627\u062a \u0648\u0627\u062a\u0633\u0627\u0628: \u0627\u0644\u0646\u0647\u0627\u0631\u062f\u0629 '+ar(tapT.length)+' \u00b7 \u0627\u0645\u0628\u0627\u0631\u062d '+ar(tapY.length)+(tbl?'<div class=\"list\" style=\"margin-top:6px\">'+tbl+'</div>':''); }\n  document.getElementById('all').textContent=ar(d.rows.filter(function(x){return x.kind==='pv'&&x.ts>=t0}).length);\n  document.getElementById('upd').textContent='\u25cf \u062d\u064a \u00b7 \u0622\u062e\u0631 \u062a\u062d\u062f\u064a\u062b '+new Date().toLocaleTimeString('ar-EG')+' \u00b7 \u0628\u064a\u062a\u062d\u062f\u0651\u062b \u0644\u0648\u062d\u062f\u0647 \u0643\u0644 \u0664 \u062b\u0648\u0627\u0646\u064a';\n  var feed=d.rows.slice(0,30).map(function(x){\n    var badTap = x.kind==='tap' && !tapOK(x);\n    var tag = x.kind==='tap' ? '<span class=\"'+(badTap?'':'tap')+'\">'+(PLACE[x.sub]||'\u0648\u0627\u062a\u0633\u0627\u0628')+'</span> ' : '';\n    if (badTap) { x = Object.assign({}, x, {sus:true}); }\n    var dev = x.device==='mobile'?'\u0645\u0648\u0628\u0627\u064a\u0644':'\u0643\u0645\u0628\u064a\u0648\u062a\u0631';\n    var ref = x.ref? ' \u00b7 \u0645\u0646 '+esc(srcLab(x.ref)) : '';\n    var dur = (x.sec!==null&&x.sec!==undefined)? ' \u00b7 '+ar(x.sec)+' \u062b' : '';\n    var badge = x.sus? '<span class=\"badge\">\u0645\u0634 \u0645\u062a\u0623\u0643\u062f</span>' : (x.ok===1? '<span class=\"badge\">\u0623\u0643\u0651\u062f\u062a\u0647\u0627</span>' : '');\n    var btn = x.sus? '<br><button class=\"cf\" data-id=\"'+x.id+'\">\u062f\u0647 \u0632\u0627\u0626\u0631 \u062d\u0642\u064a\u0642\u064a</button>' : '';\n    return '<div class=\"row'+(x.sus?' sus':'')+(SEEN[x.id]?'':' live')+'\"><div><div class=\"p\">'+esc(x.path)+badge+'</div><div class=\"meta\">'+esc(x.country||'\u061f')+' \u00b7 '+dev+ref+dur+'</div>'+btn+'</div><div class=\"t\">'+tag+tm(x.ts)+'</div></div>';\n  }).join('');\n  d.rows.slice(0,30).forEach(function(x){SEEN[x.id]=1});\n  document.getElementById('feed').innerHTML=feed||'<div class=\"row\"><div class=\"meta\">\u0645\u0641\u064a\u0634 \u0632\u064a\u0627\u0631\u0627\u062a \u0644\u0633\u0647</div></div>';\n  var base = RNG? pv : today;\n  var by={};base.forEach(function(x){by[x.path]=(by[x.path]||0)+1});\n  var ps=Object.keys(by).sort(function(a,b){return by[b]-by[a]}).slice(0,25).map(function(p){\n    return '<div class=\"row\"><div class=\"p\">'+esc(p)+'</div><div class=\"n\">'+ar(by[p])+'</div></div>';\n  }).join('');\n  document.getElementById('pages').innerHTML=ps||'<div class=\"row\"><div class=\"meta\">\u2014</div></div>';\n  var sb={};base.forEach(function(x){var k=srcLab(x.ref);sb[k]=(sb[k]||0)+1});\n  var ss=Object.keys(sb).sort(function(a,b){return sb[b]-sb[a]}).slice(0,8).map(function(r){\n    return '<div class=\"row\"><div class=\"p\">'+esc(r)+'</div><div class=\"n\">'+ar(sb[r])+'</div></div>';\n  }).join('');\n  document.getElementById('srcs').innerHTML=ss||'<div class=\"row\"><div class=\"meta\">\u2014</div></div>';\n  document.getElementById('foot').innerHTML='\u0627\u0644\u0639\u062f\u0627\u062f \u0628\u064a\u0634\u064a\u0644 \u0627\u0644\u0628\u0648\u062a\u0627\u062a \u0648\u0627\u0644\u0643\u0631\u0627\u0648\u0644\u0631\u0632 \u0648\u0632\u062d\u0641 \u062c\u0648\u062c\u0644\u060c \u0648\u0628\u064a\u062d\u0633\u0628 \u0627\u0644\u0632\u064a\u0627\u0631\u0629 \u0627\u0644\u0648\u0627\u062d\u062f\u0629 \u0645\u0631\u0629 \u0643\u0644 \u0646\u0635 \u0633\u0627\u0639\u0629 \u0644\u0646\u0641\u0633 \u0627\u0644\u062c\u0647\u0627\u0632.<br>\u0627\u0644\u0632\u064a\u0627\u0631\u0629 \u0628\u062a\u062a\u062d\u0633\u0628 \u062d\u0642\u064a\u0642\u064a\u0629 \u0644\u0648 \u0648\u0635\u0644\u062a \u0645\u0646 \u0628\u062d\u062b \u0623\u0648 \u0633\u0648\u0634\u064a\u0627\u0644 \u0623\u0648 \u0645\u0646 \u0645\u0648\u0628\u0627\u064a\u0644 \u0648\u0642\u0639\u062f\u062a \u0661\u0660 \u062b\u0648\u0627\u0646\u064a \u0623\u0648 \u0639\u0645\u0644\u062a \u0633\u0643\u0631\u0648\u0644\u060c \u0623\u0648 \u062f\u062e\u0644 \u0645\u0628\u0627\u0634\u0631 \u0645\u0646 \u0643\u0645\u0628\u064a\u0648\u062a\u0631 \u0648\u0642\u0639\u062f \u0662\u0660 \u062b\u0627\u0646\u064a\u0629 \u0623\u0648 \u0639\u0645\u0644 \u0633\u0643\u0631\u0648\u0644. \u063a\u064a\u0631 \u0643\u062f\u0647 \u0628\u062a\u0638\u0647\u0631 \u0631\u0645\u0627\u062f\u064a\u0629 \u00ab\u0645\u0634 \u0645\u062a\u0623\u0643\u062f\u00bb \u0648\u0628\u062a\u062a\u0634\u0627\u0644 \u0645\u0646 \u0627\u0644\u0623\u0631\u0642\u0627\u0645. \u0631\u0642\u0645 \u00ab\u0643\u0644 \u062a\u062d\u0645\u064a\u0644\u0627\u062a \u0627\u0644\u0635\u0641\u062d\u0627\u062a\u00bb \u0628\u064a\u0634\u0645\u0644 \u0632\u064a\u0627\u0631\u0627\u062a\u0646\u0627 \u0627\u062d\u0646\u0627 \u0648\u0627\u062d\u0646\u0627 \u0628\u0646\u062e\u062a\u0628\u0631 \u0627\u0644\u0645\u0648\u0642\u0639.<br>\u0627\u0644\u0646\u0647\u0627\u0631\u062f\u0629 \u0641\u064a\u0647 '+ar(susToday)+' \u062a\u062d\u0645\u064a\u0644 \u0635\u0641\u062d\u0629 \u0645\u0634 \u0645\u062a\u0623\u0643\u062f \u0645\u0646\u0647\u060c \u0628\u064a\u062a\u0634\u0627\u0644 \u0645\u0646 \u0627\u0644\u0623\u0631\u0642\u0627\u0645 \u0644\u0643\u0646 \u0633\u0637\u0648\u0631\u0647 \u0628\u0627\u0642\u064a\u0629 \u062a\u062d\u062a.<br>\u0644\u0648 \u0639\u0627\u064a\u0632 \u0632\u064a\u0627\u0631\u0627\u062a\u0643 \u0627\u0646\u062a \u0645\u062a\u062a\u062d\u0633\u0628\u0634: <a href=\"https://explorewhitedesert.com/?ewdme=1\">\u0627\u0641\u062a\u062d \u0627\u0644\u0644\u064a\u0646\u0643 \u062f\u0647 \u0645\u0631\u0629 \u0648\u0627\u062d\u062f\u0629 \u0645\u0646 \u0645\u0648\u0628\u0627\u064a\u0644\u0643</a>.<br>\u0643\u0644 \u0627\u0644\u0632\u064a\u0627\u0631\u0627\u062a \u0643\u0645\u0644\u0641: <a href=\"/csv?k='+K+'\">\u0646\u0632\u0651\u0644 CSV</a><br>\u0627\u0644\u0644\u064a\u0646\u0643 \u062f\u0647 \u062e\u0627\u0635 \u0628\u064a\u0643 \u2014 \u0645\u062a\u0628\u0639\u062a\u0648\u0634 \u0644\u062d\u062f.';\n }).then(function(){BUSY=false}).catch(function(e){BUSY=false;document.getElementById('upd').textContent='\u0645\u0634 \u0642\u0627\u062f\u0631 \u0623\u0642\u0631\u0623 \u0627\u0644\u0623\u0631\u0642\u0627\u0645 \u062f\u0644\u0648\u0642\u062a\u064a \u00b7 '+new Date().toLocaleTimeString('ar-EG')});\n}\ndocument.getElementById('feed').addEventListener('click',function(ev){\n  var b=ev.target.closest?ev.target.closest('button.cf'):null;\n  if(!b)return;\n  b.disabled=true;b.textContent='\u2026';\n  fetch('/ok?k='+K,{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({id:b.getAttribute('data-id'),v:1})})\n   .then(function(){tick()}).catch(function(){b.disabled=false;b.textContent='\u062f\u0647 \u0632\u0627\u0626\u0631 \u062d\u0642\u064a\u0642\u064a'});\n});\ndocument.querySelector('.rng').addEventListener('click',function(ev){\n  var b=ev.target.closest?ev.target.closest('button[data-r]'):null;\n  if(!b)return;\n  RNG=+b.getAttribute('data-r');\n  [].forEach.call(this.querySelectorAll('button'),function(x){x.classList.toggle('on',x===b)});\n  tick();\n});\ntick();setInterval(function(){if(!BUSY)tick()},4000);\n</script></body></html>\n";
const VISIT_SCRIPT = 'https://script.google.com/macros/s/AKfycbwrctf8-XsWrgZsDtJjqMOORTUU5aFPncKMmw8kLhtUIU_471K9rn3pdQBDth_wV9MvkQ/exec';
const SHEET_PAGE = 'entry.1115922708', SHEET_SOURCE = 'entry.2127690704', SHEET_COUNTRY = 'entry.587235531', SHEET_DETAILS = 'entry.155425549';
async function sheetLog(env, o) {
  let note = '';
  try {
    const fd = new URLSearchParams();
    fd.set(SHEET_PAGE, String(o.page || ''));
    fd.set(SHEET_SOURCE, 'calendar-book');
    fd.set(SHEET_COUNTRY, '?');
    fd.set(SHEET_DETAILS, String(o.details || ''));
    const res = await fetch(SHEET_FORM, { method: 'POST', body: fd.toString(), headers: { 'content-type': 'application/x-www-form-urlencoded' }, redirect: 'follow' });
    note = 'http ' + res.status;
  } catch (e) { note = 'fail ' + String((e && e.message) || e).slice(0, 60); }
  try {
    await env.DB.prepare('INSERT INTO bookings_log (ts, action, date, ref, name, phone, grp, locale) VALUES (?,?,?,?,?,?,?,?)')
      .bind(Date.now(), 'sheet', o.date || null, o.ref || null, note, null, null, null).run();
  } catch (e) { }
}

/* 2026-12-17 12:20, main relaying Kareem ("find another way, free"): while the counter's database
   refuses reads, a booking must still be taken. Same Apps Script endpoint the enquiry form already
   posts to - it writes the row into the private sheet and mails the business inbox. Only the submit
   path changes: fields, wording and the WhatsApp button on the page are untouched. */
const SHEET_SCRIPT = 'https://script.google.com/macros/s/AKfycbwrctf8-XsWrgZsDtJjqMOORTUU5aFPncKMmw8kLhtUIU_471K9rn3pdQBDth_wV9MvkQ/exec';
function d1Blocked(e) { return /row read limit|exceeded D1|D1_ERROR/i.test(String((e && e.message) || e)); }
async function bookBySheet(env, o) {
  const ref = newRef();
  let cairo = '';
  try {
    cairo = new Intl.DateTimeFormat('en-GB', { timeZone: 'Africa/Cairo', day: 'numeric', month: 'short', year: 'numeric', hour: '2-digit', minute: '2-digit' }).format(new Date(o.now)) + ' (Cairo)';
  } catch (e) { cairo = new Date(o.now).toISOString(); }
  const body = {
    _subject: 'White Desert booking - ' + o.name + ' - ' + o.date,
    _template: 'table',
    _captcha: 'false',
    'Name': o.name,
    'Date': o.date,
    'People': String(o.grp),
    'Phone': o.phone,
    'Email': 'not given',
    'Pickup area': 'not given',
    'Notes': 'BOOKING via sheet path (counter database read-blocked). Ref ' + ref + '. Device ' + (o.device || '?') + '.',
    'Page': o.page || '',
    'Sent (Cairo)': cairo
  };
  let ok = false, note = '';
  try {
    const res = await fetch(SHEET_SCRIPT, { method: 'POST', headers: { 'content-type': 'text/plain;charset=utf-8' }, body: JSON.stringify(body), redirect: 'follow' });
    ok = res.ok; note = 'http ' + res.status;
  } catch (e) { note = 'fail ' + String((e && e.message) || e).slice(0, 60); }
  try {
    await env.DB.prepare('INSERT INTO bookings_log (ts, action, date, ref, name, phone, grp, locale) VALUES (?,?,?,?,?,?,?,?)')
      .bind(o.now, 'degraded', o.date, ref, o.name, o.phone, o.grp, o.locale || null).run();
  } catch (e) { }
  if (!ok) return bj({ ok: false, error: 'unavailable', note: note }, 503);
  return bj({ ok: true, ref: ref, date: o.date, group: o.grp, status: 'booked', sheet: true });
}

async function book(req, env, ctx) {
  let b = {};
  try { b = JSON.parse(await req.text()); } catch (e) { return bj({ ok: false, error: 'bad_request', field: 'body' }, 400); }
  const date = String(b.date || '').trim();
  const name = String(b.name || '').replace(/\s+/g, ' ').trim().slice(0, 80);
  const phone = String(b.phone || '').replace(/[^\d+]/g, '').trim().slice(0, 20);
  const grp = parseInt(b.group, 10);
  const locale = String(b.locale || '').trim().slice(0, 8);
  const page = String(b.page || '').replace(/[^\w\-\/.?=&]/g, '').slice(0, 120);
  const device = String(b.device || '').trim().slice(0, 10);
  if (!goodDate(date)) return bj({ ok: false, error: 'bad_request', field: 'date' }, 400);
  if (name.length < 2) return bj({ ok: false, error: 'bad_request', field: 'name' }, 400);
  if (!/^\+?\d{6,19}$/.test(phone)) return bj({ ok: false, error: 'bad_request', field: 'phone' }, 400);
  if (!(grp >= 1 && grp <= 40)) return bj({ ok: false, error: 'bad_request', field: 'group' }, 400);
  if (locale && !/^[a-z]{2}(-[a-z]{2})?$/i.test(locale)) return bj({ ok: false, error: 'bad_request', field: 'locale' }, 400);

  const ua = req.headers.get('user-agent') || '';
  const iph = await hex((req.headers.get('cf-connecting-ip') || '') + '|' + ua);
  const now = Date.now();
  /* The read-blocked fallback: if the database refuses a read, the guest is not turned away. The
     honeypot on the page and the mail to the inbox carry the load for the rest of the day. */
  let degraded = false;
  try {
    const bl = await blockedSet(env);
    /* 2026-12-19: no IP gate and no cap on this path. Egyptian mobile carriers share one public
       IP across thousands of guests, so a per-IP cap or block turns real guests away - it did, twice,
       for the owner himself. The booking is free and takes no payment; junk rows are cheaper than a
       lost guest. Device blocks and the honeypot stay. */
  } catch (e) {
    if (!d1Blocked(e)) throw e;
    degraded = true;
  }

  /* Sandbox (main, 2026-12-12 00:40): a test call gets a real-looking answer and a log row and
     never enters the booking store, so testing cannot reach Kareem as a real booking. */
  if (b.sandbox === true || b.test === true) {
    try {
      const tl = await env.DB.prepare("SELECT count(*) AS n FROM bookings_log WHERE action = 'test' AND ts > ?").bind(now - 3600000).first();
      if (tl && tl.n >= 200) return bj({ ok: false, error: 'rate_limited' }, 429);
      const tref = 'TEST-' + newRef();
      await env.DB.prepare('INSERT INTO bookings_log (ts, action, date, ref, name, phone, grp, locale) VALUES (?,?,?,?,?,?,?,?)')
        .bind(now, 'test', date, tref, name, phone, grp, locale).run();
      return bj({ ok: true, ref: tref, date: date, group: grp, status: 'sandbox', sandbox: true });
    } catch (e) {
      if (!d1Blocked(e)) throw e;
      return bj({ ok: true, ref: 'TEST-' + newRef(), date: date, group: grp, status: 'sandbox', sandbox: true, sheet: false });
    }
  }

  /* Kareem, 2026-12-17: every date is available all the time, so no date is ever refused here.
     The blocked-row lookup is kept behind ALL_DATES_OPEN so the behaviour is one constant away. */
  if (!ALL_DATES_OPEN && !degraded) {
    const closed = await env.DB.prepare("SELECT ref FROM bks WHERE date = ? AND src = 'blocked'").bind(date).first();
    if (closed) return bj({ ok: false, error: 'closed', date: date, message: 'That date is not available.' }, 409);
  }

  /* A plain insert: the ref is unique, so two simultaneous submissions can never share or lose a
     row - a ref collision throws on the unique index and we simply take another ref. */
  for (let attempt = 0; attempt < 4; attempt++) {
    const ref = newRef();
    try {
      const ins = await env.DB.prepare("INSERT INTO bks (ref, date, name, phone, grp, locale, ts, iph, confirmed, src) VALUES (?,?,?,?,?,?,?,?,0,'guest')")
        .bind(ref, date, name, phone, grp, locale, now, iph).run();
          const changed = (ins && ins.meta && typeof ins.meta.changes === 'number') ? ins.meta.changes : 1;
        if (changed === 1) {
        try { await env.DB.prepare('INSERT INTO bookings_log (ts, action, date, ref, name, phone, grp, locale) VALUES (?,?,?,?,?,?,?,?)')
          .bind(now, 'hold', date, ref, name, phone, grp, locale).run(); } catch (e) { }
        /* the sheet row goes out after the booking is already committed, and cannot affect this answer */
        const details = ['booking', 'type=calendar', 'ref=' + ref, 'date=' + date, 'people=' + grp, 'name=' + name, 'phone=' + phone, 'page=' + page, 'lang=' + locale, 'device=' + device, 'at=' + new Date(now).toISOString()].join(' | ');
        try { ctx.waitUntil(sheetLog(env, { date: date, ref: ref, page: page, details: details })); } catch (e) { }
        return bj({ ok: true, ref: ref, date: date, group: grp, status: 'booked' });
      }
    } catch (e) {
      if (d1Blocked(e)) return bookBySheet(env, { now: now, date: date, name: name, phone: phone, grp: grp, locale: locale, page: page, device: device });
      /* unique ref collision: take another ref and try again */
    }
  }
  return bj({ ok: false, error: 'unavailable' }, 503);
}

/* Only the operator's closed dates. A date with ten bookings is still open, so it is never listed. */
/* The calendar must never go dark and must never read a failed lookup as "nothing is closed".
   Order: live rows, then the last good answer, then the site's static availability file, and only
   if all three fail an explicit unavailable flag - never a bare empty list. */
async function booked(env, u) {
  const from = String(u.searchParams.get('from') || '').slice(0, 10);
  const to = String(u.searchParams.get('to') || '').slice(0, 10);
  /* open:true is the answer, in words, so an empty list can never be read as a closure again */
  if (ALL_DATES_OPEN) return bj({ dates: [], open: true, only: 'closed_by_operator', rule: 'all_dates_open' });
  const CK = 'https://ewd-visits.internal/booked-cache-' + CACHE_V;
  const TTL = 300000;
  const readCache = async () => { try { const c = await caches.default.match(CK); if (!c) return null; return await c.json(); } catch (e) { return null; } };
  const writeCache = async (p) => { try { await caches.default.put(CK, new Response(JSON.stringify(p), { headers: { 'content-type': 'application/json', 'cache-control': 'max-age=86400' } })); } catch (e) { } };
  const cached = await readCache();
  if (cached && cached.dates && cached.ts && (Date.now() - cached.ts) < TTL) {
    return bj({ dates: cached.dates, only: 'closed_by_operator', cached: true, cached_at: cached.ts });
  }
  try {
    const q = await env.DB.prepare("SELECT date FROM bks WHERE src = 'blocked' AND date >= ? AND date <= ? ORDER BY date").bind(from || '0000-01-01', to || '9999-12-31').all();
    const dates = (q.results || []).map(r => r.date);
    await writeCache({ ts: Date.now(), dates: dates });
    return bj({ dates: dates, only: 'closed_by_operator' });
  } catch (e) {
    const detail = String((e && e.message) || e).slice(0, 160);
    /* main, 2026-12-17 12:15: a failed availability read must never look like a closure. The client
       reads an empty list plus "stale" or a reason as "the calendar is closed", so no fallback below
       may carry those two words with an empty list. */
    if (cached && cached.dates) return bj({ dates: cached.dates, only: 'closed_by_operator', cached_at: cached.ts || 0 });
    try {
      const r = await fetch('https://explorewhitedesert.com/data/availability.json?ts=' + Date.now(), { cf: { cacheTtl: 60 } });
      const jj = await r.json();
      const list = (jj && jj.blocked) || [];
      const dates = (Array.isArray(list) ? list : []).map(String)
        .filter(d => /^[0-9]{4}-[0-9]{2}-[0-9]{2}$/.test(d))
        .filter(d => (!from || d >= from) && (!to || d <= to)).sort();
      return bj({ dates: dates, only: 'closed_by_operator', source: 'static' });
    } catch (e2) {
      /* fail open, explicitly: the guest keeps a live calendar and the date is confirmed on WhatsApp,
         which is where every booking is confirmed anyway. A dead calendar sends them away instead. */
      return bj({ dates: [], open: true, failOpen: true, only: 'closed_by_operator', note: 'we will confirm your date with the guide on WhatsApp', detail: detail });
    }
  }
}

async function bookings(env, u) {
  const since = parseInt(u.searchParams.get('since') || '0', 10) || 0;
  const q = await env.DB.prepare("SELECT date, ref, name, phone, grp, locale, ts, confirmed FROM bks WHERE ts > ? AND (src IS NULL OR src = 'guest') ORDER BY ts DESC LIMIT 500").bind(since).all();
  const rows = (q.results || []).map(r => ({ ...r, state: r.confirmed ? 'confirmed' : 'new' }));
  return bj({ bookings: rows, now: Date.now() });
}

async function confirm(req, env) {
  let b = {}; try { b = JSON.parse(await req.text()); } catch (e) { return bj({ ok: false }, 400); }
  const ref = String(b.ref || '').slice(0, 20);
  if (!ref) return bj({ ok: false }, 400);
  const row = await env.DB.prepare("SELECT date, ts FROM bks WHERE ref = ? AND (src IS NULL OR src = 'guest')").bind(ref).first();
  if (!row) return bj({ ok: false, error: 'not_found' }, 404);
  await env.DB.prepare('UPDATE bks SET confirmed = 1 WHERE ref = ?').bind(ref).run();
  await env.DB.prepare('INSERT INTO bookings_log (ts, action, date, ref, name, phone, grp, locale) VALUES (?,?,?,?,?,?,?,?)')
    .bind(Date.now(), 'confirm', row.date, ref, null, null, null, null).run();
  return bj({ ok: true, ref: ref, date: row.date, state: 'confirmed' });
}


/* Dates Kareem has already promised on WhatsApp, or a day he is not available (main, 2026-12-12 01:46).
   A closed date is the only thing that makes a date unselectable, never expires, and never alerts. */
async function block(req, env) {
  let b = {}; try { b = JSON.parse(await req.text()); } catch (e) { return bj({ ok: false, error: 'bad_request', field: 'body' }, 400); }
  const date = String(b.date || '').trim();
  const ref = String(b.ref || '').trim().slice(0, 40) || ('BLOCK-' + newRef().slice(3));
  const note = String(b.note || '').replace(/\s+/g, ' ').trim().slice(0, 200);
  if (!goodDate(date)) return bj({ ok: false, error: 'bad_request', field: 'date' }, 400);
  const now = Date.now();
  const ins = await env.DB.prepare("INSERT INTO bks (ref, date, name, phone, grp, locale, ts, iph, confirmed, src, note) SELECT ?1, ?2, ?3, NULL, NULL, NULL, ?4, 'block', 1, 'blocked', ?5 WHERE NOT EXISTS (SELECT 1 FROM bks WHERE date = ?2 AND src = 'blocked')")
    .bind(ref, date, ref, now, note).run();
  const changed = (ins.meta && typeof ins.meta.changes === 'number') ? ins.meta.changes : 1;
  if (changed !== 1) {
    const row = await env.DB.prepare("SELECT ref, note FROM bks WHERE date = ? AND src = 'blocked'").bind(date).first();
    return bj({ ok: false, error: 'already_closed', date: date, ref: row ? row.ref : null }, 409);
  }
  const g = await env.DB.prepare("SELECT count(*) AS n FROM bks WHERE date = ? AND (src IS NULL OR src = 'guest')").bind(date).first();
  await env.DB.prepare('INSERT INTO bookings_log (ts, action, date, ref, name, phone, grp, locale) VALUES (?,?,?,?,?,?,?,?)')
    .bind(now, 'block', date, ref, note, null, null, null).run();
  return bj({ ok: true, date: date, ref: ref, note: note, status: 'closed', guests_already_booked: (g && g.n) || 0 });
}

async function blocked(env) {
  const q = await env.DB.prepare("SELECT date, ref, note, ts FROM bks WHERE src = 'blocked' ORDER BY date").all();
  return bj({ blocked: q.results || [], now: Date.now() });
}

async function cancel(req, env) {
  let b = {}; try { b = JSON.parse(await req.text()); } catch (e) { return bj({ ok: false }, 400); }
  const ref = String(b.ref || '').slice(0, 40);
  if (!ref) return bj({ ok: false }, 400);
  const row = await env.DB.prepare('SELECT date, ref, name, phone, grp, src FROM bks WHERE ref = ?').bind(ref).first();
  if (!row) return bj({ ok: false, error: 'not_found' }, 404);
  await env.DB.prepare('DELETE FROM bks WHERE ref = ?').bind(ref).run();
  await env.DB.prepare('INSERT INTO bookings_log (ts, action, date, ref, name, phone, grp, locale) VALUES (?,?,?,?,?,?,?,?)')
    .bind(Date.now(), b.test === true ? 'test-cancel' : (row.src === 'blocked' ? 'unblock' : 'cancel'), row.date, row.ref, row.name, row.phone, row.grp, null).run();
  return bj({ ok: true, ref: ref, date: row.date, status: row.src === 'blocked' ? 'open' : 'cancelled', test: b.test === true });
}

async function handle(req, env, ctx) {
    const u = new URL(req.url);
    const k = u.searchParams.get('k');
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: CORS });
    if (u.pathname === '/hit' && req.method === 'POST') return hit(req, env, ctx);
    // keyed diagnostic: prove the instant visit alert end to end, then delete what it wrote so nothing
    // reaches main. 2026-12-13 23:56.
    if (u.pathname === '/visit-test' && k === K) {
      const t0 = Date.now();
      const did = u.searchParams.get('did') || 'dmxtest' + Math.random().toString(36).slice(2, 8);
      const row = { id: 0, ts: t0, path: '/visit-test', country: 'EG', device: 'mobile', ref: '', ua: (u.searchParams.get('ua') || 'test'), org: (u.searchParams.get('org') || 'Vodafone Data'), did: did, iph: 't' + did, ex: null };
      const made = await alertVisitNow(env, row);
      const a = await env.DB.prepare('SELECT id, line, msg FROM alerts WHERE did = ? AND ts >= ?').bind(did, t0).all();
      const out = (a.results || []);
      for (const x of out) {
        if (x.msg && x.msg > 0) await env.DB.prepare('DELETE FROM msgs WHERE id = ?').bind(x.msg).run();
        await env.DB.prepare('DELETE FROM alerts WHERE id = ?').bind(x.id).run();
      }
      return j({ ok: true, made: made, alerts: out });
    }
    if (u.pathname === '/pending' && k === K) {
      if (req.method === 'POST') return ackMsgs(req, env);
      return pendingList(env);
    }
    if (u.pathname === '/tick' && req.method === 'POST' && k === K) return j({ ok: true, beat: await alertScan(env) });
    if (u.pathname === '/h/' + K) return heartbeat(env);
    if (u.pathname === '/c.js') return clientJs(env, u);
    if (u.pathname === '/init' && k === K) {
      await env.DB.prepare('CREATE TABLE IF NOT EXISTS hits (rid INTEGER PRIMARY KEY AUTOINCREMENT, vid TEXT, ts INTEGER NOT NULL, kind TEXT NOT NULL, path TEXT, country TEXT, device TEXT, ref TEXT, lang TEXT, iph TEXT, sec INTEGER, scrolled INTEGER)').run();
      await env.DB.prepare('CREATE TABLE IF NOT EXISTS blobs (name TEXT PRIMARY KEY, body TEXT)').run();
      await env.DB.prepare('CREATE TABLE IF NOT EXISTS bks (id INTEGER PRIMARY KEY AUTOINCREMENT, ref TEXT UNIQUE NOT NULL, date TEXT NOT NULL, name TEXT, phone TEXT, grp INTEGER, locale TEXT, ts INTEGER NOT NULL, iph TEXT, confirmed INTEGER DEFAULT 0, src TEXT, note TEXT)').run();
      await env.DB.prepare('CREATE INDEX IF NOT EXISTS bks_date ON bks(date)').run();
      await env.DB.prepare('CREATE INDEX IF NOT EXISTS bks_ts ON bks(ts)').run();
      await env.DB.prepare('CREATE INDEX IF NOT EXISTS bks_iph ON bks(iph, ts)').run();
      await env.DB.prepare('CREATE TABLE IF NOT EXISTS bookings (date TEXT PRIMARY KEY, ref TEXT UNIQUE, name TEXT, phone TEXT, grp INTEGER, locale TEXT, ts INTEGER NOT NULL, iph TEXT)').run();
      await env.DB.prepare('CREATE TABLE IF NOT EXISTS bookings_log (id INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER NOT NULL, action TEXT, date TEXT, ref TEXT, name TEXT, phone TEXT, grp INTEGER, locale TEXT)').run();
      try { await env.DB.prepare('ALTER TABLE bookings ADD COLUMN confirmed INTEGER DEFAULT 0').run(); } catch (e) { }
      await env.DB.prepare('CREATE INDEX IF NOT EXISTS bookings_ts ON bookings(ts)').run();
      await env.DB.prepare('CREATE INDEX IF NOT EXISTS bookings_iph ON bookings(iph, ts)').run();
      try { await env.DB.prepare("INSERT OR IGNORE INTO bks (ref, date, name, phone, grp, locale, ts, iph, confirmed, src, note) SELECT ref, date, name, phone, grp, locale, ts, iph, COALESCE(confirmed,0), src, note FROM bookings").run(); } catch (e) { }
      for (const col of ['vid TEXT', 'sec INTEGER', 'scrolled INTEGER', 'ok INTEGER', 'sub TEXT', 'ua TEXT', 'q TEXT', 'org TEXT', 'asn TEXT', 'settled INTEGER']) {
        try { await env.DB.prepare('ALTER TABLE hits ADD COLUMN ' + col).run(); } catch (e) { }
      }
      return j({ ok: true });
    }
    if (u.pathname === '/set' && req.method === 'POST' && k === K) {
      const name = u.searchParams.get('n') || 'dash';
      const body = await req.text();
      await env.DB.prepare('INSERT INTO blobs (name, body) VALUES (?,?) ON CONFLICT(name) DO UPDATE SET body = excluded.body').bind(name, body).run();
      return j({ ok: true, len: body.length });
    }
    /* 2026-12-17 14:27 (main): the dashboard page itself was stored in the database and served from a
       read, so on a capped day the page was a 500 before it could show anything. The markup ships in
       the worker now; its data still comes from the sheet. */
    if (u.pathname === '/d/' + K) return new Response(DASH_HTML, { headers: { 'content-type': 'text/html;charset=utf-8', 'cache-control': 'no-store', 'x-robots-tag': 'noindex,nofollow' } });
    if (u.pathname === '/line' && k === K) {
      const ts = parseInt(u.searchParams.get('ts') || '', 10) || Date.now();
      return j({ tap: tapLine({ country: u.searchParams.get('c') || 'IT', path: u.searchParams.get('p') || '/', sub: u.searchParams.get('t') || 'wa', device: u.searchParams.get('d') || 'mobile', ts: ts }, u.searchParams.get('own') === '1', u.searchParams.get('bot') === '1') });
    }
    /* 2026-12-17 15:26 (main): the watcher needs the own-device list so it can drop Kareem's own visits
       from the announcement. It is one row in kv, and the watcher refreshes it once a wake. */
    if (u.pathname === '/own' && k === K) return j(await kvGet(env, 'own', {}));
    if (u.pathname === '/data' && k === K) return data(env, u);
    /* 2026-12-20 22:40 (main): read-only recent-visits window, so the alert path can read the store
       directly instead of waiting minutes for the sheet. Keyed like every other admin route, never writes. */
    if (u.pathname === '/recent' && k === K) {
      const since = Math.max(0, parseInt(u.searchParams.get('since') || '0', 10) || 0);
      const lim = Math.min(500, Math.max(1, parseInt(u.searchParams.get('limit') || '100', 10) || 100));
      const q = await env.DB.prepare('SELECT id, ts, kind, path, country, device, ref, sec, scrolled, did, org, ua FROM hits WHERE ts > ? ORDER BY ts ASC LIMIT ?').bind(since, lim).all();
      return j({ rows: q.results || [], now: Date.now() });
    }
    /* 2026-12-21 15:05 (main, owner's order): read only what is new, by row id. The old window
       filtered on ts, which made SQLite walk the whole table on every two-second poll and burned
       the free daily row-read budget. after=<last id delivered> touches only newer rows; last=1
       returns the newest id alone so a fresh watcher can start without reading anything else. */
    if (u.pathname === '/new' && k === K) {
      if (u.searchParams.get('last')) {
        const m = await env.DB.prepare('SELECT MAX(id) AS id FROM hits').first();
        return j({ id: (m && m.id) || 0 });
      }
      const after = Math.max(0, parseInt(u.searchParams.get('after') || '0', 10) || 0);
      const lim = Math.min(200, Math.max(1, parseInt(u.searchParams.get('limit') || '50', 10) || 50));
      const q = await env.DB.prepare('SELECT id, ts, kind, path, country, device, ref, sec, scrolled, did, org, ua FROM hits WHERE id > ? ORDER BY id ASC LIMIT ?').bind(after, lim).all();
      return j({ rows: q.results || [], now: Date.now() });
    }
    if (u.pathname === '/block' && req.method === 'POST' && k === K) {
      let b = {}; try { b = JSON.parse(await req.text()); } catch (e) { return j({ ok: false }, 400); }
      const v = String(b.v || '').slice(0, 80);
      if (!/^(iph|did):/.test(v)) return j({ ok: false }, 400);
      await env.DB.prepare('INSERT OR IGNORE INTO blocked (key, ts) VALUES (?, ?)').bind(v, Date.now()).run();
      return j({ ok: true, v: v });
    }
    if (u.pathname === '/csv' && k === K) {
      const q = await env.DB.prepare('SELECT ts, kind, path, country, device, ref, sec, scrolled, ok FROM hits WHERE ts > ? ORDER BY ts DESC').bind(Date.now() - 604800000).all();
      const head = ['time', 'kind', 'path', 'country', 'device', 'referrer', 'seconds', 'scrolled', 'confirmed'];
      const lines = [head].concat((q.results || []).map(r => [new Date(r.ts).toISOString(), r.kind, r.path, r.country, r.device, r.ref, r.sec == null ? '' : r.sec, r.scrolled == null ? '' : r.scrolled, r.ok === 1 ? 'yes' : '']));
      const csv = lines.map(l => l.map(v => '"' + String(v == null ? '' : v).replace(/"/g, '""') + '"').join(',')).join('\n');
      return new Response('\ufeff' + csv, { headers: { 'content-type': 'text/csv;charset=utf-8', 'content-disposition': 'attachment; filename="ewd-visits.csv"', 'cache-control': 'no-store', 'x-robots-tag': 'noindex' } });
    }
    if (u.pathname === '/ok' && req.method === 'POST' && k === K) {
      let b = {}; try { b = JSON.parse(await req.text()); } catch (e) { return j({ ok: false }, 400); }
      const id = parseInt(b.id, 10);
      if (!id) return j({ ok: false }, 400);
      await env.DB.prepare('UPDATE hits SET ok = ? WHERE id = ?').bind(b.v ? 1 : 0, id).run();
      return j({ ok: true, id: id, v: b.v ? 1 : 0 });
    }
    if (u.pathname === '/book' && req.method === 'POST') return book(req, env, ctx);
    if (u.pathname === '/booked' && req.method === 'GET') return booked(env, u);
    if (u.pathname === '/bookings' && k === K) return bookings(env, u);
    if (u.pathname === '/book-cancel' && req.method === 'POST' && k === K) return cancel(req, env);
    if (u.pathname === '/book-confirm' && req.method === 'POST' && k === K) return confirm(req, env);
    /* named /book-block, not /block: the visitor blocklist already owns POST /block (iph/did keys) */
    if (u.pathname === '/book-block' && req.method === 'POST' && k === K) return block(req, env);
    if (u.pathname === '/book-blocked' && k === K) return blocked(env);
    if (u.pathname === '/') return new Response('ok', { headers: { 'content-type': 'text/plain' } });
    return new Response('not found', { status: 404 });
}

/* ================= alert queue (cron, no agent) 2026-12-13 =================
   main's spec: 1-minute cron over rows since alert:last (KV), own-device list in KV,
   filters in order, >3 alerts in 15 min collapse to one message newest first.
   WHY NOT CLOUDFLARE KV: the API token this worker is deployed with has no KV-namespace
   permission (storage/kv/namespaces returns 401), so `kv` is a D1-backed key/value table with
   the same get/put semantics and the same key names (alert:last, alert:beat, own, skip).
   Do not go looking for a missing KV binding: there is none, and none is needed.
   If a KV namespace is ever added, kvGet/kvPut are the only two functions to change. */
const CLOUD_ORG = /aviationai|microsoft|google|amazon|digitalocean|hetzner|ovh|azure|linode|vultr|oracle|alibaba|tencent|scaleway|leaseweb|contabo|m247|choopa|psychz|hostinger|godaddy|ionos|akamai|fastly|cloudflare|datacenter|data center|hosting|server|proxy|vpn|meta platforms|bytedance|openai|ahrefs|semrush|semrushbot/i;
const CRAWLUA = /bot|crawl|spider|slurp|headless|lighthouse|pagespeed|pingdom|uptime|curl|wget|python-|go-http|axios|node-fetch|phantom|semrush|ahrefs|dotbot|petalbot|bytespider|yandex|baidu|sogou|facebookexternalhit|applebot|gtmetrix|cobrows|cobrowse|puppeteer|playwright|selenium|electron|jsdom|nightmare/i;
// main, 2026-12-15 20:09: a user agent that carries a product token no real browser or in-app browser sends
// (Cobrowsing/2.7 was the first) is automation, whatever its network says. Unknown tokens are logged in the
// row's ua, so a real browser we did not list can be added to UA_OK when it appears.
const UA_OK = /^(mozilla|applewebkit|khtml|like|gecko|chrome|chromium|safari|version|mobile|crios|fxios|edg|edga|edgios|edgios|opr|opera|opt|samsungbrowser|ucbrowser|yabrowser|vivaldi|whale|puffin|silk|firefox|gsa|fbav|fban|fbios|fb_iab|iabmv|instagram|micromessenger|line|snapchat|twitter|linkedin|pinterest|wv|brave|kiwi|yowser|maxthon|seamonkey|waterfox|palemoon|epiphany|minibrowser|headlesschrome)$/i;
function strangeUa(ua) {
  // in-app browsers list their own parameters inside brackets, e.g. [FBAN/FBIOS;FBAV/500.0;FBDV/iPhone];
  // those are a real person in an app, so only tokens outside the brackets count as strange.
  const s = String(ua || '').replace(/\[[^\]]*\]/g, ' ');
  const re = /([A-Za-z][A-Za-z0-9._-]*)\/([0-9][0-9A-Za-z._-]*)/g;
  let m;
  while ((m = re.exec(s))) { if (!UA_OK.test(m[1]) && !/^fb/i.test(m[1])) return m[1]; }
  return '';
}
const CTY = {EG:'مصر',US:'أمريكا',GB:'بريطانيا',DE:'ألمانيا',FR:'فرنسا',IT:'إيطاليا',ES:'إسبانيا',NL:'هولندا',AU:'أستراليا',IN:'الهند',CZ:'التشيك',PL:'بولندا',CA:'كندا',BR:'البرازيل',RU:'روسيا',JP:'اليابان',CN:'الصين',TR:'تركيا',SA:'السعودية',AE:'الإمارات',KW:'الكويت',QA:'قطر',IL:'إسرائيل',SE:'السويد',CH:'سويسرا',AT:'النمسا',BE:'بلجيكا',PT:'البرتغال',GR:'اليونان',MX:'المكسيك',ZA:'جنوب أفريقيا',NG:'نيجيريا',KE:'كينيا',ID:'إندونيسيا',MY:'ماليزيا',SG:'سنغافورة',TH:'تايلاند',PH:'الفلبين',VN:'فيتنام',PK:'باكستان',BD:'بنغلاديش',IR:'إيران',IQ:'العراق',JO:'الأردن',LB:'لبنان',MA:'المغرب',TN:'تونس',DZ:'الجزائر',UA:'أوكرانيا',RO:'رومانيا',HU:'المجر',DK:'الدنمارك',NO:'النرويج',FI:'فنلندا',IE:'أيرلندا',NZ:'نيوزيلندا',AR:'الأرجنتين',CL:'تشيلي',CO:'كولومبيا',PE:'بيرو',CY:'قبرص',MT:'مالطا',BG:'بلغاريا',HR:'كرواتيا',RS:'صربيا',SK:'سلوفاكيا',SI:'سلوفينيا',LT:'ليتوانيا',LV:'لاتفيا',EE:'إستونيا',KR:'كوريا',TW:'تايوان',HK:'هونج كونج',UA:'أوكرانيا'};
const ARD = c => String(c).replace(/[0-9]/g, d => '٠١٢٣٤٥٦٧٨٩'[d]);
function cty(c) { c = String(c || '').toUpperCase(); return CTY[c] || c || '؟'; }
function srcAr(r) {
  r = String(r || '').trim().toLowerCase().replace(/^https?:\/\//, '').replace(/^www\./, '');
  if (!r) return 'مباشر';
  if (r === 'direct') return 'مباشر';
  if (/^utm:/.test(r)) return 'حملة: ' + r.slice(4);
  if (/google/.test(r)) return 'جوجل';
  if (/bing/.test(r)) return 'بينج';
  if (/facebook|fb\./.test(r)) return 'فيسبوك';
  if (/instagram/.test(r)) return 'إنستجرام';
  if (/tiktok/.test(r)) return 'تيك توك';
  if (/chatgpt|openai/.test(r)) return 'شات جي بي تي';
  if (/explorewhitedesert/.test(r)) return 'الموقع';
  if (/yahoo/.test(r)) return 'ياهو';
  if (/duckduckgo/.test(r)) return 'دك دك جو';
  return r.slice(0, 30);
}
function pageAr(p) {
  p = String(p || '/');
  if (p === '/') return 'الرئيسية';
  if (p === '/book/' || p === '/book') return 'صفحة الحجز';
  if (p === '/contact/' || p === '/contact') return 'اتصل بنا';
  return p.replace(/^\/+/, '').replace(/\/$/, '').slice(0, 44);
}
function tmAr(ts) {
  const d = new Date(ts + 7200000);
  let h = d.getUTCHours(), m = d.getUTCMinutes();
  const ap = h < 12 ? 'ص' : 'م';
  let hh = h % 12; if (hh === 0) hh = 12;
  return ARD(hh) + ':' + ARD(String(m).padStart(2, '0')) + ' ' + ap;
}
function durAr(s) {
  s = Math.max(0, Math.round(Number(s) || 0));
  if (s < 60) return ARD(s) + ' ث';
  const m = Math.floor(s / 60), r = s % 60;
  if (m < 60) return ARD(m) + ' د' + (r ? ' ' + ARD(r) + ' ث' : '');
  const h = Math.floor(m / 60), mm = m % 60;
  return ARD(h) + ' س' + (mm ? ' ' + ARD(mm) + ' د' : '');
}
const PLACE_AR = {
  'header': 'الشريط العلوي', 'top': 'الشريط العلوي', 'sticky-bar': 'الزر الثابت', 'sticky': 'الزر الثابت',
  'in-text': 'داخل النص', 'footer': 'أسفل الصفحة', 'trip-page': 'صفحة الرحلة', 'guide': 'طلب دليل',
  'box': 'صندوق الحجز', 'wa': 'زر واتساب', 'call': 'اتصال', 'kimo': 'زر كيمو', 'card': 'بطاقة الرحلة'
};
function placeAr(s) { return PLACE_AR[String(s || '').toLowerCase()] || 'زر واتساب'; }
/* a tap is its own alert (main, 2026-12-13 13:11): page, placement, country, device, time - no dwell gate */
function tapLine(r, own, bot) {
  const bits = [cty(r.country), pageAr(r.path), 'واتساب: ' + placeAr(r.sub),
    r.device === 'mobile' ? 'موبايل' : 'كمبيوتر', tmAr(r.ts)];
  return bits.join(' · ') + (own ? ' · يمكن جهازك' : '') + (bot ? ' · بوت' : '');
}
function lineAr(r, own) {
  const sec = (r.sec === null || r.sec === undefined) ? null : Number(r.sec);
  const bits = [cty(r.country), pageAr(r.path), 'من ' + srcAr(r.ref), r.device === 'mobile' ? 'موبايل' : 'كمبيوتر'];
  if (sec !== null) bits.push(ARD(sec) + ' ث');
  bits.push(tmAr(r.ts));
  return bits.join(' · ') + (own ? ' · يمكن جهازك' : '');
}
async function kvGet(env, key, dflt) {
  try {
    const r = await env.DB.prepare('SELECT v FROM kv WHERE k = ?').bind(key).first();
    return r ? JSON.parse(r.v) : dflt;
  } catch (e) { return dflt; }
}
async function kvPut(env, key, val) {
  await env.DB.prepare('INSERT INTO kv (k, v) VALUES (?,?) ON CONFLICT(k) DO UPDATE SET v = excluded.v').bind(key, JSON.stringify(val)).run();
}
/* --- tap alerts ---------------------------------------------------------------
   A tap is its own alert the second the row lands: no dwell gate, no batching, and no
   dependence on the next cron scan. The scan skips a tap whose alert row already exists,
   so a tap is never announced twice. */
const TAP_HOSTORG = /aviationai|amazon|google llc|google cloud|microsoft|azure|digitalocean|hetzner|ovh|m247|contabo|linode|vultr|oracle|alibaba|tencent|scaleway|leaseweb|colocrossing|choopa|psychz|hostinger|godaddy|ionos|upcloud|akamai|fastly|cloudflare|datacenter|data center|hosting|server|meta platforms|facebook|ahrefs|semrush|bytedance|openai|apple inc|linkedin|twitter|pinterest|telegram|whatsapp|netskope|cloud services|cloud hosting|vps|dedicated server|colocation|cirrascale|quadranet|zenlayer|gcore|selectel|timeweb|aeza|kamatera|hostwinds|servers\.com|interlir|tzulo|serverius|hostkey|ipxo|packetstream|proxyrack|webshare|geosurf|microleaves|bright data|luminati|oxylabs|smartproxy|decodo|soax|iproyal|netnut|raybyte|hostpapa|hostroyale|truview|path\.net|ddos-guard|stormwall|proxy-seller|proxyline|heficed|logicweb|blazing seo|private customer/i;
/* One judgment, one place (main, 2026-12-14 09:23): a landing alerts if and only if it counts, so
   the alert path and the daily count read this same function. Consumer carriers are matched before
   the hosting words: a carrier whose name ends in Inc or LLC (Rakuten Mobile Network, Inc.) is not a
   datacenter. Anything not on the hosting list is a real person; a missing org is not a bot signal. */
/* main, 2026-12-16 12:09: these org names are scraper addresses, not a person. They must be tested
   before CONSUMER_ORG, because that list already matches the word "customer" in Private Customer. */
const BOT_ORG_FIRST = /logicweb|blazing seo|private customer|palo alto networks/i;
const CONSUMER_ORG = /rakuten|telstra|pegaso|tele2|telia|korea telecom|chunghwa|we data|vodafone|vodacom|etisalat|ooredoo|zain|orange|mtn|safaricom|telecom|telekom|comcast|charter|cox comm|shaw|rogers|telus|bell canada|at&t|verizon|t-mobile|centurylink|frontier|virgin|sky broadband|talktalk|plusnet|kpn|ziggo|proximus|telenet|swisscom|elisa|telenor|movistar|claro|vivo|telcel|singtel|starhub|maxis|celcom|globe telecom|pldt|viettel|vnpt|jio|airtel|bsnl|ptcl|jazz|zong|ufone|turkcell|superonline|beeline|megafon|kyivstar|lifecell|cosmote|iliad|wind tre|fastweb|o2 |ee ltd|broadband|cable|fibre|fiber|communications|mass market|customer/i;
function classifyRow(r, s) {
  if ((r.did && s.skipDid.has(r.did)) || (r.iph && s.skipIph.has(r.iph)) || r.ex === 1 || String(r.path || '').startsWith('/__qa')) return 'skip';
  const ownDevice = (r.did && s.ownDid && s.ownDid.has(r.did)) || (r.iph && s.ownIph && s.ownIph.has(r.iph));
  if (!ownDevice && ((r.did && s.crawlDid && s.crawlDid.has(r.did)) || (r.iph && s.crawlIph && s.crawlIph.has(r.iph)))) return 'bot';
  if (CRAWLUA.test(String(r.ua || ''))) return 'bot';
  if (strangeUa(r.ua)) return 'bot';
  const org = String(r.org || '');
  if (org && BOT_ORG_FIRST.test(org)) return 'bot';
  if (org && CONSUMER_ORG.test(org)) return 'real';
  if (org && TAP_HOSTORG.test(org)) return 'bot';
  return 'real';
}
async function ownSkipSets(env) {
  const own = await kvGet(env, 'own', { did: [], iph: [] });
  const skip = await kvGet(env, 'skip', { did: [], iph: [] });
  return { ownDid: new Set(own.did || []), ownIph: new Set(own.iph || []), skipDid: new Set(skip.did || []), skipIph: new Set(skip.iph || []) };
}

/* main, 2026-12-16 12:03: a device that pulls dozens of pages and opens the booking page several
   times in one day is a crawler, whatever its country or device. Behaviour only, never geography:
   Kareem's own phone and his Cairo customers are Egyptian too, so own devices are exempt and the
   thresholds sit far above any human session. */
const CRAWL_PAGES = 25, CRAWL_BOOK = 3;
async function crawlerSets(env) {
  const out = { crawlDid: new Set(), crawlIph: new Set() };
  try {
    /* 2026-12-17: this scan ran on every cron tick (1,440 times a day) and cost 1.75M rows read by
       itself. The answer cannot change inside five minutes, so it is cached in kv for five minutes
       and every caller (cron, /data) shares it. Same rule, same window, same thresholds. */
    const hit = await kvGet(env, 'crawl:cache', null);
    if (hit && hit.ts && (Date.now() - hit.ts) < 300000) {
      for (const d of (hit.did || [])) out.crawlDid.add(d);
      for (const i of (hit.iph || [])) out.crawlIph.add(i);
      return out;
    }
    let scanned = true;
    try {
    /* group by the fingerprint itself (did when present, else iph), never by did and iph together:
       a crawler that rotates its ip hash must not be split into small harmless groups. */
    const q = await env.DB.prepare("SELECT CASE WHEN did IS NOT NULL AND did <> '' THEN 'd:' || did ELSE 'i:' || COALESCE(iph,'') END fp, count(*) n, sum(CASE WHEN path LIKE '/book/%' THEN 1 ELSE 0 END) b FROM hits WHERE kind='pv' AND ts > ? GROUP BY fp HAVING n >= ? AND b >= ?").bind(Date.now() - 86400000, CRAWL_PAGES, CRAWL_BOOK).all();
    for (const x of (q.results || [])) { const fp = String(x.fp || ''); if (fp.slice(0, 2) === 'd:') out.crawlDid.add(fp.slice(2)); else if (fp.slice(0, 2) === 'i:') out.crawlIph.add(fp.slice(2)); }
    } catch (e) { scanned = false; }
    if (scanned) { try { await kvPut(env, 'crawl:cache', { ts: Date.now(), did: [...out.crawlDid], iph: [...out.crawlIph] }); } catch (e) { } }
  } catch (e) { }
  return out;
}
function isOursRow(r, s) { return classifyRow(r, s) === 'skip'; }
function ownOfRow(r, s) { return (r.did && s.ownDid.has(r.did)) || (r.iph && s.ownIph.has(r.iph)) ? 1 : 0; }
function botOfRow(r) {
  const org = String(r.org || '');
  // main, 2026-12-13 13:45: a missing network name is not a bot signal; only a crawler UA or a hosting network is
  if (CRAWLUA.test(String(r.ua || ''))) return 1;
  if (strangeUa(r.ua)) return 1;
  if (org && BOT_ORG_FIRST.test(org)) return 1;
  if (org && CONSUMER_ORG.test(org)) return 0;
  return (org && TAP_HOSTORG.test(org)) ? 1 : 0;
}
async function enqueueAlerts(env) {
  const openAlerts = await env.DB.prepare('SELECT id, ts, line FROM alerts WHERE msg IS NULL ORDER BY id ASC LIMIT 50').all();
  for (const x of (openAlerts.results || [])) {
    const claim = await env.DB.prepare('UPDATE alerts SET msg = -2 WHERE id = ? AND msg IS NULL').bind(x.id).run();
    if (!(claim.meta && claim.meta.changes)) continue;        // another pass already took it
    if (/·\s*بوت\s*$/.test(String(x.line || ''))) {           // main, 2026-12-13 13:45: bots are log only
      await env.DB.prepare('UPDATE alerts SET msg = -1 WHERE id = ?').bind(x.id).run();
      continue;
    }
    const m = await env.DB.prepare('INSERT INTO msgs (ts, body, n, sent) VALUES (?,?,?,0)').bind(x.ts, x.line, 1).run();
    await env.DB.prepare('UPDATE alerts SET msg = ? WHERE id = ?').bind((m.meta && m.meta.last_row_id) || 0, x.id).run();
  }
}

async function alertTapNow(env, r, force) {
  try {
    await alertInit(env);
    const sets = await ownSkipSets(env);
    if (!force && isOursRow(r, sets)) return false;
    const isOwn = ownOfRow(r, sets), isBot = botOfRow(r);
    const line = tapLine(r, isOwn, isBot);
    // the cron scan can reach a tap before this delayed read does. If it did, replace its line with the
    // better one (placement and device now known) and correct the message while it is still unsent.
    const already = await env.DB.prepare('SELECT id, msg, line FROM alerts WHERE rid = ?').bind(r.id).first();
    if (already) {
      if (already.line !== line) {
        await env.DB.prepare('UPDATE alerts SET line = ?, payload = ? WHERE id = ?')
          .bind(line, JSON.stringify({ id: r.id, kind: 'tap', path: r.path, sub: r.sub || '', own: isOwn, bot: isBot, ts: r.ts }), already.id).run();
        if (already.msg && already.msg > 0) {
          await env.DB.prepare('UPDATE msgs SET body = ? WHERE id = ? AND sent = 0').bind(line, already.msg).run();
        }
      }
      return true;
    }
    const ins = await env.DB.prepare('INSERT INTO alerts (rid, ts, did, iph, line, payload, own, msg) SELECT ?,?,?,?,?,?,?,? WHERE NOT EXISTS (SELECT 1 FROM alerts WHERE rid = ?)')
      .bind(r.id, r.ts, r.did || '', r.iph || '', line, JSON.stringify({ id: r.id, kind: 'tap', path: r.path, sub: r.sub || '', own: isOwn, bot: isBot, ts: r.ts }), isOwn, isBot ? -1 : null, r.id).run();
    if (!(ins.meta && ins.meta.changes)) return false;
    if (isBot) return true;                                   // main, 2026-12-13 13:45: logged, not messaged
    await enqueueAlerts(env);
    return true;
  } catch (e) { return false; }
}

/* --- instant visit alerts ------------------------------------------------------
   2026-12-13 23:55, main relaying Kareem: a real visit is announced the moment it lands - country, page,
   referrer, device, time - with no sixty-second settle and no reading time. One alert per visit: the
   same device again inside thirty minutes is the same session and stays silent. A bot is logged only. */
function visitLine(r, own, bot) {
  const bits = [cty(r.country), pageAr(r.path), 'من ' + srcAr(r.ref),
    r.device === 'mobile' ? 'موبايل' : 'كمبيوتر', tmAr(r.ts)];
  return bits.join(' · ') + (own ? ' · يمكن جهازك' : '') + (bot ? ' · بوت' : '');
}
async function alertVisitNow(env, r) {
  try {
    await alertInit(env);
    const sets = await ownSkipSets(env);
    Object.assign(sets, await crawlerSets(env));
    if (isOursRow(r, sets)) return false;
    const isOwn = ownOfRow(r, sets), isBot = classifyRow(r, sets) === 'bot';
    // 2026-12-17 03:25, main relaying Kareem: every page a visitor opens is announced, not only the
    // first page of the session. The window is per device per page now: the same page again inside
    // thirty minutes is the same visit and stays silent, a different page speaks on its own.
    const pageKey = '%"path":' + JSON.stringify(String(r.path || '')) + '%';
    const prev = await env.DB.prepare('SELECT id FROM alerts WHERE ts > ? AND ((did != \'\' AND did = ?) OR (iph != \'\' AND iph = ?)) AND payload LIKE ? LIMIT 1')
      .bind(r.ts - 1800000, r.did || '', r.iph || '', pageKey).first();
    if (prev) return false;
    // main, 2026-12-15 20:09: two hits on the same page from different devices within three seconds are one
    // automated pair, not two visitors. The first one alerts; the second is logged and never messaged.
    const twin = await env.DB.prepare('SELECT id FROM alerts WHERE ts BETWEEN ? AND ? AND payload LIKE ? LIMIT 1')
      .bind(r.ts - 3000, r.ts + 3000, '%"path":' + JSON.stringify(String(r.path || '')) + '%').first();
    if (twin) return false;
    const line = visitLine(r, isOwn, isBot);
    const ins = await env.DB.prepare('INSERT INTO alerts (rid, ts, did, iph, line, payload, own, msg) SELECT ?,?,?,?,?,?,?,? WHERE NOT EXISTS (SELECT 1 FROM alerts WHERE rid = ?)')
      .bind(r.id, r.ts, r.did || '', r.iph || '', line, JSON.stringify({ id: r.id, kind: 'pv', path: r.path, own: isOwn, bot: isBot, ts: r.ts }), isOwn, isBot ? -1 : null, r.id).run();
    if (!(ins.meta && ins.meta.changes)) return false;
    if (isBot) return true;
    // two hits that arrive together race past the check above (both read before either wrote), so settle
    // it after the insert: the lowest id for this page in the window is the one that speaks.
    const mine = (ins.meta && ins.meta.last_row_id) || 0;
    const first = await env.DB.prepare('SELECT id FROM alerts WHERE ts BETWEEN ? AND ? AND payload LIKE ? ORDER BY id ASC LIMIT 1')
      .bind(r.ts - 3000, r.ts + 3000, '%"path":' + JSON.stringify(String(r.path || '')) + '%').first();
    if (first && first.id && mine && first.id !== mine) {
      const victim = await env.DB.prepare('SELECT msg FROM alerts WHERE id = ?').bind(mine).first();
      await env.DB.prepare('UPDATE alerts SET msg = -1 WHERE id = ?').bind(mine).run();
      if (victim && victim.msg && victim.msg > 0) {
        await env.DB.prepare('DELETE FROM msgs WHERE id = ? AND sent = 0').bind(victim.msg).run();
      }
      return false;
    }
    await enqueueAlerts(env);
    return true;
  } catch (e) { return false; }
}

async function alertInit(env) {
  await env.DB.prepare('CREATE TABLE IF NOT EXISTS kv (k TEXT PRIMARY KEY, v TEXT)').run();
  await env.DB.prepare('CREATE TABLE IF NOT EXISTS alerts (id INTEGER PRIMARY KEY AUTOINCREMENT, rid INTEGER, ts INTEGER NOT NULL, did TEXT, iph TEXT, line TEXT, payload TEXT, own INTEGER, msg INTEGER)').run();
  await env.DB.prepare('CREATE TABLE IF NOT EXISTS msgs (id INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER NOT NULL, body TEXT, n INTEGER, sent INTEGER DEFAULT 0)').run();
  await env.DB.prepare('CREATE TABLE IF NOT EXISTS sess (id INTEGER PRIMARY KEY AUTOINCREMENT, did TEXT, first_ts INTEGER, last_ts INTEGER, ids TEXT, alerted INTEGER DEFAULT 0)').run();
  // the session alert needs this column; add it here so every tick can heal an old table
  try { await env.DB.prepare('ALTER TABLE hits ADD COLUMN settled INTEGER').run(); } catch (e) { }
  /* 2026-12-17 12:20, Kareem "شوف حل": D1 bills rows READ, and every hot query was scanning a whole
     table (alerts, msgs, sess, hits) once per cron tick and once per pageview. These indexes turn each
     of those scans into a range lookup. Done once, guarded by kv idx:v1, so it costs one kv read a call
     and never a DDL storm. No query text, no classification and no page behaviour changes. */
  try {
    if (!(await kvGet(env, 'idx:v1', 0))) {
      for (const ddl of [
        'CREATE INDEX IF NOT EXISTS hits_ts ON hits(ts)',
        'CREATE INDEX IF NOT EXISTS hits_vid ON hits(vid, kind)',
        'CREATE INDEX IF NOT EXISTS hits_iph ON hits(iph, kind, path, ts)',
        'CREATE INDEX IF NOT EXISTS hits_kind_ts ON hits(kind, ts)',
        'CREATE INDEX IF NOT EXISTS alerts_msg ON alerts(msg, id)',
        'CREATE INDEX IF NOT EXISTS alerts_rid ON alerts(rid)',
        'CREATE INDEX IF NOT EXISTS alerts_ts ON alerts(ts)',
        'CREATE INDEX IF NOT EXISTS msgs_sent ON msgs(sent, id)',
        'CREATE INDEX IF NOT EXISTS sess_last ON sess(last_ts)',
        'CREATE INDEX IF NOT EXISTS sess_open ON sess(alerted, did, last_ts)'
      ]) { try { await env.DB.prepare(ddl).run(); } catch (e) { } }
      await kvPut(env, 'idx:v1', 1);
    }
  } catch (e) { }
}
async function alertScan(env) {
  await alertInit(env);
  await env.DB.prepare('CREATE TABLE IF NOT EXISTS sess (id INTEGER PRIMARY KEY AUTOINCREMENT, did TEXT, first_ts INTEGER, last_ts INTEGER, ids TEXT, alerted INTEGER DEFAULT 0)').run();
  const beat = { ts: Date.now(), last: 0, queued: 0, fresh: 0, skipped: 0, sess: 0 };
  const lastRaw = await kvGet(env, 'alert:last', null);
  const mx = await env.DB.prepare('SELECT COALESCE(MAX(id),0) AS m FROM hits').first();
  const maxId = (mx && mx.m) || 0;
  if (lastRaw === null) {                       // first run: never replay history
    await kvPut(env, 'alert:last', maxId);
    beat.last = maxId;
    await kvPut(env, 'alert:beat', beat);
    return beat;
  }
  let last = Number(lastRaw) || 0;
  let rows = [];
  if (last < maxId) {
    const q = await env.DB.prepare('SELECT id, ts, kind, path, country, device, ref, sec, scrolled, org, ua, did, iph, ex FROM hits WHERE id > ? ORDER BY id ASC LIMIT 400').bind(last).all();
    rows = q.results || [];
  }
  const own = await kvGet(env, 'own', { did: [], iph: [] });      // Kareem's devices: still alert, labelled
  const skip = await kvGet(env, 'skip', { did: [], iph: [] });    // ewdme/noga browsers: never alert
  const ownDid = new Set(own.did || []), ownIph = new Set(own.iph || []);
  const skipDid = new Set(skip.did || []), skipIph = new Set(skip.iph || []);
  const fresh = [];
  const SESSION_GAP = 1800000;   // thirty minutes: the usual session timeout
  const scanSets = { skipDid: skipDid, skipIph: skipIph, ownDid: ownDid, ownIph: ownIph };
  Object.assign(scanSets, await crawlerSets(env));
  const isOurs = r => classifyRow(r, scanSets) === 'skip';
  const botOf = r => (classifyRow(r, scanSets) === 'bot' ? 1 : 0);
  function ownOf(r) { return (r.did && ownDid.has(r.did)) || (r.iph && ownIph.has(r.iph)) ? 1 : 0; }

  // 2026-12-13 12:13, main relaying Kareem: the alert must report the whole session's visible time,
  // not the first pageview's snapshot. Pageviews from one device less than thirty minutes apart are
  // one session; the alert waits until every row of the session carries its final dwell (the
  // pagehide/visibility beacon sets hits.settled), then sends one line with the total and the pages
  // in order. A tap is a click and still alerts at once.
  for (const r of rows) {
    last = r.id;
    if (r.kind !== 'pv' && r.kind !== 'tap') { beat.skipped++; continue; }
    if (isOurs(r)) { beat.skipped++; continue; }
    if (r.kind === 'tap') {
      const isOwn = ownOf(r), isBot = botOf(r);
      const line = tapLine(r, isOwn, isBot);
      const ins = await env.DB.prepare('INSERT INTO alerts (rid, ts, did, iph, line, payload, own, msg) SELECT ?,?,?,?,?,?,?,NULL WHERE NOT EXISTS (SELECT 1 FROM alerts WHERE rid = ?)')
        .bind(r.id, r.ts, r.did || '', r.iph || '', line, JSON.stringify({ id: r.id, kind: 'tap', path: r.path, sub: r.sub || '', own: isOwn, bot: isBot, ts: r.ts }), isOwn, r.id).run();
      if (ins.meta && ins.meta.changes) fresh.push({ id: ins.meta.last_row_id || 0, ts: r.ts, line: line });
      continue;
    }
    const key = r.did || r.iph || ('row' + r.id);
    const open = await env.DB.prepare('SELECT id, ids, last_ts FROM sess WHERE alerted = 0 AND did = ? AND last_ts >= ? ORDER BY id DESC LIMIT 1').bind(key, r.ts - SESSION_GAP).first();
    if (open) {
      const ids = String(open.ids || '').split(',').filter(Boolean);
      ids.push(String(r.id));
      await env.DB.prepare('UPDATE sess SET ids = ?, last_ts = ? WHERE id = ?').bind(ids.join(','), r.ts, open.id).run();
    } else {
      await env.DB.prepare('INSERT INTO sess (did, first_ts, last_ts, ids, alerted) VALUES (?,?,?,?,0)').bind(key, r.ts, r.ts, String(r.id)).run();
    }
  }
  beat.last = last;
  await kvPut(env, 'alert:last', last);

  // sessions that can be called: last pageview at least a minute old. Rows whose dwell has not
  // landed yet are given up to ten minutes, then the known seconds are used as they stand.
  const now = Date.now();
  // 2026-12-13 23:55, main relaying Kareem: the alert goes out the moment a visit lands (alertVisitNow in
  // the /hit path), so the scan no longer emits session lines and never waits for a dwell reading.
  const due = { results: [] };
  for (const sx of (due.results || [])) {
    const ids = String(sx.ids || '').split(',').map(x => parseInt(x, 10)).filter(x => x > 0);
    if (!ids.length) { await env.DB.prepare('UPDATE sess SET alerted = 1 WHERE id = ?').bind(sx.id).run(); continue; }
    const q = await env.DB.prepare('SELECT id, ts, kind, path, country, device, ref, sec, scrolled, settled, org, ua, did, iph, ex FROM hits WHERE id IN (' + ids.map(() => '?').join(',') + ') ORDER BY ts ASC').bind(...ids).all();
    const list = (q.results || []);
    if (!list.length) { await env.DB.prepare('UPDATE sess SET alerted = 1 WHERE id = ?').bind(sx.id).run(); continue; }
    const settled = list.every(x => x.settled === 1);
    if (!settled && (now - sx.last_ts) < 600000) continue;      // a slow beacon still gets ten minutes
    const total = list.reduce((a, x) => a + (x.sec == null ? 0 : Number(x.sec)), 0);
    const pages = [];
    for (const x of list) { const p = pageAr(x.path); if (pages[pages.length - 1] !== p) pages.push(p); }
    const first = list[0];
    const anyScroll = list.some(x => x.scrolled === 1);
    const direct = !String(first.ref || '').trim();
    // a browser that never reported a dwell leaves us nothing to judge: the line goes out with the
    // seconds left out rather than a made-up zero, and the dwell gate does not apply to it
    const hasReading = list.some(x => x.sec !== null && x.sec !== undefined);
    const gated = hasReading && ((total <= 1) || (direct && total < 3 && !anyScroll));
    if (gated) { beat.skipped++; await env.DB.prepare('UPDATE sess SET alerted = 1 WHERE id = ?').bind(sx.id).run(); continue; }
    const isOwn = list.some(x => ownOf(x)) ? 1 : 0;
    const isBot = list.some(x => botOf(x)) ? 1 : 0;
    const bits = [cty(first.country), pages.join(' → '), 'من ' + srcAr(first.ref), first.device === 'mobile' ? 'موبايل' : 'كمبيوتر'];
    if (hasReading) bits.push(durAr(total));
    bits.push(tmAr(first.ts));
    const line = bits.join(' · ') + (isOwn ? ' · يمكن جهازك' : '') + (isBot ? ' · بوت' : '');
    const payload = { ids: ids, total: total, pages: pages, country: first.country, device: first.device, ref: first.ref, own: isOwn, bot: isBot, ts: first.ts };
    const ins = await env.DB.prepare('INSERT INTO alerts (rid, ts, did, iph, line, payload, own, msg) VALUES (?,?,?,?,?,?,?,NULL)')
      .bind(first.id, first.ts, first.did || '', first.iph || '', line, JSON.stringify(payload), isOwn).run();
    await env.DB.prepare('UPDATE sess SET alerted = 1 WHERE id = ?').bind(sx.id).run();
    fresh.push({ id: (ins.meta && ins.meta.last_row_id) || 0, ts: first.ts, line: line });
    beat.sess++;
  }
  await env.DB.prepare('DELETE FROM sess WHERE last_ts < ?').bind(now - 86400000).run();

  // 2026-12-13 00:14, main relaying Kareem: no batching. Every alert row becomes its own message,
  // in the order the rows were written (oldest first, newest last).
  await enqueueAlerts(env);
  const sentNow = await tgFlush(env);
  const pend = await env.DB.prepare('SELECT COUNT(*) AS c FROM msgs WHERE sent = 0').first();
  beat.queued = (pend && pend.c) || 0;
  beat.fresh = fresh.length;
  beat.sent = sentNow;
  beat.tg = (env.TG_TOKEN && env.TG_CHAT) ? 1 : 0;
  await kvPut(env, 'alert:beat', beat);
  return beat;
}

async function tgSend(env, text) {
  const tok = env.TG_TOKEN, chat = env.TG_CHAT;
  if (!tok || !chat) return false;
  try {
    const r = await fetch('https://api.telegram.org/bot' + tok + '/sendMessage', {
      method: 'POST', headers: { 'content-type': 'application/json' },
      body: JSON.stringify({ chat_id: chat, text: text, disable_web_page_preview: true })
    });
    const d = await r.json().catch(() => ({}));
    return !!(d && d.ok);
  } catch (e) { return false; }
}
async function tgFlush(env) {
  if (!env.TG_TOKEN || !env.TG_CHAT) return 0;
  const q = await env.DB.prepare('SELECT id, body FROM msgs WHERE sent = 0 ORDER BY id ASC LIMIT 5').all();
  let n = 0;
  for (const m of (q.results || [])) {
    const ok = await tgSend(env, m.body);
    if (!ok) break;
    await env.DB.prepare('UPDATE msgs SET sent = 1 WHERE id = ?').bind(m.id).run();
    n++;
  }
  return n;
}

async function pendingList(env) {
  await alertInit(env);
  const q = await env.DB.prepare('SELECT id, ts, body, n FROM msgs WHERE sent = 0 ORDER BY id ASC LIMIT 50').all();
  const beat = await kvGet(env, 'alert:beat', null);
  return j({ count: (q.results || []).length, msgs: q.results || [], beat: beat });
}
async function ackMsgs(req, env) {
  await alertInit(env);
  let b = {};
  try { b = await req.json(); } catch (e) { return j({ ok: false }, 400); }
  const ids = (b.ack || []).map(x => parseInt(x, 10)).filter(x => x > 0);
  if (!ids.length) return j({ ok: false, error: 'no ids' }, 400);
  await env.DB.prepare('UPDATE msgs SET sent = 1 WHERE id IN (' + ids.map(() => '?').join(',') + ')').bind(...ids).run();
  return j({ ok: true, acked: ids.length });
}
async function heartbeat(env) {
  await alertInit(env);
  const beat = await kvGet(env, 'alert:beat', null);
  const pend = await env.DB.prepare('SELECT COUNT(*) AS c FROM msgs WHERE sent = 0').first();
  const lastMsgs = await env.DB.prepare('SELECT id, ts, body, n, sent FROM msgs ORDER BY id DESC LIMIT 12').all();
  const lastAlerts = await env.DB.prepare('SELECT id, ts, line, own FROM alerts ORDER BY id DESC LIMIT 12').all();
  const ago = beat && beat.ts ? Math.round((Date.now() - beat.ts) / 1000) : null;
  const esc = t => String(t == null ? '' : t).replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
  const rowsHtml = (lastMsgs.results || []).map(m => '<tr><td>' + esc(m.id) + '</td><td>' + esc(tmAr(m.ts)) + '</td><td>' + (m.sent ? 'اتبعت' : 'مستنية') + '</td><td>' + esc(m.body).replace(/\n/g, '<br>') + '</td></tr>').join('');
  const alertsHtml = (lastAlerts.results || []).map(a => '<tr><td>' + esc(a.id) + '</td><td>' + esc(tmAr(a.ts)) + '</td><td>' + esc(a.line) + '</td></tr>').join('');
  const html = '<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>نبض التنبيهات</title>'
    + '<style>body{font:15px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,Arial;background:#0d1117;color:#e6edf3;margin:0;padding:16px}table{border-collapse:collapse;width:100%;margin:8px 0 18px}td,th{border-bottom:1px solid #21262d;padding:6px;text-align:right;vertical-align:top}h1{font-size:1.2rem;margin:0 0 4px}h2{font-size:1rem;margin:18px 0 4px;color:#9da7b3}.big{font-size:1.6rem;font-weight:800}</style></head><body>'
    + '<h1>نبض التنبيهات</h1>'
    + '<div>آخر فحص للكرون: <b>' + (beat && beat.ts ? tmAr(beat.ts) : 'لسه ما اشتغلش') + '</b>' + (ago === null ? '' : ' (من ' + ARD(ago) + ' ثانية)') + '</div>'
    + '<div>آخر صف اتقرأ: ' + esc(beat && beat.last) + ' · مستنية الإرسال: <span class="big">' + ARD((pend && pend.c) || 0) + '</span></div>'
    + '<h2>آخر الرسائل</h2><table><tr><th>#</th><th>الوقت</th><th>الحالة</th><th>النص</th></tr>' + rowsHtml + '</table>'
    + '<h2>آخر التنبيهات المسجلة</h2><table><tr><th>#</th><th>الوقت</th><th>السطر</th></tr>' + alertsHtml + '</table>'
    + '</body></html>';
  return new Response(html, { headers: { 'content-type': 'text/html;charset=utf-8', 'cache-control': 'no-store', 'x-robots-tag': 'noindex' } });
}

/* 2026-12-17 13:19: the cron's scan rejects while D1 refuses reads, and an unhandled rejection in
   waitUntil is reported as scriptThrewException once a minute - noise that hides a real fault.
   The scan does nothing useful today anyway; the visit path does not depend on it. */
/* 2026-12-17 14:00 (main): the minute scan read the alert queue every minute, all day, for a queue the
   sheet path has already replaced - 207k rows read today on its own. It does nothing now, so it costs
   nothing. The sheet is the source of truth and the watcher announces from it. */
export default { async scheduled(event, env, ctx) { },
  async fetch(req, env, ctx) {
  try { return await handle(req, env, ctx); }
  catch (e) { return new Response(JSON.stringify({ ok: false, error: 'server_error', detail: String((e && e.message) || e).slice(0, 300) }), { status: 500, headers: { 'content-type': 'application/json' } }); }
} };
