import json,re,sys,urllib.request,urllib.parse,concurrent.futures as cf
UA={'User-Agent':'Mozilla/5.0'}
DOM={'LEWKIN':'lewkin.com','CHUUI_Collection':'chuuicollection.com','Secret Land':'secretland.ca','Deer Doll':'deerdoll.com','LaceMade':'lacemade.com','Snowears':'snowears.com'}
def get(u):
    try:
        return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=25).read())
    except Exception as e: return None
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
def toks(s): return set(re.findall(r'[a-z0-9]+',s.lower()))
CODE=re.compile(r'\b([A-Z]{1,3}\d{1,4}|BS-[A-Z0-9]+)$')
def clean(n): return re.sub(r'\s*\(x\d\)|\s*\(shoe\)','',n).strip()
def search(dom,q):
    d=get(f'https://{dom}/search/suggest.json?'+urllib.parse.urlencode({'q':q,'resources[type]':'product','resources[limit]':10}))
    try: return d['resources']['results']['products']
    except: return []
def best(store,name):
    dom=DOM[store]; n=clean(name); code=CODE.search(n); code=code.group(1) if code else None
    base=CODE.sub('',n).strip()
    qs=[n,base] if code else [n]
    if store=='CHUUI_Collection': qs=[n, re.sub(r'^(Fa Sogno|By JENNY|ONONMADE|LANE Cì|LANE Ci|MAEL FEMME|NINISESI)\s*','',n,flags=re.I)]
    cand=[]
    for q in qs:
        for p in search(dom,q):
            t=p['title']; tn=norm(t)
            sc=0
            if tn==norm(n): sc=100
            else:
                a,b=toks(base if code else n),toks(t)
                j=len(a&b)/max(1,len(a|b)); sc=j*80
                if code and code.lower() in t.lower(): sc+=25
                elif code: sc-=30
            cand.append((sc,p))
        if cand and max(c[0] for c in cand)>=75: break
    if not cand: return None
    sc,p=max(cand,key=lambda c:c[0])
    return (sc,p)
def color_img(dom,handle,color):
    d=get(f'https://{dom}/products/{handle}.json')
    if not d: return None,None
    p=d['product']; imgs={i['id']:i['src'] for i in p.get('images',[])}
    c=norm(color or '')
    if c:
        for v in p.get('variants',[]):
            if any(norm(v.get(k) or '')==c for k in('option1','option2','option3')) and v.get('image_id') in imgs: return imgs[v['image_id']],p['title']
        for i in p.get('images',[]):
            fn=norm(i['src'].split('/')[-1].split('?')[0])
            if c in fn or c in norm(i.get('alt') or ''): return i['src'],p['title']
    if p.get('images'): return p['images'][0]['src'],p['title']
    return None,p['title']
def run(it):
    if it['store'] not in DOM: return it
    r=best(it['store'],it['name'])
    if not r: it['img_status']='notfound'; return it
    sc,p=r; it['match_title']=p['title']; it['match_score']=round(sc,1)
    handle=p['url'].split('/products/')[1].split('?')[0]
    it['product_url']=f'https://{DOM[it["store"]]}/products/{handle}'
    if sc<60: it['img_status']='lowscore'; return it
    col=it.get('color','')
    src,_=color_img(DOM[it['store']],handle,col)
    if src:
        src=('https:'+src) if src.startswith('//') else src
        it['img']=src+('&' if '?' in src else '?')+'width=600'; it['img_status']='ok'
    else: it['img_status']='noimg'
    return it
if __name__=='__main__':
    items=json.load(open(sys.argv[1]))
    with cf.ThreadPoolExecutor(8) as ex: out=list(ex.map(run,items))
    json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
    for x in out:
        if x['store'] in DOM: print(x.get('img_status'),x.get('match_score'),'|',x['name'],'=>',x.get('match_title'))
