/* ===================== 衣柜挂衣架: rail-slide 换一套 · 分类吊牌 · 按部位裁切 · 📸换掉了 ===================== */
var CNT=/*CNT*/,CDUP=/*CDUP*/,ISPREV=/*ISPREV*/;
var CLOSET=/*CLOSET*/;
var EVS=[];TYPES.forEach(function(g){g.opts.forEach(function(o){EVS.push({g:g,o:o});});});
function stime(o){var s=o.sess&&o.sess[0];return s?String(s.t).split(/[–-]/)[0].trim():"";}
EVS.sort(function(a,b){var x=a.o.ed+" "+(stime(a.o)||"99"),y=b.o.ed+" "+(stime(b.o)||"99");return x<y?-1:x>y?1:0;});
var SEL=null,VI={},openFolder=false,showScn=false,showMore=false;
EVS.forEach(function(e){VI[e.o.ev]=Math.max(0,Math.min(+FB.cur[e.o.ev]||0,(e.o.alts||[]).length));});
function esc(s){return String(s==null?"":s).replace(/[&<>"']/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c];});}
function evList(){return EVS.filter(function(e){if(evf==="all")return true;if(evf==="liked")return likes.indexOf(e.o.id)>=0;return e.g.k===evf;});}
function vLabel(o,vi){var na=(o.alts||[]).length;return vi===0?"主推荐":vi<=na?"备选 "+vi:"新搭配 "+(vi-na);}
function friendly(n){n=String(n||"");
n=n.replace(/\s+[A-Z]{1,3}\d{3,4}\b/g,"");
n=n.replace(/\s*F\d{2}[A-Z]{2}\d{2,4}\b/g,"");
n=n.replace(/\s+[A-Z]{3,}\d{3,}[A-Za-z0-9]*\b/g,"");
n=n.replace(/\s*\(\d+\s*Colors?\)/ig,"");
n=n.replace(/\s*\[[^\]]*\]/g,"");
n=n.replace(/\s*\/\s*[A-Za-z][A-Za-z0-9+ \-]*$/g,"");
n=n.replace(/[_-](BLACK|WHITE|IVORY|IVORY|GRAY|GREY|PINK|BLUE|RED|BROWN|NAVY|BEIGE|CREAM|SKYBLUE)$/i,"");
n=n.replace(/\s{2,}/g," ").replace(/^[\s_\-\/]+|[\s_\-\/]+$/g,"");
return n||"这件";}
function imgOr(it){return it&&it.i?'<img src="'+esc(it.i)+'" alt="'+esc(friendly(it.n))+'" loading="lazy" draggable="false" onerror="this.outerHTML=\'<div class=&quot;zph0&quot;>♡</div>\'">':'<div class="zph0">'+(it&&it.miss?"缺":"♡")+'</div>';}
function cntHTML(){return"本期 <b>"+CNT+"</b> 件，"+(CDUP?"有重复":"无重复")+" ✓";}
function hasImg(it){return it&&!it.miss&&it.i;}
function wxChip(o){if(!o.wx)return"";return String(o.wx).replace("约 ","").replace("降雨 ","☂ ");}
function itemsOf(v){return v.items.concat((v.miss||[]).map(function(m){return{miss:1,n:m,sl:"缺",c:""};}));}
function cropClass(sl){if(sl==="小礼服")return"";if(sl==="上衣")return"crop-top";if(sl==="外套")return"crop-outer";if(sl==="下装")return"crop-bottom";if(sl==="鞋")return"crop-shoes";if(sl==="包")return"crop-bag";return"";}
function kindOf(sl){if(sl==="上衣"||sl==="外套"||sl==="下装"||sl==="小礼服")return"hang";return"shelf";}
var SLK={"上衣":"t","下装":"b","外套":"o","鞋":"s","包":"g","小礼服":"d"};
var SLK_ALSO={"上衣":["t","u"],"下装":["b"],"外套":["o"],"鞋":["s"],"包":["g"],"小礼服":["d","e"]};
var HG='<svg class="hg" viewBox="0 0 80 40" width="80" height="40" aria-hidden="true"><path d="M40 14c0-7 9-7 9-1 0 4-9 5-9 10L4 36h72L40 23" fill="none" stroke="#1A1418" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>';
var CLIP='<svg class="clip" viewBox="0 0 32 24" width="28" height="22" aria-hidden="true"><path d="M8 4h6l2 8H10L8 4zm16 0h-6l-2 8h6l2-8z" fill="none" stroke="#1A1418" stroke-width="2" stroke-linejoin="round"/><path d="M16 12v10" stroke="#1A1418" stroke-width="2" stroke-linecap="round"/></svg>';
var HSVG='<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z" fill="#FF5BA8" stroke="#1A1418" stroke-width="1.6"/></svg>';

function hangHTML(it,bottom){return'<button type="button" class="hang'+(bottom?" bottom":"")+'" data-id="'+esc(it.id||"")+'" aria-label="'+esc((it.sl||"")+"："+friendly(it.n))+'">'+(bottom?CLIP:HG)+'<div class="ph '+cropClass(it.sl)+'">'+imgOr(it)+'<em class="ctag">'+esc(it.sl||"")+'</em></div><span class="hn">'+esc(friendly(it.n))+'</span></button>';}
function shelfHTML(it){return'<button type="button" class="sitem" data-id="'+esc(it.id||"")+'" aria-label="'+esc((it.sl||"")+"："+friendly(it.n))+'"><div class="sph '+cropClass(it.sl)+'">'+imgOr(it)+'</div><em class="ctag">'+esc(it.sl||"")+'</em></button>';}

function drawStrip(root){var w=el("div","sstripw"),s=el("div","sstrip");
var f=el("button","sflt"+(evf!=="all"?" on":""));f.type="button";f.setAttribute("aria-label","筛选场景");f.innerHTML='<svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true"><path d="M4 6h16M7 12h10M10 18h4" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" fill="none"/></svg>';f.onclick=function(){showScn=!showScn;renderEvents();};s.appendChild(f);
evList().forEach(function(e){var o=e.o,s0=o.sess[0]||{};var b=el("button","sch"+(SEL===e?" on":""));b.type="button";b.setAttribute("data-ev",o.ev);
b.innerHTML="<i>"+esc((s0.d||o.ed.slice(5).replace("-","/"))+" "+(s0.w||""))+"</i><span>"+esc(s0.n||o.evn)+"</span>";
b.onclick=function(){if(SEL===e)return;var L=evList();var dir=L.indexOf(e)>L.indexOf(SEL)?1:-1;SEL=e;renderEvents(dir>0?"nx":"pv");};s.appendChild(b);});
w.appendChild(s);var sc=el("div","sscn"+(showScn?" show":""));
sc.appendChild(pill(evf==="all","全部",EVS.length,function(){evf="all";showScn=false;renderEvents();}));
TYPES.forEach(function(g){sc.appendChild(pill(evf===g.k,g.label,g.opts.length,function(){evf=g.k;showScn=false;SEL=null;renderEvents();}));});
var lp=pill(evf==="liked","♡ 喜欢",likes.length,function(){evf="liked";showScn=false;SEL=null;renderEvents();});lp.lastChild.id="lkcnt";sc.appendChild(lp);
w.appendChild(sc);root.appendChild(w);
setTimeout(function(){var on=s.querySelector(".sch.on");if(on&&s.scrollWidth>s.clientWidth){s.scrollLeft=Math.max(0,on.offsetLeft-s.clientWidth/2+on.offsetWidth/2);}},0);}

function evWhen(o){var s0=o.sess[0]||{};return (s0.d||o.ed.slice(5).replace("-","/"))+" "+(s0.w||"")+(s0.t?" · "+s0.t:"");}
function evTitle(o){var s0=o.sess[0]||{};return s0.n||o.evn;}
function tagHTML(o){var wx=wxChip(o);
return'<div class="etag"><div class="eb"><small>'+esc(evWhen(o))+'</small><b>'+esc(evTitle(o))+'</b><small>'+esc(wx||"")+'</small></div></div>';}

function closetHTML(e,V,vi){var o=e.o,v=V[vi],it=itemsOf(v),liked=likes.indexOf(o.id)>=0,on=FB.adopted[o.ev]===v.rec,ct=camTagText(o.ev);
var tops=[],bottoms=[],outers=[],shelf=[];
it.forEach(function(x){if(x.sl==="上衣"||x.sl==="小礼服")tops.push(x);else if(x.sl==="下装")bottoms.push(x);else if(x.sl==="外套")outers.push(x);else shelf.push(x);});
var hasSide=outers.length>0,hasAcc=shelf.length>0;
var rack='<div class="col pair">';
(tops.length?tops:[{sl:"上衣",n:"上衣",miss:1}]).forEach(function(x){rack+=hangHTML(x,false);});
bottoms.forEach(function(x){rack+=hangHTML(x,true);});
rack+='</div>';
if(hasSide){rack+='<div class="col side">';outers.forEach(function(x){rack+=hangHTML(x,false);});rack+='</div>';}
if(!hasSide) rack+='<div class="col tagcol">'+tagHTML(o)+'</div>';
var sh=shelf.map(shelfHTML).join("");
var say=hasSide?('<div class="say evsay"><small>'+esc(evWhen(o))+'</small><b>'+esc(evTitle(o))+'</b>'+(wxChip(o)?'<small>'+esc(wxChip(o))+'</small>':'')+'</div>'):(sh?'<div class="say">这一排给你挑好啦 ♡</div>':'<div class="say">这一排给你挑好啦 ♡</div>');
return'<div class="closet'+(hasSide?" has-side":"")+(hasAcc?" has-acc":"")+'" id="closet">'+
'<div class="crown">今天穿什么呢<button type="button" class="slike'+(liked?" on":"")+'" aria-label="喜欢" aria-pressed="'+(liked?"true":"false")+'">'+HSVG+'</button></div><div class="rail"></div>'+
'<div class="stage"><div class="rack" id="rack">'+rack+'</div></div>'+
'<div class="shelf"><img class="bun" src="'+ILL.bunny_dance+'" alt="">'+sh+say+'<div class="num">'+esc(vLabel(o,vi))+" · "+(vi+1)+"/"+V.length+'</div></div></div>'+
'<div class="sline"><span>'+cntHTML()+'</span>'+(vi>0?'<button type="button" class="sback0">↺ 主推荐</button>':'')+'<button type="button" class="smore" aria-expanded="'+(showMore?"true":"false")+'">更多 '+(showMore?"▴":"▾")+'</button></div>'+
'<div class="sbtns"><button type="button" class="sbtn scam" aria-label="拍下这套穿搭">📸'+(ct?'<i class="scamtag">'+esc(ct)+'</i>':'')+'</button>'+
'<button type="button" class="sbtn sadopt'+(on?" done":"")+'" aria-pressed="'+(on?"true":"false")+'">'+(on?"🎀 就穿这套啦":"就穿这套 💕")+'</button>'+
'<button type="button" class="sbtn sswap">换一套 <span>↻</span></button></div>'+
'<div class="fbn" aria-live="polite"></div>';}

function moreHTML(e,V,vi){var o=e.o,v=V[vi];
return'<div class="smorebox'+(showMore?" show":"")+'"><div class="smt">'+esc(v.title?friendly(v.title):"")+'</div>'+
'<div><b>配色</b>'+esc(v.pal)+'</div>'+
(o.sess.length?o.sess.map(function(x){return'<div><b>时间</b>'+esc(x.d+" "+x.w+" "+x.t)+(x.p?" · "+esc(x.p):"")+'</div>';}).join(""):'<div><b>时间</b>'+esc(GE[o.id.split("_")[0]]||"暂无课程，先备着")+'</div>')+
(o.wx?'<div><b>天气</b>'+esc(o.wx)+'</div>':'')+'<div><b>适合</b>'+esc(o.fit)+'</div><div><b>为什么这样搭</b>'+esc(v.reason)+'</div>'+(v.note?'<div><b>提醒</b>'+esc(v.note)+'</div>':'')+(e.g.note?'<div><b>这一类</b>'+esc(e.g.note)+'</div>':'')+'</div>';}

function drawIssue(anim){var box=document.getElementById("zissue");if(!box)return;box.innerHTML="";if(!SEL){var em=el("div","zempty");em.appendChild(im(ILL.bunny_sleep,"","睡着的小兔"));em.appendChild(document.createTextNode(evf==="liked"?"还没有喜欢的：点爱心收进喜欢":"这一类暂时没有活动"));box.appendChild(em);return;}
var o=SEL.o,V=variants(o),vi=Math.min(VI[o.ev]||0,V.length-1),v=V[vi];VI[o.ev]=vi;markShown(o,v);fbSave();
var cv=el("section","scard");cv.innerHTML=closetHTML(SEL,V,vi);box.appendChild(cv);
var rack=cv.querySelector("#rack");if(anim==="flip"||anim==="nx"||anim==="pv"){rack.classList.add(anim==="pv"?"in":"out");requestAnimationFrame(function(){rack.offsetWidth;rack.classList.remove("out","in");});}
var mb=el("div");mb.innerHTML=moreHTML(SEL,V,vi);box.appendChild(mb.firstChild);
wireIssue(box,SEL);}

function wireIssue(box,e){var o=e.o;var V=variants(o),vi=Math.min(VI[o.ev]||0,V.length-1),v=V[vi],it=itemsOf(v);
var cv=box.querySelector(".scard"),fn=cv.querySelector(".fbn"),cl=cv.querySelector("#closet");
cv.querySelector(".sswap").onclick=function(){var nx=V[vi+1];if(!nx){nx=newShuffle(o);if(!nx){fbNote(fn,"暂时搭不出新的了");return;}}
fbLog(o,v.rec,"swap",nx.rec,v.items,nx.gen?nx.items:null);VI[o.ev]=vi+1;FB.cur[o.ev]=vi+1;fbSave();drawIssue("flip");fbNote(document.querySelector(".scard .fbn"),"换好啦，看看这一排");};
var b0=cv.querySelector(".sback0");if(b0)b0.onclick=function(){VI[o.ev]=0;FB.cur[o.ev]=0;fbSave();drawIssue("flip");};
var ab=cv.querySelector(".sadopt");ab.onclick=function(){if(FB.adopted[o.ev]===v.rec)return;FB.adopted[o.ev]=v.rec;fbSave();ab.className="sbtn sadopt done";ab.textContent="🎀 就穿这套啦";ab.setAttribute("aria-pressed","true");fbLog(o,v.rec,"adopt","",v.items);fbNote(fn,"记下啦，就穿这套");};
var cb=cv.querySelector(".scam");cb.onclick=function(ev){ev.stopPropagation();openCam({fixed:true,ev:o.ev,evn:o.evn,ed:o.ed,rec:v.rec,primary:V[0].rec,items:it,onDone:function(k){var t=cb.querySelector(".scamtag");if(!t){t=el("i","scamtag");cb.appendChild(t);}t.textContent=camTagText(k);}});};
var lk=cv.querySelector(".slike");if(lk)lk.onclick=function(ev){ev.stopPropagation();var i=likes.indexOf(o.id);if(i>=0)likes.splice(i,1);else likes.push(o.id);saveLikes();updLikes();var on=likes.indexOf(o.id)>=0;lk.className="slike"+(on?" on":"");lk.setAttribute("aria-pressed",on?"true":"false");};
var mo=cv.querySelector(".smore");mo.onclick=function(){showMore=!showMore;var bx=box.querySelector(".smorebox");bx.classList.toggle("show",showMore);mo.textContent="更多 "+(showMore?"▴":"▾");mo.setAttribute("aria-expanded",showMore?"true":"false");if(showMore)setTimeout(function(){bx.scrollIntoView({behavior:"smooth",block:"nearest"});},30);};
photoSwipe(cl);}

function photoSwipe(cv){if(!cv)return;var sx=0,sy=0,id=null,dx=0,h=false;
cv.addEventListener("pointerdown",function(e){if(e.pointerType==="mouse")return;if(e.target.closest("button,a"))return;id=e.pointerId;sx=e.clientX;sy=e.clientY;dx=0;h=false;});
cv.addEventListener("pointermove",function(e){if(e.pointerId!==id)return;dx=e.clientX-sx;var dy=e.clientY-sy;if(!h){if(Math.abs(dx)>10&&Math.abs(dx)>Math.abs(dy)*1.3){h=true;cv.classList.add("drag");}else if(Math.abs(dy)>10){id=null;return;}else return;}
cv.style.transform="translateX("+(dx*0.4)+"px)";});
function up(e,cancel){if(e.pointerId!==id)return;id=null;cv.classList.remove("drag");cv.style.transform="";if(!h||cancel)return;var L=evList(),i=L.indexOf(SEL);
if(dx<-60&&i<L.length-1){SEL=L[i+1];renderEvents("nx");}else if(dx>60&&i>0){SEL=L[i-1];renderEvents("pv");}}
cv.addEventListener("pointerup",function(e){up(e,false);});cv.addEventListener("pointercancel",function(e){up(e,true);});}

function renderEvents(anim){var root=document.getElementById("events");root.innerHTML="";var L=evList();if(L.indexOf(SEL)<0)SEL=L[0]||null;
drawStrip(root);var ib=el("div");ib.id="zissue";root.appendChild(ib);drawIssue(anim);
var dt0=document.createElement("details");dt0.className="sextra";var sm0=document.createElement("summary");sm0.textContent="天气 · 缺的单品 · 说明";dt0.appendChild(sm0);
var tail=el("div","ztail");tail.appendChild(el("div","zsec","天气 & 小提醒"));
var wn=el("div","wnote");wn.appendChild(im(ILL.bunny_umbrella,"","打伞的小兔"));var wt=el("div");wt.appendChild(el("div","wl","天气 · 西雅图 / Bellevue"));wt.appendChild(el("div","wsum",WINTRO));
var dt=document.createElement("details");dt.className="wdt";var sm=document.createElement("summary");sm.textContent="逐日天气";dt.appendChild(sm);var wc=el("div","wchips");
WSUM.forEach(function(d){var c=el("div","wc");c.appendChild(el("b",null,d.d+" "+d.w));c.appendChild(el("span",null,d.lo+"–"+d.hi+"°C · "+d.t));wc.appendChild(c);});
if(WTAIL){var c2=el("div","wc");c2.appendChild(el("b",null,WTAIL[0]));c2.appendChild(el("span",null,WTAIL[1]));wc.appendChild(c2);}dt.appendChild(wc);dt.appendChild(el("div","wsrc",WSRC));wt.appendChild(dt);wn.appendChild(wt);tail.appendChild(wn);
var mp=el("div","panel");mp.style.marginTop="14px";var mh=el("div","ph");mh.appendChild(el("h2",null,"缺的单品"));mp.appendChild(mh);var mb=el("div","mbox");mb.appendChild(im(ILL.bunny_sleep,"","睡着的小兔"));var ul=el("ul","mlist");
MISSING.forEach(function(m){var li=el("li");var d=el("div");d.appendChild(el("b",null,m[0]));d.appendChild(document.createTextNode("："+m[1]));li.appendChild(d);ul.appendChild(li);});mb.appendChild(ul);mp.appendChild(mb);tail.appendChild(mp);
tail.appendChild(el("div","sd","只用衣橱里已经有的衣服来搭配。名称旁如果提到“未见发货邮件”，是订单显示已下单但还没找到发货邮件，请确认已经到货。"));
var fs=el("div","sd fbst");fs.id="fbst";tail.appendChild(fs);
if(!isStandalone()&&FBKEY)tail.appendChild(el("div","sd","📱 想放到手机桌面：用 Safari 打开专属链接 → 分享 → 添加到主屏幕。请保持地址栏里的 ?k= 不要删，这样桌面图标才带着钥匙。"));
dt0.appendChild(tail);root.appendChild(dt0);fbRefresh();}

/* wardrobe cards: friendly names, not a store */
card=function(it){var tag=TAGS[it.t];var box=el("div","card");
var m=el("div","img");function ph(){m.textContent="无图";}
if(it.i){var g=document.createElement("img");g.src=it.i;g.alt=friendly(it.n);g.loading="lazy";g.onerror=function(){g.remove();ph();};m.appendChild(g);}else ph();
box.appendChild(m);var bd=el("div","body");var tg=el("span","tag",tag.label);tg.style.background=tag.bg;tg.style.color=tag.fg;bd.appendChild(tg);bd.appendChild(el("div","name",friendly(it.n)));
var ch=el("div","chips");if(it.c)ch.appendChild(el("span","chip",it.c));bd.appendChild(ch);box.appendChild(bd);return box;};

function setView(v){view=v;try{localStorage.setItem(VKEY,v);}catch(e){}document.documentElement.setAttribute("data-view",v);drawTabs();window.scrollTo(0,0);}
function drawTabs(){var tb=document.getElementById("tabs");tb.innerHTML="";[["events","今天穿什么",NOPT],["wardrobe","我的衣橱",ITEMS.length]].forEach(function(a){var b=el("button",view===a[0]?"on":"");b.type="button";b.appendChild(document.createTextNode(a[1]));b.appendChild(el("b",null,String(a[2])));b.onclick=function(){setView(a[0]);};tb.appendChild(b);});}

/* ---------- 📸 per-outfit photo + 换掉了 picker (overrides openCam) ---------- */
function closetChoices(sl,skipId,q){var ks=SLK_ALSO[sl]||[SLK[sl]||""];q=String(q||"").toLowerCase();
return (CLOSET||[]).filter(function(x){if(!x||!x.id||String(x.id).indexOf("P-")===0)return false;if(skipId&&x.id===skipId)return false;if(ks.indexOf(x.k)<0)return false;if(!q)return true;return (x.n+" "+(x.c||"")+" "+x.id).toLowerCase().indexOf(q)>=0;});}

openCam=function(ctx){
var shots=[],occ=ctx.ev?{ev:ctx.ev,evn:ctx.evn,ed:ctx.ed,rec:ctx.rec}:null,busy=false,done=false;
var items=(ctx.items||[]).filter(function(x){return x&&!x.miss&&x.id;});
var swaps={}; /* id -> {on, pick: item|null|'not_in_closet', q} */
items.forEach(function(x){swaps[x.id]={on:false,pick:null,q:""};});
var ov=el("div","pov");ov.setAttribute("role","dialog");ov.setAttribute("aria-modal","true");var pn=el("div","ppn");ov.appendChild(pn);
function close(){shots.forEach(function(s){URL.revokeObjectURL(s.url);});if(ov.parentNode)ov.parentNode.removeChild(ov);document.body.style.overflow="";}
ov.addEventListener("click",function(e){if(e.target===ov&&!busy)close();});
var inp=document.createElement("input");inp.type="file";inp.accept="image/*";inp.multiple=true;inp.style.display="none";ov.appendChild(inp);
function draw(){pn.innerHTML="";
var h=el("div","pth");h.appendChild(el("h2",null,"📸 拍下这套穿搭"));var x=el("button","pcl","✕");x.type="button";x.setAttribute("aria-label","关闭");x.onclick=function(){if(!busy)close();};h.appendChild(x);pn.appendChild(h);
pn.appendChild(el("p","phint",ctx.fixed?"拍一张你实际穿出去的样子。如果中途换了哪件，在下面点「换掉了」。一次最多 6 张。":"衣服、裤裙、鞋子、配饰都可以拍，一次最多 6 张"));
if(done){var bn=el("div","pdone");bn.id="pdone";bn.textContent="记下啦 🎀";pn.appendChild(bn);pn.appendChild(el("p","phint",fbMsgPhoto()));
var g2=el("div","pgrid");shots.forEach(function(s){var t=el("div","pth1");var im=document.createElement("img");im.alt="";im.src=s.url;t.appendChild(im);g2.appendChild(t);});pn.appendChild(g2);
pn.appendChild(el("p","ppriv","照片只存进你的私人空间，不会放到公开页面。"));
var r2=el("div","prow");var again=el("button","fbtn sec","再拍一套");again.type="button";again.onclick=function(){close();openCam({ev:ctx.fixed?ctx.ev:null,evn:ctx.evn,ed:ctx.ed,rec:ctx.rec,primary:ctx.primary,items:ctx.items,fixed:ctx.fixed,key:ctx.key,onDone:ctx.onDone});};
var ok=el("button","fbtn pri","完成");ok.type="button";ok.onclick=close;r2.appendChild(again);r2.appendChild(ok);pn.appendChild(r2);return;}
if(ctx.fixed){pn.appendChild(el("div","pfix","这套是："+friendly(ctx.evn||"")));}
else{pn.appendChild(el("div","pfl","哪一天 / 什么场合？"));var pl=el("div","pills");
camEvents().forEach(function(e){var on=occ&&occ.ev===e.ev;var b=el("button","pill"+(on?" on":""));b.type="button";b.appendChild(el("span",null,e.ed.slice(5).replace("-","/")+" "+e.evn));b.onclick=function(){occ={ev:e.ev,evn:e.evn,ed:e.ed,rec:e.rec};draw();};pl.appendChild(b);});
OCCS.forEach(function(t){var on=occ&&!occ.ev&&occ.t===t;var b=el("button","pill"+(on?" on":""));b.type="button";b.appendChild(el("span",null,t));b.onclick=function(){occ={t:t};draw();};pl.appendChild(b);});pn.appendChild(pl);}
var ta=document.createElement("textarea");ta.className="pnote";ta.maxLength=200;ta.rows=2;ta.placeholder="想说的话（选填），比如：我把裤子换成另一条了";ta.value=ctx._note||"";ta.oninput=function(){ctx._note=ta.value;};pn.appendChild(ta);
var g=el("div","pgrid");shots.forEach(function(s,i){var t=el("div","pth1");var im=document.createElement("img");im.alt="第"+(i+1)+"张";im.src=s.url;t.appendChild(im);var d=el("button","prm","✕");d.type="button";d.setAttribute("aria-label","删除这张");d.onclick=function(){URL.revokeObjectURL(s.url);shots.splice(i,1);draw();};t.appendChild(d);g.appendChild(t);});
if(shots.length<PMAX){var add=el("button","padd",shots.length?"＋":"📸");add.type="button";add.setAttribute("aria-label","拍照或选照片");add.id="padd";add.onclick=function(){inp.value="";inp.click();};g.appendChild(add);}pn.appendChild(g);
pn.appendChild(el("div","pcnt",shots.length?"已选 "+shots.length+" / "+PMAX+" 张":"点 📸 拍照，或从相册选"));
if(ctx.fixed&&items.length){var box=el("div","swbox");box.appendChild(el("div","sh","有没有哪件换掉了？"));
items.forEach(function(it){var st=swaps[it.id]||(swaps[it.id]={on:false,pick:null,q:""});
var row=el("div","swrow"+(st.on?" open":""));row.setAttribute("data-sw",it.id);
var top=el("div","swtop");var th=el("div","swth");th.innerHTML=imgOr(it);top.appendChild(th);
var meta=el("div","swmeta");meta.innerHTML="<em>"+esc(it.sl||"")+"</em><b>"+esc(friendly(it.n))+"</b>";top.appendChild(meta);
var tg=el("button","swtog"+(st.on?" on":""));tg.type="button";tg.textContent=st.on?"换掉了":"没换";tg.onclick=function(){st.on=!st.on;if(!st.on){st.pick=null;st.q="";}draw();};top.appendChild(tg);row.appendChild(top);
if(st.on){var pk=el("div","swpick");var q=document.createElement("input");q.type="search";q.placeholder="在衣橱里找一件同类型的…";q.value=st.q||"";q.oninput=function(){st.q=q.value;/* rerender list only */var list=pk.querySelector(".swlist");if(list)list.innerHTML=optsHTML(it,st);wireOpts(pk,it,st);};pk.appendChild(q);
var list=el("div","swlist");list.innerHTML=optsHTML(it,st);pk.appendChild(list);row.appendChild(pk);setTimeout(function(){wireOpts(pk,it,st);},0);}
box.appendChild(row);});
pn.appendChild(box);}
var err=el("div","perr");err.id="perr";pn.appendChild(err);
var r=el("div","prow");var cn=el("button","fbtn sec","取消");cn.type="button";cn.onclick=function(){if(!busy)close();};
var sb=el("button","fbtn pri",busy?"处理中…":"记下来");sb.type="button";sb.id="psubmit";sb.disabled=busy||!shots.length||!occ;sb.onclick=submit;r.appendChild(cn);r.appendChild(sb);pn.appendChild(r);}
function optsHTML(it,st){var html='<button type="button" class="swopt swmiss'+(st.pick==="not_in_closet"?" on":"")+'" data-pick="not_in_closet"><span class="sw0">✧</span>衣橱里没有的</button>';
closetChoices(it.sl,it.id,st.q).slice(0,30).forEach(function(x){var on=st.pick&&st.pick!=="not_in_closet"&&st.pick.id===x.id;
html+='<button type="button" class="swopt'+(on?" on":"")+'" data-pick="'+esc(x.id)+'">'+(x.i?'<img src="'+esc(x.i)+'" alt="">':'<span class="sw0">♡</span>')+'<span>'+esc(x.n)+(x.c?" · "+esc(x.c):"")+'</span></button>';});
return html;}
function wireOpts(pk,it,st){pk.querySelectorAll(".swopt").forEach(function(b){b.onclick=function(){var p=b.getAttribute("data-pick");if(p==="not_in_closet")st.pick="not_in_closet";else st.pick=closetChoices(it.sl,it.id,"").filter(function(x){return x.id===p;})[0]||{id:p,n:p};pk.querySelectorAll(".swopt").forEach(function(o){o.classList.toggle("on",o===b);});};});}
function perr(m){var e=document.getElementById("perr");if(e)e.textContent=m;}
inp.addEventListener("change",function(){var fl=Array.prototype.slice.call(inp.files||[]),room=PMAX-shots.length;if(!fl.length)return;if(fl.length>room){fl=fl.slice(0,room);}
busy=true;draw();var i=0;(function nx(){if(i>=fl.length){busy=false;draw();if(room<(inp.files||[]).length)perr("一次最多 6 张，多的没加进来");return;}
downscale(fl[i++],function(bl){if(bl&&bl.size>0)shots.push({blob:bl,url:URL.createObjectURL(bl)});else perr("有一张照片读不出来，换一张试试");nx();});})();});
function submit(){if(busy||!shots.length||!occ)return;
var missing=items.filter(function(it){var st=swaps[it.id];return st&&st.on&&!st.pick;});
if(missing.length){perr("换掉了的那件，请选一件换上的，或选「衣橱里没有的」");return;}
var id=uuid(),short=id.slice(0,6),now=new Date(),ts=ptIso(now),meta,key;
var primary=ctx.primary||ctx.rec||"";var base=(String(primary).match(/^(R-\d{8}-\d{2})/)||[])[1]||"";
if(ctx.fixed){meta={rec_id:(base||String(ctx.rec||"").split("-S")[0])+"-P-"+short,event_id:ctx.ev,occasion:ctx.evn,outfit_rec_id:ctx.rec||base};key=ctx.ev;}
else if(occ.ev){meta={rec_id:"P-"+occ.ed.replace(/-/g,"")+"-"+short,event_id:occ.ev,occasion:occ.evn};key=occ.ev;}
else{meta={rec_id:"P-"+ts.slice(0,10).replace(/-/g,"")+"-"+short,occasion:occ.t};key="_g";}
var outs=[],ins=[];items.forEach(function(it){var st=swaps[it.id];if(st&&st.on&&st.pick){outs.push(it.id);ins.push(st.pick==="not_in_closet"?"not_in_closet":st.pick.id);}});
if(outs.length){meta.swapped_out=outs.join(";");meta.swapped_in=ins.join(";");}
meta.click_id=id;meta.timestamp_pt=ts;meta.note=(ctx._note||"").trim();meta.photo_count=shots.length;
var test=/\b\[TEST\]/.test(meta.note)||/[?&]test=1(?:&|$)/.test(location.search);meta.source=test?"test":"wardrobe-page";
meta.device=deviceStr();meta.page_version=PV;
var job={click_id:id,meta:meta,blobs:shots.map(function(s){return s.blob;}),done:[]};
busy=true;draw();pPut(job,function(){busy=false;done=true;PHN[key]=phCount(key)+1;phSave();if(ctx.onDone)ctx.onDone(key);try{if(navigator.storage&&navigator.storage.persist)navigator.storage.persist();}catch(e){}draw();pFlush();});}
ctx.fixed=ctx.fixed||false;document.body.appendChild(ov);document.body.style.overflow="hidden";draw();};

document.getElementById("q").addEventListener("input",function(e){q=e.target.value;renderWardrobe();});
document.getElementById("reset").addEventListener("click",function(){cls="all";cat="all";q="";document.getElementById("q").value="";renderWardrobe();});
document.getElementById("total").textContent=ITEMS.length;TYPES.forEach(function(g){NOPT+=g.opts.length;});
document.getElementById("zbun0").src=ILL.bunny_peek;document.getElementById("hang").src=ILL.bear_hanger;
renderEvents();renderWardrobe();drawTabs();fbFlush();
