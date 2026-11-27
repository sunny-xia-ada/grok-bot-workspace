# -*- coding: utf-8 -*-
# Outfit page data = ONLY upcoming events in page_events.json + current (role=primary/alternative) recs.
# Past recs are kept in outfit_recs.json with role='archived' so other bots can still resolve rec_id; they are not shown.
import json,collections,subprocess,datetime,sys,os
W='/workspace/wardrobe/';F='/workspace/data/flow/'
PE=json.load(open(F+'page_events.json'))
cal={x['id']:x for x in PE['events']}
allrecs=json.load(open(F+'outfit_recs.json'))
recs=[r for r in allrecs if r.get('role','primary')=='primary' and r['event_id'] in cal]
ALTS=[r for r in allrecs if r.get('role')=='alternative' and r['event_id'] in cal]
I={x['id']:x for x in json.load(open(W+'inventory.json'))}
SL={'top':' top','bottom':' bottoms','outerwear':' outerwear','shoes':'shoes','bag':'bag','bodysuit':' romper','accessory':' accessories','dress':' mini dress','set':' mini dress','legwear':' socks'}
WK=' one  two  three  four  five  six  '
def it(i):
    x=I[i]; assert x['status']=='shipped',i
    assert not str(i).startswith('P-'),i
    return dict(s='x',sl=SL.get(x['category'],x['category']),n=x['product_name'],c=x['color'],i=x['image_url'],u=x['product_url'] if x['store']=='Musinsa' else '',w=0,id=i)
def tm(s,e):
    f=lambda z:datetime.datetime.fromisoformat(z).strftime('%H:%M')
    if s and e: return f(s)+'–'+f(e)
    if s: return f(s)
    return ''
META={e['id']:(e.get('group') or 'online', e.get('place_short') or e.get('place') or '', e.get('note') or '') for e in PE['events']}
DEFAULT_GROUPS=[
    ('hiphop',' Hip-hop class','bunny_sleep',0,' Hip-hop: loose top + pants'),
    ('jazzfunk',' Jazz Funk class','bunny_peek',0,' Korean Jazz Funk: fitted short top + loose jeans'),
    ('kpop',' K-pop class','bunny_dance',0,' loose, cool, and easy to move in'),
    ('choreo',' Choreography class','bunny_dance',0,' choreography: its own group,  good events'),
    ('powerjazz',' Power Jazz class','bunny_peek',0,' Power Jazz class'),
    ('heels',' Heels class','bunny_peek',0,'Heels: fitted / romper  feel top + mini skirt or shorts'),
    ('concert',' concert','bunny_umbrella',1,' indoor standing-room ticket: comfortable enough to stand in all night, watch for rain on the way there and back'),
    ('social',' gathering / social','bunny_peek',0,' birthday, gathering, dinner: everyday good for going out see outfit, don’t wear athletic clothes / leggings'),
    ('online',' other events','bear_laptop',0,' comfortable, occasion suitable'),
]
groups_src=PE.get('groups') or [dict(k=k,label=l,ill=ill,flip=f,desc=d) for k,l,ill,f,d in DEFAULT_GROUPS]
G=[dict(k=g['k'],label=g['label'],ill=g['ill'],flip=g.get('flip',0),desc=g.get('desc',''),note='',opts=[]) for g in groups_src]
GI={g['k']:g for g in G}
assert {r['event_id'] for r in recs}==set(cal) and len(recs)==len(cal), ({r['event_id'] for r in recs}, set(cal))
assert all(r['event_id'] in cal for r in recs+ALTS)
for r in sorted(recs, key=lambda r: (r['date'], r.get('start') or '', r['event_id'])):
    e=cal[r['event_id']]; g,place,note=META[r['event_id']]
    d=datetime.date.fromisoformat(e['date'])
    w=r['weather']
    if w.get('temp_f_min') is None:
        wx=''
    elif w.get('temp_f_min')==w.get('temp_f_max'):
        wx=' about  %s  ·  rainfall %d%%'%('%d°F'%w['temp_f_min'], w.get('rain_chance_pct') or 0)
    else:
        wx=' about  %d–%d°F  ·  rainfall %d%%'%(w['temp_f_min'], w['temp_f_max'], w.get('rain_chance_pct') or 0)
    sess=[dict(d='%d/%d'%(d.month,d.day),w='week'+WK[d.weekday()],t=tm(e.get('start'),e.get('end')),p=place,n=e['name'])]
    o=dict(id='',title=r['title'],pal=r['palette'],items=[it(x['id']) for x in r['items']],miss=[],reason=r['reason'],fit=e['name'],sess=sess,wx=wx,note=note,rec=r['rec_id'],ev=r['event_id'],evn=e['name'],ed=e['date'],alts=[])
    assert [x['n'] for x in o['items']]==[x['product_name'] for x in r['items']]
    assert g in GI, g
    GI[g]['opts'].append(o)
