# -*- coding: utf-8 -*-
import json,sys,subprocess
sys.path.insert(0,'/workspace/wardrobe')
OK={x['id']:x for x in json.load(open('/tmp/ok.json'))}
OLD={o['id']:o for g in json.load(open('_types_pre_recurate.json')) for o in g['opts']}
def it(i,sl):
    x=OK[i]; assert x['status']=='shipped',(i,x['status']); assert x['image_url'],i
    return dict(s='x',sl=sl,n=x['product_name'],c=x['color'],i=x['image_url'],u=x['product_url'] if x['store']=='Musinsa' else '',w=0,id=i)
def S(d,w,t,p,n): return dict(d=d,w=w,t=t,p=p,n=n)
def O(title,pal,items,reason,fit,sess,wxfrom=None,wx=None,note=''):
    return dict(id='',title=title,pal=pal,items=[it(a,b) for a,b in items],miss=[],reason=reason,fit=fit,sess=sess,wx=wx if wx is not None else (OLD[wxfrom]['wx'] if wxfrom else ''),note=note)
G=[
dict(k='kpop',label='K-pop 课',ill='bunny_dance',flip=0,desc='宽松、酷、好活动：短上衣 + 宽松运动裤，最多加一件配饰',
 opts=[O('白短 T + 炭灰口袋工装裤','炭灰 + 白（黑色外套）',[('M-0211','上衣'),('M-0190','下装'),('M-0114','外套')],'短 T 配宽松工装裤，一身利落的 K-pop 街头感；外套只是热身用。','11/7 编舞课',[S('11/7','周六','17:00–18:30',"Tina's Dance Studios · 655 156th Ave SE, Bellevue",'Intermediate Choreography（Hip-hop 编舞 · Darina）')],None,wx='约 12°C · 可能小雨（33%）'),
       O('灰短 T + 粉色运动裤','粉 + 灰（粉色外套）',[('L-0044','上衣'),('M-0003','下装'),('M-0068','外套')],'灰色露腰短 T 压住粉色宽松运动裤，甜里带点酷；网眼外套很轻。','11/8 K-pop Tambourine',[S('11/8','周日','16:30–18:00',"Tina's Dance Studios · 655 156th Ave SE, Bellevue",'K-pop「Tambourine」')],None,wx='约 11–13°C · 零星小雨（18–42%）'),
       O('灰短背心 + 水洗蓝束脚裤','水洗蓝 + 灰（黑色臂套）',[('M-0212','上衣'),('M-0174','下装'),('L-0035','配件')],'做旧蓝束脚裤配灰色露腰背心，动作不受限；黑色臂套是唯一点缀。','11/7 编舞课、11/8 Tambourine（二选一都合适）',[S('11/7','周六','17:00–18:30',"Tina's Dance Studios · 655 156th Ave SE, Bellevue",'Intermediate Choreography（Hip-hop 编舞 · Darina）'),S('11/8','周日','16:30–18:00',"Tina's Dance Studios · 655 156th Ave SE, Bellevue",'K-pop「Tambourine」')],None,wx='11/7 约 12°C · 可能小雨（33%） ｜ 11/8 约 11–13°C · 零星小雨（18–42%）')]),
dict(k='jazz',label='Jazz Funk 课',ill='bunny_peek',flip=0,desc='韩系 Jazz Funk：贴身短上衣 + 宽松牛仔裤',
 opts=[O('白色露肩短上衣 + 黑色宽松牛仔裤 + 黑臂套','黑 + 白',[('L-0064','上衣'),('M-0108','下装'),('L-0035','配件')],'白色网眼短上衣配黑色宽松牛仔裤，黑白最利落；黑色臂套呼应裤子。','11/5 Power Jazz',[S('11/5','周四','19:00–20:30',"Tina's Dance Studios · 655 156th Ave SE, Bellevue",'Intermediate Power Jazz')],None,wx='约 9–10°C · 基本不下雨（10%）'),
       O('黑色网眼束腰 T + 浅蓝宽松牛仔裤 + 银色腰链','浅蓝 + 黑（银色腰链）',[('M-0095','上衣'),('L-0023','下装'),('L-0116','配件')],'贴身黑色束腰上衣配水洗浅蓝宽腿牛仔裤，银色腰链挂在低腰上，辣妹感足。','11/10 Coffee Dance Jazz Funk',[S('11/10','周二','19:10–20:40',"Coffee Dance · 12021 Northup Way Ste 202, Bellevue",'Jazz Funk「Canada Dry」（男歌手 groove）')],None,wx='约 8°C · 多云，可能小雨（63%）'),
       O('粉色 88 网眼上衣 + 深蓝宽腿牛仔裤 + 米色毛臂套','深蓝 + 粉（米色臂套）',[('M-0153','上衣'),('L-0065','下装'),('L-0127','配件')],'粉色短上衣配深蓝宽腿牛仔裤，甜里带酷；米色毛臂套是软一点的点缀。','11/5 Power Jazz、11/10 Jazz Funk（都合适）',[S('11/5','周四','19:00–20:30',"Tina's Dance Studios · 655 156th Ave SE, Bellevue",'Intermediate Power Jazz'),S('11/10','周二','19:10–20:40',"Coffee Dance · 12021 Northup Way Ste 202, Bellevue",'Jazz Funk「Canada Dry」（男歌手 groove）')],None,wx='11/5 约 9–10°C · 基本不下雨（10%） ｜ 11/10 约 8°C · 多云，可能小雨（63%）')]),
dict(k='hiphop',label='Hip-hop 课',ill='bunny_sleep',flip=0,desc='oversize 上衣 + 宽松裤，Old School Hiphop 轻松好动',
 opts=[O('黑色大号领衬衫 + 炭灰工装裤','黑 + 炭灰（黑色外套）',[('L-0017','上衣'),('M-0190','下装'),('M-0114','外套')],'oversize 衬衫加宽松工装裤，最经典的 Hip-hop 轮廓。','11/6 Old School Hiphop',[S('11/6','周五','18:00–19:30',"Tina's Dance Studios · 655 156th Ave SE, Bellevue",'Old School Hiphop（Beginner Plus）')],None,wx='约 9°C · 可能小雨（50%）',note='11/6 傍晚 Georgetown 户外排队的活动与 6 PM 的课时间冲突，二选一。'),
       O('白色大号 T + 灰色宽松运动裤','白 + 灰（粉色外套）',[('L-0122','上衣'),('M-0209','下装'),('M-0068','外套')],'oversize 白 T 配灰色宽运动裤，松松垮垮但很好动；粉色网眼外套当亮点。','11/6 Old School Hiphop',[S('11/6','周五','18:00–19:30',"Tina's Dance Studios · 655 156th Ave SE, Bellevue",'Old School Hiphop（Beginner Plus）')],None,wx='约 9°C · 可能小雨（50%）',note='11/6 傍晚 Georgetown 户外排队的活动与 6 PM 的课时间冲突，二选一。')]),
dict(k='heels',label='Heels 课',ill='bear_hanger',flip=0,desc='暂无课程，先备着：连体衣 / 紧身上衣 + 短裙或短裤',empty='暂无课程，先备着',
 opts=[O('黑色露背连体衣 + 黑色系带短裤 + 网袜','全黑',[('M-0183','连体衣'),('M-0150','下装'),('M-0096','配件')],'全黑 body-con：露背蕾丝连体衣配蕾丝系带微短裤，网袜增加层次。','Heels 课（暂无排课）',[],wx='',note='暂无课程，先备着。'),
       O('粉色蕾丝连体衣 + 黑色缠绕短裙','粉 + 黑',[('M-0159','连体衣'),('M-0193','下装'),('M-0203','配件')],'粉色蕾丝贴身，黑色缠绕短裙收住，蕾丝长袜让线条更长。','Heels 课（暂无排课）',[],wx='',note='暂无课程，先备着。'),
       O('白色蕾丝连体衣 + 灰短裤 + 白开衫','白 + 灰',[('M-0207','连体衣'),('M-0213','下装'),('L-0006','外套')],'白色交叉蕾丝配灰色系带短裤，整体轻盈；白色玫瑰开衫上课前后披着。','Heels 课（暂无排课）',[],wx='',note='暂无课程，先备着。')]),
dict(k='tech',label='科技聚会',ill='bear_laptop',flip=0,desc='室内社交，smart casual：上衣 + 下装，最多一件外套',
 opts=[O('深灰一字肩 + 黑色星星牛仔裤','深灰 + 黑',[('L-0051','上衣'),('L-0128','下装'),('M-0114','外套')],'深灰上衣配黑色牛仔裤，低调利落；黑外套随时脱。','11/3、11/10、11/17–18 晚间场',[S('11/3','周二','18:00','920 5th Ave','AI Tinkerers / Stripe 聚会'),S('11/10','周二','17:00','Capitol Hill','AI Agents Seattle'),S('11/17–18','周二/三','晚间','Bellevue / Expedia HQ','Databricks · LangChain')],'tech_1'),
       O('米色短针织 + 深蓝阔腿牛仔裤','米白 + 深蓝（白色开衫）',[('L-0041','上衣'),('L-0045','下装'),('L-0006','外套')],'米色针织配深蓝阔腿裤，休闲但干净；白色开衫柔和一点。','11/7 DevFest、11/9、11/12',[S('11/7','周六','9:00','SURF Incubator','DevFest Seattle'),S('11/9','周一','17:30','Bellevue 酒吧','AI & Analytics Over Ales'),S('11/12','周四','16:00','Tavern Hall · Bellevue Square','Open Lakehouse & AI')],'tech_2'),
       O('深绿一字肩 + 深棕宽松牛仔裤','绿 + 棕（浅绿开衫）',[('L-0056','上衣'),('L-0046','下装'),('L-0054','外套')],'深绿上衣配深棕裤子，大地色系很稳；浅绿开衫和上衣同色系。','11/6 线上 Show and Tell（只露上半身）',[S('11/6','周五','11:30','Teams 线上（只露上半身）','AI4Life Show and Tell')],'tech_3')]),
dict(k='culture',label='文化活动',ill='bunny_umbrella',flip=0,desc='户外排队、逛展、节日：上衣 + 下装，最多一件外套',
 opts=[O('蓝色毛衣 + 深棕宽松牛仔裤','蓝 + 棕（黑色外套）',[('L-0042','上衣'),('L-0046','下装'),('M-0114','外套')],'蓝毛衣配深棕裤，湿冷户外走一下午够暖；黑色外套挡风。','11/5 日本花园、11/6 Georgetown 鬼屋',[S('11/5','周四','12:00–16:00','Washington Park Arboretum（户外）','日本花园免费日'),S('11/6','周五','傍晚','Georgetown（户外排队）','Georgetown Morgue 鬼屋')],'culture_1'),
       O('浅蓝毛衣 + 粉花牛仔裤','浅蓝 + 粉（白色开衫）',[('L-0055','上衣'),('M-0090','下装'),('L-0006','外套')],'浅蓝配粉色花朵，馆里拍照很上镜；白色玫瑰开衫轻薄。','11/5 西雅图美术馆',[S('11/5','周四','白天','Seattle Art Museum（馆内）','亡灵节免费日')],'culture_2'),
       O('草莓背心 + 粉色运动裤','粉 + 白（草莓红点缀，绿色开衫）',[('M-0024','上衣'),('M-0003','下装'),('L-0054','外套')],'草莓红点缀的白背心配粉色运动裤，节日感；浅绿开衫像草莓叶子。','11/7 Diwali 节',[S('11/7','周六','12:00–17:00','Bellevue Square','Diwali 节')],'culture_3'),
       O('黑色毛领露肩 + 炭灰裙裤','黑 + 炭灰',[('L-0059','上衣'),('M-0188','下装'),('M-0114','外套')],'黑色毛领配炭灰裙裤，晚场的约会感；全身只有黑和灰。','11/20 Sumo + Sushi 晚场',[S('11/20','周五','晚间','Meydenbauer Center','Sumo + Sushi')],'culture_4')]),
dict(k='concert',label='演唱会',ill='bunny_dance',flip=1,desc='站席、排队、一晚上：上衣 + 下装，最多一件外套',
 opts=[O('白色 T + 浅蓝爱心牛仔裤','白 + 浅蓝（粉色外套）',[('M-0075','上衣'),('L-0126','下装'),('M-0068','外套')],'白 T 配浅蓝宽松牛仔裤，站一晚不勒；粉色网眼棒球外套可脱。','11/15 BOYNEXTDOOR',[S('11/15','周日','19:30（提前排队）','Showbox SoDo','BOYNEXTDOOR')],'concert_1'),
       O('白长袖 + 灰色翅膀运动裤','白 + 灰（黑色外套）',[('M-0065','上衣'),('M-0083','下装'),('M-0114','外套')],'白长袖配灰色运动裤，排队也能保暖；黑色涂层外套挡风雨。','11/15 排队备选、11/6 Georgetown 排队',[S('11/15','周日','排队','Showbox SoDo','BOYNEXTDOOR 备选'),S('11/6','周五','傍晚','Georgetown（户外排队）','Georgetown Morgue 鬼屋')],'concert_1')]),
]

