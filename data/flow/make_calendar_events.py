#!/usr/bin/env python3
"""Build calendar_events.json from a raw Microsoft Graph calendarView dump.

Reads the JSON returned by the Outlook calendar connector’s list_calendar_events
(saved to a file) and writes /workspace/data/flow/calendar_events.json atomically.
Merges /workspace/data/flow/manual_calendar.json (iPhone / iCloud items the
Outlook connector cannot see), keeping only Outlook events in [today, today+13] PT (manual entries may go to today+15).

Usage:
  python3 /workspace/data/flow/make_calendar_events.py /path/to/calendarView.json

Daily run (do not push, do not message anyone):
  1. Call user-Outlook-calendar.list_calendar_events with
       startDateTime = today 00:00:00-08:00 (or the current PT offset)
       endDateTime   = (today+14) 00:00:00 PT  # exclusive; includes today+13
       top = 100
       bodyFormat = "text"
       write_to_file = true
     If it 502s, wait a couple of minutes and retry, up to ~15 minutes.
     If @odata.nextLink is present, follow it with get_next_page and merge
     the value arrays before passing the file here.
  2. python3 /workspace/data/flow/make_calendar_events.py <raw-json-path>
  3. python3 /workspace/data/flow/make_events_for_outfits.py
"""
from __future__ import annotations

import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_PATH = os.path.join(HERE, 'calendar_events.json')
MANUAL_PATH = os.path.join(HERE, 'manual_calendar.json')
PT = ZoneInfo('America/Los_Angeles')

PLACE_SUFFIXES = (
    ('655 156th Avenue Southeast', "(Tina’s)"),
    ('12021 Northup Way', '(Coffee Dance)'),
    ('2145 6th Avenue', '([solidcore] SLU)'),
)

# Prefer these when the Graph location is empty or less specific.
PLACE_KEEP_HINTS = ('Showbox SoDo',)

DANCE_RE = re.compile(
    r'k-?pop|jazz\s*funk|jazzfunk|hip-?\s*hop|choreo|heels|vogue|'
    r'\bjazz\b|\bpop\b|编舞|舞蹈',
    re.I,
)
CONCERT_RE = re.compile(r'巡演|演唱会|\bconcert\b|\btour\b|\bshowbox\b|viva la lisa|\bcolosseum\b', re.I)
SOLIDCORE_RE = re.compile(r'solidcore', re.I)
MARKET_RE = re.compile(r'市集|市场|\bmarket\b|pop-?up|快闪|bazart|seoulful', re.I)
HOLIDAY_RE = re.compile(
    r'holiday|holidays|\bnew year\b|christmas|thanksgiving|veterans|'
    r'memorial day|labor day|independence day|juneteenth|\bmlk\b|'
    r'martin luther|presidents[\' ]?day|columbus|indigenous peoples|'
    r'\beaster\b|hanukkah|diwali|ramadan|halloween|valentine|'
    r"st\.?\s*patrick|mother['']s day|father['']s day|election day|"
    r'节气|节日|(?:^|\s)节(?:日)?$',
    re.I,
)
CN_SLUG = {
    ' Sample event': 'sample-event',
    ' show  example': 'sample',
}

SLUG_STOP = {
    'the', 'a', 'an', 'and', 'of', 'by', 'at', 'to', 'for', 'in', 'on',
    'with', 'beginner', 'intermediate', 'advanced', 'class', 'workshop',
    'foundation',
}


def now_pt() -> datetime:
    return datetime.now(PT)


# Inclusive end of the Outlook window. 13 covers a mid-November
# refresh through the Las Vegas trip (11/26–11/28) and LISA concert (11/27).
WINDOW_DAYS = 13

def window_dates(today=None):
    today = (today or now_pt()).date()
    return today, today + timedelta(days=WINDOW_DAYS)


# Manual (iPhone / hand-added) entries may be planned further ahead, e.g. a trip
# (Las Vegas 11/26-11/28, added 2026-11-16). Open-Meteo forecasts reach ~16 days.
MANUAL_MAX_DAYS = 15
# Extra optional fields a manual entry may carry through to calendar_events.json
MANUAL_EXTRA_FIELDS = ('artist', 'trip', 'weather_point')
# Multi-day lodging blocks in Outlook (e.g. "Las Vegas  ·  Caesars Palace stay") are
# containers, not something to dress for; the trip’s days are manual entries.
LODGING_RE = re.compile(r'住宿|酒店|\bhotel\b|lodging|airbnb|check-?in|check-?out', re.I)


