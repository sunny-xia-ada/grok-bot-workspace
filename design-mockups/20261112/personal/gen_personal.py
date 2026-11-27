import json,os
B='/workspace/design-mockups/20261112/'
d=json.load(open(B+'data.json'));ill=json.load(open(B+'ill.json'))
e=[x for x in d['events'] if x['n']==' Sample event'][0]
DATA=json.dumps({'n':e['n'],'d':e['d'],'w':e['w'],'t':e['t'],'wx':e.get('wx',''),'vs':[{'rec':v['rec'],'label':v['label'],'title':v['title'],'items':[{'sl':i['sl'],'n':i['n'],'i':i.get('i','')} for i in v['items']]} for v in e['vs']]},ensure_ascii=False)
BUN=ill['bunny_peek'];BUND=ill['bunny_dance']
FONTS='<link href="https://fonts.googleapis.com/css2?family=ZCOOL+KuaiLe&family=Caveat:wght@700&family=Noto+Sans+SC:wght@500;700;900&display=swap" rel="stylesheet">'
HEAD='<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title> Yidan’s Wardrobe </title>'+FONTS
BASE='''*{box-sizing:border-box;margin:0;padding:0}html,body{background:#FFF8F0;color:#1A1418;font-family:"Noto Sans SC",-apple-system,"PingFang SC",sans-serif;-webkit-tap-highlight-color:transparent}
button{font:inherit;color:inherit;border:0;background:none;cursor:pointer}.hand{font-family:"ZCOOL KuaiLe","Caveat",cursive}
.top{display:flex;align-items:center;gap:8px;padding:14px 18px 6px}.top img{width:30px}.top b{font:400 19px "ZCOOL KuaiLe";}.top small{margin-left:auto;font:700 12px "Noto Sans SC";color:#6B4A58}
.toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);background:#1A1418;color:#fff;font:700 13px "Noto Sans SC";padding:8px 14px;border-radius:999px;opacity:0;transition:.3s;pointer-events:none}.toast.show{opacity:1}'''
JSB='var D='+DATA+';var vi=0;function V(){return D.vs[vi]}function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",\'"\':"&quot;"}[c]})}function toast(t){var x=document.getElementById("toast");x.textContent=t;x.classList.add("show");clearTimeout(x._t);x._t=setTimeout(function(){x.classList.remove("show")},1400)}'
def page(name,css,body,js):
    os.makedirs(B+'personal/'+name,exist_ok=True)
    open(B+'personal/%s/index.html'%name,'w').write(HEAD+'<style>'+BASE+css+'</style></head><body>'+body+'<div class="toast" id="toast"></div><script>'+JSB+js+'</script></body></html>')

DOODLE='<svg class="doodle" viewBox="0 0 60 60" width="54" height="54"><g fill="none" stroke="#1A1418" stroke-width="2.2" stroke-linecap="round"><path d="M22 22c-4-10-3-18 1-18s5 9 3 18"/><path d="M36 22c1-9 4-17 8-16s2 10-3 17"/><circle cx="30" cy="34" r="14" fill="#fff"/><circle cx="25" cy="32" r="1.4" fill="#1A1418"/><circle cx="35" cy="32" r="1.4" fill="#1A1418"/><path d="M28 37q2 2 4 0"/></g><circle cx="21" cy="37" r="2.6" fill="#FF8CC2"/><circle cx="39" cy="37" r="2.6" fill="#FF8CC2"/></svg>'
HEART='<svg viewBox="0 0 24 24" width="22" height="22"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z" fill="#FF5BA8" stroke="#1A1418" stroke-width="1.6"/></svg>'

