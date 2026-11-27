import json,csv,datetime,shutil
INVJ='/workspace/wardrobe/inventory.json';INVC='/workspace/wardrobe/inventory.csv'
ev={x['id']:x for x in json.load(open('/workspace/data/flow/events_for_outfits.json'))['events']}
h=json.load(open('/tmp/wxf.json'))['hourly']
def wx(e):
    s=e['start'][:13];en=e['end'][:13]
    idx=[i for i,t in enumerate(h['time']) if s<=t[:13]<=en and t[:10]==e['date']]
    T=[h['temperature_2m'][i] for i in idx];P=[h['precipitation_probability'][i] for i in idx]
    return {'temp_f_min':round(min(T)),'temp_f_max':round(max(T)),'rain_chance_pct':max(P),'hours':e['time_text'],'source':'Open-Meteo hourly forecast (Bellevue 47.61,-122.20), fetched 2026-11-04',
            'summary':(('%d°F'%round(min(T))) if round(min(T))==round(max(T)) else '%d–%d°F'%(round(min(T)),round(max(T))))+'，降雨概率 %d%%'%max(P)}
R=[('tina-thu5',['M-0094','L-0045'],'Power Jazz 要利落：白色贴身镂空背心 + 深蓝复古宽腿牛仔裤，线条干净，深蓝 + 白两色。'),
('ai4life',['L-0056','L-0046'],'线上 meetup 只露上半身：深绿一字肩上镜又舒服，下面深棕宽松牛仔裤坐一上午也不勒；绿 + 棕大地色。'),
('tina-fri6',['L-0017','L-0128','M-0114'],'Hip-hop 要 oversize：黑色大号领衬衫 + 黑色星星宽松牛仔裤，黑色外套来回路上穿、热身后脱。7:30 下课同一间教室直接换 Lexi 那套：脱外套和衬衫换藏蓝短 T，牛仔裤换运动短裤，两分钟搞定。'),
('tina-lexi',['M-0063','M-0104'],'Lexi 编舞（Hip-hop 编舞）要好动：藏蓝球衣风短 T + 灰色宽松运动短裤，连上 3 小时不闷；藏蓝 + 浅灰。从 Hip-hop 那套过来只换上衣和裤子，衬衫/外套收进包里。'),
('tina-sun-kpop',['M-0211','L-0007'],'K-pop 宽松酷感：白色字母短 T + 浅蓝条纹宽松气球短裤，好动不拖沓；白 + 浅蓝。'),
('cd-tue10-canada',['M-0153','L-0065'],'Jazz Funk 规矩：贴身短上衣 + 宽松牛仔裤。粉色 88 网眼短上衣 + 深蓝天使翅膀宽腿牛仔裤，Canada Dry 的 groove 感刚好；深蓝 + 粉。')]
inv=json.load(open(INVJ)); I={x['id']:x for x in inv}
resale={r['id'] for r in csv.DictReader(open('/workspace/wardrobe/resale_candidates.csv',encoding='utf-8-sig'))}
now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-8))).replace(microsecond=0).isoformat()
out=[];seen=set();cnt=collections=__import__('collections').Counter()
for eid,ids,why in R:
    e=ev[eid]; assert e['status']=='confirmed'
    for i in ids:
        x=I[i]; assert x['status']=='shipped',i; assert i not in resale,i; assert i not in seen,('dup',i); seen.add(i)
        assert x['category'] in ('top','bottom','bodysuit','outerwear'),i
    n=sum(1 for r in out if r['date']==e['date'])+1
    out.append({'rec_id':'R-%s-%02d'%(e['date'].replace('-',''),n),'event_id':eid,'event_name':e['name'],'date':e['date'],'weather':wx(e),
        'items':[{'id':i,'product_name':I[i]['product_name']} for i in ids],'reason':why,'generated_at':now})
assert len(out)==6 and {r['event_id'] for r in out}=={k for k,v in ev.items() if v['status']=='confirmed'}
json.dump(out,open('/workspace/data/flow/outfit_recs.json','w'),ensure_ascii=False,indent=1)
# update last_recommended (reload fresh before write)
inv=json.load(open(INVJ))
for r in inv:
    if r['id'] in seen: r['last_recommended']='2026-11-04'
json.dump(inv,open(INVJ,'w'),ensure_ascii=False,indent=1)
cols=list(csv.DictReader(open(INVC,encoding='utf-8')).fieldnames)
with open(INVC,'w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=cols);w.writeheader();[w.writerow({k:r.get(k,'') for k in cols}) for r in inv]
print('6 recs,',len(seen),'items, no repeats')