def parse_graph_dt(obj):
    """Parse a Graph dateTimeTimeZone object into a PT-aware datetime."""
    if not obj:
        return None
    raw = (obj.get('dateTime') or '').strip()
    if not raw:
        return None
    tzname = (obj.get('timeZone') or 'UTC').strip()

    offset_m = re.search(r'(Z|[+-]\d{2}:\d{2})$', raw, re.I)
    if offset_m:
        iso = raw[:-1] + '+00:00' if raw.endswith('Z') or raw.endswith('z') else raw
        # trim fractional seconds > 6 digits
        iso = _trim_frac(iso)
        return datetime.fromisoformat(iso).astimezone(PT)

    raw = _trim_frac(raw)
    naive = datetime.fromisoformat(raw)
    tz = _zone(tzname)
    if naive.tzinfo is None:
        naive = naive.replace(tzinfo=tz)
    return naive.astimezone(PT)


def _trim_frac(s):
    """Graph often emits 7-digit fractional seconds; fromisoformat wants <=6."""
    m = re.match(r'^(.*T\d{2}:\d{2}:\d{2})\.(\d+)(.*)$', s)
    if not m:
        return s
    return m.group(1) + '.' + m.group(2)[:6] + m.group(3)


def _zone(tzname):
    n = tzname.strip()
    low = n.lower().replace('_', ' ')
    if low in {'utc', 'utc standard time', 'gmt', 'z', 'coordinated universal time'}:
        return timezone.utc
    if low in {
        'pacific standard time', 'pacific daylight time',
        'pacific time (us & canada)', 'america/los angeles',
        'america/los_angeles',
    } or n in {'America/Los_Angeles', 'Pacific Standard Time', 'Pacific Time (US & Canada)'}:
        return PT
    try:
        return ZoneInfo(n)
    except Exception:
        return timezone.utc


def fmt_iso(dtobj):
    if dtobj is None:
        return None
    return dtobj.astimezone(PT).isoformat(timespec='seconds')


def decorate_place(display_name):
    if not display_name:
        return None
    place = display_name.strip()
    if not place:
        return None
    for needle, suffix in PLACE_SUFFIXES:
        if needle.lower() in place.lower() and suffix.lower() not in place.lower():
            place = f'{place} {suffix}'
            break
    return place


def classify_scene(subject):
    s = subject or ''
    if SOLIDCORE_RE.search(s):
        return ' fitness body  class'
    if DANCE_RE.search(s):
        return ' Dance class'
    if CONCERT_RE.search(s):
        return ' performance(concert)'
    if MARKET_RE.search(s):
        return ' social/market'
    return ' events'


def slugify(name):
    if not name:
        return 'event'
    if name in CN_SLUG:
        return CN_SLUG[name]
    # If the title is a known Chinese phrase plus latin, slug the latin part
    # and map any leftover known Chinese tokens.
    s = name.strip()
    for cn, sl in CN_SLUG.items():
        if cn in s:
            s = s.replace(cn, sl)
    s = s.lower()
    s = re.sub(r'★+', '', s)
    # keep bracketed brand words (e.g. [solidcore]) then drop brackets
    s = s.replace('[', ' ').replace(']', ' ')
    s = re.sub(r'([^)]*)', ' ', s)
    s = re.sub(r'\([^)]*\)', ' ', s)
    # split off leftover CJK into mapped tokens or drop
    out_parts = []
    for token in re.split(r'[^a-z0-9]+', s):
        if not token or token in SLUG_STOP:
            continue
        out_parts.append(token)
    if not out_parts:
        # last resort: a short stable hash so ids stay unique
        compact = re.sub(r'\s+', '', name)
        return 'event-' + format(abs(hash(compact)) % 10**8, '08d')
    return '-'.join(out_parts[:6])


def make_id(date_str, name, used):
    base = f'cal-{date_str.replace("-", "")}-{slugify(name)}'
    slug = base
    n = 2
    while slug in used:
        slug = f'{base}-{n}'
        n += 1
    used.add(slug)
    return slug


