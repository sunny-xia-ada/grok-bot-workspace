# -*- coding: utf-8 -*-
import json,sys
sys.path.insert(0,'/workspace/wardrobe')
from newopts import item
EV={o['id']:o for o in json.load(open('_events.json'))}
NEW=json.load(open('_newopts.json'))
def S(date,dow,time,place,name=''): return dict(d=date,w=dow,t=time,p=place,n=name)
def fromev(eid,title,fit,model=True,note=None,wx=None,reason=None):
    o=EV[eid]
    return dict(id='',title=title,fit=fit,m=eid if model else '',items=o['items'],miss=o['miss'],wx=wx or o['wx'],reason=reason or o['reason'],note=note if note is not None else o.get('note',''))
def fromnew(k,title,fit,model=True,note=''):
    o=NEW[k]
    return dict(id='',title=title,fit=fit,m=k if model else '',items=o['items'],miss=o['miss'],wx=o['wx'],reason=o['reason'],note=note)
e9=EV['e9']
diw=[s for s in e9['swaps'] if s['name']=='Diwali 节'][0]
diw_items=[diw['items'][0],e9['items'][1],diw['items'][1],e9['items'][3]]
for a,l in zip(diw_items,['上衣','下装','配饰','通勤鞋']): a['sl']=l
G=[
dict(k='kpop',label='K-pop 课',ill='bunny_dance',flip=0,desc='需要利落、抗造的运动感：T 恤 + 束脚裤，外面一件能脱的薄夹克',
 sessions=[S('11/6','周五','20:30','PopRox U-District','K-Pop Advanced'),S('11/7','周六','12:30','PopRox Capitol Hill','K-Pop int/adv'),S('11/8','周日','13:30','PopRox U-District','K-Pop Advanced'),S('11/8','周日','16:30',"Tina's Bellevue",'K-pop Tambourine')],
 opts=[fromev('e8','黑 T + 做旧蓝束脚裤','11/6 K-Pop Advanced（20:30，夜里有小雨）'),
       fromev('e10','雨天两节课：换一件 T 就行','11/8 两节 K-pop（13:30 U-District + 16:30 Bellevue，整天下雨）'),
       fromev('e9','周六整天底搭（连体衣 + 运动裤）','11/7 K-pop int/adv（12:30）；同一天 DevFest / 编舞课 / Doja Cat 夜也能直接用',note='大包里装好换装件，一路不用回家。Diwali 与 K-pop 12:30 时间冲突，三选一。',wx='约 10–15°C · 阴，可能小雨（38%）',reason='黑色连体衣 + 麻灰宽松运动裤，K-pop 直接能跳；夹克挡风雨，热身时脱掉，加短款连帽外套。')]),
dict(k='jazz',label='Jazz 课',ill='bunny_peek',flip=0,desc='Jazz Funk / Power Jazz / 编舞：线条清楚、能发力，腿套和袖套当层次',
 sessions=[S('11/4','周三','18:00','PopRox Capitol Hill','Jazz Funk int/adv'),S('11/5','周四','19:00',"Tina's Bellevue",'Power Jazz'),S('11/7','周六','17:00',"Tina's Bellevue",'编舞'),S('11/9','周一','18:30','PopRox U-District','Jazz Funk'),S('11/10','周二','19:10','Coffee Dance Bellevue',"Jazz Funk 'Canada Dry'"),S('11/11','周三','18:00','PopRox Capitol Hill','Jazz Funk int/adv')],
 opts=[fromev('e14','格纹连体衣 + 白训练裤（线条款）','11/10 Jazz Funk Canada Dry；11/4、11/11 Capitol Hill 的 Jazz Funk 也适合'),
       fromev('e12','整身奶油色 + 毛腿套','11/9 Jazz Funk；想要软一点的 Jazz Funk 都可用'),
       fromev('e5','藏青运动 T + 星星运动裤 + 腿套（Power Jazz）','11/5 Power Jazz；11/7 编舞课可用同一思路')],
 note='时间冲突：11/9 U-District Jazz Funk 18:30 与 AI & Analytics Over Ales 冲突；11/10 Canada Dry 与 AI Agents Seattle 冲突；各二选一。'),
dict(k='heels',label='Heels 课',ill='bear_hanger',flip=0,desc='Doja Cat Night：黑色连体衣 + 缠绕短裙 + 网袜，外面叠一件可脱的开衫',
 sessions=[S('11/7','周六','19:30','PopRox Capitol Hill',"Doja Cat Night 'Just Us'")],
 opts=[fromnew('heels_1','黑连体衣 + 缠绕短裙 + 蕾丝网袜','11/7 Doja Cat Night（编舞课 18:30 结束后换装）'),
       fromnew('heels_2','格纹连体衣 + 炭灰裙裤 + 灰丝袜','11/7 Doja Cat Night（备选）',model=False)]),
dict(k='hiphop',label='Hip-hop 课',ill='bunny_sleep',flip=0,desc='暂无课程，先备着：下面是两套街头感穿搭，都来自她现有的衣橱',
 sessions=[],empty='暂无课程，先备着',
 opts=[fromnew('hiphop_1','白球衣 T + 工装裤 + 卡车帽','Hip-hop 课（暂无排课）',note='暂无课程，先备着。'),
       fromnew('hiphop_2','大号领衬衫 + 水洗阔腿牛仔裤 + 棒球外套','Hip-hop 课（暂无排课）',note='暂无课程，先备着。')]),
dict(k='tech',label='科技聚会',ill='bear_laptop',flip=0,desc='室内社交，smart casual，舒服又不太用力',
 sessions=[S('11/3','周二','18:00','920 5th Ave','AI Tinkerers / Stripe'),S('11/6','周五','11:30','Teams 线上','AI4Life'),S('11/7','周六','9:00','SURF Incubator','DevFest Seattle'),S('11/9','周一','17:30','Bellevue 酒吧','AI & Analytics'),S('11/10','周二','17:00','Capitol Hill','AI Agents Seattle'),S('11/12','周四','16:00','Tavern Hall Bellevue Square','Open Lakehouse'),S('11/17','周二','晚间','Bellevue','Databricks'),S('11/18','周三','晚间','Expedia HQ','LangChain')],
 opts=[fromev('e1','深灰上衣 + 炭灰裤 + 珍珠项链（冷晚上）','11/3 Stripe 聚会、11/10、11/17、11/18 晚间场也适合'),
       fromev('e16','米色露肩 + 藏青裤（略精致）','11/12 Open Lakehouse；酒吧 / 餐厅型聚会（11/9）'),
       fromev('e6','线上只露上半身：一字肩 + 毛开衫','11/6 AI4Life Show and Tell（Teams 线上）')],
 note='11/7 DevFest 全天，直接穿周六底搭（K-pop 课选项 3）。'),
dict(k='culture',label='文化活动',ill='bunny_umbrella',flip=0,desc='户外排队、逛展、节日：先看天气，再看站多久',
 sessions=[S('11/5','周四','12:00–16:00','Washington Park Arboretum','日本花园免费日'),S('11/5','周四','馆内','Seattle Art Museum','亡灵节免费日'),S('11/6','周五','傍晚','Georgetown（户外排队）','Georgetown Morgue 鬼屋 → 同演唱会选项 2'),S('11/7','周六','12:00–17:00','Bellevue Square','Diwali 节'),S('11/20','周五','晚间','Meydenbauer Center','Sumo + Sushi')],
 opts=[fromev('e3','毛衣 + 厚牛仔裤 + 毛绒外套（湿冷户外）','11/5 日本花园'),
       fromev('e4','粉花牛仔裤 + 玫瑰开衫（馆内拍照）','11/5 西雅图美术馆'),
       dict(id='',title='草莓红背心 + 红棒球帽（节日色）',fit='11/7 Diwali 节',m='sw_diwali',items=diw_items,miss=[],wx=diw['wx'],reason='草莓红背心配番茄红棒球帽，节日色更应景；底下沿用麻灰运动裤和玛丽珍。',note=''),
       fromev('e20','黑色毛领露肩 + 炭灰裙裤（晚场）','11/20 Sumo + Sushi 晚场',model=False)]),
dict(k='concert',label='演唱会',ill='bunny_dance',flip=1,desc='站席、排队、一晚上：多层、能脱、解放双手',
 sessions=[S('11/15','周日','19:30（提前排队）','Showbox SoDo','BOYNEXTDOOR')],
 opts=[fromev('e17','白 T + 粉网眼棒球衫 + 涂层夹克（三层）','11/15 BOYNEXTDOOR 站席'),
       fromev('e7','长袖 + 运动裤 + 毛绒外套 + 猫耳帽（排队保暖版）','11/15 排队时更冷的备选；也是 11/6 Georgetown 鬼屋户外排队的穿法')]),
]
for g in G:
    for i,o in enumerate(g['opts'],1): o['id']=f"{g['k']}_{i}"; o['n']=i

