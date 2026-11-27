import sys,re,json,csv,datetime
sys.path.insert(0,'/workspace/wardrobe')
from rd import text
M=json.load(open('musinsa_raw.json')); LW=json.load(open('lewkin_raw.json'))
import idx
E_=idx.emails()
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
COLORS=['off white','dusty sky','sky bloom','warm gray','warm grey','deep beige','baby pink','plum pink','dark grey','dark gray','light gray','light grey','light blue','dark blue','light pink','light green','dark green','dark brown','light beige','brown green','pink salt','hot pink','navy','black','white','ivory','cream','beige','grey','gray','charcoal','khaki','brown','pink','blue','red','green','purple','yellow','orange','silver','gold','sky','peach','mint','sand','melange','lavender','mocha','olive','burgundy','wine','teddy','oatmeal','denim','camel','tomato red','strawberry','ecru','multi','check','leopard','lime','coral','turquoise','violet','chocolate','natural','raw','smoke','lvory','ivoy']
SIZE_RE=re.compile(r'^(xxs|xs|s|m|l|xl|xxl|f|os|one|one size|free|none|\d{2,3}[a-f]?|\d|2 size|size\s*[-=]\s*\w+|s/m|m/l|\d+\.\d+)$',re.I)
def split_opt(opt):
    o=opt.strip().strip('[]').strip()
    parts=[p.strip() for p in re.split(r'[,^]|\s/\s',o) if p.strip()]
    if len(parts)==1 and ' ' in parts[0]:
        # e.g. "Black S" , "Pink F"
        t=parts[0].split(' ')
        if SIZE_RE.match(t[-1]) and not SIZE_RE.match(parts[0]): parts=[' '.join(t[:-1]),t[-1]]
    col=[];size=[]
    for p in parts:
        if SIZE_RE.match(p) or re.match(r'^(top|pants)\s',p,re.I) : size.append(p)
        else: col.append(p)
    return ', '.join(col), ', '.join(size)
def color_from_name(name):
    n=name.lower()
    best=None
    for c in sorted(COLORS,key=len,reverse=True):
        for m in re.finditer(r'(?<![a-z])'+re.escape(c)+r'(?![a-z])',n):
            if best is None or m.start()>best[0]: best=(m.start(),c)
    return best[1].title() if best else ''
def money(s):
    s=s.replace('US','').replace('$','').replace(',','').strip()
    return float(s) if s else None
BRANDFIX={'nastyfancyclub':'FANCY CLUB','amesworldwide':'AMES-WORLDWIDE','clutstudio':'CLUT STUDIO','vikinivender':'VIKINI VENDER','physicalgarments':'PHYSICAL GARMENTS','rosefrantz':'ROSÉ FRANTZ','opus0012':'OPUS 0012','asyouare':'AS YOU ARE','luvistrue':'LUVISTRUE','gilaarchive':'GILAARCHIVE','blackpurple':'BLACK PURPLE','etreausommet':'ETREAUSOMMET','codescombineinnerwear':'CODESCOMBINE INNERWEAR','catsavetheworld':'CATSAVETHEWORLD','romantictiger':'ROMANTIC TIGER','cherryquiri':'CHERRYQUIRI','moifaire':'MOIFAIRE','rolarola':'ROLAROLA','2twodul':'2TWODUL','hairplus':'HAIRPLUS','bnfrom':'BNFROM','kimyo':'KIMYO','illio':'ILLIO','euct':'EUCT','hyokee':'HYOKEE','kaiya':'KAIYA','repivv':'REPIVV','carmid':'CARMID','skullpig':'SKULLPIG','roughneck':'ROUGHNECK','allincomplete':'ALLINCOMPLETE','youhee':'YOUHEE','leterie':'LETERIE','glowny':'GLOWNY','vinaj':'VINAJ','agnel':'AGNEL','rockcake':'ROCKCAKE','sinoon':'SINOON','sculptor':'SCULPTOR','clutstudio':'CLUT STUDIO'}
rows=[]
def add(**k):
    base=dict(id='',store='',order_date='',order_number='',product_name='',brand='',category='',color='',size='',qty=1,price='',currency='USD',status='',season='',dance_tag='',image_url='',product_url='',notes='')
    base.update(k); rows.append(base)
def gid(url):
    m=re.search(r'/goods_img/\d+/(\d+)/',url); return m.group(1) if m else ''
refund_by_order=M['refunds']
for on,o in sorted(M['mconf'].items(),key=lambda kv:kv[1]['date']):
    ships=M['ships'].get(on,[])
    shipn={norm(s['name']) for s in ships}
    rf={}
    for r in refund_by_order.get(on,[]):
        rf.setdefault(norm(r['name']),[]).append(r)
    for i,it in enumerate(o['items']):
        img=o['imgs'][i] if i<len(o['imgs']) else ''
        col,size=split_opt(it['opt'])
        if not col: col=color_from_name(it['name'])
        k=norm(it['name']); notes=[]
        status='shipped' if ships else 'ordered (no shipping email found)'
        if k in shipn: status='shipped'
        if k in rf:
            kinds={r['kind'] for r in rf[k]}
            if 'out_of_stock' in kinds or 'brand_refund_stockout' in kinds:
                status='cancelled (out of stock, refunded)'
                notes.append('Musinsa out-of-stock notice; refunded')
            else:
                status='returned (refunded)'
                notes.append('Musinsa refund confirmation %s (refunded amt per refund email %s)'%(rf[k][0]['email'],rf[k][0]['price']))
        if k not in shipn and k not in rf and ships: status='ordered (not in any shipping email)'
        pid=gid(img)
        add(store='Musinsa',order_date=o['date'],order_number=on,product_name=it['name'],brand=it['brand'],color=col,size=size,qty=int(it['qty']),price=money(it['price']),status=status,image_url=img,product_url=('https://www.musinsa.com/products/'+pid) if pid else '',notes='; '.join(notes))
