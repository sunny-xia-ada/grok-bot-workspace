# -*- coding: utf-8 -*-
# build_page_combo.py — black-pink SIMPLE skin (one outfit per screen: big photo, round item thumbs + name sheet, 3 buttons) of build_page.py.
# Same data, rec_ids, feedback API, shuffle, camera, version.json + auto-update as build_page.py.
#   COMBO_PREVIEW=1  -> writes ONLY <COMBO_OUT or /tmp/wardrobe-site/preview>/index.html + version.json (noindex, PV suffixed -combo).
#   default          -> drop-in for build_page.py: writes yidans-pink-wardrobe.html, version.json, manifest (what deploy_site.sh ships).
# Generated from build_page.py + combo_src/ by combo_src/gen_combo.py.
import json,re,base64,os
W='/workspace/wardrobe/'
old=open(W+' yidans-pink-wardrobe_pre_events.html',encoding='utf-8').read()
data=re.search(r'const PFX=\[.*?\nconst ITEMS=[^\n]*\n',old,re.S).group(0)
TYPES=json.load(open(W+'_types.json'))
SUM=json.load(open(W+'_wxsum.json'))
def b64(path,mime):
    return 'data:%s;base64,%s'%(mime,base64.b64encode(open(path,'rb').read()).decode())
ILL={k:b64(W+'ill/%s.webp'%k,'image/webp') for k in ['bunny_peek','bear_hanger','bunny_dance','bear_laptop','bunny_umbrella','bunny_sleep','sticker_strip']}
MDL={}
for g in TYPES:
    for o in g['opts']: o.pop('m',None)
if os.path.exists(W+'_missing.json'):
    MISSING=json.load(open(W+'_missing.json'))
else:
    MISSING=[[" Clean indoor dance shoes"," the only shoes are boots, Mary Janes, and slippers, none of which work in the studio; this issue Dance class for now you can only take class barefoot or in socks. "],
    [" Rain jacket / rain gear"," may below please bring rain gear on rainy days. in the wardrobe no rain protection outerwear, also no rain umbrella. Rusk the boots are not waterproof. "],
    [" Sneakers comfortable enough to stand in all night"," concert standing-room needs, currently can only use brown soft boots will do in a pinch. "]]