# ---- alternatives (2 per event, rec_id suffix -A#) for Try another look ----
byrec={r['rec_id']:r for r in recs}
byopt={o['rec']:o for g in G for o in g['opts']}
assert len(ALTS)==2*len(recs) and all(a['alt_of'] in byrec and a['event_id']==byrec[a['alt_of']]['event_id'] for a in ALTS)
for a in sorted(ALTS,key=lambda a:a['rec_id']):
    p=byrec[a['alt_of']]; o=byopt[p['rec_id']]
    assert a['rec_id'].startswith(p['rec_id']+'-A') and a['rec_id'][len(p['rec_id'])+2:].isdigit(), (a['rec_id'], p['rec_id'])
    items=[it(i['id']) for i in a['items']]
    assert [x['n'] for x in items]==[x['product_name'] for x in a['items']]
    o['alts'].append(dict(rec=a['rec_id'],title=a['title'],pal=a['palette'],items=items,reason=a['reason'],note=META.get(a['event_id'],('','',''))[2]))
assert all(len(o['alts'])==2 for g in G for o in g['opts'])
ac=collections.Counter(x['id'] for g in G for o in g['opts'] for a in o['alts'] for x in a['items'])
pc={x['id'] for g in G for o in g['opts'] for x in o['items']}
assert all(v==1 for v in ac.values()),{k:v for k,v in ac.items() if v>1}   # alternatives unique too
assert not (set(ac)&pc),set(ac)&pc                                          # ...and disjoint from the primaries
print('ALTERNATIVES OK:',len(ac),'items, unique, none shared with primaries')
for g in G:
    if g['k'] in (PE.get('group_notes') or {}):
        g['note']=PE['group_notes'][g['k']]
G=[g for g in G if g['opts']]   # drop empty groups
for g in G:
    for i,o in enumerate(g['opts'],1): o['id']=f"{g['k']}_{i}"; o['n']=i
c=collections.Counter(x['id'] for g in G for o in g['opts'] for x in o['items'])
assert all(v==1 for v in c.values()),{k:v for k,v in c.items() if v>1}
print('UNIQUENESS OK:',len(c),'primary items, no duplicates; page total',len(c)+len(ac),'distinct items')
bad=[]
if os.environ.get('SKIP_IMAGES')=='1':
    print('SKIP_IMAGES=1, not curling item photos')
else:
    for g in G:
        for o in g['opts']:
            for x in [y for y in o['items']+[z for a in o['alts'] for z in a['items']] if y['i']]:
                r=subprocess.run(['curl','-sIL','-m','20','-A','Mozilla/5.0','-o','/dev/null','-w','%{http_code}',x['i']],capture_output=True,text=True).stdout
                if r!='200': bad.append((x['id'],r))
# ---- shuffle pools (for Try another look after A2): per-event candidate pools, rules in pools.py ----
sys.path.insert(0,W); import pools as PL
event_rules={e['id']:e['rule'] for e in PE['events'] if e.get('rule')}
PP,PI=PL.build(recs, event_rules=event_rules); PAGEPOOL,_=PL.export(PP,PI)
primary_by_ev={r['event_id']:{x['id'] for x in r['items']} for r in recs}
resale={r['id'] for r in __import__('csv').DictReader(open(W+'resale_candidates.csv',encoding='utf-8-sig'))}
for ev,p in PP.items():
    allp=[i for k in 'tbogsd' for i in p[k]]
    if p.get('mode')=='male':   # Yidan 2026-11-16: male-artist concert -> mini dress only
        assert allp and p['d'] and not p['t'] and not p['b'],ev
    else:
        assert allp and p['t'] and p['b'],ev
    assert not (set(allp)&resale),ev                                                            # no resale candidates
    assert not (set(allp)&{i for e,s2 in primary_by_ev.items() if e!=ev for i in s2}),ev        # none used by OTHER events' primaries
    assert all(I[i]['status']=='shipped' and not str(i).startswith('P-') for i in allp),ev
    if p['rule'] in('powerjazz','hiphop','choreo','kpop','jazzfunk','heels','online'): assert not p['g'] and not p['s'],ev   # class/online: no bag/shoes
    n_ok=sum(1 for t in p['t'] for b in p['b'] if PL.pal_ok([('t',PI[t][2]),('b',PI[b][2])]))+len(p.get('d') or [])
    assert n_ok>=(1 if p.get('mode')=='male' else 80), (ev,n_ok)   # plenty of palette-valid combos (80 if the style pool is small)
print('POOLS OK:',{PP[e]['rule']+':'+e.split('-',2)[-1]:{k:len(PP[e][k]) for k in 'tbogsd'} for e in PP})
json.dump(PAGEPOOL,open(W+'_pool.json','w'),ensure_ascii=False,separators=(',',':'))
print('bad images',bad,'no image:',[x['id'] for g in G for o in g['opts'] for x in o['items']+[z for a in o['alts'] for z in a['items']] if not x['i']])
if bad:
    raise SystemExit('image check failed: '+str(bad))
json.dump(G,open(W+'_types.json','w'),ensure_ascii=False,indent=1)
print({g['k']:len(g['opts']) for g in G})