# ---------- 1 polaroid diary ----------
page('polaroid','''
body{background:#FFF8F0 repeating-linear-gradient(transparent 0 31px,#F6D9E4 31px 32px);background-position:0 6px}
.page{position:relative;min-height:100vh;padding-bottom:20px}.page:before{content:"";position:absolute;left:30px;top:0;bottom:0;width:1.5px;background:#F7A1C4}
.date{padding:6px 18px 0 44px;font:400 15px "ZCOOL KuaiLe";color:#6B4A58}
.ev{padding:2px 18px 0 44px;font:400 31px/1.2 "ZCOOL KuaiLe"}.ev span{background:linear-gradient(transparent 58%,#FFC2DC 58% 92%,transparent 92%);padding:0 4px}
.ev small{display:block;font:400 16px "ZCOOL KuaiLe";color:#B0125F;margin-top:2px}
.board{position:relative;height:440px;margin:14px 10px 0}
.pol{position:absolute;background:#fff;padding:9px 9px 34px;box-shadow:0 8px 18px -8px rgba(26,20,24,.35),0 0 0 1px rgba(26,20,24,.08);transition:transform .5s cubic-bezier(.3,1.4,.5,1),opacity .4s}
.pol img{display:block;width:100%;height:100%;object-fit:cover;background:#F4EEF0}.pol .ph{width:100%}
.pol i{position:absolute;left:0;right:0;bottom:7px;text-align:center;font:400 16px "ZCOOL KuaiLe";font-style:normal}
.pol:after{content:"";position:absolute;top:-10px;left:50%;width:70px;height:20px;margin-left:-35px;background:rgba(255,179,214,.75);transform:rotate(-4deg)}
.p0{left:14px;top:6px;width:212px;transform:rotate(-4deg)}.p0 .ph{height:236px}
.p1{right:8px;top:40px;width:142px;transform:rotate(5deg)}.p1 .ph{height:150px}.p1:after{background:rgba(26,20,24,.18)}
.p2{right:24px;top:246px;width:142px;transform:rotate(-3deg)}.p2 .ph{height:140px}
.p0.in{transform:rotate(-14deg) translate(-40px,30px);opacity:0}.p1.in{transform:rotate(16deg) translate(40px,-20px);opacity:0}.p2.in{transform:rotate(10deg) translate(30px,40px);opacity:0}
.cap{position:absolute;left:30px;top:322px;width:180px;font:400 18px/1.35 "ZCOOL KuaiLe";color:#1A1418;transform:rotate(-2deg)}.cap b{color:#B0125F;font-weight:400}
.doodle{position:absolute;left:130px;top:384px;transform:rotate(-8deg)}
.peek{position:absolute;right:16px;top:-6px;width:56px}
.num{font:700 22px "Caveat";color:#6B4A58;position:absolute;left:34px;top:388px}
.acts{display:flex;align-items:center;justify-content:center;gap:18px;padding:26px 14px 0}
.stk{position:relative;display:flex;align-items:center;justify-content:center;flex-direction:column;font:400 17px/1.1 "ZCOOL KuaiLe";transition:transform .15s}.stk:active{transform:scale(.93) rotate(-3deg)}
.s-swap{width:116px;height:116px;border-radius:50%;background:#FF5BA8;color:#fff;box-shadow:0 0 0 5px #fff,0 0 0 6.5px #1A1418,0 10px 16px -6px rgba(26,20,24,.35);transform:rotate(-6deg);font-size:22px;text-shadow:0 1px 0 #B0125F}
.s-swap small{font:700 26px "Caveat"}
.s-ok{width:92px;height:62px}.s-ok svg{position:absolute;inset:-6px -10px;width:calc(100% + 20px);height:calc(100% + 12px)}
.s-ok.done{color:#B0125F}
.s-cam{width:74px;height:74px;border-radius:18px;background:#fff;box-shadow:0 0 0 4px #fff,0 0 0 5.5px #1A1418,0 8px 14px -6px rgba(26,20,24,.3);transform:rotate(7deg);font-size:24px}.s-cam span{font-size:13px}
''','''<div class="page"><div class="top"><img src="'''+BUN+'''" alt=""><b> Yidan’s Daily Note </b><small> My wardrobe ›</small></div>
<div class="date">11/12 Thu  ·  sunny, then cloudy 54°F ✎</div><div class="ev"><span> Sample event </span><small> Leave at 7:00 PM tonight ♡</small></div>
<div class="board" id="board"></div>
<div class="acts"><button class="stk s-cam" id="cam">📷<span> Take a photo </span></button><button class="stk s-swap" id="swap"> Try another look <small>↻</small></button><button class="stk s-ok" id="ok"><svg viewBox="0 0 100 60" preserveAspectRatio="none"><path d="M12 30c2-18 70-26 80-8s-20 32-55 30S3 40 14 22" fill="none" stroke="#1A1418" stroke-width="2.4" stroke-linecap="round"/></svg> Choose this ✓</button></div></div>''',
'''function draw(a){var v=V(),b=document.getElementById("board");var h="";v.items.slice(0,3).forEach(function(x,k){h+='<div class="pol p'+k+(a?' in':'')+'"><div class="ph"><img src="'+esc(x.i)+'" alt="'+esc(x.n)+'"></div><i>'+esc(x.sl)+(k===0?' ♡':k===1?' ☆':' ~')+'</i></div>';});
h+='<div class="cap"> Wear this tonight <br> go <b> Sample event </b> ♡</div>'+'''+json.dumps(DOODLE)+'''+'<div class="num">'+(vi+1)+'/'+D.vs.length+'</div>';b.innerHTML=h;if(a)requestAnimationFrame(function(){requestAnimationFrame(function(){b.querySelectorAll(".pol").forEach(function(p){p.classList.remove("in")})})});}
draw();document.getElementById("swap").onclick=function(){vi=(vi+1)%D.vs.length;draw(1);};document.getElementById("ok").onclick=function(){this.classList.add("done");toast(" note below !: Tonight Wear this ♡");};document.getElementById("cam").onclick=function(){toast(" shoot  good  send give bunny  bunny see 📷");};''')

