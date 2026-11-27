#!/usr/bin/env python3
"""Sync flow files -> fashion-system.xlsx (append-only + empty-cell backfill, idempotent).
Order: 1) flow/outfit_recs.json -> 穿搭推荐记录 (append, dedupe by rec_id)
       2) flow/wear_log.csv     -> 穿着记录 (append, dedupe by wear_id, else date+wardrobe_id)
       3) backfill 穿搭推荐记录 by rec_id from wear_log: 是否采纳 (是/部分/否; 无推荐 ignored),
          不采纳原因, 实际穿搭单品编号 (comma-joined wardrobe_ids) — only EMPTY cells.
       4) flow/outfit_feedback.csv (采纳/换一套 clicks) -> 是否采纳/不采纳原因 by rec_id, last click wins
          (OVERWRITES G/I; never touches H). Unknown action -> warn+skip; unknown rec_id -> report only.
          Final format: click_id (dedupe), timestamp_pt, rec_id, action adopt|swap, replaced_by_rec_id
          (swapped-in outfit -> 已展示=是, 是否采纳 left blank until its own click).
          action=photo rows (rec_id <main>-P-<id> or P-<date>-<id>): never touch 是否采纳/rate; append the photo row if
          missing (角色 自拍实穿), keep its 备注 匹配状态 current; self-pick: card-linked photo for main X, latest X click not adopt, 是否采纳 blank -> 否/自选 + 已展示=是 + note
          and blank 是否采纳 -> append '自选(拍照)' to X's 备注 (text only).
       4b) 角色(role) M = 主推 / 备选(<alt_of>) (backfill empty), 已展示(shown) N = 是 when shown/clicked.
       5) 每周关键指标 E 采纳率 denominator = recs with non-empty 是否采纳 (formula migration).
Backup (cp -a) to _backups/<YYYY-MM-DD_HHMM PST>/ before any write.
Last stdout lines are machine-readable: `SYNC_SUMMARY {json}` and `WROTE=0|1`.
Usage: sync_flow.py [--dry-run] [--xlsx PATH] [--flow DIR] [--no-backup] [--feedback PATH]"""
import csv, json, os, re, subprocess, sys, datetime as dt
from zoneinfo import ZoneInfo
import openpyxl
from copy import copy
A = sys.argv
def opt(n, d): return A[A.index(n) + 1] if n in A else d
XL = opt('--xlsx', '/workspace/data/fashion-system.xlsx'); FLOW = opt('--flow', '/workspace/data/flow')
FB = opt('--feedback', f'{FLOW}/outfit_feedback.csv')
BK_ROOT = opt('--backup-root', '/workspace/data/_backups'); DRY = '--dry-run' in A
def key(h):
    m = re.search(r'\(([^)]+)\)\s*$', str(h or '')); return m.group(1) if m else str(h or '').strip()
def blank(v): return v is None or str(v).strip() == ''
def todate(v):
    s = str(v or '').strip()
    return dt.date.fromisoformat(s[:10]) if re.match(r'\d{4}-\d{2}-\d{2}', s) else (s or None)
def dstr(v): return str(v.date() if isinstance(v, dt.datetime) else v or '')[:10]
SHUF_RE = re.compile(r'^(.+)-S\d+-[0-9A-Za-z]{6}$'); PHOTO_CARD_RE = re.compile(r'^(.+?)-P-.+$'); PHOTO_GLOBAL_RE = re.compile(r'^P-.+$')
def photo_main(rid):  # card-linked photo -> main rec_id, global photo -> ''
    m = PHOTO_CARD_RE.match(rid or ''); return m.group(1) if m else ''
