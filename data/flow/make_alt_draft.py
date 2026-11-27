import json,csv,datetime
cal={x['id']:x for x in json.load(open('calendar_events.json'))['events']}
prim=[r for r in json.load(open('outfit_recs.json')) if r.get('role','primary')!='alternative']
I={x['id']:x for x in json.load(open('/workspace/wardrobe/inventory.json'))}
resale={r['id'] for r in csv.DictReader(open('/workspace/wardrobe/resale_candidates.csv',encoding='utf-8-sig'))}
used={i['id'] for r in prim for i in r['items']}
P={r['event_id']:r for r in prim}
A={'cal-20261105-power-jazz':[('灰 + 粉',['M-0066','M-0083'],'粉色贴身短背心 + 灰色宽松翅膀运动裤，干净有力量感。'),('黑 + 白',['L-0064','M-0108'],'白色网眼露肩短上衣 + 黑色宽松牛仔裤，线条利落。')],
'cal-20261106-ai4life':[('米白 + 水洗蓝',['L-0041','M-0174'],'米色短针织上镜柔和，水洗蓝束脚裤坐着舒服。'),('蓝 + 白',['L-0042','M-0185'],'蓝色毛绒 V 领上镜显气色，白色宽松训练裤舒服。')],
'cal-20261106-old-school-hiphop':[('白 + 灰（粉色外套）',['L-0122','M-0209','M-0068'],'oversize 白 T + 灰色宽松运动裤，粉色网眼外套热身后脱；下课换 Lexi 那套只换上衣和裤子。'),('炭灰 + 黑',['M-0200','M-0190'],'oversize 炭灰 T + 炭灰口袋工装裤，同色系最 Old School。')],
'cal-20261106-lexi':[('黑 + 白',['M-0067','L-0131'],'黑色短 T + 黑白条纹宽腿短裤，编舞大动作不受限。'),('粉 + 黑',['M-0201','M-0003'],'黑色波点短 T + 粉色宽松运动裤，甜酷好动。')],
'cal-20261108-tambourine':[('灰 + 白',['M-0212','M-0093'],'灰色露腰背心 + 白色数字宽松短裤，K-pop 轻快感。'),('浅蓝 + 黑',['M-0095','L-0023'],'黑色网眼束腰 T + 浅蓝宽松牛仔裤，酷感。')],
'cal-20261115-boynextdoor':[('深蓝 + 粉（白色开衫）',['M-0153','L-0065','L-0006','M-0172'],'粉色 88 网眼上衣 + 深蓝宽腿牛仔裤，白色开衫进场脱，天蓝条纹斜挎包装手机；鞋子沿用主推荐的棕色软靴（唯一适合站一晚的鞋）。'),
                             ('黑 + 炭灰',['L-0059','M-0188','L-0070'],'黑色毛领露肩 + 炭灰裙裤，深灰皮质小包；鞋子沿用棕色软靴。')]}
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
