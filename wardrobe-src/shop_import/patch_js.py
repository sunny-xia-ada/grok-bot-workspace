import sys
FILES=['/workspace/wardrobe/build_page.py','/workspace/wardrobe/build_page_closet.py','/workspace/wardrobe/closet_src/closet.js','/workspace/backups/build_page_pre_closet_golive_20261115.py']
P=[
('if((x.k==="t"||x.k==="b")&&main.indexOf(x.f)<0)main.push(x.f);','if((x.k==="t"||x.k==="b"||x.k==="d")&&main.indexOf(x.f)<0)main.push(x.f);'),
('for(var a=0;a<400;a++){var t=pickW(P.t,exx,useSeen),b=pickW(P.b,exx,useSeen);if(!t||!b)break;var ids=[t,b];',
 'for(var a=0;a<400;a++){var ids;if(P.d&&P.d.length&&(!P.t.length||!P.b.length||Math.random()<(op.d||0))){var dd=pickW(P.d,exx,useSeen);if(!dd)break;ids=[dd];}else{var t=pickW(P.t,exx,useSeen),b=pickW(P.b,exx,useSeen);if(!t||!b)break;ids=[t,b];}'),
('its.forEach(function(x){if(x.k==="t"||x.k==="b"){if(mains.indexOf(x.f)<0)mains.push(x.f);}});','its.forEach(function(x){if(x.k==="t"||x.k==="b"||x.k==="d"){if(mains.indexOf(x.f)<0)mains.push(x.f);}});'),
('concert:"室内站票演唱会：好站一晚，来回路上注意防雨"','concert:(P&&P.mode==="male"?"男艺人演唱会：穿小礼服":P&&P.mode==="female"?"女艺人演唱会：参考她本人的舞台造型，浮夸、有舞台感":"室内站票演唱会：好站一晚，来回路上注意防雨")'),
('function cropClass(sl){if(sl==="上衣")return"crop-top";','function cropClass(sl){if(sl==="小礼服")return"";if(sl==="上衣")return"crop-top";'),
('function kindOf(sl){if(sl==="上衣"||sl==="外套"||sl==="下装")return"hang";return"shelf";}','function kindOf(sl){if(sl==="上衣"||sl==="外套"||sl==="下装"||sl==="小礼服")return"hang";return"shelf";}'),
('var SLK={"上衣":"t","下装":"b","外套":"o","鞋":"s","包":"g"};','var SLK={"上衣":"t","下装":"b","外套":"o","鞋":"s","包":"g","小礼服":"d"};'),
('var SLK_ALSO={"上衣":["t","u"],"下装":["b"],"外套":["o"],"鞋":["s"],"包":["g"]};','var SLK_ALSO={"上衣":["t","u"],"下装":["b"],"外套":["o"],"鞋":["s"],"包":["g"],"小礼服":["d","e"]};'),
('it.forEach(function(x){if(x.sl==="上衣")tops.push(x);','it.forEach(function(x){if(x.sl==="上衣"||x.sl==="小礼服")tops.push(x);'),
]
for f in FILES:
    s=open(f,encoding='utf-8').read(); n=0
    for a,b in P:
        c=s.count(a)
        if c: s=s.replace(a,b); n+=c
    open(f,'w',encoding='utf-8').write(s); print(f,n)