def is_photo(rid): return bool(PHOTO_CARD_RE.match(rid or '') or PHOTO_GLOBAL_RE.match(rid or ''))
def role_of(x):
    rid = str(x.get('rec_id') or ''); role = x.get('role')
    if role == 'user_photo' or (not role and is_photo(rid)):
        m = x.get('alt_of') or x.get('main_rec_id') or photo_main(rid); return f'自拍实穿({m})' if m else '自拍实穿'
    if role == 'shuffled' or (not role and SHUF_RE.match(rid)):
        return f"随机搭配({x.get('alt_of') or (SHUF_RE.match(rid).group(1) if SHUF_RE.match(rid) else '')})"
    alt = x.get('alt_of') or (re.sub(r'-A\d+$', '', rid) if re.search(r'-A\d+$', rid) else None)
    return f'备选({alt})' if (role in ('alternative', 'alternate', '备选') or alt) else '主推'
def wkf(r): return f'=IF(B{r}="","",YEAR(B{r}-WEEKDAY(B{r},2)+4)&"-W"&TEXT(_xlfn.ISOWEEKNUM(B{r}),"00"))'
def load_json(p, default):
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else default
def load_wear():
    p = f'{FLOW}/wear_log.csv'
    if not os.path.exists(p): return []
    with open(p, encoding='utf-8-sig') as f:
        return [{key(k): (v or '').strip() for k, v in r.items()} for r in csv.DictReader(f)
                if any((v or '').strip() for v in r.values())]
def ev_names():
    out = {}
    for fn in ('events_for_outfits.json', 'calendar_events.json'):  # calendar wins
        d = load_json(f'{FLOW}/{fn}', {})
        for e in (d.get('events', []) if isinstance(d, dict) else d):
            if e.get('id') and e.get('name'): out[e['id']] = e['name']
    return out
def weather(w):
    if isinstance(w, (dict, list)): return json.dumps(w, ensure_ascii=False)
    return None if blank(w) else str(w)
FB_ALIAS = {'rec_id': ('rec_id', 'recid', 'rec', '推荐编号'), 'event_id': ('event_id', 'eventid', 'event', '活动编号'),
            'replaced_by': ('replaced_by_rec_id', 'replaced_by', 'swapped_in', '替换为'), 'click_id': ('click_id', 'clickid', '点击编号'),
            'action': ('action', 'act', 'click', 'button', '动作', '操作'), 'ts': ('timestamp_pt', 'timestamp', 'time', 'ts', 'datetime', 'clicked_at', '时间', '时间戳')}
ADOPT = {'adopt', 'adopted', 'accept', 'accepted', 'yes', 'y', '是', '采纳'}
SWAP = {'swap', 'reject', 'rejected', 'no', 'n', '否', '换一套', '换'}
def fb_ts(v):
    s = str(v or '').strip()
    if not s: return None
    try:
        f = float(s); f = f / 1000 if f > 1e11 else f  # epoch s or ms
        return dt.datetime.fromtimestamp(f, dt.timezone.utc)
    except ValueError: pass
    try:
        d = dt.datetime.fromisoformat(s.replace('Z', '+00:00'))
        return d if d.tzinfo else d.replace(tzinfo=ZoneInfo('America/Los_Angeles'))
    except ValueError: return None