# ---- dedupe overrides: every item id used exactly once across all outfits ----
NEW={
('kpop',1):('白短 T + 浅蓝条纹宽松短裤','白 + 浅蓝',[('M-0211','上衣'),('L-0007','下装')],'白色短 T 配浅蓝条纹宽松气球短裤，轻盈好动，室内练舞不闷。'),
('kpop',2):('黑星星短 T + 粉色运动裤','粉 + 黑',[('M-0067','上衣'),('M-0003','下装')],'黑色短 T 压住粉色宽松运动裤，甜里带酷。'),
('kpop',3):('灰短背心 + 白色数字宽松短裤','灰 + 白',[('M-0212','上衣'),('M-0093','下装')],'灰色露腰背心配白色宽松数字短裤，动作不受限，干净利落。'),
('jazz',1):('白色露肩短上衣 + 黑色宽松牛仔裤','黑 + 白',[('L-0064','上衣'),('M-0108','下装')],'白色网眼短上衣配黑色宽松牛仔裤，黑白最利落。'),
('jazz',2):('黑色网眼束腰 T + 浅蓝宽松牛仔裤','浅蓝 + 黑',[('M-0095','上衣'),('L-0023','下装')],'贴身黑色束腰上衣配水洗浅蓝宽腿牛仔裤，辣妹感足。'),
('jazz',3):('粉色 88 网眼上衣 + 深蓝宽腿牛仔裤','深蓝 + 粉',[('M-0153','上衣'),('L-0065','下装')],'粉色短上衣配深蓝宽腿牛仔裤，甜里带酷。'),
('choreo',1):('炭灰兔子 T + 黑白条纹宽腿短裤','炭灰 + 黑白条纹',[('M-0200','上衣'),('L-0131','下装')],'oversize 炭灰 T 配黑白条纹宽腿短裤，Hip-hop 编舞的松弛感。'),
('choreo',2):('藏蓝运动短 T + 灰色运动短裤','藏蓝 + 浅灰',[('M-0063','上衣'),('M-0104','下装')],'藏蓝球衣风短 T 配灰色宽松运动短裤，大幅度动作也不受限。'),
('hiphop',1):('黑色大号领衬衫 + 黑色星星宽松牛仔裤 + 黑色外套','全黑（黑色外套）',[('L-0017','上衣'),('L-0128','下装'),('M-0114','外套')],'oversize 衬衫加黑色星星宽松牛仔裤，最经典的 Hip-hop 轮廓。'),
('hiphop',2):('白色大号 T + 灰色宽松运动裤 + 粉色外套','白 + 灰（粉色外套）',[('L-0122','上衣'),('M-0209','下装'),('M-0068','外套')],'oversize 白 T 配灰色宽运动裤，松松垮垮但很好动；粉色网眼外套当亮点。'),
('heels',1):('黑色露背连体衣 + 黑色系带短裤','全黑',[('M-0183','连体衣'),('M-0150','下装')],'全黑 body-con：露背蕾丝连体衣配蕾丝系带微短裤。'),
('heels',2):('粉色蕾丝连体衣 + 黑色缠绕短裙','粉 + 黑',[('M-0159','连体衣'),('M-0193','下装')],'粉色蕾丝贴身，黑色缠绕短裙收住。'),
('heels',3):('白色蕾丝连体衣 + 灰短裤 + 白开衫','白 + 灰',[('M-0207','连体衣'),('M-0213','下装'),('L-0006','外套')],'白色交叉蕾丝配灰色系带短裤，整体轻盈；白色玫瑰开衫上课前后披着。'),
('tech',1):('深灰一字肩 + 浅蓝爱心牛仔裤','深灰 + 浅蓝',[('L-0051','上衣'),('L-0126','下装')],'深灰上衣配浅蓝宽松牛仔裤，低调干净。'),
('tech',2):('米色短针织 + 水洗蓝束脚裤','米白 + 水洗蓝',[('L-0041','上衣'),('M-0174','下装')],'米色针织配水洗蓝束脚裤，休闲但干净。'),
('tech',3):('深绿一字肩 + 深棕宽松牛仔裤 + 浅绿开衫','绿 + 棕（浅绿开衫）',[('L-0056','上衣'),('L-0046','下装'),('L-0054','外套')],'深绿上衣配深棕裤子，大地色系很稳；浅绿开衫和上衣同色系。'),
('culture',1):('蓝色毛衣 + 白色训练裤','蓝 + 白',[('L-0042','上衣'),('M-0185','下装')],'蓝毛衣配白色宽松训练裤，湿冷户外走一下午够暖。'),
('culture',2):('浅蓝毛衣 + 粉花牛仔裤','浅蓝 + 粉',[('L-0055','上衣'),('M-0090','下装')],'浅蓝配粉色花朵，馆里拍照很上镜。'),
('culture',3):('草莓背心 + 白色宽腿运动裤','白 + 草莓红',[('M-0024','上衣'),('L-0123','下装')],'草莓红点缀的白背心配白色宽腿运动裤，节日感。'),
('culture',4):('黑色毛领露肩 + 炭灰裙裤','黑 + 炭灰',[('L-0059','上衣'),('M-0188','下装')],'黑色毛领配炭灰裙裤，晚场的约会感；全身只有黑和灰。'),
('concert',1):('白色 T + 深蓝点点束脚裤','白 + 深蓝',[('M-0075','上衣'),('M-0012','下装')],'白 T 配深蓝宽松束脚裤，站一晚不勒。'),
('concert',2):('米色长袖 + 炭灰工装裤','米 + 炭灰',[('L-0050','上衣'),('M-0190','下装')],'米色薄长袖配炭灰宽松工装裤，排队也能活动自如。'),
}

