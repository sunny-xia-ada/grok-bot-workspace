let S={cat:"",day:null,q:"",area:"",sort:"time",mp:"",hc:false,fo:false,sk:false};
let favs=new Set(JSON.parse(localStorage.getItem("sdFavs")||"[]")),open=new Set();
const p=new URLSearchParams(decodeURIComponent(location.hash.slice(1)));if(p.get("cat"))S.cat=p.get("cat");if(p.get("day"))S.day=+p.get("day");
const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
/* ---- presentation helpers (UI only) ---- */
const HEART='<svg viewBox="0 0 24 22"><path d="M12 21C5 15.5 2 11.5 2 7.6 2 4.6 4.3 2.5 7 2.5c2.2 0 3.8 1.2 5 3 1.2-1.8 2.8-3 5-3 2.7 0 5 2.1 5 5.1 0 3.9-3 7.9-10 13.4z" fill="var(--bow)" stroke="var(--deep)" stroke-width="1.6" stroke-linejoin="round"/></svg>';
const HEARTF='<svg viewBox="0 0 24 22"><path d="M12 21C5 15.5 2 11.5 2 7.6 2 4.6 4.3 2.5 7 2.5c2.2 0 3.8 1.2 5 3 1.2-1.8 2.8-3 5-3 2.7 0 5 2.1 5 5.1 0 3.9-3 7.9-10 13.4z" fill="var(--deep)" stroke="var(--deep)" stroke-width="1.6" stroke-linejoin="round"/></svg>';
const HEARTO='<svg viewBox="0 0 24 22"><path d="M12 21C5 15.5 2 11.5 2 7.6 2 4.6 4.3 2.5 7 2.5c2.2 0 3.8 1.2 5 3 1.2-1.8 2.8-3 5-3 2.7 0 5 2.1 5 5.1 0 3.9-3 7.9-10 13.4z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>';
const BOW='<svg viewBox="0 0 56 34"><g fill="var(--bow)" stroke="var(--deep)" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M26 22 L19 32 L26 30 L29 23Z"/><path d="M30 22 L37 32 L30 30 L27 23Z"/><path d="M28 17C22 5 9 1 4 7C0 13 3 24 10 28C17 31 25 23 28 17Z"/><path d="M28 17C34 5 47 1 52 7C56 13 53 24 46 28C39 31 31 23 28 17Z"/><ellipse cx="28" cy="17" rx="5" ry="5.5"/></g><path d="M23 14C18 9 12 8 9 11M33 14C38 9 44 8 47 11" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" opacity=".75"/></svg>';
const CHEV='<svg class="chev" viewBox="0 0 12 8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M1.5 1.5 6 6l4.5-4.5"/></svg>';
const dc=(c,s)=>`<span class="dc ${c}">${s}</span>`;
const THEMES=[{k:"pink",n:" pink",c:"#F9A8C6"},{k:"lavender",n:" scent top grass",c:"#CDB8F3"},{k:"mint",n:" mint",c:"#9ADFC0"},{k:"sky",n:" sky",c:"#9CCBF4"}],TCOLOR={pink:"#FFF1F6",lavender:"#F7F3FF",mint:"#EFFAF4",sky:"#EEF7FF"},TKEY="yidanWardrobeTheme";
let theme="pink";try{const sv=localStorage.getItem(TKEY);if(sv&&TCOLOR[sv])theme=sv}catch(e){}
function applyTheme(){document.documentElement.setAttribute("data-theme",theme);const m=document.querySelector('meta[name="theme-color"]');if(m)m.setAttribute("content",TCOLOR[theme]);
 dots.innerHTML="";THEMES.forEach(t=>{const b=document.createElement("button");b.type="button";b.className=t.k===theme?"on":"";b.style.background=t.c;b.setAttribute("aria-label"," theme "+t.n);b.onclick=()=>{theme=t.k;try{localStorage.setItem(TKEY,t.k)}catch(e){}applyTheme()};dots.appendChild(b)})}
