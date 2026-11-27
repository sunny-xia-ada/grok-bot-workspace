from PIL import Image,ImageFilter,ImageDraw,ImageFont
import numpy as np,os
D='/workspace/wardrobe/icon/'; OUT='/workspace/wardrobe/site_icons/'; os.makedirs(OUT,exist_ok=True)
im=Image.open(D+'icon_final.png').convert('RGB')
def sz(n): return im.resize((n,n),Image.LANCZOS)
sz(180).save(OUT+'apple-touch-icon.png'); sz(192).save(OUT+'icon-192.png'); sz(512).save(OUT+'icon-512.png')
sz(32).save(OUT+'favicon-32.png'); sz(48).save(OUT+'favicon-48.png'); sz(48).save(OUT+'favicon.png')
# maskable: content scaled to 68% on edge-extended pink
n=1024;k=0.68;c=int(n*k);off=(n-c)//2
fg=im.resize((c,c),Image.LANCZOS)
a=np.array(fg);pad=np.pad(a,((off,n-c-off),(off,n-c-off),(0,0)),mode='edge')
bg=Image.fromarray(pad).filter(ImageFilter.GaussianBlur(40))
m=Image.new('L',(c,c),0);d=ImageDraw.Draw(m);d.rectangle([14,14,c-14,c-14],fill=255);m=m.filter(ImageFilter.GaussianBlur(12))
bg.paste(fg,(off,off),m);mk=bg
mk.save(D+'icon-512-maskable-src.png');mk.resize((512,512),Image.LANCZOS).save(OUT+'icon-512-maskable.png')
# home-screen mock
W,H=900,1000
bgm=Image.new('RGB',(W,H));px=bgm.load()
for y in range(H):
    for x in range(W):
        t=(x/W*0.5+y/H*0.5);px[x,y]=(int(205-40*t),int(190-60*t),int(215-20*t))
S=300;ic=im.resize((S,S),Image.LANCZOS)
r=Image.new('L',(S,S),0);ImageDraw.Draw(r).rounded_rectangle([0,0,S-1,S-1],radius=int(S*0.225),fill=255)
sh=Image.new('RGBA',(S+80,S+80),(0,0,0,0));ImageDraw.Draw(sh).rounded_rectangle([40,52,S+40,S+52],radius=int(S*0.225),fill=(60,20,50,90));sh=sh.filter(ImageFilter.GaussianBlur(14))
x0,y0=(W-S)//2,230
bgm.paste(sh,(x0-40,y0-40),sh);bgm.paste(ic,(x0,y0),r)
d=ImageDraw.Draw(bgm)
fnt=None
for p in ['/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc','/usr/share/fonts/truetype/noto/NotoSansCJK-Bold.ttc','/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc','/usr/share/fonts/truetype/wqy/wqy-microhei.ttc','/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf']:
    if os.path.exists(p): fnt=ImageFont.truetype(p,46);break
txt=' Yidan’s Wardrobe';w=d.textlength(txt,font=fnt);d.text(((W-w)/2+2,y0+S+34),txt,font=fnt,fill=(90,50,70));d.text(((W-w)/2,y0+S+32),txt,font=fnt,fill='white')
bgm.save(D+'icon_preview.png')
print(fnt)
