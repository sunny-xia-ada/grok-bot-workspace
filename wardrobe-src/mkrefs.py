import json,subprocess,os,sys
from PIL import Image
ev={o['id']:o for o in json.load(open('/workspace/wardrobe/_events.json'))}
def dl(it):
    p=f"/workspace/wardrobe/refs/{it['id']}.jpg"
    if not os.path.exists(p):
        subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0','-o',p,it['i']])
    return p
def collage(name,items):
    ims=[]
    for it in items:
        try: ims.append(Image.open(dl(it)).convert('RGB'))
        except Exception as e: print('fail',it['n'],e)
    n=len(ims);cols=3 if n>4 else 2 if n>1 else 1
    rows=(n+cols-1)//cols;T=420
    sh=Image.new('RGB',(cols*T,rows*T),'white')
    for k,im in enumerate(ims):
        im.thumbnail((T-10,T-10));x=(k%cols)*T+(T-im.width)//2;y=(k//cols)*T+(T-im.height)//2;sh.paste(im,(x,y))
    p=f'/workspace/wardrobe/refs/collage_{name}.jpg';sh.save(p,quality=88);print(p,n)
if __name__=='__main__':
    for k in sys.argv[1:]:
        if ':' in k:
            eid,si=k.split(':');si=int(si);o=ev[eid];collage(f'{eid}_{si}',o['items']+[])  # placeholder
        else: collage(k,ev[k]['items'])
