#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Daily wardrobe refresh.

Merges Outlook calendar events with radar-confirmed events, archives dropped
recs (never deletes), keeps valid recs for unchanged events, picks new outfits
when needed, refreshes weather, rebuilds page data and the feedback allowlist.

Usage (America/Los_Angeles):
  python3 /workspace/wardrobe/daily_refresh.py
  python3 /workspace/wardrobe/daily_refresh.py --skip-images
  python3 /workspace/wardrobe/daily_refresh.py --no-build
  python3 /workspace/wardrobe/daily_refresh.py --deploy-site

Does not deploy the yidan-outfit-feedback Vercel API (no CLI on this box).
After a successful run, redeploy that project only, then push Pages
(or pass --deploy-site). See /workspace/data/flow/daily_outfit_refresh.md.
"""
from __future__ import annotations
import argparse, csv, datetime as dt, json, os, re, shutil, subprocess, sys, urllib.request
from collections import defaultdict
from copy import deepcopy
from zoneinfo import ZoneInfo

PT = ZoneInfo('America/Los_Angeles')
W = '/workspace/wardrobe/'
F = '/workspace/data/flow/'
OF = '/workspace/outfit-feedback/'
CAL_PATH = F + 'calendar_events.json'
RADAR_PATH = F + 'events_for_outfits.json'
CONFIRMED_PATH = F + 'confirmed.txt'
RECS_PATH = F + 'outfit_recs.json'
INV_JSON = W + 'inventory.json'
INV_CSV = W + 'inventory.csv'
RESALE_PATH = W + 'resale_candidates.csv'
PAGE_EVENTS = F + 'page_events.json'
PAGE_VERSION = F + 'page_version.txt'
LOG_PATH = F + 'outfit_refresh_log.json'
WX_DAILY = W + '_wx_daily.json'
WX_HOURLY = W + '_wx_hourly.json'
WX_SODO = W + '_wx_sodo.json'
WXSUM = W + '_wxsum.json'
WXMETA = W + '_wxmeta.json'
MISSING_PATH = W + '_missing.json'

BELLEVUE = (47.61, -122.20, 'Bellevue 47.61,-122.20')
SODO = (47.58, -122.334, 'Showbox SoDo 47.58,-122.334')
STALE_HOURS = 24

sys.path.insert(0, W)
import pools as PL  # noqa: E402

CONFIRMED_STATUSES = {'confirmed', 'going', ' confirmed', ' already confirmed you’re going'}
NAME_ALIASES = (
    (re.compile(r'boynextdoor|boy next door|bnd', re.I), 'boynextdoor'),
    (re.compile(r'looks can kill|\bive\b', re.I), 'ive-looks-can-kill'),
    (re.compile(r'xg depends|kpop\s*-?\s*xg', re.I), 'kpop-xg'),
    (re.compile(r'old school hiphop.*plus|hiphop - beginner plus', re.I), 'osh-plus'),
    (re.compile(r'old school hiphop', re.I), 'osh'),
    (re.compile(r'jazz\s*funk|jazzfunk', re.I), 'jazzfunk'),
    (re.compile(r'power jazz', re.I), 'powerjazz'),
    (re.compile(r'choreograph', re.I), 'choreo'),
)

GROUP_META = [
    ('hiphop', ' Hip-hop class', 'bunny_sleep', 0, ' Hip-hop: loose top + pants'),
    ('jazzfunk', ' Jazz Funk class', 'bunny_peek', 0, ' Korean Jazz Funk: fitted short top + loose jeans'),
    ('kpop', ' K-pop class', 'bunny_dance', 0, ' loose, cool, and easy to move in'),
    ('choreo', ' Choreography class', 'bunny_dance', 0, ' choreography: its own group,  good events'),
    ('powerjazz', ' Power Jazz class', 'bunny_peek', 0, ' Power Jazz class'),
    ('heels', ' Heels class', 'bunny_peek', 0, 'Heels: fitted / romper  feel top + mini skirt or shorts'),
    ('concert', ' concert', 'bunny_umbrella', 1, ' indoor standing-room ticket: comfortable enough to stand in all night, watch for rain on the way there and back'),
    ('social', ' gathering / social', 'bunny_peek', 0, ' birthday, gathering, dinner: everyday good for going out see outfit, don’t wear athletic clothes / leggings'),
    ('online', ' other events', 'bear_laptop', 0, ' comfortable, occasion suitable'),
]
CLASS_RULES = {'hiphop', 'jazzfunk', 'kpop', 'choreo', 'powerjazz', 'heels', 'online'}


def now_pt() -> dt.datetime:
    return dt.datetime.now(PT).replace(microsecond=0)


def iso_pt(t: dt.datetime) -> str:
    return t.astimezone(PT).replace(microsecond=0).isoformat()


def parse_iso(s):
    if not s:
        return None
    x = dt.datetime.fromisoformat(s.replace('Z', '+00:00'))
    if x.tzinfo is None:
        x = x.replace(tzinfo=PT)
    return x.astimezone(PT)


def file_meta(path):
    st = os.stat(path)
    mtime = dt.datetime.fromtimestamp(st.st_mtime, PT).replace(microsecond=0)
    generated_at = None
    try:
        with open(path, encoding='utf-8') as f:
            data = json.load(f)
        generated_at = data.get('generated_at')
    except Exception:
        data = None
    return {'path': path, 'mtime_pt': iso_pt(mtime), 'mtime_epoch': int(st.st_mtime),
            'generated_at': generated_at, 'data': data}


def load_confirmed_ids():
    ids = set()
    if os.path.exists(CONFIRMED_PATH):
        for line in open(CONFIRMED_PATH, encoding='utf-8'):
            s = line.strip()
            if s and not s.startswith('#'):
                ids.add(s)
    return ids


def is_confirmed(ev, confirmed_ids):
    st = str(ev.get('status') or '').strip().lower()
    if st in {x.lower() for x in CONFIRMED_STATUSES}:
        return True
    if ev.get('id') in confirmed_ids or ev.get('radar_id') in confirmed_ids:
        return True
    return False


def alias(name, ev_id=''):
    s = f'{name or ""} {ev_id or ""}'
    for rx, key in NAME_ALIASES:
        if rx.search(s):
            return key
    norm = re.sub(r'[^a-z0-9\u4e00-\u9fff]+', '', (name or '').lower())
    return norm or ev_id


def place_short(place):
    p = place or ''
    if re.search(r"Tina|156th", p, re.I):
        return "Tina’s Dance Studios  ·  655 156th Ave SE, Bellevue"
    if re.search(r'Coffee Dance|Northup', p, re.I):
        return 'Coffee Dance  ·  12021 Northup Way suite 202, Bellevue'
    if re.search(r'Showbox|SoDo|1st Ave', p, re.I):
        return 'Showbox SoDo  ·  1700 1st Ave S, Seattle'
    return p


def infer_rule(name='', scene='', ev_id=''):
    return PL.infer_rule(name, scene, ev_id)


def group_of(rule):
    return rule if rule in {g[0] for g in GROUP_META} else 'online'


def same_event(a, b):
    """True if a calendar event and a radar event are the same occurrence."""
    if a.get('id') and a['id'] == b.get('id'):
        return True
    da, db = a.get('date'), b.get('date')
    if da and db and da != db:
        return False
    sa, sb = parse_iso(a.get('start')), parse_iso(b.get('start'))
    close = False
    if sa and sb:
        close = abs((sa - sb).total_seconds()) <= 90 * 60
    aliases = alias(a.get('name'), a.get('id')) == alias(b.get('name'), b.get('id'))
    # strong name match on the same date is enough (concert start often differs)
    if aliases and da == db:
        return True
    if close and da == db:
        # weaker name overlap
        def toks(n):
            return set(re.findall(r'[a-z0-9]+|[\u4e00-\u9fff]+', (n or '').lower()))
        ta, tb = toks(a.get('name')), toks(b.get('name'))
        if ta and tb and (ta & tb):
            return True
    return False


def event_ended(ev, now):
    end = parse_iso(ev.get('end')) or parse_iso(ev.get('start'))
    if end:
        return end <= now
    d = ev.get('date')
    return bool(d and d < now.date().isoformat())


def merge_event_set(cal, radar, confirmed_ids, now):
    cal_events = list((cal or {}).get('events') or [])
    radar_events = list((radar or {}).get('events') or [])
    radar_conf = [e for e in radar_events if is_confirmed(e, confirmed_ids)]
    used_radar = set()
    merged = []
    for c in cal_events:
        hit = None
        for r in radar_conf:
            if r['id'] in used_radar:
                continue
            if same_event(c, r):
                hit = r
                break
        ev = deepcopy(c)
        ev['id'] = c.get('id') or (hit['id'] if hit else None)
        sources = ['calendar']
        if hit:
            sources.append('radar:' + hit['id'])
            used_radar.add(hit['id'])
            if not ev.get('place') and hit.get('place'):
                ev['place'] = hit['place']
            if not ev.get('scene') and hit.get('scene'):
                ev['scene'] = hit['scene']
            ev['radar_id'] = hit['id']
        ev['sources'] = sources
        merged.append(ev)
    for r in radar_conf:
        if r['id'] in used_radar:
            continue
        ev = deepcopy(r)
        ev['sources'] = ['radar']
        ev['radar_id'] = r['id']
        merged.append(ev)
    upcoming = []
    dropped_past = []
    for ev in merged:
        if event_ended(ev, now):
            dropped_past.append(ev)
        else:
            upcoming.append(ev)
    upcoming.sort(key=lambda e: (e.get('start') or e.get('date') or '', e.get('id') or ''))
    return upcoming, dropped_past, radar_conf


def classify(ev):
    rule = infer_rule(ev.get('name', ''), ev.get('scene', ''), ev.get('id', ''))
    if ev.get('id') in PL.RULES:
        rule = PL.RULES[ev['id']]
    return rule


def fmt_hours(start, end):
    def f(s, ampm=True):
        t = parse_iso(s)
        if not t:
            return ''
        h, m = t.hour, t.minute
        suf = ' AM' if h < 12 else ' PM'
        h12 = h % 12 or 12
        body = f'{h12}:{m:02d}' if m else f'{h12}:{m:02d}'
        return body + suf if ampm else f'{h:02d}:{m:02d}'
    a, b = f(start), f(end)
    # compact 6:00 PM–7:30 PM -> 6:00–7:30 PM when same half
    if a and b and a[-2:] == b[-2:]:
        return a[:-3] + '–' + b
    if a and b:
        return a + '–' + b
    return a or b or ''


def rain_sentence(pct, when=' Tonight'):
    if pct is None:
        return ''
    if pct >= 70:
        return f'{when} heavy rain(rainfall about  {pct}%), wardrobe no rain protection outerwear, please bring an umbrella or raincoat. '
    if pct >= 40:
        return f'{when} rainfall about  {pct}%, wardrobe no rain protection outerwear, please bring an umbrella for the trip or raincoat. '
    if pct >= 20:
        return f'{when} some chance of rain( about  {pct}%), an umbrella is recommended. '
    return ''


RAIN_BIT = re.compile(
    r'(?:Tonight|that day|after the show)[^. ]{0,40}(?:rainfall|below rain|heavy rain)[^. ]*. |'
    r'(?:round trip|after the show)?please bring an umbrella or raincoat. |'
    r' an umbrella is recommended. |'
    r' below rain. '
)


def refresh_reason_weather(reason, pct, when=' Tonight'):
    base = RAIN_BIT.sub('', reason or '').rstrip('. ').rstrip()
    extra = rain_sentence(pct, when)
    if not extra:
        return (base + '. ') if base and not base.endswith('. ') else base
    if base:
        return base + '. ' + extra
    return extra


def fetch_open_meteo(lat, lon, start, end, hourly=True, celsius=False):
    parts = [
        f'https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}',
        'daily=temperature_2m_min,temperature_2m_max,precipitation_sum,precipitation_probability_max,weather_code',
        'timezone=America/Los_Angeles',
        f'start_date={start}', f'end_date={end}',
    ]
    if hourly:
        parts.append('hourly=temperature_2m,precipitation_probability,precipitation')
    if not celsius:
        parts.append('temperature_unit=fahrenheit')
        parts.append('precipitation_unit=mm')
    url = '&'.join(parts[:1] + parts[1:])
    # first item already has '?', join the rest with &
    url = parts[0] + '&' + '&'.join(parts[1:])
    with urllib.request.urlopen(url, timeout=30) as resp:
        return json.load(resp)


def wx_window(hourly, start_iso, end_iso, pad_hours=0):
    start = parse_iso(start_iso)
    end = parse_iso(end_iso) or start
    if not start:
        return None
    lo = start - dt.timedelta(hours=pad_hours)
    hi = end + dt.timedelta(hours=pad_hours)
    temps, rains = [], []
    for i, t in enumerate(hourly['time']):
        ts = dt.datetime.fromisoformat(t).replace(tzinfo=PT)
        slot_end = ts + dt.timedelta(hours=1)
        # include any hourly slot that overlaps [lo, hi]
        if ts < hi and slot_end > lo:
            temps.append(hourly['temperature_2m'][i])
            rains.append(hourly['precipitation_probability'][i])
    if not temps:
        # fall back to the start hour
        for i, t in enumerate(hourly['time']):
            if t.startswith(start.date().isoformat()) and int(t[11:13]) == start.hour:
                temps.append(hourly['temperature_2m'][i])
                rains.append(hourly['precipitation_probability'][i])
    if not temps:
        return None
    tmin, tmax = round(min(temps)), round(max(temps))
    rp = int(max(rains))
    summary = (f'{tmin}°F, chance of rain {rp}%' if tmin == tmax
               else f'{tmin}–{tmax}°F, chance of rain {rp}%')
    return dict(temp_f_min=tmin, temp_f_max=tmax, rain_chance_pct=rp, summary=summary)


def wmo_text(code, mm, pmax):
    # short Chinese label for the daily strip
    if mm is None:
        mm = 0
    if pmax is None:
        pmax = 0
    if mm >= 10 or (code and code >= 63 and mm >= 5):
        return ' moderate rain' + (', a fairly wet day' if mm >= 10 else '')
    if mm >= 2 or (pmax >= 50 and mm >= 0.5) or (code and 50 <= (code or 0) <= 62):
        return ' light rain'
    if pmax >= 40 or (code and 50 <= (code or 0) < 60):
        return ' light rain possible'
    if code in (0, 1):
        return ' sunny, dry'
    if code in (2, 3):
        return ' cloudy, dry' if mm < 0.2 else ' cloudy'
    return ' cloudy'


def build_wxsum(daily_c, today, last_date):
    WK = ' one  two  three  four  five  six  '
    out = []
    times = daily_c['time']
    for i, ds in enumerate(times):
        if ds < today or ds > last_date:
            continue
        d = dt.date.fromisoformat(ds)
        lo = round(daily_c['temperature_2m_min'][i])
        hi = round(daily_c['temperature_2m_max'][i])
        mm = daily_c['precipitation_sum'][i]
        pmax = daily_c.get('precipitation_probability_max', [None] * len(times))[i]
        wc = daily_c.get('weather_code', [None] * len(times))[i]
        t = wmo_text(wc, mm, pmax)
        if mm and mm == max(daily_c['precipitation_sum'][j] for j, ds2 in enumerate(times)
                            if today <= ds2 <= last_date) and mm >= 8:
            if ' wettest' not in t:
                t = t.replace(', a fairly wet day', '') + ', wettest day'
        out.append(dict(d=f'{d.month}/{d.day}', w='week' + WK[d.weekday()],
                        lo=lo, hi=hi, t=t, mm=mm))
    return out


def wx_intro(summ, fetched):
    if not summ:
        return ' no new forecast yet. ', f'Open-Meteo, {fetched} fetch the report. ', None
    lo = min(s['lo'] for s in summ)
    hi = max(s['hi'] for s in summ)
    first, last = summ[0], summ[-1]
    wet = [s for s in summ if (s.get('mm') or 0) >= 1]
    parts = [f"{first['d']}–{last['d']}  about  {lo}–{hi}°C. "]
    if wet:
        wet_s = ', '.join(s['d'] for s in wet)
        worst = max(wet, key=lambda s: s.get('mm') or 0)
        extra = f"{wet_s} rain"
        if (worst.get('mm') or 0) >= 8:
            extra += f"({worst['d']} wettest,  about  {worst['mm']:.0f} mm)"
        extra += ', please bring an umbrella when you go out. '
        parts.append(extra)
    else:
        parts.append(' mostly dry. ')
    intro = ''.join(parts)
    src = f"{first['d']}–{last['d']}  for {fetched} taken Open-Meteo forecast(Bellevue / Showbox SoDo), check again closer to the date if anything changes see. "
    return intro, src, None


def transition_notes(events):
    notes = {e['id']: [] for e in events}
    ordered = sorted(events, key=lambda e: (e.get('start') or e.get('date') or '', e['id']))
    for a, b in zip(ordered, ordered[1:]):
        if a.get('date') != b.get('date'):
            continue
        ea, sb = parse_iso(a.get('end') or a.get('start')), parse_iso(b.get('start'))
        if not ea or not sb:
            continue
        gap = (sb - ea).total_seconds() / 60
        if gap < -15 or gap > 120:
            continue
        pa, pb = place_short(a.get('place')), place_short(b.get('place'))
        same = pa == pb
        a_end = parse_iso(a.get('end'))
        end_hm = a_end.strftime('%-I:%M').replace(' 0', ' ') if a_end else ''
        if same and gap <= 20:
            notes[a['id']].append(f' below class {end_hm} the same classroom right after {b["name"]},  swap top  and  pants and you’re done. ')
            notes[b['id']].append(f' right after the previous {a["name"]}, the same classroom, a quick change between classes top  and  pants. ')
        else:
            notes[a['id']].append(f' end then you have to rush to {pb}   {b["name"]}, please leave time for travel time. ')
            notes[b['id']].append(f' the previous event {a["name"]} end come later; the previous look can be left in the car to change. ')
            if 'Showbox' in pb or 'concert' in (b.get('rule') or ''):
                notes[a['id']][-1] = (
                    f' class {end_hm} end, then you have to rush to {pb} see {b["name"]}, '
                    'Bellevue  to SoDo  large about  25–40  minutes,  please below leave right after class; concert that look can be left in the car to change. '
                )
    return notes


def next_nn(recs, date):
    used = set()
    rx = re.compile(r'^R-' + date.replace('-', '') + r'-(\d+)')
    for r in recs:
        m = rx.match(r.get('rec_id') or '')
        if m:
            used.add(int(m.group(1)))
    n = 1
    while n in used:
        n += 1
    return n


def next_alt_suffix(recs, primary_id):
    used = set()
    rx = re.compile(r'^' + re.escape(primary_id) + r'-A(\d+)$')
    for r in recs:
        m = rx.match(r.get('rec_id') or '')
        if m:
            used.add(int(m.group(1)))
    n = 1
    while n in used:
        n += 1
    return n


def recency_key(item, today):
    lr = item.get('last_recommended') or ''
    # never recommended first, then oldest last_recommended, then stable hash
    return (0 if not lr else 1, lr or '0000-00-00', PL._h(item['id']))


def pick_items(rule, inv_by_id, used, resale, today, weather, is_class):
    """Pick 1 top + 1 bottom, optional outer / bag / shoes. Deterministic."""
    cands = {'t': [], 'b': [], 'o': [], 'g': [], 's': []}
    for x in inv_by_id.values():
        if x['id'] in used or x['id'] in resale:
            continue
        if x.get('status') != 'shipped' or str(x['id']).startswith('P-'):
            continue
        k = PL.kind(x)
        fam = PL.family(x)
        if not k or not fam:
            continue
        ok = {
            't': lambda: PL.ok_top(rule, x),
            'b': lambda: PL.ok_bottom(rule, x),
            'o': lambda: (x['id'] in PL.DANCE_OUTERS) if rule not in ('online', 'concert', 'social') else (rule in ('concert', 'social')),
            'g': lambda: rule == 'concert' and x['id'] in PL.BAGS_OK,   # bags/shoes are scarce: reserved for concerts
            's': lambda: rule == 'concert' and x['id'] in PL.SHOES_OK,
        }[k]()
        if ok:
            cands[k].append(x)
    for k in cands:
        cands[k].sort(key=lambda x: recency_key(x, today))
    if not cands['t'] or not cands['b']:
        return None
    pair = None
    for t in cands['t']:
        tf = PL.family(t)
        for b in cands['b']:
            bf = PL.family(b)
            if PL.pal_ok([('t', tf), ('b', bf)]):
                pair = (t, b)
                break
        if pair:
            break
    if not pair:
        return None
    t, b = pair
    items = [t, b]
    fams = [('t', PL.family(t)), ('b', PL.family(b))]
    # outer only if cold (under 45 F) and class/concert allows
    tmin = (weather or {}).get('temp_f_min')
    if tmin is not None and tmin <= 45 and cands['o'] and not is_class:
        pass
    if tmin is not None and tmin <= 45:
        for o in cands['o']:
            nf = fams + [('o', PL.family(o))]
            if PL.pal_ok(nf):
                items.append(o)
                fams = nf
                break
    if rule == 'concert':
        for k in 'sg':  # shoes then bag
            for x in cands[k]:
                nf = fams + [(k, PL.family(x))]
                if PL.pal_ok(nf):
                    items.append(x)
                    fams = nf
                    break
    return items


def title_and_palette(items):
    bits, fams = [], []
    for x in items:
        fam = PL.family(x)
        bits.append(PL.zh(x, fam) or x['product_name'])
        if PL.kind(x) != 's' and fam:
            fams.append(fam)
    # unique family order, shoes already skipped
    seen, pal = [], []
    for f in fams:
        if f not in seen:
            seen.append(f)
            pal.append(PL.FAM_ZH.get(f, f))
    if len(pal) >= 3:
        pal_s = ' + '.join(pal[:2]) + '(' + ', '.join(pal[2:]) + ')'
    else:
        pal_s = ' + '.join(pal)
    return ' + '.join(bits), pal_s


def reason_for(ev, items, title):
    rule = ev['rule']
    lead = {
        'hiphop': ' Hip-hop: loose top + pants. ',
        'jazzfunk': 'Jazz Funk polished: fitted short top + loose jeans. ',
        'kpop': 'K-pop: loose, cool, and easy to move in. ',
        'choreo': ' choreography:  good events, its own group. ',
        'powerjazz': ' Power Jazz class. ',
        'heels': 'Heels: fitted, clean lines, top + mini skirt or shorts. ',
        'concert': ' indoor standing-room ticket, comfortable enough to stand in all night. ',
        'social': ' birthday / gathering  is  social occasion,  wear everyday good for going out see clothes, don’t wear leggings or sweatpants: ',
        'online': '',
    }.get(rule, '')
    bits = [lead + title + '. ' if lead else title + '. ']
    bits.extend(ev.get('transition_notes') or [])
    when = ' that day' if rule == 'concert' or ev.get('date') else ' Tonight'
    bits.append(rain_sentence((ev.get('weather') or {}).get('rain_chance_pct'), when))
    if rule == 'concert' and ((ev.get('weather') or {}).get('rain_chance_pct') or 0) >= 40:
        bits.append('Rusk the boots are not waterproof, note shoes. ')
    return re.sub(r'. +', '. ', ''.join(x for x in bits if x)).strip()


def archive_rec(r, when):
    if r.get('role') in ('archived',):
        return r
    r = dict(r)
    r['archived_from'] = r.get('role') or 'primary'
    r['archived_at'] = when
    r['role'] = 'archived'
    return r


def items_still_valid(rec, inv, resale, rule):
    ids = [i['id'] for i in rec.get('items') or []]
    if not ids:
        return False
    cats = []
    for i in ids:
        if i not in inv or inv[i].get('status') != 'shipped' or i in resale or str(i).startswith('P-'):
            return False
        if inv[i]['product_name'] != next(x['product_name'] for x in rec['items'] if x['id'] == i):
            # name drift: still usable, but keep the inventory name later
            pass
        cats.append(inv[i]['category'])
        k = PL.kind(inv[i])
        if k == 't' and not PL.ok_top(rule, inv[i]):
            return False
        if k == 'b' and not PL.ok_bottom(rule, inv[i]):
            return False
    if 'top' not in cats or 'bottom' not in cats:
        return False
    if rule in CLASS_RULES:
        if any(c in ('shoes', 'bag') for c in cats):
            return False
        if cats.count('outerwear') > 1:
            return False
    return True


def uniqueness_ok(active):
    ids = []
    for r in active:
        for it in r['items']:
            ids.append(it['id'])
    bad = [i for i, n in __import__('collections').Counter(ids).items() if n > 1]
    return not bad, bad, len(set(ids))


def update_last_recommended(inv_list, ids, day):
    s = set(ids)
    for x in inv_list:
        if x['id'] in s:
            x['last_recommended'] = day


def write_inventory(inv_list):
    os.chmod(INV_JSON, 0o600) if os.path.exists(INV_JSON) else None
    json.dump(inv_list, open(INV_JSON, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    os.chmod(INV_JSON, 0o600)
    # preserve CSV header / BOM
    with open(INV_CSV, encoding='utf-8-sig', newline='') as f:
        fieldnames = list(csv.DictReader(f).fieldnames)
    # if original had BOM on first name, write with utf-8-sig and unstripped names
    with open(INV_CSV, 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction='ignore')
        w.writeheader()
        for r in inv_list:
            row = {k: r.get(k.lstrip('\ufeff'), r.get(k, '')) for k in fieldnames}
            if fieldnames and fieldnames[0].lstrip('\ufeff') == 'id':
                row[fieldnames[0]] = r.get('id', '')
            w.writerow(row)
    os.chmod(INV_CSV, 0o600)


def next_page_version(today):
    # YYYYMMDD-dN ; bump N if this version already logged or in page_version.txt
    base = today.replace('-', '')
    n = 1
    used = set()
    if os.path.exists(PAGE_VERSION):
        used.add(open(PAGE_VERSION, encoding='utf-8').read().strip())
    if os.path.exists(LOG_PATH):
        try:
            prev = json.load(open(LOG_PATH, encoding='utf-8'))
            runs = prev if isinstance(prev, list) else [prev]
            for r in runs:
                v = (r.get('page_version') or '')
                if v:
                    used.add(v)
        except Exception:
            pass
    jl = F + 'outfit_refresh_log.jsonl'
    if os.path.exists(jl):
        for line in open(jl, encoding='utf-8'):
            try:
                v = json.loads(line).get('page_version') or ''
            except Exception:
                continue
            if v:
                used.add(v)
    # always move forward past the highest version used today (never reuse an old ?v=, cache would serve it)
    for v in used:
        m = re.fullmatch(re.escape(base) + r'-d(\d+)', v)
        if m:
            n = max(n, int(m.group(1)) + 1)
    return f'{base}-d{n}'


def update_install_link(version):
    path = OF + 'install_link.txt'
    if not os.path.exists(path):
        return False
    raw = open(path, encoding='utf-8').read()
    nl = raw.endswith('\n')
    url = raw.strip()
    if '?' not in url:
        new = url + '?v=' + version
    else:
        base, query = url.split('?', 1)
        parts = [p for p in query.split('&') if p and not p.startswith('v=') and p != 'v']
        parts.append('v=' + version)
        new = base + '?' + '&'.join(parts)
    open(path, 'w', encoding='utf-8').write(new + ('\n' if nl else ''))
    os.chmod(path, 0o600)
    return True


def missing_list(events, rainiest):
    n_class = sum(1 for e in events if e.get('rule') in CLASS_RULES and e.get('rule') != 'online')
    rows = []
    if n_class:
        rows.append([" Clean indoor dance shoes",
                     f" the only shoes are boots, Mary Janes, and slippers, none of which work in the studio; this issue {n_class} festival Dance class for now you can only take class barefoot or in socks. "])
    rain_ev = [e for e in events if (e.get('weather') or {}).get('rain_chance_pct', 0) >= 40]
    if rain_ev or (rainiest and rainiest.get('mm', 0) >= 2):
        days = ', '.join(sorted({dt.date.fromisoformat(e['date']).strftime('%-m/%-d') for e in rain_ev})) or ' these few days'
        rows.append([" Rain jacket / rain gear",
                     f"{days} may below rain, in the wardrobe no rain protection outerwear, also no rain umbrella. please bring rain gear to class and shows. Rusk the boots are not waterproof. "])
    if any(e.get('rule') == 'concert' for e in events):
        rows.append([" Sneakers comfortable enough to stand in all night", " concert standing-room needs, currently can only use brown soft boots will do in a pinch. "])
    return rows


def build_group_notes(events):
    byg = defaultdict(list)
    for e in events:
        byg[e['group']].append(e)
    notes = {}
    if 'hiphop' in byg:
        bits = []
        for e in byg['hiphop']:
            bits.extend(e.get('transition_notes') or [])
        notes['hiphop'] = ' '.join(bits) or ' Hip-hop: loose top + pants, don’t fitted top. '
    if 'jazzfunk' in byg:
        notes['jazzfunk'] = 'Jazz Funk polished: fitted short top + loose jeans. '
    if 'kpop' in byg:
        bits = []
        for e in byg['kpop']:
            bits.extend(e.get('transition_notes') or [])
        notes['kpop'] = ' '.join(bits) or ' loose, cool, and easy to move in. '
    if 'concert' in byg:
        notes['concert'] = ' no rain protection outerwear, below please bring an umbrella if it rains or raincoat. '
    if 'choreo' in byg:
        notes['choreo'] = ' choreography its own group, doesn’t conflict with K-pop mix at  one on. '
    return notes


def shuffle_validate(primary, pools, items_db):
    """Build one palette-valid S rec_id the same way the page/server do and check it."""
    ev = primary['event_id']
    p = pools[ev]
    # pick first pal_ok top+bottom not identical to the primary set
    prim = {i['id'] for i in primary['items']}
    chosen = None
    for t in p['t']:
        for b in p['b']:
            if t in prim and b in prim:
                continue
            if not PL.pal_ok([('t', items_db[t][2]), ('b', items_db[b][2])]):
                continue
            chosen = [t, b]
            break
        if chosen:
            break
    if not chosen:
        return dict(ok=False, reason='no palette-valid shuffle pair')
    ids = chosen
    h = 2166136261
    key = ';'.join(sorted(ids))
    for ch in key:
        h ^= ord(ch)
        h = (h * 16777619) & 0xffffffff
    rec = f"{primary['rec_id']}-S1-{h:08x[:6]}" if False else None
    hx = f'{h:08x}'[-8:][:6]
    rec_id = f"{primary['rec_id']}-S1-{hx}"
    # server rules: 1 top + 1 bottom, items in pool, hash matches
    pool = {i: k for k in 'tbogs' for i in p[k]}
    slots = [pool.get(i) for i in ids]
    ok = slots.count('t') == 1 and slots.count('b') == 1 and all(s for s in slots)
    return dict(ok=ok, rec_id=rec_id, items=ids, event_id=ev)


# ---- main pipeline ----
def run(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--skip-images', action='store_true')
    ap.add_argument('--no-build', action='store_true', help='update recs/weather only, do not rebuild the page')
    ap.add_argument('--deploy-site', action='store_true', help='git-push /tmp/wardrobe-site after a successful build')
    ap.add_argument('--as-of', default=None, help='ISO datetime in PT, for tests')
    args = ap.parse_args(argv)

    now = parse_iso(args.as_of) if args.as_of else now_pt()
    today = now.date().isoformat()
    fetched = now.strftime('%Y-%m-%d')

    cal_meta = file_meta(CAL_PATH)
    radar_meta = file_meta(RADAR_PATH)
    cal, radar = cal_meta['data'], radar_meta['data']
    confirmed_ids = load_confirmed_ids()

    radar_generated = parse_iso(radar_meta['generated_at']) or parse_iso(radar_meta['mtime_pt'])
    radar_age_h = (now - radar_generated).total_seconds() / 3600 if radar_generated else None
    radar_has_future = any(not event_ended(e, now) for e in (radar or {}).get('events') or [])
    radar_stale = bool(
        (radar_age_h is not None and radar_age_h > STALE_HOURS) or (not radar_has_future)
    )

    upcoming, past_merged, radar_conf = merge_event_set(cal, radar, confirmed_ids, now)

    # classify + weather fetch
    end_dates = [e['date'] for e in upcoming if e.get('date')] or [today]
    wx_end = max(end_dates)
    # fetch a few extra days for the strip
    wx_end_ext = (dt.date.fromisoformat(wx_end) + dt.timedelta(days=2)).isoformat()
    wx_b = fetch_open_meteo(*BELLEVUE[:2], today, wx_end_ext, hourly=True, celsius=False)
    wx_b_c = fetch_open_meteo(*BELLEVUE[:2], today, wx_end_ext, hourly=False, celsius=True)
    wx_s = fetch_open_meteo(*SODO[:2], today, wx_end_ext, hourly=True, celsius=False)
    json.dump(wx_b, open(WX_HOURLY, 'w'), ensure_ascii=False)
    json.dump(wx_b_c, open(WX_DAILY, 'w'), ensure_ascii=False)
    json.dump(wx_s, open(WX_SODO, 'w'), ensure_ascii=False)

    issues = []
    trans_src = []  # fill after rule/weather attach
    for ev in upcoming:
        ev['rule'] = classify(ev)
        if not ev['rule']:
            issues.append(f"unknown style rule for {ev.get('id')} {ev.get('name')}; skipped auto-pick until classified")
            ev['rule'] = None
        ev['group'] = group_of(ev['rule'] or 'online')
        ev['place_short'] = place_short(ev.get('place'))
        loc = wx_s if ev['group'] == 'concert' else wx_b
        src_label = SODO[2] if ev['group'] == 'concert' else BELLEVUE[2]
        pad = 1 if ev['group'] == 'concert' else 0  # include queue/exit hour
        w = wx_window(loc['hourly'], ev.get('start'), ev.get('end'), pad_hours=pad)
        if not w:
            issues.append(f"no hourly weather for {ev.get('id')}")
            w = dict(temp_f_min=None, temp_f_max=None, rain_chance_pct=None, summary=' forecast not available yet')
        w['hours'] = fmt_hours(ev.get('start'), ev.get('end'))
        if ev['group'] == 'concert' and ev.get('start'):
            # keep the familiar "includes queue/after the show" hint when we padded
            w['hours'] = (w['hours'] + '(includes queue/after the show)') if ' queue' not in (w['hours'] or '') else w['hours']
        w['source'] = f'Open-Meteo hourly forecast ({src_label}), {fetched} fetch the report'
        ev['weather'] = w

    trans = transition_notes(upcoming)
    for ev in upcoming:
        ev['transition_notes'] = trans.get(ev['id'], [])

    # recs
    recs = json.load(open(RECS_PATH, encoding='utf-8'))
    inv_list = json.load(open(INV_JSON, encoding='utf-8'))
    inv = {x['id']: x for x in inv_list}
    resale = {r['id'] for r in csv.DictReader(open(RESALE_PATH, encoding='utf-8-sig'))}

    upcoming_ids = {e['id'] for e in upcoming}
    ev_by_id = {e['id']: e for e in upcoming}
    when = iso_pt(now)

    # map of current (non-archived) recs by event
    current = [r for r in recs if r.get('role') in ('primary', 'alternative')]
    archived_or_other = [r for r in recs if r.get('role') not in ('primary', 'alternative')]

    dates_dropped, dates_kept, dates_new, dates_redone = [], [], [], []
    new_recs = []
    kept = []
    just_archived = []

    # drop events no longer in the set
    by_event = defaultdict(list)
    for r in current:
        by_event[r['event_id']].append(r)

    for ev_id, group in list(by_event.items()):
        if ev_id not in upcoming_ids:
            for r in group:
                just_archived.append(archive_rec(r, when))
            d = group[0].get('date')
            if d and d not in dates_dropped:
                dates_dropped.append(d)
            del by_event[ev_id]

    # keep or redo remaining / fill new
    used_ids = set()  # items already assigned to kept+new active recs

    # First pass: try to keep valid recs
    keep_events = []
    redo_events = []
    new_events = []
    for ev in upcoming:
        group = by_event.get(ev['id'], [])
        primaries = [r for r in group if r.get('role') == 'primary']
        alts = [r for r in group if r.get('role') == 'alternative']
        if not primaries:
            new_events.append(ev)
            continue
        # if more than one primary, keep the newest generated_at and archive the rest
        primaries.sort(key=lambda r: r.get('generated_at') or '')
        primary = primaries[-1]
        for extra in primaries[:-1]:
            just_archived.append(archive_rec(extra, when))
        rule = ev['rule']
        alts_of = [a for a in alts if a.get('alt_of') == primary['rec_id']]
        valid = rule and items_still_valid(primary, inv, resale, rule)
        valid_alts = [a for a in alts_of if valid and items_still_valid(a, inv, resale, rule)]
        # event identity change (date/name/start hour) -> redo
        ev_changed = False
        if primary.get('date') and primary['date'] != ev['date']:
            ev_changed = True
        if primary.get('event_name') and alias(primary['event_name'], ev['id']) != alias(ev['name'], ev['id']):
            ev_changed = True
        # Locked recs (hand-picked by Grok Bot via PM, 2026-11-12): keep as-is unless the event changed
        # or an item was sold / listed for resale / left the inventory. Rule checks are skipped for them.
        if primary.get('locked') and not ev_changed:
            def _lock_ok(r):
                ids = [i if isinstance(i, str) else i.get('id') for i in (r.get('items') or [])]
                inv_ids = {x['id'] for x in inv} if isinstance(inv, list) else set(inv)
                return all(i in inv_ids and i not in resale for i in ids)
            if _lock_ok(primary):
                keep_events.append((ev, primary, [a for a in alts_of if _lock_ok(a)]))
                continue
        if ev_changed or not valid or len(valid_alts) < 2:
            redo_events.append((ev, group))
        else:
            keep_events.append((ev, primary, valid_alts))

    # Reserve items from kept recs first
    for ev, primary, alts in keep_events:
        bundle = [primary] + alts
        for r in bundle:
            r = dict(r)
            # refresh weather + names + reason rain clause
            r['weather'] = ev['weather']
            r['event_name'] = ev['name']
            r['date'] = ev['date']
            # keep inventory product names in sync
            for it in r['items']:
                if it['id'] in inv:
                    it['product_name'] = inv[it['id']]['product_name']
            when_word = ' that day' if ev['group'] == 'concert' else ' Tonight'
            r['reason'] = refresh_reason_weather(r.get('reason', ''), ev['weather'].get('rain_chance_pct'), when_word)
            kept.append(r)
            used_ids.update(i['id'] for i in r['items'])
        if ev['date'] not in dates_kept:
            dates_kept.append(ev['date'])

    # Archive redone events' old recs, then pick new
    for ev, group in redo_events:
        for r in group:
            just_archived.append(archive_rec(r, when))
        new_events.append(ev)
        if ev['date'] not in dates_redone:
            dates_redone.append(ev['date'])

    # Auto-pick for new/redone events, in chronological order
    # Need a working copy of recs for NN allocation including just_archived + kept
    nn_source = recs + kept  # old recs still have the ids

    for ev in new_events:
        rule = ev['rule']
        if not rule:
            issues.append(f"cannot auto-pick {ev['id']} without a style rule")
            continue
        is_class = rule in CLASS_RULES
        bundle_items = []
        roles = []
        # primary + 2 alts
        for idx in range(3):
            picked = pick_items(rule, inv, used_ids, resale, today, ev['weather'], is_class)
            if not picked:
                issues.append(f"could not pick outfit {idx} for {ev['id']} ({ev['name']})")
                break
            bundle_items.append(picked)
            used_ids.update(x['id'] for x in picked)
        if len(bundle_items) < 3:
            # don’t leave a partial event on the page
            for picked in bundle_items:
                used_ids -= {x['id'] for x in picked}
            continue
        nn = next_nn(nn_source, ev['date'].replace('-', '') if False else ev['date'])
        # next_nn expects YYYY-MM-DD
        rec_id = f"R-{ev['date'].replace('-', '')}-{nn:02d}"
        recs_for_event = []
        for i, picked in enumerate(bundle_items):
            title, pal = title_and_palette(picked)
            row = dict(
                rec_id=rec_id if i == 0 else f"{rec_id}-A{i}",
                event_id=ev['id'],
                event_name=ev['name'],
                date=ev['date'],
                role='primary' if i == 0 else 'alternative',
                title=title,
                palette=pal,
                weather=ev['weather'],
                items=[{'id': x['id'], 'product_name': x['product_name']} for x in picked],
                reason=reason_for(ev, picked, title),
                generated_at=when,
            )
            if i:
                row['alt_of'] = rec_id
            recs_for_event.append(row)
        # if A1/A2 already exist (archived), bump suffix
        fixed = []
        for row in recs_for_event:
            rid = row['rec_id']
            if any(r.get('rec_id') == rid for r in nn_source + new_recs + just_archived + kept):
                if row['role'] == 'primary':
                    issues.append(f'rec_id collision on {rid}')
                else:
                    n = next_alt_suffix(nn_source + new_recs + just_archived + kept, rec_id)
                    row['rec_id'] = f'{rec_id}-A{n}'
            fixed.append(row)
        new_recs.extend(fixed)
        nn_source.extend(fixed)
        if ev['date'] not in dates_new and ev not in [e for e, _ in redo_events]:
            dates_new.append(ev['date'])

    # Compose final recs file: archived (old + just) + kept + new, stable-ish order
    final = []
    seen_ids = set()
    for r in archived_or_other + just_archived + kept + new_recs:
        if r['rec_id'] in seen_ids and r.get('role') == 'archived':
            # keep the existing archived copy, skip a second archive of the same id
            continue
        if r['rec_id'] in seen_ids:
            issues.append(f'duplicate rec_id in output: {r["rec_id"]}')
            continue
        seen_ids.add(r['rec_id'])
        final.append(r)

    active = [r for r in final if r.get('role') in ('primary', 'alternative')]
    ok_unique, dups, n_items = uniqueness_ok(active)
    if not ok_unique:
        issues.append(f'repeated items on the page: {dups}')

    # last_recommended for items currently on the page
    page_item_ids = [i['id'] for r in active for i in r['items']]
    update_last_recommended(inv_list, page_item_ids, today)

    # write recs + inventory + page_events
    page_events = []
    for ev in upcoming:
        page_events.append({
            'id': ev['id'],
            'name': ev['name'],
            'date': ev['date'],
            'start': ev.get('start'),
            'end': ev.get('end'),
            'place': ev.get('place'),
            'place_short': ev.get('place_short'),
            'indoor_outdoor': ev.get('indoor_outdoor'),
            'scene': ev.get('scene'),
            'rule': ev.get('rule'),
            'group': ev.get('group'),
            'note': ' '.join(ev.get('transition_notes') or []),
            'sources': ev.get('sources'),
            'weather': ev.get('weather'),
            'radar_id': ev.get('radar_id'),
        })
    group_notes = build_group_notes(upcoming)
    version = next_page_version(today)
    payload = dict(
        generated_at=when,
        today=today,
        page_version=version,
        events=page_events,
        group_notes=group_notes,
        groups=[dict(k=k, label=l, ill=ill, flip=f, desc=d) for k, l, ill, f, d in GROUP_META],
        radar_stale=radar_stale,
        sources=dict(calendar=cal_meta['generated_at'] or cal_meta['mtime_pt'],
                     radar=radar_meta['generated_at'] or radar_meta['mtime_pt']),
    )

    json.dump(final, open(RECS_PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    os.chmod(RECS_PATH, 0o600)
    write_inventory(inv_list)

    summ = build_wxsum(wx_b_c['daily'], today, wx_end_ext)
    intro, src, tail = wx_intro(summ, fetched)
    # mark wettest
    rainiest = max(summ, key=lambda s: s.get('mm') or 0) if summ else None
    json.dump(summ, open(WXSUM, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(dict(intro=intro, src=src, tail=tail), open(WXMETA, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(missing_list(upcoming, rainiest), open(MISSING_PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(payload, open(PAGE_EVENTS, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(PAGE_VERSION, 'w', encoding='utf-8').write(version + '\n')
    update_install_link(version)

    # verify every upcoming event has 1 primary + 2 alts
    by_ev = defaultdict(list)
    for r in active:
        by_ev[r['event_id']].append(r)
    for ev in upcoming:
        bundle = by_ev.get(ev['id'], [])
        n_p = sum(1 for r in bundle if r['role'] == 'primary')
        n_a = sum(1 for r in bundle if r['role'] == 'alternative')
        if n_p != 1 or n_a != 2:
            issues.append(f"{ev['id']} has primary={n_p} alternatives={n_a}, expected 1+2")

    shuffle = None
    build_ok = None
    allow_ok = None
    site_deploy = None

    if not args.no_build:
        env = os.environ.copy()
        env['PAGEV'] = version
        env['SKIP_IMAGES'] = '1' if args.skip_images else '0'
        p1 = subprocess.run([sys.executable, W + 'build_types_cal.py'], cwd=W, env=env,
                            capture_output=True, text=True)
        print(p1.stdout)
        if p1.returncode:
            print(p1.stderr, file=sys.stderr)
            issues.append('build_types_cal.py failed')
            build_ok = False
        else:
            build_ok = True
            p2 = subprocess.run([sys.executable, W + 'build_page.py'], cwd=W, env=env,
                                capture_output=True, text=True)
            print(p2.stdout)
            if p2.returncode:
                print(p2.stderr, file=sys.stderr)
                issues.append('build_page.py failed')
                build_ok = False
        p3 = subprocess.run([sys.executable, OF + 'make_allowlist.py'], cwd=OF,
                            capture_output=True, text=True)
        print(p3.stdout)
        if p3.returncode:
            print(p3.stderr, file=sys.stderr)
            issues.append('make_allowlist.py failed')
            allow_ok = False
        else:
            allow_ok = True

        if build_ok and allow_ok:
            primaries = [r for r in active if r['role'] == 'primary']
            PP, PI = PL.build(primaries)
            if primaries:
                shuffle = shuffle_validate(primaries[0], PP, PI)
                if not shuffle['ok']:
                    issues.append('shuffle validation failed: ' + str(shuffle))

        if args.deploy_site and build_ok:
            msg = f'daily refresh {version}'
            p4 = subprocess.run(['bash', W + 'deploy_site.sh', msg], cwd=W,
                                capture_output=True, text=True)
            print(p4.stdout)
            if p4.returncode:
                print(p4.stderr, file=sys.stderr)
                issues.append('deploy_site.sh failed')
                site_deploy = False
            else:
                site_deploy = True

    log = dict(
        run_at_pt=when,
        today=today,
        page_version=version,
        sources=dict(
            calendar=dict(mtime_pt=cal_meta['mtime_pt'], generated_at=cal_meta['generated_at'],
                          window=(cal or {}).get('window')),
            radar=dict(mtime_pt=radar_meta['mtime_pt'], generated_at=radar_meta['generated_at'],
                       window=(radar or {}).get('window'), stale=radar_stale,
                       age_hours=None if radar_age_h is None else round(radar_age_h, 2),
                       has_future_events=radar_has_future),
        ),
        radar_stale=radar_stale,
        events=[{'id': e['id'], 'name': e['name'], 'date': e['date'],
                 'start': e.get('start'), 'rule': e.get('rule'), 'sources': e.get('sources')}
                for e in upcoming],
        dates_dropped=dates_dropped,
        dates_kept=dates_kept,
        dates_new=dates_new,
        dates_redone=dates_redone,
        dates_changed=sorted(set(dates_dropped + dates_new + dates_redone)),
        recs=dict(
            archived_now=len(just_archived),
            kept=len(kept),
            created=len(new_recs),
            active=len(active),
            primary_items=n_items,
            unique=ok_unique,
            repeats=dups if not ok_unique else [],
        ),
        shuffle=shuffle,
        build_ok=build_ok,
        allow_ok=allow_ok,
        site_deployed=site_deploy,
        issues=issues,
        vercel_deployed=False,
        note='Vercel API deploy is a separate step (create_deployment on yidan-outfit-feedback only).',
    )
    # append-friendly: store latest as object; also keep a .jsonl sidecar
    json.dump(log, open(LOG_PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(F + 'outfit_refresh_log.jsonl', 'a', encoding='utf-8') as f:
        f.write(json.dumps(log, ensure_ascii=False) + '\n')

    print('=== daily_refresh ===')
    print('page_version', version)
    print('radar_stale', radar_stale, 'age_hours', log['sources']['radar']['age_hours'])
    print('events', [(e['date'], e['id'], e['name'], e['rule']) for e in upcoming])
    print('dropped', dates_dropped, 'kept', dates_kept, 'new', dates_new, 'redone', dates_redone)
    print('unique items', n_items, 'ok', ok_unique)
    print('archived_now', len(just_archived), 'kept recs', len(kept), 'created', len(new_recs))
    print('shuffle', shuffle)
    print('issues', issues)
    return 1 if (issues or build_ok is False or allow_ok is False) else 0


if __name__ == '__main__':
    sys.exit(run())
