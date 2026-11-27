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
SL={'top':'上衣','bottom':'下装','outerwear':'外套','shoes':'鞋','bag':'包','bodysuit':'连体衣','accessory':'配件'}
WK='一二三四五六日'
def it(i):
    x=I[i]; assert x['status']=='shipped',i
    assert not str(i).startswith('P-'),i
    return dict(s='x',sl=SL.get(x['category'],x['category']),n=x['product_name'],c=x['color'],i=x['image_url'],u=x['product_url'] if x['store']=='Musinsa' else '',w=0,id=i)
def tm(s,e):
    f=lambda z:datetime.datetime.fromisoformat(z).strftime('%H:%M')
    return f(s)+'–'+f(e)
TINA="Tina's Dance Studios · 655 156th Ave SE, Bellevue"
COFFEE="Coffee Dance · 12021 Northup Way suite 202, Bellevue"
SHOWBOX="Showbox SoDo · 1700 1st Ave S, Seattle"
# event_id: (group, place, note)
META={
'cal-20261111-old-school-hiphop':('hiphop',TINA,'下课要赶去 Coffee Dance 的 Jazz Funk（约 10–15 分钟车程），Jazz Funk 那套可以先放车上或带去教室换。'),
'cal-20261111-jazzfunk-mulan':('jazzfunk',COFFEE,'Jazz Funk 规矩：贴身短上衣 + 宽松牛仔裤。从 Tina’s Hip-hop 过来只有约 15 分钟，衔接很紧。'),
'cal-20261113-old-school-hiphop-plus':('hiphop',TINA,'下课 7:30 同一间教室紧接 KPOP《xg depends》，换上衣和裤子即可。今晚可能下雨，请自带伞或雨衣。'),
'cal-20261113-kpop-xg':('kpop',TINA,'紧接 6:00–7:30 的 Hip-hop，同一间教室，课间快速换上衣和裤子。今晚可能下雨，散场请自带伞或雨衣。'),
'cal-20261115-ive-looks-can-kill':('kpop',TINA,'课 6:00 结束，Showbox SoDo 6:30 开门、7:30 开场，Bellevue 到 SoDo 大约 25–40 分钟，请下课马上出发；演唱会那套可放车上换。当天雨很大，请自带伞或雨衣。'),
'cal-20261115-boynextdoor':('concert',SHOWBOX,'日历按 7:00 前到（门 6:30，开场 7:30）。衣橱里没有防雨外套，Rusk 靴子不防水，下雨请自带伞或雨衣。'),
}
GROUPS=[('hiphop','Hip-hop 课','bunny_sleep',0,'oversize 上衣 + 宽松裤'),
('jazzfunk','Jazz Funk 课','bunny_peek',0,'韩系 Jazz Funk：贴身短上衣 + 宽松牛仔裤'),
('kpop','K-pop 课','bunny_dance',0,'宽松、酷、好活动'),
('concert','演唱会','bunny_umbrella',1,'室内站票：好站一晚，来回路上注意防雨')]
G=[dict(k=k,label=l,ill=ill,flip=f,desc=d,note='',opts=[]) for k,l,ill,f,d in GROUPS]
GI={g['k']:g for g in G}
assert {r['event_id'] for r in recs}==set(cal) and len(recs)==len(cal)==6
assert all(r['event_id'] not in cal_all or r.get('role')=='archived' or r['event_id'] in cal
           for r in allrecs if r.get('role') in('primary','alternative'))
for r in sorted(recs, key=lambda r: (r['date'], r['event_id'])):
    e=cal[r['event_id']]; g,place,note=META[r['event_id']]
    d=datetime.date.fromisoformat(e['date'])
    w=r['weather']; wx='约 %s · 降雨 %d%%'%(('%d°F'%w['temp_f_min']) if w['temp_f_min']==w['temp_f_max'] else '%d–%d°F'%(w['temp_f_min'],w['temp_f_max']),w['rain_chance_pct'])
    sess=[dict(d='%d/%d'%(d.month,d.day),w='周'+WK[d.weekday()],t=tm(e['start'],e['end']),p=place,n=e['name'])]
    o=dict(id='',title=r['title'],pal=r['palette'],items=[it(x['id']) for x in r['items']],miss=[],reason=r['reason'],fit=e['name'],sess=sess,wx=wx,note=note,rec=r['rec_id'],ev=r['event_id'],evn=e['name'],ed=e['date'],alts=[])
    assert [x['n'] for x in o['items']]==[x['product_name'] for x in r['items']]
    GI[g]['opts'].append(o)
# ---- alternatives (2 per event, rec_id suffix -A1/-A2) for 换一套 ----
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
GI['hiphop']['note']='11/11 下课要赶去 Coffee Dance 的 Jazz Funk；11/13 下课紧接同一教室的 KPOP。'
GI['jazzfunk']['note']='Jazz Funk 规矩：贴身短上衣 + 宽松牛仔裤。11/11 从 Tina’s Hip-hop 过来衔接很紧。'
GI['kpop']['note']='11/13 紧接前面的 Hip-hop，同一间教室；11/15 下课要赶到 Showbox SoDo 看演唱会。'
GI['concert']['note']='没有防雨外套，下雨请自带伞或雨衣。'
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
# ---- shuffle pools (for 换一套 after A2): per-event candidate pools, rules in pools.py ----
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
