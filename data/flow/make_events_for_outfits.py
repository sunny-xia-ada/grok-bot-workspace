#!/usr/bin/env python3
"""Build events_for_outfits.json from the radar index.html DATA block.
Usage: python3 make_events_for_outfits.py [index.html] [--confirm id1,id2]
Keeps ids stable (= radar DATA id). Includes Top pick/Recommended, non-clash items within
first window date + 10 days. status=confirmed if booked or listed in confirmed.txt."""
import json, re, sys, os, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__))
src = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else '/workspace/seattle-events/index.html'
html = open(src, encoding='utf-8').read()
DATES = json.loads(re.search(r'DATES=(\[[^\]]*\])', html).group(1))
items = [json.loads(l.rstrip().rstrip(',')) for l in re.search(r'const DATA=\[\n(.*?)\n\];', html, re.S).group(1).split('\n') if l.startswith('{')]
YEAR = 2026
conf_path = os.path.join(HERE, 'confirmed.txt')
confirmed = set(open(conf_path).read().split()) if os.path.exists(conf_path) else set()
if '--confirm' in sys.argv:
    confirmed |= set(sys.argv[sys.argv.index('--confirm') + 1].split(','))
    open(conf_path, 'w').write('\n'.join(sorted(confirmed)) + '\n')
def md(s):
    m, d = map(int, s.split('/')); return dt.date(YEAR, m, d)
start0 = md(DATES[0]); horizon = start0 + dt.timedelta(days=10)
def parse_times(t):
    ms = re.findall(r'(\d{1,2}):(\d{2})\s*(AM|PM)?', t)
    ap = re.findall(r'(AM|PM)', t); last = ap[0] if ap else 'PM'
    out = []
    for h, m, a in ms[:2]:
        a = a or last
        if a: last = a
        h = int(h) % 12 + (12 if a == 'PM' else 0); out.append((h, int(m)))
    # first time with no own AM/PM inherits the following one
    if ms and not ms[0][2] and len(ms) > 1 and ms[1][2]:
        h = int(ms[0][0]) % 12 + (12 if ms[1][2] == 'PM' else 0); out[0] = (h, int(ms[0][1]))
    return out
def iso(d, hm): return dt.datetime(d.year, d.month, d.day, *hm).isoformat() + '-08:00'
OUTDOOR = {'sjg', 'sauna', 'lanterns'}
SCENE = {' AI event': ' social/tech meetup', ' K-pop concert': ' performance(concert)', ' Seasonal event': ' Seasonal event'}
SCENE_ID = {'sam-dia': ' exhibit  exhibition/festival  celebration', 'sjg': ' outdoor garden  forest', 'morgue': ' haunted house', 'diwali': ' festival  celebration/market', 'sauna': ' outdoor/sauna take  festival',
            'lanterns': ' outdoor lantern festival', 'chanoyu': ' culture perform  show (tea ceremony)', 'ai4life': ' online meetup', 'devfest': ' tech large  will'}
DRESS = {'sauna': ' official site  need request bring swim top,  fleece scarf, bathrobe, easy-off shoes and a water bottle',
         'bnd': ' standing room concert, good for comfortable outfit  can  stand long  shoes; 21+ you have to be this age to drink'}
def dance_type(d):
    s = (d['level'] + ' ' + d['title']).lower()
    for k, v in [('jazz funk', 'Jazz Funk'), ('jazzfunk', 'Jazz Funk'), ('heels', 'Heels'), ('hiphop', 'Hip-hop'), ('hip-hop', 'Hip-hop'),
                 ('kpop', 'K-pop'), ('k-pop', 'K-pop'), ('vogue', 'Vogue'), ('jazz', 'Jazz'), ('choreograph', ' choreography(style not listed)')]:
        if k in s: return v + ' Dance class'
    return ' Dance class'
PLACEHOLDER_PLACE = re.compile(r'地点未注明|地点待定|地点未公布|^\s*(?:not listed|待定|tbd|n/a|unknown)\s*$', re.I)
def missing_place(p):
    p = (p or '').strip()
    return (not p) or bool(PLACEHOLDER_PLACE.search(p))
