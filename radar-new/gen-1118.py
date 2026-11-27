import json
P='/workspace/seattle-events/index.html'
s=open(P,encoding='utf-8').read()
i=s.find('const DATA=')+11;j=s.find('];',i)+1
old={e['id']:e for e in json.loads(s[i:j])}
TINA="Tina's Dance Studios，655 156th Ave SE, Bellevue";TS="https://app.tinasdancestudios.com/schedule";TP="价格页面没写，常规用课卡"
CD="https://www.coffeedance.org/book-online";CDP="Coffee Dance，12021 Northup Way Ste 202, Bellevue"
PR="PopRox Dance Studio Capitol Hill，1429 12th Ave, Seattle（Studio Biggie）"
WLP="Westlake Dance Center，10004 Aurora Ave N Suite 6, Seattle 98133（北西雅图，门前有停车场）"
WLU="https://app.punchpass.com/org/18640/classes/"
def E(**k):
    k.setdefault('area','Eastside');k.setdefault('price',None);k.setdefault('level','—');return k
def W(id,day,start,time,title,lvl,pid,verdict,desc,**k):
    return E(id=id,cat="舞蹈课",title=title+"（Westlake）",days=[day],start=start,time=time,place=WLP,area="Seattle",price=20,priceText="$20 单次 drop-in / $74 四次卡",level=lvl,verdict=verdict,desc=desc,src=WLU+pid,**k)
