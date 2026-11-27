import json,csv,datetime
cal={x['id']:x for x in json.load(open('calendar_events.json'))['events']}
prim=[r for r in json.load(open('outfit_recs.json')) if r.get('role','primary')!='alternative']
I={x['id']:x for x in json.load(open('/workspace/wardrobe/inventory.json'))}
resale={r['id'] for r in csv.DictReader(open('/workspace/wardrobe/resale_candidates.csv',encoding='utf-8-sig'))}
used={i['id'] for r in prim for i in r['items']}
P={r['event_id']:r for r in prim}
A={'cal-20261105-power-jazz':[(' gray + pink',['M-0066','M-0083'],' pink fitted short tank + gray loose wings sweatpants, dry  clean has a sense of power. '),(' black + white',['L-0064','M-0108'],' white mesh off-shoulder short top + black loose jeans, line  items sharp. ')],
'cal-20261106-ai4life':[(' off-white + washed blue',['L-0041','M-0174'],' beige short knit  on soft mirror and , washed-blue joggers  sit  comfortable outfit. '),(' blue + white',['L-0042','M-0185'],' blue fleece V collar  on mirror show  air  , white loose sweatpants comfortable outfit. ')],
'cal-20261106-old-school-hiphop':[(' white + gray (pink jacket)',['L-0122','M-0209','M-0068'],'oversize white T + gray loose sweatpants, pink mesh outerwear hot  body  after  take off; below class  swap Lexi that look  only  swap top  and  pants. '),(' charcoal + black',['M-0200','M-0190'],'oversize charcoal T + charcoal pockets cargo pants, same color family  most Old School. ')],
'cal-20261106-lexi':[(' black + white',['M-0067','L-0131'],' black short T + black-and-white stripes wide-leg shorts, choreography  large does not restrict movement. '),(' pink + black',['M-0201','M-0003'],' black wave tap  short T + pink loose sweatpants, sweet-cool easy to move in. ')],
'cal-20261108-tambourine':[(' gray + white',['M-0212','M-0093'],' gray cropped tank + white digital loose shorts, K-pop light  quick  feel. '),(' light blue + black',['M-0095','L-0023'],' black mesh cinched-waist T + light blue loose jeans, cool edge. ')],
'cal-20261115-boynextdoor':[(' navy + pink (white cardigan)',['M-0153','L-0065','L-0006','M-0172'],' pink 88 mesh top + navy wide-leg jeans, white cardigan  enter  event  take off, sky stripes crossbody bag  pack  hand machine; shoes along use Main pick   brown soft boots(only one good for  stand  one  evening   shoes). '),
                             (' black + charcoal',['L-0059','M-0188','L-0070'],' black fur collar off-shoulder + charcoal skort, dark gray leather quality small  bag; shoes along use brown soft boots. ')]}
now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-8))).replace(microsecond=0).isoformat()
out=[];seen=set()
for eid,alts in A.items():
    e=cal[eid]; out.append(dict(P[eid],role='primary'))
    for n,(pal,ids,why) in enumerate(alts,1):
        for i in ids:
            x=I[i]; assert x['status']=='shipped',i; assert i not in resale,i; assert i not in used,('in primary',i); assert i not in seen,('dup',i); seen.add(i)
            if 'boynextdoor' not in eid and 'ai4life' not in eid: assert x['category'] in('top','bottom','outerwear'),i
        out.append({'rec_id':'%s-A%d'%(P[eid]['rec_id'],n),'event_id':eid,'event_name':e['name'],'date':e['date'],'role':'alternative','palette':pal,
                    'weather':P[eid]['weather'],'items':[{'id':i,'product_name':I[i]['product_name']} for i in ids],'reason':why,'generated_at':now})
json.dump(out,open('outfit_recs_draft.json','w'),ensure_ascii=False,indent=1)
print(len(out),'recs (6 primary +',len(out)-6,'alt);',len(seen),'alt items, none shared with primaries or each other')
