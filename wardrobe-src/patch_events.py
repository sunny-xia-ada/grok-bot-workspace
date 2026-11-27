# -*- coding: utf-8 -*-
import json,re
src=open('/workspace/wardrobe/yidans-pink-wardrobe_pre_events.html',encoding='utf-8').read()
EV=json.load(open('/workspace/wardrobe/_events.json'))
SUM=json.load(open('/workspace/wardrobe/_wxsum.json'))
h=src
def rep(a,b,cnt=1):
    global h
    assert h.count(a)>=1,a[:60]
    h=h.replace(a,b,cnt)

CSS='''
.tabs{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:16px}.tabs .btn{padding:0 8px;white-space:nowrap}
.evv{display:none}[data-view=events] .evv{display:block}[data-view=events] .wv{display:none!important}
.wl{font-size:15px;font-weight:800;margin:0 2px 10px}
.wchips{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:12px}
.wc{background:var(--chip);border-radius:16px;padding:8px 12px;min-width:0}
.wc b{display:block;font-size:13px;line-height:18px;font-weight:800}
.wc span{display:block;font-size:12px;line-height:17px;color:var(--muted);font-weight:600}
.wsum{font-size:14px;line-height:21px;font-weight:500;margin:0 2px 10px}
.wdt{margin-bottom:10px}.wdt summary{cursor:pointer;font-size:14px;font-weight:800;color:var(--deep);padding:6px 2px;list-style:none}.wdt summary::-webkit-details-marker{display:none}.wdt summary:after{content:" ▾"}.wdt[open] summary:after{content:" ▴"}.wdt .wchips{margin:8px 0 2px}
.wsrc{font-size:12px;line-height:18px;color:var(--muted);font-weight:500}
.dayh{display:flex;align-items:baseline;flex-wrap:wrap;gap:4px 10px;margin:26px 4px 12px}
.dayh h2{margin:0;font-size:20px;line-height:28px;font-weight:900}
.dayh small{font-size:13px;line-height:20px;font-weight:700;color:var(--muted)}
.ev{background:#fff;border:2px solid var(--line);border-radius:26px;padding:14px 14px 15px;margin:0 0 12px}
.evt{display:flex;align-items:center;flex-wrap:wrap;gap:6px 8px}
.evt .tm{font-size:14px;line-height:20px;font-weight:800;color:var(--deep)}
.ev h3{margin:8px 0 2px;font-size:17px;line-height:24px;font-weight:900;word-break:break-word}
.ev .pl{font-size:13px;line-height:19px;color:var(--muted);font-weight:600}
.wx{margin:10px 0 12px;background:var(--chip);border-radius:14px;padding:7px 12px;font-size:13px;line-height:19px;font-weight:600}
.og{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px 8px}
.oi{min-width:0;display:flex;flex-direction:column;gap:4px;color:var(--ink);text-decoration:none}
a.oi:hover .img{border-color:var(--deep)}
.oi .img{border-radius:15px;border:1.5px solid var(--line);font-size:11px;color:var(--muted);font-weight:700}
.oi .sl{font-size:11px;line-height:15px;font-weight:800;color:var(--deep)}
.oi .nm{font-size:12px;line-height:16px;font-weight:700;display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden;word-break:break-word}
.oi .co{font-size:11px;line-height:15px;color:var(--muted);font-weight:600}
.oi .co em{font-style:normal;color:#9A6400}
.oi.ms .img{border:2px dashed var(--deep);background:var(--chip);color:var(--deep);font-size:18px;font-weight:900}
.oi.ms .nm{color:var(--deep)}
.why{margin-top:12px;font-size:14px;line-height:21px;font-weight:500}
.why b{color:var(--deep);font-weight:800;margin-right:4px}
.nt{margin-top:10px;font-size:13px;line-height:19px;font-weight:700;color:#9A6400;background:#FFF6DC;border-radius:12px;padding:6px 12px}
.ev.cp{padding:12px 12px 13px}.ev.cp h3{font-size:16px;line-height:22px}.ev.cp .oi .nm{font-size:11.5px;line-height:15px}.ev.cp .why{font-size:13px;line-height:19px}
.sws{margin-top:14px;display:flex;flex-direction:column;gap:10px}
.sw{border:2px solid var(--line);border-radius:20px;padding:11px 12px 12px;background:#fff}
.sw .st{display:flex;flex-wrap:wrap;align-items:baseline;gap:2px 8px}
.sw .st b{font-size:15px;line-height:21px;font-weight:900}
.sw .st span{font-size:13px;font-weight:800;color:var(--deep)}
.sw .sp{font-size:12px;line-height:18px;color:var(--muted);font-weight:600}
.sw .sc{margin:6px 0 8px;font-size:13px;line-height:19px;font-weight:500}
.sw .og{gap:8px}
.sw .oi .nm{font-size:11.5px;line-height:15px}
.sw .wx{margin:6px 0 8px;padding:5px 10px;font-size:12px;line-height:17px}
.plh{font-size:14px;font-weight:800;margin:14px 2px 8px;color:var(--ink)}
.mlist{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:10px}
.mlist li{display:flex;gap:10px;align-items:flex-start;font-size:14px;line-height:21px;font-weight:500}
.mlist li:before{content:"missing";flex:none;width:28px;height:28px;margin-top:-2px;border:2px dashed var(--deep);border-radius:9px;color:var(--deep);font-size:13px;line-height:24px;text-align:center;font-weight:900}
.mlist b{font-weight:800}
.sd{margin-top:14px;font-size:12px;line-height:18px;color:var(--muted);font-weight:500;padding:0 4px}
@media(min-width:560px){.og{grid-template-columns:repeat(auto-fill,minmax(120px,1fr))}.wchips{grid-template-columns:repeat(4,1fr)}.ev{padding:18px 20px 20px}}
'''
rep('</style></head>',CSS+'</style></head>')
rep('<script>try{var t=localStorage.getItem("yidanWardrobeTheme");if(t)document.documentElement.setAttribute("data-theme",t)}catch(e){}</script>',
 '<script>try{var t=localStorage.getItem("yidanWardrobeTheme");if(t)document.documentElement.setAttribute("data-theme",t)}catch(e){}</script>\n<script>(function(){var v="events";try{if(localStorage.getItem("yidanWardrobeView")==="wardrobe")v="wardrobe"}catch(e){}document.documentElement.setAttribute("data-view",v)})()</script>')
