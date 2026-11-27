import sys,re,json
sys.path.insert(0,'/workspace/wardrobe')
from idx import *
from mparse import parse_confirm
e=emails()
raw=[]
def lines_of(d):
    return [l.strip() for l in text(d['body']['content']).split('\n') if l.strip()]
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
# ---- Musinsa
mconf={}
for n,d in sorted(e.items()):
    if 'order has been confirmed' in d['subject']:
        on,od,items,imgs=parse_confirm(d)
        mconf[on]=dict(date=od[:10],items=items,imgs=imgs,n=n)
ships={}  # order -> list of (brand,name,opt,qty,email date)
for n,d in sorted(e.items()):
    if 'started to ship' in d['subject']:
        L=lines_of(d); on=L[L.index('Order number')+1]
        sd=L[L.index('Shipping date')+1]
        i=0
        while i<len(L):
            if L[i]=='Delivered items':
                ships.setdefault(on,[]).append(dict(brand=L[i+1],name=L[i+2],opt=L[i+3],qty=L[i+4],email=d['receivedDateTime'][:10],sdate=sd)); i+=5
            else: i+=1
# refunds / cancel
refunds={}  # order -> list of dict(name,opt,price,kind,email)
for n,d in sorted(e.items()):
    s=d['subject']
    L=lines_of(d)
    if 'Order number' not in L: continue
    on=L[L.index('Order number')+1]
    kind=None
    if 'refund request has been confirmed' in s: kind='refund_confirmed'
    elif 'out of stock' in s: kind='out_of_stock'
    elif 'brand has requested a refund' in s: kind='brand_refund_stockout'
    else: continue
    start=max(i for i,l in enumerate(L) if l in ('Item ordered','Ordered product','Order contents'))+1
    i=start
    while i+3<len(L) and not L[i].startswith('Refund information') and not L[i].startswith('This email') and not L[i].startswith('This is an') and not L[i].startswith('Please do not'):
        refunds.setdefault(on,[]).append(dict(brand=L[i],name=L[i+1],opt=L[i+2],qty=L[i+3],price=(L[i+4] if i+4<len(L) and L[i+4].startswith('$') else ''),kind=kind,email=d['receivedDateTime'][:10])); 
        i+=5 if (i+4<len(L) and L[i+4].startswith('$')) else 4
json.dump(dict(mconf=mconf,ships=ships,refunds=refunds),open('musinsa_raw.json','w'),ensure_ascii=False,indent=1)
for on in refunds: print(on,[(r['name'],r['kind'],r['price']) for r in refunds[on]])
# flag unshipped
for on,o in mconf.items():
    sh={norm(s['name']) for s in ships.get(on,[])}
    rf={norm(r['name']) for r in refunds.get(on,[])}
    miss=[x['name'] for x in o['items'] if norm(x['name']) not in sh and norm(x['name']) not in rf]
    print(on,len(o['items']),'ship',len(ships.get(on,[])),'refund',len(rf),'missing',len(miss),miss[:40])
for on in ships:
    if on not in mconf: print('NOCONF',on,len(ships[on]))
