/* ===== Design C: idol album / photocards ===== */
const CG={" Dance class":["#ff4fb3","#8a5cff"]," AI event":["#1fb6ff","#5b6cff"]," Seasonal event":["#ff9a3c","#ff4f87"]," K-pop concert":["#9b5cff","#ff4fd0"]};
const grad=d=>CG[d.cat]||["#8a8fb8","#a9a0d0"];
const SPK='<svg class="spk" viewBox="0 0 24 24" fill="currentColor"><path d="M12 1.5c.7 5.2 3.3 8.8 10.5 10.5-7.2 1.7-9.8 5.3-10.5 10.5C11.3 17.3 8.7 13.7 1.5 12 8.7 10.3 11.3 6.7 12 1.5z"/></svg>';
const BMO='<svg viewBox="0 0 14 18" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M2 2h10v14l-5-3.6L2 16z"/></svg>';
const BMF='<svg viewBox="0 0 14 18" fill="currentColor" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M2 2h10v14l-5-3.6L2 16z"/></svg>';
const CHEV='<svg class="chev" viewBox="0 0 12 8" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M1.5 1.5 6 6l4.5-4.5"/></svg>';
const gv=d=>{const g=grad(d);return `--g1:${g[0]};--g2:${g[1]}`};
const badgeC=d=>`<span class="badge ${d.verdict}">${d.verdict===" Top pick"?SPK:""}${d.verdict}</span>`;
function chips(){cats.innerHTML=CATS.map(([v,l])=>{const g=CG[v]||["#8a5cff","#ff4fb3"];return `<button class="pill ${S.cat===v?"on":""}" style="--g1:${g[0]};--g2:${g[1]}" data-cat="${v}"><i class="dot"></i>${l}<span class="cn">${nWith({cat:v})}</span></button>`}).join("");
 days.innerHTML=`<button class="dpill ${S.day===null?"on":""}" data-day=""><b> All </b><i>10  days </i><span class="cn">${nWith({day:null})}</span></button>`+SD.map((d,i)=>{const n=nWith({day:i});return `<button class="dpill ${S.day===i?"on":""} ${n?"":"z"}" data-day="${i}"><b> week${d}</b><i>${DATES[i]}</i><span class="cn">${n}</span></button>`}).join("")}
function card(d,showDate,i){const f=favs.has(d.id),tm=timeText(d);
 return `<div class="card v-${d.verdict} ${open.has(d.id)?"open":""}" id="ev-${d.id}" data-id="${d.id}" style="${gv(d)};--i:${Math.min(i,14)}"><div class="band"><span class="cat">${esc(catName(d.cat))}</span>${(showDate||!d.days.length)?`<span class="dt">${esc(dateText(d))}</span>`:""}${tm?`<span class="tm">${esc(tm)}</span>`:""}<span class="rt">${f?`<span class="bm">${BMF}</span>`:""}${badgeC(d)}</span></div>
<div class="bd"><h3 class="title">${esc(d.title)}</h3><div class="meta">${esc(d.place.split(", ")[0])}<i> · </i>${esc(d.priceText.split(", ")[0])}</div>${flagsHtml(d)?`<div class="fg1">${flagsHtml(d)}</div>`:""}${CHEV}</div>${detHtml(d)}${d.verdict===" Top pick"?'<i class="foil"></i>':""}</div>`}
function gh(x,rank,top){const n=x.items.length,tp=top?`<u>${SPK} Top pick ${top}</u>`:"";
 if(rank)return `<div class="gh"><b>${x.k}</b><em>${n}  items </em></div>`;
 return x.k<9?`<div class="gh"><b>${DATES[x.k]}</b><span>${DAYS[x.k]}</span><em>${n}  items </em>${tp}</div>`:`<div class="gh"><b> more  evening </b><span> slightly  after   events </span><em>${n}  items </em>${tp}</div>`}
function deckCard(d){const f=favs.has(d.id);
 return `<div class="dk card open v-${d.verdict}" id="dkc" style="${gv(d)}"><div class="band"><span class="cat">${esc(catName(d.cat))}</span><span class="dt">${esc(d.days.length?"week"+SD[d.days[0]]+" "+DATES[d.days[0]]:(d.dateText||" Time not listed"))}</span>${d.start?`<span class="tm">${t12(d.start)}</span>`:""}<span class="rt">${f?`<span class="bm">${BMF}</span>`:""}${badgeC(d)}</span></div>
<div class="bd"><h3 class="title">${esc(d.title)}</h3><div class="meta">${esc(d.place)}<i> · </i>${esc(d.priceText)}</div>${d.level!=="—"?`<div class="lv">${esc(d.level)}</div>`:""}<p class="desc">${esc(d.desc)}</p></div>${d.verdict===" Top pick"?'<i class="foil"></i>':""}</div>`}
function endCard(P){return `<div class="dk endc"><svg viewBox="0 0 60 60" width="64" height="64" fill="currentColor" class="spk" style="color:#ff4fb3"><path d="M30 3c1.6 13 8 22 27 27-19 5-25.400 14-27 27C28.400 44 22 35 3 30 22 25 28.400 16 30 3z"/></svg><h3>${P.length?" That’s all for this group":" no cards left to flip"}</h3><p> Saved ${favs.size}   events </p>${P.length?'<button class="again" data-dk="again" type="button"> go through them again </button>':""}<button class="again alt" data-dk="favs" type="button"> only see my saved </button></div>`}
function emptyHtml(){return `<div class="empty">${SPK}<div>${S.cat===" K-pop concert"?" this week none yet concert":" nothing matches the filters events"}</div></div>`}
