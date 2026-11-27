#!/usr/bin/env python3
"""Read-only extraction for the "Yidan’s Data Vault" Page. Prints compact JSON to stdout
(or writes to argv[1]). Never modifies sources."""
import csv, json, re, os, sys, datetime as dt
import openpyxl
X='/workspace/data/fashion-system.xlsx'; INV=os.environ.get('DW_INVENTORY','/workspace/wardrobe/inventory.csv')  # env override for tests only
EV='/workspace/data/flow/events_for_outfits.json'; REC='/workspace/data/flow/outfit_recs.json'
WL='/workspace/data/flow/wear_log.csv'
CAL='/workspace/data/flow/calendar_events.json'
def isf(v): return isinstance(v,str) and v.startswith('=')
def cell(v):
    if v is None or isf(v): return ''
    if isinstance(v,(dt.datetime,dt.date)): return v.strftime('%Y-%m-%d')
    return str(v)
def wk(s):
    try: d=dt.date.fromisoformat(s[:10]); y,w,_=d.isocalendar(); return f'{y}-W{w:02d}'
    except Exception: return ''
def num(s):
    try: return float(s)
    except Exception: return None
wb=openpyxl.load_workbook(X,read_only=True)
def sheet(n):
    rows=list(wb[n].iter_rows(values_only=True)); hdr=[str(h).split('(')[0] for h in rows[0]]
    out=[[cell(v) for v in r] for r in rows[1:] if any(v is not None and not isf(v) for v in r)]
    return hdr,out
T={}
h,r=sheet(' Resale inventory and sales')
for x in r:  # clean  collect benefit = sale price-fee use-shipping; week number from  become exchange date
    a,b,c=num(x[13]),num(x[14]),num(x[15]); x[16]=f'{a-b-c:.2f}' if None not in (a,b,c) else ''
    x[19]=wk(x[17])
T['resale']=(h,r)
h,r=sheet(' Outfit recommendations')
def role_of(o):
    rid=str(o.get('rec_id','')); alt=o.get('alt_of') or (rid.rsplit('-',1)[0] if re.search(r'-A\d+$',rid) else '')
    return f' alternate ({alt})' if o.get('role') in ('alternative','alternate',' alternate') or alt else ' main pick'
for x in r:
    x[9]=wk(x[1]); x+=['']*(14-len(x))
    if not x[12]: x[12]=role_of({'rec_id':x[0]})
if os.path.exists(REC):
    try:
        j=json.load(open(REC)); j=j.get('recs',j) if isinstance(j,dict) else j
        ids={x[0] for x in r}
        for o in j:
            if o.get('rec_id') in ids: continue
            r.append([cell(o.get(k)) if not isinstance(o.get(k),list) else ','.join(map(str,o[k])) for k in ['rec_id','date','occasion','weather','item_ids','source_bot','accepted','worn_ids','reject_reason']]+[wk(str(o.get('date',''))),cell(o.get('notes')),cell(o.get('event_id')),role_of(o),''])
    except Exception as e: print('recs json error',e,file=sys.stderr)
T['recs']=(h,r)
h,r=sheet(' Wear log')
for x in r: x[6]=wk(x[1])
seen={(x[0]) for x in r}|{(x[1],x[2]) for x in r}
for o in csv.DictReader(open(WL,encoding='utf-8-sig')):
    o={k.split('(')[0]:v for k,v in o.items()}
    if o.get(' record number') in seen or (o.get(' date'),o.get(' wardrobe item number')) in seen: continue
    r.append([o.get(' record number',''),o.get(' date',''),o.get(' wardrobe item number',''),o.get(' item name',''),o.get(' occasion/events',''),o.get(' source','') or 'wear_log.csv',wk(o.get(' date','')),o.get(' notes','')])
