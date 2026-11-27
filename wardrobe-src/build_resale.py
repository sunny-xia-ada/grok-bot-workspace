# -*- coding: utf-8 -*-
import json,csv,collections
INV={x['id']:x for x in json.load(open('inventory.json'))}
elig=[x for x in INV.values() if x['status']=='shipped' and x['category']!='beauty']
used={x['id'] for x in elig if x['last_recommended']=='2026-11-02'}
# near-duplicate twins: candidate -> (twin owned item, tier A=same product/code, B=very similar colour+style)
TW={'L-0052':('L-0023','A'),'M-0196':('M-0198','A'),'L-0060':('L-0053','A'),'M-0164':('M-0163','A'),'L-0086':('L-0080','A'),'M-0206':('M-0202','A'),
'M-0191':('M-0183','B'),'M-0194':('M-0183','B'),'M-0229':('M-0176','B'),'M-0149':('M-0207','B'),'M-0160':('M-0150','B'),'M-0214':('M-0184','B'),'M-0175':('M-0193','B'),
'M-0204':('M-0205','B'),'M-0217':('L-0123','B'),'L-0084':('M-0003','B'),'L-0094':('M-0083','B'),'M-0077':('M-0001','B'),'M-0166':('M-0085','B'),'L-0062':('M-0010','B'),
'M-0208':('M-0199','B'),'M-0235':('M-0233','B'),'M-0004':('M-0181','B'),'L-0081':('L-0004','B'),'L-0022':('M-0062','B'),'M-0167':('L-0063','B'),'L-0119':('M-0070','B'),'L-0040':('M-0064','B'),'M-0215':('M-0212','B')}
CLOTH={'top','bottom','dress','bodysuit','set','outerwear'}
def size_out(x):
    s=x['size'].strip().upper()
    if x['category'] in ('top','bottom','dress','bodysuit','set','outerwear'):
        return s in ('XS','M/L','L','XL','L/XL')
    if x['category']=='swimwear': return s.endswith('C')   # cup-size bra 75C vs usual S
    return False
rows=[]
for x in elig:
    if x['id'] in used: continue
    r=[];twin=''
    if x['qty']>1: r.append(('2',' same  style  buy   many  items (qty=%d)'%x['qty']))
    if x['id'] in TW:
        twin=TW[x['id']][0]; r.append(('1',' similar style duplicate ( and  %s  same  category,  same  ,  style  style connect near%s)'%(twin,',  same  style/ same  system  list' if TW[x['id']][1]=='A' else '')))
    if size_out(x): r.append(('3',' size exception (often worn S / S-M, this item  is  %s)'%x['size']))
    if x['dance_tag'].startswith('street') and x['order_date']<'2026-01-01' and x['category']!='accessory': r.append(('4',' not good for have class,  from  not Recommended  , 2026 purchased in'))
    if r: rows.append((x,r,twin))
def strength(item):
    x,r,t=item; codes=[c for c,_ in r]
    tier=TW.get(x['id'],('', 'B'))[1]
    s=0
    if '2' in codes: s+=100
    if '1' in codes: s+=60 if tier=='A' else 40
    if '3' in codes: s+=30
    if '4' in codes: s+=10
    s+=10*(len(codes)-1)
    return (-s,x['order_date'],x['id'])
rows.sort(key=strength)
_twins={t for t,_ in TW.values()}
only4=[i for i in rows if [c for c,_ in i[1]]==['4'] and i[0]['id'] not in _twins]
keep=[i for i in rows if [c for c,_ in i[1]]!=['4']]
cap=40
keep+= [i for i in only4 if i[0]['category'] in ('bag','swimwear','dress','bottom','top','set')][:max(0,cap-len(keep))]
keep.sort(key=strength)
open('/tmp/resale_keep.json','w').write(json.dumps([x['id'] for x,_,_ in keep]))

cols=['id','product_name','brand','category','color','size','store','order_date','price','currency','reason','twin_id','image_url','product_url','condition']
out=[]
for x,r,t in keep:
    d={k:x.get(k,'') for k in cols}
    d['reason']='; '.join(txt for _,txt in r); d['twin_id']=t; d['condition']=' unknown,  need Yidan  confirm  confirm'
    d['_codes']=[c for c,_ in r]
    out.append(d)
with open('resale_candidates.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=cols,extrasaction='ignore'); w.writeheader(); [w.writerow(d) for d in out]
# counts
cnt=collections.Counter(c for d in out for c in d['_codes']); prim=collections.Counter(d['_codes'][0] if '2' not in d['_codes'] else '2' for d in out)
names={'1':' similar style duplicate','2':' same  style  many  items','3':' size exception','4':' not good for have class+ not Recommended+2026 purchased in'}
md=['# resale candidates list(Yidan wardrobe)','',' generate at 2026-11-02. source: `inventory.json`(only shipped,  not beauty makeup;  already exclude This edition outfit page  use  to   52  items).  total **%d**  items. '%len(out),'',
' status(condition) one rhythm for"unknown,  need Yidan  confirm  confirm"——no  wear  /condition data. size caliber: top often worn S/M, bottoms often worn S(S–M visual for  proper usually), XS, M/L, L  and cups number (75C) calculate exception. ','',
'##  press original because  system  plan (one item can have more than one reason)','']
for k in '1234': md.append('- %s: %d  items'%(names[k],cnt[k]))
md+=['','## list( press original because priority ranking order)','','| # | id | item | category / color / size | shop / date / price | original because |  pairs twin |','|---|---|---|---|---|---|---|']
for n,d in enumerate(out,1):
    pr=('%s %s'%(d['price'],d['currency'])) if d['price'] not in ('',None) else ' price unknown'
    md.append('| %d | %s | [%s](%s) | %s / %s / %s | %s / %s / %s | %s | %s |'%(n,d['id'],d['product_name'].replace('|','/'),d['product_url'] or d['image_url'],d['category'],d['color'] or '—',d['size'] or '—',d['store'],d['order_date'],pr,d['reason'],d['twin_id'] or '—'))
md+=['',' not  enter  choose  " only the original because 4"alternate( not good for have class + 2026 purchased in, left out to keep the list a manageable length): %s. '%', '.join(i[0]['id'] for i in only4 if i not in keep) or ' no','']
open('resale_candidates.md','w',encoding='utf-8').write('\n'.join(md))
print(len(out),dict(cnt),dict(prim))
for d in out[:10]: print(d['id'],d['product_name'][:40],'|',d['reason'],'|',d['twin_id'])
