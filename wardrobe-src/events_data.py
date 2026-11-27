# -*- coding: utf-8 -*-
import json
OK = {x['id']: x for x in json.load(open('/tmp/ok.json'))}
BYNAME = {}
for x in OK.values():
    BYNAME.setdefault(x['product_name'], []).append(x['id'])
def I(name):
    ids = BYNAME[name]
    return ids[0]

SL = {'t':' top','i':' layering top','b':' bottoms','o':' outer layer','s':' everyday shoes','l':' socks/tights','a':' accessories','g':'bag'}
# item = (slot, product_name)
E = []
def ev(**k): E.append(k)

MISS_DANCE = ' dry  clean indoor dance shoes'
MISS_HEEL = ' heels dance shoes / jazz dance shoes'
MISS_RUN = ' you can run in   sneakers'
MISS_RAIN = ' waterproof boots'
MISS_COMFY = ' comfortable enough to stand in all night sneakers'

ev(id='e1', date='11/3', dow=' Tue', time='18:00–21:00', win=(18,21), kind='meetup',
   name='AI Tinkerers Dev Tools Track(pending approval)/ Stripe Developer Meetup 18–20',
   place='Seattle  ·  920 5th Ave(indoor)',
   items=[('t','Lucky Girl One-Shoulder Long Sleeve Top CG529'),('b','Belted Two-Pocket Cutline Oversized Pants (Charcoal)'),
          ('o','Fluffy Hood Jacket BLACK'),('s','Betty Boop Chunky Platform Mary Jane Shoes_Black'),('a','Halo Pearl Cross Necklace IL529')],
   miss=[], reason=' dark gray top  with  charcoal pants, a sharp all-over look   smart casual, pearl necklace mention bright; evening about  6–8°C, short fleece outerwear enough warm  again  good  take off. ')
ev(id='e2', date='11/4', dow=' Wed', time='18:00–19:00', win=(18,19), kind='class',
   name='Jazz Funk int/adv', place='PopRox Capitol Hill',
   items=[('t','Lettering Hooded Slim-Fit Long Sleeve Top (lvory)'),('b','OVERLAP SCRIPT SWEATPANTS_GREY'),
          ('o','MATIN KIM LOGO COATING JUMPER'),('s','Rusk Strap Slouched Boots_Brown'),('a','CHESHIRE BEANIE / BLACK')],
   miss=[MISS_DANCE], reason=' long-sleeve even hat top + loose sweatpants  good  send  power; below light rain,  use coated thin jacket block rain, into the studio  take off drop. ')
ev(id='e3', date='11/5', dow=' Thu', time='12:00–16:00', win=(12,16), kind='culture',
   name='Seattle Japanese Garden free day', place='Washington Park Arboretum(outdoor  step  ok)',
   items=[('t','Faux Fur V-Neck Sweater OD21'),('b','Chan Vintage Baggy Jeans CS517'),
          ('o','Champagne Fur Jacket PINK'),('s','Rusk Strap Slouched Boots_Brown'),('a','Soft Knitted Flower Beanie CY520')],
   miss=[MISS_RAIN], reason=' sweater + thick jeans + fleece outerwear + ear protection small  hat, warm enough for a damp, cold afternoon outside; boots  is  thick toothed sole swipe,  but  not protect water, encounter rain  please avoid open  water pit. ')
ev(id='e4', date='11/5', dow=' Thu', time=' Daytime(indoors, time   hall side is authoritative)', win=(11,16), kind='culture',
   name='Seattle Art Museum  ·  Día de los Muertos free day', place='Seattle Art Museum(indoor)',
   items=[('t','Fuzzy Off-Shoulder Knit Top ID510'),('b','FLOWER PATTERN DENIM PANTS PINK'),
          ('o','Sheer Rose Bolero Cardigan CL508'),('s','Betty Boop Chunky Platform Mary Jane Shoes_Black'),('a','FLOWER PEARL CHOCKER PINK')],
   miss=[], reason=' light blue sweater + pink flowers jeans, photographs well in the gallery;  same  days  already  go  Japanese Garden  then directly along use  floral  garden set,  enter  hall  take off outerwear and you’re done. ')
