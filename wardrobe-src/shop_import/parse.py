import re,json
L=open('/workspace/wardrobe/shop_orders_raw.md',encoding='utf-8').read().split('\n')
MON={m:i+1 for i,m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())}
NB='https://n.nordstrommedia.com/it/'; SB='https://cdn.shopify.com/b/shop-server-order-images-production'
out=[];cur=None
for ln in L:
    m=re.match(r'^#{2,3} (.+?) #(\S+) – ordered (\w{3}) (\d+), (\d{4})(.*)$',ln)
    if m:
        cur=dict(store=m.group(1).strip(),order=m.group(2),date='%s-%02d-%02d'%(m.group(5),MON[m.group(3)],int(m.group(4))),hdr=m.group(6));continue
    if ln.startswith('## ') : cur=None; continue
    if not cur: continue
    s=ln.strip()
    m2=re.match(r'^(?:- |\d+\. )(.+)$',s)
    if not m2 or s.startswith('- (') : continue
    body=m2.group(1)
    parts=[p.strip() for p in body.split(' – ')]
    it=dict(cur); it.pop('hdr'); it['raw']=body
    it['name']=parts[0]; it['price']=None; it['variant']=''; it['img']=''
    for p in parts[1:]:
        if re.match(r'^\$[\d.,]+',p): it['price']=float(re.sub(r'[^\d.]','',p.split()[0]))
        elif p.startswith('img '): it['img']=p[4:].split()[0]
        elif p in('NI',) : pass
        else:
            if re.search(r'\.(jpe?g|webp|png)$',p) and cur['store']=='Shein': it['img']='https://img.ltwebstatic.com/v4/j/'+p
            else: it['variant']=(it['variant']+' / '+p).strip(' /')
    im=it['img']
    if im=='NI': im=''
    if im.startswith('...'): im=SB+im[3:]
    elif im and not im.startswith('http'): im=NB+im
    it['img']=im
    out.append(it)
json.dump(out,open('/workspace/wardrobe/shop_import/parsed.json','w'),ensure_ascii=False,indent=1)
import collections
print(len(out),collections.Counter(x['store'] for x in out))
for x in out: print(x['store'][:6],x['order'],x['date'],'|',x['name'],'|',x['price'],'|',x['variant'],'|',x['img'][-30:])
