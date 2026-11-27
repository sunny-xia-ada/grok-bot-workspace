import json,csv,datetime
INVJ='/workspace/wardrobe/inventory.json';INVC='/workspace/wardrobe/inventory.csv'
cal={x['id']:x for x in json.load(open('calendar_events.json'))['events']}
old={r['event_id']:r for r in json.load(open('outfit_recs_pre_calrecs.json'))}
MAP={'tina-thu5':'cal-20261105-power-jazz','ai4life':'cal-20261106-ai4life','tina-fri6':'cal-20261106-old-school-hiphop','tina-lexi':'cal-20261106-lexi','tina-sun-kpop':'cal-20261108-tambourine'}
inv=json.load(open(INVJ));I={x['id']:x for x in inv}
resale={r['id'] for r in csv.DictReader(open('/workspace/wardrobe/resale_candidates.csv',encoding='utf-8-sig'))}
now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-8))).replace(microsecond=0).isoformat()
out=[]
for oid,cid in MAP.items():
    r=dict(old[oid]); r['event_id']=cid; r['event_name']=cal[cid]['name']; r['generated_at']=now; out.append(r)
# concert
import urllib.request
u='https://api.open-meteo.com/v1/forecast?latitude=47.58&longitude=-122.334&hourly=temperature_2m,precipitation_probability&temperature_unit=fahrenheit&timezone=America/Los_Angeles&start_date=2026-11-15&end_date=2026-11-15'
h=json.load(urllib.request.urlopen(u))['hourly']
idx=[i for i,t in enumerate(h['time']) if 18<=int(t[11:13])<=21]
T=[h['temperature_2m'][i] for i in idx];P=[h['precipitation_probability'][i] for i in idx]
wx={'temp_f_min':round(min(T)),'temp_f_max':round(max(T)),'rain_chance_pct':max(P),'hours':'6–9 PM(includes queue/after the show)',
    'source':'Open-Meteo hourly forecast (Showbox SoDo 47.58,-122.334), 11 -day forecast,  can message degree relatively low, check again closer to the date see',
    'summary':'%d–%d°F, chance of rain %d%%'%(round(min(T)),round(max(T)),max(P))}
cid='cal-20261115-boynextdoor'
ids=['M-0065','M-0012','M-0197','L-0078']
out.append({'rec_id':'R-20261115-01','event_id':cid,'event_name':cal[cid]['name'],'date':'2026-11-15','weather':wx,
 'items':[{'id':i,'product_name':I[i]['product_name']} for i in ids],
 'reason':' indoor standing-room ticket K-pop concert: white long-sleeve + navy  tap  tap loose tapered pants, cool again comfortable enough to stand in all night; brown soft boots  stand  comfortable outfit, protect wet, white a polka-dot bow tote holds merch and a phone. white + navy, brown boots accent.  event  place  press radar: Showbox SoDo(1700 1st Ave S, Seattle); calendar not listed place, radar  write 7:30 opening, calendar  is  7:00,  press 7:00 until. ',
 'generated_at':now})
# validate
seen=set()
for r in out:
    assert r['event_id'] in cal
    for it in r['items']:
        i=it['id'];x=I[i]
        assert x['status']=='shipped',i; assert i not in resale,i; assert i not in seen,('dup',i); seen.add(i)
        assert it['product_name']==x['product_name']
        if r['event_id']!=cid: assert x['category'] in ('top','bottom','bodysuit','outerwear'),i
assert {r['event_id'] for r in out}==set(cal)
json.dump(out,open('outfit_recs.json','w'),ensure_ascii=False,indent=1)
inv=json.load(open(INVJ))
for r in inv:
    if r['id'] in ids: r['last_recommended']='2026-11-04'
json.dump(inv,open(INVJ,'w'),ensure_ascii=False,indent=1)
cols=list(csv.DictReader(open(INVC,encoding='utf-8')).fieldnames)
with open(INVC,'w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=cols);w.writeheader();[w.writerow({k:r.get(k,'') for k in cols}) for r in inv]
print(len(out),'recs',len(seen),'items no repeats')
for r in out: print(r['rec_id'],r['event_id'],r['weather']['summary'],[i['product_name'] for i in r['items']])
