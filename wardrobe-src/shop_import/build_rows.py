import json,re,sys
sys.path.insert(0,'/workspace/wardrobe')
import classify as C
from imgfind import color_img
inv=json.load(open('/workspace/wardrobe/inventory.json'))
D=json.load(open('dedup.json')); IM=json.load(open('imgmap.json'))
PREFIX={'Nordstrom':'N','Nike':'K','SKIMS':'S','Shein':'H','Secret Land':'T','CHUUI_Collection':'C','Dolls Kill':'D','LaceMade':'A','Deer Doll':'E','Snowears':'W','LEWKIN':'L'}
STORE={'LEWKIN':'Lewkin','CHUUI_Collection':'CHUUI Collection'}
SKIP={'BLISSY Bow Mulberry Silk Bonnet':'silk sleep bonnet (borderline, skipped per instructions)','Tolasmik Roller Snowboard Bag':'snowboard gear bag (non-wearable equipment)'}
PARTY='PARTY DRESS mini dress · concert/club (concert/club)'
# manual overrides: name -> dict(category,color,brand,dance_tag,season,notes,size)
O={
'AllSaints Izzy Denim Tote':dict(category='bag',color='Light blue',brand='AllSaints'),
'SANTO STUDIO x Elly De La Cruz Tote':dict(category='bag',color='Silver',brand='SANTO STUDIO',notes='metallic silver tote'),
'MARGESHERWOOD Soft Boston Leather Shoulder Bag':dict(category='bag',color='Light blue',brand='MARGESHERWOOD'),
'SKIMS Fits Everybody Short Sleeve T-Shirt':dict(category='top',color='Black',brand='SKIMS',dance_tag='both',notes='Fitted tee'),
'Vuori AllTheForm Support Tank':dict(category='top',color='Black',brand='Vuori',dance_tag='both',notes='Fitted; activewear support tank (gym)'),
'Birkenstock Santa Clarita Mary Jane (shoe)':dict(category='shoes',color='',brand='Birkenstock',name='Birkenstock Santa Clarita Mary Jane'),
'SKIMS Cotton Fleece Blend Classic Zip-Up Hoodie':dict(category='outerwear',color='White',brand='SKIMS',notes='sporty fleece zip-up hoodie (athletic)'),
'adidas Firebird Track Jacket':dict(category='outerwear',color='Black',brand='adidas',notes='track jacket (athletic)'),
'Gucci 59mm Square Sunglasses':dict(category='accessory',color='Gold',brand='Gucci'),
'Nike Air Max Muse SE Sneaker (Women)':dict(category='shoes',color='Brown',brand='Nike'),
'Natori Bliss 3-Pack Cotton Blend Briefs':dict(category='intimates',color='',brand='Natori',qty=3,notes='3-pack underwear'),
'Natori Bliss Bare Cotton Hipster Briefs':dict(category='intimates',color='',brand='Natori'),
'SKIMS Teddy Bear Slipper (Women)':dict(category='shoes',color='White',brand='SKIMS',season='slippers: indoor'),
'Moon Boot LTrack Faux Fur Water Repellent Boot (Women)':dict(category='shoes',color='White',brand='Moon Boot',season='fall/winter',notes='Snow boots - not dance shoes'),
'Nike Air Max Muse (WMNS)':dict(category='shoes',color='Pink',brand='Nike'),
'NikeSKIMS VINTAGE SEAMLESS CAMI BRA | PHOENIX':dict(category='top',color='Dark brown',size='S',brand='NikeSKIMS',dance_tag='both',notes='Fitted sports bra top (activewear)'),
'NikeSKIMS VINTAGE SEAMLESS CAMI BRA | OBSIDIAN':dict(category='top',color='Black',size='S',brand='NikeSKIMS',dance_tag='both',notes='Fitted sports bra top (activewear)'),
'NikeSKIMS MATTE SCOOP NECK BRA | OBSIDIAN':dict(category='top',color='Black',size='S',brand='NikeSKIMS',dance_tag='both',notes='Fitted sports bra top (activewear)'),
"Aloruh Women’s Elegant Lace Patchwork Underwire Corset Top, Cream":dict(category='top',color='Cream',brand='Aloruh',dance_tag='heels',notes='Fitted/corset-style lace top'),
"Aloruh Women’s Elegant Sexy Lace Patchwork Butterfly Underwire Bra, Black":dict(category='intimates',color='Black',brand='Aloruh'),
'Black Deep V Soft & Comfortable Wireless Bra (Small Bust, Minimizer)':dict(category='intimates',color='Black',brand='SHEIN'),
'Khaki Soft & Comfortable Wireless Bra for Women':dict(category='intimates',color='Khaki',brand='SHEIN'),
'DAZY White Elegant Summer Satin Lace Patchwork Camisole':dict(category='top',color='White',brand='DAZY',dance_tag='heels',notes='Satin/lace cami - shows lines'),
'Seamless U-Shaped Back Sculpting Comfort Bra':dict(category='intimates',color='White',size='32/70 C'),
'Tearable Sexy Non Slip Stockings':dict(category='legwear',color='',dance_tag='heels'),
'Criss Cross Cutout Lace Push-Up Bra (x2)':dict(category='intimates',color='Black',size='34/75 C',qty=2,name='Criss Cross Cutout Lace Push-Up Bra'),
'Love Spell Lace Bra Set':dict(category='intimates',color='',size='S (40-50kg)'),
'Outerwear Thigh High Red Lace Stockings':dict(category='legwear',color='Black',dance_tag='heels',notes='thigh-high lace stockings (variant Black)'),
'Outerwear Fluffy Lace Trim Fishnet Stockings':dict(category='legwear',color='Black',dance_tag='heels',notes='fishnet stockings with fluffy lace trim - concert/club accent'),
'All-Day Hold Strapless Push-Up Bra':dict(category='intimates',color='Black',size='32/70 C'),
'LANE Cì Cazie Set':dict(category='set',color='Pink',brand='LANE Cì',size='M',dance_tag='street/not for class',notes=PARTY+'; pink floral corset top + tulle puff skirt; Fitted corset',season='all-season (party, indoor)'),
'LANE Cì Misa Dress':dict(category='dress',color='Pink',brand='LANE Cì',size='M',dance_tag='street/not for class',notes=PARTY+'; pink strapless 3D-petal puff mini',season='all-season (party, indoor)'),
'Fa Sogno "Pink Heart"':dict(category='dress',color='Light pink',brand='Fa Sogno',size='M',dance_tag='street/not for class',notes=PARTY+'; pale pink ballet-style mini dress',season='all-season (party, indoor)'),
'Fa Sogno DR-02-PK Babydoll dress (pink)':dict(category='dress',color='Pink',brand='Fa Sogno',size='M',dance_tag='street/not for class',notes=PARTY+'; pink tiered babydoll mini',season='all-season (party, indoor)'),
'ONONMADE LAVISH DRESS':dict(category='dress',color='Cream',brand='ONONMADE',size='M',dance_tag='street/not for class',notes=PARTY+'; cream draped puff mini',season='all-season (party, indoor)'),
'ONONMADE Latto Dress':dict(category='dress',color='',brand='ONONMADE',size='M',dance_tag='street/not for class',notes=PARTY+'; listing no longer on chuuicollection.com',season='all-season (party, indoor)'),
'By JENNY Aria Set':dict(category='set',color='Light pink',brand='By JENNY',size='M',dance_tag='street/not for class',notes=PARTY+'; pale pink corset top + ruffle mini skirt set; Fitted corset',season='all-season (party, indoor)'),
'Fa Sogno DR-01-WH Cloud dress':dict(category='dress',color='Cream',brand='Fa Sogno',size='M',dance_tag='street/not for class',notes=PARTY+'; cream fluffy "cloud" corset babydoll mini',season='all-season (party, indoor)'),
'Romantic Age Corset Top - Black':dict(category='top',color='Black',size='Small',dance_tag='heels',notes='Fitted/corset-style'),
'Here To Heal Nurse Costume':dict(category='dress',color='Black',size='Small',dance_tag='street/not for class',notes='costume (Halloween)'),
'Chord Twist Wrap Top':dict(category='top',color='Brown',size='Small',dance_tag='both',notes='Fitted/crop wrap top'),
'Pitch Strappy Ribbed Long Sleeve Top':dict(category='top',color='Gray',size='Small',dance_tag='both',notes='Fitted/crop strappy long sleeve'),
'Do You Good Mesh Corset Top - Red':dict(category='top',color='Dark red',size='Small',dance_tag='heels',notes='Fitted mesh corset crop top, long sleeves - stage look'),
'Dazzling Icon Organza Dress':dict(category='dress',color='Light purple',size='Small',dance_tag='street/not for class',notes=PARTY+'; lilac organza puff-sleeve mini',season='all-season (party, indoor)'),
'Crossfade Hooded Long Sleeve Romper - Black':dict(category='dress',color='Black',size='Small',dance_tag='street/not for class',notes='hooded romper'),
'Fader Ribbed Wrap Top - Red':dict(category='top',color='Red',size='Medium',dance_tag='both',notes='Fitted/crop wrap top'),
'Chic Manners Velvet Romper - Black':dict(category='dress',color='Black',size='Medium',dance_tag='street/not for class',notes='velvet romper, collared'),
'Desired Reign Mini Dress':dict(category='dress',color='Black',size='Medium',dance_tag='street/not for class',notes=PARTY+'; black + pink satin bow mini (Shop color MULTI)',season='all-season (party, indoor)'),
'Late To The Ball Tulle Maxi Skirt':dict(category='bottom',color='Pink',size='Medium',dance_tag='street/not for class',notes='tiered tulle maxi skirt'),
'Forever Promise Mini Dress And Gloves Set':dict(category='dress',color='Black',size='Medium',dance_tag='street/not for class',notes=PARTY+'; black corset mini dress with red bows + matching gloves',season='all-season (party, indoor)'),
'Sinful Siren Mermaid Costume':dict(category='set',color='Black',size='Medium',dance_tag='street/not for class',notes='costume (Halloween)'),
'Malice In Wonderland Costume Set':dict(category='set',color='Black',size='Medium',dance_tag='street/not for class',notes='costume (Halloween); BLK/WHT'),
'FREE GIFT Snowflake Knitted Stockings':dict(category='legwear',color='White',name='Snowflake Knitted Stockings',notes='free gift',size='F'),
'Cottagecore Lace Bustier Top':dict(category='top',color='White',dance_tag='heels',notes='Fitted bustier'),
'Lara Dark Fairycore Coquette Aesthetic Mini Dress':dict(category='dress',color='Black',size='M (Asian size)',dance_tag='street/not for class',notes='dark fairycore mini dress'),
'Fortune Teller Off-the-shoulders Coquette Top':dict(category='top',color='Black',dance_tag='heels',notes='off-shoulder coquette top'),
'POMT Winter Freedom Oversize Snow Pants - Unisex':dict(category='bottom',color='Multi',size='S',dance_tag='n/a (ski/snowboard)',season='winter (snow)',notes='snow pants - ski/snowboard only; print Smily Face'),
'Doorek Bunny Furry Mittens':dict(category='accessory',color='Pink',size='M',season='winter (snow)',notes='snow mittens'),
'Hellystudio Panda Pro Snow Pullover - Unisex':dict(category='outerwear',color='Black',size='S',dance_tag='n/a (ski/snowboard)',season='winter (snow)',notes='snow pullover - ski/snowboard only'),
}
for k in O:
    if k.startswith('LaceMade') : pass
