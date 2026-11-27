/* ===== Calendar view (week grid) ===== */
const CY=new Date().getFullYear();
const dFrom=s=>{const m=/^(\d+)\/(\d+)/.exec(s||"");return m?new Date(CY,+m[1]-1,+m[2]):null};
const WIN=DATES.map(dFrom);
const G0=new Date(WIN[0]);G0.setDate(G0.getDate()-G0.getDay());
const G1=new Date(WIN[WIN.length-1]);G1.setDate(G1.getDate()+6-G1.getDay());
const ekey=dt=>(dt.getMonth()+1)+"/"+dt.getDate();
const WINK=new Set(DATES);
function tinfo(d){let h,m;if(d.start){h=+d.start.slice(0,2);m=+d.start.slice(3,5)}
 else{const t=d.time||"",x=/(\d{1,2}):(\d{2})/.exec(t),a=/(AM|PM)/.exec(t);if(!x||!a)return{m:9999,s:""};h=(+x[1])%12+(a[1]==="PM"?12:0);m=+x[2]}
 return{m:h*60+m,s:(h%12||12)+(m?":"+String(m).padStart(2,"0"):"")+(h>=12?"PM":"AM")}}
const tshort=t=>t.replace(/[((][^))]*[))]/g,"").replace(/^K-?pop:\s*/i,"").trim()||t;
const isCx=d=>d.cancelled||/cancel|Cancel/i.test(d.title);
function calMap(){const M={},later=[];
 DATA.filter(d=>ok(d,Object.assign({},S,{day:null}))).forEach(d=>{const ti=tinfo(d);
  if(d.days.length)d.days.forEach(i=>(M[DATES[i]]=M[DATES[i]]||[]).push({d,ti,di:i}));
  else{const dt=dFrom(d.dateText);if(dt&&dt>=G0&&dt<=G1)(M[ekey(dt)]=M[ekey(dt)]||[]).push({d,ti,di:-1});else later.push(d)}});
 Object.values(M).forEach(a=>a.sort((x,y)=>x.ti.m-y.ti.m));
 later.sort((a,b)=>{const f=d=>{let x=dFrom(d.dateText)||new Date(CY,11,31);if(x<G0)x=new Date(CY+1,x.getMonth(),x.getDate());return x};return f(a)-f(b)});
 return{M,later}}
function chipH(x){const d=x.d,cl=["kc","v-"+d.verdict];if(d.clash||d.verdict===" conflict")cl.push("cf");if(isCx(d))cl.push("cx");
 const mk=(d.booked?'<i class="mk g">✓</i>':"")+((d.clash||d.verdict===" conflict")?'<i class="mk w">!</i>':"");
 return `<button type="button" class="${cl.join(" ")}" data-cal="${d.id}" data-di="${x.di}" style="--c:${colr(d)}" aria-label="${esc(d.title)} ${x.ti.s}"><b>${d.verdict===" Top pick"?"★ ":""}${esc(tshort(d.title))}</b><u><em>${x.ti.s||"&nbsp;"}</em>${mk}</u></button>`}
