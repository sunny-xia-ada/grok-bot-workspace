let S={cat:"",day:null,q:"",area:"",sort:"time",mp:"",hc:false,fo:false,sk:false};
let favs=new Set(JSON.parse(localStorage.getItem("sdFavs")||"[]")),open=new Set();
const p=new URLSearchParams(decodeURIComponent(location.hash.slice(1)));if(p.get("cat"))S.cat=p.get("cat");if(p.get("day"))S.day=+p.get("day");
const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
/* ---- UI-only helpers ---- */
const t12=s=>{if(!s)return"";const h=+s.slice(0,2);return(h%12||12)+":"+s.slice(3)+(h>=12?" PM":" AM")};
const catName=c=>{const r=CATS.find(x=>x[0]===c);return r?r[1]:c};
const shown=d=>d.cat!==" can skip";
function ok(d,s){s=s||S;if(d.cat===" can skip"?!(s.sk||s.cat===" can skip"):false)return false;
 if(s.cat&&d.cat!==s.cat)return false;if(s.day!==null&&!d.days.includes(s.day))return false;
 if(s.area&&d.area!==s.area)return false;if(s.hc&&(d.clash||d.verdict===" conflict"))return false;if(s.fo&&!favs.has(d.id))return false;
 if(s.mp!==""&&(d.price===null||d.price>+s.mp))return false;
 if(s.q&&![d.title,d.place,d.level,d.desc].join(" ").toLowerCase().includes(s.q.toLowerCase()))return false;return true}
const nWith=o=>DATA.filter(d=>ok(d,Object.assign({},S,o))).length;
const fd=d=>S.day!==null?S.day:(d.days.length?d.days[0]:9);
const whenIdx=d=>S.day!==null&&d.days.includes(S.day)?S.day:d.days[0];
function dateText(d){if(!d.days.length)return d.dateText||" Time not listed";const i=whenIdx(d);return "week"+SD[i]+" "+DATES[i]}
function timeText(d){return d.start?t12(d.start):((d.time||"").length<=16?d.time:"")}
const flagsHtml=(d,long)=>(d.booked?'<span class="st ok">✓ Booked </span>':"")+(d.clash?`<span class="st warn">! ${long?" conflicts with your calendar":" conflict"}</span>`:"")+(d.verify?`<span class="st warn">! ${long?" time To confirm":" To confirm"}</span>`:"");
function detHtml(d){const f=favs.has(d.id),fl=flagsHtml(d,true);
 return `<div class="det"><dl><div><dt> time </dt><dd>${d.days.map(i=>DAYS[i]+" "+DATES[i]).join(", ")||d.dateText||" Time not listed"}${d.time?"  ·  "+esc(d.time):""}</dd></div><div><dt> place </dt><dd>${esc(d.place)}</dd></div><div><dt> price </dt><dd>${esc(d.priceText)}</dd></div>${d.level!=="—"?`<div><dt> level </dt><dd>${esc(d.level)}</dd></div>`:""}</dl>
${fl?`<div class="fg">${fl}</div>`:""}<p class="desc">${esc(d.desc)}</p>
<div class="act"><button class="star ${f?"on":""}" data-star="${d.id}">${f?BMF+" Saved":BMO+" saved"}</button><p class="src"> source: <a href="${d.src}" target="_blank" rel="noopener">${esc(d.src.replace(/^https?:\/\//,"").slice(0,44))}</a></p></div></div>`}
function groups(it){const rank=S.sort==="rank",g=[];
 it.forEach(d=>{const k=rank?d.verdict:fd(d);let x=g[g.length-1];if(!x||x.k!==k){x={k,items:[]};g.push(x)}x.items.push(d)});let i=0;
 return g.map(x=>{const top=x.items.filter(d=>d.verdict===" Top pick").length;
  return gh(x,rank,top)+x.items.map(d=>card(d,rank,i++)).join("")}).join("")}
/* ---- swipe deck (optional flip cards mode; the list stays the default) ---- */
let dm=false,dk=0,dsig="";
const pool=()=>DATA.filter(d=>ok(d)).filter(d=>d.verdict===" Top pick"||d.verdict===" Recommended").sort((a,b)=>RANK[a.verdict]-RANK[b.verdict]||fd(a)-fd(b)||(a.start||"").localeCompare(b.start||""));
function dkRender(P){const sig=P.map(x=>x.id).join();if(sig!==dsig){dsig=sig;dk=0}if(dk>P.length)dk=P.length;
 const d=P[dk];dkx.disabled=dkl.disabled=!d;dkn.textContent=P.length?Math.min(dk+1,P.length)+" / "+P.length:"0 / 0";
 dks.innerHTML=d?deckCard(d):endCard(P);if(d)swipe()}
