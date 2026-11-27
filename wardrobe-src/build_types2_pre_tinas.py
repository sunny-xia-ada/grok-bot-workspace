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
P1=S('11/4',' Wed','18:00','PopRox Capitol Hill','Jazz Funk int/adv');P11=S('11/11',' Wed','18:00','PopRox Capitol Hill','Jazz Funk int/adv')
G=[
dict(k='kpop',label=' K-pop class',ill='bunny_dance',flip=0,desc=' loose, cool, and easy to move in: short top + loose sweatpants, add at most one layer outerwear',
 opts=[O(' white short T + charcoal pockets cargo pants',' charcoal + white (black jacket)',[('M-0211',' top'),('M-0190',' bottoms'),('M-0114',' outerwear')],' short T  with  loose cargo pants, a sharp all-over look   K-pop street vibe; outerwear just for warming up. ','11/6 K-Pop Advanced',[S('11/6',' Fri','20:30','PopRox U-District','K-Pop Advanced')],'kpop_1'),
       O(' gray short T + pink sweatpants',' pink + gray (pink jacket)',[('L-0044',' top'),('M-0003',' bottoms'),('M-0068',' outerwear')],' gray cropped short T anchors pink loose sweatpants, sweet with a little edge; mesh outerwear very light. ','11/7 K-pop 12:30, 11/8 13:30',[S('11/7',' Sat','12:30','PopRox Capitol Hill','K-Pop int/adv'),S('11/8',' Sun','13:30','PopRox U-District','K-Pop Advanced')],'kpop_2'),
       O(' gray short tank + washed-blue joggers',' washed blue + gray (black arm sleeves)',[('M-0212',' top'),('M-0174',' bottoms'),('L-0035',' accessories')],' distressed blue tapered pants with  gray cropped tank, does not restrict movement; black arm sleeves is the only accent. ','11/8 K-pop Tambourine',[S('11/8',' Sun','16:30',"Tina’s Bellevue",'K-pop Tambourine')],'kpop_2')]),
dict(k='jazz',label=' Jazz Funk class',ill='bunny_peek',flip=0,desc=' Korean Jazz Funk: fitted short top + loose jeans',
 opts=[O(' white off-shoulder short top + black loose jeans + black arm sleeves',' black + white',[('L-0064',' top'),('M-0108',' bottoms'),('L-0035',' accessories')],' white mesh short top  with  black loose jeans, black and white is the sharpest; black arm sleeves echoes pants. ','11/4, 11/11 Capitol Hill   Jazz Funk',[P1,P11],'jazz_1'),
       O(' black mesh cinched-waist T + light blue loose jeans + a silver waist chain',' light blue + black (a silver waist chain)',[('M-0095',' top'),('L-0023',' bottoms'),('L-0116',' accessories')],' fitted black cinched-waist top  with washed light blue wide-leg jeans, a silver waist chain hanging at on a low waist, plenty of spicy energy. ','11/9 U-District, 11/10 Coffee Dance',[S('11/9',' Mon','18:30','PopRox U-District','Jazz Funk'),S('11/10',' Tue','19:10','Coffee Dance Bellevue',"Jazz Funk 'Canada Dry'")],'jazz_2'),
       O(' pink 88 mesh top + navy wide-leg jeans + beige  fleece arm sleeves',' navy + pink (beige arm sleeves)',[('M-0153',' top'),('L-0065',' bottoms'),('L-0127',' accessories')],' pink short top  with  navy wide-leg jeans, sweet with a cool edge; beige  fleece arm sleeves a slightly softer accent. ','11/5 Power Jazz, 11/7 Choreography class',[S('11/5',' Thu','19:00',"Tina’s Bellevue",'Intermediate Power Jazz'),S('11/7',' Sat','17:00',"Tina’s Bellevue",'Intermediate Choreography')],'jazz_3')]),
dict(k='heels',label=' Heels class',ill='bear_hanger',flip=0,desc=' fitted, sexy: romper / fitted top + mini skirt or shorts',
 opts=[O(' black open-back romper + black tie-waist shorts + fishnets',' all black',[('M-0183',' romper'),('M-0150',' bottoms'),('M-0096',' accessories')],' all black body-con: open-back lace romper  with  lace tie-waist micro shorts, fishnets add a layer. ','11/7 Doja Cat Night',[S('11/7',' Sat','19:30','PopRox Capitol Hill',"Doja Cat Night 'Just Us'")],'heels_1'),
       O(' pink lace romper + black wrap mini skirt',' pink + black',[('M-0159',' romper'),('M-0193',' bottoms'),('M-0203',' accessories')],' pink lace fitted, black wrap mini skirt cinched, lace the long socks lengthen the line. ','11/7 Doja Cat Night(alternate)',[S('11/7',' Sat','19:30','PopRox Capitol Hill',"Doja Cat Night 'Just Us'")],'heels_1'),
       O(' white lace romper + gray shorts + white cardigan',' white + gray',[('M-0207',' romper'),('M-0213',' bottoms'),('L-0006',' outerwear')],' white wrap lace  with  gray tie-waist shorts, the whole look stays light; white rose cardigan throw it on before and after class. ','11/7 Doja Cat Night(alternate)',[S('11/7',' Sat','19:30','PopRox Capitol Hill',"Doja Cat Night 'Just Us'")],'heels_1')]),
dict(k='hiphop',label=' Hip-hop class',ill='bunny_sleep',flip=0,desc=' No class scheduled; kept as a backup: oversize top + loose pants',empty=' No class scheduled; kept as a backup',
 opts=[O(' black oversized-collar shirt + charcoal cargo pants',' black + charcoal(black jacket)',[('L-0017',' top'),('M-0190',' bottoms'),('M-0114',' outerwear')],'oversize shirt  plus loose cargo pants, the most classic Hip-hop silhouette. ',' Hip-hop class (none scheduled)',[],wx='',note=' No class scheduled; kept as a backup. '),
       O(' white oversized T + gray loose sweatpants',' white + gray (pink jacket)',[('L-0122',' top'),('M-0209',' bottoms'),('M-0068',' outerwear')],'oversize white T  with  gray wide sweatpants, slouchy but easy to move in; pink mesh outerwear as the accent. ',' Hip-hop class (none scheduled)',[],wx='',note=' No class scheduled; kept as a backup. ')]),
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
for g in G:
    for i,o in enumerate(g['opts'],1): o['id']=f"{g['k']}_{i}"; o['n']=i
g_notes={'jazz':' time conflict: 11/9 U-District Jazz Funk 18:30 and AI & Analytics Over Ales conflict; 11/10 Canada Dry and AI Agents Seattle conflict;  each pick one of the two. '}
for g in G: g['note']=g_notes.get(g['k'],'')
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