# ---------- 2 closet ----------
HANGER='<svg class="hg" viewBox="0 0 80 40" width="80" height="40"><path d="M40 14c0-7 9-7 9-1 0 4-9 5-9 10L4 36h72L40 23" fill="none" stroke="#1A1418" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
page('closet','''
.closet{position:relative;margin:10px 16px 0;height:600px;border:2px solid #1A1418;border-radius:26px 26px 14px 14px;background:#FFFDF9;overflow:hidden}
.closet:before{content:"";position:absolute;inset:0;background:radial-gradient(#F7D2E1 1.2px,transparent 1.3px) 0 0/16px 16px;opacity:.6}
.crown{position:relative;height:46px;border-bottom:2px solid #1A1418;background:#FFD3E6;display:flex;align-items:center;justify-content:center;gap:8px;font:400 18px "ZCOOL KuaiLe"}
.crown:before,.crown:after{content:"";width:9px;height:9px;border-radius:50%;background:#1A1418}
.rail{position:absolute;left:14px;right:14px;top:84px;height:7px;border-radius:4px;background:#1A1418}
.rack{position:absolute;left:0;right:0;top:80px;display:flex;justify-content:space-evenly;padding:0 22px;transition:transform .55s cubic-bezier(.3,1.2,.5,1),opacity .4s}
.rack.out{transform:translateX(-110%);opacity:0}.rack.in{transform:translateX(110%);opacity:0;transition:none}
.hang{position:relative;width:96px;display:flex;flex-direction:column;align-items:center;transform-origin:50% 0;animation:sway 3.4s ease-in-out infinite}
.hang:nth-child(2){animation-delay:-1.1s}.hang:nth-child(3){animation-delay:-2.2s}
@keyframes sway{0%,100%{transform:rotate(-1.6deg)}50%{transform:rotate(1.6deg)}}
.hang .hg{margin-top:-6px}.hang .ph{width:98px;height:200px;margin-top:-6px;border-radius:12px 12px 18px 18px;overflow:hidden;background:#fff;box-shadow:0 0 0 1.5px #1A1418,0 10px 16px -10px rgba(26,20,24,.4)}
.hang .ph img{width:100%;height:100%;object-fit:cover}
.hang em{margin-top:8px;font:400 15px "ZCOOL KuaiLe";font-style:normal;background:#fff;border:1.5px solid #1A1418;border-radius:999px;padding:3px 11px}
.tag{position:absolute;right:26px;top:372px;transform-origin:50% -40px;animation:sway 4s ease-in-out infinite}
.tag:before{content:"";position:absolute;left:50%;top:-44px;height:44px;border-left:1.5px dashed #1A1418}
.tag div{position:relative;background:#FF5BA8;color:#fff;border:2px solid #1A1418;border-radius:10px 10px 14px 14px;padding:12px 14px 10px;text-align:center;box-shadow:0 8px 14px -8px rgba(26,20,24,.4);min-width:118px}
.tag div:before{content:"";position:absolute;left:50%;top:5px;width:8px;height:8px;margin-left:-4px;border-radius:50%;background:#FFF8F0;border:1.5px solid #1A1418}
.tag b{display:block;font:400 21px "ZCOOL KuaiLe";margin-top:4px;text-shadow:0 1px 0 #B0125F}.tag small{font:700 12px "Noto Sans SC"}
.shelf{position:absolute;left:0;right:0;bottom:0;height:92px;border-top:2px solid #1A1418;background:#FFE7F0}
.shelf .bun{position:absolute;left:18px;bottom:8px;width:84px}
.shelf .say{position:absolute;left:104px;bottom:44px;background:#fff;border:1.5px solid #1A1418;border-radius:14px 14px 14px 4px;padding:6px 10px;font:400 15px "ZCOOL KuaiLe"}
.shelf .num{position:absolute;right:20px;bottom:16px;font:700 13px "Noto Sans SC";color:#6B4A58}
.knobs{position:absolute;top:250px;left:50%;width:2px;height:0}
.acts{display:flex;gap:10px;padding:18px 16px 0}
.btn{height:56px;border-radius:18px;font:400 18px "ZCOOL KuaiLe";display:flex;align-items:center;justify-content:center;gap:6px;border:2px solid #1A1418;background:#fff;transition:transform .12s}.btn:active{transform:translateY(2px)}
.b-cam{width:62px;font-size:22px}.b-ok{flex:1}.b-ok.done{background:#FFD3E6}.b-swap{flex:1.4;background:#FF5BA8;color:#fff;box-shadow:0 4px 0 #1A1418;text-shadow:0 1px 0 #B0125F}
''','''<div class="top"><img src="'''+BUN+'''" alt=""><b> Yidan’s Closet </b><small> All clothes ›</small></div>
<div class="closet"><div class="crown"> What to wear today </div><div class="rail"></div><div class="rack" id="rack"></div>
<div class="tag"><div><small>11/12 Thu  ·  19:00</small><b> Sample event </b><small>54°F not too cold </small></div></div>
<div class="shelf"><img class="bun" src="'''+BUND+'''" alt=""><div class="say"> This row is picked out for you ♡</div><div class="num" id="num"></div></div></div>
<div class="acts"><button class="btn b-cam" id="cam">📷</button><button class="btn b-ok" id="ok">♡ Wear this </button><button class="btn b-swap" id="swap"> Try another look ↻</button></div>''',
'''var HG='''+json.dumps(HANGER)+''';function draw(){var v=V(),r=document.getElementById("rack");r.innerHTML=v.items.slice(0,3).map(function(x){return'<div class="hang">'+HG+'<div class="ph"><img src="'+esc(x.i)+'" alt="'+esc(x.n)+'"></div><em>'+esc(x.sl)+'</em></div>'}).join("");document.getElementById("num").textContent=v.label+"  ·  "+(vi+1)+"/"+D.vs.length;}
draw();document.getElementById("swap").onclick=function(){var r=document.getElementById("rack");r.classList.add("out");setTimeout(function(){vi=(vi+1)%D.vs.length;draw();r.classList.remove("out");r.classList.add("in");r.offsetWidth;r.classList.remove("in");},420);};
document.getElementById("ok").onclick=function(){this.classList.add("done");this.textContent="🎀 Wear this !";};document.getElementById("cam").onclick=function(){toast(" Take a photo mirror photo 📷");};''')

