/* ===== Design B: ticket stub / gig poster ===== */
const CCOL={"舞蹈课":"#d8312a","AI 活动":"#1f4fd1","当季活动":"#a96800","K-pop 演唱会":"#0f8a5f"};
const colr=d=>CCOL[d.cat]||"#6d6455";
const BMO='<svg viewBox="0 0 14 18" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M2 2h10v14l-5-3.6L2 16z"/></svg>';
const BMF='<svg viewBox="0 0 14 18" fill="currentColor" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M2 2h10v14l-5-3.6L2 16z"/></svg>';
const CHEV='<svg class="chev" viewBox="0 0 12 8" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M1.5 1.5 6 6l4.5-4.5"/></svg>';
function chips(){cats.innerHTML=CATS.map(([v,l])=>`<button class="pill ${S.cat===v?"on":""}" style="--c:${CCOL[v]||"#1d1a16"}" data-cat="${v}">${l}<sup>${nWith({cat:v})}</sup></button>`).join("");
 days.innerHTML=`<button class="dpill all ${S.day===null?"on":""}" data-day=""><u>全部</u><b>10</b><i>${nWith({day:null})} 场</i></button>`+SD.map((d,i)=>{const n=nWith({day:i});return `<button class="dpill ${S.day===i?"on":""} ${n?"":"z"}" data-day="${i}"><u>周${d}</u><b>${DATES[i].split("/")[1]}</b><i>${n} 场</i></button>`}).join("")}
function stubParts(d){if(d.days.length){const i=whenIdx(d),a=DATES[i].split("/");return["周"+SD[i],a[1],a[0]+"月",d.days.length>1?"+"+(d.days.length-1)+" 天":""]}
 const t=d.dateText||"",m=/(\d+)\/(\d+)/.exec(t),w=/周[一二三四五六日]/.exec(t);
 if(m)return[w?w[0]:"",m[2],m[1]+"月",/–|、/.test(t)?"多场":(/起/.test(t)?"起":"")];return["","—","待定",""]}
const stubHtml=d=>{const [w,n,m,x]=stubParts(d);return `<div class="stub"><span class="wd">${w||"&nbsp;"}</span><span class="dn">${n}</span><span class="mo">${m}</span>${x?`<span class="xx">${x}</span>`:""}</div>`};
const verdictEl=d=>d.verdict==="首选"?`<span class="badge 首选 stamp">首选</span>`:`<span class="badge ${d.verdict}">${d.verdict}</span>`;
function card(d,showDate,i){const f=favs.has(d.id),tm=timeText(d);
 return `<div class="card v-${d.verdict} ${open.has(d.id)?"open":""}" id="ev-${d.id}" data-id="${d.id}" style="--c:${colr(d)};--i:${Math.min(i,14)}"><i class="nt t"></i><i class="nt b"></i>
<div class="tk">${stubHtml(d)}<div class="mn"><div class="c1"><span class="cat">${esc(catName(d.cat))}</span>${tm?`<span class="tm">${esc(tm)}</span>`:""}${flagsHtml(d)}<span class="rt">${f?`<span class="bm">${BMF}</span>`:""}${verdictEl(d)}</span></div>
<h3 class="title">${esc(d.title)}</h3><div class="meta">${esc(d.place.split("，")[0])}<i>/</i>${esc(d.priceText.split("，")[0])}</div></div>${CHEV}</div>${detHtml(d)}</div>`}
function gh(x,rank,top){const n=x.items.length,tp=top?`<u>首选 ${top}</u>`:"";
 if(rank)return `<div class="gh"><b>${x.k}</b><i></i><em>${n} 场</em></div>`;
 return x.k<9?`<div class="gh"><b>${DAYS[x.k]}</b><span>${DATES[x.k]}</span><i></i>${tp}<em>${n} 场</em></div>`:`<div class="gh"><b>更晚的活动</b><i></i>${tp}<em>${n} 场</em></div>`}
function deckCard(d){const f=favs.has(d.id);
 return `<div class="dk card v-${d.verdict} open" id="dkc" style="--c:${colr(d)}"><i class="nt t"></i><i class="nt b"></i><div class="tk">${stubHtml(d)}<div class="mn"><div class="c1"><span class="cat">${esc(catName(d.cat))}</span>${d.start?`<span class="tm">${t12(d.start)}</span>`:""}<span class="rt">${f?`<span class="bm">${BMF}</span>`:""}${verdictEl(d)}</span></div><h3 class="title">${esc(d.title)}</h3><div class="meta">${esc(d.place)}<i>/</i>${esc(d.priceText)}</div></div></div>
<div class="det" style="display:block">${d.level!=="—"?`<div class="lv">${esc(d.level)}</div>`:""}<p class="desc">${esc(d.desc)}</p></div></div>`}
function endCard(P){return `<div class="dk endc"><span class="stamp big">${P.length?"看完":"空"}</span><h3>${P.length?"这组看完啦":"没有可翻的卡"}</h3><p>已收藏 ${favs.size} 个活动</p>${P.length?'<button class="again" data-dk="again" type="button">再翻一遍</button>':""}<button class="again alt" data-dk="favs" type="button">只看我收藏的</button></div>`}
function emptyHtml(){return `<div class="empty"><span class="stamp big">空场</span><div>${S.cat==="K-pop 演唱会"?"本周暂无演唱会":"没有符合条件的活动"}</div></div>`}