out = []
for d in items:
    if d['verdict'] not in (' Top pick', ' Recommended') or d.get('clash'): continue
    if d['days']: dates = [md(DATES[i]) for i in d['days']]
    else:
        m = re.match(r'(\d{1,2}/\d{1,2})', d.get('dateText') or '')
        if not m: continue
        dates = [md(m.group(1))]
    dates = [x for x in dates if start0 <= x <= horizon]
    if not dates: continue
    ts = parse_times(d['time'])
    if d.get('start') and (not ts or ts[0] != tuple(map(int, d['start'].split(':')))):
        ts = [tuple(map(int, d['start'].split(':')))] + ts[1:]
    online = d['id'] == 'ai4life' or ' online' in d['place']
    for x in dates:
        out.append({
            'id': d['id'] + ('' if len(dates) == 1 else '-' + x.strftime('%m%d')),
            'radar_id': d['id'],
            'name': re.sub(r'([^)]*)$', '', d['title']).strip(),
            'date': x.isoformat(),
            'start': iso(x, ts[0]) if ts else None,
            'end': iso(x, ts[1]) if len(ts) > 1 and ts[1] > ts[0] else None,
            'time_text': d['time'],
            'timezone': 'America/Los_Angeles',
            'place': d['place'],
            'area': d.get('area'),
            'indoor_outdoor': 'online' if online else ('outdoor' if d['id'] in OUTDOOR else 'indoor'),
            'scene': dance_type(d) if d['cat'] == ' Dance class' else SCENE_ID.get(d['id'], SCENE.get(d['cat'], d['cat'])),
            'category': d['cat'],
            'level': d.get('level'),
            'dress_code': DRESS.get(d['id']),
            'vibe': d['desc'],
            'verdict': d['verdict'],
            'url': d['src'],
            'status': 'confirmed' if (d.get('booked') or d['id'] in confirmed) else 'candidate',
        })

# Link radar entries to the matching Outlook/iPhone calendar event. Same date plus a
# shared name word is not enough (e.g. two different Saturday "heels" classes). Require
# compatible times (overlap, or a 1.5h assumed end if one end is missing) and either a
# distinctive name match or a distinctive venue token (street number / studio name, not
# just the city). Each calendar event and each radar event matches at most once.
# If the radar place is missing or a placeholder such as "place not listed", copy the
# matched calendar / manual_calendar place.
cal_path = os.path.join(HERE, 'calendar_events.json')
cal = json.load(open(cal_path, encoding='utf-8'))['events'] if os.path.exists(cal_path) else []
STOP = {'kpop', 'class', 'seattle', 'meetup', 'with', 'tour', 'beginner', 'plus', 'evening', 'and'}
WEAK_NAME = {'heels', 'jazz', 'funk', 'camp', 'dance', 'hiphop', 'kpop', 'choreo', 'choreography',
             'workshop', 'open', 'night', 'show', 'live'}
VENUE_STOP = {'the', 'and', 'studio', 'studios', 'dance', 'center', 'centre', 'avenue', 'ave',
              'street', 'st', 'suite', 'ste', 'floor', 'fl', 'near', 'usa', 'park', 'way',
              'ne', 'nw', 'se', 'sw', 'wa', 'washington', 'north', 'south', 'east', 'west',
              'of', 'at', 'in', 'on'}
CITYISH = {'seattle', 'bellevue', 'redmond', 'issaquah', 'vancouver', 'vegas', 'burien', 'mercer',
           'island', 'downtown', 'capitol', 'eastside', 'washington', 'kirkland', 'renton',
           'tacoma', 'portland', 'california', 'nevada', 'lasvegas'}
def iso_dt(s):
    return dt.datetime.fromisoformat(s) if s else None
def name_words(n):
    return {w for w in re.findall(r'[a-z0-9]{4,}', (n or '').lower()) if w not in STOP}
def norm_name(n):
    return re.sub(r'[^a-z0-9]+', ' ', (n or '').lower()).strip()
def name_score(e, c):
    shared = name_words(e['name'] + ' ' + e.get('radar_id', '')) & name_words(c.get('name'))
    score = sum(0.25 if w in WEAK_NAME else 1 for w in shared)
    en, cn = norm_name(e['name']), norm_name(c.get('name'))
    if en and cn and en == cn:
        score += 2
    elif en and cn and len(min(en, cn, key=len)) >= 8 and (en in cn or cn in en):
        score += 1.5
    return score
def venue_tokens(p):
    toks = set()
    for t in re.findall(r'[a-z0-9]+', (p or '').lower()):
        if t in VENUE_STOP or len(t) < 2:
            continue
        if any(ch.isdigit() for ch in t) or len(t) >= 4:
            toks.add(t)
    return toks
def venue_match(e, c):
    shared = venue_tokens(e.get('place')) & venue_tokens(c.get('place'))
    return bool({t for t in shared if t not in CITYISH})
def time_compat(e, c):
    es, ee = iso_dt(e.get('start')), iso_dt(e.get('end'))
    cs, ce = iso_dt(c.get('start')), iso_dt(c.get('end'))
    if not es or not cs:
        return None
    def assumed_end(start, end):
        return end or start + dt.timedelta(hours=1, minutes=30)
    return es < assumed_end(cs, ce) and cs < assumed_end(es, ee)
