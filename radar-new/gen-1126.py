import json,re
P='/workspace/seattle-events/index.html'
s=open(P,encoding='utf-8').read()
i=s.find('const DATA=')+11;j=s.find('\n];',i)+2
old={e['id']:e for e in json.loads(re.sub(r',\s*\]$',']',s[i:j]))}
TINA="Tina's Dance Studios，655 156th Ave SE, Bellevue";TS="https://app.tinasdancestudios.com/schedule";TP="价格页面没写，常规用课卡"
CD="https://www.coffeedance.org/book-online";CDP="Coffee Dance，12021 Northup Way Ste 202, Bellevue"
PR="PopRox Dance Studio Capitol Hill，1429 12th Ave, Seattle（Studio Biggie）"
WLP="Westlake Dance Center，10004 Aurora Ave N Suite 6, Seattle 98133（北西雅图，门前有停车场）"
WLU="https://app.punchpass.com/org/18640/classes/"
MS="https://momence.com/s/"
TRIP="撞：你 11/26–11/28 在拉斯维加斯（住 Caesars Palace）"
def E(**k):
    k.setdefault('area','Eastside');k.setdefault('price',None);k.setdefault('level','—');return k
def W(id,day,start,time,title,lvl,pid,verdict,desc,**k):
    return E(id=id,cat="舞蹈课",title=title+"（Westlake）",days=[day],start=start,time=time,place=WLP,area="Seattle",price=20,priceText="$20 单次 drop-in / $74 四次卡",level=lvl,verdict=verdict,desc=desc,src=WLU+pid,**k)
WLN="还没报名，只是候选；需 Punchpass 登录预约。"
def K(id,**over):
    e=dict(old[id]);e.update(over);return e
