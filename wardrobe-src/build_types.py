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
diw=[s for s in e9['swaps'] if s['name']==' Diwali'][0]
diw_items=[diw['items'][0],e9['items'][1],diw['items'][1],e9['items'][3]]
for a,l in zip(diw_items,[' top',' bottoms',' accessories',' everyday shoes']): a['sl']=l
G=[
dict(k='kpop',label=' K-pop class',ill='bunny_dance',flip=0,desc=' needs to look sharp, a durable sporty feel: T shirt + tapered pants, a light jacket on top that you can take off',
 sessions=[S('11/6',' Fri','20:30','PopRox U-District','K-Pop Advanced'),S('11/7',' Sat','12:30','PopRox Capitol Hill','K-Pop int/adv'),S('11/8',' Sun','13:30','PopRox U-District','K-Pop Advanced'),S('11/8',' Sun','16:30',"Tina’s Bellevue",'K-pop Tambourine')],
 opts=[fromev('e8',' black T + distressed blue tapered pants','11/6 K-Pop Advanced(20:30, light rain at night)'),
       fromev('e10',' two classes on a rainy day: swap one piece T is enough','11/8 two classes K-pop(13:30 U-District + 16:30 Bellevue, all day below rain)'),
       fromev('e9',' Sat an all-day base look(romper + sweatpants)','11/7 K-pop int/adv(12:30); the same day DevFest / Choreography class / Doja Cat can also be worn as-is at night',note=' pack your change of clothes in a large bag, no need to go home in between. Diwali and K-pop 12:30 time conflict, pick one of three. ',wx=' about  10–15°C  ·  shade, light rain possible(38%)',reason=' black romper + heather gray loose sweatpants, K-pop ready to dance in; jacket blocks wind and rain, take it off during warmup, plus a short hoodie outerwear. ')]),
dict(k='jazz',label=' Jazz class',ill='bunny_peek',flip=0,desc='Jazz Funk / Power Jazz / choreography: clear lines, you can move with power, use leg warmers and sleeves as layers',
 sessions=[S('11/4',' Wed','18:00','PopRox Capitol Hill','Jazz Funk int/adv'),S('11/5',' Thu','19:00',"Tina’s Bellevue",'Power Jazz'),S('11/7',' Sat','17:00',"Tina’s Bellevue",' choreography'),S('11/9',' Mon','18:30','PopRox U-District','Jazz Funk'),S('11/10',' Tue','19:10','Coffee Dance Bellevue',"Jazz Funk 'Canada Dry'"),S('11/11',' Wed','18:00','PopRox Capitol Hill','Jazz Funk int/adv')],
 opts=[fromev('e14',' plaid romper + white sweatpants(sleek)','11/10 Jazz Funk Canada Dry; 11/4, 11/11 Capitol Hill   Jazz Funk  also good for'),
       fromev('e12',' an all-cream look + knit leg warmers','11/9 Jazz Funk; if you want something a little softer Jazz Funk all work'),
       fromev('e5',' navy athletic T + star sweatpants + leg warmers(Power Jazz)','11/5 Power Jazz; 11/7 Choreography class you can use the same approach')],
 note=' time conflict: 11/9 U-District Jazz Funk 18:30 and AI & Analytics Over Ales conflict; 11/10 Canada Dry and AI Agents Seattle conflict;  each pick one of the two. '),
dict(k='heels',label=' Heels class',ill='bear_hanger',flip=0,desc='Doja Cat Night: black romper + wrap mini skirt + fishnets, layer something on top that you can take off cardigan',
 sessions=[S('11/7',' Sat','19:30','PopRox Capitol Hill',"Doja Cat Night 'Just Us'")],
 opts=[fromnew('heels_1',' black romper + wrap mini skirt + lace fishnets','11/7 Doja Cat Night(Choreography class 18:30 end change afterward)'),
       fromnew('heels_2',' plaid romper + charcoal skort + gray tights','11/7 Doja Cat Night(alternate)',model=False)]),
dict(k='hiphop',label=' Hip-hop class',ill='bunny_sleep',flip=0,desc=' No class scheduled; kept as a backup: below side shows two looks street vibe outfit, all from what she already has wardrobe',
 sessions=[],empty=' No class scheduled; kept as a backup',
 opts=[fromnew('hiphop_1',' white jersey T + cargo pants + trucker cap',' Hip-hop class (none scheduled)',note=' No class scheduled; kept as a backup. '),
       fromnew('hiphop_2',' oversized-collar shirt + washed wide-leg jeans + baseball outerwear',' Hip-hop class (none scheduled)',note=' No class scheduled; kept as a backup. ')]),
dict(k='tech',label=' Tech meetup',ill='bear_laptop',flip=0,desc=' indoor social, smart casual, comfortable without too much effort',
 sessions=[S('11/3',' Tue','18:00','920 5th Ave','AI Tinkerers / Stripe'),S('11/6',' Fri','11:30','Teams online','AI4Life'),S('11/7',' Sat','9:00','SURF Incubator','DevFest Seattle'),S('11/9',' Mon','17:30','Bellevue bar','AI & Analytics'),S('11/10',' Tue','17:00','Capitol Hill','AI Agents Seattle'),S('11/12',' Thu','16:00','Tavern Hall Bellevue Square','Open Lakehouse'),S('11/17',' Tue',' Evening','Bellevue','Databricks'),S('11/18',' Wed',' Evening','Expedia HQ','LangChain')],
 opts=[fromev('e1',' dark gray top + charcoal pants + pearl necklace(cold evenings)','11/3 Stripe gathering, 11/10, 11/17, 11/18 Evening event also good for'),
       fromev('e16',' beige off-shoulder + navy pants(a bit dressier)','11/12 Open Lakehouse; bar / restaurant-style gathering(11/9)'),
       fromev('e6',' online upper body only: off-shoulder +  fleece cardigan','11/6 AI4Life Show and Tell(Teams online)')],
 note='11/7 DevFest all day, wear it as-is Sat base layer(K-pop class options 3). '),
dict(k='culture',label=' Culture event',ill='bunny_umbrella',flip=0,desc=' outdoor queue, walk the exhibits, festival:  first see weather,  then see how long you’ll be standing',
 sessions=[S('11/5',' Thu','12:00–16:00','Washington Park Arboretum',' Japanese Garden free day'),S('11/5',' Thu',' indoors','Seattle Art Museum',' Día de los Muertos free day'),S('11/6',' Fri',' Early evening',' Georgetown (outdoor queue)',' Georgetown Morgue haunted house →  same concert options 2'),S('11/7',' Sat','12:00–17:00','Bellevue Square',' Diwali'),S('11/20',' Fri',' Evening','Meydenbauer Center','Sumo + Sushi')],
 opts=[fromev('e3',' sweater + thick jeans + fleece outerwear(damp and cold outdoor)','11/5 Japanese Garden'),
       fromev('e4',' pink floral jeans + rose cardigan(indoors photos)','11/5 Seattle Art Museum'),
       dict(id='',title=' strawberry red tank + red baseball hat (holiday colors)',fit='11/7 Diwali',m='sw_diwali',items=diw_items,miss=[],wx=diw['wx'],reason=' strawberry red tank  with tomato red baseball hat, holiday colors are more on-theme; bottom below keep the heather gray sweatpants  and  Mary Janes. ',note=''),
       fromev('e20',' black fur collar off-shoulder + charcoal skort(evening show)','11/20 Sumo + Sushi evening show',model=False)]),
dict(k='concert',label=' concert',ill='bunny_dance',flip=1,desc=' standing room, queue, one evening: multi-layer, can be taken off, keeps your hands free',
 sessions=[S('11/15',' Sun','19:30(arrive early to queue)','Showbox SoDo','BOYNEXTDOOR')],
 opts=[fromev('e17',' white T + pink mesh baseball shirt + coated jacket(three layers)','11/15 BOYNEXTDOOR standing room'),
       fromev('e7',' long-sleeve + sweatpants + fleece outerwear + cat-ear hat(queue warmer version)','11/15 queue colder at the time alternate; is also 11/6 Georgetown haunted house outdoor queue how it’s worn')]),
]
for g in G:
    for i,o in enumerate(g['opts'],1): o['id']=f"{g['k']}_{i}"; o['n']=i

