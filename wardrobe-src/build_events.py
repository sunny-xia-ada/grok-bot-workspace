# -*- coding: utf-8 -*-
import json, sys, datetime
sys.path.insert(0,'/workspace/wardrobe')
from events_data import *
H=json.load(open('/workspace/wardrobe/_wx_hourly.json'))['hourly']
D=json.load(open('/workspace/wardrobe/_wx_daily.json'))['daily']
def hours(date,win):
    mm,dd=date.split('/'); ds=f'2026-{int(mm):02d}-{int(dd):02d}'
    t=[];
    lo,hi=win
    for i,ts in enumerate(H['time']):
        if ts.startswith(ds):
            h=int(ts[11:13])
            if h>=int(lo) and h<=int(hi+0.99) and h<=int(hi) or (h>=int(lo) and h<hi+0.01):
                t.append(H['temperature_2m'][i])
    return t
def wx(date,win):
    if date in RAIN:
        t=hours(date,win)
        if not t: t=[0]
        lo,hi=round(min(t)),round(max(t))
        night = (win[0]+win[1])/2>=17 or win[0]>=17
        r=RAIN[date][1 if night else 0]
        temp=f'{lo}–{hi}°C' if lo!=hi else f'{lo}°C'
        return f' about  {temp}  ·  {r}'
    return ' ceremony  style 11 mid-month:  about  5–11°C, often light rain( super  out forecast range,  not forecast value)'
SW={'DevFest Seattle':(9,16),' Diwali':(12,17),'K-Pop int/adv':(12.5,14),'Intermediate Choreography(regular class)':(17,18.5),"Doja Cat Night 'Just Us'":(19.5,21),' Georgetown Morgue haunted house':(19,22)}
def item(sl,n,idx=None,e=None):
    x=OK[I(n)]
    return dict(s=sl,sl=SL[sl],n=x['product_name'],c=x['color'],i=x['image_url'],u=x['product_url'] if x['store']=='Musinsa' else '',w=1 if x['status'].startswith('ordered') else 0,id=x['id'])
out=[]
for e in E:
    o=dict(id=e['id'],date=e['date'],dow=e['dow'],time=e['time'],kind=e['kind'],name=e['name'],place=e['place'],wx=wx(e['date'],e['win']),
           reason=e['reason'],miss=e['miss'],note=e.get('note',''))
    its=[]
    for k,(sl,n) in enumerate(e['items']):
        d=item(sl,n)
        if 'tlabels' in e and k in e['tlabels']: d['sl']=e['tlabels'][k]
        its.append(d)
    o['items']=its
    if 'swaps' in e:
        o['swaps']=[dict(time=s['time'],name=s['name'],place=s['place'],chg=s['chg'],wx=wx(e['date'],SW[s['name']]),miss=s['miss'],items=[item(a,b) for a,b in s['items']]) for s in e['swaps']]
    out.append(o)
json.dump(out,open('/workspace/wardrobe/_events.json','w'),ensure_ascii=False,indent=1)
print(len(out))
for o in out: print(o['date'],o['time'],o['name'][:30],'|',o['wx'])
for o in out:
    for s in o.get('swaps',[]): print('  swap',s['time'],s['name'],'|',s['wx'])

# ---- daily summary
DAYS=[('11/3',' Tue',' cloudy, dry'),('11/4',' Wed',' noon after on light rain'),('11/5',' Thu',' Daytime cloudy, evening light rain'),('11/6',' Fri',' light rain'),('11/7',' Sat',' shade, light rain at night'),
 ('11/8',' Sun',' light rain, wettest day'),('11/9',' Mon',' cloudy, light rain possible'),('11/10',' Tue',' cloudy, dry'),('11/11',' Wed',' cloudy, dry'),('11/12',' Thu',' cloudy, dry'),('11/15',' Sun',' below rain'),('11/17',' Tue',' cloudy')]
