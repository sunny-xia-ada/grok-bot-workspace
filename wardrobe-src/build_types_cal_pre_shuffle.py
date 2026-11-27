# -*- coding: utf-8 -*-
# Outfit page data = ONLY Yidan's Outlook calendar events + outfit_recs.json (one card per event)
import json,collections,subprocess
W='/workspace/wardrobe/';F='/workspace/data/flow/'
cal={x['id']:x for x in json.load(open(F+'calendar_events.json'))['events']}
allrecs=json.load(open(F+'outfit_recs.json'))
recs=[r for r in allrecs if r.get('role','primary')!='alternative']   # one primary per event
ALTS=[r for r in allrecs if r.get('role')=='alternative']
I={x['id']:x for x in json.load(open(W+'inventory.json'))}
SL={'top':'上衣','bottom':'下装','outerwear':'外套','shoes':'鞋','bag':'包','bodysuit':'连体衣','accessory':'配件'}
WK='一二三四五六日'
import datetime
def it(i):
    x=I[i]; assert x['status']=='shipped',i
    return dict(s='x',sl=SL.get(x['category'],x['category']),n=x['product_name'],c=x['color'],i=x['image_url'],u=x['product_url'] if x['store']=='Musinsa' else '',w=0,id=i)
def tm(s,e):
    f=lambda z:datetime.datetime.fromisoformat(z).strftime('%H:%M')
    return f(s)+'–'+f(e)
TINA="Tina's Dance Studios · 655 156th Ave SE, Bellevue"
META={  # event_id: (group, title, palette, place, extra session label, note)
'cal-20261105-power-jazz':('powerjazz','白色镂空背心 + 深蓝宽腿牛仔裤','深蓝 + 白',TINA,'',''),
'cal-20261106-ai4life':('online','深绿一字肩 + 深棕宽松牛仔裤','绿 + 棕','Microsoft Teams 线上（只露上半身）','',''),
'cal-20261106-old-school-hiphop':('hiphop','黑色大号领衬衫 + 黑色星星宽松牛仔裤 + 黑色外套','全黑（黑色外套）',TINA,'','下课 7:30 紧接 Lexi 编舞课，同一间教室：脱外套和衬衫换藏蓝短 T，牛仔裤换运动短裤，两分钟搞定。'),
'cal-20261106-lexi':('choreo','藏蓝运动短 T + 灰色运动短裤','藏蓝 + 浅灰',TINA,'','紧接 6–7:30 Hip-hop，同一间教室，课间快速换上衣和裤子。'),
'cal-20261108-tambourine':('kpop','白短 T + 浅蓝条纹宽松短裤','白 + 浅蓝',TINA,'',''),
'cal-20261115-boynextdoor':('concert','白色长袖 + 深蓝点点束脚裤 + 棕色软靴 + 白色托包','白 + 深蓝（棕色靴子）','Showbox SoDo · 1700 1st Ave S, Seattle','','日历写 7:00 PM（radar 写 7:30 开场），按 7:00 前到。天气是 11 天后的预报，临近再看。衣橱里没有防雨外套（唯一的黑色外套用在 Hip-hop 那套），下雨请自带雨衣/伞。'),
}
GROUPS=[('powerjazz','Power Jazz 课','bunny_dance',1,'Power Jazz：贴身短上衣 + 宽松裤 / 牛仔裤，干净利落'),
('online','线上 meetup','bear_laptop',0,'线上会议：上镜的上衣就好，舒服简单'),
('hiphop','Hip-hop 课','bunny_sleep',0,'oversize 上衣 + 宽松裤'),
('choreo','编舞课','bunny_peek',1,'Hip-hop 编舞：宽松、好动'),
('kpop','K-pop 课','bunny_dance',0,'宽松、酷、好活动'),
('concert','演唱会','bunny_umbrella',1,'室内站票：好站一晚，来回路上注意防雨')]
G=[dict(k=k,label=l,ill=ill,flip=f,desc=d,note='',opts=[]) for k,l,ill,f,d in GROUPS]
GI={g['k']:g for g in G}
assert {r['event_id'] for r in recs}==set(cal) and len(recs)==len(cal)==6
for r in recs:
    e=cal[r['event_id']]; g,title,pal,place,_,note=META[r['event_id']]
    d=datetime.date.fromisoformat(e['date'])
    w=r['weather']; wx='约 %s · 降雨 %d%%'%(('%d°F'%w['temp_f_min']) if w['temp_f_min']==w['temp_f_max'] else '%d–%d°F'%(w['temp_f_min'],w['temp_f_max']),w['rain_chance_pct'])
    if r['event_id']=='cal-20261115-boynextdoor': wx+='（11 天后预报）'
    sess=[dict(d='%d/%d'%(d.month,d.day),w='周'+WK[d.weekday()],t=tm(e['start'],e['end']),p=place,n=e['name'])]
    o=dict(id='',title=title,pal=pal,items=[it(x['id']) for x in r['items']],miss=[],reason=r['reason'],fit=e['name'],sess=sess,wx=wx,note=note,rec=r['rec_id'],ev=r['event_id'],evn=e['name'],ed=e['date'])
    assert [x['n'] for x in o['items']]==[x['product_name'] for x in r['items']]
    GI[g]['opts'].append(o)