ev(id='e5', date='11/5', dow=' Thu', time='19:00–20:30', win=(19,20.5), kind='class',
   name='Intermediate Power Jazz(regular class)', place="Tina’s Dance Studios Bellevue",
   items=[('t','GRAPHIC TRACK JERSEY SMOKING T-SHIRT NAVY'),('b','Star Angel Wings Track Pants - Grey'),
          ('o','Cropped Shrug Hoodie - Melange'),('s','Rusk Strap Slouched Boots_Brown'),('l','Balletcore Sheer Leg Warmers IU509')],
   miss=[MISS_DANCE], reason='Power Jazz  need  large move work, navy athletic T + gray sweatpants + leg warmers protect small  leg; Early evening light rain, short even hat outerwear hot  body  use. ')
ev(id='e6', date='11/6', dow=' Fri', time='11:30–13:00', win=(11.5,13), kind='meetup',
   name='AI4Life Show and Tell', place=' Teams, online (upper body only)',
   items=[('t','Boatneck Off-Shoulder Long Sleeve CL525'),('b','Snake Bermuda Sweat Pants - Gray'),
          ('o','Fuzzy Knit Cardigan CS526'),('a','Flower Lace Headband IM528')],
   miss=[], reason=' mirror head  in only  on  half  body: dark green off-shoulder + light green  fleece cardigan  very  on mirror, below  side  wear comfortable gray athletic  hundred admire large  pants, reside home no need to shoes. ')
ev(id='e7', date='11/6', dow=' Fri', time=' Early evening(recommended  put at 20:30 class of before)', win=(18,20.5), kind='culture',
   name=' Georgetown Morgue haunted house(outdoor queue)', place=' Georgetown (outdoor queue)',
   items=[('t','YOUHEE GRAPHIC LONG SLEEVE WHITE'),('b','Angel Vintage Sweatpants (BABY PINK) F25QD819'),
          ('o','Fluffy Hood Jacket BLACK'),('s','Betty Boop Chunky Platform Mary Jane Shoes_Black'),('a','Delilah Cat-Ear Faux Fur Beanie CO521')],
   miss=[MISS_RUN], reason=' queue blow night  style, long-sleeve + sweatpants + fleece outerwear + cat-ear hat,  again  warm  again  good  run;  if below rain   outerwear switch to coated jacket. the same night 8:30 also class, bring a change of clothes for class. ')
ev(id='e8', date='11/6', dow=' Fri', time='20:30–21:30', win=(20.5,21.5), kind='class',
   name='K-Pop Advanced', place='PopRox U-District',
   items=[('t','VINTAGE STAR TEE BLACK'),('b','damage stud jogger pt -washed blue'),
          ('o','MATIN KIM LOGO COATING JUMPER'),('s','Rusk Strap Slouched Boots_Brown'),('a','Pom Pom Logo Jacquard Beanie (Blue)')],
   miss=[MISS_DANCE], reason=' black T +  make  vintage blue tapered pants, K-pop  sharp feel;  night  in about  9°C  has  light rain, jacket + blue a pom-pom hat to stay warm on the way home. ')