const t12=s=>{if(!s)return"";const h=+s.slice(0,2);return(h%12||12)+":"+s.slice(3)+(h>=12?" PM":" AM")};
const ART={" Dance class":"ill-bunny_dance.webp"," AI event":"ill-bear_laptop.webp","":"ill-bunny_dance.webp"};
/* ---- filtering (same rules as before; optional state arg is only used for chip counts) ---- */
function ok(d,s){s=s||S;if(d.cat===" can skip"?!(s.sk||s.cat===" can skip"):false)return false;
 if(s.cat&&d.cat!==s.cat)return false;if(s.day!==null&&!d.days.includes(s.day))return false;
 if(s.area&&d.area!==s.area)return false;if(s.hc&&(d.clash||d.verdict===" conflict"))return false;if(s.fo&&!favs.has(d.id))return false;
 if(s.mp!==""&&(d.price===null||d.price>+s.mp))return false;
 if(s.q&&![d.title,d.place,d.level,d.desc].join(" ").toLowerCase().includes(s.q.toLowerCase()))return false;return true}
const nWith=o=>DATA.filter(d=>ok(d,Object.assign({},S,o))).length;
function chips(){cats.innerHTML=CATS.map(([v,l])=>`<button class="pill ${S.cat===v?"on":""}" data-cat="${v}">${l}<span class="cn">${nWith({cat:v})}</span></button>`).join("");
 days.innerHTML=`<button class="dpill ${S.day===null?"on":""}" data-day=""><b> All </b><i>10  days </i><span class="cn">${nWith({day:null})}</span></button>`+SD.map((d,i)=>{const n=nWith({day:i});return `<button class="dpill ${S.day===i?"on":""} ${n?"":"z"}" data-day="${i}"><b> week${d}</b><i>${DATES[i]}</i><span class="cn">${n}</span></button>`}).join("")}
const fd=d=>S.day!==null?S.day:(d.days.length?d.days[0]:9);
function card(d,showDate){const when=!d.days.length?(d.dateText||" Time not listed"):(S.day!==null&&d.days.includes(S.day)?S.day:d.days[0]);
 const dateTxt=!d.days.length?(d.dateText||" Time not listed"):"week"+SD[when]+" "+DATES[when];
 const tm=d.start?t12(d.start):((d.time||"").length<=16?d.time:"");
 const st=(d.booked?'<span class="st ok">✓ Booked </span>':"")+(d.clash?'<span class="st warn">! conflict </span>':"")+(d.verify?'<span class="st warn">! To confirm </span>':"");
 const more=d.days.length>1?`<span class="tg2"> there’s also ${d.days.length-1}  days </span>`:"";
 const f=favs.has(d.id);
 return `<div class="card v-${d.verdict} ${open.has(d.id)?"open":""}" id="ev-${d.id}" data-id="${d.id}">${d.verdict===" Top pick"?dc("bw-c",BOW):""}<div class="c1">${(showDate||!d.days.length)?`<span class="dt">${esc(dateTxt)}</span>`:""}${tm?`<span class="tm">${esc(tm)}</span>`:""}${more}${st}<span class="rt">${f?HEARTF:""}<span class="badge ${d.verdict}">${d.verdict}</span></span></div>
<h3 class="title">${esc(d.title)}</h3>
<div class="meta">${esc(d.place.split(", ")[0])}<i> · </i>${esc(d.priceText.split(", ")[0])}</div>${CHEV}
<div class="det"><dl><div><dt> time </dt><dd>${d.days.map(i=>DAYS[i]+" "+DATES[i]).join(", ")||d.dateText||" Time not listed"}${d.time?"  ·  "+esc(d.time):""}</dd></div><div><dt> place </dt><dd>${esc(d.place)}</dd></div><div><dt> price </dt><dd>${esc(d.priceText)}</dd></div>${d.level!=="—"?`<div><dt> level </dt><dd>${esc(d.level)}</dd></div>`:""}</dl>
${(d.booked||d.clash||d.verify)?`<div class="fg">${d.booked?'<span class="st ok">✓ Booked </span>':""}${d.clash?'<span class="st warn">! conflicts with your calendar </span>':""}${d.verify?'<span class="st warn">! time To confirm </span>':""}</div>`:""}
<p class="desc">${esc(d.desc)}</p>
<div class="act"><button class="star ${f?"on":""}" data-star="${d.id}">${f?HEARTF+" Saved":HEARTO+" saved"}</button><p class="src"> source: <a href="${d.src}" target="_blank" rel="noopener">${esc(d.src.replace(/^https?:\/\//,"").slice(0,44))}</a></p></div></div></div>`}
function groups(it){const rank=S.sort==="rank",g=[];
 it.forEach(d=>{const k=rank?d.verdict:fd(d);let x=g[g.length-1];if(!x||x.k!==k){x={k,items:[]};g.push(x)}x.items.push(d)});
 return g.map(x=>{const lab=rank?x.k:(x.k<9?DAYS[x.k]+" "+DATES[x.k]:" a later events");const top=x.items.filter(d=>d.verdict===" Top pick").length;
  return `<div class="gh"><span class="gd">${lab}</span><span class="gn">${x.items.length}  items </span>${!rank&&top?`<span class="gs"> Top pick ${top}</span>`:""}</div>`+x.items.map(d=>card(d,rank)).join("")}).join("")}