# ---- sessions / groups ----
_ks=S('11/8','周日','16:30–18:00',"Tina's Dance Studios · 655 156th Ave SE, Bellevue",'K-pop「Tambourine」')
_cs=S('11/7','周六','17:00–18:30',"Tina's Dance Studios · 655 156th Ave SE, Bellevue",'Intermediate Choreography（Hip-hop 编舞 · Darina）')
_pj=S('11/5','周四','19:00–20:30',"Tina's Dance Studios · 655 156th Ave SE, Bellevue",'Intermediate Power Jazz')
_cf=S('11/10','周二','19:10–20:40','Coffee Dance · 12021 Northup Way Ste 202, Bellevue','Jazz Funk「Canada Dry」（男歌手 groove）')
_dj=S('11/7','周六','19:30–21:00','PopRox Capitol Hill · 1429 12th Ave, Seattle','Doja Cat Night「Just Us」· Jazz Funk 中级 · 大师课')
DJN='11/7 编舞课 5–6:30 PM 在 Bellevue，7:30 PM 要赶到 Capitol Hill（1429 12th Ave）——衔接很紧，要跨湖。'
WXD={'7e':'约 12°C · 晚间可能小雨（32%）','5':'约 9°C · 基本不下雨（5%）','6':'约 10°C · 可能小雨（66%）','7':'约 13°C · 可能小雨（32%）','8':'约 11–12°C · 基本不下雨（9–23%）','10':'约 11°C · 可能小雨（55%）','12':'约 12°C · 可能小雨（37%）','13':'约 10°C · 可能小雨（55%）'}
for g in G:
    if g['k']=='kpop':
        g['desc']='宽松、酷、好活动：短上衣 + 宽松运动裤 / 短裤'
        for o in g['opts']: o['sess']=[_ks]; o['wx']=WXD['8']; o['fit']='11/8 K-pop Tambourine'
    if g['k']=='jazz':
        _m={1:([_dj,_cf],'11/7 Doja Cat Night 大师课、11/10 Canada Dry（都合适）',WXD['7e']+' ｜ 11/10 '+WXD['10'],DJN),
            2:([_dj],'11/7 Doja Cat Night 大师课（辣妹感）',WXD['7e'],DJN),
            3:([_cf],'11/10 Coffee Dance Canada Dry（groove）',WXD['10'],'')}
        for i,o in enumerate(g['opts'],1):
            o['sess'],o['fit'],o['wx'],o['note']=_m[i]
            if i==1: o['wx']='11/7 约 12°C·雨 32% ｜ 11/10 约 11°C·雨 55%'
