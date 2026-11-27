# -*- coding: utf-8 -*-
import json
OK = {x['id']: x for x in json.load(open('/tmp/ok.json'))}
BYNAME = {}
for x in OK.values():
    BYNAME.setdefault(x['product_name'], []).append(x['id'])
def I(name):
    ids = BYNAME[name]
    return ids[0]

SL = {'t':'上衣','i':'内搭','b':'下装','o':'外层','s':'通勤鞋','l':'袜/腿部','a':'配饰','g':'包'}
# item = (slot, product_name)
E = []
def ev(**k): E.append(k)

MISS_DANCE = '干净室内舞鞋'
MISS_HEEL = '高跟舞鞋 / 爵士舞鞋'
MISS_RUN = '可奔跑的运动鞋'
MISS_RAIN = '防水靴'
MISS_COMFY = '站一整晚也舒服的运动鞋'

ev(id='e1', date='11/3', dow='周二', time='18:00–21:00', win=(18,21), kind='meetup',
   name='AI Tinkerers Dev Tools Track（待审批）/ Stripe Developer Meetup 18–20',
   place='Seattle · 920 5th Ave（室内）',
   items=[('t','Lucky Girl One-Shoulder Long Sleeve Top CG529'),('b','Belted Two-Pocket Cutline Oversized Pants (Charcoal)'),
          ('o','Fluffy Hood Jacket BLACK'),('s','Betty Boop Chunky Platform Mary Jane Shoes_Black'),('a','Halo Pearl Cross Necklace IL529')],
   miss=[], reason='深灰上衣配炭灰裤，一身利落的 smart casual，珍珠项链提亮；晚上约 6–8°C，短款毛绒外套够暖又好脱。')
ev(id='e2', date='11/4', dow='周三', time='18:00–19:00', win=(18,19), kind='class',
   name='Jazz Funk int/adv', place='PopRox Capitol Hill',
   items=[('t','Lettering Hooded Slim-Fit Long Sleeve Top (lvory)'),('b','OVERLAP SCRIPT SWEATPANTS_GREY'),
          ('o','MATIN KIM LOGO COATING JUMPER'),('s','Rusk Strap Slouched Boots_Brown'),('a','CHESHIRE BEANIE / BLACK')],
   miss=[MISS_DANCE], reason='长袖连帽上衣 + 宽松运动裤好发力；下小雨，用涂层薄夹克挡雨，进教室脱掉。')
ev(id='e3', date='11/5', dow='周四', time='12:00–16:00', win=(12,16), kind='culture',
   name='Seattle Japanese Garden 免费日', place='Washington Park Arboretum（户外步行）',
   items=[('t','Faux Fur V-Neck Sweater OD21'),('b','Chan Vintage Baggy Jeans CS517'),
          ('o','Champagne Fur Jacket PINK'),('s','Rusk Strap Slouched Boots_Brown'),('a','Soft Knitted Flower Beanie CY520')],
   miss=[MISS_RAIN], reason='毛衣 + 厚牛仔裤 + 毛绒外套 + 护耳小帽，湿冷户外走一下午够暖；靴子是厚齿底防滑，但不防水，遇雨请避开水坑。')
ev(id='e4', date='11/5', dow='周四', time='白天（馆内，时间以馆方为准）', win=(11,16), kind='culture',
   name='Seattle Art Museum · Día de los Muertos 免费日', place='Seattle Art Museum（室内）',
   items=[('t','Fuzzy Off-Shoulder Knit Top ID510'),('b','FLOWER PATTERN DENIM PANTS PINK'),
          ('o','Sheer Rose Bolero Cardigan CL508'),('s','Betty Boop Chunky Platform Mary Jane Shoes_Black'),('a','FLOWER PEARL CHOCKER PINK')],
   miss=[], reason='浅蓝毛衣 + 粉色花朵牛仔裤，馆里拍照很上镜；同天已去日本花园就直接沿用花园套装，进馆脱外套即可。')
