import json,os
D=json.load(open('data.json'));ILL=json.load(open('ill.json'))
HEAD='''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>%s</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Anton&family=Caveat:wght@700&family=Inter+Tight:wght@500;800;900&family=ZCOOL+KuaiLe&family=Noto+Serif+SC:wght@900&display=swap" rel="stylesheet">
<style>*{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent}html,body{background:#FFF1F6}body{font-family:-apple-system,"PingFang SC","Noto Sans CJK SC",sans-serif;color:#4A1730;overflow-x:hidden}button{font-family:inherit;cursor:pointer;border:0}img{display:block}
%s</style></head><body><div id="app"></div>
<script>/* MOCKUP ONLY: static data snapshot of the live page (v20261112-d6). In production this markup is emitted by build_page.py from TYPES, the real Try another look keeps calling genOutfit()/newShuffle(), and the version.json checker + feedback API calls stay as-is. */
var D=%s,ILL=%s,E=D.events[0],vi=0;
function V(){return E.vs[vi]}function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function cnt(){return " This edition "+D.count+"  items, "+(D.dup?" has duplicates":" no duplicates")}
function swap(){vi=(vi+1)%%E.vs.length;render(true)}
%s
render(false);</script></body></html>'''
OPTS={}
# ---------------- 1 COVER ----------------
OPTS['opt1']=(' bunny  bunny  time  pack magazine',r'''
body{background:#FFD6E6}
.cv{position:relative;height:100svh;min-height:844px;overflow:hidden}
.mast{position:absolute;top:14px;left:14px;right:14px;z-index:4}
.mast small{display:flex;justify-content:space-between;font:800 10px/1 "Inter Tight";letter-spacing:.2em;color:#D6457F}
.mast h1{font:400 112px/.8 Anton,Impact;color:#D6457F;display:flex;justify-content:space-between;margin-top:6px;text-shadow:3px 3px 0 #fff}
.mast h1 span{display:inline-block;animation:drop .8s cubic-bezier(.3,1.7,.5,1) both}
@keyframes drop{from{transform:translateY(-60px) rotate(-12deg);opacity:0}}
.peek{position:absolute;top:690px;right:-10px;width:80px;z-index:3;transform:scaleX(-1) rotate(-6deg);animation:peek 2.6s ease-in-out infinite}
@keyframes peek{50%{transform:scaleX(-1) rotate(4deg) translateY(-6px)}}
.ph{position:absolute;top:98px;left:0;right:0;height:470px;background:#fff;overflow:hidden;z-index:2;border-top:4px solid #fff}
.ph img{width:100%;height:100%;object-fit:cover;object-position:center 25%;animation:zoom 1.4s cubic-bezier(.2,.8,.2,1) both}
@keyframes zoom{from{transform:scale(1.18)}}
.inset{position:absolute;right:14px;top:372px;width:118px;background:#fff;padding:6px 6px 22px;transform:rotate(5deg);box-shadow:0 10px 24px -8px rgba(74,23,48,.45);z-index:5}
.inset img{width:100%;height:120px;object-fit:cover}.inset b{position:absolute;bottom:4px;left:0;right:0;text-align:center;font:700 15px Caveat;color:#D6457F}
.lines{position:absolute;left:12px;top:150px;z-index:5;display:flex;flex-direction:column;gap:9px;max-width:230px}
.ln{display:flex;flex-direction:column;align-items:flex-start}
.ln i{font:800 10px "Inter Tight";letter-spacing:.15em;color:#fff;background:#D6457F;padding:2px 6px;border-radius:3px;font-style:normal}
.ln b{font:400 21px/1.05 Anton;text-transform:uppercase;padding:3px 7px;margin-top:2px;color:#4A1730;background:#FFE45C;transform:rotate(-2deg);box-shadow:3px 3px 0 #4A1730;animation:pop .7s steps(6,end) both}
.ln:nth-child(2) b{background:#fff;transform:rotate(1.5deg)}.ln:nth-child(3) b{background:#FFB3D1;transform:rotate(-1deg)}
@keyframes pop{0%{clip-path:inset(0 100% 0 0);background:#FF3EA5;color:#fff}40%{clip-path:inset(0 40% 0 0);background:#4A1730;color:#FFE45C}70%{transform:rotate(4deg) scale(1.08)}100%{clip-path:inset(0)}}
.badge{position:absolute;right:16px;top:116px;width:92px;height:92px;border-radius:50%;background:#D6457F;color:#fff;z-index:6;display:flex;flex-direction:column;align-items:center;justify-content:center;font:900 13px/1.1 "Inter Tight";letter-spacing:.06em;box-shadow:0 0 0 4px #fff,0 8px 18px -6px #D6457F;animation:wob 3s ease-in-out infinite}
.badge big{font:400 30px/1 Anton;letter-spacing:0}
@keyframes wob{50%{transform:rotate(10deg) scale(1.05)}}
.head{position:absolute;left:16px;right:16px;top:586px}
.kick{font:800 12px "Inter Tight";letter-spacing:.14em;color:#D6457F}
.head h2{font:900 46px/1.05 "Noto Serif SC","Noto Serif CJK SC",serif;margin:2px 0 4px;letter-spacing:-.02em}
.pal{font-size:13px;font-weight:700;color:#8E6B7E;max-width:300px}
.alts{position:absolute;left:16px;top:704px;display:flex;gap:8px;align-items:center;font:800 11px "Inter Tight";letter-spacing:.12em;color:#D6457F}.alts img{width:40px;height:40px;border-radius:50%;object-fit:cover;border:2px solid #fff;box-shadow:0 0 0 1.5px #F6C4D8}.alts img.on{box-shadow:0 0 0 2.5px #D6457F}
.bar{position:absolute;left:0;right:0;bottom:0;padding:12px 16px 18px;display:flex;align-items:center;gap:10px}
.sw{flex:1;height:58px;border-radius:999px;background:#4A1730;color:#fff;font:900 19px "PingFang SC","Noto Sans CJK SC";display:flex;align-items:center;justify-content:center;gap:10px;box-shadow:0 6px 0 #D6457F;transition:transform .1s}
.sw:active{transform:translateY(4px);box-shadow:0 2px 0 #D6457F}.sw span{display:inline-block;font-size:24px}
.sw.spin span{animation:spin .6s}@keyframes spin{to{transform:rotate(360deg)}}
.cnt{width:128px;font:800 11px/1.35 "PingFang SC","Noto Sans CJK SC";color:#4A1730}.cnt svg{display:block;margin-top:4px}
.issue{position:absolute;left:16px;top:540px;z-index:6;background:#fff;border:2px solid #4A1730;font:900 11px "Inter Tight";padding:4px 9px;border-radius:999px;letter-spacing:.1em}
.flip{animation:flip .55s cubic-bezier(.4,0,.2,1)}@keyframes flip{0%{transform:perspective(900px) rotateY(0)}50%{transform:perspective(900px) rotateY(-80deg);opacity:.3}}
''',r'''
function render(a){var v=V(),it=v.items,app=document.getElementById("app");
var bar='<svg width="120" height="16">'+Array.from({length:38},function(_,i){return '<rect x="'+(i*3.1)+'" width="'+(i%3?1:2)+'" height="16" fill="#4A1730"/>'}).join("")+'</svg>';
app.innerHTML='<div class="cv'+(a?' flip':'')+'"><header class="mast"><small><span> Yidan’s Pink Wardrobe </span><span>VOL.26  ·  NO.'+E.d.replace("/","")+'</span></small><h1>'+"BUNNY".split("").map(function(c,i){return '<span style="animation-delay:'+i*70+'ms">'+c+'</span>'}).join("")+'</h1></header>'+
'<img class="peek" src="'+ILL.bunny_peek+'">'+
'<div class="ph"><img src="'+it[0].i+'"></div>'+
'<div class="lines">'+it.map(function(x,i){return '<div class="ln"><i>'+esc(x.sl)+'</i><b style="animation-delay:'+(500+i*220)+'ms">'+esc(x.n)+'</b></div>'}).join("")+'</div>'+
'<div class="badge"><span>TONIGHT</span><big>'+esc(E.t)+'</big><span>'+esc(E.d)+' '+esc(E.w)+'</span></div>'+
(it[1]?'<div class="inset"><img src="'+it[1].i+'"><b>'+esc(it[1].sl)+' ♡</b></div>':'')+
'<div class="issue">'+esc(v.label)+'  ·  '+(vi+1)+'/'+E.vs.length+'</div>'+
'<div class="head"><div class="kick">'+esc(E.d)+' '+esc(E.w)+'  ·  '+esc(E.t)+'  ·  '+esc(E.grp)+'</div><h2>'+esc(E.n)+'</h2><div class="pal"> color story  ·  '+esc(v.pal)+' ｜ weather '+esc(E.wx)+'</div></div>'+
'<div class="alts">ALSO INSIDE '+E.vs.map(function(w,i){return '<img class="'+(i==vi?'on':'')+'" src="'+w.items[0].i+'">'}).join("")+'</div>'+'<div class="bar"><button class="sw" onclick="this.classList.add(\'spin\');setTimeout(swap,250)"><span>↻</span> Try another look </button><div class="cnt">'+cnt()+bar+'</div></div></div>';}
''')
# ---------------- 2 TIMELINE ----------------
OPTS['opt2']=(' bunny  bunny day',r'''
body{background:#fff}
.top{padding:14px 18px 0;display:flex;align-items:flex-end;justify-content:space-between}
.top h1{font:900 48px/.9 "Inter Tight";letter-spacing:-.04em;color:#4A1730}.top h1 em{font-style:normal;color:#F27BAA}
.top small{display:block;font:700 13px "PingFang SC","Noto Sans CJK SC";color:#8E6B7E;margin-bottom:6px}
.top img{width:70px;margin-bottom:-6px}
.rail{position:relative;display:flex;gap:8px;overflow:hidden;padding:30px 18px 10px}
.rail:before{content:"";position:absolute;left:18px;right:0;top:55px;height:3px;background:repeating-linear-gradient(90deg,#F6C4D8 0 6px,transparent 6px 11px)}
.dy{flex:0 0 58px;text-align:center;position:relative;font:800 11px "Inter Tight";color:#B48DA1}
.dy b{display:block;width:34px;height:34px;margin:0 auto 5px;border-radius:50%;background:#FFF0F6;border:2px solid #F6C4D8;line-height:30px;font-size:13px;color:#D6457F;position:relative;z-index:1}
.dy.on b{background:#D6457F;color:#fff;border-color:#D6457F;box-shadow:0 6px 14px -4px #D6457F}
.hop{position:absolute;left:20px;top:-4px;width:40px;z-index:2;animation:hop 1.1s cubic-bezier(.3,0,.3,1) infinite}
@keyframes hop{0%,100%{transform:translateY(0)}45%{transform:translateY(-14px) rotate(-6deg)}}
.slot{display:grid;grid-template-columns:58px minmax(0,1fr);padding:6px 18px 0;gap:8px}
.tl{position:relative;font:900 17px "Inter Tight";color:#D6457F;padding-top:6px}
.tl:after{content:"";position:absolute;left:24px;top:34px;bottom:-330px;width:2px;background:#F6C4D8}
.tl span{display:block;font:700 10px "PingFang SC","Noto Sans CJK SC";color:#8E6B7E}
.phone{border-radius:34px;background:#FFF1F6;padding:10px;box-shadow:0 24px 40px -22px rgba(214,69,127,.6),inset 0 0 0 1.5px #F6C4D8;animation:slide .7s cubic-bezier(.2,.9,.2,1) both}
@keyframes slide{from{transform:translateX(70px) rotate(4deg);opacity:0}}
.ph2{position:relative;height:262px;border-radius:26px;overflow:hidden;background:#fff}
.ph2 img{width:100%;height:100%;object-fit:cover;object-position:center 22%}
.ev{position:absolute;left:10px;right:10px;bottom:10px;background:rgba(255,255,255,.92);backdrop-filter:blur(8px);border-radius:18px;padding:9px 12px}
.ev b{font:900 21px "PingFang SC","Noto Sans CJK SC";display:block}.ev span{font:700 12px "PingFang SC","Noto Sans CJK SC";color:#8E6B7E}
.lab{position:absolute;top:10px;left:10px;background:#D6457F;color:#fff;font:800 11px "Inter Tight";padding:4px 10px;border-radius:999px;letter-spacing:.08em}
.chk{margin-top:8px;display:flex;flex-direction:column;gap:6px}
.row{display:flex;align-items:center;gap:10px;background:#fff;border-radius:16px;padding:6px 8px;box-shadow:inset 0 0 0 1.5px #F6C4D8;animation:slide .6s both}
.row img{width:42px;height:42px;border-radius:11px;object-fit:cover}
.row div{flex:1;min-width:0}.row b{display:block;font:800 13px "PingFang SC","Noto Sans CJK SC";white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.row span{font:600 11px "PingFang SC","Noto Sans CJK SC";color:#8E6B7E}
.row i{width:24px;height:24px;border-radius:50%;border:2px solid #F27BAA;display:grid;place-items:center;font-style:normal;color:#fff;font-size:13px}
.row.done i{background:#F27BAA}.row.done b{text-decoration:line-through;color:#B48DA1}
.foot{display:flex;align-items:center;gap:10px;padding:12px 18px 0 84px}
.sw{flex:1;height:52px;border-radius:999px;background:#4A1730;color:#fff;font:900 17px "PingFang SC","Noto Sans CJK SC"}
.sw:active{transform:scale(.96)}
.cnt{font:800 11px/1.3 "PingFang SC","Noto Sans CJK SC";color:#D6457F;width:96px}
''',r'''
function render(a){var v=V(),it=v.items,days=[];D.events.forEach(function(e){if(days.indexOf(e.d)<0)days.push(e.d)});
var wk={"11/12":" four","11/13":" five","11/14":" six","11/15":" ","11/16":" one","11/17":" two","11/18":" three","11/19":" four","11/20":" five","11/21":" six"};
document.getElementById("app").innerHTML='<div class="top"><div><small>'+cnt()+'</small><h1>Thu<em>.</em>12<br><em>Nov</em></h1></div><img src="'+ILL.bunny_umbrella+'"></div>'+
'<div class="rail"><img class="hop" src="'+ILL.bunny_dance+'">'+days.slice(0,6).map(function(d,i){return '<div class="dy'+(i?'':' on')+'"><b>'+d.split("/")[1]+'</b> week'+(wk[d]||"")+'</div>'}).join("")+'</div>'+
'<div class="slot"><div class="tl">'+esc(E.t)+'<span>'+esc(E.wx.split(" · ")[0])+'</span></div><div><div class="phone" '+(a?'style="animation:none;animation:slide .6s both"':'')+'><div class="ph2"><img src="'+it[0].i+'"><span class="lab">'+esc(v.label)+' '+(vi+1)+'/'+E.vs.length+'</span><div class="ev"><b>🎂 '+esc(E.n)+'</b><span>'+esc(E.d)+'  week'+esc(E.w.slice(-1))+' '+esc(E.t)+'  ·  '+esc(E.grp)+'  ·  '+esc(E.wx)+'</span></div></div></div>'+
'<div class="chk">'+it.map(function(x,i){return '<div class="row'+(i==0?' done':'')+'" style="animation-delay:'+(150+i*90)+'ms" onclick="this.classList.toggle(\'done\')"><img src="'+x.i+'"><div><b>'+esc(x.n)+'</b><span>'+esc(x.sl)+'  ·  '+esc(x.c)+'</span></div><i>✓</i></div>'}).join("")+'</div></div></div>'+
'<div class="foot"><button class="sw" onclick="swap()">↻ Try another look </button><div class="cnt"> color story <br>'+esc(v.pal)+'</div></div>';}
''')
# ---------------- 3 SCRAPBOOK ----------------
OPTS['opt3']=(' stick paper hand account',r'''
body{background:#FFF7FA;background-image:linear-gradient(#F9DCE7 1px,transparent 1px),linear-gradient(90deg,#F9DCE7 1px,transparent 1px);background-size:22px 22px}
.pg{position:relative;height:100svh;min-height:844px;overflow:hidden;font-family:"ZCOOL KuaiLe","PingFang SC",sans-serif}
.pg:before{content:"";position:absolute;left:12px;top:0;bottom:0;width:14px;background:radial-gradient(circle,#F3C2D6 4px,transparent 5px) 0 0/14px 40px}
h1{position:absolute;left:36px;top:18px;font:400 34px "ZCOOL KuaiLe";color:#D6457F;transform:rotate(-3deg)}
h1 small{display:block;font:700 18px Caveat;color:#8E6B7E;margin-left:4px}
.stamp{position:absolute;right:18px;top:20px;width:88px;height:88px;border-radius:50%;border:3px dashed #E2557F;color:#E2557F;display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(12deg);font:400 15px/1.1 "ZCOOL KuaiLe";background:rgba(255,255,255,.6)}
.stamp big{font:400 26px "ZCOOL KuaiLe"}
.tape{position:absolute;height:24px;width:96px;opacity:.85;z-index:6}
.t1{background:repeating-linear-gradient(45deg,#FFB3D1 0 8px,#FFD6E6 8px 16px)}.t2{background:radial-gradient(circle,#fff 2.5px,transparent 3px) 0 0/10px 10px,#BFE3F7}.t3{background:repeating-linear-gradient(90deg,#FFE9A8 0 10px,#FFF4CF 10px 20px)}
.pol{position:absolute;left:34px;top:120px;width:200px;background:#fff;padding:9px 9px 34px;transform:rotate(-4deg);box-shadow:0 12px 26px -12px rgba(74,23,48,.5);z-index:2}
.pol img{width:100%;height:230px;object-fit:cover}
.pol b{position:absolute;left:0;right:0;bottom:6px;text-align:center;font:400 17px "ZCOOL KuaiLe";color:#4A1730}
.st{position:absolute;background:#fff;padding:6px;border-radius:16px;box-shadow:0 0 0 2px #fff,0 10px 18px -8px rgba(74,23,48,.5);touch-action:none;cursor:grab;z-index:4;transition:transform .2s,box-shadow .2s;animation:land .6s cubic-bezier(.3,1.6,.5,1) both}
.st img{width:100%;height:100%;object-fit:cover;border-radius:11px;pointer-events:none}
.st.up{transform:scale(1.1) rotate(0)!important;box-shadow:0 22px 30px -10px rgba(74,23,48,.55);z-index:9}
@keyframes land{from{transform:translateY(-120px) rotate(30deg) scale(.6);opacity:0}}
.lb{position:absolute;font:400 16px/1.15 "ZCOOL KuaiLe";color:#4A1730;z-index:5;background:linear-gradient(transparent 55%,#FFE45C 55%)}
.lb em{display:block;font:700 15px Caveat;color:#D6457F;font-style:normal}
.note{position:absolute;right:20px;top:126px;width:126px;background:#FFE7F0;padding:12px 10px;transform:rotate(3deg);box-shadow:0 8px 14px -8px rgba(74,23,48,.4);font:400 15px/1.35 "ZCOOL KuaiLe";color:#4A1730;z-index:3}
.note i{font-style:normal;color:#D6457F}
.bun{position:absolute;width:86px;z-index:5}
.sw{position:absolute;right:22px;bottom:26px;width:118px;height:118px;border-radius:50%;background:#E2557F;color:#fff;font:400 22px "ZCOOL KuaiLe";box-shadow:inset 0 0 0 5px #E2557F,inset 0 0 0 8px #fff,0 10px 0 #B8335F;transform:rotate(-8deg);z-index:8;transition:transform .12s}
.sw:active{transform:rotate(-8deg) translateY(8px) scale(.95);box-shadow:inset 0 0 0 5px #E2557F,inset 0 0 0 8px #fff,0 2px 0 #B8335F}
.cnt{position:absolute;left:36px;bottom:30px;font:400 16px "ZCOOL KuaiLe";color:#8E6B7E;transform:rotate(-2deg);z-index:6}
.cnt b{color:#D6457F}
svg.ar{position:absolute;z-index:5}
''',r'''
var POS=[[212,340,148,168,7],[44,494,138,160,-6]];
var LB=[[230,500],[60,628],[42,388]];
function render(a){var v=V(),it=v.items;
var h='<div class="pg"><h1> Yidan の outfit hand account <small>~ tonight\'s look ♡</small></h1><div class="stamp"><span>'+esc(E.d)+'  week'+esc(E.w.slice(-1))+'</span><big>'+esc(E.t)+'</big></div>'+
'<div class="pol"><img src="'+it[0].i+'"><b>🎂 '+esc(E.n)+'</b></div><div class="tape t1" style="left:90px;top:108px;transform:rotate(-8deg)"></div>'+
'<div class="note">'+esc(v.label)+' '+(vi+1)+'/'+E.vs.length+'<br><i>'+esc(v.pal)+'</i><br> weather '+esc(E.wx.replace(" about  ",""))+'</div><div class="tape t3" style="right:44px;top:116px;width:70px;transform:rotate(14deg)"></div>';
it.slice(1).concat(it.length<3?[]:[]).forEach(function(x,k){var p=POS[k];h+='<div class="st" style="left:'+p[0]+'px;top:'+p[1]+'px;width:'+p[2]+'px;height:'+p[3]+'px;transform:rotate('+p[4]+'deg);animation-delay:'+(150+k*160)+'ms"><img src="'+x.i+'"></div><div class="tape '+(k?'t2':'t3')+'" style="left:'+(p[0]+p[2]/2-44)+'px;top:'+(p[1]-10)+'px;transform:rotate('+(-p[4]*1.5)+'deg)"></div>'});
var labs=it.map(function(x){return '<em>'+esc(x.sl)+'  · </em>'+esc(x.n)});
h+='<div class="lb" style="left:36px;top:410px;max-width:170px">'+labs[0]+' ↑</div>';
if(labs[1])h+='<div class="lb" style="left:214px;top:524px;max-width:150px">↑ '+labs[1]+'</div>';
if(labs[2])h+='<div class="lb" style="left:196px;top:600px;max-width:160px">← '+labs[2]+'</div>';
h+='<img class="bun" src="'+ILL.bunny_dance+'" style="left:8px;top:'+(it.length>2?672:500)+'px;width:84px"><img class="bun" src="'+ILL.sticker_strip+'" style="left:118px;top:690px;width:100px;transform:rotate(-6deg)">'+
'<div class="cnt">'+cnt().replace(/(\d+)/,'<b>$1</b>')+' ✓</div><button class="sw" onclick="swap()"> Try another look <br>↻</button></div>';
document.getElementById("app").innerHTML=h;
document.querySelectorAll(".st").forEach(function(s){var sx,sy,ox,oy,id=null;s.onpointerdown=function(e){id=e.pointerId;s.setPointerCapture(id);sx=e.clientX;sy=e.clientY;ox=s.offsetLeft;oy=s.offsetTop;s.classList.add("up")};s.onpointermove=function(e){if(e.pointerId!==id)return;s.style.left=ox+e.clientX-sx+"px";s.style.top=oy+e.clientY-sy+"px"};s.onpointerup=function(){id=null;s.classList.remove("up")}});}
''')
# ---------------- 4 FOLDER ----------------
OPTS['opt4']=(' butterfly butterfly tie file clip',r'''
body{background:#F6EEF2}
.wr{padding:22px 20px 0;height:100svh;min-height:844px;position:relative;overflow:hidden}
.k{font:800 12px "Inter Tight";letter-spacing:.2em;color:#C25A85}
h1{font:900 40px/1 "Inter Tight";letter-spacing:-.03em;margin:6px 0 2px}
h1 span{font-family:"PingFang SC","Noto Sans CJK SC";font-weight:900}
.when{display:inline-flex;gap:8px;align-items:center;font:800 14px "PingFang SC","Noto Sans CJK SC";color:#4A1730;background:#fff;border-radius:999px;padding:6px 12px;box-shadow:0 1px 0 #fff inset,0 6px 14px -8px rgba(74,23,48,.35);margin-top:8px}
.when b{color:#D6457F}
.stage{position:relative;height:420px;margin-top:18px;perspective:1100px}
.cards{position:absolute;z-index:1;left:50%;top:0;width:250px;height:330px;margin-left:-125px}
.cd{position:absolute;left:0;top:0;width:150px;height:200px;background:#fff;border-radius:14px;padding:7px;box-shadow:0 10px 24px -10px rgba(74,23,48,.45);transition:transform .7s cubic-bezier(.3,1.4,.4,1)}
.cd img{width:100%;height:150px;object-fit:cover;border-radius:9px}.cd b{display:block;font:800 11px "PingFang SC","Noto Sans CJK SC";margin-top:5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.cd span{font:600 10px "PingFang SC","Noto Sans CJK SC";color:#8E6B7E}
.cd.in{transform:translate(50px,120px)!important}
.fd{position:absolute;z-index:2;left:50%;top:150px;width:300px;height:250px;margin-left:-150px;transform-origin:bottom;transform-style:preserve-3d}
.back{position:absolute;inset:0;border-radius:22px;background:#F3A6C3;z-index:0}
.back:before{content:"";position:absolute;left:18px;top:-18px;width:110px;height:30px;border-radius:12px 12px 0 0;background:#F3A6C3}
.front{position:absolute;inset:0;border-radius:22px;background:linear-gradient(160deg,#FFC4DA,#F58DB4);z-index:3;transform-origin:bottom;transform:rotateX(-14deg);box-shadow:inset 0 1px 0 rgba(255,255,255,.7),0 20px 34px -16px rgba(214,69,127,.8);padding:92px 22px 22px;color:#fff;transition:transform .6s cubic-bezier(.3,1.4,.4,1)}
.front.open{transform:rotateX(-36deg)}
.front h2{font:900 21px/1.2 "PingFang SC","Noto Sans CJK SC";text-shadow:0 2px 0 rgba(180,40,90,.35)}
.front p{font:700 13px "PingFang SC","Noto Sans CJK SC";opacity:.95;margin-top:6px}
.bow{position:absolute;right:16px;top:-22px;width:86px;transform:rotate(8deg)}
.ears{position:absolute;right:46px;bottom:100%;width:90px}
.dots{display:flex;gap:14px;justify-content:center;margin-top:8px}
.dt{width:44px;height:44px;border-radius:50%;padding:0;box-shadow:0 0 0 3px #fff,0 6px 12px -6px rgba(74,23,48,.5);position:relative;overflow:hidden}
.dt i{position:absolute;inset:0}.dt.on{box-shadow:0 0 0 3px #fff,0 0 0 6px #D6457F}
.dl{text-align:center;font:800 12px "PingFang SC","Noto Sans CJK SC";color:#8E6B7E;margin-top:8px}
.sw{display:block;margin:14px auto 0;width:220px;height:54px;border-radius:999px;background:#fff;color:#D6457F;font:900 18px "PingFang SC","Noto Sans CJK SC";box-shadow:0 1px 0 #fff inset,0 10px 20px -10px rgba(214,69,127,.7),0 0 0 2px #F6C4D8}
.sw:active{transform:scale(.95)}
.cnt{position:absolute;left:0;right:0;bottom:24px;text-align:center;font:800 12px "PingFang SC","Noto Sans CJK SC";color:#B07A93}
''',r'''
var COL={"blue":"#7FA7E0"," denim blue":"#4F6E9C","white":"#fff","black":"#2B2228","pink":"#F7A1C4","gray":"#8A8590"};
function sw3(p){var m=(p.match(/[\u4e00-\u9fa5]+/g)||[]);var c=m.map(function(x){return COL[x]||"#F6C4D8"});return c}
function render(a){var v=V(),it=v.items;var n=it.length;
var cards=it.map(function(x,i){var r=(i-(n-1)/2)*16,dx=(i-(n-1)/2)*66+50;return '<div class="cd'+(a?' in':'')+'" style="transform:translate('+dx+'px,'+(18+Math.abs(i-(n-1)/2)*14)+'px) rotate('+r+'deg);z-index:'+(i+1)+'"><img src="'+x.i+'"><b>'+esc(x.n)+'</b><span>'+esc(x.sl)+'  ·  '+esc(x.c)+'</span></div>'}).join("");
var dots=E.vs.map(function(w,i){var c=sw3(w.pal);var bg=c.length>1?'linear-gradient(135deg,'+c[0]+' 0 50%,'+c[1]+' 50%)':c[0];return '<button class="dt'+(i==vi?' on':'')+'" onclick="vi='+i+';render(true)" aria-label="'+esc(w.label)+'"><i style="background:'+bg+'"></i></button>'}).join("");
document.getElementById("app").innerHTML='<div class="wr"><div class="k">TONIGHT  ·  Yidan’s Pink Wardrobe </div><h1><span>'+esc(E.n)+'</span> 🎂</h1><div class="when"><b>'+esc(E.d)+'  week'+esc(E.w.slice(-1))+' '+esc(E.t)+'</b> ·  '+esc(E.wx)+'</div>'+
'<div class="stage"><div class="cards">'+cards+'</div><div class="fd"><img class="ears" src="'+ILL.bunny_peek+'" style="transform:scaleX(-1);width:84px;right:30px"><div class="back"></div><div class="front" id="fr"><h2>'+esc(v.label)+'<br>'+esc(v.title)+'</h2><p> color story  ·  '+esc(v.pal)+'</p><p>'+n+'  items  ·  light  tap color  swap file clip </p></div></div></div>'+
'<div class="dots">'+dots+'</div><div class="dl"> Main pick  ·  alternate 1  ·  alternate 2</div><button class="sw" onclick="swap()">↻ Try another look </button><div class="cnt">'+cnt()+'</div></div>';
if(a)setTimeout(function(){document.querySelectorAll(".cd.in").forEach(function(c){c.classList.remove("in")})},60);
var f=document.getElementById("fr");f.onclick=function(){f.classList.toggle("open")};}
''')
# ---------------- 5 BENTO ----------------
OPTS['opt5']=(' bunny  bunny bento cell',r'''
body{background:#FBEAF1}
.g{display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:68px;gap:10px;padding:14px 14px}
.t{position:relative;border-radius:24px;background:linear-gradient(180deg,#FFFFFF,#FFF5F9);box-shadow:inset 0 1px 0 #fff,inset 0 0 0 1px rgba(214,69,127,.16),0 1px 1px rgba(74,23,48,.06),0 8px 16px -8px rgba(74,23,48,.25),0 22px 30px -24px rgba(214,69,127,.45);overflow:hidden;padding:12px;transition:transform .15s,box-shadow .15s;animation:rise .6s cubic-bezier(.2,.9,.3,1.2) both}
.t:active{transform:scale(.97);box-shadow:inset 0 2px 6px rgba(74,23,48,.15),inset 0 0 0 1px rgba(214,69,127,.2)}
@keyframes rise{from{transform:translateY(24px) scale(.94);opacity:0}}
.lb{font:800 10px "Inter Tight";letter-spacing:.14em;color:#C25A85;text-transform:uppercase}
.hero{grid-column:1/4;grid-row:span 4;padding:0}.hero img{width:100%;height:100%;object-fit:cover;object-position:center 20%}
.hero .lb{position:absolute;left:12px;top:12px;background:#fff;padding:4px 9px;border-radius:999px}
.time{grid-column:4;grid-row:span 2;display:flex;flex-direction:column;justify-content:space-between;background:linear-gradient(180deg,#F58DB4,#D6457F);color:#fff}
.time .lb{color:#fff;letter-spacing:.04em;white-space:nowrap}.time{padding:12px 10px}.time big{font:900 24px/1 "Inter Tight";letter-spacing:-.04em}.time span{font:700 11px "PingFang SC","Noto Sans CJK SC"}
.wx{grid-column:4;grid-row:span 2;text-align:center}.wx img{width:62px;margin:2px auto 0}.wx b{font:900 18px "Inter Tight"}
.ev{grid-column:1/5;grid-row:span 1;display:flex;align-items:center;gap:12px}
.ev h2{font:900 26px "PingFang SC","Noto Sans CJK SC";letter-spacing:-.02em}.ev span{font:700 12px "PingFang SC","Noto Sans CJK SC";color:#8E6B7E}
.it{grid-column:span 2;grid-row:span 2;display:flex;flex-direction:column}
.it img{width:100%;flex:1;min-height:0;object-fit:cover;border-radius:14px;margin-top:6px}
.it b{font:800 12px "PingFang SC","Noto Sans CJK SC";white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin-top:6px}
.dial{grid-column:span 2;grid-row:span 2;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;cursor:pointer}
.knob{width:92px;height:92px;border-radius:50%;background:conic-gradient(from 0deg,#FFD6E6,#F58DB4,#FFD6E6,#F58DB4,#FFD6E6);box-shadow:inset 0 2px 3px #fff,0 8px 16px -6px rgba(214,69,127,.7),0 0 0 6px #FFF0F6;display:grid;place-items:center;transition:transform .6s cubic-bezier(.3,1.5,.4,1)}
.knob i{width:58px;height:58px;border-radius:50%;background:#fff;display:grid;place-items:center;font:900 15px "PingFang SC","Noto Sans CJK SC";color:#D6457F;font-style:normal;box-shadow:inset 0 -2px 4px rgba(214,69,127,.2)}
.dial span{font:800 11px "PingFang SC","Noto Sans CJK SC";color:#8E6B7E}
.cnt{grid-column:span 2;grid-row:span 1;display:flex;align-items:center;gap:8px;font:800 12px/1.3 "PingFang SC","Noto Sans CJK SC"}
.cnt big{font:900 30px "Inter Tight";color:#D6457F}
.bun{grid-column:span 2;grid-row:span 1;display:flex;align-items:center;justify-content:space-between;background:#FFE7F0}
.bun img{height:64px}.bun b{font:800 12px "PingFang SC","Noto Sans CJK SC";color:#C25A85}
''',r'''
var turn=0;
function render(a){var v=V(),it=v.items;var tiles=[];
tiles.push('<div class="t ev"><div><h2>🎂 '+esc(E.n)+'</h2><span>'+esc(E.grp)+'  ·  '+esc(v.label)+' '+(vi+1)+'/'+E.vs.length+'  ·  '+esc(v.pal)+'</span></div></div>');
tiles.push('<div class="t hero"><img src="'+it[0].i+'"><span class="lb">TONIGHT LOOK</span></div>');
tiles.push('<div class="t time"><span class="lb">'+esc(E.d)+'  week'+esc(E.w.slice(-1))+'</span><big>'+esc(E.t)+'</big><span> out  door  before 30  minutes reminder </span></div>');
tiles.push('<div class="t wx"><span class="lb"> weather </span><img src="'+ILL.bunny_umbrella+'"><b>'+esc((E.wx.match(/\d+°F/)||[""])[0])+'</b></div>');
it.slice(1).forEach(function(x){tiles.push('<div class="t it"><span class="lb">'+esc(x.sl)+'</span><b>'+esc(x.n)+'</b><img src="'+x.i+'"></div>')});
tiles.push('<div class="t it"><span class="lb">'+esc(it[0].sl)+'</span><b>'+esc(it[0].n)+'</b><img src="'+it[0].i+'" style="object-position:center 30%"></div>');
tiles.push('<div class="t dial" onclick="turn+=120;this.querySelector(\'.knob\').style.transform=\'rotate(\'+turn+\'deg)\';setTimeout(swap,380)"><div class="knob" style="transform:rotate('+turn+'deg)"><i style="transform:rotate(-'+turn+'deg)"> Try another look </i></div><span> twist one below ↻</span></div>');
tiles.push('<div class="t cnt"><big>'+D.count+'</big><span>'+cnt().replace(", ","<br>")+'</span></div>');
tiles.push('<div class="t bun"><b> Tonight  also  need <br> can  can  love  love ♡</b><img src="'+ILL.bunny_peek+'"></div>');
document.getElementById("app").innerHTML='<div class="g">'+tiles.map(function(t,i){return t.replace('class="t','style="animation-delay:'+(i*55)+'ms" class="t')}).join("")+'</div>';}
''')
for k,(title,css,js) in OPTS.items():
    os.makedirs(k,exist_ok=True)
    open(k+'/index.html','w').write(HEAD%(title,css,json.dumps(D,ensure_ascii=False),json.dumps(ILL),js))
print('ok')