function calHtml(){const {M,later}=calMap(),today=ekey(new Date()),cells=[];
 for(let dt=new Date(G0);dt<=G1;dt.setDate(dt.getDate()+1)){const k=ekey(dt),w=dt.getDay(),cl=["cd"];
  if(w===0||w===6)cl.push("we");if(!WINK.has(k))cl.push("out");if(k===today&&dt.getFullYear()===new Date().getFullYear())cl.push("td");
  cells.push(`<div class="${cl.join(" ")}" data-k="${k}"><span class="dnum">${dt.getDate()}</span>${(M[k]||[]).map(chipH).join("")}</div>`)}
 const m0=G0.getMonth()+1,m1=G1.getMonth()+1;
 const lg=Object.keys(CCOL).map(c=>`<i style="--c:${CCOL[c]}">${esc(catName(c))}</i>`).join("")+'<i class="t">★ Top pick </i><i class="t">✓ Booked </i><i class="t">! conflict </i><i class="t"> pale = Low priority </i>';
 const lt=later.length?`<section class="lat"><h3> of after <em>HEADS-UP  ·  ${later.length}</em></h3>${later.map(d=>{const dtx=(d.dateText||"").split("(")[0];return `<button type="button" class="lt v-${d.verdict}" data-cal="${d.id}" data-di="-1" style="--c:${colr(d)}"><u>${esc(dtx)}</u><b>${esc(tshort(d.title))}</b><i>${tinfo(d).s}</i></button>`}).join("")}</section>`:"";
 return `<div class="cwrap"><div class="cw"><div class="cwt"><b><i>${G0.getFullYear()}</i>${m0===m1?m0+" ":m0+"–"+m1+" "}</b><span> tap   process see detailed </span></div>
<div class="cwk hd">${"SMTWTFS".split("").map(c=>`<span>${c}</span>`).join("")}</div><div class="cwk">${cells.join("")}</div><div class="cwlg">${lg}</div></div>${lt}</div>`}
/* view toggle (remembered) */
let vw="list";try{if(localStorage.getItem("sdView")==="cal")vw="cal"}catch(e){}
if(/^#ev[-=]/.test(location.hash))vw="list";
function setView(v){vw=v;try{localStorage.setItem("sdView",v)}catch(e){}if(v==="cal")dm=false;render()}
function after(){const c=vw==="cal";document.body.classList.toggle("calmode",c);
 vwl.classList.toggle("on",!c);vwc.classList.toggle("on",c);vwl.setAttribute("aria-pressed",!c);vwc.setAttribute("aria-pressed",c);
 calw.innerHTML=c?calHtml():""}
vwl.onclick=()=>setView("list");vwc.onclick=()=>setView("cal");
addEventListener("hashchange",()=>{if(/^#ev[-=]/.test(location.hash)&&vw!=="list"){vw="list";render()}});
/* bottom sheet */
let shId=null,shDi=-1;
function openSheet(id,di){const d=DATA.find(x=>x.id===id);if(!d)return;shId=id;shDi=di;const sd=S.day;if(di>=0)S.day=di;
 const tm=timeText(d),f=favs.has(d.id),st=stubHtml(d);S.day=sd;
 shw.querySelector(".sh").style.setProperty("--c",colr(d));
 shw.querySelector(".sh").innerHTML=`<div class="shc"><button class="shx" type="button" data-sh="x" aria-label=" Close"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="square"><path d="M6 6l12 12M18 6 6 18"/></svg></button><i class="nt t"></i><div class="tk">${st}<div class="mn"><div class="c1"><span class="cat">${esc(catName(d.cat))}</span>${tm?`<span class="tm">${esc(tm)}</span>`:""}${flagsHtml(d)}${f?`<span class="bm">${BMF}</span>`:""}</div><h3 class="title">${esc(d.title)}</h3><div class="meta">${verdictEl(d)}</div></div></div>${detHtml(d)}</div><button class="go" type="button" data-sh="go"> at list in the table  check see ↓</button>`;
 shw.classList.add("on");document.body.classList.add("shopen")}
function closeSheet(){shw.classList.remove("on");document.body.classList.remove("shopen");shId=null}
function goList(id){const d=DATA.find(x=>x.id===id);if(d&&S.day!==null&&!d.days.includes(S.day))S.day=null;
 closeSheet();vw="list";try{localStorage.setItem("sdView","list")}catch(e){}open.add(id);render();
 const c=document.getElementById("ev-"+id);if(c){c.scrollIntoView({block:"center"});c.classList.add("hl");setTimeout(()=>c.classList.remove("hl"),4000)}}
calw.onclick=e=>{const b=e.target.closest("[data-cal]");if(b)openSheet(b.dataset.cal,+b.dataset.di)};
shw.onclick=e=>{if(e.target.closest("a"))return;
 if(e.target.classList.contains("shb")||e.target.closest('[data-sh="x"]')){closeSheet();return}
 if(e.target.closest('[data-sh="go"]')){goList(shId);return}
 const s=e.target.closest("[data-star]");
 if(s){const id=s.dataset.star;favs.has(id)?favs.delete(id):favs.add(id);localStorage.setItem("sdFavs",JSON.stringify([...favs]));render();openSheet(id,shDi)}};
addEventListener("keydown",e=>{if(e.key==="Escape"&&shId)closeSheet()});