/* ---- swipe deck (optional flip cards mode; list stays the default) ---- */
let dm=false,dk=0,dsig="";
const pool=()=>DATA.filter(d=>ok(d)).filter(d=>d.verdict===" Top pick"||d.verdict===" Recommended").sort((a,b)=>RANK[a.verdict]-RANK[b.verdict]||fd(a)-fd(b)||(a.start||"").localeCompare(b.start||""));
function dkRender(P){const sig=P.map(x=>x.id).join();if(sig!==dsig){dsig=sig;dk=0}if(dk>P.length)dk=P.length;
 const d=P[dk];dkx.disabled=dkl.disabled=!d;dkn.textContent=P.length?Math.min(dk+1,P.length)+" / "+P.length:"0 / 0";
 if(!d){dks.innerHTML=`<div class="dk endc"><img src="ill-bunny_sleep.webp" alt=""><h3>${P.length?" That’s all for this group":" no cards left to flip"}</h3><p> Saved ${favs.size}   events </p>${P.length?'<button class="again" data-dk="again" type="button"> See again </button>':""}<button class="again alt" data-dk="favs" type="button"> only see my saved </button></div>`;return}
 const f=favs.has(d.id),date=d.days.length?"week"+SD[d.days[0]]+" "+DATES[d.days[0]]:(d.dateText||" Time not listed");
 dks.innerHTML=`<div class="dk v-${d.verdict}" id="dkc">${dc("bw-tr",BOW)}<div class="c1"><span class="dt">${esc(date)}</span>${d.start?`<span class="tm">${t12(d.start)}</span>`:""}<span class="rt">${f?HEARTF:""}<span class="badge ${d.verdict}">${d.verdict}</span></span></div>
<h3>${esc(d.title)}</h3><div class="meta">${esc(d.place)}<i> · </i>${esc(d.priceText)}</div>${d.level!=="—"?`<div class="lv">${esc(d.level)}</div>`:""}<p class="desc">${esc(d.desc)}</p></div>`;swipe()}
function dkGo(like){const P=pool(),d=P[dk];if(!d)return;if(like){favs.add(d.id);localStorage.setItem("sdFavs",JSON.stringify([...favs]))}
 const c=document.getElementById("dkc");if(c){c.style.transform=`translateX(${like?"":"-"}120%) rotate(${like?14:-14}deg)`;c.style.opacity=0}
 setTimeout(()=>{dk++;render()},230)}