# 11/7 plan card
ev(id='e9', date='11/7', dow=' Sat', time=' all day(9:00–21:00  many  event)', win=(9,21), kind='plan',
   name=' Sat  one  looks base layer +  swap  pack', place='SURF Incubator → PopRox Capitol Hill → Bellevue → PopRox Capitol Hill',
   items=[('t','HAND LOOP BODYSUIT, BLACK'),('b','Fold-Over Wide Sweatpants - Melange'),
          ('o','MATIN KIM LOGO COATING JUMPER'),('s','Betty Boop Chunky Platform Mary Jane Shoes_Black'),('g','LETTERING BIG BAG BLACK')],
   miss=[MISS_DANCE+'(all day 3 festival  class)', MISS_HEEL+'(Doja Cat  night)'],
   reason=' black romper + heather gray loose sweatpants: DevFest  sit  one  days comfortable outfit, K-pop  and  Choreography class ready to dance in; pack your change of clothes in a large bag, no need to go home in between. jacket blocks wind and rain, add a short hoodie during warmup outerwear. ',
   swaps=[
     dict(time='9:00–16:00', name='DevFest Seattle', place='SURF Incubator(all day, comfortable)',
          chg=' base layer as-is; noon 12:00  before  after  if  need  rush K-pop  then mention before  leave  event, Diwali and it s time conflict, pick one of three. ', items=[], miss=[]),
     dict(time='12:00–17:00', name=' Diwali', place='Bellevue Square(indoor business event)',
          chg='  romper switch to strawberry red tank,  with tomato red baseball hat, holiday colors are more on-theme;  its remaining base layer  not change. ',
          items=[('t','FRUITY TANK TOP (STRAWBERRY)'),('a','LOVE BALL CAP')], miss=[]),
     dict(time='12:30–14:00', name='K-Pop int/adv', place='PopRox Capitol Hill',
          chg=' no need to  swap:  take off drop jacket,  wear  on Cropped Shrug Hoodie hot  body. ',
          items=[('o','Cropped Shrug Hoodie - Melange')], miss=[MISS_DANCE]),
     dict(time='17:00–18:30', name='Intermediate Choreography(regular class)', place="Tina’s Bellevue",
          chg=' romper  outer  plus  one  items white off-shoulder T, hot   easy to take off; base layer pants  not change. ',
          items=[('t','ROLA CAT FRIENDS OFF SHOULDER T-SHIRT WHITE')], miss=[MISS_DANCE]),
     dict(time='19:30–21:00', name="Doja Cat Night 'Just Us'", place='PopRox Capitol Hill',
          chg=' only  swap bottoms  and  leg  part: romper keep , sweatpants switch to black wrap mini skirt,  plus lace fishnets and waist chain. Choreography class 18:30 end  to Capitol Hill class starts only  about  1  hours, at car  on or teach room  in  swap. ',
          items=[('b','Black Rose scarf wrap skort'),('l','lovely ribbon fishnet black'),('a','Triple Layer Waist Chain IL529')], miss=[MISS_HEEL]),
     dict(time=' evening', name=' Georgetown Morgue haunted house', place='Georgetown',
          chg=' and Doja Cat  night conflict, recommended  put at Fri(see 11/6). ', items=[], miss=[]),
   ])

ev(id='e10', date='11/8', dow=' Sun', time='13:30–14:30 / 16:30–18:00', win=(13.5,18), kind='classgroup',
   name='K-Pop Advanced + K-pop Tambourine( same   two classes class)', place='PopRox U-District 13:30  ·  Tina\'s Bellevue 16:30',
   items=[('t','RORABBIT FRIENDS T-SHIRT CHARCOAL'),('t','MAISON DE ROLA EMBROIDERY DOT T-SHIRT BLACK'),('b','CUT-OUT DOUBLE WAIST SWEAT PANTS_BLACK'),
          ('o','MATIN KIM LOGO COATING JUMPER'),('s','Rusk Strap Slouched Boots_Brown'),('a','MESSAGE GLOSSY BALL CAP PINK')],
   tlabels={0:' top  ·  No. one class 13:30', 1:' top  ·  No. two  festival 16:30'},
   miss=[MISS_DANCE, MISS_RAIN], reason=' all day below rain: black sweatpants  not  afraid splash water, two classes class  each swap one piece T shirt; coated jacket + pink baseball hat block rain, hat brim proper  good covers the face. ')

ev(id='e11', date='11/9', dow=' Mon', time='17:30–19:30', win=(17.5,19.5), kind='meetup',
   name='AI & Analytics Over Ales', place='Bellevue bar(casual)',
   items=[('t','Cropped Knit Top BU302'),('b','Vintage Washed Wide Leg Jeans CO323'),
          ('o','Fuzzy Knit Cardigan CS526'),('s','Rusk Strap Slouched Boots_Brown'),('a','Blair Baroque Necklace IL522')],
   miss=[], note=' and 18:30   U-District Jazz Funk time conflict(Bellevue ↔ U-District  about  25–30  minutes), pick one of the two. ',
   reason=' light beige short knit + navy wide-leg denim, indoor bar light  loose no need to  power; light green  fleece cardigan warm, necklace as the only one  bright  tap. ')
