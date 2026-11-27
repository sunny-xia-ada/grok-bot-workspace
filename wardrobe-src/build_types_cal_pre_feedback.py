# -*- coding: utf-8 -*-
# Outfit page data = ONLY Yidan’s Outlook calendar events + outfit_recs.json (one card per event)
import json,collections,subprocess
W='/workspace/wardrobe/';F='/workspace/data/flow/'
cal={x['id']:x for x in json.load(open(F+'calendar_events.json'))['events']}
recs=json.load(open(F+'outfit_recs.json'))
I={x['id']:x for x in json.load(open(W+'inventory.json'))}
SL={'top':' top','bottom':' bottoms','outerwear':' outerwear','shoes':'shoes','bag':'bag','bodysuit':' romper','accessory':' accessories'}
WK=' one  two  three  four  five  six  '
import datetime
def it(i):
    x=I[i]; assert x['status']=='shipped',i
    return dict(s='x',sl=SL.get(x['category'],x['category']),n=x['product_name'],c=x['color'],i=x['image_url'],u=x['product_url'] if x['store']=='Musinsa' else '',w=0,id=i)
def tm(s,e):
    f=lambda z:datetime.datetime.fromisoformat(z).strftime('%H:%M')
    return f(s)+'–'+f(e)
TINA="Tina’s Dance Studios  ·  655 156th Ave SE, Bellevue"
META={  # event_id: (group, title, palette, place, extra session label, note)
'cal-20261105-power-jazz':('powerjazz',' white cutout tank + navy wide-leg jeans',' navy + white',TINA,'',''),
'cal-20261106-ai4life':('online',' dark green off-shoulder + dark brown loose jeans',' green + brown','Microsoft Teams, online (upper body only)','',''),
'cal-20261106-old-school-hiphop':('hiphop',' black oversized-collar shirt + black star loose jeans + black jacket',' all black(black jacket)',TINA,'',' below class 7:30 right after Lexi Choreography class, the same classroom:  take off outerwear  and  shirt switch to navy shorts T, jeans switch to athletic shorts,  two minutes all set. '),
'cal-20261106-lexi':('choreo',' navy athletic shorts T + gray athletic shorts',' navy + light gray',TINA,'',' right after 6–7:30 Hip-hop, the same classroom, a quick change between classes top  and  pants. '),
'cal-20261108-tambourine':('kpop',' white short T + light blue stripes loose shorts',' white + light blue',TINA,'',''),
'cal-20261115-boynextdoor':('concert',' white long-sleeve + navy polka-dot tapered pants + brown soft boots + white hold bag',' white + navy(brown boots)','Showbox SoDo  ·  1700 1st Ave S, Seattle','',' calendar  write 7:00 PM(radar  write 7:30 opening),  press 7:00 until. weather  is  11 -day forecast, check again closer to the date see. in the wardrobe no rain protection outerwear(the only black jacket  use at Hip-hop that look), below rain  please self bring raincoat/umbrella. '),
}
GROUPS=[('powerjazz',' Power Jazz class','bunny_dance',1,'Power Jazz: fitted short top + loose pants / jeans, clean and sharp'),
('online',' online meetup','bear_laptop',0,' online  will discuss: photogenic top is enough, comfortable outfit simple single'),
('hiphop',' Hip-hop class','bunny_sleep',0,'oversize top + loose pants'),
('choreo',' Choreography class','bunny_peek',1,'Hip-hop choreography: loose, easy to move in'),
('kpop',' K-pop class','bunny_dance',0,' loose, cool, and easy to move in'),
('concert',' concert','bunny_umbrella',1,' indoor standing-room ticket: comfortable enough to stand in all night, watch for rain on the way there and back')]
G=[dict(k=k,label=l,ill=ill,flip=f,desc=d,note='',opts=[]) for k,l,ill,f,d in GROUPS]
GI={g['k']:g for g in G}
assert {r['event_id'] for r in recs}==set(cal) and len(recs)==len(cal)==6
for r in recs:
    e=cal[r['event_id']]; g,title,pal,place,_,note=META[r['event_id']]
    d=datetime.date.fromisoformat(e['date'])
    w=r['weather']; wx=' about  %s  ·  rainfall %d%%'%(('%d°F'%w['temp_f_min']) if w['temp_f_min']==w['temp_f_max'] else '%d–%d°F'%(w['temp_f_min'],w['temp_f_max']),w['rain_chance_pct'])
    if r['event_id']=='cal-20261115-boynextdoor': wx+='(11  days  after forecast)'
    sess=[dict(d='%d/%d'%(d.month,d.day),w='week'+WK[d.weekday()],t=tm(e['start'],e['end']),p=place,n=e['name'])]
    o=dict(id='',title=title,pal=pal,items=[it(x['id']) for x in r['items']],miss=[],reason=r['reason'],fit=e['name'],sess=sess,wx=wx,note=note,rec=r['rec_id'])
    assert [x['n'] for x in o['items']]==[x['product_name'] for x in r['items']]
    GI[g]['opts'].append(o)
GI['hiphop']['note']='11/6 below class right after Lexi Choreography class, the same classroom, tightly scheduled. '
GI['concert']['note']=' no rain protection outerwear, below rain  please self bring. '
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
        for x in [y for y in o['items'] if y['i']]:
            r=subprocess.run(['curl','-sIL','-m','20','-A','Mozilla/5.0','-o','/dev/null','-w','%{http_code}',x['i']],capture_output=True,text=True).stdout
            if r!='200': bad.append((x['id'],r))
print('bad images',bad,'no image:',[x['id'] for g in G for o in g['opts'] for x in o['items'] if not x['i']])
json.dump(G,open(W+'_types.json','w'),ensure_ascii=False,indent=1)
print({g['k']:len(g['opts']) for g in G})
