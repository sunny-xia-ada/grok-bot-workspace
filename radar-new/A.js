/* ===== Design A: night radar ===== */
const CCOL={"舞蹈课":["#ff3d9a","255,61,154"],"AI 活动":["#22d3ee","34,211,238"],"当季活动":["#ffb020","255,176,32"],"K-pop 演唱会":["#a3e635","163,230,53"]};
const colr=d=>CCOL[d.cat]||["#9aa3d6","154,163,214"];
const BARS={首选:4,推荐:3,低优先:1,冲突:2};
const sig=v=>`<span class="sig s${BARS[v]||1} g-${v}" aria-hidden="true"><i></i><i></i><i></i><i></i></span>`;
const BMO='<svg viewBox="0 0 14 18" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M2 2h10v14l-5-3.6L2 16z"/></svg>';
const BMF='<svg viewBox="0 0 14 18" fill="currentColor" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M2 2h10v14l-5-3.6L2 16z"/></svg>';
const CHEV='<svg class="chev" viewBox="0 0 12 8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M1.5 1.5 6 6l4.5-4.5"/></svg>';
function chips(){cats.innerHTML=CATS.map(([v,l])=>{const c=CCOL[v]||["#cdd3ff","205,211,255"];return `<button class="pill ${S.cat===v?"on":""}" style="--c:${c[0]};--cr:${c[1]}" data-cat="${v}"><i class="dot"></i>${l}<span class="cn">${nWith({cat:v})}</span></button>`}).join("");
 days.innerHTML=`<button class="dpill ${S.day===null?"on":""}" data-day=""><b>全部</b><i>10 天</i><span class="cn">${nWith({day:null})}</span></button>`+SD.map((d,i)=>{const n=nWith({day:i});return `<button class="dpill ${S.day===i?"on":""} ${n?"":"z"}" data-day="${i}"><b>周${d}</b><i>${DATES[i]}</i><span class="cn">${n}</span></button>`}).join("")}
function card(d,showDate,i){const c=colr(d),f=favs.has(d.id),tm=timeText(d),more=d.days.length>1?`<span class="tg2">另有 ${d.days.length-1} 天</span>`:"";
 return `<div class="card v-${d.verdict} ${open.has(d.id)?"open":""}" id="ev-${d.id}" data-id="${d.id}" style="--c:${c[0]};--cr:${c[1]};--i:${Math.min(i,14)}"><div class="c1"><span class="cat">${esc(catName(d.cat))}</span>${(showDate||!d.days.length)?`<span class="dt">${esc(dateText(d))}</span>`:""}${tm?`<span class="tm">${esc(tm)}</span>`:""}${more}${flagsHtml(d)}<span class="rt">${f?`<span class="bm">${BMF}</span>`:""}${sig(d.verdict)}<span class="badge ${d.verdict}">${d.verdict}</span></span></div>
<h3 class="title">${esc(d.title)}</h3><div class="meta">${esc(d.place.split("，")[0])}<i>·</i>${esc(d.priceText.split("，")[0])}</div>${CHEV}${detHtml(d)}</div>`}
function gh(x,rank,top){const n=x.items.length;if(rank)return `<div class="gh"><b>${x.k}</b><em>${n} 项</em></div>`;
 return x.k<9?`<div class="gh"><b>${DAYS[x.k]}</b><span>${DATES[x.k]}</span><em>${n} 项</em>${top?`<u>首选 ${top}</u>`:""}</div>`:`<div class="gh"><b>更晚的活动</b><em>${n} 项</em>${top?`<u>首选 ${top}</u>`:""}</div>`}
function deckCard(d){const c=colr(d),f=favs.has(d.id);
 return `<div class="dk card-like v-${d.verdict}" id="dkc" style="--c:${c[0]};--cr:${c[1]}"><div class="c1"><span class="cat">${esc(catName(d.cat))}</span><span class="dt">${esc(d.days.length?"周"+SD[d.days[0]]+" "+DATES[d.days[0]]:(d.dateText||"时间未注明"))}</span>${d.start?`<span class="tm">${t12(d.start)}</span>`:""}<span class="rt">${f?`<span class="bm">${BMF}</span>`:""}${sig(d.verdict)}<span class="badge ${d.verdict}">${d.verdict}</span></span></div>
<h3>${esc(d.title)}</h3><div class="meta">${esc(d.place)}<i>·</i>${esc(d.priceText)}</div>${d.level!=="—"?`<div class="lv">${esc(d.level)}</div>`:""}<p class="desc">${esc(d.desc)}</p></div>`}
function endCard(P){return `<div class="dk endc"><svg viewBox="0 0 100 100" width="96" height="96" fill="none" stroke="currentColor" stroke-width="2"><circle cx="50" cy="50" r="46" opacity=".5"/><circle cx="50" cy="50" r="30" opacity=".5"/><circle cx="50" cy="50" r="14" opacity=".5"/><path d="M50 50 86 22" stroke-width="3"/></svg><h3>${P.length?"这组看完啦":"没有可翻的卡"}</h3><p>已收藏 ${favs.size} 个活动</p>${P.length?'<button class="again" data-dk="again" type="button">再扫一遍</button>':""}<button class="again alt" data-dk="favs" type="button">只看我收藏的</button></div>`}
function emptyHtml(){return `<div class="empty"><svg viewBox="0 0 100 100" width="84" height="84" fill="none" stroke="currentColor" stroke-width="2"><circle cx="50" cy="50" r="46" opacity=".45"/><circle cx="50" cy="50" r="30" opacity=".45"/><circle cx="50" cy="50" r="14" opacity=".45"/></svg><div>${S.cat==="K-pop 演唱会"?"本周暂无演唱会":"没有符合条件的活动"}</div></div>`}
/* radar header: one blip per event, angle = day, distance = priority; blips dim when filtered out */
const hs=s=>{let h=2166136261;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)}return(h>>>0)/4294967295};
function init(){const L=DATA.filter(shown);let h="";
 L.forEach(d=>{const di=d.days.length?d.days[0]+(d.start?(+d.start.slice(0,2)/24):0.5):hs(d.id+"a")*10,th=(di/10)*360,rr={首选:[.2,.42],推荐:[.48,.7],低优先:[.74,.92],冲突:[.5,.8]}[d.verdict]||[.5,.9],r=rr[0]+(rr[1]-rr[0])*hs(d.id+"r"),a=th*Math.PI/180,c=colr(d);
  h+=`<i class="bl ${d.verdict==="首选"?"big":""}" data-bid="${d.id}" style="left:${(50+r*48*Math.sin(a)).toFixed(1)}%;top:${(50-r*48*Math.cos(a)).toFixed(1)}%;--c:${c[0]};animation-delay:${(th/360*6).toFixed(2)}s"></i>`});
 blips.innerHTML=h;
 blips.onclick=e=>{const b=e.target.closest(".bl");if(!b||b.classList.contains("off"))return;const el=document.getElementById("ev-"+b.dataset.bid);if(!el)return;dm=false;open.add(b.dataset.bid);render();document.getElementById("ev-"+b.dataset.bid).scrollIntoView({block:"center",behavior:"smooth"})}}
function after(it,P){const ids=new Set(it.map(d=>d.id));blips.querySelectorAll(".bl").forEach(b=>b.classList.toggle("off",!ids.has(b.dataset.bid)));
 const L=DATA.filter(shown);stat.innerHTML=`<span><b>${L.length}</b> 个信号</span><span class="hot"><b>${L.filter(d=>d.verdict==="首选").length}</b> 首选</span><span class="hit"><b>${it.length}</b> 当前显示</span>`}