ev(id='e12', date='11/9', dow=' Mon', time='18:30–19:30', win=(18.5,19.5), kind='class',
   name='Jazz Funk', place='PopRox U-District',
   items=[('t','Embroidered Net Raglan Knit (IVORY) F25QB090'),('b','Op. 08 SWEET FAMILY BALLOON SWEAT PANTS DIRTY WHITE'),
          ('o','Champagne Fur Jacket PINK'),('s','Betty Boop Chunky Platform Mary Jane Shoes_Black'),('l','furry leg warmer - beige')],
   miss=[MISS_DANCE], reason=' ivory white knit + dirty white loose pants, an all-cream look; fleece leg warmers warm  again  has  jazz funk   flavor way, pink  fleece outerwear commute use. ')
ev(id='e13', date='11/10', dow=' Tue', time='17:00–20:00', win=(17,20), kind='meetup',
   name='AI Agents Seattle  ·  Foundations', place='Capitol Hill',
   items=[('t','Oversized Graphic Collared Shirt IC503'),('b','Sohee Angel Wing Print Wide-Leg Jeans IG508'),
          ('o','Fluffy Hood Jacket BLACK'),('s','Rusk Strap Slouched Boots_Brown'),('g','YOUHEE SHOPPER BAG SILVER')],
   miss=[], note=' and 19:10   Bellevue Jazz Funk conflict, pick one of the two. ',
   reason=' black collar shirt + navy wide-leg denim, tech gathering  in  dry  clean  not deliberately; evening about  8–10°C, fleece outerwear + silver shopping bag  collect tail. ')
ev(id='e14', date='11/10', dow=' Tue', time='19:10–20:40', win=(19.17,20.67), kind='class',
   name="Jazz Funk 'Canada Dry'", place='Coffee Dance Bellevue',
   items=[('t','Etta Check Bodysuit (Vintage Charcoal)'),('b','Double Rib Pintuck Training Pants (White)'),
          ('o','Fluffy Hood Jacket BLACK'),('s','Betty Boop Chunky Platform Mary Jane Shoes_Black'),('a','Cool Arm Warmer CM27')],
   miss=[MISS_DANCE], reason=' plaid romper + white sweatpants, clear lines  good see move work; black arm sleeves warm, and it also adds a little layering. ')
ev(id='e15', date='11/11', dow=' Wed', time='18:00–19:00', win=(18,19), kind='class',
   name='Jazz Funk int/adv', place='PopRox Capitol Hill',
   items=[('t','CRYING BABY SMOKE TOP (NAVY)'),('b','Graphic Print Wide Leg Sweatpants IS509'),
          ('o','Cropped Shrug Hoodie - Melange'),('s','Betty Boop Chunky Platform Mary Jane Shoes_Black'),('a','Fleece Headband BS-A2012A301')],
   miss=[MISS_DANCE], reason=' saved teal top + white wide-leg sweatpants, dry  clean fresh and clean; dry weather, hot  body  short outerwear  and  fleece hair tie  then enough. ')
ev(id='e16', date='11/12', dow=' Thu', time='16:00–18:30', win=(16,18.5), kind='meetup',
   name='Open Lakehouse & AI Meetup', place='Tavern Hall  ·  Bellevue Square(indoor)',
   items=[('t','Off-Shoulder Suede Corset Blouse CJ512'),('b','Hopeful Summer pants Navy'),
          ('o','MATIN KIM LOGO COATING JUMPER'),('s','Betty Boop Chunky Platform Mary Jane Shoes_Black'),('g','Rubber Motor Big Bag')],
   miss=[], reason=' beige suede leather  feel off-shoulder top + navy pants, meal  hall gathering a bit dressier; thin jacket block Early evening  cool style,  large  bag  pack  electric brain. ')
