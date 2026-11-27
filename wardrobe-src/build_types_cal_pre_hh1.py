# -*- coding: utf-8 -*-
# Outfit page data = ONLY upcoming Outlook calendar events + current (role=primary/alternative) recs in outfit_recs.json.
# Past recs are kept in the file with role='archived' so other bots can still resolve rec_id; they are not shown.
import json,collections,subprocess,datetime,sys
W='/workspace/wardrobe/';F='/workspace/data/flow/'
TODAY='2026-11-11'
cal_all={x['id']:x for x in json.load(open(F+'calendar_events.json'))['events']}
cal={i:e for i,e in cal_all.items() if e['date']>=TODAY}
allrecs=json.load(open(F+'outfit_recs.json'))
recs=[r for r in allrecs if r.get('role','primary')=='primary']   # one primary per upcoming event
ALTS=[r for r in allrecs if r.get('role')=='alternative']
I={x['id']:x for x in json.load(open(W+'inventory.json'))}
SL={'top':' top','bottom':' bottoms','outerwear':' outerwear','shoes':'shoes','bag':'bag','bodysuit':' romper','accessory':' accessories'}
WK=' one  two  three  four  five  six  '
def it(i):
    x=I[i]; assert x['status']=='shipped',i
    assert not str(i).startswith('P-'),i
    return dict(s='x',sl=SL.get(x['category'],x['category']),n=x['product_name'],c=x['color'],i=x['image_url'],u=x['product_url'] if x['store']=='Musinsa' else '',w=0,id=i)
def tm(s,e):
    f=lambda z:datetime.datetime.fromisoformat(z).strftime('%H:%M')
    return f(s)+'–'+f(e)
TINA="Tina’s Dance Studios  ·  655 156th Ave SE, Bellevue"
COFFEE="Coffee Dance  ·  12021 Northup Way suite 202, Bellevue"
SHOWBOX="Showbox SoDo  ·  1700 1st Ave S, Seattle"
# event_id: (group, place, note)
META={
'cal-20261111-old-school-hiphop':('hiphop',TINA,' below class  need  rush  go  Coffee Dance   Jazz Funk( about  10–15  minutes car  process), Jazz Funk that look can wait in the car for now or  bring  go teach room  swap. '),
'cal-20261111-jazzfunk-mulan':('jazzfunk',COFFEE,'Jazz Funk polished: fitted short top + loose jeans.  from Tina’s Hip-hop   come only  about  15  minutes, tightly scheduled. '),
'cal-20261113-old-school-hiphop-plus':('hiphop',TINA,' below class 7:30 the same classroom right after KPOP"xg depends",  swap top  and  pants and you’re done. Tonight may below rain, please bring an umbrella or raincoat. '),
'cal-20261113-kpop-xg':('kpop',TINA,' right after 6:00–7:30   Hip-hop, the same classroom, a quick change between classes top  and  pants. Tonight may below rain, after the show please bring an umbrella or raincoat. '),
'cal-20261115-ive-looks-can-kill':('kpop',TINA,' class 6:00 end, Showbox SoDo 6:30 doors, 7:30 opening, Bellevue  to SoDo  large about  25–40  minutes,  please below leave right after class; concert that look can be left in the car to change. that day heavy rain, please bring an umbrella or raincoat. '),
'cal-20261115-boynextdoor':('concert',SHOWBOX,' calendar  press 7:00 until(door 6:30, opening 7:30). in the wardrobe no rain protection outerwear, Rusk the boots are not waterproof, below please bring an umbrella if it rains or raincoat. '),
}
GROUPS=[('hiphop',' Hip-hop class','bunny_sleep',0,'oversize top + loose pants'),
('jazzfunk',' Jazz Funk class','bunny_peek',0,' Korean Jazz Funk: fitted short top + loose jeans'),
('kpop',' K-pop class','bunny_dance',0,' loose, cool, and easy to move in'),
('concert',' concert','bunny_umbrella',1,' indoor standing-room ticket: comfortable enough to stand in all night, watch for rain on the way there and back')]
G=[dict(k=k,label=l,ill=ill,flip=f,desc=d,note='',opts=[]) for k,l,ill,f,d in GROUPS]
GI={g['k']:g for g in G}
assert {r['event_id'] for r in recs}==set(cal) and len(recs)==len(cal)==6
assert all(r['event_id'] not in cal_all or r.get('role')=='archived' or r['event_id'] in cal
           for r in allrecs if r.get('role') in('primary','alternative'))
for r in sorted(recs, key=lambda r: (r['date'], r['event_id'])):
    e=cal[r['event_id']]; g,place,note=META[r['event_id']]
    d=datetime.date.fromisoformat(e['date'])
    w=r['weather']; wx=' about  %s  ·  rainfall %d%%'%(('%d°F'%w['temp_f_min']) if w['temp_f_min']==w['temp_f_max'] else '%d–%d°F'%(w['temp_f_min'],w['temp_f_max']),w['rain_chance_pct'])
    sess=[dict(d='%d/%d'%(d.month,d.day),w='week'+WK[d.weekday()],t=tm(e['start'],e['end']),p=place,n=e['name'])]
    o=dict(id='',title=r['title'],pal=r['palette'],items=[it(x['id']) for x in r['items']],miss=[],reason=r['reason'],fit=e['name'],sess=sess,wx=wx,note=note,rec=r['rec_id'],ev=r['event_id'],evn=e['name'],ed=e['date'],alts=[])
    assert [x['n'] for x in o['items']]==[x['product_name'] for x in r['items']]
    GI[g]['opts'].append(o)
