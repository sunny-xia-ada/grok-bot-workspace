#!/usr/bin/env python3
"""  outfit_feedback.csv  in action=photo  and match_status ∈ {matched, partial, new_items}   photos  ok
turn become wear_log.csv   Wear log( one items  one  ok). from"Yidan   review diary" maintenance. 
-  press click_id  go again: notes  write"photo records click_id=<id>",  already  out now   click_id skip. 
- pending / other status  not  write. 
-  top cabinet version ( has  outfit_rec_id): rec_id  write outfit_rec_id;  flag   swapped_out/swapped_in → accepted=part, Reason not adopted  write  swap drop/ swap  on   which  items; wasn’t swapped →  is . 
-  vintage  version: rec_id  has value → accepted=not (card photo  on  send); rec_id  for empty → accepted= no Recommended( full office enter opening on  send). 
- the same day  same  one events if a non-photo record already exists(for example  press"Adopt" pre fill  ),  not  delete  change,  only at input out  in  list  for conflict,  wait Yidan  confirm  confirm. 
 use  method: python3 photo_to_wear_log.py [--dry-run]
"""
import csv, re, sys, os
D = '/workspace/data/flow'
FB, WL, INV = f'{D}/outfit_feedback.csv', f'{D}/wear_log.csv', '/workspace/wardrobe/inventory.csv'
OK = {'matched', 'partial', 'new_items'}
dry = '--dry-run' in sys.argv

names = {}
with open(INV, encoding='utf-8-sig') as f:
    for r in csv.DictReader(f): names[r['id']] = r['product_name']
with open(WL, encoding='utf-8-sig') as f:
    rd = csv.reader(f); header = next(rd); rows = list(rd)
done = set()
for r in rows:
    m = re.search(r'click_id=(\S+)', r[10] if len(r) > 10 else '')
    if m: done.add(m.group(1))
seq = {}
for r in rows:
    m = re.match(r'WR-(\d{8})-(\d+)', r[0])
    if m: seq[m.group(1)] = max(seq.get(m.group(1), 0), int(m.group(2)))

new, conflicts, skipped = [], [], []
with open(FB, encoding='utf-8-sig') as f:
    for p in csv.DictReader(f):
        if p.get('action') != 'photo': continue
        cid = p['click_id']
        if cid in done: continue
        if p.get('match_status') not in OK:
            skipped.append((cid, p.get('match_status'))); continue
        ids = [i.strip() for i in (p.get('matched_items') or '').split(';') if i.strip()]
        if not ids: skipped.append((cid, 'no items')); continue
        date = p['date']; dk = date.replace('-', '')
        orec = (p.get('outfit_rec_id') or '').strip()
        sp = lambda k: [i.strip() for i in (p.get(k) or '').replace(',', ';').split(';') if i.strip()]
        out_ids, in_ids = sp('swapped_out'), sp('swapped_in')
        rid, reason = p.get('rec_id', ''), ''
        if orec:   #  top cabinet version: at  a  looks outfit  on photos, it may have noted which piece was swapped
            rid = orec
            if out_ids or in_ids:
                acc = ' part'
                nm = lambda l: ', '.join(f'{i} {names.get(i, "")}'.strip() for i in l) or '—'
                reason = f' swap drop: {nm(out_ids)};  swap  on: {nm(in_ids)}'
            else:
                acc = 'yes'
        else:
            acc = 'no' if rid else ' no Recommended'
        for r in rows:
            if r[1] == date and r[3] == (p.get('event_id') or '') and ' photo records' not in r[10]:
                conflicts.append((cid, r[0]))
        for i in ids:
            seq[dk] = seq.get(dk, 0) + 1
            extra=[]
            if p.get('swapped_out') or p.get('swapped_in'):
                extra.append(' was swapped='+(p.get('swapped_out') or ''))
                extra.append(' switch to  ='+(p.get('swapped_in') or ''))
            if p.get('outfit_rec_id'): extra.append('outfit_rec_id='+p.get('outfit_rec_id'))
            note=' photo records click_id='+cid+((' '+' '.join(extra)) if extra else '')
            new.append([f'WR-{dk}-{seq[dk]:02d}', date, p.get('occasion') or p.get('event_name', ''),
                        p.get('event_id', ''), rid, acc, reason, i,
                        names.get(i, ''), ' review diary', note])
        done.add(cid)

if new and not dry:
    with open(WL, 'a', encoding='utf-8', newline='') as f: csv.writer(f).writerows(new)
print(f'{"[dry-run] " if dry else ""} add {len(new)}  ok')
for n in new: print('  ', ','.join(n))
for c in skipped: print('  skip', *c)
for c in sorted(set(conflicts)): print('  conflict( same   same events already have  not photo records,  not  change move):', *c)
