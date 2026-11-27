# -*- coding: utf-8 -*-
"""Per-event candidate pools for the page’s on-the-fly "Try another look" shuffle (shared by build_types_cal.py and
/workspace/outfit-feedback/make_allowlist.py, so page and server agree).
Pool(event) = shipped, not resale, NOT used in OTHER events' primary outfits, and passing that event type’s rules.
Slots: t top, b bottom, o optional outer, g bag, s shoes.  Colors -> a family (see FAM) for the palette rule."""
import json,csv,re
W='/workspace/wardrobe/'; F='/workspace/data/flow/'
FAM_ZH={'black':'black','white':'white','gray':'gray','beige':' beige','navy':' navy','denim':' denim blue','blue':'blue','pink':'pink','green':'green','brown':'brown','purple':' purple','red':' red'}
NEUTRAL={'black','white','gray','beige','navy','denim'}
def family(x):
    c=(x['color'] or '').strip().lower(); n=x['product_name'].lower()
    if x['category']=='bottom' and re.search(r'jeans|denim',n) and re.search(r'blue|denim|^$',c): return 'denim'
    if 'dark blue' in c: return 'navy'
    m=[('navy','navy'),('dark blue','denim'),('light blue','blue'),('sky','blue'),('baby blue','blue'),('blue','blue'),('denim','denim'),('charcoal','gray'),('gray','gray'),('grey','gray'),
       ('black','black'),('ivory','white'),('cream','white'),('white','white'),('light beige','beige'),('beige','beige'),('sand','beige'),('teddy','beige'),('strawberry','pink'),('pink','pink'),
       ('dark green','green'),('light green','green'),('mint','green'),('green','green'),('dark brown','brown'),('brown','brown'),('light purple','purple'),('purple','purple'),('red','red')]
    for k,v in m:
        if k in c: return v
    if not c:   # color column empty -> only trust an explicit color word in the product name
        for k,v in [('black','black'),('white','white'),('pink','pink'),('blue','blue')]:
            if re.search(r'\b'+k+r'(a)?\b',n): return v
    return None   # unknown/pattern (check, dotty maze, ...) -> kept out of shuffles
def kind(x):
    n=x['product_name'].lower(); cat=x['category']
    if cat=='top': return 't'
    if cat=='outerwear': return 'o'
    if cat=='bag': return 'g'
    if cat=='shoes': return 's'
    if cat=='bottom': return 'b'
    return None
LONG=re.compile(r'jeans|pants|\bpt\b|sweatpants|jogger|cargo|trousers|leggings|track|training')
SHORTS=re.compile(r'shorts|short pants|jorts|skort|bloomer|bermuda')
def sub(x):
    n=x['product_name'].lower()
    if x['category']!='bottom': return ''
    if re.search(r'skirt',n) and not re.search(r'skort',n): return 'skirt'
    if re.search(r'legging',n): return 'legging'
    if SHORTS.search(n): return 'shorts'
    if LONG.search(n): return 'long'
    return 'other'
def fitted(x): return (x['notes'] or '').lower().startswith('fitted')
def easy(x): return x['dance_tag']=='jazz' and x['category']=='top'
def oversized(x):
    n=x['product_name'].lower(); return x['dance_tag']=='street/not for class' and x['category']=='top' and bool(re.search(r'oversized|graphic|tee|t-shirt|kitty|hell girl',n)) and not re.search(r'sheer|collared',n+' ')
# Yidan 2026-11-11: Hip-hop / Old School Hiphop = loose/relaxed tops, never fitted, tight, cropped-tight or bodycon.
TIGHT_TOP=re.compile(r'slim[- ]?fit|\bfitted\b|bodycon|side-hole|halter|cami|\btube\b|\bbra\b|bustier|corset|strapless|bodysuit|cropped-tight')
LOOSE_TOP=re.compile(r'oversized|oversize|boxy|relaxed|\bloose\b|collared shirt')
def tight_top(x):
    n=x['product_name'].lower(); notes=(x['notes'] or '').lower()
    return bool(fitted(x) or TIGHT_TOP.search(n) or TIGHT_TOP.search(notes) or 'slim' in n)
def loose_top(x):
    n=x['product_name'].lower(); notes=(x['notes'] or '').lower()
    if LOOSE_TOP.search(n): return True
    # ignore classify.py’s generic "Bulky/oversized" tag; only trust explicit fit notes
    notes=notes.replace('bulky/oversized','')
    return bool(LOOSE_TOP.search(notes))