def is_cancelled(ev):
    return bool(ev.get('isCancelled')) or (ev.get('showAs') or '').lower() == 'cancelled'


def is_all_day_holiday(ev):
    if not ev.get('isAllDay'):
        return False
    cats = [str(c).lower() for c in (ev.get('categories') or [])]
    if any('holiday' in c or ' festival' in c for c in cats):
        return True
    subject = ev.get('subject') or ''
    return bool(HOLIDAY_RE.search(subject))


def load_graph_events(path):
    with open(path, encoding='utf-8') as f:
        data = json.load(f)
    # write_to_file / tool wrappers may nest the Graph payload
    for _ in range(4):
        if isinstance(data, dict) and 'value' in data and isinstance(data['value'], list):
            return data
        if isinstance(data, list):
            return {'value': data}
        if not isinstance(data, dict):
            break
        inner = None
        for key in ('result', 'data', 'body', 'content', 'output', 'payload'):
            if key in data and isinstance(data[key], (dict, list)):
                inner = data[key]
                break
        if inner is None:
            # sometimes the only nested object is the payload
            break
        data = inner
    raise SystemExit(f'Could not find a Graph calendarView value[] in {path}')


def load_existing(path):
    if not os.path.exists(path):
        return {}
    try:
        doc = json.load(open(path, encoding='utf-8'))
    except Exception:
        return {}
    by_key = {}
    for ev in doc.get('events') or []:
        key = event_key(ev.get('date'), ev.get('start'))
        if key:
            by_key[key] = ev
        if ev.get('id'):
            by_key.setdefault(('id', ev['id']), ev)
    return by_key


def event_key(date_str, start_iso):
    if not date_str:
        return None
    if not start_iso:
        return (date_str, None)
    # compare at minute precision, ignore offset differences
    try:
        t = datetime.fromisoformat(start_iso)
        return (date_str, t.strftime('%H:%M'))
    except Exception:
        return (date_str, start_iso[:16])


def load_manual():
    if not os.path.exists(MANUAL_PATH):
        return []
    data = json.load(open(MANUAL_PATH, encoding='utf-8'))
    if isinstance(data, list):
        return data
    return data.get('events') or []


def parse_manual_dt(ev, field):
    val = ev.get(field)
    if val in (None, '', 'null'):
        return None
    if isinstance(val, datetime):
        return val.astimezone(PT) if val.tzinfo else val.replace(tzinfo=PT)
    s = str(val).strip()
    date_str = ev.get('date')
    # "19:00" or "19:30:00" alongside a date
    if re.fullmatch(r'\d{1,2}:\d{2}(:\d{2})?', s) and date_str:
        if len(s) == 5:
            s = s + ':00'
        s = f'{date_str}T{s}'
    s = s.replace('Z', '+00:00')
    try:
        dtobj = datetime.fromisoformat(s)
    except ValueError:
        return None
    if dtobj.tzinfo is None:
        dtobj = dtobj.replace(tzinfo=PT)
    return dtobj.astimezone(PT)


def richer_place(old, new):
    old = (old or '').strip() or None
    new = (new or '').strip() or None
    if not old:
        return new
    if not new:
        return old
    if any(h.lower() in old.lower() and h.lower() not in new.lower() for h in PLACE_KEEP_HINTS):
        return old
    if len(old) > len(new) + 8 and new.lower() in old.lower():
        return old
    return new