D=[
# ===== 11/26–11/28 拉斯维加斯：西雅图这几天的课全部算冲突 =====
W("wl-thu26-hhjf",0,"20:30","8:30–9:30 PM","Hip Hop / Jazz Funk II","Hip-hop / Jazz Funk II｜Val Juguilon","20730456","低优先",TRIP+"（感恩节当天）。Westlake 11/26 感恩节闭馆，当天其他课都标了取消，只有这节页面上没标，大概率也不开。",clash=True,verify=True),
W("wl-fri27-hh",1,"20:30","8:30–9:30 PM","Hip Hop Based Choreo III","Hip-hop 编舞 III｜Xavier Borja","20069552","低优先",TRIP+"，当晚看 LISA。Level III 的 Hip-hop 编舞，下周五 12/4 还有一节。",clash=True),
E(id="cd-fri27-liberian",cat="舞蹈课",title="Heels: Liberian Girl (MJ)-Dio（Coffee Dance）",days=[1],start="19:30",time="7:30–9:00 PM",place=CDP,price=23,priceText="$23",level="Level 1–2｜Dio",verdict="低优先",clash=True,desc="Michael Jackson《Liberian Girl》的 heels，Level 1–2。"+TRIP+"，当晚看 LISA。",src=CD),
W("wl-sat28-heels",2,"11:30","11:30 AM–1:00 PM","Heels II/III","Heels II/III｜Audrey Gibson","20072782","低优先",TRIP+"。周六上午这节 Heels II/III 每周都有，级别正合适，回来以后的周六可以排上。",clash=True),
E(id="cd-sat28-nohands",cat="舞蹈课",title="Hip-Hop: No Hands-Waka Flocka Flame（Coffee Dance）",days=[2],start="13:30",time="1:30–3:00 PM",place=CDP,price=23,priceText="$23",level="Level 2｜Part 2｜Jae",verdict="低优先",clash=True,desc="《No Hands》Hip-hop 编舞第二部分，Level 2。"+TRIP+"。",src=CD),
E(id="cd-sat28-drip",cat="舞蹈课",title="Kpop: Drip-Ateez（Coffee Dance）",days=[2],start="15:15",time="3:15–4:45 PM",place=CDP,price=23,priceText="$23",level="Level 1–2｜Chorus｜Jae",verdict="低优先",clash=True,desc="ATEEZ《Drip》副歌，男团编舞。"+TRIP+"。",src=CD),
E(id="tina-sat",cat="舞蹈课",title="Intermediate Choreography★★（Tina's 固定课）",days=[2],start="17:00",time="5:00–6:30 PM",place=TINA,priceText=TP,level="HIPHOP｜Darina",verdict="低优先",clash=True,desc="你的周六 5:00 固定课，官网 11/28 照常排课（Darina）。"+TRIP+"，这周上不了；12/5 照常。",src=TS),
E(id="pr-ws-2on",cat="舞蹈课",title="Tinashe Night! “2 On”（PopRox 大师课）",days=[2],start="18:00",time="6:00–8:00 PM",place=PR,area="Seattle",price=44,priceText="$44 或 2 个课时（credit）",level="Intermediate + Advanced｜Commercial / Jazz Funk｜Friday James｜16+",verdict="低优先",clash=True,desc="Tinashe《2 On》2 小时 Jazz Funk 工作坊，讲律动、质感和表现力，还剩 11 个位子。"+TRIP+"，赶不上。",src=MS+"145842448"),
# ===== 11/29 起 =====
W("wl-sun29-hh2",3,"12:30","12:30–1:30 PM","Hip Hop Based Choreo II","Hip-hop 编舞 II｜Yoshi Wright","20094641","低优先","周日中午的 Hip-hop 编舞 Level II，1 小时，偏基础。想连上两节可以接 1:30 的 II/III。你 11/28 晚才从拉斯维加斯回来，看体力。"+WLN),
W("wl-sun29-hh23",3,"13:30","1:30–2:30 PM","Hip Hop Based Choreo II/III","Hip-hop 编舞 II/III｜Jason Umbao","20095182","推荐","旅行回来第一天，周日下午一节 Hip-hop 编舞 II/III 把身体找回来刚好。Jason Umbao 也带周一的 Level III。"+WLN),
W("wl-mon30-jf",4,"19:30","7:30–8:30 PM","Commercial/Jazz Funk III/IV","Jazz Funk III/IV｜Pat O'Mahony","20096861","推荐","III/IV 的 Commercial / Jazz Funk，强度高，适合想挑战一下。和 Coffee Dance 8:00 的《Moonstruck》只能二选一（北西雅图 ↔ Bellevue）。"+WLN),
W("wl-mon30-hh",4,"20:30","8:30–9:30 PM","Hip Hop Based Choreo III","Hip-hop 编舞 III｜Jason Umbao","20096925","推荐","Level III 的 Hip-hop 编舞，可以和 7:30 的 Jazz Funk III/IV 连上两节。同样和 Coffee Dance《Moonstruck》二选一。"+WLN),
E(id="cd-mon30-moonstruck",cat="舞蹈课",title="K-pop: Moonstruck-Enhypen（Coffee Dance）",days=[4],start="20:00",time="8:00–9:30 PM",place=CDP,price=23,priceText="$23",level="Level 2｜Chorus｜Dio",verdict="首选",desc="ENHYPEN《Moonstruck》副歌，Level 2，Dio 教。男团编舞、有控制感，最对你胃口的一节。官网显示可预约。",src=CD),
W("wl-tue01-jfh",5,"18:30","6:30–7:30 PM","Jazz Funk/Hip Hop II/III","Jazz Funk / Hip-hop II/III｜Justin Williams","20770926","推荐","Jazz Funk 加 Hip-hop 的 II/III，1 小时。周二晚上没别的安排，可以和 8:00 的 Heels II 连着上。"+WLN),
W("wl-tue01-heels",5,"20:00","8:00–9:00 PM","Heels II","Heels II｜Flo Boots","20133278","推荐","Level II 的 Heels，1 小时，偏中级。接在 6:30 的 Jazz Funk 后面，中间休息半小时。"+WLN),
E(id="tina-wed02",cat="舞蹈课",title="Old School Hiphop - Beginner Foundation（Tina's）",days=[6],start="18:00",time="6:00–7:30 PM",place=TINA,priceText=TP,level="HIPHOP｜Akai",verdict="推荐",desc="上周三（11/25）这节你订了。12/2 Outlook 里还没有，所以不标「已订」。同晚 6:00 有 AI Tinkerers 的 Dev Tools 专场，二选一。",src=TS),
W("wl-wed02-hh",6,"18:30","6:30–7:30 PM","Hip Hop Based Choreo II/III","Hip-hop 编舞 II/III｜Vince Frijas","20105714","低优先","Hip-hop 编舞 II/III，1 小时。周三晚上已经有 Tina's 和 AI Tinkerers 两个选择，这节排在后面。"+WLN),
W("wl-wed02-choreo",6,"19:30","7:30–8:30 PM","Choreography III","Choreography III｜Grace Masaoka","20108337","低优先","Level III 的编舞课，难度合适。和周三的 Tina's、AI Tinkerers 时间都重叠，只能三选一。"+WLN),
E(id="tina-thu03",cat="舞蹈课",title="Intermediate Power Jazz（Tina's 固定课）",days=[7],start="19:00",time="7:00–8:30 PM",place=TINA,priceText=TP,level="JAZZ｜Ella",verdict="首选",desc="周四 Jazz 固定课，官网 12/3 照常排课（Ella）。Outlook 里还没有，所以不标「已订」。",src=TS),
W("wl-thu03-hhjf",7,"18:30","6:30–7:30 PM","Hip Hop, Jazz Funk, and Stuff II/III","Hip-hop / Jazz Funk II/III｜Daniel Cruz","20109622","低优先","Hip-hop 和 Jazz Funk 混合课，II/III。撞：Tina's 周四 7:00 Power Jazz 固定课（Bellevue ↔ 北西雅图，路上 30–45 分钟）。"+WLN,clash=True),
W("wl-thu03-hhjf2",7,"20:30","8:30–9:30 PM","Hip Hop / Jazz Funk II","Hip-hop / Jazz Funk II｜Val Juguilon","20730457","低优先","Level II 的 Hip-hop / Jazz Funk。Tina's 8:30 下课再开到北西雅图来不及，算撞：Tina's 周四 Power Jazz 固定课。"+WLN,clash=True),
E(id="tina-fri04",cat="舞蹈课",title="Old School Hiphop - Beginner Plus（Tina's 固定课）",days=[8],start="18:00",time="6:00–7:30 PM",place=TINA,priceText=TP,level="HIPHOP｜Laura",verdict="推荐",desc="周五 6:00 固定课，官网 12/4 照常排课（Laura）。Outlook 里还没有，所以不标「已订」。Beginner Plus 对你偏轻松，下课后可以走去 NE 6th 逛冬季市集。",src=TS),
W("wl-fri04-hh",8,"20:30","8:30–9:30 PM","Hip Hop Based Choreo III","Hip-hop 编舞 III｜Xavier Borja","20114924","推荐","Level III 的 Hip-hop 编舞，很对路。Tina's 7:30 下课开过去要 30–45 分钟，周五晚上能赶上但比较紧。"+WLN),
# ===== 预告（本期之外） =====
E(id="pr-ws-dadaman",cat="舞蹈课",title="Floorwork Workshop “Dadaman”（PopRox 大师课）",days=[],dateText="12/5 周六",time="7:30–9:00 PM",place=PR,area="Seattle",price=33,priceText="$33 或 1.5 个课时（credit）",level="Intermediate｜Floorwork｜Chyna Moneii｜16+",verdict="推荐",desc="Destin Conrad × kwn《Dadaman》的中级 floorwork 工作坊，性感又有态度，跟 heels 很搭。还剩 10 个位子。在本期之外，先预告；当天 5:00 Tina's 固定课 6:30 下课，开过来来得及。",src=MS+"147524129"),
E(id="pr-ws-tate",cat="舞蹈课",title="Tate McRae Night! “it’s ok, i’m ok”（PopRox 大师课）",days=[],dateText="12/12 周六",time="7:00–8:30 PM",place=PR,area="Seattle",price=33,priceText="$33 或 1.5 个课时（credit）",level="Intermediate｜Jazz Funk｜Friday James｜16+",verdict="推荐",desc="Tate McRae 主题的中级 Jazz Funk 工作坊，Friday James 教。在本期之外，先预告；当天 5:00 Tina's 固定课之后去刚好。",src=MS+"147577698"),
E(id="pr-ws-filip",cat="舞蹈课",title="Performance Workshop with Filip Lacina（PopRox 大师课）",days=[],dateText="12/14 周一",time="8:30–10:00 PM",place=PR,area="Seattle",price=33,priceText="$33 或 1.5 个课时（credit）",level="Intermediate/Advanced｜歌曲待公布",verdict="低优先",desc="RuPaul's Werq The World Tour 首席编舞 Filip Lacina 的一晚限定表演课，舞台感很强。歌曲还没公布。在本期之外，先预告。",src=MS+"147579301"),
K("pr-prog-fire"),
# ===== AI =====
E(id="agi1130",cat="AI 活动",title="AGI Society Seattle Chapter: AGI and Society",days=[4],start="18:30",time="6:30–7:30 PM",place="The Rainier Club，820 4th Ave, Seattle",area="Seattle",price=0,priceText="免费，Luma 显示已满",level="讲座｜AGI 与社会",verdict="低优先",desc="AGI Society 西雅图分会的一小时讲座，聊 AGI 对社会的影响。Luma 上名额已满。7:30 结束，开去 Bellevue 赶 8:00 的 Coffee Dance 有点紧。",src="https://luma.com/dedh73u8"),
E(id="aiyear1201",cat="AI 活动",title="Where is AI in 2026 and Where is it Going?",days=[5],start="18:00",time="6:00–7:30 PM",place="Seattle Public Library Ballard Branch，5614 22nd Ave NW, Seattle",area="Seattle",price=0,priceText="免费（Luma 报名）",level="讲座｜偏入门",verdict="低优先",desc="图书馆的 AI 年度回顾讲座，内容偏入门。和 Westlake 周二 6:30 的 Jazz Funk 时间重叠。",src="https://luma.com/aisap-7gb1"),
K("aidev1202",days=[6],start="18:00",verdict="首选",desc="AI Tinkerers 每月的 Dev Tools 专场：闪电 demo、代码和 agent / IDE 工具讨论，要跑真东西，最对你胃口的 AI 活动。6:00–9:00 PM，地点报名通过后才发，需主办方审核。和 Tina's 周三 6:00 的课二选一。"),
E(id="aiontap1202",cat="AI 活动",title="Seattle AI On Tap",days=[6],start="19:00",time="7:00–9:00 PM",place="Stoup Brewing Capitol Hill，1158 Broadway, Seattle",area="Seattle",price=0,priceText="免费（Luma 报名）",level="社交｜啤酒馆聊 AI",verdict="低优先",desc="轻松的 AI 社交局，在啤酒馆边喝边聊。和同晚的 AI Tinkerers 时间重叠，二选一的话 AI Tinkerers 更硬核。",src="https://luma.com/w8fups6e"),
E(id="aigov1203",cat="AI 活动",title="AI Governance: OH S#!T AI FearFest, AMA & Holiday Mixer（AI House）",days=[7],start="14:00",time="2:00–5:00 PM",place="Seattle，审核通过后才给地址（AI House 主办，也可线上）",area="Seattle",price=0,priceText="免费，需主办方审核",level="AI 治理｜AMA + 节日社交",verdict="低优先",desc="AI House 的 AI 治理专场加节日 mixer，可以线上参加。工作日下午，5:00 结束不影响晚上 7:00 的 Tina's Jazz。",src="https://luma.com/ri29i2wb"),
E(id="genspark1203",cat="AI 活动",title="Build a Team of AI Agents: Live Build with GenSpark + Happy Hour",days=[7],start="16:00",time="4:00–6:30 PM",place="thinkspace SEATTLE，1700 Westlake Ave N #200, Seattle",area="Seattle",price=0,priceText="免费（Luma 报名）",level="AI agents｜现场搭建",verdict="低优先",clash=True,desc="现场用 GenSpark 搭一组 AI agent 协作，题目很对你胃口。撞：Tina's 周四 7:00 Power Jazz 固定课（6:30 在西雅图结束，开到 Bellevue 赶不上）。",src="https://luma.com/skills-grrm"),
E(id="sysai1203",cat="AI 活动",title="Inside Modern Systems: From Database Performance to AI Infrastructure",days=[7],start="17:30",time="5:30–8:30 PM",place="500 108th Ave NE, 26 楼, Bellevue",price=0,priceText="免费，需主办方审核",level="AI 基础设施｜技术分享",verdict="低优先",clash=True,desc="Seattle Systems 的技术分享，从数据库性能聊到 AI 基础设施，就在 Bellevue 市中心。撞：Tina's 周四 7:00 Power Jazz 固定课。",src="https://luma.com/9xmhieku"),
K("ai4life1204",days=[8],start="11:30",verdict="低优先",desc="Outlook 日历里有这次例会（11:30 AM–1:00 PM，Microsoft Teams），但你说这次先不去，所以不算已订。",src=None),
K("gamesai1208"),
# ===== 当季活动 =====
K("xmasmarket",title="Seattle Christmas Market",days=[3,8],start="11:30",time="周末 11:30 AM–9:00 PM，工作日 4:00–9:00 PM；11/26 感恩节闭馆",desc="Seattle Center 的德式圣诞市集，开到 12/26：欧洲摊位、热红酒、圣诞老人和节日卡拉 OK。Seattle Center Winterfest（灯饰、冰雕、小火车）也同时开放，免费。旅行回来的周日白天最从容。"),
K("lanterns",days=[3],desc="动物园大型灯笼展，开到明年 1/17，每晚 5:30 / 6:30 / 7:30 有杂技表演。本期 11/26、11/30 闭馆；12/1 是低感官夜。周日晚上你最空。"),
E(id="snowflakelane",cat="当季活动",title="Snowflake Lane（Bellevue 圣诞游行）",days=[3],start="19:00",time="每晚 7:00 PM，约 25 分钟（11/27–12/24）",place="Bellevue Way（NE 4th–NE 8th St），Bellevue Square 到 Lincoln Square",price=0,priceText="免费",level="全年龄｜室外",verdict="推荐",desc="Bellevue 每晚的圣诞游行，鼓队、灯光和人造雪，25 分钟。11/27 开幕夜你在拉斯维加斯，回来后任何一晚都能看；周五 12/4 和 Tina's 课撞，周日最合适。",src="https://bellevuewa.gov/events/snowflake-lane-2"),
K("icerink",days=[3],desc="Bellevue 市中心的户外溜冰场，开到 1/18，每天时间不同，以官网为准。离 Snowflake Lane 很近，可以一起安排。"),
E(id="gcwinter1204",cat="当季活动",title="Grand Connection Winter Market",days=[8],start="16:00",time="4:00–9:00 PM",place="NE 6th St & 106th Ave NE，Downtown Bellevue",price=0,priceText="免费",level="全年龄｜室外市集",verdict="推荐",desc="Bellevue 市中心的一晚限定冬季市集：20 个手作摊位、热可可、DJ。Tina's 7:30 下课开过去 10 分钟，逛到 9:00 刚好。",src="https://www.bellevuedowntown.com/events/grand-connection-winter-market"),
E(id="vpholiday1203",cat="当季活动",title="Holiday in the Park（Volunteer Park）",days=[7],start="17:30",time="5:30–7:30 PM",place="Volunteer Park，1247 15th Ave E, Seattle",area="Seattle",price=0,priceText="免费",level="全年龄｜室外",verdict="低优先",clash=True,desc="Volunteer Park 的节日小聚会，现场音乐、免费饼干和热可可。撞：Tina's 周四 7:00 Power Jazz 固定课。",src="https://www.volunteerparktrust.org/events/vpt-holiday-in-the-park"),
K("jassw1205"),
E(id="kristmas1205",cat="当季活动",title="Merry K-Ristmas Asian Market Season 2",days=[],dateText="12/5 周六",time="11:00 AM–6:00 PM（12/5–6、12/12–13）",place="Marketplace at Factoria，4005 Factoria Square Mall SE, Bellevue",price=0,priceText="免费入场，免费停车",level="韩系市集｜K-fashion / 美妆 / 美食",verdict="推荐",desc="SEOULFUL SEATTLE 同一主办方的圣诞亚洲市集，韩系服饰、美妆和小吃，每周末换一批品牌。在本期之外，先预告。",src="https://seattlebazart.com/portfolio/merry-k-ristmas-asian-market-season-2/"),
# ===== 拉斯维加斯期间的西雅图活动：可以略过 =====
K("westlaketree"),
E(id="magicmarket1128",cat="可以略过",title="Magic in the Market（Pike Place 点灯）",days=[2],start="11:00",time="11:00 AM–6:00 PM，5:00 PM 点灯",place="Pike Place Market，85 Pike St, Seattle",area="Seattle",price=0,priceText="免费",level="全年龄｜室外",verdict="低优先",clash=True,desc="Pike Place 第 31 届节日活动和点灯仪式。"+TRIP+"。",src="https://www.pikeplacemarket.org/events-calendar/31st-annual-magic-in-the-market/"),
# ===== K-pop =====
K("lisa1127",days=[1]),
E(id="kpopskate1205",cat="K-pop 演唱会",title="Snow Globe Goes K-Pop!（K-pop 溜冰派对）",days=[],dateText="12/5 周六",time="5:00–7:00 PM",place="Snow Globe 冬季市集 Gnome Forest Ice Rink，Pacific Place, Seattle",area="Seattle",priceText="未注明",level="K-pop 歌单溜冰｜可带应援棒",verdict="低优先",desc="室内冰场整场放 K-pop，可以带应援棒边滑边唱。不是 Random Play Dance。在本期之外，先预告；和 Tina's 周六 5:00 固定课撞。",src="https://www.snowglobeseattle.com/eventslistings/kpop"),
K("oneus",desc="以舞台表现力出名的男团，小场地看得近。时间在本期之外（下周日），先预告。"),
E(id="junhee1218",cat="K-pop 演唱会",title="JUNHEE〔WORLD DOMINATION CH. 02〕",days=[],dateText="12/18 周五",time="7:00 PM（6:00 开门）",place="The Showbox，1426 1st Ave, Seattle",area="Seattle",priceText="未注明（AXS 购票）",level="全年龄｜21+ 可饮酒",verdict="推荐",desc="A.C.E 成员准熙的个人巡演，A.C.E 以高难度编舞出名。时间在本期之外，先预告。",src="https://www.showboxpresents.com/events/detail/1690260"),
K("wonho0109"),
]
for e in D:
    if e.get('dateText') is None: e.pop('dateText',None)
    if e.get('days'): e.pop('dateText',None)
    for k in ('booked','clash','verify'):
        if not e.get(k): e.pop(k,None)