ev(id='e5', date='11/5', dow='周四', time='19:00–20:30', win=(19,20.5), kind='class',
   name='Intermediate Power Jazz（常规课）', place="Tina's Dance Studios Bellevue",
   items=[('t','GRAPHIC TRACK JERSEY SMOKING T-SHIRT NAVY'),('b','Star Angel Wings Track Pants - Grey'),
          ('o','Cropped Shrug Hoodie - Melange'),('s','Rusk Strap Slouched Boots_Brown'),('l','Balletcore Sheer Leg Warmers IU509')],
   miss=[MISS_DANCE], reason='Power Jazz 要大动作，藏青运动 T + 灰色运动裤 + 腿套保护小腿；傍晚小雨，短款连帽外套热身用。')
ev(id='e6', date='11/6', dow='周五', time='11:30–13:00', win=(11.5,13), kind='meetup',
   name='AI4Life Show and Tell', place='Teams 线上（只露上半身）',
   items=[('t','Boatneck Off-Shoulder Long Sleeve CL525'),('b','Snake Bermuda Sweat Pants - Gray'),
          ('o','Fuzzy Knit Cardigan CS526'),('a','Flower Lace Headband IM528')],
   miss=[], reason='镜头里只有上半身：深绿一字肩 + 浅绿毛开衫很上镜，下面穿舒服的灰色运动百慕大裤，居家不用鞋。')
ev(id='e7', date='11/6', dow='周五', time='傍晚（建议放在 20:30 的课之前）', win=(18,20.5), kind='culture',
   name='Georgetown Morgue 鬼屋（户外排队）', place='Georgetown（户外排队）',
   items=[('t','YOUHEE GRAPHIC LONG SLEEVE WHITE'),('b','Angel Vintage Sweatpants (BABY PINK) F25QD819'),
          ('o','Fluffy Hood Jacket BLACK'),('s','Betty Boop Chunky Platform Mary Jane Shoes_Black'),('a','Delilah Cat-Ear Faux Fur Beanie CO521')],
   miss=[MISS_RUN], reason='排队吹夜风，长袖 + 运动裤 + 毛绒外套 + 猫耳帽，又暖又好跑；若下雨把外套换成涂层夹克。同晚 8:30 还有课，需带课上的换洗衣物。')
ev(id='e8', date='11/6', dow='周五', time='20:30–21:30', win=(20.5,21.5), kind='class',
   name='K-Pop Advanced', place='PopRox U-District',
   items=[('t','VINTAGE STAR TEE BLACK'),('b','damage stud jogger pt -washed blue'),
          ('o','MATIN KIM LOGO COATING JUMPER'),('s','Rusk Strap Slouched Boots_Brown'),('a','Pom Pom Logo Jacquard Beanie (Blue)')],
   miss=[MISS_DANCE], reason='黑 T + 做旧蓝色束脚裤，K-pop 的利落感；夜里约 9°C 有小雨，夹克 + 蓝色毛球帽回家路上保暖。')

