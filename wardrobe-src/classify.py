import re,json
def has(n,words): return any(re.search(r'(?<![a-z])'+w,n) for w in words)
BEAUTY=['serum','ampoule','jelly tint','tint','mask','cream','cleanser','lotion','hair perfume','hair pack','scalp','eyelash','eye lash','liner','balm','brow','nose pack','shampoo','cushion','blush','\\bml\\b','gel mask','body tone','eyelash glue','glue','lip']
OVR={'chocker':'accessory','shirring ribbon bag':'bag','slippers':'shoes','cap-integrated':'top','half cross bag string cap sleeveless':'top','scarf wrap skort':'bottom','white belt rose one-shoulder':'top','glasses girl string short':'bottom','short sleeve':'top','mesh baseball jacket':'outerwear'}
def category(name,brand=''):
    n=name.lower().replace('_',' ')
    for k,v in OVR.items():
        if k in n: return v
    if re.search(r'\d+ ?ml|\(\d+(\.\d+)?g\)|\d+g\b|pcs\)|eyelash|\btint\b|liner|serum|ampoule|hair perfume|hair pack|scalp|nose pack|gel mask|cleanser|lotion|brow cara|vita coating|\bmask pack|\bbalm \(|cream \(\d|eyelash glue|water blush|jelly tint',n): return 'beauty'
    if re.search(r'mary jane|boots?\b|sneaker|loafer|\bflat\b|heels?\b|sandal|shoes',n) and 'bag' not in n: return 'shoes'
    if re.search(r'\bbag\b|tote|purse|backpack|pouch|bag charm',n) and not re.search(r'sleeveless top|top_',n): return 'bag'
    if re.search(r'stocking|socks?\b|tights|leg ?warmer|fishnet|knee-high|knee high',n) and not re.search(r'pants|skirt',n): return 'legwear'
    if re.search(r'beanie|\bcap\b|hat\b|hunting cap|choker|necklace|\bbelt\b|scarf|\bring\b|ear cuff|keyring|chain|bandana|headband|arm warmer|arm sleeve|\bglasses|charm|bracelet|gloves?|hair clip|earring|pendant|\bwrap\b(?! skort)',n): return 'accessory'
    if re.search(r'bikini|swim',n): return 'swimwear'
    if re.search(r'bralette|bra\b(?! top)|panty|hampanty|panties',n) and 'bra top' not in n: return 'intimates'
    if re.search(r'bodysuit|body suit',n): return 'bodysuit'
    if re.search(r'\bset\b|setup|\bset top\b|co-?ord',n) and not re.search(r'setup top|set top',n): return 'set'
    if re.search(r'dress|one-?piece|jumpsuit|romper',n): return 'dress'
    if re.search(r'jacket|coat\b|jumper|parka|puffer|\bvest\b|bolero|cardigan|shrug|windbreaker|blazer|zip-up hood|baseball jacket|trucker|fur jacket|hood jacket',n) and not re.search(r'collar zip-up',n): return 'outerwear'
    if re.search(r'skirt|skort|\bsk\b|bloomer|shorts?\b|jorts|pants|\bpt\b|jeans|denim|sweatpants|jogger|leggings|trousers|slacks|\bpants\b|training pants|short pants',n) and not re.search(r'top\b.*set|tank top and short',n): return 'bottom'
    return 'top'