CH=dict(k='choreo',label='编舞课',ill='bunny_peek',flip=1,desc='编舞课（Hip-hop 编舞，Darina）：宽松、好动，T 恤 + 宽松短裤',opts=[],note='')
PJ=dict(k='powerjazz',label='Power Jazz 课',ill='bunny_dance',flip=1,desc='Power Jazz：贴身短上衣 + 宽松裤 / 牛仔裤，有力量感',note='',
 opts=[O('白色镂空背心 + 深蓝宽腿牛仔裤','深蓝 + 白',[('M-0094','上衣'),('L-0045','下装')],'白色贴身镂空背心配深蓝复古宽腿牛仔裤，线条清爽、动作有力。','11/5 Power Jazz',[_pj],None,wx=WXD['5']),
       O('粉色珍珠肩带背心 + 灰色翅膀运动裤','灰 + 粉',[('M-0066','上衣'),('M-0083','下装')],'粉色贴身短背心配灰色宽松翅膀运动裤，甜里带力量感。','11/5 Power Jazz',[_pj],None,wx=WXD['5'])])
_ch=[O('x','x',[('M-0200','上衣'),('L-0131','下装')],'x','11/7 Intermediate Choreography',[_cs],None,wx=WXD['7']),O('x','x',[('M-0063','上衣'),('M-0104','下装')],'x','11/7 Intermediate Choreography',[_cs],None,wx=WXD['7'])]
CH['opts']=_ch
G.append(CH); G.append(PJ)
_order=['powerjazz','hiphop','choreo','kpop','jazz','heels','tech','culture','concert']
G.sort(key=lambda g:_order.index(g['k']))