# ---- alternatives (2 per event, rec_id suffix -A1/-A2) for Try another look ----
byrec={r['rec_id']:r for r in recs}
byopt={o['rec']:o for g in G for o in g['opts']}
ALTNOTE={'cal-20261115-boynextdoor':META['cal-20261115-boynextdoor'][2],
         'cal-20261113-old-school-hiphop-plus':META['cal-20261113-old-school-hiphop-plus'][2],
         'cal-20261113-kpop-xg':META['cal-20261113-kpop-xg'][2],
         'cal-20261115-ive-looks-can-kill':META['cal-20261115-ive-looks-can-kill'][2]}
assert len(ALTS)==2*len(recs) and all(a['alt_of'] in byrec and a['event_id']==byrec[a['alt_of']]['event_id'] for a in ALTS)
for a in sorted(ALTS,key=lambda a:a['rec_id']):
    p=byrec[a['alt_of']]; o=byopt[p['rec_id']]
    n=len(o['alts'])+1
    assert a['rec_id']==p['rec_id']+'-A%d'%n, (a['rec_id'], p['rec_id']+'-A%d'%n)
    items=[it(i['id']) for i in a['items']]
    assert [x['n'] for x in items]==[x['product_name'] for x in a['items']]
    o['alts'].append(dict(rec=a['rec_id'],title=a['title'],pal=a['palette'],items=items,reason=a['reason'],note=ALTNOTE.get(a['event_id'],'')))
assert all(len(o['alts'])==2 for g in G for o in g['opts'])
ac=collections.Counter(x['id'] for g in G for o in g['opts'] for a in o['alts'] for x in a['items'])
pc={x['id'] for g in G for o in g['opts'] for x in o['items']}
assert all(v==1 for v in ac.values()),{k:v for k,v in ac.items() if v>1}   # alternatives unique too
assert not (set(ac)&pc),set(ac)&pc                                          # ...and disjoint from the primaries
print('ALTERNATIVES OK:',len(ac),'items, unique, none shared with primaries')
GI['hiphop']['note']='11/11 below class  need  rush  go  Coffee Dance   Jazz Funk; 11/13 below class right after  same  one teach room   KPOP. '
GI['jazzfunk']['note']='Jazz Funk polished: fitted short top + loose jeans. 11/11  from Tina’s Hip-hop   come tightly scheduled. '
GI['kpop']['note']='11/13 right after the previous Hip-hop, the same classroom; 11/15 below class need to rush to Showbox SoDo see concert. '
GI['concert']['note']=' no rain protection outerwear, below please bring an umbrella if it rains or raincoat. '
G=[g for g in G if g['opts']]   # drop empty groups
for g in G:
    for i,o in enumerate(g['opts'],1): o['id']=f"{g['k']}_{i}"; o['n']=i
c=collections.Counter(x['id'] for g in G for o in g['opts'] for x in o['items'])
assert all(v==1 for v in c.values()),{k:v for k,v in c.items() if v>1}
print('UNIQUENESS OK:',len(c),'primary items, no duplicates; page total',len(c)+len(ac),'distinct items')
bad=[]
for g in G:
    for o in g['opts']:
        for x in [y for y in o['items']+[z for a in o['alts'] for z in a['items']] if y['i']]:
            r=subprocess.run(['curl','-sIL','-m','20','-A','Mozilla/5.0','-o','/dev/null','-w','%{http_code}',x['i']],capture_output=True,text=True).stdout
            if r!='200': bad.append((x['id'],r))
# ---- shuffle pools (for Try another look after A2): per-event candidate pools, rules in pools.py ----
sys.path.insert(0,W); import pools as PL
PP,PI=PL.build(recs); PAGEPOOL,_=PL.export(PP,PI)
primary_by_ev={r['event_id']:{x['id'] for x in r['items']} for r in recs}
resale={r['id'] for r in __import__('csv').DictReader(open(W+'resale_candidates.csv',encoding='utf-8-sig'))}
for ev,p in PP.items():
    allp=[i for k in 'tbogs' for i in p[k]]
    assert allp and p['t'] and p['b'],ev
    assert not (set(allp)&resale),ev                                                            # no resale candidates
    assert not (set(allp)&{i for e,s2 in primary_by_ev.items() if e!=ev for i in s2}),ev        # none used by OTHER events' primaries
    assert all(I[i]['status']=='shipped' and not str(i).startswith('P-') for i in allp),ev
    if p['rule'] in('powerjazz','hiphop','choreo','kpop','jazzfunk','online'): assert not p['g'] and not p['s'],ev   # class/online: no bag/shoes
    assert sum(1 for t in p['t'] for b in p['b'] if PL.pal_ok([('t',PI[t][2]),('b',PI[b][2])]))>=100,ev   # plenty of palette-valid combos
print('POOLS OK:',{PP[e]['rule']+':'+e.split('-',2)[-1]:{k:len(PP[e][k]) for k in 'tbogs'} for e in PP})
json.dump(PAGEPOOL,open(W+'_pool.json','w'),ensure_ascii=False,separators=(',',':'))
print('bad images',bad,'no image:',[x['id'] for g in G for o in g['opts'] for x in o['items']+[z for a in o['alts'] for z in a['items']] if not x['i']])
json.dump(G,open(W+'_types.json','w'),ensure_ascii=False,indent=1)
print({g['k']:len(g['opts']) for g in G})