# 11/7 plan card
ev(id='e9', date='11/7', dow='周六', time='全天（9:00–21:00 多场）', win=(9,21), kind='plan',
   name='周六一套底搭 + 换装', place='SURF Incubator → PopRox Capitol Hill → Bellevue → PopRox Capitol Hill',
   items=[('t','HAND LOOP BODYSUIT, BLACK'),('b','Fold-Over Wide Sweatpants - Melange'),
          ('o','MATIN KIM LOGO COATING JUMPER'),('s','Betty Boop Chunky Platform Mary Jane Shoes_Black'),('g','LETTERING BIG BAG BLACK')],
   miss=[MISS_DANCE+'（全天 3 节课）', MISS_HEEL+'（Doja Cat 夜）'],
   reason='黑色连体衣 + 麻灰宽松运动裤：DevFest 坐一天舒服，K-pop 和编舞课直接能跳；大包里装好换装件，一路不用回家。夹克挡风雨，热身时再加短款连帽外套。',
   swaps=[
     dict(time='9:00–16:00', name='DevFest Seattle', place='SURF Incubator（全天，舒适）',
          chg='底搭原样；中午 12:00 前后若要赶 K-pop 就提前离场，Diwali 与它们时间冲突，三选一。', items=[], miss=[]),
     dict(time='12:00–17:00', name='Diwali 节', place='Bellevue Square（室内商场）',
          chg='把连体衣换成草莓红背心，配番茄红棒球帽，节日色更应景；其余底搭不变。',
          items=[('t','FRUITY TANK TOP (STRAWBERRY)'),('a','LOVE BALL CAP')], miss=[]),
     dict(time='12:30–14:00', name='K-Pop int/adv', place='PopRox Capitol Hill',
          chg='不用换：脱掉夹克，穿上 Cropped Shrug Hoodie 热身。',
          items=[('o','Cropped Shrug Hoodie - Melange')], miss=[MISS_DANCE]),
     dict(time='17:00–18:30', name='Intermediate Choreography（常规课）', place="Tina's Bellevue",
          chg='连体衣外加一件白色露肩 T，热了随时脱；底搭裤子不变。',
          items=[('t','ROLA CAT FRIENDS OFF SHOULDER T-SHIRT WHITE')], miss=[MISS_DANCE]),
     dict(time='19:30–21:00', name="Doja Cat Night 'Just Us'", place='PopRox Capitol Hill',
          chg='只换下装和腿部：连体衣留着，运动裤换成黑色缠绕短裙，加蕾丝网袜与腰链。编舞课 18:30 结束到 Capitol Hill 开课只有约 1 小时，在车上或教室里换。',
          items=[('b','Black Rose scarf wrap skort'),('l','lovely ribbon fishnet black'),('a','Triple Layer Waist Chain IL529')], miss=[MISS_HEEL]),
     dict(time='晚上', name='Georgetown Morgue 鬼屋', place='Georgetown',
          chg='与 Doja Cat 夜冲突，建议放在周五（见 11/6）。', items=[], miss=[]),
   ])

ev(id='e10', date='11/8', dow='周日', time='13:30–14:30 / 16:30–18:00', win=(13.5,18), kind='classgroup',
   name='K-Pop Advanced + K-pop Tambourine（同日两节课）', place='PopRox U-District 13:30 · Tina\'s Bellevue 16:30',
   items=[('t','RORABBIT FRIENDS T-SHIRT CHARCOAL'),('t','MAISON DE ROLA EMBROIDERY DOT T-SHIRT BLACK'),('b','CUT-OUT DOUBLE WAIST SWEAT PANTS_BLACK'),
          ('o','MATIN KIM LOGO COATING JUMPER'),('s','Rusk Strap Slouched Boots_Brown'),('a','MESSAGE GLOSSY BALL CAP PINK')],
   tlabels={0:'上衣 · 第一节 13:30', 1:'上衣 · 第二节 16:30'},
   miss=[MISS_DANCE, MISS_RAIN], reason='全天下雨：黑色运动裤不怕溅水，两节课各换一件 T 恤；涂层夹克 + 粉色棒球帽挡雨，帽檐正好遮脸。')

ev(id='e11', date='11/9', dow='周一', time='17:30–19:30', win=(17.5,19.5), kind='meetup',
   name='AI & Analytics Over Ales', place='Bellevue 酒吧（休闲）',
   items=[('t','Cropped Knit Top BU302'),('b','Vintage Washed Wide Leg Jeans CO323'),
          ('o','Fuzzy Knit Cardigan CS526'),('s','Rusk Strap Slouched Boots_Brown'),('a','Blair Baroque Necklace IL522')],
   miss=[], note='与 18:30 的 U-District Jazz Funk 时间冲突（Bellevue ↔ U-District 约 25–30 分钟），二选一。',
   reason='浅米短针织 + 深蓝阔腿牛仔，室内酒吧轻松不用力；浅绿毛开衫保暖，项链当唯一亮点。')
