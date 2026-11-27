# -*- coding: utf-8 -*-
import json,sys
sys.path.insert(0,'/workspace/wardrobe')
from events_data import OK,I,SL
def item(sl,n,label=None):
    x=OK[I(n)]
    return dict(s=sl,sl=label or SL[sl],n=x['product_name'],c=x['color'],i=x['image_url'],u=x['product_url'] if x['store']=='Musinsa' else '',w=1 if x['status'].startswith('ordered') else 0,id=x['id'])
NEW={
 'heels_1':dict(items=[item('i','HAND LOOP BODYSUIT, BLACK',' top'),item('b','Black Rose scarf wrap skort'),item('l','lovely ribbon fishnet black'),item('o','Cropped Shrug Hoodie - Melange'),item('a','Triple Layer Waist Chain IL529')],
   miss=[' heels dance shoes / jazz dance shoes'],wx=' about  10–13°C  ·  light rain at night(NWS 60%)',reason=' black romper + wrap mini skirt,  outer  side  layer lace fishnets and waist chain, cardigan drape  easy to take off; the overall look is clean and sharp Heels look, shoes  need against new  buy   heels dance shoes  fill in neat. '),
 'heels_2':dict(items=[item('i','Etta Check Bodysuit (Vintage Charcoal)',' top'),item('b','Lace-Up Mini Skirt Pants (Charcoal)'),item('l','Silhouette Glow Stockings Gray'),item('o','MATIN KIM LOGO COATING JUMPER'),item('a','Triple Layer Waist Chain IL529')],
   miss=[' heels dance shoes / jazz dance shoes'],wx=' about  10–13°C  ·  light rain at night',reason=' plaid romper + charcoal skort + gray tights, full body dark gray  system  more  show  line  items; coated jacket block rain, into the studio  before  take off drop. '),
 'hiphop_1':dict(items=[item('t','YOUHEE VINTAGE GRAPHIC JERSEY T-SHIRT WHITE'),item('b','Belted Two-Pocket Cutline Oversized Pants (Charcoal)'),item('o','MATIN KIM LOGO COATING JUMPER'),item('s','Rusk Strap Slouched Boots_Brown'),item('a','YOUHEE LETTERING TRUCKER CAP BLUE'),item('g','YOUHEE SHOPPER BAG SILVER')],
   miss=[' street-style sneakers'],wx=' rain  days notes: outerwear  is  coated  side material,  can block light rain',reason=' white vintage ball top T + charcoal pockets cargo pants,  is  the most classic street  dance (Hip-hop)silhouette; blue a trucker cap and silver shopper bag brighten the whole look. '),
 'hiphop_2':dict(items=[item('t','Oversized Graphic Collared Shirt IC503'),item('b','Alessa Washed Wide-Fit Baggy Jeans CU505'),item('o','MESH BASEBALL JACKET PINK'),item('s','Betty Boop Chunky Platform Mary Jane Shoes_Black'),item('a','Pixel art ball cap (black)'),item('a','Triple Layer Waist Chain IL529')],
   miss=[' street-style sneakers'],wx=' dry weather  more suitable(mesh outerwear  not protect rain)',reason=' black oversized-collar shirt + washed blue wide-leg jeans, pink mesh baseball outerwear  is  bright  tap; pixels black  hat with waist chain, street vibe enough again easy to move in. '),
}
json.dump(NEW,open('/workspace/wardrobe/_newopts.json','w'),ensure_ascii=False,indent=1)