def graph_to_event(ev, win_from, win_to, used_ids, existing):
    if is_cancelled(ev) or is_all_day_holiday(ev):
        return None
    start = parse_graph_dt(ev.get('start'))
    if start is None:
        return None
    date_str = start.date().isoformat()
    if not (win_from.isoformat() <= date_str <= win_to.isoformat()):
        return None
    end = parse_graph_dt(ev.get('end'))
    if end is not None and (end - start) >= timedelta(hours=20) and LODGING_RE.search(ev.get('subject') or ''):
        return None
    # all-day non-holiday: still skip? only holidays were requested. Keep
    # timed events primarily; all-day non-holidays can stay if they have a subject.
    name = (ev.get('subject') or '').strip() or 'Untitled'
    loc = ev.get('location') or {}
    place = decorate_place(loc.get('displayName') or '')
    if not place:
        for loc2 in ev.get('locations') or []:
            place = decorate_place((loc2 or {}).get('displayName') or '')
            if place:
                break

    key = event_key(date_str, fmt_iso(start))
    prev = existing.get(key) if key else None
    eid = None
    if prev and prev.get('id'):
        eid = prev['id']
        used_ids.add(eid)
    else:
        eid = make_id(date_str, name, used_ids)

    item = {
        'id': eid,
        'name': name,
        'date': date_str,
        'start': fmt_iso(start),
        'end': fmt_iso(end),
        'place': richer_place(prev.get('place') if prev else None, place),
        'indoor_outdoor': (prev.get('indoor_outdoor') if prev else None) or 'indoor',
        'scene': classify_scene(name),
    }
    notes = (prev.get('notes') if prev else None) or None
    # don’t invent notes from Graph body; only keep hand-added ones
    if notes:
        item['notes'] = notes
    return item


def manual_to_event(ev, win_from, win_to, used_ids, existing, seen_keys):
    start = parse_manual_dt(ev, 'start')
    date_str = ev.get('date')
    if start is not None:
        date_str = start.date().isoformat()
    if not date_str:
        return None
    if not (win_from.isoformat() <= date_str <= win_to.isoformat()):
        return None
    key = event_key(date_str, fmt_iso(start) if start else None)
    if key and key in seen_keys:
        return None  # dedupe against Outlook by same date and start
    end = parse_manual_dt(ev, 'end')
    name = (ev.get('name') or ev.get('subject') or '').strip() or 'Untitled'
    prev = existing.get(key) if key else None
    eid = ev.get('id') or (prev.get('id') if prev else None)
    if eid:
        if eid in used_ids and not (prev and prev.get('id') == eid):
            eid = make_id(date_str, name, used_ids)
        else:
            used_ids.add(eid)
    else:
        eid = make_id(date_str, name, used_ids)
    place = ev.get('place')
    if place:
        place = decorate_place(place)
    place = richer_place(prev.get('place') if prev else None, place)
    item = {
        'id': eid,
        'name': name,
        'date': date_str,
        'start': fmt_iso(start) if start else None,
        'end': fmt_iso(end) if end else None,
        'place': place,
        'indoor_outdoor': ev.get('indoor_outdoor') or (prev.get('indoor_outdoor') if prev else None) or 'indoor',
        'scene': ev.get('scene') or classify_scene(name),
        'source': 'iPhone calendar(hand move fill in  record)',
    }
    notes = ev.get('notes') or (prev.get('notes') if prev else None)
    if notes:
        item['notes'] = notes
    for k in MANUAL_EXTRA_FIELDS:
        if ev.get(k):
            item[k] = ev[k]
    return item


def enrich_from_manual(item, ev, used_ids):
    """An Outlook event duplicates a manual entry (same date + start): keep the
    manual stable id (so recs keyed on it survive) and copy its extra fields."""
    mid = ev.get('id')
    if mid and mid != item.get('id') and mid not in used_ids:
        used_ids.discard(item.get('id'))
        used_ids.add(mid)
        item['id'] = mid
    if (not item.get('scene') or item.get('scene') == ' events') and ev.get('scene'):
        item['scene'] = ev['scene']
    if not item.get('notes') and ev.get('notes'):
        item['notes'] = ev['notes']
    for k in MANUAL_EXTRA_FIELDS:
        if ev.get(k) and not item.get(k):
            item[k] = ev[k]


SHOWAS_RANK = {
    'busy': 50,
    'oof': 40,
    'workingelsewhere': 30,
    'tentative': 20,
    'free': 10,
}


def showas_rank(ev):
    return SHOWAS_RANK.get((ev.get('showAs') or '').strip().lower(), 0)


def graph_span_key(ev):
    """Identity for Outlook duplicates: same subject + same start/end."""
    start = parse_graph_dt(ev.get('start'))
    end = parse_graph_dt(ev.get('end'))
    subj = re.sub(r'\s+', ' ', (ev.get('subject') or '').strip()).casefold()
    if start is None:
        return None
    return (subj, start, end)


