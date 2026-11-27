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
dict(k='kpop',label=' K-pop class',ill='bunny_dance',flip=0,desc=' loose, cool, and easy to move in: short top + loose sweatpants, add at most one layer accessories',
 opts=[O(' white short T + charcoal pockets cargo pants',' charcoal + white (black jacket)',[('M-0211',' top'),('M-0190',' bottoms'),('M-0114',' outerwear')],' short T  with  loose cargo pants, a sharp all-over look   K-pop street vibe; outerwear just for warming up. ','11/7 Choreography class',[S('11/7',' Sat','17:00–18:30',"Tina’s Dance Studios  ·  655 156th Ave SE, Bellevue",'Intermediate Choreography(Hip-hop choreography  ·  Darina)')],None,wx=' about  12°C  ·  light rain possible(33%)'),
       O(' gray short T + pink sweatpants',' pink + gray (pink jacket)',[('L-0044',' top'),('M-0003',' bottoms'),('M-0068',' outerwear')],' gray cropped short T anchors pink loose sweatpants, sweet with a little edge; mesh outerwear very light. ','11/8 K-pop Tambourine',[S('11/8',' Sun','16:30–18:00',"Tina’s Dance Studios  ·  655 156th Ave SE, Bellevue",'K-pop"Tambourine"')],None,wx=' about  11–13°C  ·  scattered light rain(18–42%)'),
       O(' gray short tank + washed-blue joggers',' washed blue + gray (black arm sleeves)',[('M-0212',' top'),('M-0174',' bottoms'),('L-0035',' accessories')],' distressed blue tapered pants with  gray cropped tank, does not restrict movement; black arm sleeves is the only accent. ','11/7 Choreography class, 11/8 Tambourine(pick one of the two works for both)',[S('11/7',' Sat','17:00–18:30',"Tina’s Dance Studios  ·  655 156th Ave SE, Bellevue",'Intermediate Choreography(Hip-hop choreography  ·  Darina)'),S('11/8',' Sun','16:30–18:00',"Tina’s Dance Studios  ·  655 156th Ave SE, Bellevue",'K-pop"Tambourine"')],None,wx='11/7  about  12°C  ·  light rain possible(33%) ｜ 11/8  about  11–13°C  ·  scattered light rain(18–42%)')]),
dict(k='jazz',label=' Jazz Funk class',ill='bunny_peek',flip=0,desc=' Korean Jazz Funk: fitted short top + loose jeans',
 opts=[O(' white off-shoulder short top + black loose jeans + black arm sleeves',' black + white',[('L-0064',' top'),('M-0108',' bottoms'),('L-0035',' accessories')],' white mesh short top  with  black loose jeans, black and white is the sharpest; black arm sleeves echoes pants. ','11/5 Power Jazz',[S('11/5',' Thu','19:00–20:30',"Tina’s Dance Studios  ·  655 156th Ave SE, Bellevue",'Intermediate Power Jazz')],None,wx=' about  9–10°C  ·  little to no rain(10%)'),
       O(' black mesh cinched-waist T + light blue loose jeans + a silver waist chain',' light blue + black (a silver waist chain)',[('M-0095',' top'),('L-0023',' bottoms'),('L-0116',' accessories')],' fitted black cinched-waist top  with washed light blue wide-leg jeans, a silver waist chain hanging at on a low waist, plenty of spicy energy. ','11/10 Coffee Dance Jazz Funk',[S('11/10',' Tue','19:10–20:40',"Coffee Dance  ·  12021 Northup Way Ste 202, Bellevue",'Jazz Funk"Canada Dry"(male artist groove)')],None,wx=' about  8°C  ·  cloudy, light rain possible(63%)'),
       O(' pink 88 mesh top + navy wide-leg jeans + beige  fleece arm sleeves',' navy + pink (beige arm sleeves)',[('M-0153',' top'),('L-0065',' bottoms'),('L-0127',' accessories')],' pink short top  with  navy wide-leg jeans, sweet with a cool edge; beige  fleece arm sleeves a slightly softer accent. ','11/5 Power Jazz, 11/10 Jazz Funk(works for both)',[S('11/5',' Thu','19:00–20:30',"Tina’s Dance Studios  ·  655 156th Ave SE, Bellevue",'Intermediate Power Jazz'),S('11/10',' Tue','19:10–20:40',"Coffee Dance  ·  12021 Northup Way Ste 202, Bellevue",'Jazz Funk"Canada Dry"(male artist groove)')],None,wx='11/5  about  9–10°C  ·  little to no rain(10%) ｜ 11/10  about  8°C  ·  cloudy, light rain possible(63%)')]),