# ---- 11/4 schedule: one dated card per class session where a group has several dates ----
_T="Tina's Dance Studios · 655 156th Ave SE, Bellevue"
_hh6=S('11/6','周五','18:00–19:30',_T,'Old School Hiphop（Beginner Plus）')
_hh13=S('11/13','周五','18:00–19:30',_T,'Old School Hiphop（未报名）')
_pj12=S('11/12','周四','19:00–20:30',_T,'Power Jazz（未报名）')
_lx=S('11/6','周五','19:30–21:00',_T,'Choreography by Lexi（编舞）')
for g in G:
    if g['k']=='powerjazz':
        g['opts'][0].update(sess=[_pj],fit='11/5 Power Jazz',wx=WXD['5'],note='')
        g['opts'][1].update(sess=[_pj12],fit='11/12 Power Jazz（还没报名）',wx=WXD['12'],note='11/12 这节还没报名，想去记得先订。')
    if g['k']=='hiphop':
        g['opts'][0].update(sess=[_hh6],fit='11/6 Old School Hiphop',wx=WXD['6'],note='下课 7:30 紧接着 Lexi 编舞课，同一间教室，衔接很紧。')
        g['opts'][1].update(sess=[_hh13],fit='11/13 Old School Hiphop（还没报名）',wx=WXD['13'],note='11/13 还没报名；同晚 WildLanterns 开幕（4–9 PM，Woodland Park Zoo），想去的话二选一。')
    if g['k']=='choreo':
        g['desc']='编舞课（Hip-hop 编舞：Darina / Lexi）：宽松、好动，T 恤 + 宽松短裤'
        g['opts'][0].update(sess=[_cs],fit='11/7 Intermediate Choreography（Darina）',wx=WXD['7'],note='')
        g['opts'][1].update(sess=[_lx],fit='11/6 Choreography by Lexi',wx=WXD['6'],note='紧接 6–7:30 PM Old School Hiphop，同一间教室，衔接很紧。')