def dedupe_graph_events(events):
    """Keep one event per subject+start/end; prefer showAs busy over tentative."""
    best = {}
    order = []
    passthrough = []
    for ev in events:
        key = graph_span_key(ev)
        if key is None:
            passthrough.append(ev)
            continue
        prev = best.get(key)
        if prev is None:
            best[key] = ev
            order.append(key)
            continue
        if showas_rank(ev) > showas_rank(prev):
            print(
                f'dedupe Outlook: prefer showAs={ev.get("showAs")} over '
                f'{prev.get("showAs")} for {ev.get("subject")} @ {key[1].isoformat(timespec="minutes")}'
            )
            best[key] = ev
        else:
            print(
                f'dedupe Outlook: keep showAs={prev.get("showAs")}, drop '
                f'{ev.get("showAs")} for {prev.get("subject")} @ {key[1].isoformat(timespec="minutes")}'
            )
    return passthrough + [best[k] for k in order]


SKIP_PATH = os.path.join(HERE, 'skipped.txt')


def load_skipped():
    """Calendar ids Yidan said she will skip; dropped from calendar_events.json."""
    if not os.path.exists(SKIP_PATH):
        return set()
    return {l.strip() for l in open(SKIP_PATH) if l.strip() and not l.startswith('#')}


def main():
    if len(sys.argv) < 2 or sys.argv[1] in {'-h', '--help'}:
        print('Usage: python3 make_calendar_events.py /path/to/calendarView.json', file=sys.stderr)
        sys.exit(2)
    raw_path = sys.argv[1]
    if not os.path.exists(raw_path):
        raise SystemExit(f'Raw Graph JSON not found: {raw_path}')

    win_from, win_to = window_dates()
    graph = load_graph_events(raw_path)
    graph['value'] = dedupe_graph_events(graph.get('value') or [])
    existing = load_existing(OUT_PATH)
    used_ids = set()
    events = []
    seen_keys = set()

    for ev in graph.get('value') or []:
        item = graph_to_event(ev, win_from, win_to, used_ids, existing)
        if not item:
            continue
        if item['id'] in load_skipped():
            continue  # she said she won’t go (skipped.txt); Outlook untouched
        events.append(item)
        k = event_key(item['date'], item['start'])
        if k:
            seen_keys.add(k)

    n_outlook = len(events)
    n_manual = 0
    by_key = {event_key(e['date'], e['start']): e for e in events if event_key(e['date'], e['start'])}
    manual_to = win_from + timedelta(days=MANUAL_MAX_DAYS)
    for ev in load_manual():
        mstart = parse_manual_dt(ev, 'start')
        mkey = event_key(mstart.date().isoformat() if mstart else ev.get('date'), fmt_iso(mstart) if mstart else None)
        if mkey and mkey in by_key:
            enrich_from_manual(by_key[mkey], ev, used_ids)
            continue
        item = manual_to_event(ev, win_from, manual_to, used_ids, existing, seen_keys)
        if not item:
            continue
        events.append(item)
        n_manual += 1
        k = event_key(item['date'], item['start'])
        if k:
            seen_keys.add(k)

    events.sort(key=lambda e: (e.get('start') or e.get('date') or '', e.get('name') or ''))

    source = 'Outlook calendar (YOUR_OUTLOOK_EMAIL)'
    notes = (
        ' Yidan actual need  go   events,   this is authoritative. time even for PT. '
        ' already  for neat Coffee Dance / Tina\'s reservation. '
    )
    if n_manual:
        source += ' + iPhone calendar(hand move fill in  record)'
        notes += ' iPhone iCloud on the calendar Outlook see  not  to  plans already  from manual_calendar.json together and,  and  press the same day  same  one start time  go again. '

    doc = {
        'source': source,
        'window': {'from': win_from.isoformat(), 'to': win_to.isoformat()},
        'generated_at': now_pt().isoformat(timespec='seconds'),
        'notes': notes,
        'events': events,
    }
    tmp = OUT_PATH + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write('\n')
    os.replace(tmp, OUT_PATH)
    print(f'{len(events)} events ({n_outlook} Outlook, {n_manual} manual) -> {OUT_PATH}')
    print(f'window {win_from.isoformat()} .. {win_to.isoformat()}')
    if graph.get('@odata.nextLink'):
        print('WARNING: Graph response has @odata.nextLink; results may be incomplete.', file=sys.stderr)


if __name__ == '__main__':
    main()