dict(k='hiphop',label=' Hip-hop class',ill='bunny_sleep',flip=0,desc='oversize top + loose pants, Old School Hiphop easy to move in',
 opts=[O(' black oversized-collar shirt + charcoal cargo pants',' black + charcoal(black jacket)',[('L-0017',' top'),('M-0190',' bottoms'),('M-0114',' outerwear')],'oversize shirt  plus loose cargo pants, the most classic Hip-hop silhouette. ','11/6 Old School Hiphop',[S('11/6',' Fri','18:00–19:30',"Tina’s Dance Studios  ·  655 156th Ave SE, Bellevue",'Old School Hiphop(Beginner Plus)')],None,wx=' about  9°C  ·  light rain possible(50%)',note='11/6 Early evening Georgetown outdoor queue   events and 6 PM class time conflict, pick one of the two. '),
       O(' white oversized T + gray loose sweatpants',' white + gray (pink jacket)',[('L-0122',' top'),('M-0209',' bottoms'),('M-0068',' outerwear')],'oversize white T  with  gray wide sweatpants, slouchy but easy to move in; pink mesh outerwear as the accent. ','11/6 Old School Hiphop',[S('11/6',' Fri','18:00–19:30',"Tina’s Dance Studios  ·  655 156th Ave SE, Bellevue",'Old School Hiphop(Beginner Plus)')],None,wx=' about  9°C  ·  light rain possible(50%)',note='11/6 Early evening Georgetown outdoor queue   events and 6 PM class time conflict, pick one of the two. ')]),
dict(k='heels',label=' Heels class',ill='bear_hanger',flip=0,desc=' No class scheduled; kept as a backup: romper / fitted top + mini skirt or shorts',empty=' No class scheduled; kept as a backup',
 opts=[O(' black open-back romper + black tie-waist shorts + fishnets',' all black',[('M-0183',' romper'),('M-0150',' bottoms'),('M-0096',' accessories')],' all black body-con: open-back lace romper  with  lace tie-waist micro shorts, fishnets add a layer. ',' Heels class (none scheduled)',[],wx='',note=' No class scheduled; kept as a backup. '),
       O(' pink lace romper + black wrap mini skirt',' pink + black',[('M-0159',' romper'),('M-0193',' bottoms'),('M-0203',' accessories')],' pink lace fitted, black wrap mini skirt cinched, lace the long socks lengthen the line. ',' Heels class (none scheduled)',[],wx='',note=' No class scheduled; kept as a backup. '),
       O(' white lace romper + gray shorts + white cardigan',' white + gray',[('M-0207',' romper'),('M-0213',' bottoms'),('L-0006',' outerwear')],' white wrap lace  with  gray tie-waist shorts, the whole look stays light; white rose cardigan throw it on before and after class. ',' Heels class (none scheduled)',[],wx='',note=' No class scheduled; kept as a backup. ')]),
dict(k='tech',label=' Tech meetup',ill='bear_laptop',flip=0,desc=' Indoor social, smart casual: top + bottoms, at most one layer of outerwear',
 opts=[O(' dark gray off-shoulder + black star jeans',' dark gray + black',[('L-0051',' top'),('L-0128',' bottoms'),('M-0114',' outerwear')],' dark gray top  with  black jeans, understated and sharp; black outerwear easy to take off. ','11/3, 11/10, 11/17–18 Evening  event',[S('11/3',' Tue','18:00','920 5th Ave','AI Tinkerers / Stripe gathering'),S('11/10',' Tue','17:00','Capitol Hill','AI Agents Seattle'),S('11/17–18',' Tue/Wed',' Evening','Bellevue / Expedia HQ','Databricks  ·  LangChain')],'tech_1'),
       O(' beige short knit + navy wide-leg jeans',' off-white + navy(white cardigan)',[('L-0041',' top'),('L-0045',' bottoms'),('L-0006',' outerwear')],' beige knit  with  navy wide-leg pants, casual but clean; white cardigan a bit softer. ','11/7 DevFest, 11/9, 11/12',[S('11/7',' Sat','9:00','SURF Incubator','DevFest Seattle'),S('11/9',' Mon','17:30','Bellevue bar','AI & Analytics Over Ales'),S('11/12',' Thu','16:00','Tavern Hall  ·  Bellevue Square','Open Lakehouse & AI')],'tech_2'),
       O(' dark green off-shoulder + dark brown loose jeans',' green + brown (light green cardigan)',[('L-0056',' top'),('L-0046',' bottoms'),('L-0054',' outerwear')],' dark green top  with  dark brown pants, a steady earth-tone palette; light green cardigan  and  top same color family. ','11/6 online Show and Tell(upper body only)',[S('11/6',' Fri','11:30',' Teams, online (upper body only)','AI4Life Show and Tell')],'tech_3')]),