LACEMADE_DRESS=['Sailor Moon Corset Dress','Floral Flowlove Corset Dress','Butterfly Dollhouse Corset Dress','Écoute Les Fleurs Tomber Dress',"Swan’s Dream Corset Mini Dress",'Kate the Schemer Corset Dress','Highness of The Melody Palace Corset Dress']
for n in LACEMADE_DRESS: O[n]=dict(category='dress',color='',size='M',dance_tag='street/not for class',notes='LaceMade corset/princess dress (pre-order at purchase)')
# extra images found by hand (exact listing / renamed listing)
EXTRA_IMG={'Fortune Teller Off-the-shoulders Coquette Top':('deerdoll.com',None,'Fortune Teller Dark Coquette Top'),
           'Cottagecore Lace Bustier Top':('deerdoll.com',None,'Coquette Lace Bustier Top')}
STATUS={'ORDER_ID':'ordered (no shipping email found)'}
def nid(prefix,used):
    n=max([int(i.split('-')[1]) for i in used if i.startswith(prefix+'-')] or [0])+1
    return '%s-%04d'%(prefix,n)
ids={x['id'] for x in inv}
rows=[];skipped=[];dups=[]
for p in D:
    n=p['name']
    if p['dedup']!='new': dups.append((p['store'],p['order'],n,p['match'])); continue
    if n in SKIP: skipped.append((p['store'],n,SKIP[n])); continue
    o=O.get(n,{})
    name=o.get('name',re.sub(r'\s*\(x\d\)','',n))
    var=p['variant']; vparts=[v.strip() for v in var.split(' / ')] if var else []
    if p['store']=='LEWKIN':
        color=vparts[0] if vparts else ''; size=' / '.join(vparts[1:]) if len(vparts)>1 else ''
        cat=C.category(name); tag,cn=C.tag(name,cat); sea=C.season(name,cat); brand='Lewkin'
    else:
        cat=o.get('category') or C.category(name); tag,cn=C.tag(name,cat); sea=C.season(name,cat)
        color=o.get('color',''); size=o.get('size',' / '.join(v for v in vparts if v not in(color.upper(),color)) if vparts else '')
        brand=o.get('brand',{'Dolls Kill':'Dolls Kill','Secret Land':'Secret Land','LaceMade':'LaceMade','Deer Doll':'Deer Doll'}.get(p['store'],''))
        tag=o.get('dance_tag',tag); sea=o.get('season',sea)
    notes=o.get('notes',cn)
    im=IM.get(n,{}); img=p['img'] or im.get('img',''); url=im.get('url','') if im.get('img') else ''
    pre=PREFIX[p['store']]; i=nid(pre,ids); ids.add(i)
    src='Shop app (shop.app) order history, read 2026-11-16'
    if p['store']=='LEWKIN' and p['order']=='ORDER_ID': src+='; missing from earlier shipping-email import'
    rows.append(dict(id=i,store=STORE.get(p['store'],p['store']),order_date=p['date'],order_number=p['order'],product_name=name,brand=brand,category=cat,
        color=color,size=size,qty=o.get('qty',1),price=p['price'] if p['price'] is not None else '',currency='USD',status=STATUS.get(p['order'],'shipped'),
        season=sea,dance_tag=tag,image_url=img,product_url=url,notes='; '.join(x for x in [notes,src] if x),last_recommended=''))