CSS=r'''
:root{--bow:#F9A8C6;--bg:#FFF1F6;--dot:#F7D2E1;--line:#F6C4D8;--deep:#D6457F;--soft:#FFDCEA;--ink:#4A1730;--muted:#8E6B7E;--chip:#FFF0F6}
[data-theme=lavender]{--bow:#CDB8F3;--bg:#F7F3FF;--dot:#E2D7F8;--line:#D9CBF3;--deep:#8A5BCB;--soft:#E8DDFB;--ink:#33204F;--muted:#7C6D95;--chip:#F3EDFF}
[data-theme=mint]{--bow:#9ADFC0;--bg:#EFFAF4;--dot:#C8EBD8;--line:#BCE4CE;--deep:#2A9A70;--soft:#D6F2E4;--ink:#1F3D31;--muted:#5F8174;--chip:#E9F8F0}
[data-theme=sky]{--bow:#9CCBF4;--bg:#EEF7FF;--dot:#C7E1F8;--line:#BBD9F3;--deep:#3B87D4;--soft:#D4E9FB;--ink:#1D3350;--muted:#62799A;--chip:#E8F3FD}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html{background:var(--bg)}
body{margin:0;min-height:100vh;color:var(--ink);background-color:var(--bg);background-image:radial-gradient(var(--dot) 1.6px,transparent 1.8px);background-size:22px 22px;transition:background-color .3s;font-family:-apple-system,BlinkMacSystemFont,"SF Pro Rounded","PingFang SC","Hiragino Sans GB","Microsoft YaHei","Noto Sans CJK SC","Segoe UI",Roboto,Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}
button,input{font-family:inherit}
.wrap{max-width:1000px;margin:0 auto;padding:16px 14px 44px}
/* header */
.top{position:relative;background:var(--card);border:2px solid var(--line);border-radius:26px;padding:16px 104px 14px 18px;margin-bottom:14px;min-height:104px}
.top h1{margin:0 0 3px;font-size:24px;line-height:32px;font-weight:900;letter-spacing:.5px}
.top .sub{margin:0;font-size:14px;line-height:21px;color:var(--muted);font-weight:500}
.peek{position:absolute;right:2px;top:50%;transform:translateY(-50%) scaleX(-1);width:82px;height:auto;pointer-events:none}
.dots{display:flex;align-items:center;gap:8px;margin-top:10px}
.dots button{width:20px;height:20px;border-radius:50%;border:2px solid #fff;box-shadow:0 0 0 1.5px var(--line);cursor:pointer;padding:0}
.dots button.on{box-shadow:0 0 0 2.5px var(--deep)}
.tabs{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:14px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:7px;min-height:50px;padding:0 10px;font-size:15px;font-weight:800;cursor:pointer;border-radius:999px;border:2px solid var(--line);background:var(--card);color:var(--muted);transition:transform .15s,background .2s;white-space:nowrap}
.btn:active{transform:scale(.97)}
.btn.on{background:var(--deep);border-color:var(--deep);color:#fff;box-shadow:0 8px 18px -8px var(--deep)}
.cnt{display:inline-block;min-width:28px;text-align:center;font-size:13px;line-height:22px;font-weight:800;padding:0 9px;border-radius:999px;background:var(--soft);color:var(--deep)}
.btn.on .cnt{background:rgba(255,255,255,.28);color:#fff}
.evv,.wdv{display:none}[data-view=events] .evv{display:block}[data-view=wardrobe] .wdv{display:block}
.panel{background:var(--card);border:2px solid var(--line);border-radius:26px;padding:16px 16px 14px;margin-bottom:14px}
.ph{display:flex;align-items:center;gap:10px;margin-bottom:12px}
.ph h2{margin:0;font-size:19px;line-height:28px;font-weight:900}
.badge{font-size:13px;font-weight:800;color:var(--deep);background:var(--soft);padding:3px 12px;border-radius:999px;white-space:nowrap}
.reset{margin-left:auto;background:none;border:0;color:var(--deep);font-size:15px;font-weight:700;cursor:pointer;padding:8px 4px}
.fl{font-size:13px;font-weight:800;color:var(--muted);margin:0 2px 8px}
.pills{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:14px}
.pill{display:inline-flex;align-items:center;gap:7px;min-height:42px;padding:0 8px 0 15px;font-size:15px;font-weight:700;cursor:pointer;border-radius:999px;border:2px solid var(--line);background:var(--card);color:var(--ink);transition:transform .15s}
.pill:active{transform:scale(.96)}
.pill .cnt{font-size:12px;line-height:20px;min-width:26px;padding:0 8px;background:var(--chip);color:var(--muted)}
.pill.on{background:var(--soft);border-color:var(--deep);color:var(--deep)}
.pill.on .cnt{background:var(--card);color:var(--deep)}
.fbar{margin:0 0 12px}
.fbar .pills{margin-bottom:0;flex-wrap:wrap;max-width:100%}
.fbar .pill{min-height:38px;font-size:14px;padding:0 6px 0 13px;gap:6px}

.top,.wnote,.panel,.gh,.opt{position:relative}
.dc{position:absolute;display:block;pointer-events:none;line-height:0;z-index:2}.dc svg{display:block;width:100%;height:auto;overflow:visible}
.bw-tc{top:-14px;left:50%;width:42px;margin-left:-21px}.bw-tl{top:-13px;left:14px;width:40px;transform:rotate(-14deg)}.bw-tr{top:-13px;right:16px;width:40px;transform:rotate(14deg)}
.ht{width:12px}.ht2{width:9px}
.hp1{top:-6px;right:34px;transform:rotate(14deg)}.hp2{bottom:-6px;left:26px;transform:rotate(-12deg)}.hp3{bottom:-5px;right:18px;transform:rotate(10deg)}.hp4{top:-5px;left:30px;transform:rotate(-10deg)}.hp5{top:40%;right:-6px;transform:rotate(18deg)}.hp6{top:55%;left:-6px;transform:rotate(-16deg)}
.dv{display:block;margin:24px auto 0;width:min(78%,300px);height:auto}
.gh{display:block;background:var(--card);border:2px solid var(--line);border-radius:26px;padding:16px 14px 14px;margin:30px 0 14px}
.gh .gtop{display:grid;grid-template-columns:auto 1fr;column-gap:12px;align-items:center}
.gh .gtop img{grid-row:1/3;width:62px;height:auto}.gh .gtop img.fl2{transform:scaleX(-1)}
.sess{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px}
.sc2{font-size:12px;line-height:18px;font-weight:600;color:var(--ink);background:var(--chip);border:1.5px solid var(--line);border-radius:999px;padding:2px 10px}
.sc2 b{font-weight:800;color:var(--deep);margin-right:3px}
.sc2.e{border-style:dashed;color:var(--deep);font-weight:800}
.gnote{margin-top:10px}
.opt{background:var(--card);border:2px solid var(--line);border-radius:26px;padding:20px 14px 16px;margin:0 0 18px}
.opt .evt .dt{padding:0 12px}
.opt h3{margin:8px 0 3px;font-size:17px;line-height:24px;font-weight:900;word-break:break-word}
.opt .fit{font-size:13px;line-height:19px;color:var(--muted);font-weight:600}.opt .fit b{color:var(--deep);font-weight:800}
.board.nm0{grid-template-columns:1fr}
@media(min-width:560px){.opt{padding:24px 20px 20px}}

/* tinder stack */
html,body{overflow-x:hidden}
.stkw{margin:0 0 6px}
.stk{position:relative;overflow:hidden;padding:24px 0 6px;margin:0 -14px;-webkit-user-select:none;user-select:none}
.deck{--ch:560px;position:relative;width:min(100%,440px);height:calc(var(--ch) + 34px);margin:0 auto}
.sc{position:absolute;left:4%;top:0;width:92%;height:var(--ch);background:var(--card);border:2px solid var(--line);border-radius:26px;padding:18px 12px 10px;display:flex;flex-direction:column;touch-action:pan-y;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none;will-change:transform;cursor:grab;box-shadow:0 12px 26px -16px rgba(190,60,115,.45);transform-origin:50% 100%;transition:transform .34s cubic-bezier(.22,.9,.3,1.05),opacity .25s;backface-visibility:hidden}
.sc.drag{transition:none;cursor:grabbing}
.sc.fly{transition:transform .42s cubic-bezier(.3,.1,.6,.9),opacity .42s}
.sc img{-webkit-user-drag:none;user-drag:none;pointer-events:none}
.sct{display:flex;align-items:center;gap:8px;min-width:0}
.sct .dt{flex:none;font-size:12px;line-height:22px;font-weight:900;color:#fff;background:var(--deep);border-radius:999px;padding:0 11px}
.sct .swx{min-width:0;font-size:12px;line-height:20px;font-weight:700;color:var(--muted);background:var(--chip);border-radius:999px;padding:0 10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sc h3{margin:8px 0 0;font-size:16px;line-height:22px;font-weight:900;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.smd{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;margin:8px 0}
.smd img{height:100%;max-width:100%;aspect-ratio:3/4;object-fit:cover;border-radius:18px;border:2px solid var(--line);background:var(--chip)}
.sc .cflat{margin:0;background:var(--chip);border-radius:16px;padding:8px}
.sc .cflat .og{grid-template-columns:repeat(4,minmax(0,1fr));gap:8px 6px}
.sc .oi .nm{font-size:10.5px;line-height:13px;-webkit-line-clamp:2}.sc .oi .sl{font-size:10.5px;line-height:14px}.sc .oi .co{display:none}
.sc .oi .img{border-radius:10px}.sc .oi.ms .img{font-size:14px}
.sc.nomd .cflat{flex:1;margin:10px 0 0;display:flex;align-items:center}.sc.nomd .cflat .og{width:100%;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px 10px}
.sc.nomd .oi .nm{font-size:12px;line-height:15px}.sc.nomd .oi .sl{font-size:12px}

.sc .cflat{margin:10px 0 0;padding:10px;flex:none}
.sc .cflat.c2 .img{aspect-ratio:10/9}
.sc .cflat.c4 .og{grid-template-columns:repeat(4,minmax(0,1fr));gap:10px 6px}.sc .cflat.c4 .oi .nm{font-size:10.5px;line-height:13px}.sc .cflat.c4 .oi .sl{font-size:10.5px}.sc .cflat.c4 .oi .co{font-size:10px}
.sc .cflat .og{width:100%;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px 10px}
.sc .cflat.c2 .og{grid-template-columns:repeat(2,minmax(0,1fr));gap:14px 12px}
.sc .oi .img{aspect-ratio:4/5;border-radius:14px}
.sc .oi .nm{font-size:12.5px;line-height:16px;-webkit-line-clamp:2}.sc .oi .sl{font-size:12px;line-height:16px}.sc .oi .co{display:block;font-size:11px;line-height:14px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sc .cflat:not(.c2):not(.c4) .oi .nm{font-size:11.5px;line-height:14px}
.sc .oi.ms .img{font-size:22px}

.sct .gtg{flex:none;font-size:12px;line-height:22px;font-weight:900;color:var(--deep);background:var(--soft);border-radius:999px;padding:0 11px}
.sct .dt{margin-left:auto}
.evb{margin-top:10px;background:var(--chip);border:1.5px solid var(--line);border-radius:16px;padding:8px 11px;display:flex;flex-direction:column;gap:5px}
.evb .evl{font-size:12.5px;line-height:17px;font-weight:600;color:var(--ink);min-width:0}
.evb .evl b{display:block;color:var(--deep);font-weight:900;font-size:13px}
.evb .evl span{font-weight:800}.evb .evl em{font-style:normal;color:var(--muted);font-weight:600}.evb .evl em:before{content:"  ·  "}
.evb.none{border-style:dashed}.evb.none .evl{color:var(--deep);font-weight:800;font-size:13px}
.sc .swx{margin-top:8px;align-self:flex-start;max-width:100%;font-size:12px;line-height:20px;font-weight:700;color:var(--muted);background:var(--chip);border-radius:999px;padding:0 10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sc h3{margin:10px 0 0;font-size:15px;line-height:21px;padding-top:9px;border-top:1.5px dashed var(--line)}
.sc .pal{margin:3px 0 0;font-size:12.5px;line-height:18px;font-weight:800;color:var(--deep)}
.wbtn{margin:8px auto 0;border:0;background:none;color:var(--deep);font-size:13px;font-weight:800;cursor:pointer;padding:4px 10px;flex:none}
.cwhy{position:absolute;inset:0;background:rgba(255,255,255,.97);border-radius:24px;padding:22px 16px 14px;display:none;flex-direction:column;gap:8px;z-index:6;overflow:hidden}
.sc.why .cwhy{display:flex}
.cwhy .fit,.cwhy .wsl{font-size:13px;line-height:19px;font-weight:600;color:var(--muted)}.cwhy .fit b{color:var(--deep)}
.cwhy p{margin:0;font-size:14px;line-height:21px;font-weight:500}
.cwhy .nt{margin:0}
.cwhy .wbtn{margin-top:auto}
.sc>.wbtn{margin-top:auto;padding-top:10px}
.stamp{position:absolute;top:50px;z-index:5;opacity:0;pointer-events:none;font-size:20px;line-height:1;font-weight:900;letter-spacing:1px;padding:8px 14px;border-radius:16px;border:3px solid;background:rgba(255,255,255,.88);display:flex;align-items:center;gap:5px}
.stamp svg{width:20px;height:18px}
.stamp.like{left:14px;color:var(--deep);border-color:var(--deep);transform:rotate(-14deg)}
.stamp.nope{right:14px;color:#9C6B87;border-color:#E8B5CE;transform:rotate(14deg)}
.sc.endc{display:none;align-items:center;justify-content:center;text-align:center;gap:10px;touch-action:auto;cursor:default;transition:opacity .35s;opacity:0;z-index:1}
.sc.endc.show{display:flex;opacity:1}
.sc.endc img{width:150px;height:auto}
.sc.endc h3{display:block;font-size:22px;line-height:30px;margin:0}
.sc.endc p{margin:0;font-size:13px;color:var(--muted);font-weight:600}
.again{border:0;background:var(--deep);color:#fff;font-size:16px;font-weight:800;border-radius:999px;padding:12px 26px;cursor:pointer;box-shadow:0 8px 18px -8px var(--deep)}
.sctl{display:flex;align-items:center;justify-content:center;gap:26px;margin:6px 0 4px}
.rb{width:58px;height:58px;border-radius:50%;border:2px solid var(--line);background:var(--card);color:var(--muted);display:inline-flex;align-items:center;justify-content:center;cursor:pointer;padding:0;box-shadow:0 8px 16px -8px rgba(190,60,115,.45);transition:transform .15s}
.rb:active{transform:scale(.92)}.rb svg{width:26px;height:26px}
.rb.lk{background:var(--deep);border-color:var(--deep);color:#fff}
.rb:disabled{opacity:.4;cursor:default}
.scn{min-width:64px;text-align:center;font-size:15px;font-weight:800;color:var(--ink)}
.lkrow{display:grid;grid-template-columns:56px 1fr auto;gap:12px;align-items:center;padding:8px 0;border-top:1.5px dashed var(--line)}
.lkrow:first-of-type{border-top:0}
.lkrow img{width:56px;height:74px;object-fit:cover;border-radius:12px;border:1.5px solid var(--line);background:var(--chip)}
.lkrow b{display:block;font-size:14px;line-height:19px;font-weight:800}.lkrow span{font-size:12px;color:var(--muted);font-weight:600}
.lkrow button{border:2px solid var(--line);background:var(--card);color:var(--deep);border-radius:999px;font-size:12px;font-weight:800;padding:6px 12px;cursor:pointer}
@media(min-width:560px){.sc{padding:20px 16px 12px}.sc .oi .nm{font-size:11.5px;line-height:14px}}
/* weather note */
.wnote{display:flex;gap:10px;align-items:flex-start;background:var(--card);border:2px solid var(--line);border-radius:24px;padding:12px 14px 10px 10px;margin-bottom:6px}
.wnote img{flex:none;width:64px;height:auto}
.wl{font-size:15px;font-weight:800;margin:2px 0 4px}
.wsum{font-size:13px;line-height:20px;font-weight:500}
.wdt summary{cursor:pointer;font-size:13px;font-weight:800;color:var(--deep);padding:6px 0 2px;list-style:none}.wdt summary::-webkit-details-marker{display:none}.wdt summary:after{content:" \25BE"}.wdt[open] summary:after{content:" \25B4"}
.wchips{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin:8px 0 6px}
.wc{background:var(--chip);border-radius:14px;padding:6px 10px;min-width:0}
.wc b{display:block;font-size:12px;line-height:17px;font-weight:800}
.wc span{display:block;font-size:11.5px;line-height:16px;color:var(--muted);font-weight:600}
.wsrc{font-size:11.5px;line-height:17px;color:var(--muted);font-weight:500}
/* groups */
.gh .gt{display:flex;align-items:center;gap:10px}
.gh h2{margin:0;font-size:21px;line-height:28px;font-weight:900}
.gh p{margin:2px 0 0;font-size:13px;line-height:19px;color:var(--muted);font-weight:600}
.gsep{display:block;margin:20px auto 0;width:min(70%,300px);height:auto;opacity:.95}
/* event card */
.tag{align-self:flex-start;font-size:12px;line-height:20px;font-weight:800;padding:0 10px;border-radius:999px}
.ev{background:var(--card);border:2px solid var(--line);border-radius:26px;padding:14px 14px 15px;margin:0 0 14px}
.evt{display:flex;align-items:center;flex-wrap:wrap;gap:6px 8px}
.evt .dt{font-size:13px;line-height:22px;font-weight:900;color:#fff;background:var(--deep);border-radius:999px;padding:0 11px}
.evt .tm{font-size:14px;line-height:20px;font-weight:800;color:var(--deep)}
.ev h3{margin:8px 0 2px;font-size:17px;line-height:24px;font-weight:900;word-break:break-word}
.ev .pl{font-size:13px;line-height:19px;color:var(--muted);font-weight:600}
.wx{margin:10px 0 12px;background:var(--chip);border-radius:14px;padding:7px 12px;font-size:13px;line-height:19px;font-weight:600}
.board{display:grid;gap:12px}
.mdl{justify-self:center;width:min(62%,230px)}
.mdl img{display:block;width:100%;aspect-ratio:3/4;object-fit:cover;border-radius:22px;border:2px solid var(--line);background:var(--chip)}
.flat{background:var(--chip);border-radius:20px;padding:10px}
.og{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px 8px}
.oi{min-width:0;display:flex;flex-direction:column;gap:3px;color:var(--ink);text-decoration:none}
a.oi:hover .img{border-color:var(--deep)}
.img{width:100%;aspect-ratio:1/1;overflow:hidden;display:flex;align-items:center;justify-content:center;background:var(--card)}
.img img{width:100%;height:100%;object-fit:cover;display:block}
.oi .img{border-radius:14px;border:1.5px solid var(--line);font-size:11px;color:var(--muted);font-weight:700}
.oi .sl{font-size:11px;line-height:15px;font-weight:800;color:var(--deep)}
.oi .nm{font-size:11.5px;line-height:15px;font-weight:700;display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden;word-break:break-word}
.oi .co{font-size:11px;line-height:15px;color:var(--muted);font-weight:600}
.oi .co em{font-style:normal;color:#9A6400}
.oi.ms .img{border:2px dashed var(--deep);background:var(--chip);color:var(--deep);font-size:18px;font-weight:900}
.oi.ms .nm{color:var(--deep)}
.why{margin-top:12px;font-size:14px;line-height:21px;font-weight:500}
.why b{color:var(--deep);font-weight:800;margin-right:4px}
.nt{margin-top:10px;font-size:13px;line-height:19px;font-weight:700;color:#9A6400;background:#FFF6DC;border-radius:12px;padding:6px 12px}
.plh{font-size:14px;font-weight:800;margin:14px 2px 8px}
.sws{display:flex;flex-direction:column;gap:10px}
.sw{border:2px solid var(--line);border-radius:20px;padding:11px 12px 12px;background:var(--card)}
.sw .st{display:flex;flex-wrap:wrap;align-items:baseline;gap:2px 8px}
.sw .st b{font-size:15px;line-height:21px;font-weight:900}
.sw .st span{font-size:13px;font-weight:800;color:var(--deep)}
.sw .sp{font-size:12px;line-height:18px;color:var(--muted);font-weight:600}
.sw .sc{margin:6px 0 8px;font-size:13px;line-height:19px;font-weight:500}
.sw .wx{margin:6px 0 8px;padding:5px 10px;font-size:12px;line-height:17px}
.sbd{display:grid;grid-template-columns:104px 1fr;gap:10px;align-items:start}
.sbd.nm0{grid-template-columns:1fr}
.sbd .mdl{width:100%}.sbd .mdl img{border-radius:16px}
.sbd .og{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.sw .flat{padding:8px}
.mlist{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:10px}
.mlist li{display:flex;gap:10px;align-items:flex-start;font-size:14px;line-height:21px;font-weight:500}
.mlist li:before{content:"missing";flex:none;width:28px;height:28px;margin-top:-2px;border:2px dashed var(--deep);border-radius:9px;color:var(--deep);font-size:13px;line-height:24px;text-align:center;font-weight:900}
.mlist b{font-weight:800}
.mbox{display:grid;grid-template-columns:auto 1fr;gap:12px;align-items:start}.mbox img{width:84px;height:auto;margin-top:4px}
.sd{margin-top:14px;font-size:12px;line-height:18px;color:var(--muted);font-weight:500;padding:0 4px}
/* wardrobe */
.wh{display:flex;align-items:center;gap:12px;margin-bottom:12px}
.wh img{width:62px;height:auto;flex:none}
#q{width:100%;min-height:50px;border:2px solid var(--line);border-radius:20px;background:var(--card);color:var(--ink);font-size:16px;font-weight:600;padding:0 18px;outline:none;transition:border-color .2s,box-shadow .2s}
#q::placeholder{color:#B8A2AF;font-weight:500}
#q:focus{border-color:var(--deep);box-shadow:0 0 0 4px var(--soft)}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.empty{display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center;padding:26px 16px;color:var(--muted);font-size:15px;font-weight:700;background:var(--card);border:2px solid var(--line);border-radius:26px}.empty img{width:150px;height:auto}
.card{display:flex;flex-direction:column;gap:9px;background:var(--card);border:2px solid var(--line);border-radius:24px;padding:9px 9px 12px;color:var(--ink);text-decoration:none;min-width:0;transition:transform .15s,border-color .2s}
a.card:active{transform:scale(.97)}
a.card:hover{border-color:var(--deep);transform:translateY(-2px)}
.card .img{border-radius:17px;background:var(--chip);font-size:12px;color:var(--muted);font-weight:700}
.body{display:flex;flex-direction:column;gap:7px;padding:0 4px}
.name{font-size:15px;line-height:21px;font-weight:800;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;word-break:break-word;min-height:42px}
.chips{display:flex;flex-wrap:wrap;gap:5px}
.chip{font-size:12px;line-height:20px;font-weight:600;background:var(--chip);color:var(--muted);border-radius:999px;padding:0 10px}
.chip.st{background:var(--card);border:1.5px solid var(--line);line-height:17px}
.ft{text-align:center;margin:22px 8px 0;font-size:13px;line-height:20px;color:var(--muted);font-weight:500}
@media(min-width:560px){.wrap{padding-top:24px}.top{padding-right:140px}.peek{width:112px}.board{grid-template-columns:220px 1fr;align-items:start}.mdl{width:100%}.og{grid-template-columns:repeat(3,minmax(0,1fr))}.grid{grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:14px}.wchips{grid-template-columns:repeat(4,1fr)}.ev{padding:18px 20px 20px}.top h1{font-size:28px;line-height:36px}}
/* feedback buttons: Adopt / Try another look */
.fbrow{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:10px 0 0;flex:none}
.fbtn{min-height:46px;border-radius:999px;font-size:15px;font-weight:800;cursor:pointer;padding:0 10px;transition:transform .15s,background .2s;white-space:nowrap;touch-action:manipulation}
.fbtn:active{transform:scale(.96)}
.fbtn.pri{background:var(--deep);border:2px solid var(--deep);color:#fff;box-shadow:0 8px 16px -8px var(--deep)}
.fbtn.pri.done{background:var(--soft);color:var(--deep);box-shadow:none}
.fbtn.sec{background:var(--card);border:2px solid var(--bow);color:var(--deep)}
.fbtn.sec:disabled,.fbtn.sec.end{border-style:dashed;border-color:var(--line);color:var(--muted);cursor:default;transform:none}
.fbn{flex:none;min-height:18px;margin:6px 4px 0;font-size:12px;line-height:18px;font-weight:600;color:var(--muted);text-align:center;opacity:0;transition:opacity .4s}
.fbn.show{opacity:1}
.fbbk{flex:none;text-align:center;margin-top:2px}
.fbback{border:0;background:none;color:var(--deep);font-size:12px;font-weight:800;cursor:pointer;padding:2px 6px;margin-left:4px}
.sc.swapin>*:not(.stamp):not(.dc){animation:fbin .38s ease}
@keyframes fbin{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
@media(prefers-reduced-motion:reduce){.sc.swapin>*:not(.stamp):not(.dc){animation:none}}
.fbst{margin-top:8px}
.camrow{display:flex;align-items:center;gap:10px;margin:8px 0 0}
.fbtn.cam{flex:1;min-height:40px;font-size:14px;background:var(--card);border:2px dashed var(--bow);color:var(--deep)}
.camtag{font-size:12px;font-weight:800;color:var(--deep);white-space:nowrap}
.pfab{position:fixed;right:14px;bottom:calc(16px + env(safe-area-inset-bottom,0px));z-index:40;min-height:50px;padding:0 18px;border-radius:999px;border:2px solid #fff;background:var(--deep);color:#fff;font-size:18px;font-weight:800;cursor:pointer;box-shadow:0 10px 22px -8px var(--deep);display:flex;align-items:center;touch-action:manipulation}
.pfab span{font-size:14px;margin-left:2px}
.pfabt{position:fixed;right:14px;bottom:calc(74px + env(safe-area-inset-bottom,0px));z-index:40;background:var(--card);border:2px solid var(--line);color:var(--deep);font-size:13px;font-weight:800;padding:6px 12px;border-radius:999px;opacity:0;pointer-events:none;transition:opacity .3s}
.pfabt.show{opacity:1}
.pov{position:fixed;inset:0;z-index:100;background:rgba(74,23,48,.45);display:flex;align-items:flex-end;justify-content:center}
.ppn{width:100%;max-width:560px;max-height:92vh;overflow:auto;background:var(--card);border-radius:26px 26px 0 0;padding:16px 16px calc(18px + env(safe-area-inset-bottom,0px));border:2px solid var(--line);border-bottom:0}
.pth{display:flex;align-items:center}.pth h2{margin:0;font-size:19px;flex:1}
.pcl{border:0;background:var(--soft);color:var(--deep);width:34px;height:34px;border-radius:50%;font-size:15px;font-weight:800;cursor:pointer}
.phint{margin:6px 0 10px;font-size:13px;line-height:19px;font-weight:600;color:var(--muted)}
.pfl{font-size:13px;font-weight:800;color:var(--muted);margin:2px 2px 8px}
.pfix{font-size:15px;font-weight:800;margin:0 0 10px;color:var(--ink)}
.ppn .pills{margin-bottom:10px}.ppn .pill{padding:0 14px;min-height:38px;font-size:14px}
.pnote{width:100%;border:2px solid var(--line);border-radius:16px;padding:10px 12px;font-size:15px;color:var(--ink);resize:none;margin-bottom:10px;background:var(--card)}
.pgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.pth1{position:relative;aspect-ratio:1/1;border-radius:16px;overflow:hidden;background:var(--soft)}
.pth1 img{width:100%;height:100%;object-fit:cover;display:block}
.prm{position:absolute;top:4px;right:4px;width:26px;height:26px;border-radius:50%;border:0;background:rgba(74,23,48,.65);color:#fff;font-size:12px;cursor:pointer}
.padd{aspect-ratio:1/1;border-radius:16px;border:2px dashed var(--bow);background:var(--chip);color:var(--deep);font-size:26px;font-weight:800;cursor:pointer}
.pcnt{font-size:12px;font-weight:700;color:var(--muted);margin:8px 2px 0}
.perr{min-height:16px;font-size:12px;font-weight:700;color:#C2386F;margin:2px}
.prow{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:10px;position:sticky;bottom:calc(-18px - env(safe-area-inset-bottom,0px));background:var(--card);padding:8px 0 4px}
.prow .fbtn:disabled{opacity:.45;box-shadow:none}
.pdone{font-size:20px;font-weight:900;color:var(--deep);text-align:center;margin:6px 0}
.ppriv{font-size:12px;color:var(--muted);text-align:center;margin:10px 0 0}

/* ===================== BLACK-PINK SIMPLE SKIN (light theme overrides at the end) ===================== */
html:root{--bow:#FF5BA8;--bg:#121014;--dot:#2A1A22;--line:#4A2A3A;--deep:#FF5BA8;--soft:#3A1A2A;--ink:#FFF6F8;--muted:#C9A0B0;--chip:#22161C;--card:#1C1418;--hot:#FF5BA8;--hot2:#FF3EA5;--blk:#1A0A10}
html{background:#121014}
body{background:#121014;background-image:none;color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Hiragino Sans GB","Noto Sans CJK SC","Microsoft YaHei",sans-serif}
.wrap{max-width:520px;padding:0 0 90px}
.wdv{padding:0 14px}
.panel,.card,.ppn,.wnote,.gh{border-color:var(--line)}
#q{background:#1C1418;color:var(--ink);border-color:var(--line)}
.card .img,.img{background:#2A1E24}
.pill{background:#1C1418;color:var(--ink);border-color:var(--line)}
.pill.on{background:var(--hot);border-color:var(--hot);color:#fff}.pill.on .cnt{background:rgba(255,255,255,.25);color:#fff}
.pill .cnt{background:#2A1E24;color:var(--muted)}
.chip{background:#2A1E24;color:var(--muted)}
.prow{background:var(--card)}
.pov{background:rgba(10,5,8,.72)}
.fbtn.pri{background:var(--hot);border-color:var(--hot);color:#fff}
.fbtn.sec{background:#1C1418;color:var(--ink)}
.pfab{background:var(--blk);border:2px solid var(--hot);box-shadow:0 5px 0 #8B1A4A;color:#fff;bottom:calc(14px + env(safe-area-inset-bottom,0px))}
.pfab.hide{opacity:0;pointer-events:none;transform:translateY(20px)}
.pfab{transition:opacity .25s,transform .25s}
.pfabt{background:var(--card)}
.dc{display:none}
.zprev{display:inline-block;font:900 9px/1 "Inter Tight",-apple-system,"PingFang SC",sans-serif;letter-spacing:.1em;color:var(--blk);background:#FFE45C;padding:3px 6px;border-radius:4px;margin-left:6px;transform:rotate(-3deg)}

/* top bar */
.ztop{display:flex;align-items:center;gap:8px;padding:10px 12px 8px;background:#121014}
.ztop .zb{display:flex;align-items:center;gap:5px;min-width:0;flex:1;overflow:hidden;font:900 15px/1.1 -apple-system,"PingFang SC",sans-serif;color:#FFF6F8;white-space:nowrap}
.ztop .zb img{width:30px;height:auto;transform:scaleX(-1)}
.zseg{display:flex;background:#1C1418;border-radius:999px;padding:3px;box-shadow:0 0 0 1.5px #3A2430}
.zseg button{border:0;background:none;color:#C9A0B0;font:800 13px/1 -apple-system,"PingFang SC",sans-serif;padding:9px 9px;border-radius:999px;cursor:pointer;white-space:nowrap}
.zseg button b{font:900 11px "Inter Tight",sans-serif;margin-left:4px;opacity:.8}
.zseg button.on{background:var(--hot);color:#fff;box-shadow:0 3px 0 #8B1A4A}

/* tail panels on dark */
.ztail{padding:18px 14px 0}
.ztail .wnote,.ztail .panel{background:#1C1418;border:2px solid #3A2430;border-radius:22px}
.ztail .wnote img,.ztail .mbox img{filter:none}
.ztail .sd{color:#9C7B8A}
.ztail h2{color:#FFF6F8}
.zsec{font:400 22px/1 "ZCOOL KuaiLe",-apple-system,"PingFang SC",sans-serif;color:var(--hot);margin:6px 2px 12px;transform:rotate(-1.5deg)}
.zempty{padding:60px 20px;text-align:center;color:#C9A0B0;font:800 15px -apple-system,"PingFang SC",sans-serif}
.zempty img{width:110px;display:block;margin:0 auto 12px}
/* quiet header: tiny BUNNY wordmark, muted tabs */
.ztop{padding:calc(8px + env(safe-area-inset-top,0px)) 14px 6px;gap:6px}
.ztop .zb{font:800 13px/1 -apple-system,"PingFang SC",sans-serif;color:#C9A0B0;gap:6px}
.ztop .zb img{width:22px}
.ztop .zb span:first-of-type:before{content:"BUNNY";font:400 19px/1 Anton,Impact,sans-serif;color:var(--hot);letter-spacing:.04em;margin-right:7px;vertical-align:-2px}
.zseg{background:none;box-shadow:none;padding:0;gap:2px}
.zseg button{font:700 12px/1 -apple-system,"PingFang SC",sans-serif;padding:7px 9px;color:#8E6F7D}
.zseg button b{display:none}
.zseg button.on{background:#2A1A22;color:#FFD3E6;box-shadow:none}
html[data-view=events] .pfab,html[data-view=events] .pfabt{display:none}
.pfab{width:52px;height:52px;min-height:52px;padding:0;border-radius:50%;font-size:22px;justify-content:center;right:12px}.pfab span{display:none}

/* event chips */
.sstripw{padding:2px 0 8px}
.sstrip{display:flex;gap:7px;overflow-x:auto;padding:2px 14px;scrollbar-width:none;-webkit-overflow-scrolling:touch;align-items:center}
.sstrip::-webkit-scrollbar{display:none}
.sflt{flex:none;width:38px;height:38px;border-radius:50%;border:0;background:#1F151A;color:#C9A0B0;display:flex;align-items:center;justify-content:center;cursor:pointer}
.sflt.on{background:#FFD3E6;color:#1A0A10}
.sch{flex:none;display:flex;flex-direction:column;align-items:flex-start;gap:3px;border:0;cursor:pointer;background:#1F151A;color:#E9D3DC;border-radius:14px;padding:6px 12px 7px;max-width:160px;text-align:left;transition:background .2s,color .2s}
.sch i{font:800 10px/1 "Inter Tight",-apple-system,sans-serif;letter-spacing:.06em;color:#9C7B8A;font-style:normal}
.sch span{font:700 12.5px/1.15 -apple-system,"PingFang SC",sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:136px}
.sch.on{background:var(--hot);color:#fff}.sch.on i{color:#FFE3EF}
.sscn{display:none;flex-wrap:wrap;gap:7px;padding:8px 14px 2px}.sscn.show{display:flex}
.sscn .pill{min-height:34px;font-size:13px;padding:0 6px 0 12px}

/* card */
#zissue{padding:0 14px;perspective:1200px}
.scard{position:relative}
.scard.flip .sphw{animation:sflip .55s cubic-bezier(.3,1.3,.5,1) both;transform-origin:50% 100%}
.scard.flip .sths .sth{animation:sup .4s ease both}
.scard.flip .sths .sth:nth-child(2){animation-delay:.05s}.scard.flip .sths .sth:nth-child(3){animation-delay:.1s}.scard.flip .sths .sth:nth-child(4){animation-delay:.15s}.scard.flip .sths .sth:nth-child(5){animation-delay:.2s}
.scard.nx .sphw{animation:snx .45s cubic-bezier(.2,.9,.3,1) both}.scard.pv .sphw{animation:spv .45s cubic-bezier(.2,.9,.3,1) both}
@keyframes sflip{0%{transform:rotateY(-70deg) scale(.94);opacity:.2}100%{transform:none;opacity:1}}
@keyframes snx{from{transform:translateX(60px);opacity:0}}@keyframes spv{from{transform:translateX(-60px);opacity:0}}
@keyframes sup{from{transform:translateY(10px);opacity:0}}
.sphw{position:relative;padding-top:22px}
.speek{position:absolute;top:0;right:30px;width:58px;height:auto;z-index:1;animation:speek 3.6s ease-in-out infinite;transform-origin:50% 100%}
@keyframes speek{0%,62%,100%{transform:translateY(16px)}72%,90%{transform:translateY(0)}}
.sph{position:relative;z-index:2;height:clamp(300px,calc(100svh - 336px),520px);border-radius:28px;overflow:hidden;background:#fff;box-shadow:0 0 0 1.5px #3A2430,0 22px 40px -18px rgba(255,91,168,.35);touch-action:pan-y;transition:transform .25s}
.sph.drag{transition:none}
.shero{width:100%;height:100%;object-fit:contain;object-position:center 30%;display:block;pointer-events:none;-webkit-user-drag:none}
.sno{display:flex;align-items:center;justify-content:center;height:100%;background:#1F151A}.sno img{width:110px}
.stag{position:absolute;left:12px;top:12px;font:700 11.5px/1 -apple-system,"PingFang SC",sans-serif;color:#fff;background:rgba(18,16,20,.72);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);padding:7px 10px;border-radius:999px}
.stag b{font:800 11px "Inter Tight",sans-serif;color:#FFB3D6;margin-left:3px}
.slike{position:absolute;right:12px;top:10px;width:40px;height:40px;border-radius:50%;border:0;background:rgba(18,16,20,.72);color:#fff;display:flex;align-items:center;justify-content:center;cursor:pointer}
.slike svg{width:20px;height:20px}.slike.on{background:var(--hot)}.slike.on svg{fill:#fff}
.sinfo{position:absolute;left:0;right:0;bottom:0;padding:44px 16px 14px;background:linear-gradient(to top,rgba(18,16,20,.92) 0,rgba(18,16,20,.7) 55%,rgba(18,16,20,0))}
.sinfo h2{margin:5px 0 0;font:900 25px/1.12 -apple-system,"PingFang SC",sans-serif;color:#fff;letter-spacing:-.01em;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.swhen{display:flex;align-items:center;flex-wrap:wrap;gap:6px;font:700 12.5px/1 -apple-system,"PingFang SC",sans-serif;color:#FFD3E6}
.sbadge{font:900 10px/1 "Inter Tight",sans-serif;letter-spacing:.12em;background:var(--hot);color:#fff;padding:4px 7px;border-radius:6px}
.swx{font:700 11px/1 -apple-system,"PingFang SC",sans-serif;color:#E9D3DC;background:rgba(255,255,255,.12);padding:4px 8px;border-radius:999px}

/* thumbs */
.sths{display:flex;justify-content:center;gap:12px;padding:14px 0 4px}
.sth{border:0;background:none;padding:0;display:flex;flex-direction:column;align-items:center;gap:5px;cursor:pointer;color:#C9A0B0}
.sthi{width:54px;height:54px;border-radius:50%;overflow:hidden;background:#fff;box-shadow:0 0 0 2px #2A1A22;display:block;transition:transform .15s,box-shadow .15s}
.sthi img{width:100%;height:100%;object-fit:cover;display:block}
.sthi .zph0{display:flex;align-items:center;justify-content:center;height:100%;font:800 15px -apple-system,sans-serif;color:#C2386F}
.sth:active .sthi{transform:scale(.92)}.sth:focus-visible .sthi{box-shadow:0 0 0 2px var(--hot)}
.sth em{font:700 11px/1 -apple-system,"PingFang SC",sans-serif;font-style:normal}
.sline{display:flex;align-items:center;justify-content:center;gap:10px;padding:6px 0 10px;font:600 11.5px/1 -apple-system,"PingFang SC",sans-serif;color:#8E6F7D}
.sline b{color:#C9A0B0}
.sline button{border:0;background:none;color:#FFB3D6;font:700 11.5px/1 -apple-system,"PingFang SC",sans-serif;padding:4px 2px;cursor:pointer}

/* 3 buttons */
.sbtns{display:grid;grid-template-columns:56px 1fr 1.5fr;gap:10px}
.sbtn{height:54px;border-radius:18px;border:0;cursor:pointer;font:800 16px/1 -apple-system,"PingFang SC",sans-serif;display:flex;align-items:center;justify-content:center;gap:6px;transition:transform .12s;position:relative}
.sbtn:active{transform:scale(.96)}
.scam{background:#1F151A;color:#fff;font-size:22px;box-shadow:0 0 0 1.5px #3A2430}
.scamtag{position:absolute;top:-7px;right:-8px;font:800 9.5px/1 -apple-system,sans-serif;font-style:normal;background:#FFD3E6;color:#1A0A10;padding:3px 5px;border-radius:999px;white-space:nowrap}
.sadopt{background:#1F151A;color:#FFD3E6;box-shadow:0 0 0 1.5px #3A2430}
.sadopt.done{background:#FFD3E6;color:#1A0A10;box-shadow:none}
.sswap{background:var(--hot);color:#fff;box-shadow:0 8px 22px -8px rgba(255,91,168,.8)}
.sswap span{display:inline-block;transition:transform .5s}.sswap:active span{transform:rotate(180deg)}
.scard .fbn{text-align:center;min-height:0;font:600 12px -apple-system,"PingFang SC",sans-serif;color:#FFB3D6;margin-top:6px}

/* More */
.smorebox{display:none;margin:10px 14px 0;padding:14px 16px;background:#1C1418;border-radius:20px;box-shadow:0 0 0 1.5px #2A1A22;font:500 13px/1.6 -apple-system,"PingFang SC",sans-serif;color:#E9D3DC}
.smorebox.show{display:block;animation:sup .3s ease both}
.smorebox b{color:#FF8CC2;font-weight:800;margin-right:6px}.smorebox div+div{margin-top:5px}
.smt{font:800 15px/1.3 -apple-system,"PingFang SC",sans-serif;color:#fff;margin-bottom:6px}
.sextra{margin:26px 14px 0}
.sextra summary{list-style:none;cursor:pointer;text-align:center;font:600 12px -apple-system,"PingFang SC",sans-serif;color:#6E5561;padding:8px}
.sextra summary::-webkit-details-marker{display:none}
.sextra .ztail{padding:8px 0 0}

/* name sheet */
.ssheetbg{position:fixed;inset:0;z-index:80;background:rgba(8,4,6,0);display:flex;align-items:flex-end;transition:background .25s}
.ssheetbg.show{background:rgba(8,4,6,.55)}
.ssheet{position:relative;width:100%;max-width:520px;margin:0 auto;background:#1C1418;border-radius:26px 26px 0 0;padding:22px 18px calc(22px + env(safe-area-inset-bottom,0px));display:flex;gap:14px;align-items:center;transform:translateY(100%);transition:transform .32s cubic-bezier(.2,.9,.3,1);box-shadow:0 -1px 0 #3A2430}
.ssheetbg.show .ssheet{transform:none}
.sgrab{position:absolute;top:8px;left:50%;width:36px;height:4px;margin-left:-18px;border-radius:2px;background:#3A2430}
.ssi{flex:none;width:92px;height:92px;border-radius:18px;overflow:hidden;background:#F4EEF0}.ssi img{width:100%;height:100%;object-fit:cover}
.ssi .zph0{display:flex;align-items:center;justify-content:center;height:100%;color:#C2386F;font-weight:800}
.sst{min-width:0;display:flex;flex-direction:column;gap:5px;padding-right:22px}
.sst em{font:700 11.5px/1 -apple-system,"PingFang SC",sans-serif;font-style:normal;color:#FF8CC2}
.sst b{font:800 15.5px/1.3 -apple-system,"PingFang SC",sans-serif;color:#fff;word-break:break-word}
.sst small{font:600 11.5px -apple-system,"PingFang SC",sans-serif;color:#FFE45C}
.sst a{align-self:flex-start;margin-top:4px;font:700 12.5px -apple-system,"PingFang SC",sans-serif;color:#1A0A10;background:#FFD3E6;padding:7px 12px;border-radius:999px;text-decoration:none}
.sclose{position:absolute;right:12px;top:12px;width:32px;height:32px;border-radius:50%;border:0;background:#2A1A22;color:#C9A0B0;font-size:18px;cursor:pointer}
@media(prefers-reduced-motion:reduce){.speek,.scard.flip .sphw,.scard.nx .sphw,.scard.pv .sphw,.sth{animation:none!important}}
.zsec{font:800 13px -apple-system,"PingFang SC",sans-serif;color:#FF8CC2;margin:4px 2px 10px}

/* ===================== LIGHT THEME (cream + near-black + hot pink). Contrast vs #FFF8FA: ink 17.3, muted #6B4A58 7.3, pink text #B0125F 6.5; white on #D81B72 4.9 ===================== */
html:root{--bow:#D81B72;--bg:#FFF8FA;--dot:#FFE0EE;--line:#1A1418;--deep:#D81B72;--soft:#FFE0EE;--ink:#1A1418;--muted:#6B4A58;--chip:#FFFFFF;--card:#FFFFFF;--hot:#D81B72;--hot2:#B0125F;--blk:#1A1418}
html{background:#FFF8FA}
body{background:#FFF8FA;color:#1A1418}
#q{background:#fff;color:#1A1418;border-color:#1A1418}
.card .img,.img{background:#FFF0F5}
.pill{background:#fff;color:#1A1418;border-color:#1A1418}
.pill .cnt{background:#FFE0EE;color:#1A1418}
.pill.on{background:#1A1418;border-color:#1A1418;color:#fff}.pill.on .cnt{background:#D81B72;color:#fff}
.chip{background:#FFE0EE;color:#1A1418}
.prow{background:#fff}
.pov{background:rgba(26,20,24,.45)}
.fbtn.pri{background:#D81B72;border-color:#D81B72;color:#fff}
.fbtn.sec{background:#fff;color:#1A1418}
.pfab{background:#1A1418;border:2px solid #D81B72;box-shadow:0 5px 0 #B0125F;color:#fff}
.pfabt{background:#fff;color:#B0125F}
.panel,.card,.ppn,.wnote,.gh{background:#fff;border-color:#1A1418}
.ztop{background:#FFF8FA}
.ztop .zb{color:#1A1418}
.ztop .zb span:first-of-type:before{color:#D81B72}
.zprev{background:#1A1418;color:#FFD3E6}
.zseg button{color:#6B4A58}
.zseg button.on{background:#1A1418;color:#fff}
.sflt{background:#fff;color:#1A1418;box-shadow:inset 0 0 0 1.5px #1A1418}
.sflt.on{background:#1A1418;color:#fff}
.sch{background:#fff;color:#1A1418;box-shadow:inset 0 0 0 1.5px #1A1418}
.sch i{color:#6B4A58}
.sch.on{background:#1A1418;color:#fff;box-shadow:none}.sch.on i{color:#FFB3D6}
.sph{background:#fff;box-shadow:0 0 0 1.5px #1A1418,0 18px 34px -18px rgba(216,27,114,.45)}
.sinfo{background:linear-gradient(to top,rgba(26,20,24,.9) 0,rgba(26,20,24,.72) 55%,rgba(26,20,24,0))}
.swhen{color:#FFE0EE}
.sbadge{background:#D81B72}
.stag{background:rgba(26,20,24,.82)}
.slike{background:rgba(26,20,24,.82)}.slike.on{background:#D81B72}
.sth{color:#1A1418}
.sthi{background:#fff;box-shadow:0 0 0 1.5px #1A1418}
.sthi .zph0,.ssi .zph0{color:#B0125F}
.sline{color:#6B4A58}.sline b{color:#1A1418}
.sline button{color:#B0125F}
.scam{background:#fff;color:#1A1418;box-shadow:inset 0 0 0 1.5px #1A1418}
.scamtag{background:#1A1418;color:#FFD3E6}
.sadopt{background:#1A1418;color:#fff;box-shadow:none}
.sadopt.done{background:#FFE0EE;color:#1A1418;box-shadow:inset 0 0 0 1.5px #1A1418}
.sswap{background:#D81B72;color:#fff;box-shadow:0 8px 20px -8px rgba(216,27,114,.7)}
.scard .fbn{color:#B0125F}
.smorebox{background:#fff;box-shadow:inset 0 0 0 1.5px #1A1418;color:#1A1418}
.smorebox b{color:#B0125F}.smt{color:#1A1418}
.sextra summary{color:#6B4A58}
.ztail .wnote,.ztail .panel{background:#fff;border:1.5px solid #1A1418}
.ztail .sd{color:#6B4A58}.ztail h2{color:#1A1418}
.zsec{color:#B0125F}
.zempty{color:#6B4A58}
.ssheetbg.show{background:rgba(26,20,24,.4)}
.ssheet{background:#fff;box-shadow:0 -1.5px 0 #1A1418}
.sgrab{background:#E8D5DD}
.ssi{background:#FFF0F5;box-shadow:inset 0 0 0 1.5px #1A1418}
.sst em{color:#B0125F}.sst b{color:#1A1418}.sst small{color:#8A5A00}
.sst a{background:#1A1418;color:#fff}
.sclose{background:#FFE0EE;color:#1A1418}

'''
JS=r'''
const TYPES=/*TYPES*/;
const PO=/*POOL*/;
const WSUM=/*WSUM*/;const WINTRO=/*WINTRO*/;const WSRC=/*WSRC*/;const WTAIL=/*WTAIL*/;
const MISSING=/*MISSING*/;
var NOPT=0;
const ILL=/*ILL*/;
const THEMES=[{k:"pink",c:"#F7A6C4",n:" pink"},{k:"lavender",c:"#B79CE8",n:" lavender"},{k:"mint",c:"#7FD3AE",n:" mint"},{k:"sky",c:"#82BDF0",n:" sky"}];
const TKEY="yidanWardrobeTheme",VKEY="yidanWardrobeView",TCOLOR={pink:"#FFF1F6",lavender:"#F7F3FF",mint:"#EFFAF4",sky:"#EEF7FF"};
const CATS=[["t"," top"],["b"," bottoms"],["u"," romper"],["d"," dress"],["e"," set"],["o"," outerwear"],["a"," accessories"],["l"," socks"],["s","shoes"],["g","bag"],["w"," swimwear"],["i"," lingerie"]].map(function(a){return{k:a[0],label:a[1]};});
const CLASSES=[["all"," All"],["h"," Heels class"],["j"," Jazz class"],["b"," Works for either class"],["s"," everyday"]].map(function(a){return{k:a[0],label:a[1]};});
const TAGS={h:{label:" Heels class",bg:"#FFE0EC",fg:"#C2386F"},j:{label:" Jazz class",bg:"#EBE2FF",fg:"#6A45B8"},b:{label:" Works for either class",bg:"#FFEFC7",fg:"#9A6400"},s:{label:" everyday",bg:"#EEF0F2",fg:"#6B7280"}};
function inClass(t,f){if(f==="all")return true;if(f==="h")return t==="h"||t==="b";if(f==="j")return t==="j"||t==="b";return t===f;}
var cls="all",cat="all",q="",theme="pink",evf="all",view=document.documentElement.getAttribute("data-view")||"events";
try{var sv=localStorage.getItem(TKEY);if(sv&&THEMES.some(function(t){return t.k===sv;}))theme=sv;}catch(e){}
function el(tag,cn,txt){var e=document.createElement(tag);if(cn)e.className=cn;if(txt!=null)e.textContent=txt;return e;}
function im(src,cn,alt){var i=document.createElement("img");i.src=src;i.alt=alt||"";if(cn)i.className=cn;return i;}
function applyTheme(){document.documentElement.setAttribute("data-theme",theme);var mc=document.querySelector('meta[name="theme-color"]');if(mc)mc.setAttribute("content",TCOLOR[theme]);
var box=document.getElementById("dots");box.innerHTML="";THEMES.forEach(function(x){var b=el("button",x.k===theme?"on":"");b.type="button";b.style.background=x.c;b.setAttribute("aria-label"," theme "+x.n);b.onclick=function(){theme=x.k;try{localStorage.setItem(TKEY,x.k);}catch(e){}applyTheme();};box.appendChild(b);});}
function btn(on,label,n,fn){var b=el("button","btn"+(on?" on":""));b.type="button";b.appendChild(el("span",null,label));b.appendChild(el("span","cnt",String(n)));b.onclick=fn;return b;}
function pill(on,label,n,fn){var b=el("button","pill"+(on?" on":""));b.type="button";b.appendChild(el("span",null,label));b.appendChild(el("span","cnt",String(n)));b.onclick=fn;return b;}
/* ---------- wardrobe ---------- */
function card(it){var tag=TAGS[it.t];var box;if(it.u){box=el("a","card");box.href=it.u;box.target="_blank";box.rel="noopener noreferrer";}else box=el("div","card");
var m=el("div","img");function ph(){m.textContent=" No image";}
if(it.i){var g=document.createElement("img");g.src=it.i;g.alt=it.n;g.loading="lazy";g.onerror=function(){g.remove();ph();};m.appendChild(g);}else ph();
box.appendChild(m);var bd=el("div","body");var tg=el("span","tag",tag.label);tg.style.background=tag.bg;tg.style.color=tag.fg;bd.appendChild(tg);bd.appendChild(el("div","name",it.n));
var ch=el("div","chips");if(it.c)ch.appendChild(el("span","chip",it.c));ch.appendChild(el("span","chip st",it.s));bd.appendChild(ch);box.appendChild(bd);return box;}
function renderWardrobe(){var cr=document.getElementById("cls");cr.innerHTML="";CLASSES.forEach(function(c){cr.appendChild(pill(cls===c.k,c.label,ITEMS.filter(function(x){return inClass(x.t,c.k);}).length,function(){cls=c.k;cat="all";renderWardrobe();}));});
var inc=ITEMS.filter(function(x){return inClass(x.t,cls);}),cc={};inc.forEach(function(x){cc[x.k]=(cc[x.k]||0)+1;});
var kr=document.getElementById("cats");kr.innerHTML="";kr.appendChild(pill(cat==="all"," All categories",inc.length,function(){cat="all";renderWardrobe();}));
CATS.filter(function(c){return cc[c.k];}).forEach(function(c){kr.appendChild(pill(cat===c.k,c.label,cc[c.k],function(){cat=c.k;renderWardrobe();}));});
var s=q.trim().toLowerCase();var shown=ITEMS.filter(function(x){return inClass(x.t,cls)&&(cat==="all"||x.k===cat)&&(s===""||(x.n+" "+x.c+" "+x.s).toLowerCase().indexOf(s)>=0);});
document.getElementById("shown").textContent=" Showing "+shown.length+"  items";var gr=document.getElementById("grid");gr.innerHTML="";
if(shown.length){gr.className="grid";shown.forEach(function(it){gr.appendChild(card(it));});}else{gr.className="empty";gr.appendChild(im(ILL.bunny_sleep,""," Sleeping bunny"));gr.appendChild(document.createTextNode(" Nothing matches. Try a different keyword."));}}
/* ---------- events ---------- */
var BOW='<svg viewBox="0 0 56 34"><g fill="var(--bow)" stroke="var(--deep)" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M26 22 L19 32 L26 30 L29 23Z"/><path d="M30 22 L37 32 L30 30 L27 23Z"/><path d="M28 17C22 5 9 1 4 7C0 13 3 24 10 28C17 31 25 23 28 17Z"/><path d="M28 17C34 5 47 1 52 7C56 13 53 24 46 28C39 31 31 23 28 17Z"/><ellipse cx="28" cy="17" rx="5" ry="5.5"/></g><path d="M23 14C18 9 12 8 9 11M33 14C38 9 44 8 47 11" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" opacity=".75"/></svg>';
var HEART='<svg viewBox="0 0 24 22"><path d="M12 21C5 15.5 2 11.5 2 7.6 2 4.6 4.3 2.5 7 2.5c2.2 0 3.8 1.2 5 3 1.2-1.8 2.8-3 5-3 2.7 0 5 2.1 5 5.1 0 3.9-3 7.9-10 13.4z" fill="var(--bow)" stroke="var(--deep)" stroke-width="1.6" stroke-linejoin="round"/></svg>';
function deco(cn,html){var s=el("span","dc "+cn);s.innerHTML=html;s.setAttribute("aria-hidden","true");return s;}
function adorn(box,spec){spec.forEach(function(k){if(k.indexOf("bw")===0)box.appendChild(deco(k,BOW));else box.appendChild(deco("ht "+k,HEART));});return box;}
function divider(){var h="",i,x;for(i=0;i<5;i++){x=14+i*20;h+=i%2?'<circle cx="'+x+'" cy="13" r="2" fill="var(--bow)"/>':'<path transform="translate('+(x-6)+' 7) scale(.5)" d="M12 21C5 15.5 2 11.5 2 7.6 2 4.6 4.3 2.5 7 2.5c2.2 0 3.8 1.2 5 3 1.2-1.8 2.8-3 5-3 2.7 0 5 2.1 5 5.1 0 3.9-3 7.9-10 13.4z" fill="var(--bow)" stroke="var(--deep)" stroke-width="2"/>';}
var L=h,R="";for(i=0;i<5;i++){x=246-i*20;R+=i%2?'<circle cx="'+x+'" cy="13" r="2" fill="var(--bow)"/>':'<path transform="translate('+(x-6)+' 7) scale(.5)" d="M12 21C5 15.5 2 11.5 2 7.6 2 4.6 4.3 2.5 7 2.5c2.2 0 3.8 1.2 5 3 1.2-1.8 2.8-3 5-3 2.7 0 5 2.1 5 5.1 0 3.9-3 7.9-10 13.4z" fill="var(--bow)" stroke="var(--deep)" stroke-width="2"/>';}
var d=document.createElement("div");d.className="dv";d.setAttribute("aria-hidden","true");d.innerHTML='<svg viewBox="0 0 260 28" width="100%">'+L+R+'<g transform="translate(112 -1) scale(.66)">'+BOW.replace(/<\/?svg[^>]*>/g,"")+'</g></svg>';return d;}
function oitem(it){var box;if(it.miss){box=el("div","oi ms");box.appendChild(el("div","img","missing"));box.appendChild(el("div","sl","missing"));box.appendChild(el("div","nm",it.n));return box;}
if(it.u){box=el("a","oi");box.href=it.u;box.target="_blank";box.rel="noopener noreferrer";}else box=el("div","oi");
var m=el("div","img");function ph(){m.textContent=" No image";}
if(it.i){var g=document.createElement("img");g.src=it.i;g.alt=it.n;g.loading="lazy";g.onerror=function(){g.remove();ph();};m.appendChild(g);}else ph();
box.appendChild(m);box.appendChild(el("div","sl",it.sl));box.appendChild(el("div","nm",it.n));
var co=el("div","co");co.appendChild(document.createTextNode(it.c||"\u00a0"));if(it.w){co.appendChild(el("em",null,"  ·  no shipping email found"));}box.appendChild(co);return box;}
function ogrid(items,miss){var g=el("div","og");items.forEach(function(it){g.appendChild(oitem(it));});(miss||[]).forEach(function(m){g.appendChild(oitem({miss:1,n:m}));});return g;}
var BOWPOS=["bw-tc","bw-tc","bw-tc"];
var LK="yidanWardrobeLikes_v5",likes=[];try{localStorage.removeItem("yidanWardrobeLikes");}catch(e){}try{likes=JSON.parse(localStorage.getItem(LK)||"[]");if(!Array.isArray(likes))likes=[];}catch(e){likes=[];}
function saveLikes(){try{localStorage.setItem(LK,JSON.stringify(likes));}catch(e){}}
function updLikes(){var n=document.getElementById("lkcnt");if(n)n.textContent=likes.length;}
var XSVG='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>';
var HSVG='<svg viewBox="0 0 24 22" fill="currentColor"><path d="M12 21C5 15.5 2 11.5 2 7.6 2 4.6 4.3 2.5 7 2.5c2.2 0 3.8 1.2 5 3 1.2-1.8 2.8-3 5-3 2.7 0 5 2.1 5 5.1 0 3.9-3 7.9-10 13.4z"/></svg>';

/* ---------- feedback (Adopt / Try another look) ---------- */
var PV="__PV__",FB_API="https://yidan-outfit-feedback.vercel.app/api/click",KKEY="yidanOutfitKey_v1",FSK="yidanOutfitState_v1",FQ="yidanOutfitQueue_v1";
function isStandalone(){try{return window.navigator.standalone===true||(window.matchMedia&&window.matchMedia("(display-mode: standalone)").matches);}catch(e){return false;}}
var FBKEY="";
(function(){try{var u=new URL(location.href),k=u.searchParams.get("k");if(k){try{localStorage.setItem(KKEY,k);}catch(e){}}
FBKEY=(function(){try{return localStorage.getItem(KKEY)||"";}catch(e){return k||"";}})()||k||"";
/* installed app: strip the key from the URL (it lives in this app’s own storage now).
   Safari tab: KEEP ?k= in the address bar, because iOS "Add to Home Screen" launches the URL that was open when you tapped it. */
if(isStandalone()){if(k){u.searchParams.delete("k");history.replaceState(null,"",u.pathname+u.search+u.hash);}}
else if(FBKEY&&k!==FBKEY){u.searchParams.set("k",FBKEY);history.replaceState(null,"",u.pathname+u.search+u.hash);}}catch(e){}})();
var FB={adopted:{},cur:{},shuf:{},seen:{},combos:{}};try{var fs0=JSON.parse(localStorage.getItem(FSK)||"{}");if(fs0&&typeof fs0==="object"){FB.adopted=fs0.adopted||{};FB.cur=fs0.cur||{};FB.shuf=fs0.shuf||{};FB.seen=fs0.seen||{};FB.combos=fs0.combos||{};}}catch(e){}
function fbSave(){try{localStorage.setItem(FSK,JSON.stringify(FB));}catch(e){}}
function qload(){try{var a=JSON.parse(localStorage.getItem(FQ)||"[]");return Array.isArray(a)?a:[];}catch(e){return[];}}
function qsave(a){try{localStorage.setItem(FQ,JSON.stringify(a));}catch(e){}}
function pad2(n){return(n<10?"0":"")+n;}
function ptIso(d){try{var f=new Intl.DateTimeFormat("en-CA",{timeZone:"America/Los_Angeles",hourCycle:"h23",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",minute:"2-digit",second:"2-digit"}),p={};
f.formatToParts(d).forEach(function(x){p[x.type]=x.value;});var off=Math.round((Date.UTC(+p.year,+p.month-1,+p.day,+p.hour,+p.minute,+p.second)-Math.floor(d.getTime()/1000)*1000)/60000),a=Math.abs(off);
return p.year+"-"+p.month+"-"+p.day+"T"+p.hour+":"+p.minute+":"+p.second+"."+("00"+d.getMilliseconds()).slice(-3)+(off<0?"-":"+")+pad2(Math.floor(a/60))+":"+pad2(a%60);}catch(e){var t=new Date(d.getTime()-288e5);return t.toISOString().slice(0,23)+"-08:00";}}
function uuid(){try{if(crypto.randomUUID)return crypto.randomUUID();}catch(e){}var b=new Uint8Array(16);try{crypto.getRandomValues(b);}catch(e){for(var i=0;i<16;i++)b[i]=Math.floor(Math.random()*256);}b[6]=b[6]&15|64;b[8]=b[8]&63|128;var h=[].map.call(b,function(x){return(x<16?"0":"")+x.toString(16);}).join("");return h.slice(0,8)+"-"+h.slice(8,12)+"-"+h.slice(12,16)+"-"+h.slice(16,20)+"-"+h.slice(20);}
function deviceStr(){var ua=navigator.userAgent||"",d="other",v="",m;if(/iPhone/.test(ua))d="iPhone";else if(/iPad/.test(ua))d="iPad";else if(/Android/.test(ua))d="Android";else if(/Macintosh/.test(ua))d="Mac";else if(/Windows/.test(ua))d="Windows";else if(/Linux/.test(ua))d="Linux";
if((m=ua.match(/OS (\d+)[_.](\d+)/))&&/iPhone|iPad/.test(ua))v=" iOS"+m[1]+"."+m[2];else if(m=ua.match(/Android (\d+)/))v=" "+m[1];
return(d+v+" "+(isStandalone()?"app":"web")).slice(0,60);}
var fbBad=false,fbBusy=false,fbDelay=15000,fbTimer=null;
function fbRetry(){clearTimeout(fbTimer);fbTimer=setTimeout(fbFlush,fbDelay);fbDelay=Math.min(fbDelay*2,300000);}
function fbFlush(){pFlush();if(fbBusy)return;var q=qload();fbRefresh();if(!q.length||!FBKEY)return;fbBusy=true;var rec=q[0],ctl=window.AbortController?new AbortController():null,tm=setTimeout(function(){if(ctl)ctl.abort();},12000);
function pop(){qsave(qload().filter(function(x){return x.click_id!==rec.click_id;}));}
fetch(FB_API,{method:"POST",headers:{"content-type":"application/json","x-key":FBKEY},body:JSON.stringify(rec),signal:ctl?ctl.signal:undefined}).then(function(r){clearTimeout(tm);
if(r.ok||r.status===400||r.status===413||r.status===422){pop();fbDelay=15000;fbBad=false;fbBusy=false;fbFlush();}
else if(r.status===401||r.status===403){fbBad=true;fbBusy=false;fbRefresh();}
else{throw new Error("s"+r.status);}}).catch(function(){clearTimeout(tm);fbBusy=false;fbRefresh();fbRetry();});}
function fbLog(o,rec,action,repl,items,ritems){var r={click_id:uuid(),timestamp_pt:ptIso(new Date()),date:o.ed,event_id:o.ev,event_name:o.evn,rec_id:rec,action:action,replaced_by_rec_id:repl||"",
items:items.map(function(x){return x.id;}).join(";"),source:"wardrobe-page",device:deviceStr(),page_version:PV};if(ritems)r.replaced_by_items=ritems.map(function(x){return x.id;}).join(";");var q=qload();q.push(r);qsave(q);fbFlush();}
function fbMsg(){var n=qload().length+(PQN||0);if(!FBKEY)return" not opened yet private link: Taps are saved on this phone first"+(n?"("+n+"  items)":"")+",  use private link they will sync the next time you open it ♡";
if(fbBad)return" This private link key looks invalid. Please open the app again with the latest private link";if(n)return" has  "+n+"  feedback item(s) queued and will send when the network is back";return" Adopt / Try another look feedback has all saved  good ✓";}
function fbRefresh(){var e=document.getElementById("fbst");if(e)e.textContent=fbMsg();}
function fbNote(fn,pre){if(!fn)return;fn.textContent=pre+(qload().length?(FBKEY?"(saved, will send automatically)":"(saved on this phone; open the private link once to sync)"):"(saved below ✓)");fn.className="fbn show";clearTimeout(fn._t);fn._t=setTimeout(function(){fn.className="fbn";},5000);}
window.addEventListener("online",fbFlush);document.addEventListener("visibilitychange",function(){if(document.visibilityState==="visible")fbFlush();});setInterval(fbFlush,60000);
/* ---------- 📷 outfit photos: stay private (IndexedDB on this phone -> private API/Blob). Never embedded in this page or repo. ---------- */
var PQN=0,PMEM={},PQK="yidanOutfitPhotos_v1",PHN={},PH_API=FB_API.replace("/api/click","/api/photo"),pdb=null,pBusy=false,pDelay=15000,pTimer=null;
var OCCS=["Power Jazz","Jazz Funk","Hip-hop"," choreography","K-pop","Heels"," everyday"," other"],PMAX=6;
try{PHN=JSON.parse(localStorage.getItem(PQK)||"{}")||{};}catch(e){PHN={};}
function phSave(){try{localStorage.setItem(PQK,JSON.stringify(PHN));}catch(e){}}
function pOpen(cb){if(pdb)return cb(pdb);try{var r=indexedDB.open("yidanOutfitPhotos",1);r.onupgradeneeded=function(){r.result.createObjectStore("jobs",{keyPath:"click_id"});};r.onsuccess=function(){pdb=r.result;cb(pdb);};r.onerror=function(){cb(null);};r.onblocked=function(){cb(null);};}catch(e){cb(null);}}
function pAll(cb){pOpen(function(d){var mem=Object.keys(PMEM).map(function(k){return PMEM[k];});if(!d)return cb(mem);var o=[];try{var c=d.transaction("jobs","readonly").objectStore("jobs").openCursor();c.onsuccess=function(){var x=c.result;if(x){o.push(x.value);x.continue();}else cb(o.concat(mem));};c.onerror=function(){cb(mem);};}catch(e){cb(mem);}});}
function pPut(job,cb){pOpen(function(d){function mem(){PMEM[job.click_id]=job;if(cb)cb();}if(!d)return mem();try{var tx=d.transaction("jobs","readwrite");tx.objectStore("jobs").put(job);tx.oncomplete=function(){if(cb)cb();};tx.onerror=mem;tx.onabort=mem;}catch(e){mem();}});}
function pDel(id,cb){delete PMEM[id];pOpen(function(d){if(!d)return cb&&cb();try{var tx=d.transaction("jobs","readwrite");tx.objectStore("jobs").delete(id);tx.oncomplete=function(){if(cb)cb();};tx.onerror=function(){if(cb)cb();};}catch(e){if(cb)cb();}});}
function pRetry(){clearTimeout(pTimer);pTimer=setTimeout(pFlush,pDelay);pDelay=Math.min(pDelay*2,300000);}
function pReq(h,b,cb){var ctl=window.AbortController?new AbortController():null,tm=setTimeout(function(){if(ctl)ctl.abort();},90000);
fetch(PH_API,{method:"POST",headers:h,body:b,signal:ctl?ctl.signal:undefined}).then(function(r){clearTimeout(tm);cb(r.status);}).catch(function(){clearTimeout(tm);cb(0);});}
function pVerdict(st){if(st===401||st===403)return"auth";if(st===400||st===413||st===415||st===422)return"drop";return"retry";}
function sendJob(job,cb){var i=0;function fin(){pReq({"content-type":"application/json","x-key":FBKEY},JSON.stringify(job.meta),function(st){if(st===200)cb("ok");else if(st===409){job.done=[];pPut(job,function(){cb("retry");});}else cb(pVerdict(st));});}
function next(){if(i>=job.blobs.length)return fin();var idx=i+1;if((job.done||[]).indexOf(idx)>=0){i++;return next();}
pReq({"content-type":"image/jpeg","x-key":FBKEY,"x-click-id":job.click_id,"x-idx":String(idx)},job.blobs[i],function(st){if(st===200){job.done=(job.done||[]).concat(idx);pPut(job,function(){i++;next();});}else cb(pVerdict(st));});}
next();}
function pFlush(){if(pBusy||!FBKEY){if(!FBKEY)pAll(function(j){PQN=j.length;fbRefresh();});return;}pBusy=true;
pAll(function(jobs){PQN=jobs.length;fbRefresh();if(!jobs.length){pBusy=false;return;}jobs.sort(function(a,b){return a.meta.timestamp_pt<b.meta.timestamp_pt?-1:1;});var job=jobs[0];
sendJob(job,function(res){if(res==="ok"||res==="drop"){pDel(job.click_id,function(){pDelay=15000;pBusy=false;pFlush();});}
else if(res==="auth"){fbBad=true;pBusy=false;fbRefresh();}else{pBusy=false;pRetry();fbRefresh();}});});}
function downscale(file,cb){function enc(w,h,src){var s=Math.min(1,1600/Math.max(w,h)),cw=Math.max(1,Math.round(w*s)),ch=Math.max(1,Math.round(h*s)),cv=document.createElement("canvas");cv.width=cw;cv.height=ch;
var g=cv.getContext("2d");g.fillStyle="#fff";g.fillRect(0,0,cw,ch);g.drawImage(src,0,0,cw,ch);cv.toBlob(function(bl){cb(bl);},"image/jpeg",0.85);}
function viaImg(){var u=URL.createObjectURL(file),im=new Image();im.onload=function(){var w=im.naturalWidth,h=im.naturalHeight;try{enc(w,h,im);}catch(e){cb(null);}URL.revokeObjectURL(u);};im.onerror=function(){URL.revokeObjectURL(u);cb(null);};im.src=u;}
if(window.createImageBitmap){createImageBitmap(file,{imageOrientation:"from-image"}).then(function(b){try{enc(b.width,b.height,b);}catch(e){viaImg();}if(b.close)b.close();},viaImg);}else viaImg();}
function todayPT(){return ptIso(new Date()).slice(0,10);}
function camEvents(){var seen={},out=[];TYPES.forEach(function(g){g.opts.forEach(function(o){if(seen[o.ev])return;seen[o.ev]=1;out.push({ev:o.ev,evn:o.evn,ed:o.ed,rec:o.rec});});});out.sort(function(a,b){return a.ed<b.ed?-1:a.ed>b.ed?1:0;});return out;}
function phCount(key){return+PHN[key]||0;}
function camTagText(key){var n=phCount(key);return n?" Saved 🎀 ×"+n:"";}
function openCam(ctx){
var shots=[],occ=ctx.ev?{ev:ctx.ev,evn:ctx.evn,ed:ctx.ed,rec:ctx.rec}:null,busy=false,done=false;
var ov=el("div","pov");ov.setAttribute("role","dialog");ov.setAttribute("aria-modal","true");var pn=el("div","ppn");ov.appendChild(pn);
function close(){shots.forEach(function(s){URL.revokeObjectURL(s.url);});if(ov.parentNode)ov.parentNode.removeChild(ov);document.body.style.overflow="";}
ov.addEventListener("click",function(e){if(e.target===ov&&!busy)close();});
var inp=document.createElement("input");inp.type="file";inp.accept="image/*";inp.multiple=true;inp.style.display="none";ov.appendChild(inp);
function draw(){pn.innerHTML="";
var h=el("div","pth");h.appendChild(el("h2",null,"📷 Log what I wore"));var x=el("button","pcl","✕");x.type="button";x.setAttribute("aria-label"," Close");x.onclick=function(){if(!busy)close();};h.appendChild(x);pn.appendChild(h);
pn.appendChild(el("p","phint"," clothes, skort, shoes, accessories You can shoot all of these, up to 6  photos"));
if(done){var bn=el("div","pdone"," Saved 🎀");pn.appendChild(bn);pn.appendChild(el("p","phint",fbMsgPhoto()));
var g2=el("div","pgrid");shots.forEach(function(s){var t=el("div","pth1");var im=document.createElement("img");im.alt="";im.src=s.url;t.appendChild(im);g2.appendChild(t);});pn.appendChild(g2);
pn.appendChild(el("p","ppriv"," Photos stay in your private space and are not added to the public page."));
var r2=el("div","prow");var again=el("button","fbtn sec"," Log another outfit");again.type="button";again.onclick=function(){close();openCam({ev:ctx.fixed?ctx.ev:null,evn:ctx.evn,ed:ctx.ed,rec:ctx.rec,fixed:ctx.fixed,key:ctx.key,onDone:ctx.onDone});};
var ok=el("button","fbtn pri"," Done");ok.type="button";ok.onclick=close;r2.appendChild(again);r2.appendChild(ok);pn.appendChild(r2);return;}
if(ctx.fixed){pn.appendChild(el("div","pfix"," This look is: "+ctx.evn));}
else{pn.appendChild(el("div","pfl"," Which day / what occasion?"));var pl=el("div","pills");
camEvents().forEach(function(e){var on=occ&&occ.ev===e.ev;var b=el("button","pill"+(on?" on":""));b.type="button";b.appendChild(el("span",null,e.ed.slice(5).replace("-","/")+" "+e.evn));b.onclick=function(){occ={ev:e.ev,evn:e.evn,ed:e.ed,rec:e.rec};draw();};pl.appendChild(b);});
OCCS.forEach(function(t){var on=occ&&!occ.ev&&occ.t===t;var b=el("button","pill"+(on?" on":""));b.type="button";b.appendChild(el("span",null,t));b.onclick=function(){occ={t:t};draw();};pl.appendChild(b);});pn.appendChild(pl);}
var ta=document.createElement("textarea");ta.className="pnote";ta.maxLength=200;ta.rows=2;ta.placeholder=" anything you want to say(optional), for example: going today jazz to wear to class";ta.value=ctx._note||"";ta.oninput=function(){ctx._note=ta.value;};pn.appendChild(ta);
var g=el("div","pgrid");shots.forEach(function(s,i){var t=el("div","pth1");var im=document.createElement("img");im.alt=" No."+(i+1)+" photos";im.src=s.url;t.appendChild(im);var d=el("button","prm","✕");d.type="button";d.setAttribute("aria-label"," Remove this photo");d.onclick=function(){URL.revokeObjectURL(s.url);shots.splice(i,1);draw();};t.appendChild(d);g.appendChild(t);});
if(shots.length<PMAX){var add=el("button","padd",shots.length?"＋":"📷");add.type="button";add.setAttribute("aria-label"," take or choose a photo");add.onclick=function(){inp.value="";inp.click();};g.appendChild(add);}pn.appendChild(g);
pn.appendChild(el("div","pcnt",shots.length?" selected "+shots.length+" / "+PMAX+"  photos":" tap 📷 take a photo or choose from the album"));
var err=el("div","perr");err.id="perr";pn.appendChild(err);
var r=el("div","prow");var cn=el("button","fbtn sec"," Cancel");cn.type="button";cn.onclick=function(){if(!busy)close();};
var sb=el("button","fbtn pri",busy?" Processing...":" record below  come");sb.type="button";sb.disabled=busy||!shots.length||!occ;sb.onclick=submit;r.appendChild(cn);r.appendChild(sb);pn.appendChild(r);}
function perr(m){var e=document.getElementById("perr");if(e)e.textContent=m;}
inp.addEventListener("change",function(){var fl=Array.prototype.slice.call(inp.files||[]),room=PMAX-shots.length;if(!fl.length)return;if(fl.length>room){fl=fl.slice(0,room);}
busy=true;draw();var i=0;(function nx(){if(i>=fl.length){busy=false;draw();if(room<(inp.files||[]).length)perr(" 6 photos max at a time; extras were not added");return;}
downscale(fl[i++],function(bl){if(bl&&bl.size>0)shots.push({blob:bl,url:URL.createObjectURL(bl)});else perr(" One photo could not be read. Try another.");nx();});})();});
function submit(){if(busy||!shots.length||!occ)return;var id=uuid(),short=id.slice(0,6),now=new Date(),ts=ptIso(now),meta,key;
if(ctx.fixed){meta={rec_id:ctx.rec+"-P-"+short,event_id:ctx.ev,occasion:ctx.evn};key=ctx.ev;}
else if(occ.ev){meta={rec_id:"P-"+occ.ed.replace(/-/g,"")+"-"+short,event_id:occ.ev,occasion:occ.evn};key=occ.ev;}
else{meta={rec_id:"P-"+ts.slice(0,10).replace(/-/g,"")+"-"+short,occasion:occ.t};key="_g";}
meta.click_id=id;meta.timestamp_pt=ts;meta.note=(ctx._note||"").trim();meta.photo_count=shots.length;meta.source="wardrobe-page";meta.device=deviceStr();meta.page_version=PV;
var job={click_id:id,meta:meta,blobs:shots.map(function(s){return s.blob;}),done:[]};
busy=true;draw();pPut(job,function(){busy=false;done=true;PHN[key]=phCount(key)+1;phSave();if(ctx.onDone)ctx.onDone(key);try{if(navigator.storage&&navigator.storage.persist)navigator.storage.persist();}catch(e){}draw();pFlush();});}
ctx.fixed=ctx.fixed||false;document.body.appendChild(ov);document.body.style.overflow="hidden";draw();}
function fbMsgPhoto(){if(!FBKEY)return" not opened yet private link: photos are saved first at on this phone,  use private link open it will upload automatically once it works ♡";if(fbBad)return" This private link key looks invalid. Please open the app again with the latest private link";return" photos will at uploads automatically in the background, even if the network is poor queue resend. ";}
(function(){var f=el("button","pfab","📷");f.type="button";f.setAttribute("aria-label"," Log what I wore");f.appendChild(el("span",null," photograph the outfit"));var t=el("div","pfabt");t.id="pfabt";
f.onclick=function(){openCam({fixed:false,onDone:function(){t.textContent=" Saved 🎀";t.className="pfabt show";clearTimeout(t._t);t._t=setTimeout(function(){t.className="pfabt";},3500);}});};document.body.appendChild(f);document.body.appendChild(t);})();
/* ---------- Try another look after A2: shuffle a NEW outfit from this event’s pool (rules + pools built into PO at build time) ---------- */
function fnv(s){var h=2166136261;for(var i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)>>>0;}return("00000000"+h.toString(16)).slice(-8);}
function shash(ids){return fnv(ids.slice().sort().join(";")).slice(0,6);}
var NEU={black:1,white:1,gray:1,beige:1,navy:1,denim:1};
function palOK(its){its=its.filter(function(x){return x.k!=="s";});var main=[],all=[];its.forEach(function(x){if(all.indexOf(x.f)<0)all.push(x.f);if((x.k==="t"||x.k==="b")&&main.indexOf(x.f)<0)main.push(x.f);});
if(main.length>2)return false;if(main.length===2&&!NEU[main[0]]&&!NEU[main[1]])return false;
var extra=all.filter(function(f){return main.indexOf(f)<0;});if(extra.length>1||all.length>3)return false;
if(all.filter(function(f){return !NEU[f];}).length>2)return false;if(all.indexOf("red")>=0&&all.indexOf("pink")>=0)return false;return true;}
function setOf(a){var m={};(a||[]).forEach(function(x){m[x]=1;});return m;}
function recIds(rec){var r=null;TYPES.forEach(function(g){g.opts.forEach(function(o){variants(o).forEach(function(v){if(v.rec===rec)r=v.items.map(function(x){return x.id;});});});});return r||[];}
function adoptedElsewhere(ev){var ex={};Object.keys(FB.adopted).forEach(function(e2){if(e2===ev)return;recIds(FB.adopted[e2]).forEach(function(i){ex[i]=1;});});return ex;}
function pickW(list,ex,seen){var c=list.filter(function(i){return !ex[i];});if(!c.length)return null;var w=c.map(function(i){return seen[i]?0.3:1;}),t=0;w.forEach(function(x){t+=x;});var r=Math.random()*t;for(var i=0;i<c.length;i++){r-=w[i];if(r<=0)return c[i];}return c[c.length-1];}
function genOutfit(o){var P=PO.ev[o.ev];if(!P)return null;var ex=adoptedElsewhere(o.ev),seen=setOf(FB.seen[o.ev]),cmb=setOf(FB.combos[o.ev]),op=P.opt||{};
for(var pass=0;pass<4;pass++){var useSeen=pass===0?seen:{},useC=pass<2?cmb:{},exx=pass<3?ex:{};
for(var a=0;a<400;a++){var t=pickW(P.t,exx,useSeen),b=pickW(P.b,exx,useSeen);if(!t||!b)break;var ids=[t,b];
["o","g","s"].forEach(function(k){if(P[k].length&&Math.random()<(op[k]||0)){var x=pickW(P[k],exx,useSeen);if(x)ids.push(x);}});
if(!palOK(ids.map(function(i){return PO.items[i];})))continue;var key=ids.slice().sort().join(";");if(useC[key])continue;return ids;}}
return null;}
var RSN={powerjazz:" Power Jazz should look sharp: fitted short top + clean trousers",online:" online meetup upper body only: photogenic top + comfortable trousers",hiphop:" Hip-hop: loose top + pants",choreo:" choreography needs to be easy to move in:  good events   top + pants",kpop:"K-pop  need loose cool edge: easy to move in, not bulky",jazzfunk:"Jazz Funk polished: fitted short top + loose jeans",concert:" Indoor standing-room concert: comfortable for a full night; bring rain protection for the trip",social:" birthday / gathering: everyday good for going out see outfit, don’t wear athletic clothes"};
function shufVariant(o,ids,n){var its=ids.map(function(i){return PO.items[i];}),P=PO.ev[o.ev],mains=[],ex=[];
its.forEach(function(x){if(x.k==="t"||x.k==="b"){if(mains.indexOf(x.f)<0)mains.push(x.f);}});its.forEach(function(x){if(x.k!=="s"&&mains.indexOf(x.f)<0&&ex.indexOf(x.f)<0)ex.push(x.f);});
var zh=function(f){return PO.fam[f]||f;};var pal=mains.map(zh).join(" + ")+(ex.length?"("+ex.map(zh).join(", ")+" accent)":"");
return{rec:o.rec+"-S"+n+"-"+shash(ids),title:its.map(function(x){return x.z;}).join(" + "),pal:pal,items:its,miss:[],
reason:(RSN[P.rule]||"")+". "+its.map(function(x){return x.z;}).join(", ")+", "+pal+". this is in person a new randomly styled look, already avoided other events   Main pick item and your Adopted   item. ",
note:(o.alts&&o.alts[0]&&o.alts[0].note)||"",gen:1};}
function shufList(o){return(FB.shuf[o.ev]||[]).filter(function(x){return x.ids.every(function(i){return PO.items[i];});}).map(function(x){return{rec:x.rec,title:x.title,pal:x.pal,items:x.ids.map(function(i){return PO.items[i];}),miss:[],reason:x.reason,note:x.note,gen:1};});}
function markShown(o,v){var ids=v.items.map(function(x){return x.id;});var s=FB.seen[o.ev]||(FB.seen[o.ev]=[]);ids.forEach(function(i){if(s.indexOf(i)<0)s.push(i);});var c=FB.combos[o.ev]||(FB.combos[o.ev]=[]),k=ids.slice().sort().join(";");if(c.indexOf(k)<0)c.push(k);}
function newShuffle(o){var ids=genOutfit(o);if(!ids)return null;var l=FB.shuf[o.ev]||(FB.shuf[o.ev]=[]),v=shufVariant(o,ids,l.length+1);
l.push({rec:v.rec,ids:ids,title:v.title,pal:v.pal,reason:v.reason,note:v.note});return v;}
var GL={};var GE={};TYPES.forEach(function(g){GL[g.k]=g.label;if(g.empty)GE[g.k]=g.empty;});
function variants(o){return[{rec:o.rec,title:o.title,pal:o.pal,items:o.items,miss:o.miss||[],reason:o.reason,note:o.note}].concat((o.alts||[]).map(function(x){return{rec:x.rec,title:x.title,pal:x.pal,items:x.items,miss:[],reason:x.reason,note:x.note};})).concat(shufList(o));}
/* ===================== BLACK-PINK SIMPLE: one outfit per screen  ·  big photo  ·  round item thumbs  ·  3 buttons ===================== */
var CNT=/*CNT*/,CDUP=/*CDUP*/,ISPREV=/*ISPREV*/;
var EVS=[];TYPES.forEach(function(g){g.opts.forEach(function(o){EVS.push({g:g,o:o});});});
function stime(o){var s=o.sess&&o.sess[0];return s?String(s.t).split(/[–-]/)[0].trim():"";}
EVS.sort(function(a,b){var x=a.o.ed+" "+(stime(a.o)||"99"),y=b.o.ed+" "+(stime(b.o)||"99");return x<y?-1:x>y?1:0;});
var SEL=null,VI={},openFolder=false,showScn=false;
EVS.forEach(function(e){VI[e.o.ev]=Math.max(0,Math.min(+FB.cur[e.o.ev]||0,(e.o.alts||[]).length));});
function esc(s){return String(s==null?"":s).replace(/[&<>"']/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c];});}
function evList(){return EVS.filter(function(e){if(evf==="all")return true;if(evf==="liked")return likes.indexOf(e.o.id)>=0;return e.g.k===evf;});}
function vLabel(o,vi){var na=(o.alts||[]).length;return vi===0?" Main pick":vi<=na?" alternate "+vi:" new look "+(vi-na);}
function vShort(o,vi){var na=(o.alts||[]).length;return vi===0?" main":vi<=na?"A"+vi:"S"+(vi-na);}
var ENW=["SUN","MON","TUE","WED","THU","FRI","SAT"];
function badgeTop(o){var t=todayPT(),st=stime(o);if(o.ed===t)return(+st.split(":")[0]>=17?"TONIGHT":"TODAY");
var d=new Date(t+"T12:00:00Z");d.setUTCDate(d.getUTCDate()+1);if(d.toISOString().slice(0,10)===o.ed)return"TOMORROW";
var e=new Date(o.ed+"T12:00:00Z");return ENW[e.getUTCDay()];}
var COLS=[[" denim blue","#4F6E9C"],[" navy","#2B3A5C"],[" card its","#B9A27A"],[" drinks  red","#7A1F35"],["black","#2B2228"],["white","#FFFFFF"],["gray","#8A8590"],[" beige","#E8DCC4"],["blue","#7FA7E0"],["pink","#F7A1C4"],["green","#7FB98F"],["brown","#8B5E3C"],[" purple","#A88BD6"],[" red","#D9384A"],[" yellow","#F2D35B"],[" silver","#C8C8D0"],[" gold","#D4B060"]];
function palCols(p){p=String(p||"");var out=[],i=0;while(i<p.length){var hit=null;for(var k=0;k<COLS.length;k++){if(p.substr(i,COLS[k][0].length)===COLS[k][0]){hit=COLS[k];break;}}
if(hit){if(out.indexOf(hit[1])<0)out.push(hit[1]);i+=hit[0].length;}else i++;}return out.length?out:["#FFB3D1"];}
function dotBg(p){var c=palCols(p);if(c.length===1)return c[0];if(c.length===2)return"linear-gradient(135deg,"+c[0]+" 0 50%,"+c[1]+" 50%)";return"conic-gradient("+c[0]+" 0 33%,"+c[1]+" 33% 66%,"+c[2]+" 66%)";}
function imgOr(it,cls){return it&&it.i?'<img src="'+esc(it.i)+'" alt="'+esc(it.n)+'" loading="lazy" draggable="false" onerror="this.outerHTML=\'<div class=&quot;zph0&quot;>♡</div>\'">':'<div class="zph0">'+(it&&it.miss?"missing":"♡")+'</div>';}
function cntHTML(){return" This edition <b>"+CNT+"</b>  items, "+(CDUP?" has duplicates":" no duplicates")+" ✓";}
function hasImg(it){return it&&!it.miss&&it.i;}
var showMore=false;
function wxChip(o){if(!o.wx)return"";var s=String(o.wx).replace(" about  ","").replace(" rainfall ","☂ ");return s;}
function itemsOf(v){return v.items.concat((v.miss||[]).map(function(m){return{miss:1,n:m,sl:"missing",c:""};}));}
/* ---- top: event chips + tucked scene filter ---- */
function drawStrip(root){var w=el("div","sstripw"),s=el("div","sstrip");
var f=el("button","sflt"+(evf!=="all"?" on":""));f.type="button";f.setAttribute("aria-label"," filter by occasion");f.innerHTML='<svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true"><path d="M4 6h16M7 12h10M10 18h4" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" fill="none"/></svg>';f.onclick=function(){showScn=!showScn;renderEvents();};s.appendChild(f);
evList().forEach(function(e){var o=e.o,s0=o.sess[0]||{};var b=el("button","sch"+(SEL===e?" on":""));b.type="button";b.setAttribute("data-ev",o.ev);
b.innerHTML="<i>"+esc((s0.d||o.ed.slice(5).replace("-","/"))+" "+(s0.w||""))+"</i><span>"+esc(s0.n||o.evn)+"</span>";
b.onclick=function(){if(SEL===e)return;var L=evList();var dir=L.indexOf(e)>L.indexOf(SEL)?1:-1;SEL=e;renderEvents(dir>0?"nx":"pv");};s.appendChild(b);});
w.appendChild(s);var sc=el("div","sscn"+(showScn?" show":""));
sc.appendChild(pill(evf==="all"," All",EVS.length,function(){evf="all";showScn=false;renderEvents();}));
TYPES.forEach(function(g){sc.appendChild(pill(evf===g.k,g.label,g.opts.length,function(){evf=g.k;showScn=false;SEL=null;renderEvents();}));});
var lp=pill(evf==="liked","♡ Like",likes.length,function(){evf="liked";showScn=false;SEL=null;renderEvents();});lp.lastChild.id="lkcnt";sc.appendChild(lp);
w.appendChild(sc);root.appendChild(w);
setTimeout(function(){var on=s.querySelector(".sch.on");if(on&&s.scrollWidth>s.clientWidth){s.scrollLeft=Math.max(0,on.offsetLeft-s.clientWidth/2+on.offsetWidth/2);}},0);}

/* ---- the card ---- */
function cardHTML(e,V,vi){var o=e.o,v=V[vi],it=itemsOf(v),s0=o.sess[0]||{},st=stime(o),hero=it.filter(hasImg)[0];
var liked=likes.indexOf(o.id)>=0,on=FB.adopted[o.ev]===v.rec,wx=wxChip(o),ct=camTagText(o.ev);
var th=it.map(function(x,k){return'<button type="button" class="sth" data-k="'+k+'" aria-label="'+esc(x.sl+": "+x.n)+'"><span class="sthi">'+imgOr(x)+'</span><em>'+esc(x.sl)+'</em></button>';}).join("");
return'<div class="sphw"><img class="speek" src="'+ILL.bunny_peek+'" alt="" aria-hidden="true">'+
'<div class="sph">'+(hero?'<img class="shero" src="'+esc(hero.i)+'" alt="'+esc(hero.n)+'" draggable="false">':'<div class="sno"><img src="'+ILL.bunny_dance+'" alt=""></div>')+
'<div class="stag">'+esc(vLabel(o,vi))+' <b>'+(vi+1)+'/'+V.length+'</b></div>'+
'<button type="button" class="slike'+(liked?" on":"")+'" aria-label=" Like" aria-pressed="'+(liked?"true":"false")+'">'+HSVG+'</button>'+
'<div class="sinfo"><div class="swhen"><span class="sbadge">'+esc(badgeTop(o))+'</span>'+esc((s0.d||o.ed.slice(5).replace("-","/"))+" "+(s0.w||"")+(s0.t?"  ·  "+s0.t:""))+(wx?'<span class="swx">'+esc(wx)+'</span>':'')+'</div>'+
'<h2>'+esc(s0.n||o.evn)+'</h2></div></div></div>'+
'<div class="sths">'+th+'</div>'+
'<div class="sline"><span>'+cntHTML()+'</span>'+(vi>0?'<button type="button" class="sback0">↺ Main pick </button>':'')+'<button type="button" class="smore" aria-expanded="'+(showMore?"true":"false")+'"> More '+(showMore?"▴":"▾")+'</button></div>'+
'<div class="sbtns"><button type="button" class="sbtn scam" aria-label=" Log what I wore">📷'+(ct?'<i class="scamtag">'+esc(ct)+'</i>':'')+'</button>'+
'<button type="button" class="sbtn sadopt'+(on?" done":"")+'" aria-pressed="'+(on?"true":"false")+'">'+(on?"🎀 Adopted":"♡ Adopt")+'</button>'+
'<button type="button" class="sbtn sswap"> Try another look <span>↻</span></button></div>'+
'<div class="fbn" aria-live="polite"></div>';}
function moreHTML(e,V,vi){var o=e.o,v=V[vi];
return'<div class="smorebox'+(showMore?" show":"")+'"><div class="smt">'+esc(v.title||"")+'</div>'+
'<div><b> color story </b>'+esc(v.pal)+'</div>'+
(o.sess.length?o.sess.map(function(x){return'<div><b> time </b>'+esc(x.d+" "+x.w+" "+x.t)+(x.p?"  ·  "+esc(x.p):"")+'</div>';}).join(""):'<div><b> time </b>'+esc(GE[o.id.split("_")[0]]||" No class scheduled; kept as a backup")+'</div>')+
(o.wx?'<div><b> weather </b>'+esc(o.wx)+'</div>':'')+'<div><b> good for </b>'+esc(o.fit)+'</div><div><b> Why this look </b>'+esc(v.reason)+'</div>'+(v.note?'<div><b> reminder </b>'+esc(v.note)+'</div>':'')+(e.g.note?'<div><b> this kind of </b>'+esc(e.g.note)+'</div>':'')+'</div>';}

/* ---- item name sheet ---- */
function openSheet(x){closeSheet();var bg=el("div","ssheetbg");bg.id="ssheet";var sh=el("div","ssheet");sh.setAttribute("role","dialog");sh.setAttribute("aria-label",x.n);
sh.innerHTML='<span class="sgrab"></span><div class="ssi">'+imgOr(x)+'</div><div class="sst"><em>'+esc(x.sl)+(x.c?'  ·  '+esc(x.c):'')+'</em><b>'+esc(x.n)+'</b>'+(x.w?'<small> no shipping email found, please confirm it has arrived </small>':'')+(x.miss?'<small> in the wardrobe  still missing this item </small>':'')+
(x.u?'<a href="'+esc(x.u)+'" target="_blank" rel="noopener noreferrer"> go  product page ↗</a>':'')+'</div><button type="button" class="sclose" aria-label=" Close">×</button>';
bg.appendChild(sh);document.body.appendChild(bg);requestAnimationFrame(function(){bg.classList.add("show");});
bg.onclick=function(ev){if(ev.target===bg||ev.target.closest(".sclose"))closeSheet();};}
function closeSheet(){var b=document.getElementById("ssheet");if(b)b.remove();}
document.addEventListener("keydown",function(k){if(k.key==="Escape")closeSheet();});

function drawIssue(anim){var box=document.getElementById("zissue");if(!box)return;box.innerHTML="";if(!SEL){var em=el("div","zempty");em.appendChild(im(ILL.bunny_sleep,""," Sleeping bunny"));em.appendChild(document.createTextNode(evf==="liked"?" not yet Like  : at photos right on  corner  tap ♡":" this kind of for now no events"));box.appendChild(em);return;}
var o=SEL.o,V=variants(o),vi=Math.min(VI[o.ev]||0,V.length-1),v=V[vi];VI[o.ev]=vi;markShown(o,v);fbSave();
var cv=el("section","scard"+(anim?" "+anim:""));cv.innerHTML=cardHTML(SEL,V,vi);box.appendChild(cv);
var mb=el("div");mb.innerHTML=moreHTML(SEL,V,vi);box.appendChild(mb.firstChild);
wireIssue(box,SEL);}

function wireIssue(box,e){var o=e.o;var V=variants(o),vi=Math.min(VI[o.ev]||0,V.length-1),v=V[vi],it=itemsOf(v);
var cv=box.querySelector(".scard"),fn=cv.querySelector(".fbn");
cv.querySelector(".sswap").onclick=function(){var nx=V[vi+1];if(!nx){nx=newShuffle(o);if(!nx){fbNote(fn," No new looks can be put together right now");return;}}
fbLog(o,v.rec,"swap",nx.rec,v.items,nx.gen?nx.items:null);VI[o.ev]=vi+1;FB.cur[o.ev]=vi+1;fbSave();drawIssue("flip");fbNote(document.querySelector(".scard .fbn")," all swapped");};
var b0=cv.querySelector(".sback0");if(b0)b0.onclick=function(){VI[o.ev]=0;FB.cur[o.ev]=0;fbSave();drawIssue("flip");};
var ab=cv.querySelector(".sadopt");ab.onclick=function(){if(FB.adopted[o.ev]===v.rec)return;FB.adopted[o.ev]=v.rec;fbSave();ab.className="sbtn sadopt done";ab.textContent="🎀 Adopted";ab.setAttribute("aria-pressed","true");fbLog(o,v.rec,"adopt","",v.items);fbNote(fn," Adopted");};
var cb=cv.querySelector(".scam");cb.onclick=function(ev){ev.stopPropagation();openCam({fixed:true,ev:o.ev,evn:o.evn,ed:o.ed,rec:V[0].rec,onDone:function(k){var t=cb.querySelector(".scamtag");if(!t){t=el("i","scamtag");cb.appendChild(t);}t.textContent=camTagText(k);}});};
var lk=cv.querySelector(".slike");lk.onclick=function(ev){ev.stopPropagation();var i=likes.indexOf(o.id);if(i>=0)likes.splice(i,1);else likes.push(o.id);saveLikes();updLikes();var on=likes.indexOf(o.id)>=0;lk.className="slike"+(on?" on":"");lk.setAttribute("aria-pressed",on?"true":"false");};
cv.querySelectorAll(".sth").forEach(function(b){b.onclick=function(){openSheet(it[+b.getAttribute("data-k")]);};});
var mo=cv.querySelector(".smore");mo.onclick=function(){showMore=!showMore;var bx=box.querySelector(".smorebox");bx.classList.toggle("show",showMore);mo.textContent=" More "+(showMore?"▴":"▾");mo.setAttribute("aria-expanded",showMore?"true":"false");if(showMore)setTimeout(function(){bx.scrollIntoView({behavior:"smooth",block:"nearest"});},30);};
photoSwipe(cv.querySelector(".sph"));}

/* photo: horizontal swipe = previous / next event (vertical still scrolls) */
function photoSwipe(cv){var sx=0,sy=0,id=null,dx=0,h=false;
cv.addEventListener("pointerdown",function(e){if(e.pointerType==="mouse")return;if(e.target.closest("button,a"))return;id=e.pointerId;sx=e.clientX;sy=e.clientY;dx=0;h=false;});
cv.addEventListener("pointermove",function(e){if(e.pointerId!==id)return;dx=e.clientX-sx;var dy=e.clientY-sy;if(!h){if(Math.abs(dx)>10&&Math.abs(dx)>Math.abs(dy)*1.3){h=true;cv.classList.add("drag");}else if(Math.abs(dy)>10){id=null;return;}else return;}
cv.style.transform="translateX("+(dx*0.4)+"px) rotate("+(dx/60)+"deg)";});
function up(e,cancel){if(e.pointerId!==id)return;id=null;cv.classList.remove("drag");cv.style.transform="";if(!h||cancel)return;var L=evList(),i=L.indexOf(SEL);
if(dx<-60&&i<L.length-1){SEL=L[i+1];renderEvents("nx");}else if(dx>60&&i>0){SEL=L[i-1];renderEvents("pv");}}
cv.addEventListener("pointerup",function(e){up(e,false);});cv.addEventListener("pointercancel",function(e){up(e,true);});}

function renderEvents(anim){var root=document.getElementById("events");root.innerHTML="";var L=evList();if(L.indexOf(SEL)<0)SEL=L[0]||null;
drawStrip(root);var ib=el("div");ib.id="zissue";root.appendChild(ib);drawIssue(anim);
var dt0=document.createElement("details");dt0.className="sextra";var sm0=document.createElement("summary");sm0.textContent=" weather  ·  Missing items  ·  notes";dt0.appendChild(sm0);
var tail=el("div","ztail");tail.appendChild(el("div","zsec"," weather &  small reminder"));
var wn=el("div","wnote");wn.appendChild(im(ILL.bunny_umbrella,""," Bunny with an umbrella"));var wt=el("div");wt.appendChild(el("div","wl"," Weather  ·  Seattle / Bellevue"));wt.appendChild(el("div","wsum",WINTRO));
var dt=document.createElement("details");dt.className="wdt";var sm=document.createElement("summary");sm.textContent=" Daily forecast";dt.appendChild(sm);var wc=el("div","wchips");
WSUM.forEach(function(d){var c=el("div","wc");c.appendChild(el("b",null,d.d+" "+d.w));c.appendChild(el("span",null,d.lo+"–"+d.hi+"°C  ·  "+d.t));wc.appendChild(c);});
if(WTAIL){var c2=el("div","wc");c2.appendChild(el("b",null,WTAIL[0]));c2.appendChild(el("span",null,WTAIL[1]));wc.appendChild(c2);}dt.appendChild(wc);dt.appendChild(el("div","wsrc",WSRC));wt.appendChild(dt);wn.appendChild(wt);tail.appendChild(wn);
var mp=el("div","panel");mp.style.marginTop="14px";var mh=el("div","ph");mh.appendChild(el("h2",null," Missing items"));mp.appendChild(mh);var mb=el("div","mbox");mb.appendChild(im(ILL.bunny_sleep,""," Sleeping bunny"));var ul=el("ul","mlist");
MISSING.forEach(function(m){var li=el("li");var d=el("div");d.appendChild(el("b",null,m[0]));d.appendChild(document.createTextNode(": "+m[1]));li.appendChild(d);ul.appendChild(li);});mb.appendChild(ul);mp.appendChild(mb);tail.appendChild(mp);
tail.appendChild(el("div","sd"," Only outfits made from items already in the wardrobe(returns, cancellations, and beauty items excluded). marked next to the name"no shipping email found" items, order status is ordered but couldn’t find shipping email, please confirm it has arrived. tap a folder that has a link item  can open Musinsa product page. "));
var fs=el("div","sd fbst");fs.id="fbst";tail.appendChild(fs);
if(!isStandalone()&&FBKEY)tail.appendChild(el("div","sd","📱 To add it to your home screen, use Safari open private link → share → Add to Home Screen. Please keep the ?k= in the address bar — do not remove it, or the home-screen icon will lose its key. "));
dt0.appendChild(tail);root.appendChild(dt0);fbRefresh();}

/* ---------- shell ---------- */
function setView(v){view=v;try{localStorage.setItem(VKEY,v);}catch(e){}document.documentElement.setAttribute("data-view",v);drawTabs();window.scrollTo(0,0);}
function drawTabs(){var tb=document.getElementById("tabs");tb.innerHTML="";[["events"," Event outfits",NOPT],["wardrobe"," My wardrobe",ITEMS.length]].forEach(function(a){var b=el("button",view===a[0]?"on":"");b.type="button";b.appendChild(document.createTextNode(a[1]));b.appendChild(el("b",null,String(a[2])));b.onclick=function(){setView(a[0]);};tb.appendChild(b);});}
document.getElementById("q").addEventListener("input",function(e){q=e.target.value;renderWardrobe();});
document.getElementById("reset").addEventListener("click",function(){cls="all";cat="all";q="";document.getElementById("q").value="";renderWardrobe();});
document.getElementById("total").textContent=ITEMS.length;TYPES.forEach(function(g){NOPT+=g.opts.length;});
document.getElementById("zbun0").src=ILL.bunny_peek;document.getElementById("hang").src=ILL.bear_hanger;
renderEvents();renderWardrobe();drawTabs();fbFlush();

'''
PREVIEW=os.environ.get('COMBO_PREVIEW')=='1'
PAGEV=os.environ.get('PAGEV') or (open('/workspace/data/flow/page_version.txt',encoding='utf-8').read().strip() if os.path.exists('/workspace/data/flow/page_version.txt') else 'dev')
if PREVIEW: PAGEV=PAGEV+'-combo'   # preview builds get their own version so they never collide with the live one
WXMETA=json.load(open(W+'_wxmeta.json')) if os.path.exists(W+'_wxmeta.json') else {'intro':'','src':'','tail':None}
POOL=json.load(open(W+'_pool.json'))
JS=JS.replace('__PV__',PAGEV).replace('/*POOL*/',json.dumps(POOL,ensure_ascii=False,separators=(',',':'))).replace('/*TYPES*/',json.dumps(TYPES,ensure_ascii=False,separators=(',',':'))).replace('/*WSUM*/',json.dumps(SUM,ensure_ascii=False,separators=(',',':'))).replace('/*WINTRO*/',json.dumps(WXMETA.get('intro') or '',ensure_ascii=False)).replace('/*WSRC*/',json.dumps(WXMETA.get('src') or '',ensure_ascii=False)).replace('/*WTAIL*/',json.dumps(WXMETA.get('tail'),ensure_ascii=False)).replace('/*MISSING*/',json.dumps(MISSING,ensure_ascii=False,separators=(',',':'))).replace('/*ILL*/',json.dumps(ILL))
AUTOUPD='<script>\n/* auto-update: home-screen app resumes without reloading, so poll version.json */\n(function(){var PV0="__PV__",K="yidanAutoUpd",busy=false,last=0;\nfunction base(){return location.origin+location.pathname.replace(/[^\\/]*$/,"");}\nfunction blocked(){var a=document.activeElement;if(a&&(a.tagName==="INPUT"||a.tagName==="TEXTAREA")&&a.value)return true;if(document.querySelector(".pov"))return true;if(document.querySelector(".drag"))return true;return false;}\nfunction check(force){if(busy||document.visibilityState==="hidden")return;var now=Date.now();if(!force&&now-last<20000)return;last=now;busy=true;\nfetch(base()+"version.json?t="+now,{cache:"no-store"}).then(function(r){return r.ok?r.json():null;}).then(function(j){busy=false;var v=j&&j.v;if(!v||v===PV0)return;\nvar t=0;try{var o=JSON.parse(sessionStorage.getItem(K)||"{}");if(o.v===v)t=o.t||0;}catch(e){}\nif(now-t<120000)return; /* already tried this version in the last 2 min (CDN lag): don\'t loop */\nif(blocked()){setTimeout(function(){check(true);},15000);return;}\ntry{sessionStorage.setItem(K,JSON.stringify({v:v,t:now}));}catch(e){}\nlocation.replace(base()+"?v="+encodeURIComponent(v));}).catch(function(){busy=false;});}\ndocument.addEventListener("visibilitychange",function(){if(document.visibilityState==="visible")check(true);});\nwindow.addEventListener("pageshow",function(){check(true);});\nwindow.addEventListener("focus",function(){check(false);});\nsetInterval(function(){check(true);},180000);\ncheck(true);})();\n</script></body></html>'
# ---- "This edition X  items, no duplicates" + build asserts ----
_ids=[it['id'] for g in TYPES for o in g['opts'] for v in [o]+list(o.get('alts') or []) for it in v['items']]
CNT=len(set(_ids));CDUP=len(_ids)!=CNT
assert not CDUP, ('repeated item on page', sorted({i for i in _ids if _ids.count(i)>1}))
assert not any(str(i).startswith('P-') for i in _ids), 'P- item in recs'
assert len(PAGEV)<=24, 'page_version must fit the feedback API clip (24)'
JS=JS.replace('__PV__',PAGEV).replace('/*CNT*/',str(CNT)).replace('/*CDUP*/','true' if CDUP else 'false').replace('/*ISPREV*/','true' if PREVIEW else 'false')
if PREVIEW: AUTOUPD=AUTOUPD.replace('__PV__',PAGEV)
REL='../' if PREVIEW else ''
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Anton&family=Caveat:wght@700&family=Inter+Tight:wght@800;900&family=ZCOOL+KuaiLe&family=Noto+Serif+SC:wght@900&display=swap" rel="stylesheet">'
HTML='''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="theme-color" content="#FFF8FA">'''+('<meta name="robots" content="noindex, nofollow">' if PREVIEW else '')+'''<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content=" Yidan’s Wardrobe"><meta name="apple-mobile-web-app-status-bar-style" content="default"><link rel="apple-touch-icon" href="'''+REL+'''apple-touch-icon.png"><link rel="icon" type="image/png" sizes="32x32" href="'''+REL+'''favicon-32.png"><link rel="icon" type="image/png" sizes="48x48" href="'''+REL+'''favicon-48.png"><link rel="shortcut icon" href="'''+REL+'''favicon.png">'''+('' if PREVIEW else '<link rel="manifest" href="manifest.webmanifest">')+'''<title> Yidan’s Wardrobe </title>
<script>(function(){var v="events";try{if(localStorage.getItem("yidanWardrobeView")==="wardrobe")v="wardrobe"}catch(e){}document.documentElement.setAttribute("data-view",v)})()</script>
'''+FONTS+'''<style>'''+CSS+'''</style></head><body><div class="wrap">
<header class="ztop"><div class="zb"><img id="zbun0" alt="" width="30" height="36"><span> Yidan’s Wardrobe </span>'''+('<span class="zprev"> trial </span>' if PREVIEW else '')+'''</div><div class="zseg" id="tabs"></div></header>
<section class="evv"><div id="events"></div></section>
<section class="wdv">
<div class="panel"><div class="wh"><img id="hang" alt="" width="62" height="64"><div style="flex:1;min-width:0"><div class="ph" style="margin-bottom:0"><h2> Pick one </h2><span class="badge" id="shown"></span><button type="button" class="reset" id="reset"> Reset </button></div></div></div>
<div class="fl"> By class type </div><div class="pills" id="cls"></div>
<div class="fl"> Category </div><div class="pills" id="cats"></div>
<div class="fl"> Search </div><input type="text" id="q" placeholder=" e.g. black, Lewkin, mini skirt" enterkeyhint="search" autocomplete="off">
</div>
<div id="grid"></div>
<div class="ft"> From Musinsa and Lewkin orders  ·  <span id="total"></span>  garments, accessories, and bags (returns, cancellations, and beauty items excluded)<br> Tap a card to open the product page (Musinsa only)</div>
</section>
</div><script>
'''+data+'''</script><script>
'''+JS+'''</script>'''+AUTOUPD.replace('__PV__',PAGEV)
assert ' Hip-hop: loose top + pants' in HTML, 'hip-hop loose-top rule text missing'
assert 'https://yidan-outfit-feedback.vercel.app/api/click' in HTML and 'var PV0="'+PAGEV+'"' in HTML and 'var PV="'+PAGEV+'"' in HTML
# PRIVACY GUARD: photo-entered items (P-*, status 'owned', thumbnails in photo_items/) must never reach the public page
import re as _re, json as _jj
assert 'photo_items' not in HTML and 'source_photo' not in HTML, 'photo_items path leaked into public HTML'
assert not _re.search(r'\bP-\d{3,}', HTML), 'P- item id leaked into public HTML'
for _n in [x['product_name'] for x in _jj.load(open(W+'inventory.json')) if str(x['id']).startswith('P-') and x.get('product_name')]:
    assert _n not in HTML, 'photo-entered item name leaked: '+_n[:20]