WLN="还没报名，只是候选；需 Punchpass 登录预约。"
D=[
# ===== dance =====
E(id="tina-thu19",cat="舞蹈课",title="Intermediate Power Jazz（Tina's 固定课）",days=[0],start="19:00",time="7:00–8:30 PM",place=TINA,priceText=TP,level="JAZZ｜Ella",verdict="首选",desc="周四 Jazz 固定课，官网课表 11/19 有（Ella）。Outlook 里还没有这节，所以不标「已订」。下周四 11/26 感恩节，官网没排这节。",src=TS),
E(id="cd-thu19-harlys",cat="舞蹈课",title="Jazzfunk: Harlysinhawaii-shirley（Coffee Dance）",days=[0],start="19:10",time="7:10–8:40 PM",place=CDP,price=23,priceText="$23",level="Level all｜yy",verdict="低优先",clash=True,desc="Katy Perry《Harleys in Hawaii》的 Jazz Funk，所有级别。撞：Tina's 周四 7:00 Power Jazz 固定课，时间完全重叠。",src=CD),
W("wl-thu19-hhjf",0,"18:30","6:30–7:30 PM","Hip Hop, Jazz Funk, and Stuff II/III","Hip-hop / Jazz Funk II/III｜Daniel Cruz","20016817","低优先","Hip-hop 和 Jazz Funk 混合课，II/III，1 小时。撞：Tina's 周四 7:00 Power Jazz 固定课（那边在 Bellevue，这里在北西雅图，路上 30–45 分钟）。"+WLN,clash=True),
W("wl-thu19-hhjf2",0,"20:30","8:30–9:30 PM","Hip Hop / Jazz Funk II","Hip-hop / Jazz Funk II｜Val Juguilon","20730455","低优先","Level II 的 Hip-hop / Jazz Funk，1 小时。Tina's 8:30 下课再开到北西雅图来不及，算撞：Tina's 周四 Power Jazz 固定课。"+WLN,clash=True),
E(id="tina-fri20",cat="舞蹈课",title="Old School Hiphop - Beginner Plus（Tina's 固定课）",days=[1],start="18:00",time="6:00–7:30 PM",place=TINA,priceText=TP,level="HIPHOP｜Akai",verdict="推荐",booked=True,desc="周五 6:00 固定课，Outlook 日历里已经有这节，已订。Beginner Plus 对你偏轻松，下课直接接 7:30 的 KPOP《XXL》。下周五 11/27 官网没排这节（感恩节周，而且你在拉斯维加斯）。",src=TS),
E(id="tina-fri20-xxl",cat="舞蹈课",title="KPOP - XXL by Youngpose（Tina's）",days=[1],start="19:30",time="7:30–9:00 PM",place=TINA,priceText=TP,level="KPOP｜级别未注明｜Elsa",verdict="首选",booked=True,desc="Youngpose 的《XXL》，你 Outlook 日历里已经订了，和 6:00 的固定课连着上 3 小时。官网没标级别。",src=TS),
E(id="cd-fri20-circle",cat="舞蹈课",title="Original Heels: Circle-Saay（Coffee Dance）",days=[1],start="19:30",time="7:30–9:00 PM",place=CDP,price=23,priceText="$23",level="Level 2｜JN",verdict="低优先",clash=True,desc="Level 2 的原创 heels 编舞，难度合适。撞：你已订的 KPOP - XXL（周五 7:30，Tina's）。",src=CD),
W("wl-fri20-hh",1,"20:30","8:30–9:30 PM","Hip Hop Based Choreo III","Hip-hop 编舞 III｜Xavier Borja","20022212","低优先","Level III 的 Hip-hop 编舞，1 小时，本来很对路。撞：你已订的 KPOP - XXL（周五 7:30–9:00，Bellevue）。"+WLN,clash=True),
W("wl-sat21-heels",2,"11:30","11:30 AM–1:00 PM","Heels II/III","Heels II/III｜Audrey Gibson","20025463","首选","周六上午的 Heels II/III，1.5 小时，级别正合适。下午没安排，晚上 5:00 Tina's 固定课和 7:30 Heels Camp 都来得及，等于给晚上的 Heels Camp 热身。"+WLN),
E(id="cd-sat21-duet",cat="舞蹈课",title="Original Duet: Smokin Out The Window（Coffee Dance）",days=[2],start="15:15",time="3:15–4:45 PM",place=CDP,price=23,priceText="$23",level="Level 2｜JN & Alina",verdict="推荐",desc="Bruno Mars × Anderson .Paak《Smokin Out The Window》的原创双人编舞，Level 2，有律动和戏感。4:45 下课开到 Tina's 大约 10–15 分钟，能接上 5:00 的固定课，就是比较紧。",src=CD),
E(id="tina-sat",cat="舞蹈课",title="Intermediate Choreography★★（Tina's 固定课）",days=[2],start="17:00",time="5:00–6:30 PM",place=TINA,priceText=TP,level="HIPHOP｜Darina",verdict="首选",desc="你的周六 5:00 固定课，官网课表 11/21 有这节。Outlook 里还没有，所以不标「已订」。6:30 下课，离 7:30 的 Heels Camp 还有 1 小时。",src=TS),
E(id="cd-sat21-heartless",cat="舞蹈课",title="Original Heels: Heartless-the Weekend（Coffee Dance）",days=[2],start="17:00",time="5:00–6:30 PM",place=CDP,price=23,priceText="$23",level="Level 1–2｜Jennie",verdict="低优先",clash=True,desc="The Weeknd《Heartless》的原创 heels，Level 1–2 偏轻松。撞：Tina's 周六 5:00 固定课，时间完全重叠。",src=CD),
E(id="pr-ws-goodgirl",cat="舞蹈课",title="Heels Workshop “Good Girl” - kwn（PopRox 大师课）",days=[2],start="18:00",time="6:00–7:30 PM",place=PR,area="Seattle",price=33,priceText="$33 或 1.5 个课时（credit）",level="Intermediate｜Heels｜Chyna Moneii｜18+",verdict="低优先",clash=True,desc="kwn《Good Girl》的 Intermediate heels 工作坊，性感又有力量。现在 25 个名额已满，只能排候补。撞：Tina's 周六 5:00–6:30 固定课，也会挤到你 7:30 的 Heels Camp。",src="https://momence.com/l/9kh40r0j"),
E(id="heelscamp1121",cat="舞蹈课",title="Heels Camp（你日历里的安排）",days=[2],start="19:30",time="7:30 PM 开始（结束时间日历里没写）",place="地点未注明（iPhone 日历条目里没写）",priceText="未注明",level="Heels",verdict="首选",booked=True,desc="你 iPhone 日历里周六 7:30 的 Heels Camp，算已订。日历没写地点和结束时间，我这边找不到对应的课程页，卡片上的链接只是占位（Tina's 课表），请以你报名的地方为准。",src=TS),
W("wl-sun22-hh2",3,"12:30","12:30–1:30 PM","Hip Hop Based Choreo II","Hip-hop 编舞 II｜Yoshi Wright","20049229","低优先","周日中午的 Hip-hop 编舞 Level II，1 小时，偏基础一点。想连上两节，可以接 1:30 的 II/III。"+WLN),
W("wl-sun22-hh23",3,"13:30","1:30–2:30 PM","Hip Hop Based Choreo II/III","Hip-hop 编舞 II/III｜Jason Umbao","20049772","推荐","周日下午的 Hip-hop 编舞 II/III，Jason Umbao 也带周一的 Level III，周日没有别的安排。"+WLN),
E(id="pr-ws-easy",cat="舞蹈课",title="Stray Kids Night! “Easy”（PopRox 大师课）",days=[3],start="20:30",time="8:30–9:30 PM",place=PR,area="Seattle",price=22,priceText="$22 或 1 个课时（credit）",level="Intermediate + Advanced｜K-Pop｜Luna Kwan｜16+",verdict="首选",desc="Stray Kids《Easy》的 Int + Adv 工作坊（学 2:36–3:04 那段），讲究动作质感和力度，男团路线，很对你口味。同晚 7:00 是 Beginner 场，别报错。周日晚没有冲突。",src="https://momence.com/l/ymhqw2j4"),
E(id="cd-mon23-siren",cat="舞蹈课",title="Kpop: Siren-RIIZE（Coffee Dance）",days=[4],start="20:00",time="8:00–9:30 PM",place=CDP,price=23,priceText="$23",level="Level 2、Last Chorus｜Dio",verdict="首选",desc="RIIZE 的男团歌，Level 2，学最后一段副歌，在 Eastside，很对你的路线。同晚 Westlake 也有两节好课，但在北西雅图，三选一。",src=CD),
W("wl-mon23-jf",4,"19:30","7:30–8:30 PM","Commercial/Jazz Funk III/IV","Jazz Funk III/IV｜Pat O'Mahony","20051429","推荐","Westlake 级别最高的 Jazz Funk（III/IV），1 小时。和 Coffee Dance 8:00 的 RIIZE 时间重叠、一南一北，二选一；想留在北边可以接 8:30 的 Hip-hop III。"+WLN),
W("wl-mon23-hh",4,"20:30","8:30–9:30 PM","Hip Hop Based Choreo III","Hip-hop 编舞 III｜Jason Umbao","20051493","推荐","周一晚的 Hip-hop 编舞 III，可以和 7:30 的 Jazz Funk III/IV 连上。和 Coffee Dance 的 RIIZE 时间重叠，二选一。"+WLN),
E(id="cd-tue24-housewife",cat="舞蹈课",title="Original Heels: Housewife-Tate Mcrae（Coffee Dance）",days=[5],start="19:10",time="7:10–8:40 PM",place=CDP,price=23,priceText="$23",level="Level 1–2｜Jennie",verdict="低优先",desc="Tate McRae 主题的原创 heels，Level 1–2 偏轻松。和同晚 5:00–8:00 的 Women in AI 时间重叠，二选一。",src=CD),
W("wl-tue24-jfh",5,"18:30","6:30–7:30 PM","Jazz Funk/Hip Hop II/III","Jazz Funk / Hip-hop II/III｜Yoshi Wright","20770925","低优先","Jazz Funk 和 Hip-hop 混合，II/III，1 小时。和同晚的 Women in AI（5:00–8:00）时间重叠，二选一。"+WLN),
W("wl-tue24-heels",5,"20:00","8:00–9:30 PM","Heels II","Heels II｜Hannah Mooney","20133277","低优先","Level II 的 heels，1.5 小时。Women in AI 8:00 才结束，去的话赶过来会迟到。"+WLN),
W("wl-wed25-hh",6,"18:30","6:30–7:30 PM","Hip Hop Based Choreo II/III","Hip-hop 编舞 II/III｜Vince Frijas","20060288","推荐","去拉斯维加斯前一晚，Hip-hop 编舞 II/III，1 小时。可以接 7:30 Jon Kim 的 Choreography III。"+WLN),
W("wl-wed25-choreo",6,"19:30","7:30–8:30 PM","Choreography III","Choreography III（风格未注明）｜Jon Kim","20063008","低优先","Level III 的编舞课，Punchpass 没写风格，去之前确认一下是不是 hip-hop 路线。"+WLN),
E(id="cd-wed25-ateez",cat="舞蹈课",title="K-pop: Ateez 11/13 Comeback（Coffee Dance）",days=[6],start="20:00",time="8:00–9:30 PM",place=CDP,price=23,priceText="$23",level="Level 未定、Chorus｜Isha",verdict="推荐",desc="ATEEZ 11/13 回归新歌，学副歌，男团力量感路线。级别官网写「TBD」。第二天一早去拉斯维加斯，晚上跳完早点休息。",src=CD),
]
D=[x for x in D if x]
D+=[
E(id="pr-ws-2on",**{k:v for k,v in old['pr-ws-2on'].items() if k not in('id',)}) if 'pr-ws-2on' in old else None,
]
D=[x for x in D if x]
for e in D:
    if e['id']=="pr-ws-2on": e.update(verdict="低优先",desc="Tinashe《2 On》2 小时工作坊，在本期之外。你 11/26–11/28 在拉斯维加斯，赶不上，先记一下。")