# ship-only orders
for on,ships in M['ships'].items():
    if on in M['mconf']: continue
    od=ships[0]['sdate'][:10]
    rf=refund_by_order.get(on,[])
    for s in ships:
        col,size=split_opt(s['opt'])
        if not col: col=color_from_name(s['name'])
        brand=BRANDFIX.get(s['brand'],s['brand'].upper())
        add(store='Musinsa',order_date=od,order_number=on,product_name=s['name'],brand=brand,color=col,size=size,qty=int(s['qty']),price='',status='shipped',notes='No order-confirmation email in mailbox; built from shipping email (order date = shipping-record time; price unknown)')
    for r in rf:
        col,size=split_opt(r['opt'])
        if not col: col=color_from_name(r['name'])
        add(store='Musinsa',order_date=od,order_number=on,product_name=r['name'],brand=BRANDFIX.get(r['brand'],r['brand'].upper()),color=col,size=size,qty=int(r['qty']),price=money(r['price']),status='returned (refunded)',notes='No order-confirmation email in mailbox; item appears only in refund confirmation (never in a shipping email) -> likely cancelled before shipping; refund email %s'%r['email'])
# Lewkin
def la_date(iso):
    d=datetime.datetime.fromisoformat(iso.replace('Z','+00:00'))
    return (d-datetime.timedelta(hours=7)).date().isoformat()
BEAUTY_BRANDS=['TOKTOKHARA']
for on,o in sorted(LW.items(),key=lambda kv:(kv[1]['conf']['date'] if kv[1]['conf'] else kv[1]['ships'][0]['date'])):
    delivered=any('has been delivered' in x for x in [E_[n]['subject'] for n in E_ if on in E_[n]['subject']])
    refunded=set()
    for r in o['refunds']:
        for it in r['items']:
            if it['refunded']: refunded.add(it['name'])
    shipvar={}
    for s in o['ships']:
        for it in s['items']: shipvar[it['name']]=it
    if o['conf']:
        # images by position
        d=[E_[n] for n in E_ if E_[n]['subject']==f'Order {on} confirmed'][0]
        h=d['body']['content']
        ims=[u for u in re.findall(r'src="(https://cdn\.shopify\.com/s/files/[^"]+)"',h) if not re.search(r'themes_support|app_logo|appstore|playstore|_icon_',u)]
        items=o['conf']['items']; od=la_date(o['conf']['date'])
        if len(ims)!=len(items): print('IMG MISMATCH',on,len(ims),len(items))
    else:
        items=o['ships'][0]['items']; ims=[]; od=la_date(o['ships'][0]['date'])
    for i,it in enumerate(items):
        notes=[]
        var=it['var']
        sv=shipvar.get(it['name'])
        if sv and sv['var']!=var:
            notes.append('Variant changed at shipping: ordered "%s" -> shipped "%s"'%(var,sv['var'])); var=sv['var']
        if ' / ' in var: col,size=[x.strip() for x in var.split(' / ',1)]
        else: col,size=('',''); notes.append('variant: '+var) if var else None
        if not col and not var: col=''
        status='delivered' if delivered else ('shipped' if o['ships'] else 'ordered')
        if o['conf'] is None: notes.append('No order-confirmation email in mailbox; built from the shipping email (order date approx = shipping email date; prices unknown, only discount shown)'); 
        if it['name'] in refunded:
            status='returned (refunded)'; notes.append('Lewkin refund notification')
        if o['conf'] and it['name'] not in shipvar and o['ships'] and status!='returned (refunded)':
            notes.append('Not listed in shipping email')
        if it['disc']: notes.append('discount '+it['disc'])
        if it['orig']: notes.append('list price '+it['orig'])
        if it['qty']>1: notes.append('price is line total for qty %d'%it['qty'])
        m=re.match(r'^(.*?)\s+([A-Z]{1,3}[0-9][A-Za-z0-9-]*)$',it['name'])
        brand='Lewkin'
        for b in BEAUTY_BRANDS:
            if it['name'].startswith(b): brand=b
        add(store='Lewkin',order_date=od,order_number=on,product_name=it['name'],brand=brand,color=col,size=size,qty=it['qty'],price=money(it['price']) if it['price'] else '',status=status,image_url=ims[i] if i<len(ims) else '',product_url='',notes='; '.join(notes))
json.dump(rows,open('rows_raw.json','w'),ensure_ascii=False,indent=1)
print(len(rows))
import collections
print(collections.Counter((r['store'],r['order_number']) for r in rows))