SESS={
'kpop_1':[S('11/6','周五','20:30','PopRox U-District','K-Pop Advanced')],
'kpop_2':[S('11/8','周日','13:30','PopRox U-District','K-Pop Advanced'),S('11/8','周日','16:30',"Tina's Bellevue",'K-pop Tambourine')],
'kpop_3':[S('11/7','周六','12:30','PopRox Capitol Hill','K-Pop int/adv'),S('11/7','周六','9:00','SURF Incubator','DevFest（同一套穿一整天）')],
'jazz_1':[S('11/4','周三','18:00','PopRox Capitol Hill','Jazz Funk int/adv'),S('11/10','周二','19:10','Coffee Dance Bellevue',"Jazz Funk 'Canada Dry'"),S('11/11','周三','18:00','PopRox Capitol Hill','Jazz Funk int/adv')],
'jazz_2':[S('11/9','周一','18:30','PopRox U-District','Jazz Funk')],
'jazz_3':[S('11/5','周四','19:00',"Tina's Bellevue",'Intermediate Power Jazz'),S('11/7','周六','17:00',"Tina's Bellevue",'Intermediate Choreography')],
'heels_1':[S('11/7','周六','19:30','PopRox Capitol Hill',"Doja Cat Night 'Just Us'")],
'heels_2':[S('11/7','周六','19:30','PopRox Capitol Hill',"Doja Cat Night 'Just Us'（备选）")],
'hiphop_1':[],'hiphop_2':[],
'tech_1':[S('11/3','周二','18:00','920 5th Ave','AI Tinkerers / Stripe 聚会'),S('11/10','周二','17:00','Capitol Hill','AI Agents Seattle'),S('11/17–18','周二/三','晚间','Bellevue / Expedia HQ','Databricks · LangChain')],
'tech_2':[S('11/12','周四','16:00','Tavern Hall · Bellevue Square','Open Lakehouse & AI'),S('11/9','周一','17:30','Bellevue 酒吧','AI & Analytics Over Ales')],
'tech_3':[S('11/6','周五','11:30','Teams 线上（只露上半身）','AI4Life Show and Tell')],
'culture_1':[S('11/5','周四','12:00–16:00','Washington Park Arboretum（户外）','日本花园免费日')],
'culture_2':[S('11/5','周四','白天','Seattle Art Museum（馆内）','亡灵节免费日')],
'culture_3':[S('11/7','周六','12:00–17:00','Bellevue Square','Diwali 节')],
'culture_4':[S('11/20','周五','晚间','Meydenbauer Center','Sumo + Sushi')],
'concert_1':[S('11/15','周日','19:30（提前排队）','Showbox SoDo','BOYNEXTDOOR')],
'concert_2':[S('11/6','周五','傍晚','Georgetown（户外排队）','Georgetown Morgue 鬼屋'),S('11/15','周日','排队','Showbox SoDo','BOYNEXTDOOR 备选')],
}
for g in G:
    for o in g['opts']: o['sess']=SESS[o['id']]
json.dump(G,open('_types.json','w'),ensure_ascii=False,indent=1)
print({g['k']:len(g['opts']) for g in G},sum(len(g['opts']) for g in G))