T['wear']=(h,r)
h,r=sheet(' Intervention log')
for x in r: x[6]=wk(x[1])
T['interv']=(h,r)
# weekly metrics computed per Metric definitions
wrows=[x for x in sheet(' Weekly KPIs')[1]]
inv=list(csv.DictReader(open(INV,encoding='utf-8-sig')))
weeks=[]; cum=None
for x in wrows:
    k=x[0]; rec=[y for y in T['recs'][1] if y[9]==k]
    score=sum(1 if y[6]=='yes' else .5 if y[6]==' part' else 0 for y in rec)
    wear=sum(1 for y in T['wear'][1] if y[6]==k)
    wc=num(x[6]); sold=[num(y[16]) for y in T['resale'][1] if y[19]==k and y[9]==' Sold' and num(y[16]) is not None]
    net=sum(sold) if sold else None
    if net is not None: cum=(cum or 0)+net
    iv=sum(1 for y in T['interv'][1] if y[6]==k)
    weeks.append(dict(week=k,start=x[1],rec_total=len(rec),accept_rate=(score/len([y for y in rec if y[6]]) if any(y[6] for y in rec) else None), accepted_recorded=sum(1 for y in rec if y[6]),
        adopted=sum(1 for y in rec if y[6]=='yes'),rejected=sum(1 for y in rec if y[6]=='no'),
        adopt_rate=(lambda a,b:a/(a+b) if a+b else None)(sum(1 for y in rec if y[6]=='yes'),sum(1 for y in rec if y[6]=='no')),wear=wear,
        wardrobe_count=wc,util=(wear/wc if wc else None),net_week=net,net_cum=cum,interv=iv,
        has=bool(rec or wear or sold or iv)))

# Calendar events (authoritative) + Outfit recs view
cal=json.load(open(CAL))['events'] if os.path.exists(CAL) else []
calname={e['id']:e['name'] for e in cal}
hm=lambda t:(t or '')[11:16]
T['calendar']=([' name',' date',' time',' place',' Indoor/outdoor'],[[e['name'],e['date'],(hm(e.get('start'))+'–'+hm(e.get('end'))) if e.get('start') else '',e.get('place') or '',e.get('indoor_outdoor') or ''] for e in cal])
invname={o['id']:o.get('product_name','') for o in inv}
rj={}
if os.path.exists(REC):
    j=json.load(open(REC)); j=j.get('recs',j) if isinstance(j,dict) else j
    rj={o['rec_id']:o for o in j}
rv=[]; done=set()
for x in T['recs'][1]:
    o=rj.get(x[0],{}); eid=(x[11] if len(x)>11 else '') or x[2] or o.get('event_id','')
    try: w=json.loads(x[3]).get('summary','') if x[3] else ''
    except Exception: w=x[3]
    w=w or (o.get('weather') or {}).get('summary','')
    items=' + '.join(i['product_name'] for i in o['items']) if o.get('items') else ' + '.join(invname.get(i.strip(),i.strip()) for i in x[4].split(',') if i.strip())
    rv.append([x[1],calname.get(eid,o.get('event_name',eid)),w,items,x[6],x[10] or o.get('reason',''),x[0],' alternate' if x[12].startswith(' alternate') else ' main pick',x[13]]); done.add(x[0])
for k,o in rj.items():
    if k in done: continue
    rv.append([o.get('date',''),calname.get(o.get('event_id'),o.get('event_name','')),(o.get('weather') or {}).get('summary',''),' + '.join(i['product_name'] for i in o.get('items',[])),'',o.get('reason',''),k,' alternate' if role_of(o).startswith(' alternate') else ' main pick',''])
T['recs_view']=([' date',' events',' weather',' Recommended item',' Adopted?',' notes/reason',' number',' character',' Shown'],rv)
# source_photo deliberately NOT exported (image path; never ship images). P- ids = photo-entered items.
icols=['product_name','category','subcategory','brand','color','size','season','price','status','last_worn','id']
T['wardrobe']=([' name',' category',' subcategory',' brand',' color',' size',' season  festival',' price',' status',' most  near  wear  ',' number'],[[o.get(c) or '' for c in icols] for o in inv])
ev=json.load(open(EV))['events']
T['events']=([' name',' date',' time',' place',' event  scene',' Category','  pack',' Indoor/outdoor',' Recommended',' status'],
  [[e['name'],e['date'],e.get('time_text') or '',e.get('place') or '',e.get('scene') or '',e.get('category') or '',e.get('dress_code') or '',e.get('indoor_outdoor') or '',e.get('verdict') or '',e.get('status') or ''] for e in ev])
out=dict(snapshot=dt.datetime.now(__import__('zoneinfo').ZoneInfo('America/Los_Angeles')).strftime('%Y-%m-%d %H:%M PST'),weeks=weeks,tables={k:{'h':v[0],'r':v[1]} for k,v in T.items()})
s=json.dumps(out,ensure_ascii=False,separators=(',',':'))
(open(sys.argv[1],'w').write(s) if len(sys.argv)>1 else print(s))