dict(k='culture',label=' Culture event',ill='bunny_umbrella',flip=0,desc=' Outdoor queues, exhibitions, festivals: top + bottoms, at most one layer of outerwear',
 opts=[O(' blue sweater + dark brown loose jeans',' blue + brown (black jacket)',[('L-0042',' top'),('L-0046',' bottoms'),('M-0114',' outerwear')],' blue sweater  with  dark brown pants, warm enough for a damp, cold afternoon outside; black jacket blocks the wind. ','11/5 Japanese Garden, 11/6 Georgetown haunted house',[S('11/5',' Thu','12:00–16:00','Washington Park Arboretum(outdoor)',' Japanese Garden free day'),S('11/6',' Fri',' Early evening',' Georgetown (outdoor queue)',' Georgetown Morgue haunted house')],'culture_1'),
       O(' light blue sweater + pink floral jeans',' light blue + pink (white cardigan)',[('L-0055',' top'),('M-0090',' bottoms'),('L-0006',' outerwear')],' light blue  with  pink flowers, photographs well in the gallery; white rose cardigan lightweight. ','11/5 Seattle Art Museum',[S('11/5',' Thu',' Daytime','Seattle Art Museum(indoors)',' Día de los Muertos free day')],'culture_2'),
       O(' strawberry tank + pink sweatpants',' pink + white (strawberry red accent, green cardigan)',[('M-0024',' top'),('M-0003',' bottoms'),('L-0054',' outerwear')],' strawberry red white with an accent tank  with  pink sweatpants, festive; light green cardigan like a strawberry leaf. ','11/7 Diwali',[S('11/7',' Sat','12:00–17:00','Bellevue Square',' Diwali')],'culture_3'),
       O(' black fur collar off-shoulder + charcoal skort',' black + charcoal',[('L-0059',' top'),('M-0188',' bottoms'),('M-0114',' outerwear')],' black fur collar  with  charcoal skort, an evening date-night feel; the whole look is only black and gray. ','11/20 Sumo + Sushi evening show',[S('11/20',' Fri',' Evening','Meydenbauer Center','Sumo + Sushi')],'culture_4')]),
dict(k='concert',label=' concert',ill='bunny_dance',flip=1,desc=' Standing room, queues, a whole night: top + bottoms, at most one layer of outerwear',
 opts=[O(' white T + light blue heart jeans',' white + light blue(pink jacket)',[('M-0075',' top'),('L-0126',' bottoms'),('M-0068',' outerwear')],' white T  with  light blue loose jeans, comfortable enough to stand in all night; pink mesh baseball outerwear can be taken off. ','11/15 BOYNEXTDOOR',[S('11/15',' Sun','19:30(arrive early to queue)','Showbox SoDo','BOYNEXTDOOR')],'concert_1'),
       O(' white long-sleeve + gray wings sweatpants',' white + gray (black jacket)',[('M-0065',' top'),('M-0083',' bottoms'),('M-0114',' outerwear')],' white long-sleeve  with  gray sweatpants, warm enough while you wait in line; black coated outerwear blocks wind and rain. ','11/15 queue alternate, 11/6 Georgetown queue',[S('11/15',' Sun',' queue','Showbox SoDo','BOYNEXTDOOR alternate'),S('11/6',' Fri',' Early evening',' Georgetown (outdoor queue)',' Georgetown Morgue haunted house')],'concert_1')]),
]

