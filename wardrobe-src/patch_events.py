# -*- coding: utf-8 -*-
import json,re
src=open('/workspace/wardrobe/一丹的粉粉衣橱_pre_events.html',encoding='utf-8').read()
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
.mlist li:before{content:"缺";flex:none;width:28px;height:28px;margin-top:-2px;border:2px dashed var(--deep);border-radius:9px;color:var(--deep);font-size:13px;line-height:24px;text-align:center;font-weight:900}
.mlist b{font-weight:800}
.sd{margin-top:14px;font-size:12px;line-height:18px;color:var(--muted);font-weight:500;padding:0 4px}
@media(min-width:560px){.og{grid-template-columns:repeat(auto-fill,minmax(120px,1fr))}.wchips{grid-template-columns:repeat(4,1fr)}.ev{padding:18px 20px 20px}}
'''
rep('</style></head>',CSS+'</style></head>')
rep('<script>try{var t=localStorage.getItem("yidanWardrobeTheme");if(t)document.documentElement.setAttribute("data-theme",t)}catch(e){}</script>',
 '<script>try{var t=localStorage.getItem("yidanWardrobeTheme");if(t)document.documentElement.setAttribute("data-theme",t)}catch(e){}</script>\n<script>(function(){var v="events";try{if(localStorage.getItem("yidanWardrobeView")==="wardrobe")v="wardrobe"}catch(e){}document.documentElement.setAttribute("data-view",v)})()</script>')
rep('<div class="wrap">\n<div class="lab">换个主题','<div class="wrap">\n<div class="tabs" id="tabs"></div>\n<div class="lab">换个主题')
rep('<div class="btns" id="cls"></div>','<div class="btns wv" id="cls"></div>')
rep('<p class="sub">上课前一眼找到要穿的</p>','<p class="sub" id="sub">上课前一眼找到要穿的</p>')
rep('<div class="sec"><div class="ears"><i></i><i></i></div><div class="panel">\n<div class="ph"><h2>挑一件','<div class="sec wv"><div class="ears"><i></i><i></i></div><div class="panel">\n<div class="ph"><h2>挑一件')
rep('<div id="grid"></div>','<div class="wv"><div id="grid"></div></div>\n<div id="events" class="evv"></div>')
rep('<div class="ft">来自 Musinsa','<div class="ft wv">来自 Musinsa')

JS='''
<script>
const EVD=%s;
const WSUM=%s;
const VKEY="yidanWardrobeView";
const KINDS={class:{label:"舞蹈课",bg:"#FFE0EC",fg:"#C2386F"},classgroup:{label:"舞蹈课",bg:"#FFE0EC",fg:"#C2386F"},meetup:{label:"技术聚会",bg:"#EBE2FF",fg:"#6A45B8"},culture:{label:"节日 / 文化",bg:"#FFEFC7",fg:"#9A6400"},concert:{label:"演唱会",bg:"#E3F1FF",fg:"#2F6DB5"},plan:{label:"全天计划",bg:"#FFEFC7",fg:"#9A6400"}};
var view=document.documentElement.getAttribute("data-view")||"events";
function oitem(it){var box;if(it.miss){box=el("div","oi ms");var im=el("div","img","缺");box.appendChild(im);box.appendChild(el("div","sl","缺"));box.appendChild(el("div","nm",it.n));return box;}
if(it.u){box=el("a","oi");box.href=it.u;box.target="_blank";box.rel="noopener noreferrer";}else box=el("div","oi");
var im2=el("div","img");function ph(){im2.innerHTML="";im2.appendChild(document.createTextNode("无图"));}
if(it.i){var g=document.createElement("img");g.src=it.i;g.alt=it.n;g.loading="lazy";g.onerror=function(){g.remove();ph();};im2.appendChild(g);}else ph();
box.appendChild(im2);box.appendChild(el("div","sl",it.sl));box.appendChild(el("div","nm",it.n));
var co=el("div","co");co.appendChild(document.createTextNode(it.c||"\\u00a0"));if(it.w){var em=el("em",null," · 未见发货邮件");co.appendChild(em);}box.appendChild(co);return box;}
function ogrid(items,miss){var g=el("div","og");items.forEach(function(it){g.appendChild(oitem(it));});(miss||[]).forEach(function(m){g.appendChild(oitem({miss:1,n:m}));});return g;}
function evCard(o){var c=el("div","ev"+((o.kind==="class"||o.kind==="classgroup")?" cp":""));var k=KINDS[o.kind]||KINDS.culture;
var t=el("div","evt");t.appendChild(el("span","tm",o.time));var tg=el("span","tag",k.label);tg.style.background=k.bg;tg.style.color=k.fg;t.appendChild(tg);c.appendChild(t);
c.appendChild(el("h3",null,o.name));c.appendChild(el("div","pl",o.place));c.appendChild(el("div","wx","天气 · "+o.wx));
if(o.kind==="plan")c.appendChild(el("div","plh","底搭（一整天都穿这套）"));
c.appendChild(ogrid(o.items,o.miss));
if(o.note)c.appendChild(el("div","nt",o.note));
var w=el("div","why");w.appendChild(el("b",null,"为什么"));w.appendChild(document.createTextNode(o.reason));c.appendChild(w);
if(o.swaps){c.appendChild(el("div","plh","每场怎么换"));var L=el("div","sws");o.swaps.forEach(function(s){var b=el("div","sw");var st=el("div","st");st.appendChild(el("b",null,s.name));st.appendChild(el("span",null,s.time));b.appendChild(st);b.appendChild(el("div","sp",s.place));b.appendChild(el("div","wx","天气 · "+s.wx));b.appendChild(el("div","sc",s.chg));if(s.items.length||s.miss.length)b.appendChild(ogrid(s.items,s.miss));L.appendChild(b);});c.appendChild(L);}
return c;}
function renderEvents(){var root=document.getElementById("events");root.innerHTML="";
var sec=el("div","sec");var ears=el("div","ears");ears.appendChild(document.createElement("i"));ears.appendChild(document.createElement("i"));sec.appendChild(ears);
var p=el("div","panel");p.appendChild(el("div","wl","天气 · 西雅图 / Bellevue"));p.appendChild(el("div","wsum","11/3–11/12 约 4–15°C。11/4–11/8 连续小雨（11/8 最湿，约 6 mm），11/9 起转多云，11/10–11/12 基本不下雨，11/15 演唱会当天有雨。"));var dt=document.createElement("details");dt.className="wdt";var sm=document.createElement("summary");sm.textContent="逐日天气";dt.appendChild(sm);var wc=el("div","wchips");
WSUM.forEach(function(d){var c=el("div","wc");c.appendChild(el("b",null,d.d+" "+d.w));c.appendChild(el("span",null,d.lo+"–"+d.hi+"°C · "+d.t));wc.appendChild(c);});
var c2=el("div","wc");c2.appendChild(el("b",null,"11/18 以后"));c2.appendChild(el("span",null,"典型 5–11°C · 常有小雨"));wc.appendChild(c2);
dt.appendChild(wc);p.appendChild(dt);p.appendChild(el("div","wsrc","11/17 前为预报（Open-Meteo 温度 + NWS 降雨概率），11/18 以后超出预报，按典型 11 月中旬天气估计。"));sec.appendChild(p);root.appendChild(sec);
var cur="";EVD.forEach(function(o){if(o.date!==cur){cur=o.date;var dh=el("div","dayh");dh.appendChild(el("h2",null,o.date+" "+o.dow));var s=WSUM.find(function(x){return x.d===o.date;});if(s)dh.appendChild(el("small",null,s.lo+"–"+s.hi+"°C · "+s.t));root.appendChild(dh);}root.appendChild(evCard(o));});
var ms=el("div","sec");var e2=el("div","ears");e2.appendChild(document.createElement("i"));e2.appendChild(document.createElement("i"));ms.appendChild(e2);
var mp=el("div","panel");var mh=el("div","ph");mh.appendChild(el("h2",null,"缺的单品"));mp.appendChild(mh);var ul=el("ul","mlist");
MISSING.forEach(function(m){var li=el("li");var d=el("div");d.appendChild(el("b",null,m[0]));d.appendChild(document.createTextNode("："+m[1]));li.appendChild(d);ul.appendChild(li);});
mp.appendChild(ul);ms.appendChild(mp);var gap=el("div");gap.style.height="26px";root.appendChild(gap);root.appendChild(ms);
root.appendChild(el("div","sd","只用衣橱里已有的单品搭配（已排除退货、取消和美妆）。名称旁标“未见发货邮件”的单品，订单状态是已下单但没找到发货邮件，请确认已到货。点有链接的单品可打开 Musinsa 商品页。"));}
const MISSING=%s;
function setView(v){view=v;try{localStorage.setItem(VKEY,v);}catch(e){}document.documentElement.setAttribute("data-view",v);drawTabs();var s=document.getElementById("sub");s.textContent=v==="events"?"按活动搭配 · 只用衣橱里已有的单品":"上课前一眼找到要穿的";window.scrollTo(0,0);}
function drawTabs(){var tb=document.getElementById("tabs");tb.innerHTML="";tb.appendChild(btn(view==="events","活动穿搭",EVD.length,function(){setView("events");}));tb.appendChild(btn(view==="wardrobe","我的衣橱",ITEMS.length,function(){setView("wardrobe");}));}
renderEvents();drawTabs();document.getElementById("sub").textContent=view==="events"?"按活动搭配 · 只用衣橱里已有的单品":"上课前一眼找到要穿的";
</script>
'''
MISSING=[["干净的室内舞蹈鞋","只有 5 双鞋（2 双玛丽珍、1 双靴子、2 双拖鞋），都不适合进教室；11 节课目前只能光脚或穿袜上课。"],
["高跟舞鞋 / 爵士舞鞋","11/7 Doja Cat Night 需要 heels 感，衣橱里没有任何高跟鞋。"],
["防水靴 / 雨具","11/4–11/8、11/15 有雨，Rusk 靴子和玛丽珍都不防水，也没有雨伞。"],
["真正保暖的外套","7 件外套是短款毛绒夹克、薄涂层夹克和开衫，没有长款羊毛或羽绒外套，5–8°C 的夜晚偏薄。"],
["可奔跑、可站一整晚的运动鞋","11/6 鬼屋和 11/15 BOYNEXTDOOR 站席需要，目前只能用靴子或厚底玛丽珍凑合。"],
["手套","有帽子、围巾和腿套，但没有手套；11/15 排队和 11/20 之后的夜晚会冷。"]]
js=JS%(json.dumps(EV,ensure_ascii=False,separators=(',',':')),json.dumps(SUM,ensure_ascii=False,separators=(',',':')),json.dumps(MISSING,ensure_ascii=False,separators=(',',':')))
assert h.count('</body>')==1
h=h.replace('</body>',js+'</body>')
open('/workspace/wardrobe/一丹的粉粉衣橱.html','w',encoding='utf-8').write(h)
open('/workspace/wardrobe/_events_script.js','w',encoding='utf-8').write(js)
print(len(h))