BADTOP_ONLINE=re.compile(r'tube|\bbra\b|bustier|corset|strapless')
DANCE_OUTERS={'M-0068','M-0114','L-0054'}
BAGS_OK={'L-0070','L-0078','L-0088','M-0172'}; SHOES_OK={'M-0197'}
# event_id -> (rule key, optional-slot probabilities, label)
RULES={
'cal-20261111-old-school-hiphop':'hiphop',
'cal-20261111-jazzfunk-mulan':'jazzfunk',
'cal-20261113-old-school-hiphop-plus':'hiphop',
'cal-20261113-kpop-xg':'kpop',
'cal-20261115-ive-looks-can-kill':'kpop',
'cal-20261115-boynextdoor':'concert',
'cal-20261112-shulan-birthday':'online',
'cal-20261114-heels-camp':'heels',
'cal-20261117-tyla':'concert',
'cal-20261121-heels-camp':'heels',
}
OPT={'powerjazz':dict(o=.2),'hiphop':dict(o=.25),'choreo':dict(o=.15),'kpop':dict(o=.15),'jazzfunk':dict(o=.15),'heels':dict(o=.15),'online':dict(),'concert':dict(o=.6,g=.7,s=.85)}
def ok_top(rule,x):
    tag=x['dance_tag']; n=x['product_name'].lower()
    if rule=='powerjazz': return fitted(x) and tag=='both'
    if rule=='jazzfunk': return fitted(x) and tag in('both','jazz')
    if rule=='hiphop': return loose_top(x) and not tight_top(x)
    if rule in('choreo','kpop'): return (tag in('both','jazz') and not re.search(r'sheer|lace|mesh',(x['notes'] or '').lower())) or oversized(x)
    if rule=='heels': return tag=='heels' or (tag=='both' and (fitted(x) or re.search(r'lace|mesh|sheer|corset|bustier|halter|crop',n)))
    if rule=='online': return tag in('both','jazz','street/not for class') and not BADTOP_ONLINE.search(n) and not re.search(r'sheer',(x['notes'] or '').lower())
    if rule=='concert': return not re.search(r'\bbra\b',n)
def ok_bottom(rule,x):
    s=sub(x); tag=x['dance_tag']; n=x['product_name'].lower()
    if re.search(r'micro|mini|tutu',n) and rule!='concert': return False
    if rule=='powerjazz': return (s in('long','legging') and tag in('both','jazz','street/not for class')) or (s=='shorts' and tag in('both','jazz') and not re.search(r'ruffle|lace|bloomer',n))
    if rule=='jazzfunk': return s=='long' and bool(re.search(r'jeans|denim',n)) and bool(re.search(r'wide|baggy|balloon|loose|oversized|wide-fit|wide leg|wide-leg',n))
    if rule=='hiphop': return (s=='long' and tag!='heels') or (s=='shorts' and re.search(r'bermuda|jorts',n) is not None)
    if rule in('choreo','kpop'): return (s in('long','shorts') and tag!='heels' and not re.search(r'lace|ruffle',n))
    if rule=='heels': return tag=='heels' or (s in('shorts','skirt') and tag in('heels','both','jazz'))
    if rule=='online': return s in('long','legging') and tag!='heels'
    if rule=='concert': return s in('long','shorts','skirt') and not re.search(r'micro|tutu',n)
CZ={'black':' black','white':' white','gray':' gray','beige':' beige','navy':' navy','blue':' blue','pink':' pink','green':' green','brown':' brown','purple':' purple','red':' red'}
def zh(x,fam):
    n=x['product_name'].lower(); k=kind(x); crop=' short' if re.search(r'crop',n) else ''
    if k=='t':
        t=(' bustier' if 'tube' in n else ' halter top' if 'halter' in n else ' tank' if re.search(r'tank|cami|sleeveless',n) else ' long-sleeve top' if 'long sleeve' in n else
           ' knit top' if re.search(r'knit|sweater',n) else 'T shirt' if re.search(r'tee|t-shirt|jersey',n) else ' top')
        if t in(' bustier',' halter top',' long-sleeve top'): crop=''
        return CZ.get(fam,'')+crop+t
    if k=='b':
        sb=sub(x)
        t=(' jeans' if 'jeans' in n else ' denim shorts' if ('denim' in n or fam=='denim') and sb=='shorts' else ' sweatpants' if re.search(r'sweatpants|track|jogger|training',n) else ' cargo pants' if 'cargo' in n else
           ' skort' if 'skort' in n else ' skirt' if sb=='skirt' else ' fitted pants' if sb=='legging' else ' shorts' if sb=='shorts' else ' trousers')
        return t if t in(' jeans',' denim shorts') else CZ.get(fam,' denim' if fam=='denim' else '')+t
    if k=='o': return CZ.get(fam,'')+(' cardigan' if re.search(r'cardigan|bolero',n) else ' outerwear')
    if k=='g': return CZ.get(fam,'')+(' tote' if 'tote' in n else 'bag')
    if k=='s': return CZ.get(fam,'')+(' boots' if 'boot' in n else 'shoes')
    return CZ.get(fam,'')
def pal_ok(its):
    # its: [(kind,family)] - same rule as the page JS (shoes exempt): <=2 main colors (top+bottom), <=1 extra accent, <=3 total,
    # two non-neutral mains clash, <=2 non-neutral families overall, no red+pink
    its=[i for i in its if i[0]!='s']; main=sorted({f for k,f in its if k in 'tb'}); allf={f for k,f in its}
    if len(main)>2: return False
    if len(main)==2 and not (main[0] in NEUTRAL or main[1] in NEUTRAL): return False
    if len(allf-set(main))>1 or len(allf)>3 or len([f for f in allf if f not in NEUTRAL])>2: return False
    if 'red' in allf and 'pink' in allf: return False
    return True