# ---- dedupe overrides: every item id used exactly once across all outfits ----
NEW={
('kpop',1):(' white short T + light blue stripes loose shorts',' white + light blue',[('M-0211',' top'),('L-0007',' bottoms')],' white short T  with  light blue stripes loose balloons shorts, light and easy to move in, indoor not stuffy for dance practice. '),
('kpop',2):(' black star short T + pink sweatpants',' pink + black',[('M-0067',' top'),('M-0003',' bottoms')],' black short T anchors pink loose sweatpants, sweet with a cool edge. '),
('kpop',3):(' gray short tank + white digital loose shorts',' gray + white',[('M-0212',' top'),('M-0093',' bottoms')],' gray cropped tank  with  white loose digital shorts, does not restrict movement, clean and sharp. '),
('jazz',1):(' white off-shoulder short top + black loose jeans',' black + white',[('L-0064',' top'),('M-0108',' bottoms')],' white mesh short top  with  black loose jeans, black and white is the sharpest. '),
('jazz',2):(' black mesh cinched-waist T + light blue loose jeans',' light blue + black',[('M-0095',' top'),('L-0023',' bottoms')],' fitted black cinched-waist top  with washed light blue wide-leg jeans, plenty of spicy energy. '),
('jazz',3):(' pink 88 mesh top + navy wide-leg jeans',' navy + pink',[('M-0153',' top'),('L-0065',' bottoms')],' pink short top  with  navy wide-leg jeans, sweet with a cool edge. '),
('choreo',1):(' charcoal bunny T + black-and-white stripes wide-leg shorts',' charcoal + black-and-white stripes',[('M-0200',' top'),('L-0131',' bottoms')],'oversize charcoal T  with black-and-white stripes wide-leg shorts, Hip-hop choreography a relaxed feel. '),
('choreo',2):(' navy athletic shorts T + gray athletic shorts',' navy + light gray',[('M-0063',' top'),('M-0104',' bottoms')],' navy jersey-style shorts T  with  gray loose athletic shorts, even big movement isn’t restricted. '),
('hiphop',1):(' black oversized-collar shirt + black star loose jeans + black jacket',' all black(black jacket)',[('L-0017',' top'),('L-0128',' bottoms'),('M-0114',' outerwear')],'oversize shirt  plus black star loose jeans, the most classic Hip-hop silhouette. '),
('hiphop',2):(' white oversized T + gray loose sweatpants + pink jacket',' white + gray (pink jacket)',[('L-0122',' top'),('M-0209',' bottoms'),('M-0068',' outerwear')],'oversize white T  with  gray wide sweatpants, slouchy but easy to move in; pink mesh outerwear as the accent. '),
('heels',1):(' black open-back romper + black tie-waist shorts',' all black',[('M-0183',' romper'),('M-0150',' bottoms')],' all black body-con: open-back lace romper  with  lace tie-waist micro shorts. '),
('heels',2):(' pink lace romper + black wrap mini skirt',' pink + black',[('M-0159',' romper'),('M-0193',' bottoms')],' pink lace fitted, black wrap mini skirt cinched. '),
('heels',3):(' white lace romper + gray shorts + white cardigan',' white + gray',[('M-0207',' romper'),('M-0213',' bottoms'),('L-0006',' outerwear')],' white wrap lace  with  gray tie-waist shorts, the whole look stays light; white rose cardigan throw it on before and after class. '),
('tech',1):(' dark gray off-shoulder + light blue heart jeans',' dark gray + light blue',[('L-0051',' top'),('L-0126',' bottoms')],' dark gray top  with  light blue loose jeans, understated and clean. '),
('tech',2):(' beige short knit + washed-blue joggers',' off-white + washed blue',[('L-0041',' top'),('M-0174',' bottoms')],' beige knit  with  washed-blue joggers, casual but clean. '),
('tech',3):(' dark green off-shoulder + dark brown loose jeans + light green cardigan',' green + brown (light green cardigan)',[('L-0056',' top'),('L-0046',' bottoms'),('L-0054',' outerwear')],' dark green top  with  dark brown pants, a steady earth-tone palette; light green cardigan  and  top same color family. '),
('culture',1):(' blue sweater + white sweatpants',' blue + white',[('L-0042',' top'),('M-0185',' bottoms')],' blue sweater  with  white loose sweatpants, warm enough for a damp, cold afternoon outside. '),
('culture',2):(' light blue sweater + pink floral jeans',' light blue + pink',[('L-0055',' top'),('M-0090',' bottoms')],' light blue  with  pink flowers, photographs well in the gallery. '),
('culture',3):(' strawberry tank + white wide-leg sweatpants',' white + strawberry red',[('M-0024',' top'),('L-0123',' bottoms')],' strawberry red white with an accent tank  with  white wide-leg sweatpants, festive. '),
('culture',4):(' black fur collar off-shoulder + charcoal skort',' black + charcoal',[('L-0059',' top'),('M-0188',' bottoms')],' black fur collar  with  charcoal skort, an evening date-night feel; the whole look is only black and gray. '),
('concert',1):(' white T + navy polka-dot tapered pants',' white + navy',[('M-0075',' top'),('M-0012',' bottoms')],' white T  with  navy loose tapered pants, comfortable enough to stand in all night. '),
('concert',2):(' beige long-sleeve + charcoal cargo pants',' beige + charcoal',[('L-0050',' top'),('M-0190',' bottoms')],' beige thin long-sleeve  with  charcoal loose cargo pants, queue can also events freely. '),
}

