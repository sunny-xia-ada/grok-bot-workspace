// yidan-outfit-feedback: one function.
//   POST   /api/click               (user key)   store one adopt/swap click as pending/<click_id>.json (private Blob)
//   GET    /api/admin/list          (admin key)  ?status=pending (default) | synced
//   POST   /api/admin/mark-synced   (admin key)  {ids:[click_id,...]}  pending -> synced
//   DELETE /api/admin/delete?id=    (admin key)  remove a click (pending + synced copy)
//   POST   /api/photo               (user key)   outfit photos: image/jpeg part (x-click-id, x-idx) then JSON finalize -> pending/<click_id>.json (action=photo)
//   GET    /api/admin/photo?id=&idx= (admin key) stream one stored photo
//   GET    /api/health
import { put, get, list, del } from '@vercel/blob';
import { createHash, timingSafeEqual } from 'node:crypto';
import ALLOW, { POOLS, CLOSET } from './_allow.js';

const ACCESS = 'private';
const ORIGIN = 'https://sunny-xia-ada.github.io';
const ID_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const TS_RE = /^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d{1,6})?[+-]\d\d:\d\d$/;
const ACTIONS = ['adopt', 'swap'];
const S_RE = /^(R-\d{8}-\d{2})-S(\d{1,3})-([0-9a-f]{6})$/;
function fnv(str) { let h = 2166136261; for (let i = 0; i < str.length; i++) { h ^= str.charCodeAt(i); h = Math.imul(h, 16777619) >>> 0; } return ('00000000' + h.toString(16)).slice(-8); }
// Resolve a rec_id to {event_id,event_name,date,items,...}. Known primary/alternative ids come from ALLOW (client items ignored).
// Shuffled ids '<primary>-S<n>-<hash>' are accepted only if the base is a known PRIMARY rec, every item is in that event’s pool
// (exactly 1 top + 1 bottom, OR exactly 1 party dress (slot d) with no top/bottom; <=1 outer/bag/shoes) and the hash matches the items.
function resolveRec(id, itemsStr) {
  if (Object.prototype.hasOwnProperty.call(ALLOW, id)) return ALLOW[id];
  const m = S_RE.exec(id); if (!m) return null;
  const base = Object.prototype.hasOwnProperty.call(ALLOW, m[1]) ? ALLOW[m[1]] : null;
  if (!base || base.role !== 'primary' || !POOLS[base.event_id]) return null;
  const pool = POOLS[base.event_id];
  const ids = String(itemsStr || '').split(';').map((x) => x.trim());
  if (ids.length < 1 || ids.length > 5 || new Set(ids).size !== ids.length) return null;
  const cnt = { t: 0, b: 0, o: 0, g: 0, s: 0, d: 0 };
  for (const i of ids) { if (!Object.prototype.hasOwnProperty.call(pool, i)) return null; cnt[pool[i]]++; }
  const core = (cnt.t === 1 && cnt.b === 1 && cnt.d === 0) || (cnt.d === 1 && cnt.t === 0 && cnt.b === 0);
  if (!core || cnt.o > 1 || cnt.g > 1 || cnt.s > 1) return null;
  if (fnv(ids.slice().sort().join(';')).slice(0, 6) !== m[3]) return null;
  return { event_id: base.event_id, event_name: base.event_name, date: base.date, items: ids.join(';'), role: 'shuffled', alt_of: m[1] };
}
const SOURCES = ['wardrobe-page', 'test'];
const OCC = ['Power Jazz', 'Jazz Funk', 'Hip-hop', ' choreography', 'K-pop', 'Heels', ' everyday', ' other'];
const MAXPHOTOS = 6, MAXBYTES = 3.5e6, MINBYTES = 1024;
const PHOTO_ID_RE = /^(?:(R-\d{8}-\d{2})-P-([0-9a-f]{6})|P-(\d{8})-([0-9a-f]{6}))$/;
const ITEM_ID_RE = /^[A-Z]-\d{3,6}$/;
const OUTFIT_REC_RE = /^(R-\d{8}-\d{2})(?:-A\d+)?(?:-S\d{1,3}-[0-9a-f]{6})?$/;
// Optional swap fields on photo finalize (absent on older clients = no-op).
function parseSwapSide(s) {
  const raw = String(s || '').trim();
  if (!raw) return [];
  const parts = raw.split(';').map((x) => x.trim()).filter(Boolean);
  if (parts.length > 8) return null;
  return parts;
}
function parseSwaps(b, outfitItems) {
  const out = parseSwapSide(b.swapped_out);
  const inn = parseSwapSide(b.swapped_in);
  if (out === null || inn === null) return { error: 'bad swaps' };
  if (!out.length && !inn.length) return { swapped_out: '', swapped_in: '' };
  if (out.length !== inn.length) return { error: 'swap length mismatch' };
  const set = new Set(String(outfitItems || '').split(';').map((x) => x.trim()).filter(Boolean));
  for (const id of out) {
    if (!ITEM_ID_RE.test(id) || id.startsWith('P-') || (set.size && !set.has(id))) return { error: 'bad swapped_out' };
  }
  const closet = new Set(Array.isArray(CLOSET) ? CLOSET : []);
  for (const id of inn) {
    if (id === 'not_in_closet') continue;
    if (!ITEM_ID_RE.test(id) || id.startsWith('P-') || (closet.size && !closet.has(id))) return { error: 'bad swapped_in' };
  }
  return { swapped_out: out.join(';'), swapped_in: inn.join(';') };
}