MAXSLOT=120   # scale guard: at most this many candidates per slot per event (deterministic, hash-ordered) so page/server data stay small at 2-3k items
def _h(i):
    h=2166136261
    for ch in i: h^=ord(ch); h=(h*16777619)&0xffffffff
    return h
def infer_rule(name='', scene='', event_id=''):
    s=' '.join(x or '' for x in (name, scene, event_id)).lower()
    if re.search(r'jazz\s*funk|jazzfunk', s): return 'jazzfunk'
    if re.search(r'power\s*jazz|powerjazz', s): return 'powerjazz'
    if re.search(r'choreo|choreography|choreography', s): return 'choreo'
    if re.search(r'hip-?hop|old school hip', s): return 'hiphop'
    if re.search(r'\bheels\b|heels', s): return 'heels'
    if re.search(r'concert|巡演|演唱会|showbox', s): return 'concert'
    if re.search(r'k-?pop|kpop', s): return 'kpop'
    if re.search(r' birthday|social|birthday|party|gathering|smart casual|other events', s): return 'online'
    if 'online' in s: return 'online'
    return None
def rule_of(event_id, name='', scene=''):
    if event_id in RULES: return RULES[event_id]
    return infer_rule(name, scene, event_id)
def build(rec_primaries=None,inv=None,event_rules=None):
    # only status=='shipped' (order-email items). Photo-entered items (P-*, status 'owned') are never published or shuffled.
    # Pools are built only for current primary recs (not the historical RULES map).
    inv=[x for x in (inv if inv is not None else json.load(open(W+'inventory.json'))) if x['status']=='shipped' and not str(x['id']).startswith('P-')]
    resale={r['id'] for r in csv.DictReader(open(W+'resale_candidates.csv',encoding='utf-8-sig'))}
    if rec_primaries is None:
        rec_primaries=[r for r in json.load(open(F+'outfit_recs.json')) if r.get('role','primary')=='primary']
    prim={r['event_id']:{i['id'] for i in r['items']} for r in rec_primaries}
    pools={}; items={}; used_elsewhere=set()
    rules={}
    for r in rec_primaries:
        ev=r['event_id']
        if event_rules and ev in event_rules: rules[ev]=event_rules[ev]
        else: rules[ev]=rule_of(ev, r.get('event_name',''), r.get('scene',''))
        if not rules[ev]:
            raise SystemExit('no style rule for event '+ev)
    for ev,rule in rules.items():
        other={i for e,s in prim.items() if e!=ev for i in s}
        P={'t':[],'b':[],'o':[],'g':[],'s':[]}
        for x in inv:
            if x['id'] in resale or x['id'] in other: continue
            k=kind(x); fam=family(x)
            if not k or not fam: continue
            good={'t':lambda:ok_top(rule,x),'b':lambda:ok_bottom(rule,x),
                  'o':lambda:(x['id'] in DANCE_OUTERS) if rule!='online' and rule!='concert' else (rule=='concert'),
                  'g':lambda:rule=='concert' and x['id'] in BAGS_OK,'s':lambda:rule=='concert' and x['id'] in SHOES_OK}[k]()
            if good: P[k].append(x['id']); items[x['id']]=(x,k,fam)
        for k in P:
            if len(P[k])>MAXSLOT: P[k]=sorted(sorted(P[k],key=_h)[:MAXSLOT])
        keep={i for k in P for i in P[k]}; items={i:v for i,v in items.items() if i in keep or i in used_elsewhere}
        used_elsewhere|=keep
        pools[ev]=dict(rule=rule,opt=OPT[rule],**P)
    return pools,items
def export(pools,items):
    # -> (pool dict for the page, POOLS dict {event_id:{item_id:slot}} for the server allowlist)
    SL={'t':' top','b':' bottoms','o':' outerwear','g':'bag','s':'shoes'}
    db={}
    for i,(x,k,fam) in items.items():
        db[i]=dict(id=i,sl=SL[k],n=x['product_name'],c=x['color'],i=x['image_url'],u=x['product_url'] if x['store']=='Musinsa' else '',w=0,k=k,f=fam,z=zh(x,fam))
    ev={e:dict({k:p[k] for k in 'tbogs'},opt=p['opt'],rule=p['rule']) for e,p in pools.items()}
    srv={e:{i:k for k in 'tbogs' for i in p[k]} for e,p in pools.items()}
    return dict(items=db,ev=ev,fam=FAM_ZH),srv

if __name__=='__main__':
    pools,items=build()
    for ev,p in pools.items():
        ok=sum(1 for t in p['t'] for b in p['b'] if pal_ok([('t',items[t][2]),('b',items[b][2])]))
        print(p['rule'],{k:len(v) for k,v in p.items() if isinstance(v,list)},'palette-valid top x bottom pairs:',ok)