def R(n,*pats): return any(re.search(p,n) for p in pats)
def tag(name,cat):
    n=name.lower().replace('_',' ')
    notes=''
    if cat=='beauty': return 'n/a (not clothing)',''
    if cat in ('bag',): return 'street/not for class',''
    if cat=='shoes': return 'street/not for class','Casual shoes - not dance shoes'
    if cat=='accessory': return 'street/not for class',''
    if cat in ('swimwear',): return 'street/not for class',''
    if cat=='intimates':
        return 'street/not for class','Underwear/bralette; could only double as a layered top' if 'polka dot bralette' in n else ''
    if cat=='legwear':
        if R(n,'leg ?warmer'): return 'jazz','Leg warmers - good for jazz warm-up'
        if R(n,'fishnet','stocking','tights'): return 'heels','Legwear that shows lines - heels class'
        return 'street/not for class',''
    if cat=='bodysuit':
        if R(n,'lace'): return 'heels','Lace bodysuit - looks good in heels; less stretchy'
        return 'both',''
    if cat=='dress':
        if R(n,'balloon','cancan','onepiece'): return 'street/not for class','Voluminous - restricts lines/movement'
        return 'heels','Mini dress'
    if cat=='outerwear':
        if 'shrug' in n: return 'jazz','Warm-up layer'
        return 'street/not for class',''
    if cat=='set':
        if R(n,'tank top and short','tank top and shorts','easy setup'): return 'both','Top+shorts/pants set'
        if 'glitch girl' in n: return 'street/not for class','Unclear what the set contains'
        return 'street/not for class',''
    if cat=='bottom':
        if R(n,'leggings'): return 'jazz','Leggings'
        if R(n,'micro sweat','micro sweat pants'): return 'both','Short sweat bottoms'
        if R(n,'sweat ?pants','sweatpants') : return 'jazz','Easy to move'
        if R(n,'swim','boardshorts'): return 'street/not for class','Board shorts'
        if R(n,'jeans','denim','cargo','oversized pants','jorts','bermuda','roll-up','hopeful summer','check shirring','accent back string','cancan','tutu','tute skirt','belted two-pocket'): 
            if 'jogger' in n: return 'jazz','Denim jogger'
            return 'street/not for class',''
        if R(n,'sweat ?pants','track pants','training pants','jogger','sweatpants'): return 'jazz','Easy to move'
        if R(n,'micro shorts','booty shorts','lace shorts','leather shorts','string short','mini skirt','mini sk\\b','skirt pants','layerd skirts','layered skirt','lace trim layered shorts','polka dot lace-trim shorts'): return 'heels','Short/leg-showing bottom'
        if R(n,'skort','bloomer','balloon shorts','high waisted shorts','slim-fit','button shorts','eyelet shorts','knit shorts','short pants'): return 'both',''
        if R(n,'wide leg striped shorts','big number shorts'): return 'jazz',''
        if 'shorts' in n: return 'both',''
        if 'skirt' in n: return 'heels',''
        return 'street/not for class',''
    # tops
    if R(n,'oversized','sweater','faux fur','suede','fuzzy','blouse','collared shirt','chocker','jacket','hairy','shrug'): 
        return 'street/not for class','Bulky/oversized'
    if R(n,'corset','bustier'): return 'heels','Fitted/corset-style'
    if R(n,'mesh','see-through','sheer','lace'): return 'heels','Sheer/lace/mesh - shows lines'
    if R(n,'crop','cropped','tube','bra top','band bra','halter','cami','tank','sleeveless','strapless','bandeau','one shoulder','one-shoulder','shoulder'):
        return 'both','Fitted/crop/halter - works for heels and jazz'
    if R(n,'tee','t-shirt','jersey','long sleeve','longsleeve','knit','raglan','top'): return 'jazz','Easy-to-move top'
    return 'street/not for class','Unclear item'
def season(name,cat):
    n=name.lower().replace('_',' ')
    if cat in ('beauty','bag'): return 'n/a'
    if cat=='shoes': return 'slippers: indoor' if 'slipper' in n else 'spring/fall'
    if R(n,'beanie','fur','sherpa','fleece','earflap','trooper','aviator','hat\\b','jacket','coat','jumper','hoodie','cardigan','sweater','arm warmer','arm sleeve','leg warmer','boots','tights','stocking','shrug','bolero','knit top','fuzzy','suede'): return 'fall/winter'
    if cat=='swimwear': return 'summer'
    if cat=='legwear': return 'all-season'
    if cat=='outerwear': return 'fall/winter'
    if R(n,'sweat ?pants','track pants','jogger','training pants','jeans','denim pants','long sleeve','longsleeve','knit','pants','cargo','leggings'): 
        return 'fall/winter/spring' if not R(n,'shorts','short') else 'spring/summer'
    if R(n,'tank','tube','halter','cami','sleeveless','strapless','bra top','micro shorts','shorts','mini skirt','skort','mini dress','bloomer','bikini','crop','one-piece','onepiece','skirt','short pants'): return 'summer (layer in fall/winter)'
    if cat=='accessory': return 'all-season'
    if cat in ('bodysuit',): return 'all-season (layering)'
    return 'spring/summer/fall'
