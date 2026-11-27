#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Create NEW wardrobe inventory items from Yidan’s photos (things not in the order-email inventory: clothes, bottoms/skirts,
shoes, accessories).  Items get id P-NNNN, store=' its own/photo intake', status='owned'.

PRIVACY: photo-entered items are recorded locally ONLY.  They are never shown on the public GitHub Pages page and never used in
shuffle pools / allowlists, because every consumer filters status=='shipped' and the page build asserts that no P- id and no
photo_items/ path can reach the public HTML.  The cropped thumbnail lives in /workspace/wardrobe/photo_items/ (chmod 700, not published).

  add_photo_item.py add --photo PATH --category shoes --name "White chunky sneakers" --color White
        [--sub sneakers] [--brand X] [--season all-season] [--dance-tag "street/not for class"] [--notes ..] [--size ..]
        [--crop L,T,R,B  (fractions 0-1 or pixels)] [--last-worn YYYY-MM-DD]
        [--row FILE --row-id ID [--id-field click_id] [--match-status matched|partial|new_items]]   # link into the photo row
  add_photo_item.py link --row FILE --row-id ID --items P-0001,M-0094 [--match-status ..]          # link existing items to a photo row
  add_photo_item.py list                                                                           # list P- items

--category: top bottom dress outerwear bodysuit set shoes bag accessory legwear swimwear intimates, or a friendly word:
  hat cap beanie jewelry necklace earrings ring bracelet belt scarf gloves hair sunglasses watch charm -> accessory
  socks leg-warmers tights stockings -> legwear ; sneakers boots heels sandals slippers mary-janes -> shoes ;
  backpack tote purse -> bag ; jeans pants skirt shorts -> bottom ; tee tank sweater shirt hoodie -> top ; jacket coat cardigan -> outerwear.
  The friendly word is kept in column `subcategory`.
Writes inventory.json + inventory.csv together: backup first (_backups_photo/), reload-before-write under a file lock, atomic replace.
Idempotent: the same photo (sha1) + same name returns the existing id.
Photo row (--row): default id field is click_id, i.e. /workspace/data/flow/outfit_feedback.csv (the 📷 photo rows) works as-is:
  `link --row /workspace/data/flow/outfit_feedback.csv --row-id <click_id> --items ...` edits only matched_items/match_status in that CSV (under its lock).
  For the full flow (also outfit_recs.json + inventory last_worn) prefer /workspace/data/flow/match_photo_outfits.py set.
