/* ===== Design B: ticket stub / gig poster ===== */
const CCOL={" Dance class":"#d8312a"," AI event":"#1f4fd1"," Seasonal event":"#a96800"," K-pop concert":"#0f8a5f"};
const colr=d=>CCOL[d.cat]||"#6d6455";
const BMO='<svg viewBox="0 0 14 18" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M2 2h10v14l-5-3.6L2 16z"/></svg>';
const BMF='<svg viewBox="0 0 14 18" fill="currentColor" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M2 2h10v14l-5-3.6L2 16z"/></svg>';
const CHEV='<svg class="chev" viewBox="0 0 12 8" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M1.5 1.5 6 6l4.5-4.5"/></svg>';
function chips(){cats.innerHTML=CATS.map(([v,l])=>`<button class="pill ${S.cat===v?"on":""}" style="--c:${CCOL[v]||"#1d1a16"}" data-cat="${v}">${l}<sup>${nWith({cat:v})}</sup></button>`).join("");
 days.innerHTML=`<button class="dpill all ${S.day===null?"on":""}" data-day=""><u> All </u><b>10</b><i>${nWith({day:null})}  event </i></button>`+SD.map((d,i)=>{const n=nWith({day:i});return `<button class="dpill ${S.day===i?"on":""} ${n?"":"z"}" data-day="${i}"><u> week${d}</u><b>${DATES[i].split("/")[1]}</b><i>${n}  event </i></button>`}).join("")}
function stubParts(d){if(d.days.length){const i=whenIdx(d),a=DATES[i].split("/");return["week"+SD[i],a[1],a[0]+" ",d.days.length>1?"+"+(d.days.length-1)+"  days":""]}
 const t=d.dateText||"",m=/(\d+)\/(\d+)/.exec(t),w=/ week [ one  two  three  four  five  six  ]/.exec(t);
 if(m)return[w?w[0]:"",m[2],m[1]+" ",/–|, /.test(t)?" many  event":(/on/.test(t)?" on":"")];return["","—"," TBD",""]}
const stubHtml=d=>{const [w,n,m,x]=stubParts(d);return `<div class="stub"><span class="wd">${w||"&nbsp;"}</span><span class="dn">${n}</span><span class="mo">${m}</span>${x?`<span class="xx">${x}</span>`:""}</div>`};
const verdictEl=d=>d.verdict===" Top pick"?`<span class="badge Top pick stamp"> Top pick </span>`:`<span class="badge ${d.verdict}">${d.verdict}</span>`;
function card(d,showDate,i){const f=favs.has(d.id),tm=timeText(d);
 return `<div class="card v-${d.verdict} ${open.has(d.id)?"open":""}" id="ev-${d.id}" data-id="${d.id}" style="--c:${colr(d)};--i:${Math.min(i,14)}"><i class="nt t"></i><i class="nt b"></i>
<div class="tk">${stubHtml(d)}<div class="mn"><div class="c1"><span class="cat">${esc(catName(d.cat))}</span>${tm?`<span class="tm">${esc(tm)}</span>`:""}${flagsHtml(d)}<span class="rt">${f?`<span class="bm">${BMF}</span>`:""}${verdictEl(d)}</span></div>
<h3 class="title">${esc(d.title)}</h3><div class="meta">${esc(d.place.split(", ")[0])}<i>/</i>${esc(d.priceText.split(", ")[0])}</div></div>${CHEV}</div>${detHtml(d)}</div>`}
function gh(x,rank,top){const n=x.items.length,tp=top?`<u> Top pick ${top}</u>`:"";
 if(rank)return `<div class="gh"><b>${x.k}</b><i></i><em>${n}  event </em></div>`;
 return x.k<9?`<div class="gh"><b>${DAYS[x.k]}</b><span>${DATES[x.k]}</span><i></i>${tp}<em>${n}  event </em></div>`:`<div class="gh"><b> a later events </b><i></i>${tp}<em>${n}  event </em></div>`}
function deckCard(d){const f=favs.has(d.id);
 return `<div class="dk card v-${d.verdict} open" id="dkc" style="--c:${colr(d)}"><i class="nt t"></i><i class="nt b"></i><div class="tk">${stubHtml(d)}<div class="mn"><div class="c1"><span class="cat">${esc(catName(d.cat))}</span>${d.start?`<span class="tm">${t12(d.start)}</span>`:""}<span class="rt">${f?`<span class="bm">${BMF}</span>`:""}${verdictEl(d)}</span></div><h3 class="title">${esc(d.title)}</h3><div class="meta">${esc(d.place)}<i>/</i>${esc(d.priceText)}</div></div></div>
<div class="det" style="display:block">${d.level!=="—"?`<div class="lv">${esc(d.level)}</div>`:""}<p class="desc">${esc(d.desc)}</p></div></div>`}
function endCard(P){return `<div class="dk endc"><span class="stamp big">${P.length?" see  done":" empty"}</span><h3>${P.length?" That’s all for this group":" no cards left to flip"}</h3><p> Saved ${favs.size}   events </p>${P.length?'<button class="again" data-dk="again" type="button"> go through them again </button>':""}<button class="again alt" data-dk="favs" type="button"> only see my saved </button></div>`}
function emptyHtml(){return `<div class="empty"><span class="stamp big"> empty event </span><div>${S.cat===" K-pop concert"?" this week none yet concert":" nothing matches the filters events"}</div></div>`}