ev(id='e12', date='11/9', dow='周一', time='18:30–19:30', win=(18.5,19.5), kind='class',
   name='Jazz Funk', place='PopRox U-District',
   items=[('t','Embroidered Net Raglan Knit (IVORY) F25QB090'),('b','Op. 08 SWEET FAMILY BALLOON SWEAT PANTS DIRTY WHITE'),
          ('o','Champagne Fur Jacket PINK'),('s','Betty Boop Chunky Platform Mary Jane Shoes_Black'),('l','furry leg warmer - beige')],
   miss=[MISS_DANCE], reason='象牙白针织 + 脏白宽松裤，整身奶油色；毛绒腿套保暖又有 jazz funk 的味道，粉色毛外套通勤用。')
ev(id='e13', date='11/10', dow='周二', time='17:00–20:00', win=(17,20), kind='meetup',
   name='AI Agents Seattle · Foundations', place='Capitol Hill',
   items=[('t','Oversized Graphic Collared Shirt IC503'),('b','Sohee Angel Wing Print Wide-Leg Jeans IG508'),
          ('o','Fluffy Hood Jacket BLACK'),('s','Rusk Strap Slouched Boots_Brown'),('g','YOUHEE SHOPPER BAG SILVER')],
   miss=[], note='与 19:10 的 Bellevue Jazz Funk 冲突，二选一。',
   reason='黑色领衬衫 + 深蓝阔腿牛仔，技术聚会里干净不刻意；晚上约 8–10°C，毛绒外套 + 银色购物包收尾。')
ev(id='e14', date='11/10', dow='周二', time='19:10–20:40', win=(19.17,20.67), kind='class',
   name="Jazz Funk 'Canada Dry'", place='Coffee Dance Bellevue',
   items=[('t','Etta Check Bodysuit (Vintage Charcoal)'),('b','Double Rib Pintuck Training Pants (White)'),
          ('o','Fluffy Hood Jacket BLACK'),('s','Betty Boop Chunky Platform Mary Jane Shoes_Black'),('a','Cool Arm Warmer CM27')],
   miss=[MISS_DANCE], reason='格纹连体衣 + 白色训练裤，线条清楚好看动作；黑色臂套保暖，也让整身有点层次。')
ev(id='e15', date='11/11', dow='周三', time='18:00–19:00', win=(18,19), kind='class',
   name='Jazz Funk int/adv', place='PopRox Capitol Hill',
   items=[('t','CRYING BABY SMOKE TOP (NAVY)'),('b','Graphic Print Wide Leg Sweatpants IS509'),
          ('o','Cropped Shrug Hoodie - Melange'),('s','Betty Boop Chunky Platform Mary Jane Shoes_Black'),('a','Fleece Headband BS-A2012A301')],
   miss=[MISS_DANCE], reason='藏青上衣 + 白色宽腿运动裤，干净清爽；干燥天气，热身短外套和抓绒发带就够。')
ev(id='e16', date='11/12', dow='周四', time='16:00–18:30', win=(16,18.5), kind='meetup',
   name='Open Lakehouse & AI Meetup', place='Tavern Hall · Bellevue Square（室内）',
   items=[('t','Off-Shoulder Suede Corset Blouse CJ512'),('b','Hopeful Summer pants Navy'),
          ('o','MATIN KIM LOGO COATING JUMPER'),('s','Betty Boop Chunky Platform Mary Jane Shoes_Black'),('g','Rubber Motor Big Bag')],
   miss=[], reason='米色麂皮感露肩上衣 + 藏青裤，餐厅聚会略精致；薄夹克挡傍晚的凉风，大包装电脑。')
