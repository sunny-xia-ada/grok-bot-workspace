#!/usr/bin/env python3
"""Build the combined magazine + scrapbook + folder mockup (local only)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path("/workspace/design-mockups/20261112")
OUT = ROOT / "combo" / "index.html"
D = json.loads((ROOT / "data.json").read_text())
ILL = json.loads((ROOT / "ill.json").read_text())

CSS = r"""
*{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent}
html,body{background:#121014}
body{font-family:-apple-system,"PingFang SC","Noto Sans CJK SC",sans-serif;color:#FFF6F8;overflow-x:hidden}
button{font-family:inherit;cursor:pointer;border:0;background:none;color:inherit}
img{display:block}

/* ===== COVER (opt1 × blackpink) ===== */
.cv{position:relative;height:100svh;min-height:844px;background:#121014;overflow:hidden;z-index:2;box-shadow:0 28px 48px -16px rgba(0,0,0,.75)}
.mast{position:absolute;top:14px;left:14px;right:14px;z-index:4}
.mast small{display:flex;justify-content:space-between;font:800 10px/1 "Inter Tight";letter-spacing:.2em;color:#FF5BA8}
.mast h1{font:400 112px/.8 Anton,Impact;color:#FF5BA8;display:flex;justify-content:space-between;margin-top:6px;text-shadow:3px 3px 0 #fff}
.mast h1 span{display:inline-block;animation:drop .8s cubic-bezier(.3,1.7,.5,1) both}
@keyframes drop{from{transform:translateY(-60px) rotate(-12deg);opacity:0}}
.ph{position:absolute;top:98px;left:0;right:0;height:470px;background:#1A0A10;overflow:hidden;z-index:2;border-top:4px solid #fff;border-bottom:4px solid #fff}
.ph img{width:100%;height:100%;object-fit:cover;object-position:center 25%;animation:zoom 1.4s cubic-bezier(.2,.8,.2,1) both}
@keyframes zoom{from{transform:scale(1.18)}}
.inset{position:absolute;right:14px;top:372px;width:118px;background:#fff;padding:6px 6px 22px;transform:rotate(5deg);box-shadow:0 10px 24px -8px rgba(0,0,0,.55);z-index:5}
.inset img{width:100%;height:120px;object-fit:cover}
.inset b{position:absolute;bottom:4px;left:0;right:0;text-align:center;font:700 15px Caveat;color:#FF5BA8}
.lines{position:absolute;left:12px;top:150px;z-index:5;display:flex;flex-direction:column;gap:9px;max-width:230px}
.ln{display:flex;flex-direction:column;align-items:flex-start}
.ln i{font:800 10px "Inter Tight";letter-spacing:.15em;color:#fff;background:#FF5BA8;padding:2px 6px;border-radius:3px;font-style:normal}
.ln b{font:400 21px/1.05 Anton;text-transform:uppercase;padding:3px 7px;margin-top:2px;color:#1A0A10;background:#FFE45C;transform:rotate(-2deg);box-shadow:3px 3px 0 #1A0A10;animation:pop .7s steps(6,end) both}
.ln:nth-child(2) b{background:#fff;transform:rotate(1.5deg)}
.ln:nth-child(3) b{background:#FFB3D1;transform:rotate(-1deg)}
@keyframes pop{0%{clip-path:inset(0 100% 0 0);background:#FF3EA5;color:#fff}40%{clip-path:inset(0 40% 0 0);background:#1A0A10;color:#FFE45C}70%{transform:rotate(4deg) scale(1.08)}100%{clip-path:inset(0)}}
.badge{position:absolute;right:16px;top:116px;width:92px;height:92px;border-radius:50%;background:#FF5BA8;color:#fff;z-index:6;display:flex;flex-direction:column;align-items:center;justify-content:center;font:900 13px/1.1 "Inter Tight";letter-spacing:.06em;box-shadow:0 0 0 4px #fff,0 8px 18px -6px #FF5BA8;animation:wob 3s ease-in-out infinite;text-align:center}
.badge big{font:400 30px/1 Anton;letter-spacing:0}
@keyframes wob{50%{transform:rotate(10deg) scale(1.05)}}
.issue{position:absolute;left:16px;top:540px;z-index:6;background:#fff;border:2px solid #FF5BA8;color:#1A0A10;font:900 11px "Inter Tight";padding:4px 9px;border-radius:999px;letter-spacing:.1em}
.head{position:absolute;left:16px;right:16px;top:586px;z-index:4}
.kick{font:800 12px "Inter Tight";letter-spacing:.14em;color:#FF5BA8}
.head h2{font:900 46px/1.05 "Noto Serif SC","Noto Serif CJK SC",serif;margin:2px 0 6px;letter-spacing:-.02em;color:#FFF6F8}
.pal{font-size:13px;font-weight:700;color:#C9A0B0;line-height:1.45}
.peek-halo{position:absolute;bottom:8px;right:-18px;width:118px;height:118px;border-radius:50%;background:radial-gradient(circle,#FFD6E6 0%,#FFD6E6cc 52%,#FFD6E600 72%);z-index:2;pointer-events:none}
.peek{position:absolute;bottom:8px;right:-10px;width:80px;z-index:3;transform:scaleX(-1) rotate(-6deg);animation:peek 2.6s ease-in-out infinite}
@keyframes peek{50%{transform:scaleX(-1) rotate(4deg) translateY(-6px)}}
.hint{position:absolute;left:0;right:90px;bottom:22px;z-index:4;text-align:center;font:800 11px/1 "Inter Tight";letter-spacing:.16em;color:#FF5BA8;animation:bob 2.2s ease-in-out infinite}
.hint span{display:block;margin-top:4px;font-size:14px}
@keyframes bob{50%{transform:translateY(5px)}}
.flip{animation:flip .55s cubic-bezier(.4,0,.2,1)}
@keyframes flip{0%{transform:perspective(900px) rotateY(0)}50%{transform:perspective(900px) rotateY(-80deg);opacity:.3}}

/* ===== SCRAPBOOK (opt3 on dark grid) + FOLDER (opt4) ===== */
.book{position:relative;min-height:100svh;padding:12px 14px 12px 30px;background:#161018;background-image:linear-gradient(rgba(255,91,168,.13) 1px,transparent 1px),linear-gradient(90deg,rgba(255,91,168,.13) 1px,transparent 1px);background-size:22px 22px;overflow:hidden}
.book:before{content:"";position:absolute;left:10px;top:0;bottom:0;width:16px;background:radial-gradient(circle,#FF5BA8 4.5px,transparent 5.5px) 0 18px/16px 40px;z-index:1}
.book-top{position:relative;min-height:110px;padding-right:140px;margin-bottom:0;overflow:visible}
.tape{position:absolute;height:24px;width:96px;opacity:.88;z-index:6;pointer-events:none}
.t1{background:repeating-linear-gradient(45deg,#FFB3D1 0 8px,#FF5BA8 8px 16px)}
.t2{background:radial-gradient(circle,#fff 2.5px,transparent 3px) 0 0/10px 10px,#3A2A22}
.t3{background:repeating-linear-gradient(90deg,#FFE9A8 0 10px,#FFF4CF 10px 20px)}
.t4{background:repeating-linear-gradient(45deg,#1A0A10 0 7px,#FF5BA8 7px 14px)}
.book-k{font:400 26px/1 "ZCOOL KuaiLe";color:#FF5BA8;transform:rotate(-2deg);margin:4px 0 0}
.book-k small{display:block;font:700 16px Caveat;color:#FFB3D1;margin:2px 0 0 4px}
.note{position:absolute;right:8px;top:4px;width:124px;background:#FFE7F0;color:#1A0A10;padding:8px 9px 10px;transform:rotate(3deg);box-shadow:0 8px 14px -8px rgba(0,0,0,.5);font:400 12px/1.3 "ZCOOL KuaiLe";z-index:5}
.note i{font-style:normal;color:#FF5BA8}

/* stickers — polaroid with handwritten caption so labels never collide */
.board{position:relative;height:178px;margin:0;z-index:4}
.st{position:absolute;background:#fff;padding:5px 5px 0;border-radius:14px;box-shadow:0 0 0 2px #fff,0 10px 18px -8px rgba(0,0,0,.55);touch-action:none;cursor:grab;z-index:4;transition:box-shadow .2s;animation:land .6s cubic-bezier(.3,1.6,.5,1) both;display:flex;flex-direction:column}
.st img{width:100%;height:86px;object-fit:cover;border-radius:10px;pointer-events:none;background:#eee;flex:none}
.st .cap{display:block;padding:4px 3px 6px;font:400 10.5px/1.2 "ZCOOL KuaiLe";color:#1A0A10;text-align:center;pointer-events:none;word-break:break-word}
.st .cap em{display:block;font:700 13px Caveat;color:#FF5BA8;font-style:normal}
.st.up{transform:scale(1.1) rotate(0)!important;box-shadow:0 22px 30px -10px rgba(0,0,0,.6);z-index:9;cursor:grabbing}
@keyframes land{from{transform:translateY(-120px) rotate(30deg) scale(.6);opacity:0}}

/* folder */
.stage{position:relative;height:328px;margin:0 auto;perspective:1100px;z-index:3}
.cards{position:absolute;z-index:1;left:50%;top:0;width:250px;height:300px;margin-left:-125px}
.cd{position:absolute;left:0;top:0;width:136px;height:176px;background:#fff;color:#1A0A10;border-radius:14px;padding:6px;box-shadow:0 10px 24px -10px rgba(0,0,0,.5);transition:transform .7s cubic-bezier(.3,1.4,.4,1)}
.cd img{width:100%;height:128px;object-fit:cover;border-radius:9px;background:#eee}
.cd b{display:block;font:800 11px "PingFang SC","Noto Sans CJK SC";margin-top:5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.cd span{font:600 10px "PingFang SC","Noto Sans CJK SC";color:#8E6B7E}
.cd.in{transform:translate(50px,120px)!important}
.fd{position:absolute;z-index:2;left:50%;top:108px;width:300px;height:214px;margin-left:-150px;transform-origin:bottom;transform-style:preserve-3d}
.back{position:absolute;inset:0;border-radius:22px;background:#C43070;z-index:0}
.back:before{content:"";position:absolute;left:18px;top:-18px;width:110px;height:30px;border-radius:12px 12px 0 0;background:#C43070}
.front{position:absolute;inset:0;border-radius:22px;background:linear-gradient(160deg,#FF8FBF,#FF3EA5);z-index:3;transform-origin:bottom;transform:rotateX(-14deg);box-shadow:inset 0 1px 0 rgba(255,255,255,.55),0 20px 34px -16px rgba(0,0,0,.7);padding:64px 20px 14px;color:#fff;transition:transform .6s cubic-bezier(.3,1.4,.4,1);cursor:pointer}
.front.open{transform:rotateX(-36deg)}
.front h3{font:900 19px/1.25 "PingFang SC","Noto Sans CJK SC";text-shadow:0 2px 0 rgba(120,10,50,.35)}
.front p{font:700 12px "PingFang SC","Noto Sans CJK SC";opacity:.95;margin-top:4px}
.ears{position:absolute;z-index:0;left:0;top:50px;width:58px;transform:scaleX(-1);pointer-events:none}
.bow{position:absolute;right:14px;top:-28px;width:86px;height:52px;z-index:5;pointer-events:none;transform:rotate(8deg)}
.bow i{position:absolute;display:block}
.bow .l,.bow .r{top:6px;width:40px;height:30px;background:#FFF6F8;border-radius:50% 50% 42% 42%;box-shadow:0 3px 0 #C43070}
.bow .l{left:0;transform:rotate(-30deg)}
.bow .r{right:0;transform:rotate(30deg)}
.bow .k{left:50%;top:12px;width:18px;height:20px;margin-left:-9px;background:#FF5BA8;border-radius:6px;z-index:2;box-shadow:0 3px 0 #C43070}
.bow .t{left:50%;top:28px;width:10px;height:22px;margin-left:-5px;background:#FFF6F8;clip-path:polygon(50% 0,100% 100%,0 100%);filter:drop-shadow(0 2px 0 #C43070)}

.dots{display:flex;gap:14px;justify-content:center;margin-top:4px;position:relative;z-index:4}
.dt{width:44px;height:44px;border-radius:50%;padding:0;box-shadow:0 0 0 3px #fff,0 6px 12px -6px rgba(0,0,0,.5);position:relative;overflow:hidden}
.dt i{position:absolute;inset:0}
.dt.on{box-shadow:0 0 0 3px #fff,0 0 0 6px #FF5BA8}
.dl{text-align:center;font:800 12px "PingFang SC","Noto Sans CJK SC";color:#C9A0B0;margin-top:8px}

/* stamp + actions */
.dock{position:relative;margin-top:2px;height:124px}
.stamp-btn{position:absolute;right:2px;top:2px;width:104px;height:104px;border-radius:50%;background:#FF5BA8;color:#fff;font:400 20px/1.15 "ZCOOL KuaiLe";box-shadow:inset 0 0 0 5px #FF5BA8,inset 0 0 0 8px #fff,0 10px 0 #8B1A4A;transform:rotate(-8deg);z-index:8;transition:transform .12s,box-shadow .12s}
.stamp-btn:active{transform:rotate(-8deg) translateY(8px) scale(.95);box-shadow:inset 0 0 0 5px #FF5BA8,inset 0 0 0 8px #fff,0 2px 0 #8B1A4A}
.acts{position:absolute;left:0;top:8px;display:flex;flex-direction:column;gap:8px;z-index:5}
.act{display:inline-flex;align-items:center;gap:6px;height:36px;padding:0 12px;border-radius:999px;background:#1A0A10;color:#FFF6F8;font:800 13px "PingFang SC","Noto Sans CJK SC";box-shadow:0 0 0 2px #FF5BA8,0 5px 0 #8B1A4A;width:max-content}
.act:active{transform:translateY(3px);box-shadow:0 0 0 2px #FF5BA8,0 2px 0 #8B1A4A}
.cnt{position:absolute;left:0;bottom:2px;font:400 14px "ZCOOL KuaiLe";color:#C9A0B0;transform:rotate(-2deg);z-index:6;white-space:nowrap}
.cnt b{color:#FF5BA8}
.bun{position:absolute;z-index:5;pointer-events:none}
.strip{position:absolute;left:6px;top:70px;width:78px;transform:rotate(-16deg);z-index:3;pointer-events:none;opacity:.85}
"""

JS = r"""
var E=D.events[0],vi=0;
function V(){return E.vs[vi]}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function cnt(){return " This edition "+D.count+"  items, "+(D.dup?" has duplicates":" no duplicates")}
function swap(){vi=(vi+1)%E.vs.length;render(true)}
function go(i){vi=i;render(true)}

var COL={"blue":"#7FA7E0"," denim blue":"#4F6E9C","white":"#fff","black":"#2B2228","pink":"#F7A1C4","gray":"#8A8590"};
function sw3(p){var m=(p.match(/[\u4e00-\u9fa5]+/g)||[]);return m.map(function(x){return COL[x]||"#FFB3D1"})}

/* sticker [left, top, w, h, rotate] and label [left, top] for 2- and 3-item looks */
var POS3=[[2,10,108,0,-6],[116,0,108,0,4],[230,10,108,0,-3]];
var POS2=[[16,4,136,0,-5],[186,10,136,0,6]];

function render(anim){
  var y=window.scrollY||0;
  var v=V(),it=v.items,n=it.length,app=document.getElementById("app");
  var lines=it.map(function(x,i){
    return '<div class="ln"><i>'+esc(x.sl)+'</i><b style="animation-delay:'+(500+i*220)+'ms">'+esc(x.n)+'</b></div>';
  }).join("");
  var inset=it[1]?'<div class="inset"><img src="'+it[1].i+'"><b>'+esc(it[1].sl)+' ♡</b></div>':'';
  var cover='<section class="cv'+(anim?" flip":"")+'">'+
    '<header class="mast"><small><span> Yidan’s Pink Wardrobe </span><span>VOL.26  ·  NO.'+E.d.replace("/","")+'</span></small>'+
    '<h1>'+"BUNNY".split("").map(function(c,i){return '<span style="animation-delay:'+(i*70)+'ms">'+c+'</span>'}).join("")+'</h1></header>'+
    '<div class="ph"><img src="'+it[0].i+'" alt=""></div>'+
    '<div class="lines">'+lines+'</div>'+
    '<div class="badge"><span>TONIGHT</span><big>'+esc(E.t)+'</big><span>'+esc(E.d)+' '+esc(E.w)+'</span></div>'+
    inset+
    '<div class="issue">'+esc(v.label)+'  ·  '+(vi+1)+'/'+E.vs.length+'</div>'+
    '<div class="head"><div class="kick">'+esc(E.d)+' '+esc(E.w)+'  ·  '+esc(E.t)+'  ·  '+esc(E.grp)+'</div>'+
    '<h2>'+esc(E.n)+'</h2>'+
    '<div class="pal"> color story  ·  '+esc(v.pal)+'<br> weather '+esc(E.wx)+'</div></div>'+
    '<div class="peek-halo"></div><img class="peek" src="'+ILL.bunny_peek+'" alt="">'+
    '<div class="hint"> below  swipe open hand account <span>↓</span></div>'+
    '</section>';

  var pos=n>=3?POS3:POS2;
  var tapes='<div class="tape t3" style="right:36px;top:4px;width:72px;transform:rotate(14deg);z-index:7"></div>'+
            '<div class="tape t4" style="left:24px;top:86px;width:70px;transform:rotate(-18deg);z-index:6"></div>';
  var stickers="";
  it.forEach(function(x,k){
    var p=pos[k]; if(!p) return;
    var tcls=k===1?"t3":(k===2?"t2":"t1");
    stickers+='<div class="st" style="left:'+p[0]+'px;top:'+p[1]+'px;width:'+p[2]+'px;transform:rotate('+p[4]+'deg);animation-delay:'+(150+k*160)+'ms"><img src="'+x.i+'" alt=""><b class="cap"><em>'+esc(x.sl)+'</em>'+esc(x.n)+'</b></div>';
    stickers+='<div class="tape '+tcls+'" style="left:'+(p[0]+p[2]/2-40)+'px;top:'+(p[1]-7)+'px;width:80px;transform:rotate('+(-p[4]*1.4)+'deg)"></div>';
  });

  var cards=it.map(function(x,i){
    var r=(i-(n-1)/2)*14, dx=(i-(n-1)/2)*62+74;
    return '<div class="cd'+(anim?" in":"")+'" style="transform:translate('+dx+'px,'+(18+Math.abs(i-(n-1)/2)*14)+'px) rotate('+r+'deg);z-index:'+(i+1)+'"><img src="'+x.i+'" alt=""><b>'+esc(x.n)+'</b><span>'+esc(x.sl)+'  ·  '+esc(x.c)+'</span></div>';
  }).join("");
  var dots=E.vs.map(function(w,i){
    var c=sw3(w.pal);
    var bg=c.length>1?"linear-gradient(135deg,"+c[0]+" 0 50%,"+c[1]+" 50%)":(c[0]||"#FFB3D1");
    return '<button class="dt'+(i===vi?" on":"")+'" type="button" onclick="go('+i+')" aria-label="'+esc(w.label)+'"><i style="background:'+bg+'"></i></button>';
  }).join("");

  var book='<section class="book" id="book">'+tapes+
    '<div class="book-top"><div class="book-k"> item breakdown <small>~ pull a sticker, open the folder ♡</small></div>'+
    '<div class="note">'+esc(v.label)+'  ·  '+(vi+1)+'/'+E.vs.length+'<br><i>'+esc(v.pal)+'</i><br>'+esc(E.d)+'  week'+esc(E.w.slice(-1))+' '+esc(E.t)+'<br> weather '+esc(E.wx.replace(" about  ",""))+'</div></div>'+
    '<div class="board">'+stickers+'</div>'+
    '<div class="stage"><img class="ears" src="'+ILL.bunny_peek+'" alt=""><div class="cards">'+cards+'</div>'+
    '<div class="fd"><div class="back"></div>'+
    '<div class="front" id="fr"><div class="bow" aria-hidden="true"><i class="l"></i><i class="r"></i><i class="k"></i><i class="t"></i></div>'+
    '<h3>'+esc(v.label)+'<br>'+esc(v.title)+'</h3>'+
    '<p> color story  ·  '+esc(v.pal)+'</p><p>'+n+'  items  ·  light  tap file clip open  ·   tap color cut swap </p></div></div></div>'+
    '<div class="dots">'+dots+'</div><div class="dl"> Main pick  ·  alternate 1  ·  alternate 2</div>'+
    '<img class="strip" src="'+ILL.sticker_strip+'" alt="">'+
    '<div class="dock">'+
    '<div class="acts"><button class="act" type="button" aria-label=" photos">📷 Take a photo </button>'+
    '<button class="act" type="button" aria-label=" Adopt">♡ Adopt  this  looks </button></div>'+
    '<div class="cnt">'+cnt().replace(/(\d+)/,"<b>$1</b>")+' ✓</div>'+
    '<img class="bun" src="'+ILL.bunny_dance+'" alt="" style="left:112px;top:10px;width:68px">'+
    '<button class="stamp-btn" type="button" onclick="swap()"> Try another look <br>↻</button>'+
    '</div></section>';

  app.innerHTML=cover+book;
  if(anim){
    window.scrollTo(0,y);
    setTimeout(function(){document.querySelectorAll(".cd.in").forEach(function(c){c.classList.remove("in")})},60);
  }
  var f=document.getElementById("fr");
  if(f) f.onclick=function(){f.classList.toggle("open")};
  document.querySelectorAll(".st").forEach(function(s){
    var sx,sy,ox,oy,id=null;
    s.onpointerdown=function(e){id=e.pointerId;s.setPointerCapture(id);sx=e.clientX;sy=e.clientY;ox=s.offsetLeft;oy=s.offsetTop;s.classList.add("up")};
    s.onpointermove=function(e){if(e.pointerId!==id)return;s.style.left=(ox+e.clientX-sx)+"px";s.style.top=(oy+e.clientY-sy)+"px"};
    s.onpointerup=function(){id=null;s.classList.remove("up")};
  });
}
render(false);
"""

html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title> Pink Wardrobe  ·  black  pink  group together </title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Caveat:wght@700&family=Inter+Tight:wght@500;800;900&family=ZCOOL+KuaiLe&family=Noto+Serif+SC:wght@900&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head><body><div id="app"></div>
<script>
/* MOCKUP ONLY: local combo of opt1 magazine + opt3 scrapbook + opt4 folder, black+pink palette.
   Do not publish. In production this would be emitted by build_page.py; version.json and locked recs stay as-is. */
var D={json.dumps(D, ensure_ascii=False)},ILL={json.dumps(ILL, ensure_ascii=False)};
{JS}
</script></body></html>
"""
OUT.write_text(html)
print("wrote", OUT, "bytes", OUT.stat().st_size)
