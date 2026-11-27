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
    if len(pw)<8: sys.exit('需要密码：设置 VIEWER_PASSWORD 或传入密码文件路径（至少 8 位）')
    return pw

def payload():
    with tempfile.TemporaryDirectory() as td:
        p=os.path.join(td,'d.json'); subprocess.run([sys.executable,EXTRACT,p],check=True)
        d=json.load(open(p,encoding='utf-8'))
    T=d['tables']
    spec=[('recs_view','穿搭推荐','是否采纳'),('calendar','日历活动','室内外'),('wardrobe','衣橱库存','品类','子类'),
          ('events','活动雷达候选','推荐'),('resale','Resale','状态'),('wear','穿着记录','场合'),('interv','人工干预','涉及bot')]
    tabs=[];empty=[]
    for k,name,fc,*f2 in spec:
        t=T.get(k,{'h':[],'r':[]})
        if not t['r']: empty.append(name); continue
        tabs.append(dict(key=k,name=name,h=t['h'],r=t['r'],filter=fc if fc in t['h'] else t['h'][0],**({'filter2':f2[0]} if f2 and f2[0] in t['h'] else {})))
    recs=T['recs']['r']; acc=[x for x in recs if x[6]]
    wear=T['wear']['r']; inv=len(T['wardrobe']['r'])
    sold=[float(x[16]) for x in T['resale']['r'] if x[9]=='已售' and x[16]]
    iv=T['interv']['r']
    def m(label,val,note): return dict(label=label,value=val,note=note)
    M=[m('推荐采纳率', f"{sum(1 if x[6]=='是' else .5 if x[6]=='部分' else 0 for x in acc)/len(acc)*100:.0f}%" if acc else None,
         f"推荐 {len(recs)} 条，"+(f"已记录 {len(acc)} 条" if acc else '采纳未记录')),
       m('衣橱利用率', f"{len({x[2] for x in wear if x[2]})/inv*100:.1f}%" if wear and inv else None,
         f"衣橱 {inv} 件，"+(f"穿着 {len(wear)} 次" if wear else '穿着未记录')),
       m('Resale净收益(累计)', f"${sum(sold):,.2f}" if sold else None, f"已售 {len(sold)} 件" if sold else f"Resale {len(T['resale']['r'])} 条，成交未记录"),
       m('人工干预次数', str(len(iv)) if iv else None, f"共 {len(iv)} 条记录" if iv else '干预未记录')]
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
    print(f'OK → {DIST}  ({len(ct)} bytes 密文, {ITER} 次迭代)')
if __name__=='__main__': main()
