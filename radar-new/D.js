/* ===== Design D: planner / bullet-journal week view ===== */
const DCOL={" Dance class":"#c4727c"," AI event":"#5b83a6"," Seasonal event":"#b08a2e"," K-pop concert":"#86669a"};
const dcol=d=>DCOL[d.cat]||"#7d8a80";
const BMO='<svg viewBox="0 0 14 18" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M2 2h10v14l-5-3.6L2 16z"/></svg>';
const BMF='<svg viewBox="0 0 14 18" fill="currentColor" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M2 2h10v14l-5-3.6L2 16z"/></svg>';
const CHEV='<svg class="chev" viewBox="0 0 12 8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M1.5 1.5 6 6l4.5-4.5"/></svg>';
const H0=9,H1=22,PH=19; /* week grid: 9:00-22:00, 19px per hour */
function span(d){if(!d.start)return null;const s=+d.start.slice(0,2)*60+ +d.start.slice(3);
 const m=/(\d+):(\d+)\s*(?:AM|PM)?\s*[–-]\s*(\d+):(\d+)\s*(AM|PM)/i.exec(d.time||"");let e=s+90;
 if(m){let h=+m[3];const ap=m[5].toUpperCase();if(ap==="PM"&&h<12)h+=12;if(ap==="AM"&&h===12)h=0;e=h*60+ +m[4];if(e<=s)e+=720}
 return[Math.max(s,H0*60),Math.min(Math.max(e,s+40),H1*60)]}
function chips(){cats.innerHTML=CATS.map(([v,l])=>`<button class="pill ${S.cat===v?"on":""}" style="--c:${DCOL[v]||"#2f3a33"}" data-cat="${v}"><i class="dot"></i>${l}<span class="cn">${nWith({cat:v})}</span></button>`).join("");
 days.innerHTML=`<button class="dh all ${S.day===null?"on":""}" data-day=""><u> All </u><b>10</b></button>`+SD.map((d,i)=>{const n=nWith({day:i});return `<button class="dh ${S.day===i?"on":""} ${n?"":"z"} ${i>4?"we":""}" data-day="${i}"><u> week${d}</u><b>${DATES[i].split("/")[1]}</b><i>${n||""}</i></button>`}).join("")}
function init(){let h='<div class="ax">';for(let t=H0;t<=H1;t+=3)h+=`<span style="top:${(t-H0)*PH}px">${t%12||12}${t>=12?"p":"a"}</span>`;h+="</div>";
 for(let i=0;i<10;i++){const ev=DATA.filter(d=>shown(d)&&d.days.includes(i)&&span(d)).map(d=>({d,s:span(d)})).sort((a,b)=>a.s[0]-b.s[0]||a.s[1]-b.s[1]);
  const lanes=[];ev.forEach(x=>{let k=0;while(lanes[k]!==undefined&&lanes[k]>x.s[0])k++;lanes[k]=x.s[1];x.k=k});
  /* width by overlap cluster */
  ev.forEach(x=>{x.n=1+Math.max(0,...ev.filter(y=>y.s[0]<x.s[1]&&y.s[1]>x.s[0]).map(y=>y.k))});
  h+=`<div class="col ${i>4?"we":""}">`+ev.map(x=>{const w=100/x.n,d=x.d;return `<i class="blk b-${d.verdict}" data-bid="${d.id}" title="${esc(d.title)}" style="--c:${dcol(d)};top:${((x.s[0]-H0*60)/60*PH).toFixed(1)}px;height:${Math.max(9,(x.s[1]-x.s[0])/60*PH-1).toFixed(1)}px;left:calc(${(x.k*w).toFixed(1)}% + 1px);width:calc(${w.toFixed(1)}% - 2px)"></i>`}).join("")+"</div>"}
 wk.innerHTML=h;
 wk.onclick=e=>{const b=e.target.closest(".blk");if(!b||b.classList.contains("off"))return;dm=false;open.add(b.dataset.bid);render();const el=document.getElementById("ev-"+b.dataset.bid);if(el)el.scrollIntoView({block:"center",behavior:"smooth"})}}
function after(it){const ids=new Set(it.map(d=>d.id));wk.querySelectorAll(".blk").forEach(b=>b.classList.toggle("off",!ids.has(b.dataset.bid)))}
function railHtml(d,showDate){const tm=d.start?t12(d.start).split(" "):null,dd=(showDate||!d.days.length)?dateText(d):"";
 return `<div class="rail">${dd?`<em>${esc(dd)}</em>`:""}${tm?`<b>${tm[0]}</b><u>${tm[1]}</u>`:(d.time&&d.time.length<=16?`<u>${esc(d.time)}</u>`:"")}</div>`}
function card(d,showDate,i){const f=favs.has(d.id);
 return `<div class="card v-${d.verdict} ${open.has(d.id)?"open":""}" id="ev-${d.id}" data-id="${d.id}" style="--c:${dcol(d)};--i:${Math.min(i,14)}"><span class="tabm">${esc(catName(d.cat))}</span>${d.verdict===" Top pick"?'<i class="tape"></i>':""}
<div class="ent">${railHtml(d,showDate)}<div class="bd"><div class="c1">${flagsHtml(d)}<span class="rt">${f?`<span class="bm">${BMF}</span>`:""}<span class="badge ${d.verdict}">${d.verdict}</span></span></div><h3 class="title">${esc(d.title)}</h3><div class="meta">${esc(d.place.split(", ")[0])}<i> · </i>${esc(d.priceText.split(", ")[0])}</div></div>${CHEV}</div>${detHtml(d)}</div>`}
function gh(x,rank,top){const n=x.items.length,tp=top?`<u> Top pick ${top}</u>`:"";
 if(rank)return `<div class="gh"><b>${x.k}</b><i></i><em>${n}  items </em></div>`;
 return x.k<9?`<div class="gh"><b>${DAYS[x.k]}</b><span>${DATES[x.k]}</span><i></i>${tp}<em>${n}  items </em></div>`:`<div class="gh"><b> slightly  after </b><span> date TBD </span><i></i>${tp}<em>${n}  items </em></div>`}
function deckCard(d){const f=favs.has(d.id);
 return `<div class="dk card open v-${d.verdict}" id="dkc" style="--c:${dcol(d)}"><span class="tabm">${esc(catName(d.cat))}</span>${d.verdict===" Top pick"?'<i class="tape"></i>':""}<div class="ent">${railHtml(d,true)}<div class="bd"><div class="c1"><span class="rt">${f?`<span class="bm">${BMF}</span>`:""}<span class="badge ${d.verdict}">${d.verdict}</span></span></div><h3 class="title">${esc(d.title)}</h3><div class="meta">${esc(d.place)}<i> · </i>${esc(d.priceText)}</div>${d.level!=="—"?`<div class="lv">${esc(d.level)}</div>`:""}</div></div><div class="det" style="display:block"><p class="desc">${esc(d.desc)}</p></div></div>`}
function endCard(P){return `<div class="dk endc"><h3>${P.length?" That’s all for this group":" no cards left to flip"}</h3><p> Saved ${favs.size}   events </p>${P.length?'<button class="again" data-dk="again" type="button"> go through them again </button>':""}<button class="again alt" data-dk="favs" type="button"> only see my saved </button></div>`}
function emptyHtml(){return `<div class="empty">${S.cat===" K-pop concert"?" this week none yet concert":" nothing matches the filters events"}</div>`}