ids=[e['id'] for e in D];assert len(ids)==len(set(ids)),[x for x in ids if ids.count(x)>1]
json.dump(D,open('/workspace/radar-new/preview-1126/data-1126.json','w'),ensure_ascii=False,indent=1)
js=',\n'.join(json.dumps(e,ensure_ascii=False,separators=(',',':')) for e in D)
s=s[:i]+'[\n'+js+'\n]'+s[j:]
def sub(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
sub('DATES=["11/19","11/20","11/21","11/22","11/23","11/24","11/25","11/26","11/27"];','DATES=["11/26","11/27","11/28","11/29","11/30","12/1","12/2","12/3","12/4"];')
sub('radar · 11/19–11/27</title>','radar · 11/26–12/4</title>')
sub('<span class="dr">11/19 周四 – 11/27 周五</span>','<span class="dr">11/26 周四 – 12/4 周五</span>')
a=s.index('<h2>★ 本期首选</h2><ul>')+len('<h2>★ 本期首选</h2><ul>');b=s.index('</ul>',a)
s=s[:a]+'''
<li class="con"><b>周五 11/27</b><span>LISA〔VIVA LA LISA〕拉斯维加斯（已订）</span></li>
<li class="dance"><b>周日 11/29</b><span>1:30 Westlake Hip-hop 编舞 II/III（回来热身）</span></li>
<li class="dance"><b>周一 11/30</b><span>8:00 Coffee Dance ENHYPEN《Moonstruck》</span></li>
<li class="dance"><b>周二 12/1</b><span>6:30 Westlake Jazz Funk/Hip Hop II/III → 8:00 Heels II</span></li>
<li class="ai"><b>周三 12/2</b><span>AI Dev Tools Track（AI Tinkerers）</span></li>
<li class="dance"><b>周四 12/3</b><span>7:00 Tina's Power Jazz</span></li>
<li class="dance"><b>周五 12/4</b><span>6:00 Tina's Old School Hiphop → Grand Connection 冬季市集</span></li>
'''+s[b:]
fa=s.index('<footer class="foot"><p class="src">');fb=s.index('</p>',fa)
s=s[:fa]+'<footer class="foot"><p class="src">「!」= 时间待核实或与日程冲突 · 已查 Outlook 日历（11/26–12/4）和 iPhone 日历补录：「✓」= 日历里已有（已订）；冲突 = 和日历事件（含 11/26–11/28 拉斯维加斯行程），或 Tina\'s 固定课（周四 7:00、周五 6:00、周六 5:00）撞时间 · 感恩节：Westlake 11/26 闭馆，Tina\'s 11/26 没课、11/27 没排周五固定课，Coffee Dance 11/26 只有少儿课，圣诞市集和 WildLanterns 11/26 闭馆 · Coffee Dance 12/1–12/4 还没放出成人课，之后会补 · 本页 11/25（周三）刷新，覆盖 11/26 周四到 12/4 周五（9 天）；舞蹈课时间和位子以各工作室官网为准'+s[fb:]
open(P,'w',encoding='utf-8').write(s)
from collections import Counter
print(len(D),Counter(e['cat'] for e in D),Counter(e['verdict'] for e in D))
