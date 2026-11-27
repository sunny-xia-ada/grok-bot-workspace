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
