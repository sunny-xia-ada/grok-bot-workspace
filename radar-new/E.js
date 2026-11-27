/* ===== Design E: Swiss editorial, one accent ===== */
const BMO='<svg viewBox="0 0 14 18" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="miter"><path d="M2 2h10v14l-5-3.6L2 16z"/></svg>';
const BMF='<svg viewBox="0 0 14 18" fill="currentColor" stroke="currentColor" stroke-width="2" stroke-linejoin="miter"><path d="M2 2h10v14l-5-3.6L2 16z"/></svg>';
const PLUS='<svg class="chev" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M7 1v12M1 7h12"/></svg>';
const CHEV=PLUS;
function chips(){cats.innerHTML=CATS.map(([v,l])=>`<button class="pill ${S.cat===v?"on":""}" data-cat="${v}">${l}<sup>${nWith({cat:v})}</sup></button>`).join("");
 days.innerHTML=`<button class="dc all ${S.day===null?"on":""}" data-day=""><b> All </b><i>${nWith({day:null})}</i></button>`+SD.map((d,i)=>{const n=nWith({day:i});return `<button class="dc ${S.day===i?"on":""} ${n?"":"z"}" data-day="${i}"><b>${DATES[i].split("/")[1]}</b><u> week${d}</u><i>${n}</i></button>`}).join("")}
function timeCol(d,showDate){const tm=d.start?t12(d.start).split(" "):null,dd=(showDate||!d.days.length)?dateText(d):"";
 return `<div class="tmc">${dd?`<em>${esc(dd)}</em>`:""}${tm?`<b>${tm[0]}</b><u>${tm[1]}</u>`:(d.time&&d.time.length<=16?`<u class="tl">${esc(d.time)}</u>`:"")}</div>`}
function card(d,showDate,i){const f=favs.has(d.id);
 return `<div class="card v-${d.verdict} ${open.has(d.id)?"open":""}" id="ev-${d.id}" data-id="${d.id}" style="--i:${Math.min(i,14)}"><div class="rw">${timeCol(d,showDate)}<div class="ct"><div class="c1"><span class="cat">${esc(catName(d.cat))}</span>${flagsHtml(d)}<span class="rt">${f?`<span class="bm">${BMF}</span>`:""}<span class="badge ${d.verdict}">${d.verdict}</span></span></div><h3 class="title">${esc(d.title)}</h3><div class="meta">${esc(d.place.split(", ")[0])}<i>/</i>${esc(d.priceText.split(", ")[0])}</div></div>${PLUS}</div>${detHtml(d)}</div>`}
function gh(x,rank,top){const n=x.items.length,tp=top?`<u> Top pick ${top}</u>`:"";
 if(rank)return `<div class="gh r"><b>${x.k}</b><em>${n}  items </em></div>`;
 if(x.k>=9)return `<div class="gh"><b class="lt"> slightly  after </b><span><i> date TBD </i></span>${tp}<em>${n}  items </em></div>`;
 return `<div class="gh"><b>${DATES[x.k].split("/")[1].padStart(2,"0")}</b><span><i>${DAYS[x.k]}</i><i>${DATES[x.k].split("/")[0]} </i></span>${tp}<em>${n}  items </em></div>`}
function deckCard(d){const f=favs.has(d.id),tm=d.start?t12(d.start).split(" "):null;
 return `<div class="dk card open v-${d.verdict}" id="dkc"><div class="dkt">${tm?`<b>${tm[0]}</b><u>${tm[1]}</u>`:""}<span>${esc(d.days.length?"week"+SD[d.days[0]]+" "+DATES[d.days[0]]:(d.dateText||" Time not listed"))}</span><span class="rt">${f?`<span class="bm">${BMF}</span>`:""}<span class="badge ${d.verdict}">${d.verdict}</span></span></div><h3 class="title">${esc(d.title)}</h3><div class="meta">${esc(d.place)}<i>/</i>${esc(d.priceText)}</div>${d.level!=="—"?`<div class="lv">${esc(d.level)}</div>`:""}<p class="desc">${esc(d.desc)}</p></div>`}
function endCard(P){return `<div class="dk endc"><h3>${P.length?" That’s all for this group":" no cards left to flip"}</h3><p> Saved ${favs.size}   events </p>${P.length?'<button class="again" data-dk="again" type="button"> go through them again </button>':""}<button class="again alt" data-dk="favs" type="button"> only see my saved </button></div>`}
function emptyHtml(){return `<div class="empty">${S.cat===" K-pop concert"?" this week none yet concert":" nothing matches the filters events"}</div>`}
function after(it){bn.textContent=it.length;bt.textContent=S.sk||S.cat||S.day!==null||S.q||S.area||S.mp!==""||S.hc||S.fo?" matches filter":" All events"}