ev(id='e17', date='11/15', dow='周日', time='19:30（提前排队）', win=(18.5,23), kind='concert',
   name='BOYNEXTDOOR', place='Showbox SoDo（站席，长时间）',
   items=[('t','CRYING BABY TEE (WHITE)'),('o','MESH BASEBALL JACKET PINK'),('o','MATIN KIM LOGO COATING JUMPER'),
          ('b','Zane Heart Patch Low-Rise Baggy Jeans CS514'),('s','Rusk Strap Slouched Boots_Brown'),('g','STRIPE STRAP SHOULDER BAG / SKYBLUE')],
   tlabels={2:'最外层'}, miss=[MISS_COMFY, MISS_RAIN],
   reason='白 T + 粉色网眼棒球衫 + 涂层夹克，三层随时脱；宽松牛仔裤站一晚不勒；下雨天先穿夹克，小斜挎包解放双手。')
ev(id='e18', date='11/17', dow='周二', time='晚间（时间待确认）', win=(18,20.5), kind='meetup',
   name='Databricks Meetup', place='Bellevue',
   items=[('t','Graphic Oversized Sheer Long Sleeve Top CS530'),('i','CARLSON CAMI TOP (WHITE)'),('b','Alessa Washed Wide-Fit Baggy Jeans CU505'),
          ('o','Fluffy Hood Jacket BLACK'),('s','Rusk Strap Slouched Boots_Brown'),('a','Jenny Rose Ribbon Choker (Black)')],
   miss=[], reason='透视长袖里叠白色吊带，休闲又有点设计感；蓝色宽松牛仔裤搭靴子，晚上约 8–9°C 毛绒外套保暖。')
ev(id='e19', date='11/18', dow='周三', time='晚间（时间待确认）', win=(18,20.5), kind='meetup',
   name='LangChain Meetup', place='Expedia HQ（室内）',
   items=[('t','Boatneck Off-Shoulder Long Sleeve CL525'),('b','Ezekiel Tinted Star Patch Baggy Jeans CS518'),
          ('o','Champagne Fur Jacket PINK'),('s','Rusk Strap Slouched Boots_Brown'),('a','Remy Vintage Star Newsboy Cap IG521')],
   miss=[], reason='深绿一字肩配黑色星星牛仔裤，粉色毛外套给整身加点柔软感；浅蓝报童帽是唯一的亮点。')
ev(id='e20', date='11/20', dow='周五', time='晚间（11/20–22、11/28 场次）', win=(18,21), kind='culture',
   name='Sumo + Sushi', place='Meydenbauer Center（室内晚场）',
   items=[('t','Faux Fur Off-Shoulder Long Sleeve Top CJ515'),('b','Lace-Up Mini Skirt Pants (Charcoal)'),('l','Silhouette Glow Stockings Gray'),
          ('o','Champagne Fur Jacket PINK'),('s','Rusk Strap Slouched Boots_Brown'),('a','Sheer Polka Dot Scarf CU520')],
   miss=[], reason='黑色毛领露肩 + 炭灰迷你裙裤 + 灰色丝袜，晚场约会感；黑色波点薄围巾 + 粉色毛外套 + 靴子抵挡 11 月晚风。')

# weather text by date (rain desc: (day, night))
RAIN = {
 '11/3':('多云，干燥','晴，干燥'),
 '11/4':('午后起小雨（NWS 80%）','小雨（NWS 93%）'),
 '11/5':('多云，偶有小雨（26%）','小雨（78%）'),
 '11/6':('小雨（78%）','夜间小雨渐停（30%）'),
 '11/7':('阴，可能小雨（38%）','小雨（60%）'),
 '11/8':('小雨（58%），整天偏湿','夜间小雨（33%）'),
 '11/9':('多云，可能小雨（57%）','多云，可能小雨（57%）'),
 '11/10':('多云，基本不下雨','多云，基本不下雨'),
 '11/11':('多云，基本不下雨','多云，基本不下雨'),
 '11/12':('多云，基本不下雨','多云，基本不下雨'),
 '11/15':('下雨（约 4.6 mm，58%）','下雨（约 4.6 mm，58%）'),
 '11/17':('多云，几乎无雨','多云，几乎无雨'),
}