Any other file: a .json (list of rows, or {"rows":[...]}) or .csv; columns matched_items (';'-joined ids) and match_status are updated.
match_status: matched = every item in the photo is an existing inventory item; partial = a mix of existing items and new P- items
(or some things still unidentified); new_items = all linked items are new P- items.  Override with --match-status.
"""
import argparse, csv, datetime as dt, fcntl, hashlib, json, os, re, shutil, sys, tempfile
W = '/workspace/wardrobe/'
INVJ, INVC = W + 'inventory.json', W + 'inventory.csv'
THUMBS = W + 'photo_items/'; BK = W + '_backups_photo/'
CATS = ['top','bottom','dress','outerwear','bodysuit','set','shoes','bag','accessory','legwear','swimwear','intimates']
ALIAS = {}
for c, ws in {'accessory':'hat cap beanie jewelry jewellery necklace earrings ring bracelet belt scarf gloves hair sunglasses watch charm',
              'legwear':'socks leg-warmers legwarmers tights stockings', 'shoes':'sneakers boots heels sandals slippers mary-janes loafers',
              'bag':'backpack tote purse', 'bottom':'jeans pants skirt shorts', 'top':'tee tank sweater shirt hoodie', 'outerwear':'jacket coat cardigan'}.items():
    for w in ws.split(): ALIAS[w] = c
DANCE = ['both','jazz','heels','street/not for class','n/a (not clothing)']
EXTRA = ['last_worn','source_photo','subcategory']          # added to every row so json/csv stay rectangular
def die(m): sys.exit('ERROR: ' + m)
def load():
    inv = json.load(open(INVJ, encoding='utf-8'))
    for r in inv:
        for k in EXTRA: r.setdefault(k, '')
    return inv
def write_inv(inv):
    os.makedirs(BK, exist_ok=True); ts = dt.datetime.now(dt.timezone.utc).strftime('%Y%m%d-%H%M%S-%f')
    for p in (INVJ, INVC): shutil.copy2(p, BK + os.path.basename(p).replace('.', '_pre_photoitem_' + ts + '.', 1))
    for old in sorted(os.listdir(BK))[:-40]: os.remove(BK + old)       # keep the newest 40 files (20 runs)
    cols = list(inv[0].keys())
    for r in inv:
        for k in r:
            if k not in cols: cols.append(k)
    for path, fn in ((INVJ, lambda f: json.dump(inv, f, ensure_ascii=False, indent=1)),
                     (INVC, lambda f: (lambda w: (w.writeheader(), w.writerows([{k: r.get(k, '') for k in cols} for r in inv])))(csv.DictWriter(f, fieldnames=cols)))):
        fd, tmp = tempfile.mkstemp(dir=W, prefix='.inv_'); 
        with os.fdopen(fd, 'w', encoding='utf-8', newline='') as f: fn(f); f.flush(); os.fsync(f.fileno())
        os.replace(tmp, path)
def thumb(photo, pid, crop):
    from PIL import Image, ImageOps
    im = ImageOps.exif_transpose(Image.open(photo)).convert('RGB')
    if crop:
        l, t, r, b = [float(x) for x in crop.split(',')]
        w, h = im.size
        if max(l, t, r, b) <= 1.0: l, r, t, b = l * w, r * w, t * h, b * h
        im = im.crop((int(l), int(t), int(r), int(b)))
    im.thumbnail((800, 800)); os.makedirs(THUMBS, exist_ok=True); os.chmod(THUMBS, 0o700)
    out = THUMBS + pid + '.jpg'; im.save(out, 'JPEG', quality=85); os.chmod(out, 0o600); return out
# ---- photo-row linking ----
def read_rows(path):
    if path.endswith('.csv'):
        with open(path, encoding='utf-8-sig', newline='') as f: rd = csv.DictReader(f); return list(rd), list(rd.fieldnames or []), 'csv', None
    d = json.load(open(path, encoding='utf-8'))
    return (d['rows'] if isinstance(d, dict) else d), None, 'json', d
def link_row(path, row_id, idf, new_ids, status):
    _lk = open(path + '.lock', 'w'); fcntl.flock(_lk, fcntl.LOCK_EX)
    rows, cols, kind, whole = read_rows(path)
    hit = [r for r in rows if str(r.get(idf)) == row_id]
    if len(hit) != 1: die('photo row %s=%s: found %d rows in %s' % (idf, row_id, len(hit), path))
    r = hit[0]; have = [x for x in re.split(r'[;,\s]+', str(r.get('matched_items') or '')) if x]
    for i in new_ids:
        if i not in have: have.append(i)
    r['matched_items'] = ';'.join(have)
    if status: r['match_status'] = status
    else:
        news = [i for i in have if i.startswith('P-')]
        r['match_status'] = 'new_items' if news and len(news) == len(have) else 'partial' if news else 'matched'
    if kind == 'csv':
        cols = cols + [c for c in ('matched_items', 'match_status') if c not in cols]
        fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path) or '.', prefix='.row_')
        with os.fdopen(fd, 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows([{k: x.get(k, '') for k in cols} for x in rows])
        os.replace(tmp, path)
    else:
        shutil.copy2(path, path + '.bak'); fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path) or '.', prefix='.row_')
        with os.fdopen(fd, 'w', encoding='utf-8') as f: json.dump(whole, f, ensure_ascii=False, indent=1)
        os.replace(tmp, path)
    print('photo row %s: matched_items=%s match_status=%s' % (row_id, r['matched_items'], r['match_status']))
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sp = ap.add_subparsers(dest='cmd', required=True)
    a = sp.add_parser('add'); a.add_argument('--photo', required=True); a.add_argument('--category', required=True); a.add_argument('--name', required=True)
    for k in ('sub', 'color', 'brand', 'season', 'notes', 'size', 'crop', 'last-worn'): a.add_argument('--' + k, default='')
    a.add_argument('--dance-tag', default='street/not for class', choices=DANCE)
    for p in (a, sp.add_parser('link')):
        p.add_argument('--row'); p.add_argument('--row-id'); p.add_argument('--id-field', default='click_id'); p.add_argument('--match-status', choices=['matched', 'partial', 'new_items'])
    sp.choices['link'].add_argument('--items', required=True); sp.add_parser('list')
    A = ap.parse_args()
    lock = open(INVJ + '.lock', 'w'); fcntl.flock(lock, fcntl.LOCK_EX)
    if A.cmd == 'list':
        for r in load():
            if r['id'].startswith('P-'): print(r['id'], r['category'], r['subcategory'], '|', r['product_name'], '|', r['color'], '|', r['source_photo'])
        return
    if A.cmd == 'link':
        if not (A.row and A.row_id): die('--row and --row-id required')
        inv = {r['id'] for r in load()}; ids = [x for x in re.split(r'[;,\s]+', A.items) if x]
        miss = [i for i in ids if i not in inv]
        if miss: die('unknown item ids: %s' % miss)
        lock.close()                                      # release inventory lock first (avoid lock-order deadlock with match_photo_outfits.py)
        return link_row(A.row, A.row_id, A.id_field, ids, A.match_status)
    # ---- add ----
    cat = ALIAS.get(A.category.lower(), A.category.lower()); sub = A.sub or (A.category.lower() if A.category.lower() in ALIAS else '')
    if cat not in CATS: die('category %r not in %s (or a friendly word: %s)' % (A.category, CATS, ' '.join(sorted(ALIAS))))
    if not os.path.isfile(A.photo): die('photo not found: ' + A.photo)
    sha = hashlib.sha1(open(A.photo, 'rb').read()).hexdigest()
    inv = load()                                                            # reload right before writing
    for r in inv:
        if r['id'].startswith('P-') and r.get('notes', '').find('photo_sha1=' + sha) >= 0 and r['product_name'] == A.name:
            print('already entered as', r['id'], '(same photo + name) - nothing written'); pid = r['id']; break
    else:
        n = max([int(r['id'][2:]) for r in inv if re.fullmatch(r'P-\d+', r['id'])] or [0]) + 1; pid = 'P-%04d' % n
        try: tp = thumb(A.photo, pid, A.crop)
        except Exception as e: die('cannot read/crop photo: %s' % e)
        today = dt.datetime.now(dt.timezone(dt.timedelta(hours=-8))).strftime('%Y-%m-%d')
        row = {k: '' for k in inv[0].keys()}
        row.update(id=pid, store=' its own/photo intake', order_date=today, product_name=A.name, brand=A.brand, category=cat, color=A.color, size=A.size or 'NONE', qty=1,
                   price='', currency='', status='owned', season=A.season or 'n/a', dance_tag=A.dance_tag, image_url='', product_url='',
                   notes=(A.notes + ' | ' if A.notes else '') + 'from photo %s photo_sha1=%s' % (os.path.basename(A.photo), sha),
                   last_recommended='', last_worn=A.last_worn, source_photo='photo_items/%s.jpg' % pid, subcategory=sub)
        inv.append(row); write_inv(inv); print('added', pid, cat, sub, '|', A.name, '| thumbnail:', tp)
    lock.close()
    if A.row:
        if not A.row_id: die('--row-id required with --row')
        link_row(A.row, A.row_id, A.id_field, [pid], A.match_status)
if __name__ == '__main__': main()