old_fire=old['pr-prog-fire']
D.append(old_fire)
D+=[
# ===== AI =====
E(id="pitchplease13",cat="AI 活动",title="Pitch Please #13（AI House）",days=[0],start="13:00",time="1:00–3:00 PM",place="AI House，2801 Alaskan Wy, Seattle",area="Seattle",priceText="免费（Luma），需主办方审核",level="AI 创业路演｜评委点评 + 社交",verdict="低优先",desc="5 个早期 AI 创业团队路演，AI House 的人现场点评，之后有 1 小时社交。工作日下午，偏创业圈。",src="https://luma.com/aihouse-gk85"),
E(id="aidesign1119",cat="AI 活动",title="AI-First Design Workshop",days=[0],start="17:30",time="5:30–8:30 PM",place="Seattle，具体地址报名后才给",area="Seattle",priceText="免费（Luma 显示已满，可排候补）",level="上手做｜不用会写代码",verdict="低优先",clash=True,desc="Microsoft CoreAI 设计团队教你用 agent 做完整的设计流程：多方向探索、写真代码、自动录 demo、做用户访谈。已满，只能候补。撞：Tina's 周四 7:00 Power Jazz 固定课。",src="https://luma.com/hw3533y5"),
E(id="akamai1120",cat="AI 活动",title="Build with Akamai Cloud（GitHub Bellevue）",days=[1],start="09:30",time="9:30 AM–5:00 PM",place="GitHub Bellevue，10900 NE 4th St Fl 21, Bellevue",priceText="免费，需主办方审核",level="上午 workshop + 下午 buildathon｜需会 Python",verdict="低优先",desc="上午学开源模型的 serverless 推理、RAG 和 agent，下午动手做项目，4 点 demo 评奖。工作日一整天，请得了假才去得了。5 点结束，赶 6:00 的 Tina's 课没问题。",src="https://luma.com/akamai-build-nov20"),
E(id="belle-showcase",cat="AI 活动",title="Seattle AI Startup Showcase in Nov（B.E.L.L.E）",days=[1],start="13:00",time="1:00–4:30 PM",place="Bellevue，报名后才给具体地址",priceText="早鸟免费票已售完；捐款票 $20（Luma）",level="AI 创业项目路演｜评委点评",verdict="低优先",desc="Bellevue 的 AI 创业路演，评委有 AI House、Microsoft for Startups 的人。工作日下午，偏创业圈社交。",src="https://luma.com/gh5ywook"),
E(id="stf-agents1121",cat="AI 活动",title="Hands-On Builder Event: Create Your Own Agent(s)（Seattle Tech Forum）",days=[2],start="12:30",time="12:30–3:30 PM",place="Seattle，具体地址报名后才给",area="Seattle",priceText="免费（Luma）",level="动手搭 agent｜需要 Claude Pro 之类的付费订阅",verdict="低优先",desc="先看主办方演示怎么搭 agent、怎么评估效果，再自己动手做，最后展示。和上午 Westlake 的 Heels 课（到 1:00）有点挤，二选一比较从容。",src="https://luma.com/6o20adxv"),
E(id="wdai1121",cat="AI 活动",title="WDAI Seattle Year-End Gathering",days=[2],start="13:00",time="1:00–3:00 PM",place="Starbucks，7620 SE 27th St, Mercer Island",priceText="免费（Luma）",level="女性 AI 社群｜轻松聊天",verdict="低优先",desc="Women Defining AI 西雅图分会的年终线下聚会，聊这一年学 AI 的收获。在 Mercer Island，3 点结束，回 Bellevue 上 5:00 的课很顺。上午去 Westlake 上 Heels 的话 1:00 赶不到。",src="https://luma.com/women-ixm8"),
E(id="musemind1121",cat="AI 活动",title="Muse & Minds: An AI Conversation Gathering",days=[2],start="13:00",time="1:00–4:00 PM",place="10800 NE 8th St, Floor 1, Bellevue",priceText="免费（Luma）",level="小组讨论｜围绕 Muse 这个 AI 工具",verdict="低优先",desc="Bellevue 市中心的小型 AI 讨论会，主题围绕一个叫 Muse 的工具，偏产品推广和社交。",src="https://luma.com/94ll41l2"),
E(id="wia1124",cat="AI 活动",title="Women in AI - Builders Track（AI Tinkerers Seattle）",days=[5],start="17:00",time="5:00–8:00 PM",place="Seattle，确认参加后才给地址",area="Seattle",priceText="未注明，需主办方审核",level="女性和非二元 AI 开发者｜每个 demo 都要跑真代码",verdict="首选",desc="AI Tinkerers 的 Women in AI 专场：5 分钟 demo、开发工具对比、真实踩坑经验，没有路演。这周最值得去的 AI 活动，记得尽早申请。",src="https://seattle.aitinkerers.org/p/women-in-ai-builders-track-seattle-meetup-november-24th"),
E(id="nomad1125",cat="AI 活动",title="AI Tech & Startup Night — Seattle（Nomad Global Hub）",days=[6],start="18:00",time="6:00–8:00 PM",place="La Cocina Oaxaqueña，Burien",area="Seattle",priceText="收费（金额未注明），需主办方审核",level="创业路演 + networking",verdict="低优先",desc="偏创业社交和路演，地点在 Burien，离 Bellevue 有点远。去拉斯维加斯前一晚，不太值得跑。",src="https://seattleflow.org/event/ai-tech-startup-night-seattle-2026"),
# ===== seasonal =====
E(id="issaquahtree",cat="当季活动",title="Holiday Tree Lighting（Issaquah Highlands）",days=[0],start="17:00",time="5:00–6:30 PM（5:15 点灯）",place="Village Green Park，2550 NE Park Dr, Issaquah",priceText="免费（Eventbrite 登记）",level="全年龄｜室外",verdict="推荐",desc="这一季 Eastside 最早的点灯活动：热可可、苹果酒、饼干、圣诞颂歌、和圣诞老人合影。5:15 点灯，看完开 15–20 分钟到 Tina's，赶得上 7:00 的 Jazz 课。",src="https://www.eventbrite.com/e/holiday-tree-lighting-tickets-2002583355725"),
E(id="lanterns",cat="当季活动",title="WildLanterns（Woodland Park Zoo 灯会）",days=[3,6],start="16:00",time="4:00–9:00 PM（最后入场 8:30）",place="Woodland Park Zoo，5500 Phinney Ave N, Seattle",area="Seattle",priceText="未注明（官网分时段票）",level="全年龄｜室外",verdict="推荐",desc="动物园的大型灯笼展，开到明年 1/17。本期 11/23（周一）和 11/26（感恩节）闭馆；周日、周三晚上你最空。11/20 是 21+ 的 Night Owls 夜场，但那晚你有两节已订的课。",src="https://zoo.org/wildlanterns/"),
E(id="xmasmarket",cat="当季活动",title="Seattle Christmas Market（11/20 开幕）",days=[2,3],start="11:30",time="工作日 4:00–9:00 PM，周末 11:30 AM–9:00 PM；11/26 感恩节闭馆",place="Seattle Center（Fisher Pavilion 附近）",area="Seattle",price=6.99,priceText="$6.99 起，网上买票要选 30 分钟入场时段",level="全年龄｜室外市集",verdict="推荐",desc="德式圣诞市集，11/20 开幕，开到 12/26：欧洲摊位、旋转木马、热红酒、每天人工降雪。开幕当晚你有已订的课，周日白天去最从容。",src="https://seattlechristmasmarket.com/"),
E(id="icerink",cat="当季活动",title="Bellevue Downtown Ice Rink",days=[3],start="10:00",time="每天开放到 1/18，每天时间不同（以官网为准）",place="Bellevue Downtown Park，10201 NE 4th St, Bellevue",priceText="未注明（官网买票）",level="全年龄｜有顶棚的室外冰场",verdict="低优先",desc="Bellevue 市中心有顶棚的节日溜冰场，看得到天际线。本周哪天都能去，walk-up 名额有限，最好提前在官网买票。",src="https://bellevueicerink.com/"),
E(id="sumo",cat="当季活动",title="Sumo + Sushi（Konishiki 主持）",days=[1,2,3],time="开场时间页面没写，门开在演出前 1 小时",place="Meydenbauer Center，11100 NE 6th St, Bellevue",price=None,priceText="页面没写价格，分 Viewing Only / Sushi+Show / Front Row / Sky Suite 几档",level="周五、周六 21+，周日全年龄",verdict="低优先",verify=True,desc="相扑表演加寿司便当和文化讲解，前大关小锦主持，官网写已售出 80%。场次 11/20–22（还有 11/28，你那天在拉斯维加斯）。具体开场时间页面没写，周五、周六晚可能撞你的课，周日场最好安排。",src="https://www.sumoandsushi.com/seattle"),
E(id="chanoyu",cat="当季活动",title="Chanoyu: Tea Culture of Japan Demonstration（SAM）",days=[2],start="15:00",time="3:00–4:00 PM",place="Seattle Art Museum，1300 First Ave, Seattle",area="Seattle",priceText="含在博物馆门票里，先到先坐",level="室内｜不提供茶给观众",verdict="低优先",desc="SAM 茶室里的日本茶道示范，每月第二、第三个周六才有，这是今年最后一场（12、1 月没有）。4 点结束赶回 Bellevue 5:00 的固定课比较紧。",src="https://www.seattleartmuseum.org/whats-on/events/chanoyu-tea-culture-of-japan-demonstration-nov-21-26"),
E(id="butoh2026",cat="当季活动",title="Seattle International Butoh Festival 2026",days=[0,1,2,3],start="20:00",time="每晚 8:00 PM（周四免费 Cabaret；周五 Maureen Fleming《AXIS MUNDI》；周六、周日 DAIPAN 演出）",place="YAW Theater，6520 5th Ave S, Seattle（周四在 Pioneer Square 的 TK Artist Lofts）",area="Seattle",price=30,priceText="$30，学生/艺术家 $25，少量 $10 起随心付；周四免费",level="日本舞踏｜室内演出",verdict="低优先",clash=True,desc="日本前卫舞踏的四天艺术节，纽约舞者 Maureen Fleming 的独舞是重头戏。可惜晚上都和你的安排撞：周四 Tina's Jazz、周五已订的两节课、周六 Heels Camp、周日 PopRox《Easy》大师课。",src="https://events.humanitix.com/seattle-international-butoh-festival-2026"),
E(id="westlaketree",cat="可以略过",title="Westlake Park Tree Lighting Celebration",days=[8],start="11:00",time="11:00 AM 开始，5:00 PM 点灯，之后放烟花",place="Westlake Park，Downtown Seattle",area="Seattle",priceText="免费",level="全年龄｜室外",verdict="低优先",clash=True,desc="西雅图市中心的点灯仪式和烟花。撞：你 11/26–11/28 在拉斯维加斯（当晚看 LISA）。",src="https://downtownseattle.org/2026/11/its-a-very-merry-downtown-holiday-season/"),
E(id="snowflakelane",cat="可以略过",title="Snowflake Lane（开幕夜）+ Wintergarden Tree Lighting",days=[8],start="19:00",time="每晚 7:00 PM 游行，开幕夜之后点灯",place="Bellevue Way（NE 4th–NE 8th St），Bellevue",priceText="免费",level="全年龄｜室外",verdict="低优先",clash=True,desc="Bellevue 每晚的人工降雪游行，11/27 开幕，一直到 12/24，回来以后哪晚都能去。开幕夜撞：拉斯维加斯行程（LISA 演唱会）。",src="https://bellevuecollection.com/app/uploads/2026/11/Snowflake-Lane-Press-Release-2026.pdf"),
# ===== concerts =====
E(id="lisa1127",cat="K-pop 演唱会",title="LISA〔VIVA LA LISA〕Las Vegas",days=[8],start="20:00",time="8:00–10:00 PM（Pacific Time）",place="The Colosseum at Caesars Palace，Las Vegas",area="Las Vegas",priceText="你已购票（官网票价未注明）",level="驻场演出｜室内",verdict="首选",booked=True,desc="你 Outlook 日历里已经有，标为已订。BLACKPINK LISA 的拉斯维加斯驻场，Black Friday 当晚。你 11/26–11/28 住 Caesars Palace，走过去就到。",src="https://www.livenation.com/event/1Ad0Z_6Gkmxa3S7/viva-la-lisa"),
dict(old['oneus']),
E(id="wonho0109",cat="K-pop 演唱会",title="WONHO〔2027 World Tour: NOCHE〕",days=[],dateText="1/9 周六（明年）",time="8:00 PM（7:00 开门）",place="The Moore Theatre，1932 2nd Ave, Seattle",area="Seattle",priceText="未注明（STG 购票）",level="全年龄｜站票",verdict="推荐",desc="前 MONSTA X 成员的个人巡演，舞台性感又有力量。时间在本期之外，先预告。",src="https://www.stgpresents.org/events/wonho/"),
]
for e in D:
    if e.get('dateText') is None: e.pop('dateText',None)
    if e.get('days'): e.pop('dateText',None)
    for k in ('booked','clash','verify'):
        if not e.get(k): e.pop(k,None)
