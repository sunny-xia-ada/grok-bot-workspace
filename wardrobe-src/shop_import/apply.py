import json,csv,fcntl,os,tempfile,collections
W='/workspace/wardrobe/'
NR=json.load(open('new_rows.json')); rows=NR['rows']
FIX={'Collared Halter-Neck Crop Tank Bolero Top IM528':dict(category='top',dance_tag='both',season='summer (layer in fall/winter)',notes='Fitted/crop/halter - works for heels and jazz'),
'Basic Flat Cap CA430':dict(category='accessory',season='all-season',notes=''),
'Shining Heart Sunglasses CA509':dict(category='accessory',season='all-season',dance_tag='street/not for class',notes=''),
'Double Hearts Cupid Sunglass CA509':dict(category='accessory',season='all-season',dance_tag='street/not for class',notes=''),
'Pintuck Belt Wide-Leg Sweatpants IM528':dict(category='bottom',dance_tag='jazz',season='fall/winter/spring',notes='Easy to move'),
'Bear Ribbon Scrunchie CF503':dict(category='accessory',season='all-season',dance_tag='street/not for class',notes=''),
'Sheer Frill Mini Skirt Wrap CU425':dict(category='bottom',dance_tag='heels',notes='Short/leg-showing bottom'),
'Floral Sheer Layered Maxi Dress CM426':dict(dance_tag='street/not for class',notes='sheer layered maxi dress'),
}
for r in rows:
    f=FIX.get(r['product_name'])
    if f:
        src=[x for x in r['notes'].split('; ') if x.startswith('Shop app')]
        for k,v in f.items(): r[k]=v
        if 'notes' in f: r['notes']='; '.join([x for x in [f['notes']]+src if x])
lock=open(W+'inventory.json.lock','a'); fcntl.flock(lock,fcntl.LOCK_EX)
inv=json.load(open(W+'inventory.json'))
have={x['id'] for x in inv}
assert not (have & {r['id'] for r in rows}), 'id clash'
keys=list(inv[0].keys())
for r in rows:
    for k in keys: r.setdefault(k,'')
    assert set(r)<=set(keys)|set(), set(r)-set(keys)
inv2=inv+[{k:r[k] for k in keys} for r in rows]
def atomic(path,write):
    fd,tmp=tempfile.mkstemp(dir=W); os.close(fd)
    with open(tmp,'w',encoding=('utf-8-sig' if path.endswith('.csv') else 'utf-8'),newline='') as f: write(f)
    os.replace(tmp,path); os.chmod(path,0o644)
atomic(W+'inventory.json',lambda f: json.dump(inv2,f,ensure_ascii=False,indent=1))
hdr=next(csv.reader(open(W+'inventory.csv',encoding='utf-8-sig')))
assert hdr==keys,(hdr,keys)
def wcsv(f):
    w=csv.DictWriter(f,fieldnames=hdr); w.writeheader(); [w.writerow(x) for x in inv2]
atomic(W+'inventory.csv',wcsv)
fcntl.flock(lock,fcntl.LOCK_UN)
print(len(inv),'->',len(inv2))
