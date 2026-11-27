import json,re
inv=json.load(open('/workspace/wardrobe/inventory.json'))
P=json.load(open('parsed.json'))
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
def nm(s): # name without trailing style code
    return norm(re.sub(r'\s+[A-Z]{1,3}-?[A-Z0-9]*\d+[A-Z0-9]*$','',s.strip()))
byord={}
for x in inv: byord.setdefault(x['order_number'],[]).append(x)
res=[]
used=set()
for p in P:
    st='new'; match=None
    cands=byord.get(p['order'],[])
    for x in cands:
        if x['id'] in used: continue
        if norm(x['product_name'])==norm(p['name']) or nm(x['product_name'])==nm(p['name']):
            match=x;st='dup-order';break
    if not match:
        col=(p['variant'].split(' / ')[0] if p['variant'] else '').lower()
        for x in inv:
            if x['id'] in used: continue
            if nm(x['product_name'])==nm(p['name']) and (x['color'] or '').lower()==col:
                match=x; st='dup-namecolor'; break
    if match: used.add(match['id'])
    p['dedup']=st; p['match']=match['id'] if match else ''
    res.append(p)
json.dump(res,open('dedup.json','w'),ensure_ascii=False,indent=1)
import collections
print(collections.Counter((p['store'],p['dedup']) for p in res))
ords={x['order_number'] for x in inv}
for p in res:
    if p['dedup']=='new' and p['order'] in ords: print('NEW-IN-KNOWN-ORDER',p['order'],p['name'],p['variant'])
for p in res:
    if p['dedup']=='dup-namecolor': print('NC',p['order'],p['name'],'->',p['match'])
# inventory lewkin items in those orders not matched
for o in sorted({p['order'] for p in res if p['store']=='LEWKIN'}):
    for x in byord.get(o,[]):
        if x['id'] not in used and x['category']!='beauty': print('INV-UNMATCHED',o,x['id'],x['product_name'],x['status'],x['price'])