summ=[]
for d,w,t in DAYS:
    mm,dd=d.split('/'); ds=f'2026-{int(mm):02d}-{int(dd):02d}'
    i=D['time'].index(ds)
    summ.append(dict(d=d,w=w,lo=round(D['temperature_2m_min'][i]),hi=round(D['temperature_2m_max'][i]),t=t,mm=D['precipitation_sum'][i]))
json.dump(summ,open('/workspace/wardrobe/_wxsum.json','w'),ensure_ascii=False)
print(summ)

# ---- markdown
def mi(it): return f"{it['sl']}: {it['n']}({it['c'] or '—'})"+('*' if it['w'] else '')
L=['# Yidan 11   Event outfits(Seattle)','',
' generate at 2026-11-02 20:30 PT. only use in the wardrobe ones you already have item( already exclude back goods/Cancel/beauty makeup), name and color even take self inventory.json;  flag *   item order status is "ordered, no shipping email found", please confirm it has arrived. ','',
'## weather pick need',' data: Open-Meteo(Seattle) warm degree + rainfall  amount, NWS (api.weather.gov) chance of rain; Bellevue and Seattle mutual poor about  1°C   inside. 11/18 of after  super  out forecast,  use  ceremony  style 11 mid-month weather( about  5–11°C, often light rain). ']
for s in summ: L.append(f"- {s['d']} {s['w']}: {s['lo']}–{s['hi']}°C, {s['t']}"+(f"(drop water about  {s['mm']} mm)" if s['mm']>=0.5 else ''))
L+=['- 11/18, 11/20–22, 11/28: forecast besides,  press  ceremony  style 11 mid-month weather( about  5–11°C, often light rain). ','']
L.append('## one by one event outfit'); L.append('')
cur=None
for o in out:
    if o['date']!=cur:
        cur=o['date']; L+=[f"### {o['date']} {o['dow']}",'']
    L.append(f"**{o['name']}**  ·  {o['time']}  ·  {o['place']}")
    L.append(f"- weather: {o['wx']}")
    if o['note']: L.append(f"- note: {o['note']}")
    for it in o['items']: L.append('- '+mi(it))
    for m in o['miss']: L.append(f"- missing: {m}")
    L.append(f"- reason: {o['reason']}")
    if o.get('swaps'):
        L.append('-  swap  pack: ')
        for s in o['swaps']:
            L.append(f"  - {s['time']} {s['name']}({s['place']}) ·  {s['wx']}")
            L.append(f"    - {s['chg']}")
            for it in s['items']: L.append('    - '+mi(it))
            for m in s['miss']: L.append(f"    - missing: {m}")
    L.append('')
L+=['## Missing items','',
'- Clean indoor dance shoes / indoor dance sneakers: currently only 5 pairs of shoes(2  pairs Mary Janes, 1  pairs boots, 2  pairs slippers), none of them good for into the studio, 11 festival  class  all  only  can  light  foot or  wear  socks have class. ',
'- heels dance shoes or jazz dance shoes: 11/7 Doja Cat Night  need   heels  feel, in the wardrobe does not have any heels shoes. ',
'- waterproof boots / rain gear: 11/4–11/8, 11/15  all rain, Rusk boots  and  Mary Janes none of them are waterproof; also no rain umbrella. ',
'- truly warm outerwear: 7  items outerwear  in only short fleece jacket, thin coated jacket and cardigan, no long wool or down outerwear, 5–8°C   night  evening  compared relatively thin. ',
'- you can run in, Sneakers comfortable enough to stand in all night: haunted house(11/6) and  BOYNEXTDOOR standing room(11/15) all need, currently can only use boots or platform Mary Janes will do in a pinch. ',
'- gloves: warm accessories  in  has  hat, a scarf and leg warmers, no gloves(11/15 queue  and  11/20   after   night  evening  will  cold). ','']
open('/workspace/wardrobe/outfits_nov.md','w',encoding='utf-8').write('\n'.join(L))