def load_feedback():
    """-> ({rec_id: 'adopt'|'swap'} last click per rec_id, {shown rec_ids}, warnings, n_clicks). Missing file -> empty."""
    global PHOTOS; PHOTOS = {}
    if not os.path.exists(FB): return {}, set(), [], 0
    with open(FB, encoding='utf-8-sig', newline='') as f: rows = list(csv.DictReader(f))
    if not rows: return {}, set(), [], 0
    cmap = {}
    for h in rows[0].keys():
        hk = key(h).strip().lower(); hf = str(h or '').strip().lower()
        for k, al in FB_ALIAS.items():
            if k not in cmap and (hk in al or hf in al): cmap[k] = h
    warn = []
    if 'rec_id' not in cmap or 'action' not in cmap:
        return {}, set(), [f'feedback: cannot find rec_id/action columns in {list(rows[0].keys())}']
    last = {}; shown = set(); cids = set(); n = 0
    for i, r in enumerate(rows):
        cid = (r.get(cmap['click_id']) or '').strip() if 'click_id' in cmap else ''
        if cid:
            if cid in cids: warn.append(f'feedback line {i + 2}: duplicate click_id {cid} - skipped'); continue
            cids.add(cid)
        rid = (r.get(cmap['rec_id']) or '').strip(); a = (r.get(cmap['action']) or '').strip()
        if not rid: continue
        al = a.lower()
        if al in ('photo', '拍照', '照片'):
            t = fb_ts(r.get(cmap['ts'])) if 'ts' in cmap else None
            k = (t or dt.datetime.min.replace(tzinfo=dt.timezone.utc), i)
            if rid not in PHOTOS or k >= PHOTOS[rid][0]: PHOTOS[rid] = (k, {kk: (vv or '').strip() for kk, vv in r.items() if kk})
            continue
        if is_photo(rid): warn.append(f'feedback line {i + 2}: {a!r} on photo row {rid} ignored (photos never set 是否采纳)'); continue
        act = 'adopt' if al in ADOPT else 'swap' if al in SWAP else None
        rb = (r.get(cmap['replaced_by']) or '').strip() if 'replaced_by' in cmap else ''
        if act == 'swap' and rb: shown.add(rb)
        if act: shown.add(rid); n += 1
        if not act: warn.append(f'feedback line {i + 2}: unknown action {a!r} for {rid} - skipped'); continue
        t = fb_ts(r.get(cmap['ts'])) if 'ts' in cmap else None
        if 'ts' in cmap and t is None and (r.get(cmap['ts']) or '').strip():
            warn.append(f'feedback line {i + 2}: unparseable timestamp {r.get(cmap["ts"])!r} - ordered as oldest')
        k = (t or dt.datetime.min.replace(tzinfo=dt.timezone.utc), i)  # ties -> file order
        if rid not in last or k >= last[rid][0]: last[rid] = (k, act)
    return {k: v[1] for k, v in last.items()}, shown, warn, n
PHOTOS = {}
RATE_E = lambda r: f'=IF(COUNTIFS(穿搭推荐记录!J:J,A{r},穿搭推荐记录!G:G,"<>")=0,"",D{r}/COUNTIFS(穿搭推荐记录!J:J,A{r},穿搭推荐记录!G:G,"<>"))'
class Sheet:
    def __init__(s, ws):
        s.ws = ws; s.col = {key(c.value): c.column for c in ws[1]}; s.free = []; s.rows = {}
        for r in range(2, ws.max_row + 1):
            a, b = ws.cell(r, 1).value, ws.cell(r, 2).value
            if blank(a) and blank(b): s.free.append(r)
            else: s.rows[r] = True
    def get(s, r, k): return s.ws.cell(r, s.col[k]).value
    def put(s, r, k, v): s.ws.cell(r, s.col[k]).value = v  # allows clearing (None)
    def append(s, vals):
        r = s.free.pop(0) if s.free else s.ws.max_row + 1
        for k, v in vals.items():
            if not blank(v): s.put(r, k, v)
        if blank(s.get(r, 'week_key')): s.put(r, 'week_key', wkf(r))
        s.rows[r] = True; return r