function swipe(){const c=document.getElementById("dkc");if(!c)return;let x0=null,y0=0,dx=0;
 c.addEventListener("touchstart",e=>{x0=e.touches[0].clientX;y0=e.touches[0].clientY;dx=0;c.classList.add("drag")},{passive:true});
 c.addEventListener("touchmove",e=>{if(x0===null)return;dx=e.touches[0].clientX-x0;if(Math.abs(dx)>8&&Math.abs(dx)>Math.abs(e.touches[0].clientY-y0)){c.style.transform=`translateX(${dx}px) rotate(${dx/18}deg)`}},{passive:true});
 c.addEventListener("touchend",()=>{if(x0===null)return;c.classList.remove("drag");x0=null;if(Math.abs(dx)>90)dkGo(dx>0);else c.style.transform=""})}
/* ---- render ---- */
function render(){chips();const it=DATA.filter(d=>ok(d));
 it.sort(S.sort==="rank"?(a,b)=>RANK[a.verdict]-RANK[b.verdict]||fd(a)-fd(b):(a,b)=>fd(a)-fd(b)||(a.start||"").localeCompare(b.start||""));
 cnt.textContent=`${it.length}  items`;tlc.textContent=it.length;const P=pool();tdc.textContent=P.length;
 tabl.classList.toggle("on",!dm);tabd.classList.toggle("on",dm);document.body.classList.toggle("deckmode",dm);
 art.src=ART[S.cat]||"ill-bunny_peek.webp";
 list.innerHTML=it.length?groups(it):`<div class="empty"><img src="ill-bunny_sleep.webp" alt="">${S.cat===" K-pop concert"?" this week none yet concert":" nothing matches the filters events"}</div>`;
 if(dm)dkRender(P)}
cats.onclick=e=>{const b=e.target.closest("[data-cat]");if(b){S.cat=b.dataset.cat;render()}};
days.onclick=e=>{const b=e.target.closest("[data-day]");if(b){S.day=b.dataset.day===""?null:+b.dataset.day;render()}};
q.oninput=()=>{S.q=q.value;render()};mp.oninput=()=>{S.mp=mp.value;render()};area.onchange=()=>{S.area=area.value;render()};sort.onchange=()=>{S.sort=sort.value;render()};
hc.onchange=()=>{S.hc=hc.checked;render()};fo.onchange=()=>{S.fo=fo.checked;render()};sk.onchange=()=>{S.sk=sk.checked;render()};
rs.onclick=()=>{S={cat:"",day:null,q:"",area:"",sort:"time",mp:"",hc:false,fo:false,sk:false};dm=false;q.value=mp.value=area.value="";sort.value="time";hc.checked=fo.checked=sk.checked=false;render()};
tabl.onclick=()=>{dm=false;render()};tabd.onclick=()=>{dm=true;dk=0;dsig="";render()};
dkx.onclick=()=>dkGo(false);dkl.onclick=()=>dkGo(true);
dkw.onclick=e=>{const b=e.target.closest("[data-dk]");if(!b)return;if(b.dataset.dk==="again"){dk=0;render()}else{S.fo=true;fo.checked=true;dm=false;render();scrollTo(0,0)}};
list.onclick=e=>{if(e.target.closest("a"))return;const s=e.target.closest("[data-star]");
 if(s){const id=s.dataset.star;favs.has(id)?favs.delete(id):favs.add(id);localStorage.setItem("sdFavs",JSON.stringify([...favs]));render();return}
 if(e.target.closest(".det")&&!e.target.closest(".desc,dl"))return;
 const c=e.target.closest(".card");if(c){const id=c.dataset.id;open.has(id)?open.delete(id):open.add(id);c.classList.toggle("open")}};
applyTheme();render();
</script><script src="push.js" defer></script></body></html>