# ---------- 3 chat ----------
page('chat','''
body{background:#FFF8F0 radial-gradient(#F9D3E3 1.3px,transparent 1.4px) 0 0/22px 22px;display:flex;flex-direction:column;height:100vh}
.hd{display:flex;align-items:center;gap:10px;padding:14px 18px 10px}
.av{width:46px;height:46px;border-radius:50%;background:#FFD3E6;border:2px solid #1A1418;overflow:hidden;display:flex;align-items:flex-end;justify-content:center}.av img{width:40px}
.hd b{font:400 20px "ZCOOL KuaiLe";display:block}.hd small{font:700 12px "Noto Sans SC";color:#6B4A58}.hd .me{margin-left:auto;font:700 12px "Noto Sans SC";color:#6B4A58}
.log{padding:4px 14px 0;display:flex;flex-direction:column;gap:10px;flex:1;min-height:0;overflow:hidden;justify-content:flex-end}
.day{align-self:center;font:700 11.5px "Noto Sans SC";color:#6B4A58;background:#fff;border:1.5px solid #1A1418;border-radius:999px;padding:3px 10px}
.row{display:flex;gap:8px;align-items:flex-end;animation:pop .45s cubic-bezier(.3,1.5,.5,1) both}.row.me{justify-content:flex-end}
@keyframes pop{from{transform:translateY(12px) scale(.96);opacity:0}}
.row .mini{width:30px;height:30px;border-radius:50%;background:#FFD3E6;border:1.5px solid #1A1418;overflow:hidden;flex:none}.row .mini img{width:28px;margin:3px 0 0 0}
.bub{max-width:258px;background:#fff;border:2px solid #1A1418;border-radius:20px 20px 20px 6px;padding:10px 14px;font:400 17px/1.4 "ZCOOL KuaiLe";box-shadow:3px 3px 0 #FFC2DC}
.me .bub{background:#FF5BA8;color:#fff;border-radius:20px 20px 6px 20px;box-shadow:3px 3px 0 #1A1418;text-shadow:0 1px 0 #B0125F}
.pics{display:grid;grid-template-columns:1.3fr 1fr;grid-template-rows:162px 162px;gap:6px;width:296px;padding:6px;background:#fff;border:2px solid #1A1418;border-radius:22px 22px 22px 6px;box-shadow:3px 3px 0 #FFC2DC}
.pics div{position:relative;border-radius:16px;overflow:hidden;background:#F4EEF0}.pics div:first-child{grid-row:span 2}.pics div:nth-child(2):last-child{grid-row:span 2}
.pics img{width:100%;height:100%;object-fit:cover}
.pics em{position:absolute;left:6px;bottom:6px;font:400 13px "ZCOOL KuaiLe";font-style:normal;background:#fff;border:1.5px solid #1A1418;border-radius:999px;padding:1px 8px}
.stk{width:74px;transform:rotate(8deg)}
.chips{display:flex;gap:8px;justify-content:center;padding:16px 12px 30px;flex-wrap:wrap}
.chip{height:48px;padding:0 16px;border-radius:999px;border:2px solid #1A1418;background:#fff;font:400 17px "ZCOOL KuaiLe";box-shadow:0 3px 0 #1A1418;transition:transform .1s}.chip:active{transform:translateY(3px);box-shadow:none}
.chip.pri{background:#FF5BA8;color:#fff;text-shadow:0 1px 0 #B0125F}
.hint{text-align:center;font:700 11.5px "Noto Sans SC";color:#6B4A58;padding-top:8px}
''','''<div class="hd"><div class="av"><img src="'''+BUN+'''" alt=""></div><div><b> Bunny bestie </b><small> Helping you pick an outfit ♡</small></div><span class="me"> My wardrobe ›</span></div>
<div class="log" id="log"><div class="day">11/12 Thu  ·  Sample event 19:00</div></div>
<div class="chips"><button class="chip pri" id="swap"> Try another look ↻</button><button class="chip" id="ok"> Choose this ♡</button><button class="chip" id="cam">📷  shoot give you see </button></div>''',
'''var BUN='''+json.dumps(BUN)+''',BD='''+json.dumps(BUND)+''',log=document.getElementById("log");
function add(h,me){var r=document.createElement("div");r.className="row"+(me?" me":"");r.innerHTML=(me?"":'<span class="mini"><img src="'+BUN+'" alt=""></span>')+h;log.appendChild(r);while(log.children.length>6)log.removeChild(log.children[1]);}
function pics(){var v=V();return'<div class="pics">'+v.items.slice(0,3).map(function(x){return'<div><img src="'+esc(x.i)+'" alt="'+esc(x.n)+'"><em>'+esc(x.sl)+'</em></div>'}).join("")+'</div>';}
add('<div class="bub"> Tonight Sample event! how about this look~</div>');add(pics());add('<div class="bub">19:00  out  door, 54°F not too cold, a cardigan should be just enough ♡</div>');
var LINES=[" then see  see  this  looks! "," that  this  looks  ?  more cool one  tap ✨"," this  looks sweet , photos  super  good see~"];
document.getElementById("swap").onclick=function(){add('<div class="bub"> Try another look~</div>',1);vi=(vi+1)%D.vs.length;setTimeout(function(){add('<div class="bub">'+LINES[vi%3]+'</div>');add(pics());},350);};
document.getElementById("ok").onclick=function(){add('<div class="bub"> Choose this! </div>',1);setTimeout(function(){add('<div class="bub"> good  🎀  note below  come !,  play  get  open heart! </div><img class="stk" src="'+BD+'" alt="">');},350);};
document.getElementById("cam").onclick=function(){add('<div class="bub">📷  wait below  shoot give you see </div>',1);setTimeout(function(){add('<div class="bub"> wait your mirror photo ♡</div>');},350);};''')
print('ok')