pairs = []
for e in out:
    for c in cal:
        if c.get('date') != e['date']:
            continue
        tc = time_compat(e, c)
        if tc is False:
            continue
        ns = name_score(e, c)
        vm = venue_match(e, c)
        # Need a distinctive name (not just "heels") or the same venue at a compatible time.
        if not (ns >= 1 or (vm and tc)):
            continue
        pairs.append(((2 if tc else 0) + ns + (1 if vm else 0), e, c))
pairs.sort(key=lambda row: -row[0])
used_e, used_c = set(), set()
for _score, e, c in pairs:
    if id(e) in used_e or c['id'] in used_c:
        continue
    e['calendar_id'] = c['id']
    e['calendar_name'] = c['name']
    if missing_place(e.get('place')) and c.get('place'):
        e['place'] = c['place']
    used_e.add(id(e)); used_c.add(c['id'])

# Calendar-only events (Outlook / manual calendar, not in radar DATA). Include
# only when confirmed.txt or --confirm lists the calendar id or a short alias
# like seoulful1122, so other unmatched calendar items stay out of this file.
def short_cal_id(c):
    tokens = [w for w in re.findall(r'[a-z0-9]{4,}', (c.get('name') or '').lower())
              if w not in STOP and w not in WEAK_NAME]
    compact = (c.get('date') or '').replace('-', '')
    mmdd = compact[4:8] if len(compact) >= 8 else ''
    if tokens and mmdd:
        return tokens[0] + mmdd
    return c['id']

def fmt_cal_time_text(start, end):
    def fmt(iso):
        t = dt.datetime.fromisoformat(iso)
        h12 = t.hour % 12 or 12
        ap = 'AM' if t.hour < 12 else 'PM'
        return f'{h12}:{t.minute:02d} {ap}'
    if start and end:
        return f'{fmt(start)}–{fmt(end)}'
    if start:
        return f'{fmt(start)} start'
    return None

def extract_url(notes):
    if not notes:
        return None
    m = re.search(r'https?://\S+', notes)
    return m.group(0).rstrip(').,, . ]') if m else None

def guess_area(place):
    p = (place or '').lower()
    if 'las vegas' in p or 'vegas' in p:
        return 'Las Vegas'
    if any(x in p for x in ('bellevue', 'redmond', 'kirkland', 'issaquah', 'factoria', 'renton')):
        return 'Eastside'
    if 'seattle' in p:
        return 'Seattle'
    return None

existing_ids = {e['id'] for e in out}
for c in cal:
    if c['id'] in used_c:
        continue
    try:
        cdate = dt.date.fromisoformat(c['date'])
    except Exception:
        continue
    if not (start0 <= cdate <= horizon):
        continue
    sid = short_cal_id(c)
    if c['id'] not in confirmed and sid not in confirmed:
        continue
    oid = sid if sid not in existing_ids else c['id']
    existing_ids.add(oid)
    scene = c.get('scene') or ' events'
    notes = c.get('notes') or ''
    out.append({
        'id': oid,
        'name': c.get('name'),
        'date': c['date'],
        'start': c.get('start'),
        'end': c.get('end'),
        'time_text': fmt_cal_time_text(c.get('start'), c.get('end')),
        'timezone': 'America/Los_Angeles',
        'place': c.get('place'),
        'area': guess_area(c.get('place')),
        'indoor_outdoor': c.get('indoor_outdoor') or 'indoor',
        'scene': scene,
        'category': scene,
        'level': None,
        'dress_code': None,
        'vibe': notes or ' on the calendar plans you have already confirmed. ',
        'verdict': ' Top pick',
        'url': extract_url(notes),
        'status': 'confirmed',
        'calendar_id': c['id'],
        'calendar_name': c.get('name'),
    })
    used_c.add(c['id'])

out.sort(key=lambda e: (e['start'] or e['date']))
doc = {'source': 'seattle-events radar', 'radar_url': 'https://sunny-xia-ada.github.io/seattle-events/',
       'window': {'from': start0.isoformat(), 'to': horizon.isoformat()},
       'generated_at': dt.datetime.now().astimezone().isoformat(timespec='seconds'),
       'notes': 'status: confirmed = on her Outlook calendar (booked) or she said she will go; candidate = recommended. dress_code null = none listed. id stays stable across editions (radar id, plus -MMDD for multi-day events). calendar_id = the same event in calendar_events.json; treat them as ONE event (merge, keep the calendar id).',
       'events': out}
p = os.path.join(HERE, 'events_for_outfits.json')
json.dump(doc, open(p + '.tmp', 'w', encoding='utf-8'), ensure_ascii=False, indent=2); os.replace(p + '.tmp', p)
print(len(out), 'events ->', p)
