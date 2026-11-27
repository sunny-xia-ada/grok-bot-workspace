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
'R-20261105-01-A1':' pink pearl  bring tank + gray wings sweatpants','R-20261105-01-A2':' white mesh off-shoulder short top + black loose jeans',
'R-20261106-01-A1':' beige short knit + washed-blue joggers','R-20261106-01-A2':' blue fleece V collar + white loose sweatpants',
'R-20261106-02-A1':' white Kitty oversize T + gray sweatpants + pink mesh outerwear','R-20261106-02-A2':' charcoal oversize T + charcoal pockets cargo pants',
'R-20261106-03-A1':' black star short T + black-and-white stripes wide-leg shorts','R-20261106-03-A2':' black wave tap  short T + pink loose sweatpants',
'R-20261108-01-A1':' gray cropped tank + white digital loose shorts','R-20261108-01-A2':' black mesh cinched-waist T + light blue loose jeans',
'R-20261115-01-A1':' pink 88 mesh top + navy wide-leg jeans + white cardigan + sky stripes bag','R-20261115-01-A2':' black fur collar off-shoulder top + charcoal skort + dark gray leather quality small  bag'}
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
