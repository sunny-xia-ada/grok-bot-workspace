import json,csv,datetime,shutil
INVJ='/workspace/wardrobe/inventory.json';INVC='/workspace/wardrobe/inventory.csv'
ev={x['id']:x for x in json.load(open('/workspace/data/flow/events_for_outfits.json'))['events']}
h=json.load(open('/tmp/wxf.json'))['hourly']
def wx(e):
    s=e['start'][:13];en=e['end'][:13]
    idx=[i for i,t in enumerate(h['time']) if s<=t[:13]<=en and t[:10]==e['date']]
    T=[h['temperature_2m'][i] for i in idx];P=[h['precipitation_probability'][i] for i in idx]
    return {'temp_f_min':round(min(T)),'temp_f_max':round(max(T)),'rain_chance_pct':max(P),'hours':e['time_text'],'source':'Open-Meteo hourly forecast (Bellevue 47.61,-122.20), fetched 2026-11-04',
            'summary':(('%d°F'%round(min(T))) if round(min(T))==round(max(T)) else '%d–%d°F'%(round(min(T)),round(max(T))))+', chance of rain %d%%'%max(P)}
R=[('tina-thu5',['M-0094','L-0045'],'Power Jazz  need sharp: white fitted cutout tank + navy vintage wide-leg jeans, line  items  dry  clean, navy + white  two  . '),
('ai4life',['L-0056','L-0046'],' online meetup upper body only: dark green off-shoulder  on mirror again comfortable outfit, below  side dark brown loose jeans  sit  one morning  also  not ; green + brown  large  place  . '),
('tina-fri6',['L-0017','L-0128','M-0114'],'Hip-hop  need oversize: black oversized-collar shirt + black star loose jeans, black jacket round trip road  on  wear, hot  body  after  take off. 7:30 below change directly in the same classroom after class Lexi that look:  take off outerwear  and  shirt switch to navy shorts T, jeans switch to athletic shorts,  two minutes all set. '),
('tina-lexi',['M-0063','M-0104'],'Lexi choreography(Hip-hop choreography)needs to be easy to move in: navy jersey-style shorts T + gray loose athletic shorts, even on 3  hours  not stuffy; navy + light gray.  from Hip-hop that look   come  only  swap top  and  pants, shirt/outerwear file into bag  in. '),
('tina-sun-kpop',['M-0211','L-0007'],'K-pop loose cool edge: white  letters mother short T + light blue stripes loose balloons shorts, easy to move in, not bulky; white + light blue. '),
('cd-tue10-canada',['M-0153','L-0065'],'Jazz Funk polished: fitted short top + loose jeans. pink 88 mesh short top + navy  days use wings wide-leg jeans, Canada Dry   groove  feel  just  good; navy + pink. ')]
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
