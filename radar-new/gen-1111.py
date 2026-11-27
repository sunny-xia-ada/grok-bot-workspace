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
O('tina-thu12',days=[0],verdict="低优先",clash=True,desc="本周四的 Jazz 固定课，官网课表上有。但这晚已有其他日程，这节先标成冲突。下周四 11/19 那节不受影响。Outlook 里也还没有这节，不标「已订」。"),
O('cd-thu12-energy',days=[0],desc="Level 2 的 K-pop，难度合适，但与已有日程冲突（周四 7:00），也和 Tina's Jazz 固定课完全重叠。"),
O('tina-fri13',days=[1],booked=True,desc="周五 6:00 的固定课，Outlook 日历里已经有这节，已订。Beginner Plus 对你偏轻松，下课直接接 7:30 Lexi 的 K-pop 课。"),
E(id="tina-fri13-xg",cat="舞蹈课",title="KPOP - xg depends（Tina's）",days=[1],start="19:30",time="7:30–9:00 PM",place=TINA,priceText=TP,level="KPOP｜级别未注明｜Lexi",verdict="首选",booked=True,desc="XG 的歌，hip-hop 律动感强，你日历里已经订了，和 6:00 的固定课连着上 3 小时。官网没标级别。",src=TS),
O('cd-fri13-ispy',days=[1],verdict="低优先",desc="男团 NCT WISH 的歌，Level 2，学最后一段副歌，本来很对你口味。可惜和你已订的 KPOP - xg depends（周五 7:30）同一时间，算冲突。"),
O('tina-sat',days=[2],desc="你的周六 5:00 固定课，官网课表上 11/14 有这节。Outlook 日历里还没有，可能还没报名，所以不标「已订」。"),
E(id="cd-sat14-python",cat="舞蹈课",title="Hiphop: Python-Funk（Coffee Dance）",days=[2],start="15:15",time="3:15–4:45 PM",place=CDP,price=23,priceText="$23",level="Level 1–2｜Shirley",verdict="低优先",desc="Level 1–2 的 hip-hop，对你偏轻松。4:45 下课再开到 Tina's 赶 5:00 的固定课很紧，想连上的话要算好路程。",src=CD),
O('pr-ws-chanel',days=[],start="19:30",verdict="低优先",clash=True,desc="Tyla 主题工作坊，Int + Adv 级别，Dance After Dark 和 Jazz Funk 混合，老师 Hiero Saunders。同晚 6:00 的《That Girl》是 Beginner 场。撞：Heels Camp（周六 7:30），时间完全重叠。"),
E(id="tina-sun15-ive",cat="舞蹈课",title="Kpop - Looks Can Kill by IVE（Tina's）",days=[3],start="16:30",time="4:30–6:00 PM",place=TINA,priceText=TP,level="KPOP｜级别未注明｜Zonya",verdict="首选",booked=True,desc="IVE 的新歌，你日历里已经订了。6:00 下课后去 SoDo 看 BOYNEXTDOOR（7:30 开场）时间够。PopRox 同时段的《Circus》和它撞。",src=TS),
O('pr-ws-circus',days=[],start="17:00",verdict="低优先",clash=True,desc="Britney《Circus》Jazz Funk 工作坊，Int + Adv，老师 Friday James。和你已订的 Kpop - Looks Can Kill（周日 4:30–6:00，Bellevue）时间重叠。"),
E(id="pr-ws-itsok",cat="舞蹈课",title="Tate McRae Night! “it’s ok, i’m ok”（PopRox 大师课）",days=[3],start="18:30",time="6:30–8:00 PM",place=PR,area="Seattle",price=33,priceText="$33 或 1.5 个课时（credit）",level="Intermediate｜PopRox 大师课",verdict="低优先",clash=True,desc="Tate McRae 主题的 Intermediate 工作坊，级别合适，但和你日历里的 Boynextdoor 巡演（周日 7:00–9:00 PM）撞了。",src="https://momence.com/l/QQhE0xWn"),
E(id="cd-mon16-ive",cat="舞蹈课",title="K-pop: Looks Can Kill-IVE（Coffee Dance）",days=[4],start="20:00",time="8:00–9:30 PM",place=CDP,price=23,priceText="$23",level="Level 1–2、Chorus｜Dio",verdict="低优先",desc="和你周日在 Tina's 学的是同一首歌，换个老师再练一遍副歌也不错。Level 1–2 偏轻松，周一晚没有冲突。",src=CD),
O('tina-guofeng',days=[5],clash=True,desc="中国风爵士，级别没标，不是 K-pop 路线。撞：Tyla 演唱会（周二整晚有安排）。"),
E(id="cd-tue17-firestarter",cat="舞蹈课",title="K-POP: FIRESTARTER-K/DA（Coffee Dance）",days=[5],start="19:10",time="7:10–8:40 PM",place=CDP,price=23,priceText="$23",level="Level 1–2、Last Chorus｜Rue",verdict="低优先",clash=True,desc="K/DA 的歌，学最后一段副歌，Level 1–2 偏轻松。撞：Tyla 演唱会（周二整晚有安排）。",src=CD),
E(id="cd-wed18-neon",cat="舞蹈课",title="K-POP: NEON-A2OLITE（Coffee Dance）",days=[6],start="20:00",time="8:00–9:30 PM",place=CDP,price=23,priceText="$23",level="Level 2、Last Chorus｜Isha",verdict="推荐",desc="Level 2，学最后一段副歌，难度对你合适，Eastside。周三晚 AI 活动扎堆，想跳舞的话这节最合适。",src=CD),
E(id="tina-thu19",cat="舞蹈课",title="Intermediate Power Jazz（Tina's 固定课）",days=[7],start="19:00",time="7:00–8:30 PM",place=TINA,priceText=TP,level="JAZZ｜Ella",verdict="首选",desc="下周四的 Jazz 固定课，官网课表上有。日历里还没有 11/19 这节，所以不标「已订」。",src=TS),
E(id="cd-thu19-harlys",cat="舞蹈课",title="Jazzfunk: Harlysinhawaii-shirley（Coffee Dance）",days=[7],start="19:10",time="7:10–8:40 PM",place=CDP,price=23,priceText="$23",level="Level all｜yy",verdict="低优先",clash=True,desc="Katy Perry《Harleys in Hawaii》的 Jazz Funk，所有级别。和你周四 7:00 的 Tina's Jazz 固定课完全重叠。",src=CD),
E(id="tina-fri20",cat="舞蹈课",title="Old School Hiphop - Beginner Plus（Tina's 固定课）",days=[8],start="18:00",time="6:00–7:30 PM",place=TINA,priceText=TP,level="HIPHOP｜Akai",verdict="推荐",desc="下周五 6:00 的固定课，官网课表上有。日历里还没有 11/20 这节，所以不标「已订」。",src=TS),
O('pr-ws-easy'),
E(id="cd-mon23-siren",cat="舞蹈课",title="Kpop: Siren-RIIZE（Coffee Dance）",days=[],dateText="11/23 周一",time="8:00–9:30 PM",place=CDP,price=23,priceText="$23",level="Level 2、Last Chorus｜Dio",verdict="推荐",desc="RIIZE 的男团歌，Level 2，Eastside，很对你的路线。时间在本期之外，先预告。",src=CD),
O('pr-ws-2on'),
O('pr-prog-fire'),
# ---- AI ----
O('dremio',days=[0],start="16:00",priceText="免费（Luma）",desc="Eastside 的 AI 数据架构 meetup：Iceberg 现状和用 PuppyGraph 给 agent 建本体图，演讲加社交。6:30 结束，你 7:00 另有安排，时间上刚好接得上；4 点开始，上班的话要提前走。"),
E(id="claude-bellevue",cat="AI 活动",title="Claude Builders Bellevue Monthly Event",days=[2],start="11:00",time="11:00 AM–2:00 PM",place="Capital One Café，400 Bellevue Way NE, Bellevue",priceText="免费（Luma 显示已满）",level="带电脑 co-working｜AI builder 社群",verdict="低优先",desc="每月一次的 Eastside AI builder 共同工作时间，带电脑做自己的项目、认识本地 AI 圈的人。Luma 现在显示名额已满，想去可以看看有没有候补。周末停车免费。",src="https://luma.com/iz3quk41"),
O('agentic1117',days=[],start="17:00",verdict="低优先",clash=True,time="5:00–8:30 PM",priceText="免费，需主办方审核（Luma 显示已满）",desc="你之前想去的那个系列，这次在 Bellevue Databricks 办公室，讲 Genie Agents 怎么用 eval 和监控保证质量，以及用 Neon Realtime 做 agentic app。Luma 现在显示已满。撞：Tyla 演唱会（周二 5:00 起整晚有安排），去不了这场。"),
O('langchain',days=[],start="17:45",verdict="首选",time="5:45–8:00 PM",desc="LangChain 第一次在西雅图办 meetup：CEO Harrison Chase 讲怎么让 agent 持续改进，再和 Expedia 的首席 AI 官对谈 agent 上生产。纯线下、不录播，要审核，想去尽早申请。周三晚 AI 活动扎堆，这场分量最重。"),
E(id="aitk1118",cat="AI 活动",title="Agents as Teammates（AI Tinkerers Seattle）",days=[6],start="18:00",time="6:00–9:00 PM",place="Seattle，确认参加后才给地址",area="Seattle",priceText="未注明，需主办方审核",level="10 分钟 demo｜AI 同事上生产的实战",verdict="推荐",desc="AI Tinkerers 这个月的场：把 agent 当队友用的真实 demo，讲权限、成本、失败案例和监控，限 50 人。和同晚的 LangChain meetup 时间重叠，二选一。",src="https://seattle.aitinkerers.org/p/agents-as-teammates"),
E(id="postalley",cat="AI 活动",title="Seattle AI Meetup - Post Alley",days=[6],start="17:00",time="5:00–8:00 PM（6:00 开始 demo）",place="Downtown Seattle，报名通过后才给地址",area="Seattle",priceText="免费，需主办方审核",level="AI 实用案例和新工具 demo",verdict="低优先",desc="原来是 React 开发者 meetup，现在全是 AI demo，偏轻松社交。和同晚的 LangChain、AI Tinkerers 撞，优先级排在它们后面。",src="https://luma.com/1fwr60j0"),
E(id="belle-showcase",cat="AI 活动",title="Seattle AI Startup Showcase in Nov（B.E.L.L.E）",days=[8],start="13:00",time="1:00–4:30 PM",place="Bellevue，报名后才给具体地址",price=20,priceText="$20（Luma），早鸟票已售完",level="AI 创业项目路演｜评委点评",verdict="低优先",desc="Bellevue 的 AI 创业路演，评委有投资人和 Microsoft 的 AI 产品负责人。工作日下午，偏创业圈社交。",src="https://luma.com/gh5ywook"),
O('wia1124'),
# ---- seasonal ----
O('lanterns',days=[1],title="WildLanterns（Woodland Park Zoo 灯会）",desc="动物园的大型灯笼展，11/13 开幕，持续到明年 1/17。开幕夜你 6:00–9:00 有两节已订的课，不急的话挑之后的晚上去，开放时间以官网为准。"),
E(id="icerink",cat="当季活动",title="Bellevue Downtown Ice Rink（开幕）",days=[1],start="10:00",time="11/13 开幕，每天开放到 1/18，每天时间不同（以官网为准）",place="Bellevue Downtown Park，10201 NE 4th St, Bellevue",priceText="第三方列表：工作日 $16、周末 $22，部分周一 $12（含租鞋）",level="全年龄｜有顶棚的室外冰场",verdict="推荐",desc="Bellevue 市中心的节日溜冰场，有顶棚，看得到天际线，11/13 开幕。walk-up 名额有限，最好提前在官网买票。",src="https://bellevueicerink.com/"),
E(id="ayamekai",cat="当季活动",title="Ayame Kai Holiday Market",days=[2],start="10:00",time="10:00 AM–3:00 PM",place="Tukwila Community Center，12424 42nd Ave S, Tukwila",area="Seattle",priceText="未注明",level="50 多个摊位｜手作、亚洲风小物、烘焙义卖",verdict="低优先",desc="日裔社区的年度节日市集，收入支持 Keiro Northwest 的长者照护。离 Bellevue 有点远，3 点结束，来得及回去上 5:00 的课。",src="https://www.jcccw.org/nikkei-news/november-2026-community-events"),
O('chanoyu',days=[2],start="15:00",dateText=None,desc="SAM 茶室里的日本茶道示范，观众不喝茶，含在博物馆门票里。每月第二、第三个周六都有（11/21 还有一场）。4 点结束赶回 Bellevue 5:00 的固定课有点紧。",src="https://www.seattleartmuseum.org/whats-on/events/chanoyu-tea-culture-of-japan-demonstration-nov-14-26"),
E(id="sankai",cat="当季活动",title="Sankai Juku “KOSA – Between Two Mirrors”",days=[5],start="19:30",time="7:30 PM（6:30 开门）",place="The Moore Theatre，1932 2nd Ave, Seattle",area="Seattle",priceText="官网未注明（Ticketmaster 购票）",level="对号入座｜全年龄",verdict="低优先",clash=True,desc="日本舞踏（Butoh）名团山海塾的西雅图演出，七位舞者，画面感很强。跳舞的人看会很有收获。撞：Tyla 演唱会（周二整晚有安排）。",src="https://www.stgpresents.org/events/sankai-juku/"),
E(id="xmasmarket",cat="当季活动",title="Seattle Christmas Market（开幕）",days=[8],start="16:00",time="工作日 4:00–9:00 PM，周末 11:30 AM–9:00 PM",place="Seattle Center（Fisher Pavilion 附近）",area="Seattle",price=6.99,priceText="$6.99 起，网上买票要选 30 分钟入场时段",level="全年龄",verdict="推荐",desc="德式圣诞市集，11/20 开幕。开幕当天你 6:00 有 Tina's 固定课，周末白天去更从容。",src="https://seattlechristmasmarket.com/"),
O('sumo',days=[8],dateText=None,desc="相扑表演加寿司便当和文化讲解，Eastside 的日本文化活动，11/20–22、11/28 有场次。官网写已售出 70%。开场时间页面没写，周五场可能和 Tina's 6:00 固定课撞，周日场全年龄、更好安排。"),
# ---- concerts ----
O('bnd',days=[3],start="19:30",dateText=None,verdict="首选",booked=True,desc="你日历里已经有「Boynextdoor 巡演」，标为已订。ZICO 公司 KOZ 的男团，第一次世界巡演，场地小、离舞台近。下午 Tina's 的 IVE 课 6:00 下课，开去 SoDo 来得及。"),
O('katseye',days=[5],start="20:00",dateText=None,clash=True,desc="全球女团的 arena 巡演，严格说不算韩团，但走 K-pop 训练体系，看个人喜好。撞：Tyla 演唱会（同晚你已经有演唱会安排）。"),
O('oneus'),
]
for e in D:
    if e.get('dateText') is None: e.pop('dateText',None)
    if e.get('days'): e.pop('dateText',None)
    for k in ('booked','clash','verify'):
        if not e.get(k): e.pop(k,None)