function dkGo(like){const P=pool(),d=P[dk];if(!d)return;if(like){favs.add(d.id);localStorage.setItem("sdFavs",JSON.stringify([...favs]))}
 const c=document.getElementById("dkc");if(c){c.style.transform=`translateX(${like?"":"-"}120%) rotate(${like?10:-10}deg)`;c.style.opacity=0}
 setTimeout(()=>{dk++;render()},230)}
function swipe(){const c=document.getElementById("dkc");if(!c)return;let x0=null,y0=0,dx=0;
 c.addEventListener("touchstart",e=>{x0=e.touches[0].clientX;y0=e.touches[0].clientY;dx=0;c.classList.add("drag")},{passive:true});
 c.addEventListener("touchmove",e=>{if(x0===null)return;dx=e.touches[0].clientX-x0;if(Math.abs(dx)>8&&Math.abs(dx)>Math.abs(e.touches[0].clientY-y0)){c.style.transform=`translateX(${dx}px) rotate(${dx/22}deg)`}},{passive:true});
 c.addEventListener("touchend",()=>{if(x0===null)return;c.classList.remove("drag");x0=null;if(Math.abs(dx)>90)dkGo(dx>0);else c.style.transform=""})}
/* ---- render ---- */
function render(anim){chips();const it=DATA.filter(d=>ok(d));
 it.sort(S.sort==="rank"?(a,b)=>RANK[a.verdict]-RANK[b.verdict]||fd(a)-fd(b):(a,b)=>fd(a)-fd(b)||(a.start||"").localeCompare(b.start||""));
 cnt.textContent=`${it.length}  items`;tlc.textContent=it.length;const P=pool();tdc.textContent=P.length;
 tabl.classList.toggle("on",!dm);tabd.classList.toggle("on",dm);document.body.classList.toggle("deckmode",dm);
 list.classList.toggle("anim",!!anim);
 list.innerHTML=it.length?groups(it):emptyHtml();
 if(dm)dkRender(P);if(typeof after==="function")after(it,P)}
cats.onclick=e=>{const b=e.target.closest("[data-cat]");if(b){S.cat=b.dataset.cat;render(1)}};
days.onclick=e=>{const b=e.target.closest("[data-day]");if(b){S.day=b.dataset.day===""?null:+b.dataset.day;render(1)}};
q.oninput=()=>{S.q=q.value;render()};mp.oninput=()=>{S.mp=mp.value;render()};area.onchange=()=>{S.area=area.value;render(1)};sort.onchange=()=>{S.sort=sort.value;render(1)};
hc.onchange=()=>{S.hc=hc.checked;render(1)};fo.onchange=()=>{S.fo=fo.checked;render(1)};sk.onchange=()=>{S.sk=sk.checked;render(1)};
rs.onclick=()=>{S={cat:"",day:null,q:"",area:"",sort:"time",mp:"",hc:false,fo:false,sk:false};dm=false;q.value=mp.value=area.value="";sort.value="time";hc.checked=fo.checked=sk.checked=false;render(1)};
tabl.onclick=()=>{dm=false;render(1)};tabd.onclick=()=>{dm=true;dk=0;dsig="";render()};
dkx.onclick=()=>dkGo(false);dkl.onclick=()=>dkGo(true);
dkw.onclick=e=>{const b=e.target.closest("[data-dk]");if(!b)return;if(b.dataset.dk==="again"){dk=0;render()}else{S.fo=true;fo.checked=true;dm=false;render(1);scrollTo(0,0)}};
list.onclick=e=>{if(e.target.closest("a"))return;const s=e.target.closest("[data-star]");
 if(s){const id=s.dataset.star;favs.has(id)?favs.delete(id):favs.add(id);localStorage.setItem("sdFavs",JSON.stringify([...favs]));render();return}
 if(e.target.closest(".det")&&!e.target.closest(".desc,dl"))return;
 const c=e.target.closest(".card");if(c){const id=c.dataset.id;open.has(id)?open.delete(id):open.add(id);c.classList.toggle("open")}};
if(typeof init==="function")init();render(1);