ids=[e['id'] for e in D];assert len(ids)==len(set(ids)),[x for x in ids if ids.count(x)>1]
json.dump(D,open('/workspace/radar-new/preview-1118/data-1118.json','w'),ensure_ascii=False,indent=1)
js=',\n'.join(json.dumps(e,ensure_ascii=False,separators=(',',':')) for e in D)
s=s[:i]+'[\n'+js+'\n]'+s[j:]
def sub(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
sub('DATES=["11/12","11/13","11/14","11/15","11/16","11/17","11/18","11/19","11/20"];','DATES=["11/19","11/20","11/21","11/22","11/23","11/24","11/25","11/26","11/27"];')
sub('radar · 11/12–11/20</title>','radar · 11/19–11/27</title>')
sub('<span class="dr">11/12 周四 – 11/20 周五</span>','<span class="dr">11/19 周四 – 11/27 周五</span>')
a=s.index('<h2>★ 本期首选</h2><ul>')+len('<h2>★ 本期首选</h2><ul>');b=s.index('</ul></section>',a)
s=s[:a]+'''
<li class="dance"><b>周四 11/19</b><span>7:00 Tina's Power Jazz</span></li>
<li class="dance"><b>周五 11/20</b><span>6:00 Old School Hiphop + 7:30 KPOP《XXL》（Tina's，已订）</span></li>
<li class="dance"><b>周六 11/21</b><span>11:30 Westlake Heels II/III → 5:00 Tina's Choreography → 7:30 Heels Camp（已订）</span></li>
<li class="dance"><b>周日 11/22</b><span>8:30 PopRox Stray Kids《Easy》Int + Adv</span></li>
<li class="dance"><b>周一 11/23</b><span>8:00 Coffee Dance RIIZE《Siren》</span></li>
<li class="ai"><b>周二 11/24</b><span>Women in AI - Builders Track（AI Tinkerers）</span></li>
<li class="con"><b>周五 11/27</b><span>LISA〔VIVA LA LISA〕拉斯维加斯（已订）</span></li>
'''+s[b:]
fa=s.index('<footer class="foot"><p class="src">');fb=s.index('</p>',fa)
s=s[:fa]+'<footer class="foot"><p class="src">「!」= 时间待核实或与日程冲突 · 已查 Outlook 日历和 iPhone 日历（11/19–11/27）：「✓」= 日历里已有（已订）；冲突 = 和日历事件（含 11/26–11/28 拉斯维加斯行程），或 Tina\'s 固定课（周四 7:00、周五 6:00、周六 5:00）撞时间 · 感恩节周：Westlake 11/26 闭馆，Tina\'s 官网 11/26、11/27 没排固定课 · 本页 11/18（周三）刷新，覆盖 11/19 周四到 11/27 周五（9 天）；舞蹈课时间和位子以各工作室官网为准'+s[fb:]
open(P,'w',encoding='utf-8').write(s)
from collections import Counter
print(len(D),Counter(e['cat'] for e in D),Counter(e['verdict'] for e in D))
