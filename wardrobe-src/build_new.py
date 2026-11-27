import re,json
old=open(' Yidan’s Pink Wardrobe_old.html',encoding='utf-8').read()
m=re.search(r'const PFX=\[.*?\nconst ITEMS=[^\n]*\n',old,re.S)
data=m.group(0)
imgs=json.load(open('assets/imgs.json'))
THEMES=[("pink"," pink bunny  bear"," small bunny  ·   small  bear"),("lavender"," lavender  small  dog  small  sea raccoon"," small  dog  ·  sea raccoon"),("mint"," mint  small  cat  small duck"," small  cat  ·   small duck"),("sky"," sky penguin sea leopard"," small penguin  ·   small  sea leopard")]
tjs="const THEMES=["+",".join('{k:"%s",name:"%s",sub:"%s",banner:"%s",avatar:"%s"}'%(k,n,s,imgs[k][0],imgs[k][1]) for k,n,s in THEMES)+"];\n"
html=r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#FFF1F6"><title> Yidan’s Wardrobe </title>
<script>try{var t=localStorage.getItem("yidanWardrobeTheme");if(t)document.documentElement.setAttribute("data-theme",t)}catch(e){}</script>
<style>
:root{--bg:#FFF1F6;--dot:#F7D2E1;--line:#F6C4D8;--deep:#D6457F;--soft:#FFDCEA;--ink:#4A1730;--muted:#8E6B7E;--chip:#FFF0F6}
[data-theme=lavender]{--bg:#F7F3FF;--dot:#E2D7F8;--line:#D9CBF3;--deep:#8A5BCB;--soft:#E8DDFB;--ink:#33204F;--muted:#7C6D95;--chip:#F3EDFF}
[data-theme=mint]{--bg:#EFFAF4;--dot:#C8EBD8;--line:#BCE4CE;--deep:#2A9A70;--soft:#D6F2E4;--ink:#1F3D31;--muted:#5F8174;--chip:#E9F8F0}
[data-theme=sky]{--bg:#EEF7FF;--dot:#C7E1F8;--line:#BBD9F3;--deep:#3B87D4;--soft:#D4E9FB;--ink:#1D3350;--muted:#62799A;--chip:#E8F3FD}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html{background:var(--bg)}
body{margin:0;min-height:100vh;color:var(--ink);background-color:var(--bg);background-image:radial-gradient(var(--dot) 1.6px,transparent 1.8px);background-size:22px 22px;transition:background-color .3s;font-family:-apple-system,BlinkMacSystemFont,"SF Pro Rounded","PingFang SC","Hiragino Sans GB","Microsoft YaHei","Noto Sans CJK SC","Segoe UI",Roboto,Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}
button,input{font-family:inherit}
.wrap{max-width:1100px;margin:0 auto;padding:22px 16px 40px}
.lab{font-size:14px;font-weight:700;color:var(--muted);margin:0 4px 10px;letter-spacing:.5px}
.themes{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:16px}
.th{display:flex;align-items:center;gap:8px;text-align:left;cursor:pointer;background:#fff;border:2px solid var(--line);border-radius:24px;padding:9px 10px 9px 9px;color:var(--ink);min-width:0;transition:background .2s,border-color .2s,transform .15s}
.th:active{transform:scale(.97)}
.th img{width:42px;height:42px;border-radius:50%;border:2px solid var(--line);object-fit:cover;flex:none;background:var(--soft)}
.th .tx{min-width:0}
.th b{display:block;font-size:14px;line-height:20px;font-weight:800;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.th small{display:block;font-size:12px;line-height:16px;color:var(--muted);font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.th.on{background:var(--soft);border-color:var(--deep)}
.th.on b{color:var(--deep)}
.btns{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:8px;margin-bottom:16px}.btns .btn{grid-column:span 3;padding:0 6px;gap:5px;white-space:nowrap}.btns .btn .cnt{min-width:0;padding:0 7px}.btns .btn:nth-child(-n+3){grid-column:span 2}
.btn{flex:1 1 auto;display:inline-flex;align-items:center;justify-content:center;gap:7px;min-height:52px;padding:0 14px;font-size:15px;font-weight:800;cursor:pointer;border-radius:999px;border:2px solid var(--line);background:#fff;color:var(--muted);transition:transform .15s,background .2s}
.btn:active{transform:scale(.97)}
.btn.on{background:var(--deep);border-color:var(--deep);color:#fff;box-shadow:0 8px 18px -8px var(--deep)}
.cnt{display:inline-block;min-width:28px;text-align:center;font-size:13px;line-height:22px;font-weight:800;padding:0 9px;border-radius:999px;background:var(--soft);color:var(--deep)}
.btn.on .cnt{background:rgba(255,255,255,.28);color:#fff}
.banner{background:#fff;border:2px solid var(--line);border-radius:28px;padding:4px;margin-bottom:22px;overflow:hidden}
.banner img{display:block;width:100%;height:auto;aspect-ratio:2/1;object-fit:cover;border-radius:24px;background:var(--soft)}
h1{margin:0 4px 6px;font-size:24px;line-height:32px;font-weight:900;letter-spacing:.5px}
.sub{margin:0 4px 36px;font-size:15px;line-height:22px;color:var(--muted);font-weight:500}
.sec{position:relative;margin:0 0 20px}
.ears{position:absolute;left:34px;top:-28px;width:70px;height:44px;z-index:0}
.ears i{position:absolute;bottom:0;width:26px;height:44px;border:2px solid var(--line);border-radius:50%;background:#fff}
.ears i:before{content:"";position:absolute;left:5px;right:5px;top:8px;bottom:12px;border-radius:50%;background:var(--soft)}
.ears i:nth-child(1){left:0;transform:rotate(-8deg)}.ears i:nth-child(2){right:0;transform:rotate(8deg)}
.panel{position:relative;z-index:1;background:#fff;border:2px solid var(--line);border-radius:28px;padding:20px 18px 18px}
.ph{display:flex;align-items:center;gap:10px;margin-bottom:16px}
.ph h2{margin:0;font-size:20px;line-height:28px;font-weight:900}
.badge{font-size:13px;font-weight:800;color:var(--deep);background:var(--soft);padding:3px 12px;border-radius:999px}
.reset{margin-left:auto;background:none;border:0;color:var(--deep);font-size:15px;font-weight:700;cursor:pointer;padding:8px 4px}
.fl{font-size:14px;font-weight:800;margin:0 2px 10px}
.pills{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:18px}
.pill{display:inline-flex;align-items:center;gap:7px;min-height:44px;padding:0 8px 0 16px;font-size:15px;font-weight:700;cursor:pointer;border-radius:999px;border:2px solid var(--line);background:#fff;color:var(--ink);transition:transform .15s}
.pill:active{transform:scale(.96)}
.pill .cnt{font-size:12px;line-height:20px;min-width:26px;padding:0 8px;background:var(--chip);color:var(--muted)}
.pill.on{background:var(--soft);border-color:var(--deep);color:var(--deep)}
.pill.on .cnt{background:#fff;color:var(--deep)}
#q{width:100%;min-height:52px;border:2px solid var(--line);border-radius:20px;background:#fff;color:var(--ink);font-size:16px;font-weight:600;padding:0 18px;outline:none;transition:border-color .2s,box-shadow .2s}
#q::placeholder{color:#B8A2AF;font-weight:500}
#q:focus{border-color:var(--deep);box-shadow:0 0 0 4px var(--soft)}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.empty{text-align:center;padding:40px 16px;color:var(--muted);font-size:16px;font-weight:700;background:#fff;border:2px solid var(--line);border-radius:28px}
.card{display:flex;flex-direction:column;gap:9px;background:#fff;border:2px solid var(--line);border-radius:26px;padding:9px 9px 12px;color:var(--ink);text-decoration:none;min-width:0;transition:transform .15s,border-color .2s}
a.card:active{transform:scale(.97)}
a.card:hover{border-color:var(--deep);transform:translateY(-2px)}
.img{width:100%;aspect-ratio:1/1;border-radius:19px;overflow:hidden;background:var(--chip);display:flex;align-items:center;justify-content:center}
.img img{width:100%;height:100%;object-fit:cover;display:block}.emo{font-size:44px;opacity:.85}
.body{display:flex;flex-direction:column;gap:7px;padding:0 4px}
.tag{align-self:flex-start;font-size:12px;line-height:20px;font-weight:800;padding:0 10px;border-radius:999px}
.name{font-size:15px;line-height:21px;font-weight:800;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;word-break:break-word;min-height:42px}
.chips{display:flex;flex-wrap:wrap;gap:5px}
.chip{font-size:12px;line-height:20px;font-weight:600;background:var(--chip);color:var(--muted);border-radius:999px;padding:0 10px}
.chip.st{background:#fff;border:1.5px solid var(--line);line-height:17px}
.ft{text-align:center;margin:28px 8px 0;font-size:13px;line-height:20px;color:var(--muted);font-weight:500}
@media(min-width:560px){.banner img{aspect-ratio:auto;height:clamp(240px,34vw,360px)}.btns{display:flex;flex-wrap:wrap}.btns .btn{padding:0 22px;gap:8px;flex:0 1 auto}.grid{grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:14px}.themes{grid-template-columns:repeat(4,1fr)}h1{font-size:28px;line-height:36px}.wrap{padding-top:32px}}
@media(max-width:360px){.th img{width:40px;height:40px}.th b{font-size:14px}}
</style></head><body><div class="wrap">
<div class="lab"> try another theme  ·   tap  one  tap  then  swap </div>
<div class="themes" id="themes"></div>
<div class="btns" id="cls"></div>
<div class="banner"><img id="banner" alt="" width="960" height="480"></div>
<h1> Yidan’s Wardrobe </h1>
<p class="sub"> See what to wear before class, at a glance </p>
<div class="sec"><div class="ears"><i></i><i></i></div><div class="panel">
<div class="ph"><h2> Pick one </h2><span class="badge" id="shown"></span><button type="button" class="reset" id="reset"> Reset </button></div>
<div class="fl"> Category </div><div class="pills" id="cats"></div>
<div class="fl"> Search </div><input type="text" id="q" placeholder=" e.g. black, Lewkin, mini skirt" enterkeyhint="search" autocomplete="off">
</div></div>
<div id="grid"></div>
<div class="ft"> From Musinsa and Lewkin orders  ·  <span id="total"></span>  garments, accessories, and bags (returns, cancellations, and beauty items excluded)<br> Tap a card to open the product page (Musinsa only)</div>
</div><script>
@@THEMES@@</script><script>
@@DATA@@const CATS=[["t"," top","👚"],["b"," bottoms","🩳"],["u"," romper","🎀"],["d"," dress","👗"],["e"," set","🧸"],["o"," outerwear","🧥"],["a"," accessories","💍"],["l"," socks","🧦"],["s","shoes","👠"],["g","bag","👜"],["w"," swimwear","👙"],["i"," lingerie","🌸"]].map(function(a){return{k:a[0],label:a[1],emoji:a[2]};});
const CLASSES=[["all"," All"],["h"," Heels class"],["j"," Jazz class"],["b"," Works for either class"],["s"," everyday"]].map(function(a){return{k:a[0],label:a[1]};});
const TAGS={h:{label:" Heels class",bg:"#FFE0EC",fg:"#C2386F"},j:{label:" Jazz class",bg:"#EBE2FF",fg:"#6A45B8"},b:{label:" Works for either class",bg:"#FFEFC7",fg:"#9A6400"},s:{label:" everyday",bg:"#EEF0F2",fg:"#6B7280"}};
const TKEY="yidanWardrobeTheme",TCOLOR={pink:"#FFF1F6",lavender:"#F7F3FF",mint:"#EFFAF4",sky:"#EEF7FF"};
function inClass(t,f){if(f==="all")return true;if(f==="h")return t==="h"||t==="b";if(f==="j")return t==="j"||t==="b";return t===f;}
var cls="all",cat="all",q="",theme="pink";
try{var sv=localStorage.getItem(TKEY);if(sv&&THEMES.some(function(t){return t.k===sv;}))theme=sv;}catch(e){}
function el(tag,cn,txt){var e=document.createElement(tag);if(cn)e.className=cn;if(txt!=null)e.textContent=txt;return e;}
function applyTheme(){var t=THEMES.find(function(x){return x.k===theme;})||THEMES[0];document.documentElement.setAttribute("data-theme",t.k);document.getElementById("banner").src=t.banner;document.getElementById("banner").alt=t.name;var mc=document.querySelector('meta[name="theme-color"]');if(mc)mc.setAttribute("content",TCOLOR[t.k]);
var box=document.getElementById("themes");box.innerHTML="";THEMES.forEach(function(x){var b=el("button","th"+(x.k===t.k?" on":""));b.type="button";b.setAttribute("aria-pressed",x.k===t.k?"true":"false");var im=document.createElement("img");im.src=x.avatar;im.alt="";b.appendChild(im);var tx=el("span","tx");tx.appendChild(el("b",null,x.name));tx.appendChild(el("small",null,x.sub));b.appendChild(tx);b.onclick=function(){theme=x.k;try{localStorage.setItem(TKEY,x.k);}catch(e){}applyTheme();};box.appendChild(b);});}
function btn(on,label,n,fn){var b=el("button","btn"+(on?" on":""));b.type="button";b.appendChild(el("span",null,label));b.appendChild(el("span","cnt",String(n)));b.onclick=fn;return b;}
function pill(on,label,n,fn){var b=el("button","pill"+(on?" on":""));b.type="button";b.appendChild(el("span",null,label));b.appendChild(el("span","cnt",String(n)));b.onclick=fn;return b;}
function card(it){var c=CATS.find(function(x){return x.k===it.k;}),tag=TAGS[it.t];var box;if(it.u){box=el("a","card");box.href=it.u;box.target="_blank";box.rel="noopener noreferrer";}else box=el("div","card");
var im=el("div","img");function emo(){im.insertBefore(el("span","emo",c?c.emoji:"🎀"),im.firstChild);}
if(it.i){var g=document.createElement("img");g.src=it.i;g.alt=it.n;g.loading="lazy";g.onerror=function(){g.remove();emo();};im.appendChild(g);}else emo();
box.appendChild(im);var bd=el("div","body");var tg=el("span","tag",tag.label);tg.style.background=tag.bg;tg.style.color=tag.fg;bd.appendChild(tg);bd.appendChild(el("div","name",it.n));
var ch=el("div","chips");if(it.c)ch.appendChild(el("span","chip",it.c));ch.appendChild(el("span","chip st",it.s));bd.appendChild(ch);box.appendChild(bd);return box;}
function render(){var cr=document.getElementById("cls");cr.innerHTML="";CLASSES.forEach(function(c){cr.appendChild(btn(cls===c.k,c.label,ITEMS.filter(function(x){return inClass(x.t,c.k);}).length,function(){cls=c.k;cat="all";render();}));});
var inc=ITEMS.filter(function(x){return inClass(x.t,cls);}),cc={};inc.forEach(function(x){cc[x.k]=(cc[x.k]||0)+1;});
var kr=document.getElementById("cats");kr.innerHTML="";kr.appendChild(pill(cat==="all"," All categories",inc.length,function(){cat="all";render();}));
CATS.filter(function(c){return cc[c.k];}).forEach(function(c){kr.appendChild(pill(cat===c.k,c.label,cc[c.k],function(){cat=c.k;render();}));});
var s=q.trim().toLowerCase();var shown=ITEMS.filter(function(x){return inClass(x.t,cls)&&(cat==="all"||x.k===cat)&&(s===""||(x.n+" "+x.c+" "+x.s).toLowerCase().indexOf(s)>=0);});
document.getElementById("shown").textContent=" Showing "+shown.length+"  items";var gr=document.getElementById("grid");gr.innerHTML="";
if(shown.length){gr.className="grid";shown.forEach(function(it){gr.appendChild(card(it));});}else{gr.className="empty";gr.textContent=" Nothing matches. Try a different keyword.";}}
document.getElementById("q").addEventListener("input",function(e){q=e.target.value;render();});
document.getElementById("reset").addEventListener("click",function(){cls="all";cat="all";q="";document.getElementById("q").value="";render();});
document.getElementById("total").textContent=ITEMS.length;
applyTheme();render();
</script></body></html>
'''
html=html.replace('@@THEMES@@',tjs).replace('@@DATA@@',data)
open(' yidans-pink-wardrobe.html','w',encoding='utf-8').write(html)
print(len(html.encode()))
