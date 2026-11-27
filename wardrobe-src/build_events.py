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
        return f'约 {temp} · {r}'
    return '典型 11 月中旬：约 5–11°C，常有小雨（超出预报范围，非预报值）'
SW={'DevFest Seattle':(9,16),'Diwali 节':(12,17),'K-Pop int/adv':(12.5,14),'Intermediate Choreography（常规课）':(17,18.5),"Doja Cat Night 'Just Us'":(19.5,21),'Georgetown Morgue 鬼屋':(19,22)}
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
DAYS=[('11/3','周二','多云，干燥'),('11/4','周三','午后起小雨'),('11/5','周四','白天多云，晚上小雨'),('11/6','周五','小雨'),('11/7','周六','阴，夜间小雨'),
 ('11/8','周日','小雨，最湿的一天'),('11/9','周一','多云，可能小雨'),('11/10','周二','多云，干燥'),('11/11','周三','多云，干燥'),('11/12','周四','多云，干燥'),('11/15','周日','下雨'),('11/17','周二','多云')]
summ=[]
for d,w,t in DAYS:
    mm,dd=d.split('/'); ds=f'2026-{int(mm):02d}-{int(dd):02d}'
    i=D['time'].index(ds)
    summ.append(dict(d=d,w=w,lo=round(D['temperature_2m_min'][i]),hi=round(D['temperature_2m_max'][i]),t=t,mm=D['precipitation_sum'][i]))
json.dump(summ,open('/workspace/wardrobe/_wxsum.json','w'),ensure_ascii=False)
print(summ)

# ---- markdown
def mi(it): return f"{it['sl']}：{it['n']}（{it['c'] or '—'}）"+('*' if it['w'] else '')
L=['# 一丹 11 月活动穿搭（Seattle）','',
'生成于 2026-11-02 20:30 PT。只用衣橱里已有的单品（已排除退货/取消/美妆），名称与颜色均取自 inventory.json；标 * 的单品订单状态是“已下单，未见发货邮件”，请确认已到货。','',
'## 天气摘要','数据：Open-Meteo（西雅图）温度 + 降雨量，NWS (api.weather.gov) 降雨概率；Bellevue 与西雅图相差约 1°C 以内。11/18 之后超出预报，用典型 11 月中旬天气（约 5–11°C，常有小雨）。']
for s in summ: L.append(f"- {s['d']} {s['w']}：{s['lo']}–{s['hi']}°C，{s['t']}"+(f"（降水约 {s['mm']} mm）" if s['mm']>=0.5 else ''))
L+=['- 11/18、11/20–22、11/28：预报之外，按典型 11 月中旬天气（约 5–11°C，常有小雨）。','']
L.append('## 逐场穿搭'); L.append('')
cur=None
for o in out:
    if o['date']!=cur:
        cur=o['date']; L+=[f"### {o['date']} {o['dow']}",'']
    L.append(f"**{o['name']}** · {o['time']} · {o['place']}")
    L.append(f"- 天气：{o['wx']}")
    if o['note']: L.append(f"- 注意：{o['note']}")
    for it in o['items']: L.append('- '+mi(it))
    for m in o['miss']: L.append(f"- 缺：{m}")
    L.append(f"- 理由：{o['reason']}")
    if o.get('swaps'):
        L.append('- 换装：')
        for s in o['swaps']:
            L.append(f"  - {s['time']} {s['name']}（{s['place']}）· {s['wx']}")
            L.append(f"    - {s['chg']}")
            for it in s['items']: L.append('    - '+mi(it))
            for m in s['miss']: L.append(f"    - 缺：{m}")
    L.append('')
L+=['## 缺的单品','',
'- 干净的室内舞蹈鞋 / 室内舞蹈运动鞋：目前只有 5 双鞋（2 双玛丽珍、1 双靴子、2 双拖鞋），都不适合进教室，11 节课都只能光脚或穿袜上课。',
'- 高跟舞鞋或爵士舞鞋：11/7 Doja Cat Night 要的 heels 感，衣橱里没有任何高跟鞋。',
'- 防水靴 / 雨具：11/4–11/8、11/15 都有雨，Rusk 靴子和玛丽珍都不防水；也没有雨伞。',
'- 真正保暖的外套：7 件外套里只有短款毛绒夹克、薄涂层夹克和开衫，没有长款羊毛或羽绒外套，5–8°C 的夜晚比较薄。',
'- 可奔跑、可站一整晚的运动鞋：鬼屋（11/6）和 BOYNEXTDOOR 站席（11/15）都需要，目前只能用靴子或厚底玛丽珍凑合。',
'- 手套：保暖配饰里有帽子、围巾和腿套，没有手套（11/15 排队和 11/20 以后的夜晚会冷）。','']
open('/workspace/wardrobe/outfits_nov.md','w',encoding='utf-8').write('\n'.join(L))