SESS={
'kpop_1':[S('11/6',' Fri','20:30','PopRox U-District','K-Pop Advanced')],
'kpop_2':[S('11/8',' Sun','13:30','PopRox U-District','K-Pop Advanced'),S('11/8',' Sun','16:30',"Tina’s Bellevue",'K-pop Tambourine')],
'kpop_3':[S('11/7',' Sat','12:30','PopRox Capitol Hill','K-Pop int/adv'),S('11/7',' Sat','9:00','SURF Incubator','DevFest( same  one  looks  wear  one all day)')],
'jazz_1':[S('11/4',' Wed','18:00','PopRox Capitol Hill','Jazz Funk int/adv'),S('11/10',' Tue','19:10','Coffee Dance Bellevue',"Jazz Funk 'Canada Dry'"),S('11/11',' Wed','18:00','PopRox Capitol Hill','Jazz Funk int/adv')],
'jazz_2':[S('11/9',' Mon','18:30','PopRox U-District','Jazz Funk')],
'jazz_3':[S('11/5',' Thu','19:00',"Tina’s Bellevue",'Intermediate Power Jazz'),S('11/7',' Sat','17:00',"Tina’s Bellevue",'Intermediate Choreography')],
'heels_1':[S('11/7',' Sat','19:30','PopRox Capitol Hill',"Doja Cat Night 'Just Us'")],
'heels_2':[S('11/7',' Sat','19:30','PopRox Capitol Hill',"Doja Cat Night 'Just Us'(alternate)")],
'hiphop_1':[],'hiphop_2':[],
'tech_1':[S('11/3',' Tue','18:00','920 5th Ave','AI Tinkerers / Stripe gathering'),S('11/10',' Tue','17:00','Capitol Hill','AI Agents Seattle'),S('11/17–18',' Tue/Wed',' Evening','Bellevue / Expedia HQ','Databricks  ·  LangChain')],
'tech_2':[S('11/12',' Thu','16:00','Tavern Hall  ·  Bellevue Square','Open Lakehouse & AI'),S('11/9',' Mon','17:30','Bellevue bar','AI & Analytics Over Ales')],
'tech_3':[S('11/6',' Fri','11:30',' Teams, online (upper body only)','AI4Life Show and Tell')],
'culture_1':[S('11/5',' Thu','12:00–16:00','Washington Park Arboretum(outdoor)',' Japanese Garden free day')],
'culture_2':[S('11/5',' Thu',' Daytime','Seattle Art Museum(indoors)',' Día de los Muertos free day')],
'culture_3':[S('11/7',' Sat','12:00–17:00','Bellevue Square',' Diwali')],
'culture_4':[S('11/20',' Fri',' Evening','Meydenbauer Center','Sumo + Sushi')],
'concert_1':[S('11/15',' Sun','19:30(arrive early to queue)','Showbox SoDo','BOYNEXTDOOR')],
'concert_2':[S('11/6',' Fri',' Early evening',' Georgetown (outdoor queue)',' Georgetown Morgue haunted house'),S('11/15',' Sun',' queue','Showbox SoDo','BOYNEXTDOOR alternate')],
}
for g in G:
    for o in g['opts']: o['sess']=SESS[o['id']]
json.dump(G,open('_types.json','w'),ensure_ascii=False,indent=1)
print({g['k']:len(g['opts']) for g in G},sum(len(g['opts']) for g in G))
