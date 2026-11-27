import re,sys
sys.path.insert(0,'/workspace/wardrobe')
from idx import *
def parse_confirm(d):
    h=d['body']['content']; t=text(h)
    lines=[l.strip() for l in t.split('\n') if l.strip()]
    on=lines[lines.index('Order number')+1]
    od=lines[lines.index('Order date')+1]
    i=lines.index('Items ordered')+1
    j=next(k for k,l in enumerate(lines) if l.startswith('Point Earned') or l.startswith('Shipping information'))
    body=lines[i:j]
    items=[]
    k=0
    while k+4<len(body)+0 and k<len(body):
        grp=body[k:k+5]
        if len(grp)<5: print('LEFTOVER',grp); break
        items.append(dict(brand=grp[0],name=grp[1],opt=grp[2],qty=grp[3],price=grp[4])); k+=5
    imgs=re.findall(r'src="(https://image\.msscdn\.net/[^"]*goods_img[^"]+)"',h)
    return on,od,items,imgs
if __name__=='__main__':
    e=emails()
    for n,d in sorted(e.items()):
        if re.search(r'order has been confirmed',d['subject']):
            on,od,items,imgs=parse_confirm(d)
            print(n,on,od,len(items),len(imgs), sum(1 for x in items if not re.match(r'^\[.*\]$',x['opt'])) )
