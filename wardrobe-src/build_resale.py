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
    if x['qty']>1: r.append(('2','同款买了多件（qty=%d）'%x['qty']))
    if x['id'] in TW:
        twin=TW[x['id']][0]; r.append(('1','相似款重复（和 %s 同类、同色、款式接近%s）'%(twin,'，同款/同系列' if TW[x['id']][1]=='A' else '')))
    if size_out(x): r.append(('3','尺码异常（常穿 S / S-M，这件是 %s）'%x['size']))
    if x['dance_tag'].startswith('street') and x['order_date']<'2026-01-01' and x['category']!='accessory': r.append(('4','不适合上课、从未推荐过、2026 年前购买'))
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
    d['reason']='；'.join(txt for _,txt in r); d['twin_id']=t; d['condition']='未知，需一丹确认'
    d['_codes']=[c for c,_ in r]
    out.append(d)
with open('resale_candidates.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=cols,extrasaction='ignore'); w.writeheader(); [w.writerow(d) for d in out]
# counts
cnt=collections.Counter(c for d in out for c in d['_codes']); prim=collections.Counter(d['_codes'][0] if '2' not in d['_codes'] else '2' for d in out)
names={'1':'相似款重复','2':'同款多件','3':'尺码异常','4':'不适合上课+未推荐+2026 年前购买'}
md=['# 转售候选清单（一丹衣橱）','','生成于 2026-11-02。来源：`inventory.json`（仅已发货、非美妆；已排除本期穿搭页用到的 52 件）。共 **%d** 件。'%len(out),'',
'状态（condition）一律为「未知，需一丹确认」——没有穿着/成色数据。尺码口径：上衣常穿 S/M，下装常穿 S（S–M 视为正常），XS、M/L、L 及罩杯号（75C）算异常。','',
'## 按原因统计（一件可有多个原因）','']
for k in '1234': md.append('- %s：%d 件'%(names[k],cnt[k]))
md+=['','## 清单（按原因强弱排序）','','| # | id | 商品 | 品类 / 颜色 / 尺码 | 店 / 日期 / 价格 | 原因 | 双胞胎 |','|---|---|---|---|---|---|---|']
for n,d in enumerate(out,1):
    pr=('%s %s'%(d['price'],d['currency'])) if d['price'] not in ('',None) else '价格未知'
    md.append('| %d | %s | [%s](%s) | %s / %s / %s | %s / %s / %s | %s | %s |'%(n,d['id'],d['product_name'].replace('|','/'),d['product_url'] or d['image_url'],d['category'],d['color'] or '—',d['size'] or '—',d['store'],d['order_date'],pr,d['reason'],d['twin_id'] or '—'))
md+=['','未入选的「仅原因 4」备选（不适合上课 + 2026 年前购买，为控制清单长度未列入）：%s。'%'、'.join(i[0]['id'] for i in only4 if i not in keep) or '无','']
open('resale_candidates.md','w',encoding='utf-8').write('\n'.join(md))
print(len(out),dict(cnt),dict(prim))
for d in out[:10]: print(d['id'],d['product_name'][:40],'|',d['reason'],'|',d['twin_id'])
