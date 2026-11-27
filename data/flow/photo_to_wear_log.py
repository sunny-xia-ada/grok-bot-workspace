#!/usr/bin/env python3
"""把 outfit_feedback.csv 里 action=photo 且 match_status ∈ {matched, partial, new_items} 的照片行
转成 wear_log.csv 的穿着记录（一件单品一行）。由「一丹的复盘日记」维护。
- 按 click_id 去重：备注写「照片记录 click_id=<id>」，已出现过的 click_id 跳过。
- pending / 其他状态不写。
- 衣柜版（有 outfit_rec_id）：rec_id 写 outfit_rec_id；标了 swapped_out/swapped_in → accepted=部分，不采纳原因写换掉/换上了哪件；没换 → 是。
- 旧版：rec_id 有值 → accepted=否（卡片上传）；rec_id 为空 → accepted=无推荐（全局入口上传）。
- 同一天同一活动若已有非照片记录（例如按「采纳」预填的），不删改，只在输出里列为冲突，等一丹确认。
用法：python3 photo_to_wear_log.py [--dry-run]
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
        if orec:   # 衣柜版：在某套穿搭上拍照，可能标了换掉哪件
            rid = orec
            if out_ids or in_ids:
                acc = '部分'
                nm = lambda l: '、'.join(f'{i} {names.get(i, "")}'.strip() for i in l) or '—'
                reason = f'换掉：{nm(out_ids)}；换上：{nm(in_ids)}'
            else:
                acc = '是'
        else:
            acc = '否' if rid else '无推荐'
        for r in rows:
            if r[1] == date and r[3] == (p.get('event_id') or '') and '照片记录' not in r[10]:
                conflicts.append((cid, r[0]))
        for i in ids:
            seq[dk] = seq.get(dk, 0) + 1
            extra=[]
            if p.get('swapped_out') or p.get('swapped_in'):
                extra.append('换掉了='+(p.get('swapped_out') or ''))
                extra.append('换成了='+(p.get('swapped_in') or ''))
            if p.get('outfit_rec_id'): extra.append('outfit_rec_id='+p.get('outfit_rec_id'))
            note='照片记录 click_id='+cid+((' '+' '.join(extra)) if extra else '')
            new.append([f'WR-{dk}-{seq[dk]:02d}', date, p.get('occasion') or p.get('event_name', ''),
                        p.get('event_id', ''), rid, acc, reason, i,
                        names.get(i, ''), '复盘日记', note])
        done.add(cid)

if new and not dry:
    with open(WL, 'a', encoding='utf-8', newline='') as f: csv.writer(f).writerows(new)
print(f'{"[dry-run] " if dry else ""}新增 {len(new)} 行')
for n in new: print('  ', ','.join(n))
for c in skipped: print('  跳过', *c)
for c in sorted(set(conflicts)): print('  冲突(同日同活动已有非照片记录，未改动):', *c)
