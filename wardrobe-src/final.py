import json,sys,csv,re,collections
sys.path.insert(0,'/workspace/wardrobe')
import classify as c
rows=json.load(open('rows_raw.json'))
rows.sort(key=lambda r:(r['order_date'],r['store'],r['order_number']))
cnt=collections.Counter()
for r in rows:
    cat=c.category(r['product_name']); t,nt=c.tag(r['product_name'],cat)
    r['category']=cat; r['dance_tag']=t; r['season']=c.season(r['product_name'],cat)
    nl=r['product_name'].lower()
    ov={'satin hell girl top':('street/not for class','Oversized graphic tee (checked product image)'),'double frill top':('both','Fitted ruffle halter-style tank (checked product image)'),'graphic side-hole top':('both','Fitted cropped tee with side cut-outs (checked product image)'),'layered denim 003':('heels','Folded-waist denim micro shorts (checked product image)')}
    for kk,(tg,nn) in ov.items():
        if kk in nl: r['dance_tag']=tg; r['notes']='; '.join(x for x in [r['notes'],nn] if x)
    if nl=='evergreen tartan':
        r['category']='legwear'; r['color']='Pink/brown plaid'; r['dance_tag']='heels'; r['season']='fall/winter'; r['notes']='; '.join(x for x in [r['notes'],'Name unclear; product image shows plaid tights (checked) - patterned sheer tights'] if x)
    k=r['store'][0]; cnt[k]+=1; r['id']='%s-%04d'%(k,cnt[k])
    notes=[x for x in [r['notes'],nt] if x]
    r['notes']='; '.join(notes)
    if r['status'].startswith('returned') or r['status'].startswith('cancelled'): r['dance_tag_orig']=t
    if r['price']=='' : r['price']=''
cols=['id','store','order_date','order_number','product_name','brand','category','color','size','qty','price','currency','status','season','dance_tag','image_url','product_url','notes']
import os
os.makedirs('/workspace/wardrobe',exist_ok=True)
with open('/workspace/wardrobe/inventory.csv','w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=cols,extrasaction='ignore'); w.writeheader(); w.writerows(rows)
json.dump([{k:r[k] for k in cols} for r in rows],open('/workspace/wardrobe/inventory.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
# stats
own=lambda r: not (r['status'].startswith('returned') or r['status'].startswith('cancelled'))
for store in ('Musinsa','Lewkin'):
    R=[r for r in rows if r['store']==store]
    od=sorted({r['order_number'] for r in R}); dates=sorted(r['order_date'] for r in R)
    print(store,'orders',len(od),'lines',len(R),'units',sum(r['qty'] for r in R),'range',dates[0],dates[-1],'owned lines',sum(own(r) for r in R),'returned/cancelled',sum(not own(r) for r in R))
    print('  orders:',collections.Counter(r['order_number'] for r in R))
cc=collections.Counter((r['category']) for r in rows if own(r)); print(cc)
print(collections.Counter(r['dance_tag'] for r in rows if own(r) and r['category']!='beauty'))
# duplicates
d=collections.defaultdict(list)
for r in rows: d[re.sub(r'[^a-z0-9]','',r['product_name'].lower())+'|'+r['color'].lower()].append((r['id'],r['order_number']))
print({k:v for k,v in d.items() if len(v)>1})