# ---- sessions / groups ----
_ks=S('11/8',' Sun','16:30–18:00',"Tina’s Dance Studios  ·  655 156th Ave SE, Bellevue",'K-pop"Tambourine"')
_cs=S('11/7',' Sat','17:00–18:30',"Tina’s Dance Studios  ·  655 156th Ave SE, Bellevue",'Intermediate Choreography(Hip-hop choreography  ·  Darina)')
_pj=S('11/5',' Thu','19:00–20:30',"Tina’s Dance Studios  ·  655 156th Ave SE, Bellevue",'Intermediate Power Jazz')
_cf=S('11/10',' Tue','19:10–20:40','Coffee Dance  ·  12021 Northup Way Ste 202, Bellevue','Jazz Funk"Canada Dry"(male artist groove)')
_dj=S('11/7',' Sat','19:30–21:00','PopRox Capitol Hill  ·  1429 12th Ave, Seattle','Doja Cat Night"Just Us" ·  Jazz Funk intermediate  ·  master class')
DJN='11/7 Choreography class 5–6:30 PM at Bellevue, 7:30 PM need to rush to Capitol Hill(1429 12th Ave)——tightly scheduled, you’d have to cross the lake. '
WXD={'7e':' about  12°C  ·  Evening light rain possible(32%)','5':' about  9°C  ·  little to no rain(5%)','6':' about  10°C  ·  light rain possible(66%)','7':' about  13°C  ·  light rain possible(32%)','8':' about  11–12°C  ·  little to no rain(9–23%)','10':' about  11°C  ·  light rain possible(55%)','12':' about  12°C  ·  light rain possible(37%)','13':' about  10°C  ·  light rain possible(55%)'}
for g in G:
    if g['k']=='kpop':
        g['desc']=' loose, cool, and easy to move in: short top + loose sweatpants / shorts'
        for o in g['opts']: o['sess']=[_ks]; o['wx']=WXD['8']; o['fit']='11/8 K-pop Tambourine'
    if g['k']=='jazz':
        _m={1:([_dj,_cf],'11/7 Doja Cat Night master class, 11/10 Canada Dry(works for both)',WXD['7e']+' ｜ 11/10 '+WXD['10'],DJN),
            2:([_dj],'11/7 Doja Cat Night master class(spicy energy)',WXD['7e'],DJN),
            3:([_cf],'11/10 Coffee Dance Canada Dry(groove)',WXD['10'],'')}
        for i,o in enumerate(g['opts'],1):
            o['sess'],o['fit'],o['wx'],o['note']=_m[i]
            if i==1: o['wx']='11/7  about  12°C · rain 32% ｜ 11/10  about  11°C · rain 55%'
CH=dict(k='choreo',label=' Choreography class',ill='bunny_peek',flip=1,desc=' Choreography class(Hip-hop choreography, Darina): loose, easy to move in, T shirt + loose shorts',opts=[],note='')
PJ=dict(k='powerjazz',label=' Power Jazz class',ill='bunny_dance',flip=1,desc='Power Jazz: fitted short top + loose pants / jeans, has a sense of power',note='',
 opts=[O(' white cutout tank + navy wide-leg jeans',' navy + white',[('M-0094',' top'),('L-0045',' bottoms')],' white fitted cutout tank  with  navy vintage wide-leg jeans, clean lines, powerful movement. ','11/5 Power Jazz',[_pj],None,wx=WXD['5']),
       O(' pink pearl shoulder straps tank + gray wings sweatpants',' gray + pink',[('M-0066',' top'),('M-0083',' bottoms')],' pink fitted short tank  with  gray loose wings sweatpants, sweet with an undercurrent of power. ','11/5 Power Jazz',[_pj],None,wx=WXD['5'])])
