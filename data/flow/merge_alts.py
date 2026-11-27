# -*- coding: utf-8 -*-
# Merge the 12 validated alternatives (outfit_recs_draft.json) into outfit_recs.json.
# Primary recs get role='primary'; alternatives get role='alternative', alt_of=<primary rec_id>, title, palette.
# Idempotent: refuses to run twice (backup outfit_recs_pre_alts.json is made once, from the pre-merge file).
import json,os,shutil,sys
F='/workspace/data/flow/'
cur=json.load(open(F+'outfit_recs.json'))
if any(r.get('role')=='alternative' for r in cur):
    print('already merged'); sys.exit(0)
if not os.path.exists(F+'outfit_recs_pre_alts.json'): shutil.copy(F+'outfit_recs.json',F+'outfit_recs_pre_alts.json')
draft=json.load(open(F+'outfit_recs_draft.json'))
TITLE={
'R-20261105-01-A1':'粉色珍珠带背心 + 灰色翅膀运动裤','R-20261105-01-A2':'白色网眼露肩短上衣 + 黑色宽松牛仔裤',
'R-20261106-01-A1':'米色短针织 + 水洗蓝束脚裤','R-20261106-01-A2':'蓝色毛绒 V 领 + 白色宽松训练裤',
'R-20261106-02-A1':'白色 Kitty oversize T + 灰色运动裤 + 粉色网眼外套','R-20261106-02-A2':'炭灰 oversize T + 炭灰口袋工装裤',
'R-20261106-03-A1':'黑色星星短 T + 黑白条纹宽腿短裤','R-20261106-03-A2':'黑色波点短 T + 粉色宽松运动裤',
'R-20261108-01-A1':'灰色露腰背心 + 白色数字宽松短裤','R-20261108-01-A2':'黑色网眼束腰 T + 浅蓝宽松牛仔裤',
'R-20261115-01-A1':'粉色 88 网眼上衣 + 深蓝宽腿牛仔裤 + 白色开衫 + 天蓝条纹包','R-20261115-01-A2':'黑色毛领露肩上衣 + 炭灰裙裤 + 深灰皮质小包'}
prim={r['rec_id'] for r in cur}
out=[dict(r,role='primary') for r in cur]
alts=[d for d in draft if d.get('role')=='alternative']
assert len(alts)==12,len(alts)
pitems={i['id'] for r in cur for i in r['items']}; seen=set()
for a in alts:
    base=a['rec_id'].rsplit('-A',1)[0]; assert base in prim,a['rec_id']
    ids=[i['id'] for i in a['items']]
    assert not (set(ids)&pitems) and not (set(ids)&seen),a['rec_id']; seen|=set(ids)
    a=dict(a); a['alt_of']=base; a['title']=TITLE[a['rec_id']]; out.append(a)
assert len({r['rec_id'] for r in out})==len(out)==18
json.dump(out,open(F+'outfit_recs.json','w'),ensure_ascii=False,indent=1)
print('merged:',len(out),'recs; alt items',len(seen),'unique, disjoint from the',len(pitems),'primary items')