# ---- alternatives (2 per event, rec_id suffix -A1/-A2) for 换一套 ----
byrec={r['rec_id']:r for r in recs}
ALTNOTE={'cal-20261115-boynextdoor':META['cal-20261115-boynextdoor'][5]}  # rain note applies to every variant; other notes are primary-specific
assert len(ALTS)==2*len(recs)==12 and all(a['alt_of'] in byrec and a['event_id']==byrec[a['alt_of']]['event_id'] for a in ALTS)
for g in G:
    for o in g['opts']: o['alts']=[]
for a in sorted(ALTS,key=lambda a:a['rec_id']):
    p=byrec[a['alt_of']]; g=META[p['event_id']][0]
    assert a['rec_id']==p['rec_id']+'-A%d'%(len(GI[g]['opts'][0]['alts'])+1),a['rec_id']
    assert [x['n'] for x in [it(i['id']) for i in a['items']]]==[x['product_name'] for x in a['items']]
    GI[g]['opts'][0]['alts'].append(dict(rec=a['rec_id'],title=a['title'],pal=a['palette'],items=[it(i['id']) for i in a['items']],reason=a['reason'],note=ALTNOTE.get(a['event_id'],'')))
assert all(len(o['alts'])==2 for g in G for o in g['opts'])
ac=collections.Counter(x['id'] for g in G for o in g['opts'] for a in o['alts'] for x in a['items'])
pc={x['id'] for g in G for o in g['opts'] for x in o['items']}
assert all(v==1 for v in ac.values()),{k:v for k,v in ac.items() if v>1}   # alternatives unique too
assert not (set(ac)&pc),set(ac)&pc                                          # ...and disjoint from the primaries
print('ALTERNATIVES OK:',len(ac),'items, unique, none shared with primaries')
GI['hiphop']['note']='11/6 下课紧接 Lexi 编舞课，同一间教室，衔接很紧。'
GI['concert']['note']='没有防雨外套，下雨请自带。'
for g in G:
    assert len(g['opts'])==1,(g['k'],len(g['opts']))
    for i,o in enumerate(g['opts'],1): o['id']=f"{g['k']}_{i}"; o['n']=i
c=collections.Counter(x['id'] for g in G for o in g['opts'] for x in o['items'])
assert all(v==1 for v in c.values()),{k:v for k,v in c.items() if v>1}
assert sum(c.values())==15,sum(c.values())
print('UNIQUENESS OK:',len(c),'items, no duplicates')
bad=[]
for g in G:
    for o in g['opts']:
        for x in [y for y in o['items']+[z for a in o['alts'] for z in a['items']] if y['i']]:
            r=subprocess.run(['curl','-sIL','-m','20','-A','Mozilla/5.0','-o','/dev/null','-w','%{http_code}',x['i']],capture_output=True,text=True).stdout
            if r!='200': bad.append((x['id'],r))
print('bad images',bad,'no image:',[x['id'] for g in G for o in g['opts'] for x in o['items']+[z for a in o['alts'] for z in a['items']] if not x['i']])
json.dump(G,open(W+'_types.json','w'),ensure_ascii=False,indent=1)
print({g['k']:len(g['opts']) for g in G})