_ch=[O('x','x',[('M-0200',' top'),('L-0131',' bottoms')],'x','11/7 Intermediate Choreography',[_cs],None,wx=WXD['7']),O('x','x',[('M-0063',' top'),('M-0104',' bottoms')],'x','11/7 Intermediate Choreography',[_cs],None,wx=WXD['7'])]
CH['opts']=_ch
G.append(CH); G.append(PJ)
_order=['powerjazz','hiphop','choreo','kpop','jazz','heels','tech','culture','concert']
G.sort(key=lambda g:_order.index(g['k']))

# ---- 11/4 schedule: one dated card per class session where a group has several dates ----
_T="Tina’s Dance Studios  ·  655 156th Ave SE, Bellevue"
_hh6=S('11/6',' Fri','18:00–19:30',_T,'Old School Hiphop(Beginner Plus)')
_hh13=S('11/13',' Fri','18:00–19:30',_T,'Old School Hiphop( not registration)')
_pj12=S('11/12',' Thu','19:00–20:30',_T,'Power Jazz( not registration)')
_lx=S('11/6',' Fri','19:30–21:00',_T,'Choreography by Lexi(choreography)')
for g in G:
    if g['k']=='powerjazz':
        g['opts'][0].update(sess=[_pj],fit='11/5 Power Jazz',wx=WXD['5'],note='')
        g['opts'][1].update(sess=[_pj12],fit='11/12 Power Jazz(not yet registration)',wx=WXD['12'],note='11/12 this class not yet registration,  want  go  note  get  first  book. ')
    if g['k']=='hiphop':
        g['opts'][0].update(sess=[_hh6],fit='11/6 Old School Hiphop',wx=WXD['6'],note=' below class 7:30 right after   Lexi Choreography class, the same classroom, tightly scheduled. ')
        g['opts'][1].update(sess=[_hh13],fit='11/13 Old School Hiphop(not yet registration)',wx=WXD['13'],note='11/13 not yet registration; the same night WildLanterns opening(4–9 PM, Woodland Park Zoo),  want  go  if so pick one of the two. ')
    if g['k']=='choreo':
        g['desc']=' Choreography class(Hip-hop choreography: Darina / Lexi): loose, easy to move in, T shirt + loose shorts'
        g['opts'][0].update(sess=[_cs],fit='11/7 Intermediate Choreography(Darina)',wx=WXD['7'],note='')
        g['opts'][1].update(sess=[_lx],fit='11/6 Choreography by Lexi',wx=WXD['6'],note=' right after 6–7:30 PM Old School Hiphop, the same classroom, tightly scheduled. ')
for g in G:
    for i,o in enumerate(g['opts'],1):
        if (g['k'],i) in NEW:
            t,p,its,r=NEW[(g['k'],i)]
            o.update(title=t,pal=p,items=[it(a,b) for a,b in its],reason=r)
for g in G:
    for i,o in enumerate(g['opts'],1): o['id']=f"{g['k']}_{i}"; o['n']=i
g_notes={'jazz':' time conflict: 11/10 Canada Dry(Coffee Dance 7:10 PM)may and AI Agents Seattle(5–8 PM Capitol Hill)conflict. 11/7 Doja Cat Night"Just Us"at PopRox Capitol Hill, right after 5–6:30 PM   Choreography class, you’d have to cross the lake. ','choreo':'11/6 Lexi Choreography class right after Hip-hop, the same classroom, tightly scheduled. 11/7 Choreography class 5 PM and Diwali(12–17  tap)tightly scheduled; after class 7:30 PM also Capitol Hill   Just Us, you’d have to cross the lake. ','hiphop':'11/6 6 PM and Georgetown Early evening outdoor events conflict, pick one of the two; below class right after Lexi Choreography class. 11/13 this class not yet registration. ','powerjazz':'11/12 this class not yet registration. '}
for g in G: g['note']=g_notes.get(g['k'],'')

JACKETS={'M-0114','M-0068','L-0006','L-0054'}
# uniqueness check
import collections
_c=collections.Counter(x['id'] for g in G for o in g['opts'] for x in o['items'])
_d={k:v for k,v in _c.items() if v>1}
assert not _d,('DUPLICATE ITEMS',_d)
for g in G:
    _p=[o['pal'].split('(')[0] for o in g['opts']]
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