for g in G:
    for i,o in enumerate(g['opts'],1):
        if (g['k'],i) in NEW:
            t,p,its,r=NEW[(g['k'],i)]
            o.update(title=t,pal=p,items=[it(a,b) for a,b in its],reason=r)
for g in G:
    for i,o in enumerate(g['opts'],1): o['id']=f"{g['k']}_{i}"; o['n']=i
g_notes={'jazz':'时间冲突：11/10 Canada Dry（Coffee Dance 7:10 PM）可能与 AI Agents Seattle（5–8 PM Capitol Hill）冲突。11/7 Doja Cat Night「Just Us」在 PopRox Capitol Hill，紧接 5–6:30 PM 的编舞课，要跨湖。','choreo':'11/6 Lexi 编舞课紧接 Hip-hop，同一间教室，衔接很紧。11/7 编舞课 5 PM 与 Diwali 节（12–17 点）衔接很紧；课后 7:30 PM 还有 Capitol Hill 的 Just Us，要跨湖。','hiphop':'11/6 6 PM 与 Georgetown 傍晚户外活动冲突，二选一；下课紧接 Lexi 编舞课。11/13 这节还没报名。','powerjazz':'11/12 这节还没报名。'}
for g in G: g['note']=g_notes.get(g['k'],'')

JACKETS={'M-0114','M-0068','L-0006','L-0054'}
# uniqueness check
import collections
_c=collections.Counter(x['id'] for g in G for o in g['opts'] for x in o['items'])
_d={k:v for k,v in _c.items() if v>1}
assert not _d,('DUPLICATE ITEMS',_d)
for g in G:
    _p=[o['pal'].split('（')[0] for o in g['opts']]
    assert len(set(_p))==len(_p),('same palette in group',g['k'],_p)
    for o in g['opts']:
        _ids=[x['id'] for x in o['items']]
        _j=[i for i in _ids if i in JACKETS]
        assert len(_j)<=1,(o['id'],'two jackets')
        assert len(_ids)==(3 if _j else 2),(o['id'],'item count',len(_ids),_j)
        for x in o['items']: assert OK[x['id']]['category'] in ('top','bottom','bodysuit','outerwear'),(o['id'],x['id'],OK[x['id']]['category'])
