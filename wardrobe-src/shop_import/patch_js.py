import sys
FILES=['/workspace/wardrobe/build_page.py','/workspace/wardrobe/build_page_closet.py','/workspace/wardrobe/closet_src/closet.js','/workspace/backups/build_page_pre_closet_golive_20261115.py']
P=[
('if((x.k==="t"||x.k==="b")&&main.indexOf(x.f)<0)main.push(x.f);','if((x.k==="t"||x.k==="b"||x.k==="d")&&main.indexOf(x.f)<0)main.push(x.f);'),
('for(var a=0;a<400;a++){var t=pickW(P.t,exx,useSeen),b=pickW(P.b,exx,useSeen);if(!t||!b)break;var ids=[t,b];',
 'for(var a=0;a<400;a++){var ids;if(P.d&&P.d.length&&(!P.t.length||!P.b.length||Math.random()<(op.d||0))){var dd=pickW(P.d,exx,useSeen);if(!dd)break;ids=[dd];}else{var t=pickW(P.t,exx,useSeen),b=pickW(P.b,exx,useSeen);if(!t||!b)break;ids=[t,b];}'),
('its.forEach(function(x){if(x.k==="t"||x.k==="b"){if(mains.indexOf(x.f)<0)mains.push(x.f);}});','its.forEach(function(x){if(x.k==="t"||x.k==="b"||x.k==="d"){if(mains.indexOf(x.f)<0)mains.push(x.f);}});'),
('concert:" Indoor standing-room concert: comfortable for a full night; bring rain protection for the trip"','concert:(P&&P.mode==="male"?" male artist concert:  wear mini dress":P&&P.mode==="female"?" female artist concert: use her own stage looks as the reference, over-the-top, has a stage feel":" Indoor standing-room concert: comfortable for a full night; bring rain protection for the trip")'),
('function cropClass(sl){if(sl===" top")return"crop-top";','function cropClass(sl){if(sl===" mini dress")return"";if(sl===" top")return"crop-top";'),
('function kindOf(sl){if(sl===" top"||sl===" outerwear"||sl===" bottoms")return"hang";return"shelf";}','function kindOf(sl){if(sl===" top"||sl===" outerwear"||sl===" bottoms"||sl===" mini dress")return"hang";return"shelf";}'),
('var SLK={" top":"t"," bottoms":"b"," outerwear":"o","shoes":"s","bag":"g"};','var SLK={" top":"t"," bottoms":"b"," outerwear":"o","shoes":"s","bag":"g"," mini dress":"d"};'),
('var SLK_ALSO={" top":["t","u"]," bottoms":["b"]," outerwear":["o"],"shoes":["s"],"bag":["g"]};','var SLK_ALSO={" top":["t","u"]," bottoms":["b"]," outerwear":["o"],"shoes":["s"],"bag":["g"]," mini dress":["d","e"]};'),
('it.forEach(function(x){if(x.sl===" top")tops.push(x);','it.forEach(function(x){if(x.sl===" top"||x.sl===" mini dress")tops.push(x);'),
]
for f in FILES:
    s=open(f,encoding='utf-8').read(); n=0
    for a,b in P:
        c=s.count(a)
        if c: s=s.replace(a,b); n+=c
    open(f,'w',encoding='utf-8').write(s); print(f,n)