rep('<div class="wrap">\n<div class="lab"> try another theme','<div class="wrap">\n<div class="tabs" id="tabs"></div>\n<div class="lab"> try another theme')
rep('<div class="btns" id="cls"></div>','<div class="btns wv" id="cls"></div>')
rep('<p class="sub"> See what to wear before class, at a glance </p>','<p class="sub" id="sub"> See what to wear before class, at a glance </p>')
rep('<div class="sec"><div class="ears"><i></i><i></i></div><div class="panel">\n<div class="ph"><h2> Pick one','<div class="sec wv"><div class="ears"><i></i><i></i></div><div class="panel">\n<div class="ph"><h2> Pick one')
rep('<div id="grid"></div>','<div class="wv"><div id="grid"></div></div>\n<div id="events" class="evv"></div>')
rep('<div class="ft"> come self Musinsa','<div class="ft wv"> come self Musinsa')

JS='''
<script>
const EVD=%s;
const WSUM=%s;
const VKEY="yidanWardrobeView";
const KINDS={class:{label:" Dance class",bg:"#FFE0EC",fg:"#C2386F"},classgroup:{label:" Dance class",bg:"#FFE0EC",fg:"#C2386F"},meetup:{label:" tech gathering",bg:"#EBE2FF",fg:"#6A45B8"},culture:{label:" festival / culture",bg:"#FFEFC7",fg:"#9A6400"},concert:{label:" concert",bg:"#E3F1FF",fg:"#2F6DB5"},plan:{label:" all day  plan plan",bg:"#FFEFC7",fg:"#9A6400"}};
var view=document.documentElement.getAttribute("data-view")||"events";
function oitem(it){var box;if(it.miss){box=el("div","oi ms");var im=el("div","img","missing");box.appendChild(im);box.appendChild(el("div","sl","missing"));box.appendChild(el("div","nm",it.n));return box;}
if(it.u){box=el("a","oi");box.href=it.u;box.target="_blank";box.rel="noopener noreferrer";}else box=el("div","oi");
var im2=el("div","img");function ph(){im2.innerHTML="";im2.appendChild(document.createTextNode(" No image"));}
if(it.i){var g=document.createElement("img");g.src=it.i;g.alt=it.n;g.loading="lazy";g.onerror=function(){g.remove();ph();};im2.appendChild(g);}else ph();
box.appendChild(im2);box.appendChild(el("div","sl",it.sl));box.appendChild(el("div","nm",it.n));
var co=el("div","co");co.appendChild(document.createTextNode(it.c||"\\u00a0"));if(it.w){var em=el("em",null,"  ·  no shipping email found");co.appendChild(em);}box.appendChild(co);return box;}
function ogrid(items,miss){var g=el("div","og");items.forEach(function(it){g.appendChild(oitem(it));});(miss||[]).forEach(function(m){g.appendChild(oitem({miss:1,n:m}));});return g;}
function evCard(o){var c=el("div","ev"+((o.kind==="class"||o.kind==="classgroup")?" cp":""));var k=KINDS[o.kind]||KINDS.culture;
var t=el("div","evt");t.appendChild(el("span","tm",o.time));var tg=el("span","tag",k.label);tg.style.background=k.bg;tg.style.color=k.fg;t.appendChild(tg);c.appendChild(t);
c.appendChild(el("h3",null,o.name));c.appendChild(el("div","pl",o.place));c.appendChild(el("div","wx"," weather  ·  "+o.wx));
if(o.kind==="plan")c.appendChild(el("div","plh"," base layer( one all day  all  wear  this  looks)"));
c.appendChild(ogrid(o.items,o.miss));
if(o.note)c.appendChild(el("div","nt",o.note));
var w=el("div","why");w.appendChild(el("b",null," why"));w.appendChild(document.createTextNode(o.reason));c.appendChild(w);
if(o.swaps){c.appendChild(el("div","plh"," each  event  how   swap"));var L=el("div","sws");o.swaps.forEach(function(s){var b=el("div","sw");var st=el("div","st");st.appendChild(el("b",null,s.name));st.appendChild(el("span",null,s.time));b.appendChild(st);b.appendChild(el("div","sp",s.place));b.appendChild(el("div","wx"," weather  ·  "+s.wx));b.appendChild(el("div","sc",s.chg));if(s.items.length||s.miss.length)b.appendChild(ogrid(s.items,s.miss));L.appendChild(b);});c.appendChild(L);}
return c;}
function renderEvents(){var root=document.getElementById("events");root.innerHTML="";
var sec=el("div","sec");var ears=el("div","ears");ears.appendChild(document.createElement("i"));ears.appendChild(document.createElement("i"));sec.appendChild(ears);
var p=el("div","panel");p.appendChild(el("div","wl"," Weather  ·  Seattle / Bellevue"));p.appendChild(el("div","wsum","11/3–11/12  about  4–15°C. 11/4–11/8 several days of light rain(11/8 wettest,  about  6 mm), 11/9 on turning cloudy, 11/10–11/12 little to no rain, 11/15 on concert day rain. "));var dt=document.createElement("details");dt.className="wdt";var sm=document.createElement("summary");sm.textContent=" Daily forecast";dt.appendChild(sm);var wc=el("div","wchips");
WSUM.forEach(function(d){var c=el("div","wc");c.appendChild(el("b",null,d.d+" "+d.w));c.appendChild(el("span",null,d.lo+"–"+d.hi+"°C  ·  "+d.t));wc.appendChild(c);});
var c2=el("div","wc");c2.appendChild(el("b",null," After 11/18"));c2.appendChild(el("span",null," Typically 5–11°C  ·  often light rain"));wc.appendChild(c2);
dt.appendChild(wc);p.appendChild(dt);p.appendChild(el("div","wsrc"," Through 11/17: forecast (Open-Meteo temperature + NWS rain chance). After 11/18: beyond the forecast; typical mid-November weather is used."));sec.appendChild(p);root.appendChild(sec);
var cur="";EVD.forEach(function(o){if(o.date!==cur){cur=o.date;var dh=el("div","dayh");dh.appendChild(el("h2",null,o.date+" "+o.dow));var s=WSUM.find(function(x){return x.d===o.date;});if(s)dh.appendChild(el("small",null,s.lo+"–"+s.hi+"°C  ·  "+s.t));root.appendChild(dh);}root.appendChild(evCard(o));});
var ms=el("div","sec");var e2=el("div","ears");e2.appendChild(document.createElement("i"));e2.appendChild(document.createElement("i"));ms.appendChild(e2);
var mp=el("div","panel");var mh=el("div","ph");mh.appendChild(el("h2",null," Missing items"));mp.appendChild(mh);var ul=el("ul","mlist");
MISSING.forEach(function(m){var li=el("li");var d=el("div");d.appendChild(el("b",null,m[0]));d.appendChild(document.createTextNode(": "+m[1]));li.appendChild(d);ul.appendChild(li);});
mp.appendChild(ul);ms.appendChild(mp);var gap=el("div");gap.style.height="26px";root.appendChild(gap);root.appendChild(ms);
root.appendChild(el("div","sd"," Only outfits made from items already in the wardrobe(returns, cancellations, and beauty items excluded). marked next to the name"no shipping email found" items, order status is ordered but couldn’t find shipping email, please confirm it has arrived. tap a linked item to open Musinsa product page. "));}
const MISSING=%s;
function setView(v){view=v;try{localStorage.setItem(VKEY,v);}catch(e){}document.documentElement.setAttribute("data-view",v);drawTabs();var s=document.getElementById("sub");s.textContent=v==="events"?" press events  pair with with   ·  only use in the wardrobe ones you already have item":" See what to wear before class, at a glance";window.scrollTo(0,0);}
function drawTabs(){var tb=document.getElementById("tabs");tb.innerHTML="";tb.appendChild(btn(view==="events"," Event outfits",EVD.length,function(){setView("events");}));tb.appendChild(btn(view==="wardrobe"," My wardrobe",ITEMS.length,function(){setView("wardrobe");}));}
renderEvents();drawTabs();document.getElementById("sub").textContent=view==="events"?" press events  pair with with   ·  only use in the wardrobe ones you already have item":" See what to wear before class, at a glance";
</script>
'''
MISSING=[[" Clean indoor dance shoes"," only 5 pairs of shoes(2  pairs Mary Janes, 1  pairs boots, 2  pairs slippers), none of them good for into the studio; 11 class you can only take barefoot or in socks for now. "],
[" heels dance shoes / jazz dance shoes","11/7 Doja Cat Night need heels  feel, in the wardrobe does not have any heels shoes. "],
[" waterproof boots / rain gear","11/4–11/8, 11/15 rain, Rusk boots  and  Mary Janes none of them are waterproof, also no rain umbrella. "],
[" truly warm outerwear","7  items outerwear is a short cut fleece jacket, thin coated jacket and cardigan, no long wool or down outerwear, 5–8°C is a bit thin for the evening. "],
[" you can run in, Sneakers comfortable enough to stand in all night","11/6 haunted house  and  11/15 BOYNEXTDOOR standing-room needs, currently can only use boots or platform Mary Janes will do in a pinch. "],
[" gloves"," has  hat, a scarf and leg warmers, but there is no gloves; 11/15 queue  and  11/20 later evenings will be cold. "]]
js=JS%(json.dumps(EV,ensure_ascii=False,separators=(',',':')),json.dumps(SUM,ensure_ascii=False,separators=(',',':')),json.dumps(MISSING,ensure_ascii=False,separators=(',',':')))
assert h.count('</body>')==1
h=h.replace('</body>',js+'</body>')
open('/workspace/wardrobe/yidans-pink-wardrobe.html','w',encoding='utf-8').write(h)
open('/workspace/wardrobe/_events_script.js','w',encoding='utf-8').write(js)
print(len(h))
