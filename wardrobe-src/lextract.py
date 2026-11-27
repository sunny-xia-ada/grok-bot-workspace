import sys,re,json
sys.path.insert(0,'/workspace/wardrobe')
from idx import *
e=emails()
def L_(d): return [l.strip() for l in text(d['body']['content']).split('\n') if l.strip()]
def imgs(d):
    h=d['body']['content']
    u=re.findall(r'src="(https://cdn\.shopify\.com/s/files/[^"]+)"',h)
    return [x for x in u if 'themes_support' not in x and 'app_logo' not in x]
def parse_summary(d,stop=('Subtotal','If you have any questions')):
    L=L_(d)
    i=L.index('Order summary')+1 if 'Order summary' in L else L.index('Items in this shipment')+1
    items=[]; cur=None
    for l in L[i:]:
        if any(l.startswith(s) for s in stop): break
        m=re.match(r'^(.*) × (\d+)$',l)
        if m:
            cur=dict(name=m.group(1),qty=int(m.group(2)),var='',lines=[],refunded=False); items.append(cur); continue
        if cur is None: continue
        if l=='Refunded': cur['refunded']=True; continue
        cur['lines'].append(l)
    for it in items:
        ls=it['lines']; money=[x for x in ls if re.match(r'^\$[\d,.]+$',x)]
        rest=[x for x in ls if not re.match(r'^\$[\d,.]+$',x) and not re.match(r'^.+\(-\$[\d.]+\)$',x)]
        it['var']=rest[0] if rest else ''
        it['price']=money[-1] if money else ''
        it['orig']=money[0] if len(money)>1 else ''
        dm=[x for x in ls if re.match(r'^.+\(-\$[\d.]+\)$',x)]
        it['disc']=dm[0] if dm else ''
    return items
orders={}
for n,d in sorted(e.items()):
    s=d['subject']
    m=re.search(r'GL\d+',s)
    if not m: continue
    on=m.group(0)
    o=orders.setdefault(on,dict(conf=None,ships=[],refunds=[],date=None))
    if 'confirmed' in s:
        o['conf']=dict(items=parse_summary(d),imgs=imgs(d),date=d['receivedDateTime']); 
    elif 'shipment from order' in s:
        o['ships'].append(dict(items=parse_summary(d),date=d['receivedDateTime']))
    elif s=='Refund notification' or 'Refund' in s:
        o['refunds'].append(dict(items=parse_summary(d),date=d['receivedDateTime']))
# refund emails: subject has no GL -> match via body
for n,d in sorted(e.items()):
    if d['subject']=='Refund notification':
        L=L_(d); on=[x for x in L if re.match(r'^Order GL\d+',x)][0].split()[1]
        o=orders.setdefault(on,dict(conf=None,ships=[],refunds=[],date=None))
        amt=[x for x in L if x.startswith('US$')][0] if any(x.startswith('US$') for x in L) else ''
        o['refunds'].append(dict(items=parse_summary(d),date=d['receivedDateTime'],amt=amt))
for on,o in orders.items():
    print(on,'conf' if o['conf'] else '-', len(o['conf']['items']) if o['conf'] else '', len(o['conf']['imgs']) if o['conf'] else '','ships',[len(s['items']) for s in o['ships']],'refunds',[(len(r['items']),[i['name'] for i in r['items'] if i['refunded']]) for r in o['refunds']])
json.dump(orders,open('lewkin_raw.json','w'),ensure_ascii=False,indent=1)
