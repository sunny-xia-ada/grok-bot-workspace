#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pull new Adopt/Try another look clicks from yidan-outfit-feedback (private Blob) into outfit_feedback.csv.
Idempotent: dedupes by click_id, appends only unseen clicks, then marks them synced on the server.
Keys are read from /workspace/outfit-feedback/.secret (never printed).
  sync_outfit_feedback.py                 pull + append + mark synced
  sync_outfit_feedback.py --dry-run       show what would be appended, change nothing
  sync_outfit_feedback.py delete <id>...  delete click(s) from the server AND remove their CSV rows (test cleanup)
Photo clicks (action=photo, from the 📷 button; rec_id '<primary>-P-<id>' or 'P-<YYYYMMDD>-<id>'): the photos are downloaded to
/workspace/data/flow/outfit_photos/<date>/<click_id>_<n>.jpg (dir 700, files 600), the CSV row gets occasion/note/photo_paths and
match_status=pending, and a role=user_photo rec is appended to outfit_recs.json. Nothing is marked synced on the server unless every photo downloaded.
  sync_outfit_feedback.py --purge-server-photos   also delete the server-side copies of photos after a successful sync (default: keep as backup)
Match them to wardrobe items with match_photo_outfits.py (pending / set).
Shuffled outfits (rec_id '<primary>-S<n>-<hash>', made on the fly by Try another look) are also appended to outfit_recs.json
(role=shuffled, alt_of=<primary rec_id>, items, generated_at) so other bots can resolve them. Idempotent by rec_id.
"""
import csv, fcntl, json, os, re, shutil, sys, tempfile, urllib.request, urllib.parse, urllib.error
SECRET = '/workspace/outfit-feedback/.secret'
CSV = '/workspace/data/flow/outfit_feedback.csv'
RECS = '/workspace/data/flow/outfit_recs.json'
INV = '/workspace/wardrobe/inventory.json'
S_RE = re.compile(r'^(R-\d{8}-\d{2})-S\d{1,3}-[0-9a-f]{6}$')
BASE_COLS = ['click_id','timestamp_pt','date','event_id','event_name','rec_id','action','replaced_by_rec_id','items','source','device','page_version']
COLS = BASE_COLS + ['occasion','note','photo_paths','matched_items','match_status','outfit_rec_id','swapped_out','swapped_in']   # first 12 unchanged; photo/swap columns appended
PHOTOS = '/workspace/data/flow/outfit_photos'

def cfg():
    d = dict(l.rstrip('\n').split('=', 1) for l in open(SECRET) if '=' in l)
    return d['BASE'].rstrip('/'), d['ADMIN_KEY']
def call(method, path, body=None):
    base, key = cfg()
    req = urllib.request.Request(base + path, method=method, headers={'x-admin-key': key, 'content-type': 'application/json'},
                                 data=json.dumps(body).encode() if body is not None else None)
    try:
        with urllib.request.urlopen(req, timeout=60) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit('server said HTTP %d: %s' % (e.code, e.read()[:200].decode('utf-8', 'replace')))
def call_bin(path):
    base, key = cfg()
    req = urllib.request.Request(base + path, headers={'x-admin-key': key})
    with urllib.request.urlopen(req, timeout=120) as r: return r.read()
def download_photos(c):
    """-> list of absolute file paths (or None if any photo failed). Idempotent: existing valid files are kept."""
    d = os.path.join(PHOTOS, c['date']); os.makedirs(d, exist_ok=True); os.chmod(PHOTOS, 0o700); os.chmod(d, 0o700); out = []
    for n in range(1, int(c.get('photo_count') or 0) + 1):
        f = os.path.join(d, '%s_%d.jpg' % (c['click_id'], n))
        if not (os.path.exists(f) and os.path.getsize(f) > 1024):
            try: b = call_bin('/api/admin/photo?id=%s&idx=%d' % (c['click_id'], n))
            except Exception as e: print('WARN: photo download failed', c['click_id'], n, e); return None
            if b[:3] != b'\xff\xd8\xff' or len(b) < 1024: print('WARN: bad photo bytes', c['click_id'], n); return None
            fd, tmp = tempfile.mkstemp(dir=d, prefix='.dl_'); os.write(fd, b); os.close(fd); os.chmod(tmp, 0o600); os.replace(tmp, f)
        out.append(f)
    return out
def photo_row(c, paths):
    r = {k: c.get(k, '') for k in BASE_COLS}; r.update(occasion=c.get('occasion', ''), note=c.get('note', ''), photo_paths=';'.join(paths), matched_items='', match_status='pending', outfit_rec_id=c.get('outfit_rec_id', ''), swapped_out=c.get('swapped_out', ''), swapped_in=c.get('swapped_in', '')); return r
def add_photo_recs(clicks_paths):
    if not clicks_paths: return 0
    recs = load_recs(); have = {r['rec_id'] for r in recs}; added = 0
    for c, paths in sorted(clicks_paths, key=lambda x: (x[0]['timestamp_pt'], x[0]['click_id'])):
        if c['rec_id'] in have: continue
        recs.append({'rec_id': c['rec_id'], 'event_id': c.get('event_id', ''), 'event_name': c.get('event_name', ''), 'date': c['date'], 'role': 'user_photo',
                     'occasion': c.get('occasion', ''), 'note': c.get('note', ''), 'photo_paths': paths, 'click_id': c['click_id'], 'items': [], 'match_status': 'pending',
                     'outfit_rec_id': c.get('outfit_rec_id', ''), 'swapped_out': c.get('swapped_out', ''), 'swapped_in': c.get('swapped_in', ''),
                     'reason': ' she yourself shoot   that day outfit photos(📷), wait confirm  out item(match_photo_outfits.py). ', 'generated_at': c['timestamp_pt']}); added += 1
    if added: save_recs(recs)
    return added
def read_rows():
    if not os.path.exists(CSV): return []
    with open(CSV, encoding='utf-8-sig', newline='') as f: return [{k: (v or '') for k, v in r.items() if k in COLS} for r in csv.DictReader(f)]
def write_rows(rows):  # atomic (always writes the full COLS header = migration of older files)
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(CSV), prefix='.fb_', suffix='.csv')
    with os.fdopen(fd, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, COLS, extrasaction='ignore'); w.writeheader(); w.writerows(rows); f.flush(); os.fsync(f.fileno())
    os.replace(tmp, CSV)

def load_recs(): return json.load(open(RECS, encoding='utf-8'))
def save_recs(recs):  # atomic; one-time backup of the pre-shuffle file
    bk = RECS.replace('.json', '_pre_shuffle.json')
    if not os.path.exists(bk): shutil.copy(RECS, bk)
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(RECS), prefix='.recs_', suffix='.json')
    with os.fdopen(fd, 'w', encoding='utf-8') as f: json.dump(recs, f, ensure_ascii=False, indent=1); f.flush(); os.fsync(f.fileno())
    os.replace(tmp, RECS)
def shuffled_from(clicks):
    """{rec_id: (items 'a;b;c', earliest timestamp_pt)} for every shuffled rec mentioned in these clicks (rec_id or replaced_by)."""
    out = {}
    def add(rid, items, ts):
        if rid and S_RE.match(rid) and items:
            if rid not in out or ts < out[rid][1]: out[rid] = (items, ts)
    for c in clicks:
        add(c.get('rec_id'), c.get('items'), c.get('timestamp_pt', ''))
        add(c.get('replaced_by_rec_id'), c.get('replaced_by_items'), c.get('timestamp_pt', ''))
    return out
def add_shuffled(found):
    if not found: return 0
    recs = load_recs(); have = {r['rec_id'] for r in recs}; prim = {r['rec_id']: r for r in recs if r.get('role', 'primary') == 'primary'}
    names = {x['id']: x['product_name'] for x in json.load(open(INV, encoding='utf-8'))}
    added = 0
    for rid, (items, ts) in sorted(found.items(), key=lambda kv: (kv[1][1], kv[0])):
        if rid in have: continue
        base = S_RE.match(rid).group(1); p = prim.get(base); ids = items.split(';')
        if not p or any(i not in names for i in ids): print('WARN: cannot resolve shuffled rec', rid, '- skipped'); continue
        recs.append({'rec_id': rid, 'event_id': p['event_id'], 'event_name': p['event_name'], 'date': p['date'], 'role': 'shuffled', 'alt_of': base,
                     'weather': p.get('weather'), 'items': [{'id': i, 'product_name': names[i]} for i in ids],
                     'reason': ' page  side"Try another look"in person shuffle  out   new look( press  should events type rules from  should events   item pool in random group together). ', 'generated_at': ts}); added += 1
    if added: save_recs(recs)
    return added
def main():
    a = sys.argv[1:]
    lock = open(CSV + '.lock', 'w'); fcntl.flock(lock, fcntl.LOCK_EX)
    rows = read_rows()
    if not os.path.exists(CSV) or not rows and os.path.getsize(CSV) == 0: write_rows(rows)   # header even when empty
    if a[:1] == ['delete']:
        ids = a[1:]
        for i in ids: print('server delete', i, call('DELETE', '/api/admin/delete?id=' + urllib.parse.quote(i)))
        gone = [r for r in rows if r['click_id'] in ids]; keep = [r for r in rows if r['click_id'] not in ids]; write_rows(keep); print('csv rows removed:', len(rows) - len(keep)); rows = keep
        for r in gone:
            for pth in [x for x in (r.get('photo_paths') or '').split(';') if x.startswith(PHOTOS)]:
                if os.path.exists(pth): os.remove(pth); print('removed local photo', os.path.basename(pth))
        gone_ids = {r['click_id'] for r in gone if r.get('action') == 'photo'}
        if gone_ids:
            recs = load_recs(); kept = [r for r in recs if not (r.get('role') == 'user_photo' and r.get('click_id') in gone_ids)]
            if len(kept) != len(recs): save_recs(kept); print('outfit_recs.json: removed %d user_photo rec(s)' % (len(recs) - len(kept)))
        still = {x for r in keep for x in (r['rec_id'], r['replaced_by_rec_id'])}
        orphan = {x for r in gone for x in (r['rec_id'], r['replaced_by_rec_id']) if S_RE.match(x or '') and x not in still}
        if orphan:
            recs = load_recs(); kept = [r for r in recs if not (r.get('role') == 'shuffled' and r['rec_id'] in orphan)]
            if len(kept) != len(recs): save_recs(kept); print('outfit_recs.json: removed %d shuffled rec(s) only used by deleted clicks' % (len(recs) - len(kept))); return
        return                                            # delete never also syncs
    dry = '--dry-run' in a
    res = call('GET', '/api/admin/list?status=pending'); clicks = res['clicks']
    have = {r['click_id'] for r in rows}
    new, seen, photo_recs, skip = [], set(), [], set()
    for c in clicks:
        if c['click_id'] in have or c['click_id'] in seen: continue
        seen.add(c['click_id'])
        if c.get('action') == 'photo':
            if dry: new.append(photo_row(c, ['(would download %s photo(s))' % c.get('photo_count')])); continue
            paths = download_photos(c)
            if paths is None: skip.add(c['click_id']); continue
            new.append(photo_row(c, paths)); photo_recs.append((c, paths))
        else: new.append({k: c.get(k, '') for k in BASE_COLS})
    new.sort(key=lambda r: (r['timestamp_pt'], r['click_id']))
    print('pending on server: %d | already in csv: %d | new: %d' % (len(clicks), len(clicks) - len(new), len(new)))
    if dry:
        for r in new: print('  would add', r['timestamp_pt'], r['action'], r['rec_id'], r['replaced_by_rec_id'], r.get('photo_paths', ''), r.get('swapped_out',''), r.get('swapped_in',''))
        have_r = {r['rec_id'] for r in load_recs()}; print('  shuffled recs that would be added to outfit_recs.json:', [k for k in shuffled_from(clicks) if k not in have_r])
        return
    added = add_shuffled(shuffled_from(clicks))           # recs first, then csv, then mark synced (re-run safe at every step)
    if added: print('outfit_recs.json: +%d shuffled rec(s)' % added)
    ap = add_photo_recs(photo_recs)
    if ap: print('outfit_recs.json: +%d user_photo rec(s)' % ap)
    write_rows(rows + [{k: r.get(k, '') for k in COLS} for r in new])   # also migrates an old 12-column header
    ids = [c['click_id'] for c in clicks if c['click_id'] not in skip]
    if skip: print('WARN: %d photo click(s) not synced (download failed) - run again' % len(skip))
    for i in range(0, len(ids), 100):
        m = call('POST', '/api/admin/mark-synced', {'ids': ids[i:i+100], 'purge_photos': '--purge-server-photos' in a})
        if m.get('missing'): print('note: already gone on server:', len(m['missing']))
    print('csv: %s (%d rows total); marked synced: %d' % (CSV, len(rows) + len(new), len(ids)))
if __name__ == '__main__': main()