const sha = (s) => createHash('sha256').update(String(s)).digest();
const same = (a, b) => !!a && !!b && timingSafeEqual(sha(a), sha(b));
const clip = (v, n) => String(v ?? '').replace(/[\u0000-\u001f\u007f]/g, ' ').trim().slice(0, n);

// ---- tiny in-memory rate limiter (per warm instance; best effort) ----
const hits = new Map();
function limited(bucket, max, windowMs) {
  const now = Date.now(); const arr = (hits.get(bucket) || []).filter((t) => now - t < windowMs);
  arr.push(now); hits.set(bucket, arr);
  if (hits.size > 5000) for (const [k, v] of hits) if (!v.length || now - v[v.length - 1] > 3600e3) hits.delete(k);
  return arr.length > max;
}

function corsHeaders(request) {
  if (request.headers.get('origin') !== ORIGIN) return {};
  return { 'access-control-allow-origin': ORIGIN, vary: 'Origin', 'access-control-allow-headers': 'content-type, x-key, x-click-id, x-idx', 'access-control-allow-methods': 'POST, OPTIONS', 'access-control-max-age': '86400' };
}
const json = (obj, status = 200, extra = {}) =>
  new Response(JSON.stringify(obj), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', ...extra } });

async function readJson(pathname) {
  const r = await get(pathname, { access: ACCESS, useCache: false });
  if (!r || r.statusCode !== 200) return null;
  return JSON.parse(await new Response(r.stream).text());
}
async function listAll(prefix) {
  const out = []; let cursor;
  do { const r = await list({ prefix, cursor, limit: 1000 }); out.push(...r.blobs); cursor = r.hasMore ? r.cursor : undefined; } while (cursor);
  return out;
}
async function readMany(blobs) {
  const out = [];
  for (let i = 0; i < blobs.length; i += 20) {
    const part = await Promise.all(blobs.slice(i, i + 20).map((b) => readJson(b.pathname).catch(() => null)));
    out.push(...part.filter(Boolean));
  }
  return out;
}
const ip = (request) => (request.headers.get('x-forwarded-for') || request.headers.get('x-real-ip') || 'unknown').split(',')[0].trim();

// ---------------- POST /api/click ----------------
async function click(request, cors) {
  if (request.method !== 'POST') return json({ ok: false, error: 'method not allowed' }, 405, cors);
  const who = ip(request);
  if (limited('click:' + who, 60, 60e3)) return json({ ok: false, error: 'rate limited' }, 429, { ...cors, 'retry-after': '60' });
  const key = request.headers.get('x-key') || '';
  if (!same(key, process.env.APP_KEY)) {
    if (limited('fail:' + who, 20, 600e3)) return json({ ok: false, error: 'rate limited' }, 429, { ...cors, 'retry-after': '600' });
    return json({ ok: false, error: 'unauthorized' }, 401, cors);
  }
  if (limited('key-hour', 300, 3600e3)) return json({ ok: false, error: 'rate limited' }, 429, { ...cors, 'retry-after': '300' });
  const raw = await request.text();
  if (raw.length > 4096) return json({ ok: false, error: 'too large' }, 413, cors);
  let b; try { b = JSON.parse(raw); } catch { return json({ ok: false, error: 'bad json' }, 400, cors); }
  if (!b || typeof b !== 'object') return json({ ok: false, error: 'bad json' }, 400, cors);
  const bad = (m) => json({ ok: false, error: m }, 400, cors);

  const click_id = String(b.click_id || '').toLowerCase();
  if (!ID_RE.test(click_id)) return bad('bad click_id');
  const action = String(b.action || '');
  if (!ACTIONS.includes(action)) return bad('bad action');
  const rec_id = String(b.rec_id || '');
  const rec = resolveRec(rec_id, b.items);
  if (!rec) return bad('unknown rec_id');
  if (b.event_id && b.event_id !== rec.event_id) return bad('event_id mismatch');
  let replaced = '', replaced_items;
  if (action === 'swap') {
    replaced = String(b.replaced_by_rec_id || '');
    const r2 = resolveRec(replaced, b.replaced_by_items);
    if (!r2 || r2.event_id !== rec.event_id || replaced === rec_id) return bad('bad replaced_by_rec_id');
    if (r2.role === 'shuffled') replaced_items = r2.items;
  }
  const ts = String(b.timestamp_pt || '');
  const t = Date.parse(ts);
  if (!TS_RE.test(ts) || !Number.isFinite(t) || t > Date.now() + 864e5 || t < Date.now() - 45 * 864e5) return bad('bad timestamp_pt');
  const source = String(b.source || 'wardrobe-page');
  if (!SOURCES.includes(source)) return bad('bad source');

  const row = {
    click_id, timestamp_pt: ts, date: rec.date, event_id: rec.event_id, event_name: rec.event_name, rec_id, action,
    replaced_by_rec_id: replaced, items: rec.items, source, device: clip(b.device, 60), page_version: clip(b.page_version, 24),
    received_at: new Date().toISOString(),
  };
  if (replaced_items) row.replaced_by_items = replaced_items; // only for shuffled replacements; lets the sync script resolve the new rec
  const done = await list({ prefix: `synced/${click_id}.json`, limit: 1 });
  if (done.blobs.length) return json({ ok: true, click_id, duplicate: true }, 200, cors);
  try {
    await put(`pending/${click_id}.json`, JSON.stringify(row), { access: ACCESS, allowOverwrite: false, addRandomSuffix: false, contentType: 'application/json', cacheControlMaxAge: 60 });
  } catch (e) {
    if (/already exists/i.test(String(e && e.message))) return json({ ok: true, click_id, duplicate: true }, 200, cors);
    throw e;
  }
  return json({ ok: true, click_id }, 200, cors);
}

// ---------------- POST /api/photo ----------------
// Two request kinds, both with the user key:
//   image/jpeg  headers x-click-id (uuid), x-idx (1..6)  -> photos/<click_id>/<idx>.jpg (idempotent overwrite, private Blob)
//   application/json {click_id, photo_count, rec_id, event_id?, occasion?, note?, timestamp_pt, device, page_version, source, outfit_rec_id?, swapped_out?, swapped_in?}
//        -> verifies all photos 1..photo_count are stored, then writes pending/<click_id>.json (action=photo). Sync only ever sees finalized rows.
async function photo(request, cors) {
  if (request.method !== 'POST') return json({ ok: false, error: 'method not allowed' }, 405, cors);
  const who = ip(request);
  if (limited('photo:' + who, 80, 60e3)) return json({ ok: false, error: 'rate limited' }, 429, { ...cors, 'retry-after': '60' });
  const key = request.headers.get('x-key') || '';
  if (!same(key, process.env.APP_KEY)) {
    if (limited('fail:' + who, 20, 600e3)) return json({ ok: false, error: 'rate limited' }, 429, { ...cors, 'retry-after': '600' });
    return json({ ok: false, error: 'unauthorized' }, 401, cors);
  }
  const bad = (m, st = 400) => json({ ok: false, error: m }, st, cors);
  const ctype = (request.headers.get('content-type') || '').split(';')[0].trim().toLowerCase();
  if (ctype === 'image/jpeg') {
    if (limited('photo-hour', 400, 3600e3)) return json({ ok: false, error: 'rate limited' }, 429, { ...cors, 'retry-after': '300' });
    const id = String(request.headers.get('x-click-id') || '').toLowerCase();
    const idx = Number(request.headers.get('x-idx'));
    if (!ID_RE.test(id)) return bad('bad click_id');
    if (!Number.isInteger(idx) || idx < 1 || idx > MAXPHOTOS) return bad('bad idx');
    const cl = Number(request.headers.get('content-length') || 0);
    if (cl > MAXBYTES) return bad('photo too large', 413);
    const buf = Buffer.from(await request.arrayBuffer());
    if (buf.length > MAXBYTES) return bad('photo too large', 413);
    if (buf.length < MINBYTES) return bad('photo too small');
    if (!(buf[0] === 0xff && buf[1] === 0xd8 && buf[2] === 0xff)) return bad('not a jpeg', 415);
    if ((await list({ prefix: `synced/${id}.json`, limit: 1 })).blobs.length) return json({ ok: true, click_id: id, idx, duplicate: true }, 200, cors);
    await put(`photos/${id}/${idx}.jpg`, buf, { access: ACCESS, allowOverwrite: true, addRandomSuffix: false, contentType: 'image/jpeg', cacheControlMaxAge: 60 });
    return json({ ok: true, click_id: id, idx, bytes: buf.length }, 200, cors);
  }
  if (ctype !== 'application/json') return bad('unsupported content-type', 415);
  const raw = await request.text();
  if (raw.length > 16384) return bad('too large', 413);
  let b; try { b = JSON.parse(raw); } catch { return bad('bad json'); }
  if (!b || typeof b !== 'object') return bad('bad json');
  const click_id = String(b.click_id || '').toLowerCase();
  if (!ID_RE.test(click_id)) return bad('bad click_id');
  const n = Number(b.photo_count);
  if (!Number.isInteger(n) || n < 1 || n > MAXPHOTOS) return bad('bad photo_count');
  const rec_id = String(b.rec_id || '');
  const m = PHOTO_ID_RE.exec(rec_id);
  if (!m) return bad('bad rec_id');
  const short = m[2] || m[4];
  if (short !== click_id.slice(0, 6)) return bad('rec_id does not match click_id');
  let ev = null; // {event_id,event_name,date}
  if (m[1]) { // card: <primary rec_id>-P-<shortid>
    const base = Object.prototype.hasOwnProperty.call(ALLOW, m[1]) ? ALLOW[m[1]] : null;
    if (!base || base.role !== 'primary') return bad('unknown rec_id');
    if (b.event_id && b.event_id !== base.event_id) return bad('event_id mismatch');
    ev = base;
  } else if (b.event_id) { // global + calendar event
    ev = Object.values(ALLOW).find((r) => r.role === 'primary' && r.event_id === b.event_id) || null;
    if (!ev) return bad('unknown event_id');
    if (m[3] !== ev.date.replace(/-/g, '')) return bad('rec_id date mismatch');
  }
  const ts = String(b.timestamp_pt || '');
  const t = Date.parse(ts);
  if (!TS_RE.test(ts) || !Number.isFinite(t) || t > Date.now() + 864e5 || t < Date.now() - 45 * 864e5) return bad('bad timestamp_pt');
  let date, occasion;
  if (ev) { date = ev.date; occasion = ev.event_name; }
  else {
    occasion = String(b.occasion || '');
    if (!OCC.includes(occasion)) return bad('bad occasion');
    date = ts.slice(0, 10);
    if (m[3] !== date.replace(/-/g, '')) return bad('rec_id date mismatch');
  }
  let outfit_rec_id = clip(b.outfit_rec_id, 48);
  let outfitItems = ev ? ev.items : '';
  const photoBase = String(b.rec_id || '').split('-P-')[0];
  if (outfit_rec_id) {
    if (!OUTFIT_REC_RE.test(outfit_rec_id)) return bad('bad outfit_rec_id');
    if (Object.prototype.hasOwnProperty.call(ALLOW, outfit_rec_id)) {
      const alt = ALLOW[outfit_rec_id];
      if (ev && alt.event_id && alt.event_id !== ev.event_id) return bad('outfit_rec_id event mismatch');
      outfitItems = alt.items || outfitItems;
    } else {
      const sm = S_RE.exec(outfit_rec_id);
      if (!sm || sm[1] !== photoBase) return bad('unknown outfit_rec_id');
    }
  } else if (photoBase) {
    outfit_rec_id = photoBase;
  }
  const swaps = parseSwaps(b, outfitItems);
  if (swaps.error) return bad(swaps.error);
  const source = String(b.source || 'wardrobe-page');
  if (!SOURCES.includes(source)) return bad('bad source');
  if ((await list({ prefix: `synced/${click_id}.json`, limit: 1 })).blobs.length) return json({ ok: true, click_id, duplicate: true }, 200, cors);
  const have = new Set((await listAll(`photos/${click_id}/`)).map((x) => Number((/\/(\d)\.jpg$/.exec(x.pathname) || [])[1])));
  const missing = []; for (let i = 1; i <= n; i++) if (!have.has(i)) missing.push(i);
  if (missing.length) return json({ ok: false, error: 'photos missing', missing }, 409, cors);
  const row = {
    click_id, timestamp_pt: ts, date, event_id: ev ? ev.event_id : '', event_name: ev ? ev.event_name : '', rec_id, action: 'photo', replaced_by_rec_id: '', items: '',
    source, device: clip(b.device, 60), page_version: clip(b.page_version, 24), occasion, note: clip(b.note, 300), photo_count: n,
    photos: Array.from({ length: n }, (_, i) => `photos/${click_id}/${i + 1}.jpg`), received_at: new Date().toISOString(),
    outfit_rec_id: outfit_rec_id || '', swapped_out: swaps.swapped_out || '', swapped_in: swaps.swapped_in || '',
  };
  try {
    await put(`pending/${click_id}.json`, JSON.stringify(row), { access: ACCESS, allowOverwrite: false, addRandomSuffix: false, contentType: 'application/json', cacheControlMaxAge: 60 });
  } catch (e) {
    if (/already exists/i.test(String(e && e.message))) return json({ ok: true, click_id, duplicate: true }, 200, cors);
    throw e;
  }
  return json({ ok: true, click_id, photos: n }, 200, cors);
}

// ---------------- admin ----------------
async function admin(request, sub) {
  if (request.headers.get('origin')) return json({ ok: false, error: 'forbidden' }, 403); // admin is box-only, never from a browser
  const who = ip(request);
  const key = request.headers.get('x-admin-key') || '';
  if (!same(key, process.env.ADMIN_KEY)) {
    if (limited('afail:' + who, 10, 600e3)) return json({ ok: false, error: 'rate limited' }, 429);
    return json({ ok: false, error: 'unauthorized' }, 401);
  }
  const url = new URL(request.url); const m = request.method;
  if (sub === 'list' && m === 'GET') {
    const status = url.searchParams.get('status') === 'synced' ? 'synced' : 'pending';
    const rows = (await readMany(await listAll(`${status}/`))).sort((a, b) => String(a.timestamp_pt).localeCompare(String(b.timestamp_pt)) || String(a.click_id).localeCompare(String(b.click_id)));
    return json({ ok: true, status, count: rows.length, clicks: rows });
  }
  if (sub === 'photo' && m === 'GET') {
    const id = (url.searchParams.get('id') || '').toLowerCase(); const idx = Number(url.searchParams.get('idx'));
    if (!ID_RE.test(id) || !Number.isInteger(idx) || idx < 1 || idx > MAXPHOTOS) return json({ ok: false, error: 'bad id/idx' }, 400);
    const r = await get(`photos/${id}/${idx}.jpg`, { access: ACCESS, useCache: false });
    if (!r || r.statusCode !== 200) return json({ ok: false, error: 'not found' }, 404);
    return new Response(r.stream, { status: 200, headers: { 'content-type': 'image/jpeg', 'cache-control': 'no-store' } });
  }
  if (sub === 'mark-synced' && m === 'POST') {
    let b; try { b = JSON.parse(await request.text()); } catch { return json({ ok: false, error: 'bad json' }, 400); }
    const ids = Array.isArray(b.ids) ? b.ids.map((x) => String(x).toLowerCase()) : [];
    if (!ids.length || ids.length > 200 || !ids.every((x) => ID_RE.test(x))) return json({ ok: false, error: 'bad ids' }, 400);
    const res = { synced: [], missing: [] };
    for (const id of ids) {
      const found = (await list({ prefix: `pending/${id}.json`, limit: 1 })).blobs[0];
      if (!found) { res.missing.push(id); continue; }
      const row = await readJson(found.pathname);
      if (row) await put(`synced/${id}.json`, JSON.stringify({ ...row, synced_at: new Date().toISOString() }), { access: ACCESS, allowOverwrite: true, addRandomSuffix: false, contentType: 'application/json' });
      await del(found.url);
      if (b.purge_photos && row && row.action === 'photo') { const ph = await listAll(`photos/${id}/`); if (ph.length) await del(ph.map((x) => x.url)); }
      res.synced.push(id);
    }
    return json({ ok: true, ...res });
  }
  if (sub === 'delete' && m === 'DELETE') {
    const id = (url.searchParams.get('id') || '').toLowerCase();
    if (!ID_RE.test(id)) return json({ ok: false, error: 'bad id' }, 400);
    const blobs = [...(await list({ prefix: `pending/${id}.json`, limit: 1 })).blobs, ...(await list({ prefix: `synced/${id}.json`, limit: 1 })).blobs];
    blobs.push(...(await listAll(`photos/${id}/`)));
    if (blobs.length) await del(blobs.map((x) => x.url));
    return json({ ok: true, id, deleted: blobs.length });
  }
  return json({ ok: false, error: 'not found' }, 404);
}

async function handle(request) {
  const u = new URL(request.url);
  let path = u.pathname.replace(/^\/api\/?/, '').replace(/\/+$/, '');
  if (path === 'admin') path = 'admin/' + (u.searchParams.get('sub') || ''); // vercel.json rewrites /api/admin/:action -> /api/admin?sub=:action
  const cors = corsHeaders(request);
  if (path === 'health') return json({ ok: true });
  if (path === 'click') {
    const o = request.headers.get('origin');
    if (o && o !== ORIGIN) return json({ ok: false, error: 'origin not allowed' }, 403);
    if (request.method === 'OPTIONS') return new Response(null, { status: o === ORIGIN ? 204 : 403, headers: cors });
    return click(request, cors);
  }
  if (path === 'photo') {
    const o = request.headers.get('origin');
    if (o && o !== ORIGIN) return json({ ok: false, error: 'origin not allowed' }, 403);
    if (request.method === 'OPTIONS') return new Response(null, { status: o === ORIGIN ? 204 : 403, headers: cors });
    return photo(request, cors);
  }
  if (path.startsWith('admin/')) return admin(request, path.slice(6));
  return json({ ok: false, error: 'not found' }, 404);
}
const wrap = async (request) => { try { return await handle(request); } catch (e) { console.error(e); return json({ ok: false, error: 'server error' }, 500); } };
export const GET = wrap, POST = wrap, DELETE = wrap, OPTIONS = wrap;
