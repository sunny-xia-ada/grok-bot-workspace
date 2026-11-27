import json,re,sys,concurrent.futures as cf
from imgfind import get,color_img,norm
DOMS={'LEWKIN':['lewkin.com'],'LaceMade':['lacemade.com'],'Deer Doll':['deerdoll.com'],'CHUUI_Collection':['chuuicollection.com']}
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower().replace("'",''))).strip('-')
def run(it):
    if it.get('img_status')=='ok' and it.get('match_score',0)>=99: return it
    n=re.sub(r'\s*\(x\d\)','',it['name'])
    for dom in DOMS.get(it['store'],[]):
        for h in [slug(n), slug(n)+'-1', slug(re.sub(r'\s+\S+$','',n))]:
            d=get(f'https://{dom}/products/{h}.json')
            if d and d.get('product'):
                src,t=color_img(dom,h,it.get('color',''))
                if src:
                    src=('https:'+src) if src.startswith('//') else src
                    it['img']=src+('&' if '?' in src else '?')+'width=600'; it['img_status']='ok'; it['match_title']=t; it['match_score']=99; it['product_url']=f'https://{dom}/products/{h}'
                    return it
    return it
items=json.load(open(sys.argv[1]))
with cf.ThreadPoolExecutor(8) as ex: out=list(ex.map(run,items))
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print(sum(1 for x in out if x.get('img_status')=='ok' and x.get('match_score',0)>=99),'/',len(out))
for x in out:
    if not(x.get('img_status')=='ok' and x.get('match_score',0)>=99): print('MISS',x['name'],'|',x.get('match_title'))