def main():
    recs = load_json(f'{FLOW}/outfit_recs.json', [])
    if isinstance(recs, dict): recs = recs.get('recs') or recs.get('records') or []
    wear = load_wear(); names = ev_names()
    wb = openpyxl.load_workbook(XL); ws0 = wb['穿搭推荐记录']; hdr_added = 0
    for h in ('角色(role)', '已展示(shown)'):  # new columns at END of header
        if key(h) not in {key(c.value) for c in ws0[1]}:
            c = ws0.cell(1, ws0.max_column + 1, h); src = ws0.cell(1, c.column - 1); hdr_added += 1
            c.font, c.fill, c.alignment, c.border = (copy(x) for x in (src.font, src.fill, src.alignment, src.border))
            ws0.column_dimensions[c.column_letter].width = 22 if key(h) == 'role' else 10
    if hdr_added and ws0.auto_filter.ref: ws0.auto_filter.ref = f'A1:{ws0.cell(1, ws0.max_column).column_letter}1'
    R = Sheet(ws0); W = Sheet(wb['穿着记录'])
    stats = {'穿搭推荐记录 新增': 0, '穿着记录 新增': 0, '穿搭推荐记录 回填单元格': 0, '跳过(rec_id 未在表中)': 0}
    # 1) recs
    rec_row = {str(R.get(r, 'rec_id')): r for r in R.rows if not blank(R.get(r, 'rec_id'))}
    for x in recs:
        rid = str(x.get('rec_id') or '').strip()
        if not rid or rid in rec_row: continue
        eid = x.get('event_id')
        rec_row[rid] = R.append({'rec_id': rid, 'date': todate(x.get('date')),
            'occasion': names.get(eid) or eid, 'event_id': eid, 'weather': weather(x.get('weather')),
            'item_ids': ','.join(str(i.get('id')) for i in x.get('items') or [] if isinstance(i, dict) and i.get('id')) or None,
            'source_bot': '电子衣橱', 'notes': x.get('reason'), 'role': role_of(x)})
        stats['穿搭推荐记录 新增'] += 1
    # 1b) backfill 角色 for every row (empty cells only)
    stats['角色回填'] = 0; rj = {str(x.get('rec_id')): x for x in recs if x.get('rec_id')}
    for rid, r in rec_row.items():
        if blank(R.get(r, 'role')):
            R.put(r, 'role', role_of(rj.get(rid, {'rec_id': rid}))); stats['角色回填'] += 1
    # 2) wear
    seen = set()
    for r in W.rows:
        if not blank(W.get(r, 'wear_id')): seen.add(('id', str(W.get(r, 'wear_id'))))
        seen.add(('dw', dstr(W.get(r, 'date')), str(W.get(r, 'wardrobe_id') or '')))
    for x in wear:
        k1 = ('id', x['wear_id']) if x.get('wear_id') else None
        k2 = ('dw', x.get('date', '')[:10], x.get('wardrobe_id', ''))
        if (k1 and k1 in seen) or (not k1 and k2 in seen): continue
        seen.update([k for k in (k1, k2) if k])
        W.append({'wear_id': x.get('wear_id'), 'date': todate(x.get('date')), 'wardrobe_id': x.get('wardrobe_id'),
            'name': x.get('name'), 'occasion': x.get('occasion'), 'event_id': x.get('event_id'), 'rec_id': x.get('rec_id'),
            'source': '推荐采纳' if x.get('accepted') in ('是', '部分') else '自选', 'notes': x.get('notes')})
        stats['穿着记录 新增'] += 1
    # 3) backfill
    by = {}
    for x in wear:
        rid = x.get('rec_id')
        if '照片记录' in (x.get('notes') or '') or is_photo(rid or ''): continue  # photo-derived wear never sets 是否采纳
        if rid: by.setdefault(rid, []).append(x)
    for rid, xs in by.items():
        r = rec_row.get(rid)
        if not r: stats['跳过(rec_id 未在表中)'] += 1; continue
        acc = next((x['accepted'] for x in xs if x.get('accepted') in ('是', '部分', '否')), None)
        rr = next((x['reject_reason'] for x in xs if x.get('reject_reason')), None)
        worn = ','.join(dict.fromkeys(x['wardrobe_id'] for x in xs if x.get('wardrobe_id') and x.get('accepted') != '无推荐')) or None
        for k, v in (('accepted', acc), ('reject_reason', rr), ('worn_ids', worn)):
            if v and blank(R.get(r, k)): R.put(r, k, v); stats['穿搭推荐记录 回填单元格'] += 1
    # 4) feedback clicks (Yidan's own) — may overwrite G/I; H untouched
    fb, shown, warns, nclk = load_feedback(); stats['反馈有效点击'] = nclk; stats['反馈改动单元格'] = 0; stats['已展示标记'] = 0; stats['反馈 rec_id 未在表中'] = 0
    for rid in sorted(shown):
        r = rec_row.get(rid)
        if r and R.get(r, 'shown') != '是': R.put(r, 'shown', '是'); stats['已展示标记'] += 1; print(f'change {rid} shown: -> 是')
        elif not r and rid not in fb:
            stats.setdefault('已展示待出现(rec_id 未在表中)', []).append(rid)
            print(f'feedback: shown rec_id {rid} not in sheet yet - will be marked once its row appears')
    for w in warns: print('WARN', w, file=sys.stderr)
    for rid, act in fb.items():
        r = rec_row.get(rid)
        if not r: stats['反馈 rec_id 未在表中'] += 1; print(f'feedback: rec_id {rid} not in sheet - skipped (no row created)'); continue
        g, i = R.get(r, 'accepted'), R.get(r, 'reject_reason')
        new = {'accepted': '是'} if act == 'adopt' else {'accepted': '否', 'reject_reason': '换一套'}
        if act == 'adopt' and str(i or '').strip() in ('换一套', '自选'): new['reject_reason'] = None
        for k, v in new.items():
            old = R.get(r, k)
            if (old if not blank(old) else None) != v:
                print(f'change {rid} {k}: {old!r} -> {v!r}'); R.put(r, k, v); stats['反馈改动单元格'] += 1
    # 4c) photo rows — never write 是否采纳 / 不采纳原因
    stats['照片行新增'] = 0; stats['照片备注更新'] = 0; stats['自选(拍照)标记'] = 0
    for rid, (_, p) in PHOTOS.items():
        st_ = p.get('match_status', ''); items = p.get('matched_items', '')
        ids = [x.strip() for x in re.split(r'[,;|\s]+', items) if x.strip()]
        idok = ids and all(re.fullmatch(r'[A-Za-z]{1,3}-\d+', x) for x in ids)
        r = rec_row.get(rid)
        if not r:
            note = ' | '.join(x for x in (p.get('note'), f"照片: {p['photo_paths']}" if p.get('photo_paths') else '',
                                          f'匹配单品: {items}' if items and not idok else '', f'匹配状态: {st_}' if st_ else '') if x)
            rec_row[rid] = R.append({'rec_id': rid, 'date': todate(p.get('date')), 'occasion': p.get('occasion') or p.get('event_name') or names.get(p.get('event_id')) or p.get('event_id'),
                'event_id': p.get('event_id') or None, 'item_ids': ','.join(ids) if idok else None, 'source_bot': '自拍上传',
                'notes': note or None, 'role': role_of({'rec_id': rid, 'role': 'user_photo'})})
            stats['照片行新增'] += 1; print(f'append photo row {rid} ({st_})'); continue
        if blank(R.get(r, 'role')): R.put(r, 'role', role_of({'rec_id': rid, 'role': 'user_photo'}))
        if idok and blank(R.get(r, 'item_ids')): R.put(r, 'item_ids', ','.join(ids)); stats['照片备注更新'] += 1
        n0 = str(R.get(r, 'notes') or '')
        if st_:
            n1 = re.sub(r'匹配状态: \w+', f'匹配状态: {st_}', n0) if '匹配状态: ' in n0 else ' | '.join(x for x in (n0, f'匹配状态: {st_}') if x)
            if n1 != n0: R.put(r, 'notes', n1); stats['照片备注更新'] += 1; print(f'change {rid} notes 匹配状态 -> {st_}')
    for rid in PHOTOS:
        x = photo_main(rid); r = rec_row.get(x)
        if not x or not r or fb.get(x) == 'adopt' or not blank(R.get(r, 'accepted')): continue
        # Yidan 2026-11-04: self-pick counts as not adopted, reason 自选 (a later adopt click wins and clears 自选)
        for k, v in (('accepted', '否'), ('reject_reason', '自选'), ('shown', '是')):
            if blank(R.get(r, k)) or (k == 'shown' and R.get(r, k) != '是'):
                R.put(r, k, v); stats['自选(拍照)标记'] += 1; print(f'change {x} {k}: -> {v!r} (自选拍照)')
        n0 = str(R.get(r, 'notes') or '')
        if '自选(拍照)' not in n0:
            R.put(r, 'notes', (n0 + ' | ' if n0 else '') + '自选(拍照)'); stats['自选(拍照)标记'] += 1; print(f'change {x} notes += 自选(拍照)')
    # 5) 采纳率 denominator = non-empty 是否采纳 only
    stats['采纳率公式更新'] = 0; M = wb['每周关键指标']
    for r in range(2, M.max_row + 1):
        e = M.cell(r, 5).value
        if isinstance(e, str) and e.replace(' ', '') == f'=IF(C{r}=0,"",D{r}/C{r})':
            M.cell(r, 5, RATE_E(r)); stats['采纳率公式更新'] += 1
    if stats['采纳率公式更新'] and '指标定义' in wb.sheetnames:
        for row in wb['指标定义'].iter_rows(min_row=2):
            if row[0].value == '推荐采纳率' and '已记录' not in str(row[2].value):
                row[1].value = '当周穿搭推荐被采纳的比例（只计「是否采纳」非空的推荐；未展示/未点击的留空，不进分子分母）。「是」计 1、「部分」计 0.5、「否」计 0。'
                row[2].value = '采纳数/已记录是否采纳的推荐数；采纳数=COUNTIFS(周次,是)+0.5*COUNTIFS(周次,部分)；分母=COUNTIFS(周次,是否采纳<>"")，为 0 时留空。'
    # 4d) keep 指标定义 text in sync with the self-pick rule (idempotent)
    DEF_B = '当周穿搭推荐被采纳的比例（只计「是否采纳」非空的推荐；未展示/未点击的留空，不进分子分母；照片行本身永不计入）。「是」计 1、「部分」计 0.5、「否」计 0。卡片上传了自拍实穿照片且未采纳的主推记为「否」，不采纳原因=自选；之后点「采纳」则改为「是」。'
    stats['指标定义更新'] = 0
    if '指标定义' in wb.sheetnames:
        for row in wb['指标定义'].iter_rows(min_row=2):
            if row[0].value == '推荐采纳率' and row[1].value != DEF_B: row[1].value = DEF_B; stats['指标定义更新'] += 1
    print(stats)
    changed = stats['指标定义更新'] + hdr_added + stats['照片行新增'] + stats['照片备注更新'] + stats['自选(拍照)标记'] + stats['角色回填'] + stats['已展示标记'] + stats['穿搭推荐记录 新增'] + stats['穿着记录 新增'] + stats['穿搭推荐记录 回填单元格'] + stats['反馈改动单元格'] + stats['采纳率公式更新']
    def done(wrote, bk=None):
        print('SYNC_SUMMARY ' + json.dumps(dict(stats, headers_added=hdr_added, dry_run=DRY, wrote=wrote, backup=bk), ensure_ascii=False))
        print(f'WROTE={int(wrote)}')
    if not changed or DRY: print('dry-run' if DRY else 'nothing to write', '- workbook not modified'); return done(False)
    bk = None
    if '--no-backup' not in A:
        bk = f"{BK_ROOT}/{dt.datetime.now(ZoneInfo('America/Los_Angeles')).strftime('%Y-%m-%d_%H%M')}"
        os.makedirs(bk, exist_ok=True)
        dst = f'{bk}/{os.path.basename(XL)}'
        if os.path.exists(dst): dst = f"{bk}/{os.path.basename(XL)[:-5]}_{dt.datetime.now().strftime('%S%f')}.xlsx"
        subprocess.run(['cp', '-a', XL, dst], check=True); print('backup:', dst); bk = dst
    wb.save(XL); print('saved', XL); done(True, bk)
if __name__ == '__main__': main()