# fix days for O() entries that I left days=[] but are in-window
fix={'pr-ws-chanel':[2],'pr-ws-circus':[3],'agentic1117':[5],'langchain':[6]}
for e in D:
    if e['id'] in fix: e['days']=fix[e['id']]; e.pop('dateText',None)
ids=[e['id'] for e in D];assert len(ids)==len(set(ids))
js=',\n'.join(json.dumps(e,ensure_ascii=False,separators=(',',':')) for e in D)
s=s[:i]+'[\n'+js+'\n]'+s[j:]
def sub(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
sub('const DAYS=["周四","周五","周六","周日","周一","周二","周三","周四","周五"],SD=["四","五","六","日","一","二","三","四","五"],DATES=["11/5","11/6","11/7","11/8","11/9","11/10","11/11","11/12","11/13"];',
    'const DAYS=["周四","周五","周六","周日","周一","周二","周三","周四","周五"],SD=["四","五","六","日","一","二","三","四","五"],DATES=["11/12","11/13","11/14","11/15","11/16","11/17","11/18","11/19","11/20"];')
sub('radar · 11/5–11/13</title>','radar · 11/12–11/20</title>')
sub('<span class="dr">11/5 周四 – 11/13 周五</span>','<span class="dr">11/12 周四 – 11/20 周五</span>')
a=s.index('<h2>★ 本期首选</h2><ul>')+len('<h2>★ 本期首选</h2><ul>');b=s.index('</ul></section>',a)
s=s[:a]+'''
<li class="dance"><b>周五 11/13</b><span>7:30 Tina's KPOP《xg depends》（已订）</span></li>
<li class="dance"><b>周六 11/14</b><span>5:00 Tina's Intermediate Choreography</span></li>
<li class="dance"><b>周日 11/15</b><span>4:30 Tina's Kpop《Looks Can Kill》（已订）</span></li>
<li class="con"><b>周日 11/15</b><span>BOYNEXTDOOR 演唱会（已订）</span></li>
<li class="ai"><b>周四 11/12</b><span>Dremio Open Lakehouse + AI（Bellevue，4–6:30）</span></li>
<li class="ai"><b>周三 11/18</b><span>LangChain Seattle Meetup（Harrison Chase）</span></li>
<li class="dance"><b>周四 11/19</b><span>7:00 Tina's Power Jazz</span></li>
'''+s[b:]
fa=s.index('<footer class="foot"><p class="src">');fb=s.index('</p>',fa)
s=s[:fa]+'<footer class="foot"><p class="src">「!」= 时间待核实或与日程冲突 · 已查 Outlook 和 iPhone 日历（11/12–11/20）：「✓」= 日历里已有（已订）；冲突 = 和日历事件，或 Tina\'s 固定课（周四 7:00、周五 6:00、周六 5:00）撞时间 · 本页 11/11（周三）刷新，覆盖 11/12 周四到 11/20 周五（9 天）；舞蹈课时间和位子以各工作室官网为准'+s[fb:]
open(P,'w',encoding='utf-8').write(s)
from collections import Counter
print(len(D),Counter(e['cat'] for e in D),Counter(e['verdict'] for e in D))
print('in-window',sum(1 for e in D if e.get('days')))
