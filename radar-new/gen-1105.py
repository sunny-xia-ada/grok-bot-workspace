import json,re
P='/workspace/seattle-events/index.html'
s=open(P,encoding='utf-8').read()
i=s.find('const DATA=')+11;j=s.find('];',i)+1
old={e['id']:e for e in json.loads(s[i:j])}
TINA="Tina's Dance Studios，655 156th Ave SE, Bellevue";TS="https://app.tinasdancestudios.com/schedule"
CD="https://www.coffeedance.org/book-online";CDP="Coffee Dance，12021 Northup Way Ste 202, Bellevue"
PR="PopRox Dance Studio Capitol Hill，1429 12th Ave, Seattle（Studio Biggie）"
TP="价格页面没写，常规用课卡"
def E(**k):
    k.setdefault('area','Eastside');k.setdefault('price',None);k.setdefault('level','—');return k
def O(id,**k):
    e=dict(old[id]);e.update(k);return e
D=[
# ---- dance ----
E(id="tina-thu5",cat="舞蹈课",title="Intermediate Power Jazz（Tina's 固定课）",days=[0],start="19:00",time="7:00–8:30 PM",place=TINA,priceText=TP,level="JAZZ｜Ella",verdict="首选",booked=True,desc="你的周四 7:00 Jazz 固定课，Outlook 日历里已经有这节，已订。同晚 Coffee Dance 7:10 的课和它撞。",src=TS),
E(id="tina-fri6",cat="舞蹈课",title="Old School Hiphop - Beginner Plus（Tina's 固定课）",days=[1],start="18:00",time="6:00–7:30 PM",place=TINA,priceText=TP,level="HIPHOP｜Akai",verdict="推荐",booked=True,desc="周五 6:00 的固定课，日历里已经有，已订。Beginner Plus 对你偏轻松，当作打基础。下课直接接 7:30 Lexi 的编舞课。",src=TS),
E(id="tina-lexi",cat="舞蹈课",title="Choreography by Lexi（Tina's）",days=[1],start="19:30",time="7:30–9:00 PM",place=TINA,priceText=TP,level="级别未注明｜Lexi",verdict="推荐",booked=True,desc="这周五新加的一节编舞课，排在你 6:00 固定课后面，你日历里已经订了，可以连上 3 小时。官网没写风格、级别和歌，去之前可以问一下。",src=TS),
E(id="tina-sat",cat="舞蹈课",title="Intermediate Choreography★★（Tina's 固定课）",days=[2],start="17:00",time="5:00–6:30 PM",place=TINA,priceText=TP,level="HIPHOP｜Darina",verdict="首选",desc="你的周六 5:00 固定课，官网课表上 11/7 有这节。Outlook 日历里还没有，可能还没报名，所以不标「已订」。",src=TS),
E(id="tina-sun-kpop",cat="舞蹈课",title="Kpop - Tambourine by Eve（Tina's）",days=[3],start="16:30",time="4:30–6:00 PM",place=TINA,priceText=TP,level="KPOP｜级别未注明｜Zonya",verdict="首选",booked=True,desc="这几天 Tina's 唯一一节 K-pop，你日历里已经订了。官网没标级别和风格。同一时段 PopRox 的 Vogue 工作坊和它撞。",src=TS),
E(id="cd-thu5-hearts",cat="舞蹈课",title="K-pop: Iconic Heart-Hearts2hearts（Coffee Dance）",days=[0],start="19:10",time="7:10–8:40 PM",place=CDP,price=23,priceText="$23",level="Level 1–2、Chorus｜Isha",verdict="低优先",clash=True,desc="女团歌，Level 1–2，对你偏简单。和你已订的 Intermediate Power Jazz（周四 7:00）完全重叠。",src=CD),
E(id="cd-fri6-hush",cat="舞蹈课",title="K-pop: Hush-XLOV（Coffee Dance）",days=[1],start="19:30",time="7:30–9:00 PM",place=CDP,price=23,priceText="$23",level="Level 1–2、Chorus｜Taylor",verdict="低优先",clash=True,desc="Level 1–2，偏简单。和你已订的 Choreography by Lexi（周五 7:30）同一时间，算冲突。",src=CD),
E(id="cd-mon9-young",cat="舞蹈课",title="Pop: Young and Dumb-GirlSet（Coffee Dance）",days=[4],start="19:45",time="7:45–9:15 PM",place=CDP,price=23,priceText="$23",level="Level 1、Chorus｜Dio",verdict="低优先",desc="Level 1 的女团 pop，对你偏简单，不是男 solo groove 路线。周一晚没有冲突，想多跳一节可以考虑。",src=CD),
E(id="cd-tue10-canada",cat="舞蹈课",title="Jazz Funk: Canada Dry-Troye Sivan（Coffee Dance）",days=[5],start="19:10",time="7:10–8:40 PM",place=CDP,price=23,priceText="$23",level="Level 1–2｜Jennie",verdict="首选",desc="Troye Sivan 的《Canada Dry》，男歌手 solo、groove 路线，Eastside。级别 Level 1–2，对你偏轻松，当作练质感。和同晚的 AI Agents Seattle、New Tech Seattle 时间重叠，二选一。",src=CD),
E(id="tina-guofeng",cat="舞蹈课",title="国风爵士（Tina's）",days=[5],start="18:30",time="6:30–8:00 PM",place=TINA,priceText=TP,level="JAZZ｜Akai",verdict="低优先",desc="中国风爵士，级别没标，不是 K-pop 路线。和同晚 7:10 Coffee Dance 的《Canada Dry》时间重叠，要选 Canada Dry 的话这节略过。",src=TS),
E(id="cd-wed11-bubblegum",cat="舞蹈课",title="Jazzfunk: Bubblegum-mulan（Coffee Dance）",days=[6],start="19:45",time="7:45–9:15 PM",place=CDP,price=23,priceText="$23",level="Level 1｜yy",verdict="低优先",desc="Level 1 的 Jazz Funk，对你偏简单。周三晚没有冲突，可以当轻松练习。",src=CD),
E(id="tina-thu12",cat="舞蹈课",title="Intermediate Power Jazz（Tina's 固定课）",days=[7],start="19:00",time="7:00–8:30 PM",place=TINA,priceText=TP,level="JAZZ｜Ella",verdict="首选",desc="下周四的 Jazz 固定课，官网课表上有。Outlook 日历里还没有 11/12 这节，可能还没报名，所以不标「已订」。",src=TS),
E(id="cd-thu12-energy",cat="舞蹈课",title="Kpop: ENERGY-UNCHILD（Coffee Dance）",days=[7],start="19:10",time="7:10–8:40 PM",place=CDP,price=23,priceText="$23",level="Level 2、Chorus｜Mia",verdict="低优先",clash=True,desc="Level 2 的 K-pop，难度合适，但和你周四 7:00 的 Tina's Jazz 固定课完全重叠。",src=CD),
E(id="tina-fri13",cat="舞蹈课",title="Old School Hiphop - Beginner Plus（Tina's 固定课）",days=[8],start="18:00",time="6:00–7:30 PM",place=TINA,priceText=TP,level="HIPHOP｜Akai",verdict="推荐",desc="下周五 6:00 的固定课，官网课表上有。日历里还没有 11/13 这节，所以不标「已订」。",src=TS),
E(id="cd-fri13-ispy",cat="舞蹈课",title="Kpop: I SPY-NCT WISH（Coffee Dance）",days=[8],start="19:30",time="7:30–9:00 PM",place=CDP,price=23,priceText="$23",level="Level 2、Ending Chorus｜Jae",verdict="推荐",clash=True,desc="男团 NCT WISH 的歌，Level 2，学最后一段副歌，是本期 Coffee Dance 最对你口味的一节。可惜 Tina's 周五 6:00 的课 7:30 才下课，赶不过去，算冲突；要去就得放掉那节固定课。",src=CD),
O('pr-ws-delmar',days=[2],desc="同一晚的 Beginner 场，歌是 Ozuna、Doja Cat 的《Del Mar》，对你偏简单。6:00 开课，和 Tina's 周六 5:00–6:30 的固定课重叠，Bellevue 过去也赶不上。"),
O('pr-ws-justus',days=[2]),
O('pr-ws-vogue',days=[3],clash=True,desc="老师 Hiero Saunders 带的 Vogue Femme 入门工作坊（hands、catwalk、duckwalk、spins & dips、floorwork），风格不是 K-pop 或 groove，建议带护膝。和你已订的 Kpop - Tambourine by Eve（周日 4:30–6:00，Bellevue）时间重叠。"),
O('pr-ws-line',days=[3],desc="老师 Nat Robine 教《Cotton Eye Joe》《Footloose》这类经典排舞，轻松好玩。偏休闲，和你的 K-pop／groove 路线不太搭；7:00 开始，Tambourine 6:00 下课后开过去来得及。"),
O('pr-ws-chanel'),
O('pr-ws-circus'),
E(id="pr-ws-easy",cat="舞蹈课",title="Stray Kids Night! “Easy”（PopRox 大师课）",days=[],dateText="11/22 周日",time="8:30–9:30 PM",place=PR,area="Seattle",price=22,priceText="$22 或 1 个课时（credit）",level="Intermediate + Advanced｜K-Pop｜Luna Kwan｜16+",verdict="推荐",desc="Stray Kids《Easy》的 Int + Adv 工作坊（学 2:36–3:04 那段），节奏快、动作细，男团力量感路线，很对你口味。同晚 7:00 有 Beginner 场。周日晚和 Tina's 固定课不冲突。时间在本期之外，先预告。",src="https://momence.com/l/ymhqw2j4"),
O('pr-ws-2on'),
O('pr-prog-fire'),
# ---- AI ----
O('ai4life',days=[1],desc="你的 Outlook 日历里有这个线上月度分享（周五 11:30 AM–1:00 PM 太平洋时间），所以标为已订。具体议程日历里没写，我没有核对主办方页面。"),
O('devfest',days=[2]),
O('overales',days=[4]),
O('agents1110',days=[5],desc="每月一次的 agent 主题 meetup：Arize AI 的 Jim Bennett 讲 observability + evals + coding agent 自动提 PR 修 bug 的闭环，两位 Amazon 讲者讲数据团队怎么转向 agentic AI。要主办方批准。在 Capitol Hill，和同晚 Coffee Dance 的《Canada Dry》重叠，二选一。"),
E(id="newtech",cat="AI 活动",title="New Tech Seattle November 2026 Meetup",days=[5],start="17:30",time="5:30–7:45 PM（之后有 afterparty）",place="The Collective，400 Dexter Ave N Ste 100, Seattle",area="Seattle",price=20,priceText="提前买 $20，当天 $27",level="8 分钟创始人分享｜含 AI 工作流产品",verdict="低优先",desc="西北区最大的科技社群月会，block party 式社交，三位创始人短讲，只有一位讲 AI。偏综合社交，AI 含量不如同晚的 AI Agents Seattle，也和《Canada Dry》重叠。",src="https://luma.com/mz9vzii6"),
E(id="designai",cat="AI 活动",title="Vol 5: Designing with AI（Frontier Creatives）",days=[6],start="17:00",time="5:00–7:00 PM",place="Pioneer Square Labs，240 2nd Ave S #300, Seattle",area="Seattle",priceText="未注明（有免费餐饮）",level="设计师怎么用 AI｜Amazon 原型设计师等",verdict="推荐",desc="设计师分享真实的 AI 工作流程，包括还不好用的部分，几场短讲加很多社交时间。今年最后一场，前几场都满了，想去尽早报名。周三晚没有冲突。",src="https://luma.com/1gi3af7k"),
O('dremio',days=[7],dateText=None,desc="Eastside 的 AI 数据架构 meetup：Iceberg 现状和用 PuppyGraph 给 agent 建本体图，一小时演讲加一小时社交。6:30 结束，从 Bellevue Square 开到 Tina's 赶 7:00 的 Jazz 课有点紧但可行；4 点开始，上班的话要提前走。"),
E(id="identity",cat="AI 活动",title="Identity, AI & Cybersecurity: Securing the Enterprise in an Agentic World",days=[7],start="16:30",time="4:30–8:00 PM",place="Bellevue City Hall，450 110th Ave NE, Bellevue",priceText="未注明（第三方列表写免费）",level="AI agent 时代的身份与安全｜Microsoft 讲者",verdict="低优先",clash=True,desc="Microsoft 安全团队讲 AI 时代的身份认证、无密码登录和 agent 带来的安全问题，Eastside。偏安全方向，演讲 5:30–7:00，和你周四 7:00 的 Tina's Jazz 固定课重叠。",src="https://www.meetup.com/seattledataaiandsecurity/events/316481475/"),
O('agentic1117'),O('langchain'),
E(id="wia1124",cat="AI 活动",title="Women in AI - Builders Track（AI Tinkerers Seattle）",days=[],dateText="11/24 周二",time="5:00–8:00 PM",place="Seattle，具体地址官网未注明",area="Seattle",priceText="未注明，需审核",level="女性和非二元 AI 开发者｜demo + 开发工具讨论",verdict="推荐",desc="AI Tinkerers 下一场是 11/24 的 Women in AI 专场，实打实的 demo 和工程讨论。时间在本期之外，先预告，需要申请审核。",src="https://seattle.aitinkerers.org/"),
# ---- seasonal ----
O('sam-dia',days=[0]),
O('sjg',days=[0]),
O('morgue',days=[1,2],desc="西雅图最老牌的鬼屋，开在旧停尸房里。第三方消息说本季到 11/7 结束，周五、周六是最后两晚，开放日请出发前在官网确认。周五你 6:00–9:00 连着两节已订的课，周六 6:30 之后去比较合适。"),
O('phinney',days=[2]),
O('diwali',days=[2]),
O('jfair',days=[2]),
E(id="sauna",cat="当季活动",title="Seattle Sauna Festival",days=[2,3],start="09:00",time="周六、周日 9:00 AM–8:00 PM（90 分钟一场）",place="National Nordic Museum，2655 NW Market St, Seattle（Ballard）",area="Seattle",price=79,priceText="普通票 $79（90 分钟），VIP $189（单日全天）",level="—",verdict="推荐",desc="北欧桑拿节：户外多个桑拿房加冷水浴，票里含博物馆展览。初冬很应景。周六记得 5:00 前回 Bellevue 上课，周日选 3 点前的场次最稳。",src="https://www.seattlesaunafestival.com/"),
E(id="lanterns",cat="当季活动",title="WildLanterns（Woodland Park Zoo 灯会开幕）",days=[8],start="16:00",time="4:00–9:00 PM（最后入场 8:30）",place="Woodland Park Zoo，5500 Phinney Ave N, Seattle",area="Seattle",priceText="未注明（官网分时段票）",level="全年龄",verdict="推荐",desc="动物园的大型灯笼展，11/13 开幕，持续到明年 1/17。开幕夜你 6:00 有 Tina's 固定课，不急的话可以挑之后的晚上去。",src="https://zoo.org/wildlanterns/"),
O('sumo'),
E(id="chanoyu",cat="当季活动",title="Chanoyu: Tea Culture of Japan Demonstration（SAM）",days=[],dateText="11/14 周六",time="3:00–4:00 PM",place="Seattle Art Museum，1300 First Ave, Seattle",area="Seattle",priceText="含在博物馆门票里，先到先坐",level="—",verdict="推荐",desc="SAM 茶室里的日本茶道示范，观众不喝茶。11/14、11/21 都有。时间在本期之外，先预告；4 点结束赶回 Bellevue 5:00 的课有点紧。",src="https://www.seattleartmuseum.org/whats-on/programs/chanoyu-tea-culture"),
# ---- concerts ----
O('bnd'),O('katseye'),
E(id="oneus",cat="K-pop 演唱会",title="ONEUS〔2026 World Tour: Full Moon〕",days=[],dateText="12/6 周日",time="7:30 PM",place="Showbox SoDo，1700 1st Ave S, Seattle",area="Seattle",priceText="票价未注明",level="—",verdict="推荐",desc="以舞台表现力出名的男团，小场地看得近。时间在本期之外，先预告。",src="https://www.showboxpresents.com/events/detail/1593480"),
]
for e in D:
    if e.get('dateText') is None: e.pop('dateText',None)
    for k in ('booked','clash','verify'):
        if not e.get(k): e.pop(k,None)
