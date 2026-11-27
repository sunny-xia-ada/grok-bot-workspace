#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Match Yidan's 📷 outfit photos (rows with action=photo in outfit_feedback.csv) to wardrobe items.
  match_photo_outfits.py pending                 list photo rows with match_status=pending (click_id, date, occasion, note, photo paths)
  match_photo_outfits.py show <click_id>         one photo row in full
  match_photo_outfits.py set <click_id> --items M-0094,L-0012,P-0001 --status matched|partial|new_items [--note TEXT]
        updates outfit_feedback.csv (matched_items ';'-joined, match_status) AND the role=user_photo rec in outfit_recs.json (items + names),
        and sets inventory last_worn = the photo's date for each item (never moves an existing later last_worn backwards).
  --status: matched = every item in the photo is an existing inventory item; new_items = all are newly created P- items;
            partial = a mix, or some things in the photo still unidentified.  (pending resets to unmatched.)
New things not in the e-wardrobe yet: create them first with /workspace/wardrobe/add_photo_item.py add ... (prints the new P-id), then `set`.
Items you pass must exist in inventory.json. `set` replaces the row's whole item list (pass the full list).
Writes are atomic, under the same lock as sync_outfit_feedback.py; inventory is backed up first (add_photo_item.write_inv).
"""
import argparse, csv, fcntl, json, os, sys, tempfile
sys.path.insert(0, '/workspace/wardrobe')
CSV = '/workspace/data/flow/outfit_feedback.csv'; RECS = '/workspace/data/flow/outfit_recs.json'
STATUS = ['pending', 'matched', 'partial', 'new_items']
def die(m): sys.exit('ERROR: ' + m)
def rows():
    with open(CSV, encoding='utf-8-sig', newline='') as f: rd = csv.DictReader(f); return list(rd), list(rd.fieldnames)
def atomic(path, fn, mode='w'):
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), prefix='.mp_')
    with os.fdopen(fd, mode, encoding='utf-8', newline='') as f: fn(f); f.flush(); os.fsync(f.fileno())
    os.replace(tmp, path)
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sp = ap.add_subparsers(dest='cmd', required=True)
    sp.add_parser('pending'); sp.add_parser('show').add_argument('click_id')
    s = sp.add_parser('set'); s.add_argument('click_id'); s.add_argument('--items', required=True); s.add_argument('--status', required=True, choices=STATUS); s.add_argument('--note')
    A = ap.parse_args()
    lock = open(CSV + '.lock', 'w'); fcntl.flock(lock, fcntl.LOCK_EX)
    R, cols = rows(); P = [r for r in R if r['action'] == 'photo']
    if A.cmd == 'pending':
        todo = [r for r in P if r['match_status'] == 'pending']
        print('%d pending photo row(s)' % len(todo))
        for r in todo:
            print('\n%s  %s  [%s]  rec=%s' % (r['click_id'], r['date'], r['occasion'], r['rec_id']))
            if r.get('outfit_rec_id'): print('  outfit_rec_id:', r['outfit_rec_id'])
            if r['note']: print('  note:', r['note'])
            if r.get('swapped_out') or r.get('swapped_in'): print('  swapped_out:', r.get('swapped_out',''), '-> swapped_in:', r.get('swapped_in',''))
            for p in r['photo_paths'].split(';'): print('  photo:', p)
        return
    row = next((r for r in P if r['click_id'] == A.click_id), None)
    if not row: die('no photo row with click_id %s' % A.click_id)
    if A.cmd == 'show': print(json.dumps(row, ensure_ascii=False, indent=1)); return
    import add_photo_item as API
    ids = []
    for x in A.items.replace(';', ',').split(','):
        x = x.strip()
        if x and x not in ids: ids.append(x)
    if not ids and A.status != 'pending': die('--items is empty')
    inv = API.load(); byid = {r['id']: r for r in inv}; miss = [i for i in ids if i not in byid]
    if miss: die('unknown item ids (not in inventory.json): %s' % miss)
    # 1) csv
    row['matched_items'] = ';'.join(ids); row['match_status'] = A.status
    if A.note is not None: row['note'] = A.note
    atomic(CSV, lambda f: (lambda w: (w.writeheader(), w.writerows(R)))(csv.DictWriter(f, fieldnames=cols)))
    # 2) recs
    recs = json.load(open(RECS, encoding='utf-8')); hit = [r for r in recs if r.get('role') == 'user_photo' and r.get('click_id') == A.click_id]
    for r in hit:
        r['items'] = [{'id': i, 'product_name': byid[i]['product_name']} for i in ids]; r['match_status'] = A.status
        if A.note is not None: r['note'] = A.note
    if hit: atomic(RECS, lambda f: json.dump(recs, f, ensure_ascii=False, indent=1))
    else: print('note: no role=user_photo rec for this click in outfit_recs.json (csv updated only)')
    # 3) last_worn (date the photo was taken = timestamp_pt date)
    worn = row['timestamp_pt'][:10]; n = 0
    if A.status != 'pending':
        _il = open(API.INVJ + '.lock', 'w'); fcntl.flock(_il, fcntl.LOCK_EX)
        inv = API.load()                                  # reload right before writing
        for r in inv:
            if r['id'] in ids and (r.get('last_worn') or '') < worn: r['last_worn'] = worn; n += 1
        if n: API.write_inv(inv)
    print('%s: %d item(s) %s -> status=%s; last_worn=%s set on %d item(s); recs updated: %d' % (A.click_id, len(ids), ';'.join(ids), A.status, worn, n, len(hit)))
if __name__ == '__main__': main()
