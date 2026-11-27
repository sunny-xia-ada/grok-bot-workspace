import numpy as np, sys
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
def cutout(src,dst,size,thr=232,q=80):
    im=Image.open(src).convert('RGB'); a=np.array(im).astype(int)
    # background-ish: all channels high and low saturation
    mn=a.min(axis=2); mx=a.max(axis=2)
    bg=(mn>=thr)&((mx-mn)<=22)
    lab,n=ndi.label(bg)
    edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    mask=np.isin(lab,list(edge))
    alpha=(~mask).astype(np.uint8)*255
    # remove tiny specks, fill holes
    alpha=ndi.binary_opening(alpha>0,iterations=1)
    alpha=ndi.binary_fill_holes(alpha)
    lab2,n2=ndi.label(alpha)
    if n2>1:
        sizes=ndi.sum(alpha,lab2,range(1,n2+1)); keep=[i+1 for i,s in enumerate(sizes) if s>0.002*alpha.size]
        alpha=np.isin(lab2,keep)
    alpha=ndi.binary_erosion(alpha,iterations=1)
    al=Image.fromarray((alpha*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.9))
    out=im.copy(); out.putalpha(al)
    bbox=al.point(lambda v:255 if v>20 else 0).getbbox(); out=out.crop(bbox)
    out.thumbnail((size,size),Image.LANCZOS)
    out.save(dst,'WEBP',quality=q,method=6)
    import os;print(dst,out.size,os.path.getsize(dst))
if __name__=='__main__':
    for n,s in [('bunny_peek',300),('bear_hanger',300),('bunny_dance',300),('bear_laptop',300),('bunny_umbrella',300),('bunny_sleep',340)]:
        cutout(f'ill/{n}.jpg',f'ill/{n}.webp',s)
    cutout('ill/sticker_strip.jpg','ill/sticker_strip.webp',800,q=82)
