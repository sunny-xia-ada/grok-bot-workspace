#!/usr/bin/env python3
"""Sync flow files -> fashion-system.xlsx (append-only + empty-cell backfill, idempotent).
Order: 1) flow/outfit_recs.json -> Outfit recommendations (append, dedupe by rec_id)
       2) flow/wear_log.csv     -> Wear log (append, dedupe by wear_id, else date+wardrobe_id)
       3) backfill Outfit recommendations by rec_id from wear_log: Adopted? ( is /part/not;  no Recommended ignored),
          Reason not adopted, actual outfit item number (comma-joined wardrobe_ids) — only EMPTY cells.
       4) flow/outfit_feedback.csv (Adopt/Try another look clicks) -> Adopted?/Reason not adopted by rec_id, last click wins
          (OVERWRITES G/I; never touches H). Unknown action -> warn+skip; unknown rec_id -> report only.
          Final format: click_id (dedupe), timestamp_pt, rec_id, action adopt|swap, replaced_by_rec_id
          (swapped-in outfit -> Shown= is , Adopted? left blank until its own click).
          action=photo rows (rec_id <main>-P-<id> or P-<date>-<id>): never touch Adopted?/rate; append the photo row if
          missing (character self-photo worn look), keep its notes match with  status current; self-pick: card-linked photo for main X, latest X click not adopt, Adopted? blank -> not/self-chosen + Shown= is  + note
          and blank Adopted? -> append ' self-chosen (photos)' to X’s notes (text only).
       4b) character (role) M = main pick / alternate (<alt_of>) (backfill empty), Shown (shown) N =  is  when shown/clicked.
       5) Weekly KPIs E Adopt  rate denominator = recs with non-empty Adopted? (formula migration).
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
        m = x.get('alt_of') or x.get('main_rec_id') or photo_main(rid); return f' self-photo worn look ({m})' if m else ' self-photo worn look'
    if role == 'shuffled' or (not role and SHUF_RE.match(rid)):
        return f" shuffled look ({x.get('alt_of') or (SHUF_RE.match(rid).group(1) if SHUF_RE.match(rid) else '')})"
    alt = x.get('alt_of') or (re.sub(r'-A\d+$', '', rid) if re.search(r'-A\d+$', rid) else None)
    return f' alternate ({alt})' if (role in ('alternative', 'alternate', ' alternate') or alt) else ' main pick'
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
FB_ALIAS = {'rec_id': ('rec_id', 'recid', 'rec', ' Recommended number'), 'event_id': ('event_id', 'eventid', 'event', ' events number'),
            'replaced_by': ('replaced_by_rec_id', 'replaced_by', 'swapped_in', ' replace swap  for'), 'click_id': ('click_id', 'clickid', ' tap hit number'),
            'action': ('action', 'act', 'click', 'button', ' move work', ' operate work'), 'ts': ('timestamp_pt', 'timestamp', 'time', 'ts', 'datetime', 'clicked_at', ' time', ' time poke')}
ADOPT = {'adopt', 'adopted', 'accept', 'accepted', 'yes', 'y', 'yes', ' Adopt'}
SWAP = {'swap', 'reject', 'rejected', 'no', 'n', 'no', ' Try another look', ' swap'}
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
        if al in ('photo', ' photos', ' photos'):
            t = fb_ts(r.get(cmap['ts'])) if 'ts' in cmap else None
            k = (t or dt.datetime.min.replace(tzinfo=dt.timezone.utc), i)
            if rid not in PHOTOS or k >= PHOTOS[rid][0]: PHOTOS[rid] = (k, {kk: (vv or '').strip() for kk, vv in r.items() if kk})
            continue
        if is_photo(rid): warn.append(f'feedback line {i + 2}: {a!r} on photo row {rid} ignored (photos never set Adopted?)'); continue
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
RATE_E = lambda r: f'=IF(COUNTIFS(Outfit recommendations!J:J,A{r},Outfit recommendations!G:G,"<>")=0,"",D{r}/COUNTIFS(Outfit recommendations!J:J,A{r},Outfit recommendations!G:G,"<>"))'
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
    wb = openpyxl.load_workbook(XL); ws0 = wb[' Outfit recommendations']; hdr_added = 0
    for h in (' character (role)', ' Shown (shown)'):  # new columns at END of header
        if key(h) not in {key(c.value) for c in ws0[1]}:
            c = ws0.cell(1, ws0.max_column + 1, h); src = ws0.cell(1, c.column - 1); hdr_added += 1
            c.font, c.fill, c.alignment, c.border = (copy(x) for x in (src.font, src.fill, src.alignment, src.border))
            ws0.column_dimensions[c.column_letter].width = 22 if key(h) == 'role' else 10
    if hdr_added and ws0.auto_filter.ref: ws0.auto_filter.ref = f'A1:{ws0.cell(1, ws0.max_column).column_letter}1'
    R = Sheet(ws0); W = Sheet(wb[' Wear log'])
    stats = {' Outfit recommendations add': 0, ' Wear log add': 0, ' Outfit recommendations backfill cells': 0, ' skip (rec_id  not at in the table)': 0}
    # 1) recs
    rec_row = {str(R.get(r, 'rec_id')): r for r in R.rows if not blank(R.get(r, 'rec_id'))}
    for x in recs:
        rid = str(x.get('rec_id') or '').strip()
        if not rid or rid in rec_row: continue
        eid = x.get('event_id')
        rec_row[rid] = R.append({'rec_id': rid, 'date': todate(x.get('date')),
            'occasion': names.get(eid) or eid, 'event_id': eid, 'weather': weather(x.get('weather')),
            'item_ids': ','.join(str(i.get('id')) for i in x.get('items') or [] if isinstance(i, dict) and i.get('id')) or None,
            'source_bot': ' digital wardrobe', 'notes': x.get('reason'), 'role': role_of(x)})
        stats[' Outfit recommendations add'] += 1
    # 1b) backfill character for every row (empty cells only)
    stats[' role backfill'] = 0; rj = {str(x.get('rec_id')): x for x in recs if x.get('rec_id')}
    for rid, r in rec_row.items():
        if blank(R.get(r, 'role')):
            R.put(r, 'role', role_of(rj.get(rid, {'rec_id': rid}))); stats[' role backfill'] += 1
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
            'source': ' Recommended Adopt' if x.get('accepted') in ('yes', ' part') else ' self-chosen', 'notes': x.get('notes')})
        stats[' Wear log add'] += 1
    # 3) backfill
    by = {}
    for x in wear:
        rid = x.get('rec_id')
        if ' photo records' in (x.get('notes') or '') or is_photo(rid or ''): continue  # photo-derived wear never sets Adopted?
        if rid: by.setdefault(rid, []).append(x)
    for rid, xs in by.items():
        r = rec_row.get(rid)
        if not r: stats[' skip (rec_id  not at in the table)'] += 1; continue
        acc = next((x['accepted'] for x in xs if x.get('accepted') in ('yes', ' part', 'no')), None)
        rr = next((x['reject_reason'] for x in xs if x.get('reject_reason')), None)
        worn = ','.join(dict.fromkeys(x['wardrobe_id'] for x in xs if x.get('wardrobe_id') and x.get('accepted') != ' no Recommended')) or None
        for k, v in (('accepted', acc), ('reject_reason', rr), ('worn_ids', worn)):
            if v and blank(R.get(r, k)): R.put(r, k, v); stats[' Outfit recommendations backfill cells'] += 1
    # 4) feedback clicks (Yidan’s own) — may overwrite G/I; H untouched
    fb, shown, warns, nclk = load_feedback(); stats[' feedback has effect tap hit'] = nclk; stats[' feedback-edit cells'] = 0; stats[' Shown mark'] = 0; stats[' feedback rec_id  not at in the table'] = 0
    for rid in sorted(shown):
        r = rec_row.get(rid)
        if r and R.get(r, 'shown') != 'yes': R.put(r, 'shown', 'yes'); stats[' Shown mark'] += 1; print(f'change {rid} shown: ->  is ')
        elif not r and rid not in fb:
            stats.setdefault(' Shown wait out now (rec_id  not at in the table)', []).append(rid)
            print(f'feedback: shown rec_id {rid} not in sheet yet - will be marked once its row appears')
    for w in warns: print('WARN', w, file=sys.stderr)
    for rid, act in fb.items():
        r = rec_row.get(rid)
        if not r: stats[' feedback rec_id  not at in the table'] += 1; print(f'feedback: rec_id {rid} not in sheet - skipped (no row created)'); continue
        g, i = R.get(r, 'accepted'), R.get(r, 'reject_reason')
        new = {'accepted': 'yes'} if act == 'adopt' else {'accepted': 'no', 'reject_reason': ' Try another look'}
        if act == 'adopt' and str(i or '').strip() in (' Try another look', ' self-chosen'): new['reject_reason'] = None
        for k, v in new.items():
            old = R.get(r, k)
            if (old if not blank(old) else None) != v:
                print(f'change {rid} {k}: {old!r} -> {v!r}'); R.put(r, k, v); stats[' feedback-edit cells'] += 1
    # 4c) photo rows — never write Adopted? / Reason not adopted
    stats[' added on the photo row'] = 0; stats[' photos notes update'] = 0; stats[' self-chosen (photos) mark'] = 0
    for rid, (_, p) in PHOTOS.items():
        st_ = p.get('match_status', ''); items = p.get('matched_items', '')
        ids = [x.strip() for x in re.split(r'[,;|\s]+', items) if x.strip()]
        idok = ids and all(re.fullmatch(r'[A-Za-z]{1,3}-\d+', x) for x in ids)
        r = rec_row.get(rid)
        if not r:
            note = ' | '.join(x for x in (p.get('note'), f" photos: {p['photo_paths']}" if p.get('photo_paths') else '',
                                          f' match with  item: {items}' if items and not idok else '', f' match with  status: {st_}' if st_ else '') if x)
            rec_row[rid] = R.append({'rec_id': rid, 'date': todate(p.get('date')), 'occasion': p.get('occasion') or p.get('event_name') or names.get(p.get('event_id')) or p.get('event_id'),
                'event_id': p.get('event_id') or None, 'item_ids': ','.join(ids) if idok else None, 'source_bot': ' self shoot  on  send',
                'notes': note or None, 'role': role_of({'rec_id': rid, 'role': 'user_photo'})})
            stats[' added on the photo row'] += 1; print(f'append photo row {rid} ({st_})'); continue
        if blank(R.get(r, 'role')): R.put(r, 'role', role_of({'rec_id': rid, 'role': 'user_photo'}))
        if idok and blank(R.get(r, 'item_ids')): R.put(r, 'item_ids', ','.join(ids)); stats[' photos notes update'] += 1
        n0 = str(R.get(r, 'notes') or '')
        if st_:
            n1 = re.sub(r' match with  status: \w+', f' match with  status: {st_}', n0) if ' match with  status: ' in n0 else ' | '.join(x for x in (n0, f' match with  status: {st_}') if x)
            if n1 != n0: R.put(r, 'notes', n1); stats[' photos notes update'] += 1; print(f'change {rid} notes match with  status -> {st_}')
    for rid in PHOTOS:
        x = photo_main(rid); r = rec_row.get(x)
        if not x or not r or fb.get(x) == 'adopt' or not blank(R.get(r, 'accepted')): continue
        # Yidan 2026-11-04: self-pick counts as not adopted, reason self-chosen (a later adopt click wins and clears self-chosen)
        for k, v in (('accepted', 'no'), ('reject_reason', ' self-chosen'), ('shown', 'yes')):
            if blank(R.get(r, k)) or (k == 'shown' and R.get(r, k) != 'yes'):
                R.put(r, k, v); stats[' self-chosen (photos) mark'] += 1; print(f'change {x} {k}: -> {v!r} (self-chosen photos)')
        n0 = str(R.get(r, 'notes') or '')
        if ' self-chosen (photos)' not in n0:
            R.put(r, 'notes', (n0 + ' | ' if n0 else '') + ' self-chosen (photos)'); stats[' self-chosen (photos) mark'] += 1; print(f'change {x} notes += self-chosen (photos)')
    # 5) Adopt  rate denominator = non-empty Adopted? only
    stats[' Adopt rate-formula update'] = 0; M = wb[' Weekly KPIs']
    for r in range(2, M.max_row + 1):
        e = M.cell(r, 5).value
        if isinstance(e, str) and e.replace(' ', '') == f'=IF(C{r}=0,"",D{r}/C{r})':
            M.cell(r, 5, RATE_E(r)); stats[' Adopt rate-formula update'] += 1
    if stats[' Adopt rate-formula update'] and ' Metric definitions' in wb.sheetnames:
        for row in wb[' Metric definitions'].iter_rows(min_row=2):
            if row[0].value == ' Adoption rate' and ' Saved' not in str(row[2].value):
                row[1].value = ' when week Outfit recs   Adopt   compared  example ( only  plan"Adopted?" not empty  Recommended;  not  exhibit  show/ not  tap hit leave blank,  not  enter   mother). " is " plan 1, "part" plan 0.5, " not" plan 0. '
                row[2].value = ' Adopt  number/Saved Adopted?  Recommended  number; Adopt  number=COUNTIFS(week number, is )+0.5*COUNTIFS(week number,part);  mother=COUNTIFS(week number,Adopted?<>""),  for 0  time leave blank. '
    # 4d) keep Metric definitions text in sync with the self-pick rule (idempotent)
    DEF_B = ' when week Outfit recs   Adopt   compared  example ( only  plan"Adopted?" not empty  Recommended;  not  exhibit  show/ not  tap hit leave blank,  not  enter   mother; the photo row itself is never counted). " is " plan 1, "part" plan 0.5, " not" plan 0. card photo  on  send   self-photo worn look photos  and  not Adopt   main pick  note  for" not", Reason not adopted=self-chosen; of after  tap"Adopt" rule change  for" is ". '
    stats[' Metric definitions update'] = 0
    if ' Metric definitions' in wb.sheetnames:
        for row in wb[' Metric definitions'].iter_rows(min_row=2):
            if row[0].value == ' Adoption rate' and row[1].value != DEF_B: row[1].value = DEF_B; stats[' Metric definitions update'] += 1
    print(stats)
    changed = stats[' Metric definitions update'] + hdr_added + stats[' added on the photo row'] + stats[' photos notes update'] + stats[' self-chosen (photos) mark'] + stats[' role backfill'] + stats[' Shown mark'] + stats[' Outfit recommendations add'] + stats[' Wear log add'] + stats[' Outfit recommendations backfill cells'] + stats[' feedback-edit cells'] + stats[' Adopt rate-formula update']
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
