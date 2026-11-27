# -*- coding: utf-8 -*-
import json,sys
sys.path.insert(0,'/workspace/wardrobe')
from events_data import OK,I,SL
def item(sl,n,label=None):
    x=OK[I(n)]
    return dict(s=sl,sl=label or SL[sl],n=x['product_name'],c=x['color'],i=x['image_url'],u=x['product_url'] if x['store']=='Musinsa' else '',w=1 if x['status'].startswith('ordered') else 0,id=x['id'])
NEW={
 'heels_1':dict(items=[item('i','HAND LOOP BODYSUIT, BLACK','上衣'),item('b','Black Rose scarf wrap skort'),item('l','lovely ribbon fishnet black'),item('o','Cropped Shrug Hoodie - Melange'),item('a','Triple Layer Waist Chain IL529')],
   miss=['高跟舞鞋 / 爵士舞鞋'],wx='约 10–13°C · 夜间小雨（NWS 60%）',reason='黑色连体衣 + 缠绕短裙，外面叠蕾丝网袜与腰链，开衫披着随时脱；整体是干净利落的 Heels 造型，鞋要靠新买的高跟舞鞋补齐。'),
 'heels_2':dict(items=[item('i','Etta Check Bodysuit (Vintage Charcoal)','上衣'),item('b','Lace-Up Mini Skirt Pants (Charcoal)'),item('l','Silhouette Glow Stockings Gray'),item('o','MATIN KIM LOGO COATING JUMPER'),item('a','Triple Layer Waist Chain IL529')],
   miss=['高跟舞鞋 / 爵士舞鞋'],wx='约 10–13°C · 夜间小雨',reason='格纹连体衣 + 炭灰裙裤 + 灰丝袜，全身深灰系更显线条；涂层夹克挡雨，进教室前脱掉。'),
 'hiphop_1':dict(items=[item('t','YOUHEE VINTAGE GRAPHIC JERSEY T-SHIRT WHITE'),item('b','Belted Two-Pocket Cutline Oversized Pants (Charcoal)'),item('o','MATIN KIM LOGO COATING JUMPER'),item('s','Rusk Strap Slouched Boots_Brown'),item('a','YOUHEE LETTERING TRUCKER CAP BLUE'),item('g','YOUHEE SHOPPER BAG SILVER')],
   miss=['街舞感运动鞋'],wx='雨天备注：外套是涂层面料，可挡小雨',reason='白色复古球衣 T + 炭灰口袋工装裤，是最经典的街舞（Hip-hop）轮廓；蓝色卡车帽和银色购物包把整身提亮。'),
 'hiphop_2':dict(items=[item('t','Oversized Graphic Collared Shirt IC503'),item('b','Alessa Washed Wide-Fit Baggy Jeans CU505'),item('o','MESH BASEBALL JACKET PINK'),item('s','Betty Boop Chunky Platform Mary Jane Shoes_Black'),item('a','Pixel art ball cap (black)'),item('a','Triple Layer Waist Chain IL529')],
   miss=['街舞感运动鞋'],wx='干燥天气更合适（网眼外套不防雨）',reason='黑色大号领衬衫 + 水洗蓝宽腿牛仔裤，粉色网眼棒球外套是亮点；像素黑帽配腰链，街头感足又好动。'),
}
json.dump(NEW,open('/workspace/wardrobe/_newopts.json','w'),ensure_ascii=False,indent=1)