ev(id='e17', date='11/15', dow=' Sun', time='19:30(arrive early to queue)', win=(18.5,23), kind='concert',
   name='BOYNEXTDOOR', place='Showbox SoDo(standing room,  long time)',
   items=[('t','CRYING BABY TEE (WHITE)'),('o','MESH BASEBALL JACKET PINK'),('o','MATIN KIM LOGO COATING JUMPER'),
          ('b','Zane Heart Patch Low-Rise Baggy Jeans CS514'),('s','Rusk Strap Slouched Boots_Brown'),('g','STRIPE STRAP SHOULDER BAG / SKYBLUE')],
   tlabels={2:' most outer layer'}, miss=[MISS_COMFY, MISS_RAIN],
   reason=' white T + pink mesh baseball shirt + coated jacket, three layers easy to take off; loose jeans comfortable enough to stand in all night; below rain  days  first  wear jacket,  small crossbody bag keeps your hands free. ')
ev(id='e18', date='11/17', dow=' Tue', time=' Evening(time wait confirm  confirm)', win=(18,20.5), kind='meetup',
   name='Databricks Meetup', place='Bellevue',
   items=[('t','Graphic Oversized Sheer Long Sleeve Top CS530'),('i','CARLSON CAMI TOP (WHITE)'),('b','Alessa Washed Wide-Fit Baggy Jeans CU505'),
          ('o','Fluffy Hood Jacket BLACK'),('s','Rusk Strap Slouched Boots_Brown'),('a','Jenny Rose Ribbon Choker (Black)')],
   miss=[], reason=' sheer long-sleeve  in  layer white slip, casual with a bit of design; blue loose jeans  pair with boots, evening about  8–9°C fleece outerwear warm. ')
ev(id='e19', date='11/18', dow=' Wed', time=' Evening(time wait confirm  confirm)', win=(18,20.5), kind='meetup',
   name='LangChain Meetup', place='Expedia HQ(indoor)',
   items=[('t','Boatneck Off-Shoulder Long Sleeve CL525'),('b','Ezekiel Tinted Star Patch Baggy Jeans CS518'),
          ('o','Champagne Fur Jacket PINK'),('s','Rusk Strap Slouched Boots_Brown'),('a','Remy Vintage Star Newsboy Cap IG521')],
   miss=[], reason=' dark green off-shoulder  with  black star jeans, pink  fleece outerwear add a little softness to the whole look; light blue the newsboy cap is the only accent. ')
ev(id='e20', date='11/20', dow=' Fri', time=' Evening(11/20–22, 11/28  event  times)', win=(18,21), kind='culture',
   name='Sumo + Sushi', place='Meydenbauer Center(indoor evening show)',
   items=[('t','Faux Fur Off-Shoulder Long Sleeve Top CJ515'),('b','Lace-Up Mini Skirt Pants (Charcoal)'),('l','Silhouette Glow Stockings Gray'),
          ('o','Champagne Fur Jacket PINK'),('s','Rusk Strap Slouched Boots_Brown'),('a','Sheer Polka Dot Scarf CU520')],
   miss=[], reason=' black fur collar off-shoulder + charcoal mini skort + gray tights, evening show date-night feel; black wave tap  thin scarf + pink  fleece outerwear + boots block 11   evening  style. ')

# weather text by date (rain desc: (day, night))
RAIN = {
 '11/3':(' cloudy, dry',' sunny, dry'),
 '11/4':(' noon after on light rain(NWS 80%)',' light rain(NWS 93%)'),
 '11/5':(' cloudy, idol has  light rain(26%)',' light rain(78%)'),
 '11/6':(' light rain(78%)',' light rain at night gradually stop (30%)'),
 '11/7':(' shade, light rain possible(38%)',' light rain(60%)'),
 '11/8':(' light rain(58%), all day  a bit  wet',' light rain at night(33%)'),
 '11/9':(' cloudy, light rain possible(57%)',' cloudy, light rain possible(57%)'),
 '11/10':(' cloudy, little to no rain',' cloudy, little to no rain'),
 '11/11':(' cloudy, little to no rain',' cloudy, little to no rain'),
 '11/12':(' cloudy, little to no rain',' cloudy, little to no rain'),
 '11/15':(' below rain ( about  4.6 mm, 58%)',' below rain ( about  4.6 mm, 58%)'),
 '11/17':(' cloudy,  several at no  rain',' cloudy,  several at no  rain'),
}
