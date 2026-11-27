// One serverless function for: photo, submit, mine, img, admin, manifest
import { put, get, list, del } from '@vercel/blob';
import { createHash, timingSafeEqual } from 'node:crypto';

const ACCESS = 'private';
const SID_RE = /^[a-f0-9]{16,40}$/;
const CONDITIONS = [' brand new with tags', ' several at full  new', ' light micro use traces', ' has bright show flaws'];
const STATUSES = [' Pending', ' Processed'];
const MAX_PHOTO = 4 * 1024 * 1024; // Vercel function body limit is 4.5MB

const sha = (s) => createHash('sha256').update(String(s)).digest();
const same = (a, b) => !!a && !!b && timingSafeEqual(sha(a), sha(b));
const json = (obj, status = 200, extra = {}) =>
  new Response(JSON.stringify(obj), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', ...extra } });
const bad = (msg, status = 400) => json({ ok: false, error: msg }, status);

function role(request, url) {
  const key = request.headers.get('x-key') || request.headers.get('x-admin-key') || url.searchParams.get('k') || '';
  if (same(key, process.env.ADMIN_KEY)) return 'admin';
  if (same(key, process.env.APP_KEY)) return 'app';
  return null;
}
const clip = (v, n) => String(v ?? '').replace(/[\u0000-\u001f]/g, ' ').trim().slice(0, n);

async function readMeta(pathname) {
  const r = await get(pathname, { access: ACCESS, useCache: false });
  if (!r || r.statusCode !== 200) return null;
  return JSON.parse(await new Response(r.stream).text());
}
async function writeMeta(meta) {
  await put(`submissions/${meta.id}/meta.json`, JSON.stringify(meta), {
    access: ACCESS, allowOverwrite: true, addRandomSuffix: false, contentType: 'application/json', cacheControlMaxAge: 60,
  });
}
async function listAll(prefix) {
  const out = []; let cursor;
  do {
    const r = await list({ prefix, cursor, limit: 1000 });
    out.push(...r.blobs); cursor = r.hasMore ? r.cursor : undefined;
  } while (cursor);
  return out;
}
async function allSubmissions() {
  const blobs = await listAll('submissions/');
  const metas = blobs.filter((b) => b.pathname.endsWith('/meta.json'));
  const photosById = {};
  for (const b of blobs) {
    const m = b.pathname.match(/^submissions\/([a-f0-9]+)\/(photo-\d+\.\w+)$/);
    if (m) (photosById[m[1]] ||= []).push({ pathname: b.pathname, size: b.size });
  }
  const res = await Promise.all(metas.map((b) => readMeta(b.pathname).catch(() => null)));
  return res.filter(Boolean).map((m) => ({ ...m, photos: (photosById[m.id] || []).sort((a, b) => a.pathname.localeCompare(b.pathname, undefined, { numeric: true })) }))
    .sort((a, b) => String(b.created).localeCompare(String(a.created)));
}

async function handle(request) {
  const url = new URL(request.url);
  const op = url.searchParams.get('op') || url.pathname.replace(/^\/api\//, '').replace(/\/+$/, '');
  const method = request.method;

  // ---- manifest (token baked into start_url) ----
  if (op === 'manifest') {
    let k = url.searchParams.get('k') || '';
    if (k && !same(k, process.env.APP_KEY)) return new Response('not found', { status: 404 });
    if (!k) { // fallback: key cookie set by an earlier visit to /k/<key>/ in this browser
      const c = (request.headers.get('cookie') || '').match(/(?:^|;\s*)yr_k=([A-Za-z0-9_-]+)/);
      if (c && same(c[1], process.env.APP_KEY)) k = c[1];
    }
    console.log('manifest', k ? 'keyed' : 'NO KEY', (request.headers.get('user-agent') || '').slice(0, 120));
    const start = k ? `/k/${k}/` : '/'; // token baked into start_url so the installed app keeps it
    return new Response(JSON.stringify({
      id: start, name: ' Yidan’s resale', short_name: ' resale', description: ' photograph an item you want to sell,  send give resale help hand',
      lang: 'en', dir: 'ltr', start_url: start, scope: '/', display: 'standalone', orientation: 'portrait',
      background_color: '#fff7f4', theme_color: '#fde2e8', categories: ['shopping', 'lifestyle'],
      icons: [
        { src: '/icon-192.png?v=3', sizes: '192x192', type: 'image/png', purpose: 'any' },
        { src: '/icon-512.png?v=3', sizes: '512x512', type: 'image/png', purpose: 'any' },
        { src: '/icon-maskable-512.png?v=3', sizes: '512x512', type: 'image/png', purpose: 'maskable' },
      ],
    }), { headers: { 'content-type': 'application/manifest+json; charset=utf-8', 'cache-control': 'no-store' } });
  }

  const who = role(request, url);
  if (!who) { console.warn('401', method, op, (request.headers.get('user-agent') || '').slice(0, 120)); return bad('unauthorized', 401); }

  // ---- upload one compressed photo ----
  if (op === 'photo' && method === 'POST') {
    const sid = request.headers.get('x-sid') || '';
    const idx = parseInt(request.headers.get('x-idx') || '', 10);
    if (!SID_RE.test(sid)) return bad('bad sid');
    if (!(idx >= 1 && idx <= 12)) return bad('bad idx');
    const ct = (request.headers.get('content-type') || '').split(';')[0].trim().toLowerCase();
    if (!['image/jpeg', 'image/png', 'image/webp'].includes(ct)) return bad('bad content-type');
    const buf = await request.arrayBuffer();
    if (!buf.byteLength) return bad('empty');
    if (buf.byteLength > MAX_PHOTO) { console.warn('photo too large', buf.byteLength); return bad('too large', 413); }
    const ext = ct === 'image/png' ? 'png' : ct === 'image/webp' ? 'webp' : 'jpg';
    const b = await put(`submissions/${sid}/photo-${idx}.${ext}`, buf, { access: ACCESS, allowOverwrite: true, addRandomSuffix: false, contentType: ct });
    console.log('photo ok', sid, idx, buf.byteLength);
    return json({ ok: true, pathname: b.pathname, size: buf.byteLength });
  }

  // ---- finalize a submission ----
  if (op === 'submit' && method === 'POST') {
    let body; try { body = JSON.parse(await request.text()); } catch { return bad('bad json'); }
    const id = String(body.id || '');
    if (!SID_RE.test(id)) return bad('bad id');
    const prior = await list({ prefix: `submissions/${id}/meta.json`, limit: 1 });
    if (prior.blobs.length) return json({ ok: true, id, duplicate: true });
    const photos = (await listAll(`submissions/${id}/`)).map((b) => b.pathname).filter((p) => /photo-\d+\.\w+$/.test(p))
      .sort((a, b) => a.localeCompare(b, undefined, { numeric: true }));
    if (!photos.length) return bad('no photos uploaded', 422);
    const f = body.fields || {};
    const meta = {
      id, created: new Date().toISOString(), status: ' Pending', updated: new Date().toISOString(),
      fields: {
        size: clip(f.size, 20), condition: clip(f.condition, 20),
        price: clip(f.price, 12).replace(/[^0-9.]/g, ''), note: clip(f.note, 500),
      },
      photos,
    };
    await writeMeta(meta);
    console.log('submit ok', id, photos.length);
    return json({ ok: true, id, photos: photos.length });
  }

  // ---- app: my pending submissions (for the inventory tab) ----
  if (op === 'mine' && method === 'GET') {
    const subs = (await allSubmissions()).filter((s) => s.status === ' Pending').slice(0, 60);
    return json({ ok: true, items: subs.map((s) => ({ id: s.id, created: s.created, fields: s.fields, photos: s.photos.length, thumb: s.photos[0] ? `/api/img?p=${encodeURIComponent(s.photos[0].pathname)}` : null })) });
  }

  // ---- stream a private photo ----
  if (op === 'img' && method === 'GET') {
    const p = url.searchParams.get('p') || '';
    if (!/^submissions\/[a-f0-9]+\/photo-\d+\.\w+$/.test(p)) return bad('bad path');
    const r = await get(p, { access: ACCESS });
    if (!r || r.statusCode !== 200) return bad('not found', 404);
    return new Response(r.stream, { headers: { 'content-type': r.blob.contentType || 'image/jpeg', 'cache-control': 'private, max-age=3600' } });
  }

  // ---- admin: list / mark / delete ----
  if (op === 'admin') {
    if (who !== 'admin') return bad('admin only', 403);
    if (method === 'GET' && url.searchParams.get('raw')) { // every blob, incl. photos whose submit never finished
      const blobs = await listAll('submissions/');
      return json({ ok: true, count: blobs.length, blobs: blobs.map((b) => ({ pathname: b.pathname, size: b.size, uploadedAt: b.uploadedAt })) });
    }
    if (method === 'GET') {
      const want = url.searchParams.get('status');
      const subs = (await allSubmissions()).filter((s) => !want || s.status === want);
      return json({ ok: true, count: subs.length, submissions: subs });
    }
    if (method === 'POST') {
      let body; try { body = JSON.parse(await request.text()); } catch { return bad('bad json'); }
      const id = String(body.id || ''); if (!SID_RE.test(id)) return bad('bad id');
      if (!STATUSES.includes(body.status)) return bad('status must be one of ' + STATUSES.join(','));
      const meta = await readMeta(`submissions/${id}/meta.json`).catch(() => null);
      if (!meta) return bad('not found', 404);
      meta.status = body.status; meta.updated = new Date().toISOString();
      if (body.note) meta.assistantNote = clip(body.note, 500);
      await writeMeta(meta);
      return json({ ok: true, id, status: meta.status });
    }
    if (method === 'DELETE') {
      const id = url.searchParams.get('id') || ''; if (!SID_RE.test(id)) return bad('bad id');
      const blobs = await listAll(`submissions/${id}/`);
      if (blobs.length) await del(blobs.map((b) => b.url));
      return json({ ok: true, id, deleted: blobs.length });
    }
  }
  return bad('not found', 404);
}

const wrap = async (request) => { try { return await handle(request); } catch (e) { console.error('server error', request.method, new URL(request.url).pathname, e); return bad('server error: ' + (e && e.message || e), 500); } };
export const GET = wrap, POST = wrap, DELETE = wrap;