# screenshot-only dresses (not in Shop raw export)
for nm,price,color,desc,h in [('MAEL FEMME ZORYA DRESS',188.0,'Black','black halter top + sheer black tulle puff skirt mini','mael-femme-zorya-dress'),
                    ('NINISESI Katy dress',153.0,'White','white/silver sparkle cowl slip mini, comes with sparkle gloves','ninisesi-katy-dress')]:
    src,_=color_img('chuuicollection.com',h,'')
    src=('https:'+src if src.startswith('//') else src)+'&width=600'
    i=nid('C',ids); ids.add(i)
    rows.append(dict(id=i,store='CHUUI Collection',order_date='',order_number='CHUUI (from Yidan screenshot 2026-11-16; order # not in Shop export)',product_name=nm,brand=nm.split()[0] if nm.startswith('NINISESI') else 'MAEL FEMME',
        category='dress',color=color,size='M',qty=1,price=price,currency='USD',status='shipped',season='all-season (party, indoor)',dance_tag='street/not for class',
        image_url=src,product_url='https://chuuicollection.com/products/'+h,notes=PARTY+'; '+desc+'; owned per Yidan (screenshot 2026-11-16)',last_recommended=''))
# extra images
for r in rows:
    if r['product_name'] in EXTRA_IMG and not r['image_url']:
        dom,h,why=EXTRA_IMG[r['product_name']]
        if h is None:
            from imgfind import search
            h=[q['url'] for q in search(dom,why) if q['title']==why][0].split('/products/')[1].split('?')[0]
        s,_=color_img(dom,h,r['color']); s=('https:'+s if s.startswith('//') else s)
        r['image_url']=s+('&' if '?' in s else '?')+'width=600'; r['product_url']=f'https://{dom}/products/{h}'; r['notes']+=f'; image = store listing "{_}" (renamed listing, closest match)'
for r in rows:
    if r['store']=='CHUUI Collection' and r['product_name'] in ('LANE Cì Cazie Set','LANE Cì Misa Dress'):
        r['notes']+='; screenshot list price $%s'%({'LANE Cì Cazie Set':105,'LANE Cì Misa Dress':115}[r['product_name']])
json.dump(dict(rows=rows,skipped=skipped,dups=dups),open('new_rows.json','w'),ensure_ascii=False,indent=1)
import collections
print(len(rows),collections.Counter(r['store'] for r in rows))
print('with img',collections.Counter(r['store'] for r in rows if r['image_url']))
print('dups',len(dups)+1,'(+1 ORDER_ID lost-name line = L-0012)','skipped',skipped)
for r in rows:
    if r['store']!='Lewkin': print(r['id'],r['category'],r['product_name'][:45],'|',r['color'],'|',r['dance_tag'],'|',r['season'],'|','img' if r['image_url'] else '-')