if PREVIEW:
    OUTD=os.environ.get('COMBO_OUT') or '/tmp/wardrobe-site/preview'
    assert os.path.realpath(OUTD)!=os.path.realpath('/tmp/wardrobe-site'), 'preview must not write the site root'
    os.makedirs(OUTD,exist_ok=True)
    open(os.path.join(OUTD,'index.html'),'w',encoding='utf-8').write(HTML)
    open(os.path.join(OUTD,'version.json'),'w',encoding='utf-8').write(json.dumps({'v':PAGEV})+'\n')
    print('PREVIEW',OUTD,len(HTML)/1e6,'MB','PV',PAGEV,' This edition %d  items, %s'%(CNT,' has duplicates' if CDUP else ' no duplicates'))
    raise SystemExit(0)
open(W+' yidans-pink-wardrobe.html','w',encoding='utf-8').write(HTML)
# auto-update marker: page polls version.json and reloads when it differs from the baked PV
open(W+'version.json','w',encoding='utf-8').write(json.dumps({'v':PAGEV})+'\n')
open('/tmp/page_js.js','w',encoding='utf-8').write(data+JS)
print(len(HTML)/1e6,'MB',' This edition %d  items, %s'%(CNT,' has duplicates' if CDUP else ' no duplicates'))

# ---- PWA / home-screen assets (kept in every rebuild) ----
import shutil,json as _j,os as _o
_SI=W+'site_icons/'
_man={"name":" Yidan’s Pink Wardrobe","short_name":" Yidan’s Wardrobe","start_url":"./","id":"./","scope":"./","display":"standalone","background_color":"#F7B7C5","theme_color":"#FFF1F6","lang":"en",
 "icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png","purpose":"any"},{"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"any"},{"src":"icon-512-maskable.png","sizes":"512x512","type":"image/png","purpose":"maskable"},{"src":"apple-touch-icon.png","sizes":"180x180","type":"image/png"}]}
open(W+'manifest.webmanifest','w',encoding='utf-8').write(_j.dumps(_man,ensure_ascii=False,indent=1))
print('pwa assets:',sorted(_o.listdir(_SI)))