ids=[e['id'] for e in D];assert len(ids)==len(set(ids))
js=',\n'.join(json.dumps(e,ensure_ascii=False,separators=(',',':')) for e in D)
s=s[:i]+'[\n'+js+'\n]'+s[j:]
def sub(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
sub('const DAYS=["周一","周二","周三","周四","周五","周六","周日","周一","周二","周三"],SD=["一","二","三","四","五","六","日","一","二","三"],DATES=["11/2","11/3","11/4","11/5","11/6","11/7","11/8","11/9","11/10","11/11"];',
    'const DAYS=["周四","周五","周六","周日","周一","周二","周三","周四","周五"],SD=["四","五","六","日","一","二","三","四","五"],DATES=["11/5","11/6","11/7","11/8","11/9","11/10","11/11","11/12","11/13"];')
sub('radar · 11/2–11/11</title>','radar · 11/5–11/13</title>')
sub('<span class="dr">11/2 周一 – 11/11 周三</span>','<span class="dr">11/5 周四 – 11/13 周五</span>')
sub('<u>全部</u><b>10</b>','<u>全部</u><b>9</b>')
a=s.index('<h2>★ 本期首选</h2><ul>')+len('<h2>★ 本期首选</h2><ul>');b=s.index('</ul></section>',a)
s=s[:a]+'''
<li class="dance"><b>周四 11/5</b><span>7:00 Tina's Power Jazz（已订）</span></li>
<li class="dance"><b>周六 11/7</b><span>5:00 Tina's Intermediate Choreography</span></li>
<li class="dance"><b>周日 11/8</b><span>4:30 Tina's Kpop《Tambourine》（已订）</span></li>
<li class="dance"><b>周二 11/10</b><span>Coffee Dance《Canada Dry》（和 AI Agents Seattle 二选一）</span></li>
<li class="ai"><b>周三 11/11</b><span>Designing with AI（Pioneer Square Labs）</span></li>
<li class="ai"><b>周四 11/12</b><span>Dremio Open Lakehouse + AI（Bellevue，4–6:30）</span></li>
<li class="sea"><b>周四 11/5</b><span>SAM 免费日亡灵节</span></li>
<li class="con"><b>BOYNEXTDOOR</b><span>11/15 早点买票</span></li>
'''+s[b:]
fa=s.index('<footer class="foot"><p class="src">');fb=s.index('</p>',fa)
s=s[:fa]+'<footer class="foot"><p class="src">「!」= 时间待核实或与日程冲突 · 已查 Outlook 日历（11/5–11/13）：「✓」= 日历里已有（已订）；冲突 = 和日历事件，或 Tina\'s 固定课（周四 7:00、周五 6:00、周六 5:00）撞时间 · 本页 11/4（周三）刷新，覆盖 11/5 周四到 11/13 周五（9 天）；舞蹈课时间和位子以各工作室官网为准'+s[fb:]
open(P,'w',encoding='utf-8').write(s)
print(len(D))
