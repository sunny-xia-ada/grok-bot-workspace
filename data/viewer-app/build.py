#!/usr/bin/env python3
"""Build the encrypted static viewer into dist/.
Usage:  VIEWER_PASSWORD=... python3 build.py      or   python3 build.py /path/to/passwordfile
The password is never printed or written anywhere."""
import base64, json, os, shutil, subprocess, sys, tempfile
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
HERE=os.path.dirname(os.path.abspath(__file__)); SRC=os.path.join(HERE,'src'); DIST=os.path.join(HERE,'dist')
EXTRACT='/workspace/data/misc/build_viewer_data.py'; ITER=310000

def password():
    if len(sys.argv)>1: pw=open(sys.argv[1],encoding='utf-8').read().strip()
    else: pw=os.environ.get('VIEWER_PASSWORD','')
    if len(pw)<8: sys.exit(' need Password: design place VIEWER_PASSWORD or  send  enter Password file road path (to few 8  spots)')
    return pw

def payload():
    with tempfile.TemporaryDirectory() as td:
        p=os.path.join(td,'d.json'); subprocess.run([sys.executable,EXTRACT,p],check=True)
        d=json.load(open(p,encoding='utf-8'))
    T=d['tables']
    spec=[('recs_view',' Outfit recs',' Adopted?'),('calendar',' Calendar events',' Indoor/outdoor'),('wardrobe',' Wardrobe inventory',' category',' subcategory'),
          ('events',' Events-radar candidates',' Recommended'),('resale','Resale',' status'),('wear',' Wear log',' occasion'),('interv',' Interventions',' Bot involved')]
    tabs=[];empty=[]
    for k,name,fc,*f2 in spec:
        t=T.get(k,{'h':[],'r':[]})
        if not t['r']: empty.append(name); continue
        tabs.append(dict(key=k,name=name,h=t['h'],r=t['r'],filter=fc if fc in t['h'] else t['h'][0],**({'filter2':f2[0]} if f2 and f2[0] in t['h'] else {})))
    recs=T['recs']['r']; acc=[x for x in recs if x[6]]
    wear=T['wear']['r']; inv=len(T['wardrobe']['r'])
    sold=[float(x[16]) for x in T['resale']['r'] if x[9]==' Sold' and x[16]]
    iv=T['interv']['r']
    def m(label,val,note): return dict(label=label,value=val,note=note)
    M=[m(' Adoption rate', f"{sum(1 if x[6]=='yes' else .5 if x[6]==' part' else 0 for x in acc)/len(acc)*100:.0f}%" if acc else None,
         f" Recommended {len(recs)}  items, "+(f" Saved {len(acc)}  items" if acc else ' Adopt  not record')),
       m(' Wardrobe utilization', f"{len({x[2] for x in wear if x[2]})/inv*100:.1f}%" if wear and inv else None,
         f" wardrobe {inv}  items, "+(f" wear   {len(wear)}  times" if wear else ' wear   not record')),
       m(' Resale net proceeds (cumulative)', f"${sum(sold):,.2f}" if sold else None, f" Sold {len(sold)}  items" if sold else f"Resale {len(T['resale']['r'])}  items, sales not recorded"),
       m(' Interventions', str(len(iv)) if iv else None, f" total {len(iv)}  items record" if iv else ' dry pre not record')]
    return dict(snapshot=d['snapshot'],metrics=M,tabs=tabs,empty=empty)

def main():
    pw=password(); data=json.dumps(payload(),ensure_ascii=False,separators=(',',':')).encode()
    salt=os.urandom(16); iv=os.urandom(12)
    key=PBKDF2HMAC(hashes.SHA256(),32,salt,ITER).derive(pw.encode()); del pw
    ct=AESGCM(key).encrypt(iv,data,None)
    b=lambda x:base64.b64encode(x).decode()
    if os.path.exists(DIST): shutil.rmtree(DIST)
    shutil.copytree(SRC,DIST)
    json.dump(dict(v=1,kdf='PBKDF2-SHA256',salt=b(salt),iv=b(iv),iter=ITER,ct=b(ct)),open(os.path.join(DIST,'data.enc.json'),'w'))
    print(f'OK → {DIST}  ({len(ct)} bytes secret text, {ITER}  times iterate)')
if __name__=='__main__': main()