assert len([i for i in _c if i in JACKETS])<=4
print('UNIQUENESS OK:',sum(_c.values()),'items,',len(_c),'unique, no duplicates')

# ---- write last_recommended into inventory.json / inventory.csv (only after uniqueness assert passed) ----
import csv,datetime
_used=set(_c)
_today='2026-11-04'
_inv=json.load(open('inventory.json'))
for r in _inv:
    r['last_recommended']=_today if r['id'] in _used else ''
assert {r['id'] for r in _inv if r['last_recommended']}==_used
json.dump(_inv,open('inventory.json','w'),ensure_ascii=False,indent=1)
_cols=list(_inv[0].keys())
with open('inventory.csv','w',newline='',encoding='utf-8') as _f:
    _w=csv.DictWriter(_f,fieldnames=_cols); _w.writeheader(); [_w.writerow(r) for r in _inv]
print('last_recommended written for',len(_used),'items')
# verify images reachable
import urllib.request
bad=[]
for g in G:
    for o in g['opts']:
        for x in o['items']:
            r=subprocess.run(['curl','-sIL','-m','20','-A','Mozilla/5.0','-o','/dev/null','-w','%{http_code}',x['i']],capture_output=True,text=True).stdout
            if r!='200': bad.append((o['id'],x['id'],x['n'],r))
print('bad images',bad)
json.dump(G,open('_types.json','w'),ensure_ascii=False,indent=1)
print({g['k']:len(g['opts']) for g in G},sum(len(g['opts']) for g in G))
