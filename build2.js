const fs=require("fs");
const old=require("/workspace/radar-1031.js");
const CD="https://www.coffeedance.org/book-online",TD="https://app.tinasdancestudios.com/schedule",PR="https://www.poproxdance.com/book-a-class";
const PRP="单次价未注明，新学员特惠 3 小时 $30（上周页面 90 分钟单次 $33）";
// shift existing entries by +2 (Sat 10/31 is now index 2)
let D=old.map(d=>({...d,days:d.days.map(i=>i+2)}));
const byId=Object.fromEntries(D.map(d=>[d.id,d]));
// calendar-aware edits to existing Tina's entries
byId["tina-sat"].desc="你的固定课，官网课表上本周六 10/31 有这节（下周六 11/7 也有）。Outlook 日历里目前还没有这节，可能还没报名，所以不标「已订」。";
byId["tina-thu"].desc="你的周四 7:00 Jazz 固定课，本周课名是 Intermediate Power Jazz。Outlook 日历里还没有 11/5 这节，可能还没报名。和同晚 PopRox 的 Hip Hop 课时间重叠。";
byId["tina-fri"].desc="课表上周五 6:00 只有这一节，应该就是你的固定课，Beginner Plus 级别。Outlook 日历里还没有 11/6 这节，可能还没报名（10/30 那节已经在日历里了）。";
byId["tina-fri"].title="Old School Hiphop - Beginner Plus（Tina's 固定课）";
byId["tina-sat"].title="Intermediate Choreography★★（Tina's 固定课）";
byId["tina-thu"].title="Intermediate Power Jazz（Tina's 固定课）";
byId["cd-pending"].desc="我在官网逐周翻了课表：周六 10/31 只有青少年课，周日 11/1 只有 Dance Foundations 和 Teens Intensive，11/2–11/6 显示没有可约的课。本周前两天有课：周四 10/29 7:10 Jazz: Party Girls（Level all），周五 10/30 7:30 K-pop: Saucin-NEXZ（Level 1–2、chorus），都已单独列出。过几天课表放出后再查一次。";
// multi-day edits
byId["morgue"].days=[1,2,3,8];
byId["morgue"].start="18:00";
byId["morgue"].time="周五 10/30 6:00–11:30 PM；周六 10/31 6:00–11:30 PM；周日 11/1 7:00–10:00 PM；周五 11/6 6:00–11:30 PM（第三方日历，开放日以官网为准）";
byId["fright"].days=[1,2,3];
byId["fright"].start="18:00";
byId["fright"].time="周五 10/30 6:00–10:00 PM；周六 10/31、周日 11/1 2:00–10:00 PM（鬼屋 6:30 / 7:00 开，6 点后不能再入场）";
byId["fright"].desc="乐园永久关闭前的最后三天：两个鬼屋、两个 scare zone、夜晚过山车、现场 DJ，以及喷火吞剑的 Odditorium 和 Insidious Circus 表演。另有 21+ Vampire Bar。11/1 之后不会再有。周五 6:00 开场，和你周五 6:00 的 Tina's 课撞，周末去更合适。";
const N=[
// ===== 已订（Outlook 日历） =====
{id:"tina-1029",cat:"舞蹈课",title:"Intermediate Level Jazz（Tina's）",days:[0],start:"19:00",time:"7:00–8:30 PM",place:"Tina's Dance Studios，655 156th Ave SE, Bellevue",area:"Eastside",price:null,priceText:"价格页面没写，常规用课卡",level:"JAZZ｜Ella",verdict:"推荐",booked:true,desc:"你的周四固定课，Outlook 日历里已经有这节，所以标为已订。这晚其他活动（Coffee Dance、PopRox、Tokyo Kanpai Boys）都和它撞时间。",src:TD},
{id:"tina-1030",cat:"舞蹈课",title:"Old School Hiphop - Beginner Plus（Tina's）",days:[1],start:"18:00",time:"6:00–7:30 PM",place:"Tina's Dance Studios，Bellevue",area:"Eastside",price:null,priceText:"价格页面没写，常规用课卡",level:"HIPHOP｜Akai",verdict:"推荐",booked:true,desc:"你的周五 6:00 课，Outlook 日历里已经有这节（日历里重复了两条，是同一节），所以标为已订。7:30 下课后 Tina's 紧接着有 Kpop - Sunkiss。",src:TD},
{id:"ai4life",cat:"AI 活动",title:"AI4Life Monthly Show and Tell",days:[8],start:"11:30",time:"11:30 AM–1:00 PM",place:"Microsoft Teams 线上会议",area:"Eastside",price:null,priceText:"日历里没写价格",level:"—",verdict:"推荐",booked:true,desc:"你的 Outlook 日历里已有这个线上月度分享，所以标为已订。具体议程日历里没写，我没有核对主办方页面。",src:"https://outlook.live.com/calendar/"},
// ===== 周四 10/29、周五 10/30 的舞蹈课 =====
{id:"tina-sunkiss",cat:"舞蹈课",title:"Kpop - Sunkiss（Tina's）",days:[1],start:"19:30",time:"7:30–9:00 PM",place:"Tina's Dance Studios，655 156th Ave SE, Bellevue",area:"Eastside",price:null,priceText:"价格页面没写（上周页面标 K-pop 体验价 $20，未复核）",level:"级别未注明｜Elsa",verdict:"推荐",desc:"官网只写了课名，歌曲和风格都没写，级别也没标。就在你已订的 6:00–7:30 课之后，不用换地方，下课直接留下最顺。",src:TD},
{id:"cd-1030",cat:"舞蹈课",title:"K-pop: Saucin - NEXZ（Coffee Dance）",days:[1],start:"19:30",time:"7:30–9:00 PM",place:"Coffee Dance，12021 Northup Way Ste 202, Bellevue",area:"Eastside",price:23,priceText:"$23",level:"Level 1–2、Chorus｜Jae",verdict:"低优先",clash:true,desc:"男团 K-pop，但是 Level 1–2 的 chorus 课，对你偏简单。和你已订的 Tina's 6:00–7:30 课首尾相接，两地之间赶不过去，同时段 Tina's 有 Kpop - Sunkiss 更顺。",src:CD},
{id:"cd-1029",cat:"舞蹈课",title:"Jazz: Party Girls - 绿绿（Coffee Dance）",days:[0],start:"19:10",time:"7:10–8:40 PM",place:"Coffee Dance，Bellevue",area:"Eastside",price:23,priceText:"$23",level:"Level all｜YY",verdict:"低优先",clash:true,desc:"全级别 Jazz，偏入门。和你已订的 Tina's 周四 7:00 Jazz 完全重叠。",src:CD},
{id:"pr-1030-adv",cat:"舞蹈课",title:"K-Pop｜Advanced（U-District）",days:[1],start:"20:30",time:"8:30–9:30 PM",place:"PopRox U-District，4571 11th Ave NE, Seattle",area:"Seattle",price:null,priceText:PRP,level:"Advanced｜Daniel (Dragon)",verdict:"推荐",desc:"周五最晚的一节，目前可以直接订，官网没写歌曲和风格。Tina's 7:30 下课，开车到 U-District 8:30 开课勉强来得及，不过就没法上 Tina's 的 Sunkiss 了。",src:PR},
{id:"pr-1030-int",cat:"舞蹈课",title:"K-Pop｜Intermediate（U-District）",days:[1],start:"19:30",time:"7:30–8:30 PM",place:"PopRox U-District，Seattle",area:"Seattle",price:null,priceText:PRP,level:"Intermediate｜Daniel (Dragon)",verdict:"低优先",clash:true,desc:"Intermediate K-pop，目前可以订。可能冲突：和你已订的 Tina's 6:00–7:30 课首尾相接，赶不过去。同一位老师 8:30 还有 Advanced。",src:PR},
{id:"pr-1030-jf",cat:"舞蹈课",title:"Jazz Funk｜Intermediate（Capitol Hill）",days:[1],start:"18:00",time:"6:00–7:00 PM",place:"PopRox Capitol Hill，1429 12th Ave, Seattle",area:"Seattle",price:null,priceText:PRP,level:"Intermediate｜Friday James",verdict:"低优先",clash:true,desc:"Jazz Funk 中级课。和你已订的 Tina's 周五 6:00 课重叠，而且在 Capitol Hill。",src:PR},
{id:"pr-1029-hh",cat:"舞蹈课",title:"Hip Hop｜Intermediate（90 分钟）",days:[0],start:"19:00",time:"7:00–8:30 PM",place:"PopRox Capitol Hill，Seattle",area:"Seattle",price:null,priceText:PRP,level:"Intermediate｜Daniel (Dragon)",verdict:"低优先",clash:true,desc:"传统 hip hop 课，不是 K-pop 男 solo 路线。和你已订的 Tina's 周四 7:00 Jazz 完全重叠。",src:PR},
// ===== 周四、周五 AI =====
{id:"ai-consumer",cat:"AI 活动",title:"AI and Consumer Safety（ACME Brains 等主办的 panel）",days:[0],start:"16:00",time:"4:00–6:00 PM",place:"Bellevue，具体地址页面没写",area:"Eastside",price:null,priceText:"页面没写价格，现场有 Tanoor 提供的餐点",level:"Panel｜Redmond 警察局长、WA 总检察长办公室科技政策经理等",verdict:"推荐",desc:"Seattle AI Week 少数放在 Eastside 的场次：讲 AI 带来的数字安全风险，以及普通人和家庭怎么防护，前后各有一段社交时间。工作日下午 4 点开始，6 点结束，不和你周四 7:00 的课撞。",src:"https://seattleflow.org/event/ai-and-consumer-safety-acme-brains-x-escalon"},
{id:"ai-datasec",cat:"AI 活动",title:"Data Security and Compliance Reporting for Enterprise AI",days:[0],start:"14:00",time:"2:00–3:00 PM",place:"Bellevue 一带，地址页面没定",area:"Eastside",price:0,priceText:"免费（第三方列表），已满员排候补",level:"面向 CISO / CIO 和 AI 应用开发者｜WTIA 协办",verdict:"低优先",desc:"讲企业部署 AI 时怎么应对数据安全和合规报告。页面写已满，只能排候补；周四下午 2 点，上班时间。",src:"https://aievents.now/seattle/events/data-security-and-compliance-reporting-for-enterprise-ai-2026-10-29"},
{id:"ai-halloween-mixer",cat:"AI 活动",title:"AI Halloween Mixer（Seattle AI Week 闭幕派对）",days:[1],start:"18:00",time:"6:00–9:00 PM",place:"Wall & Vine，2505 3rd Ave, Seattle（TF Labs）",area:"Seattle",price:10,priceText:"$10（含餐饮），需主办方审核",level:"纯社交，没有 demo 和 pitch｜TF Labs × Aizii",verdict:"推荐",clash:true,desc:"AI builder 的万圣节派对，鼓励穿装扮，免 demo、免 pitch，纯社交。Luma 页面把日期写成了 Thursday, October 30，但 10/30 是周五，Seattle Flow 也列的是周五 6–9 PM。可能冲突：和你已订的 Tina's 周五 6:00–7:30 课重叠。",src:"https://luma.com/yh1dpllz"},
{id:"ai-closing-hh",cat:"AI 活动",title:"[AI Week] Startup Showcase + Closing Halloween Happy Hour",days:[1],start:"15:00",time:"3:00 PM 开始（结束时间页面没写）",place:"thinkspace Seattle，1700 Westlake Ave N #200, Seattle",area:"Seattle",price:null,priceText:"页面没写价格",level:"Skillsheet、trnout.ai 协办",verdict:"低优先",desc:"Seattle AI Week 官方闭幕派对：3 点开始的新 AI 公司展示，之后是酒水、餐点和万圣节活动，鼓励穿装扮。周五下午开始，如果待到 6 点以后会和你已订的 Tina's 课撞。",src:"https://luma.com/seaaiweek-fri-hh"},
{id:"ai-killswitch",cat:"AI 活动",title:"AI KILL SWITCH: Humans in Control",days:[1],start:"11:30",time:"11:30 AM–2:30 PM",place:"Kirkland，报名后才显示地址",area:"Eastside",price:null,priceText:"页面没写价格（第三方列表标免费）",level:"Panel + 实物 demo｜LumaLogica、Responsible AI Washington",verdict:"低优先",desc:"讲 AI 进入物理世界后怎么让人保持控制权，有 panel、社交，以及 Physical AI Kill Switch 的实物演示。在 Eastside，但周五中午，要上班的话不好去。",src:"https://luma.com/377awir2"},
// ===== 周四、周五 当季 / 日本文化 =====
{id:"bubbleween",cat:"当季活动",title:"Bubbleween（Bubble Planet 万圣节派对）",days:[1,2],start:"21:00",time:"周五 10/30、周六 10/31 9:00 PM–1:00 AM",place:"Bubble Planet，103 110th Ave NE, Bellevue",area:"Eastside",price:null,priceText:"页面没写价格，买票时要选「Halloween Ticket」和 9:00 PM 时段",level:"鼓励穿装扮｜DJ Icarus",verdict:"推荐",desc:"Bubble Planet 第一次办万圣节活动，本地 DJ 现场打碟。在 Bellevue 市中心，周五晚 9 点开始，上完 Tina's 课再去来得及。年龄限制页面没写。",src:"https://www.bellevuedowntown.com/do/bubbleween"},
{id:"kaidan-1030",cat:"当季活动",title:"KAIDAN Returns：日本怪谈现场剧",days:[1],start:"19:30",time:"7:30 PM",place:"Hugo House，1111 E Olive St, Seattle（Capitol Hill）",area:"Seattle",price:null,priceText:"页面没写价格",level:"Za Trans-Pacific Productions",verdict:"推荐",clash:true,desc:"JCCCW 列出的万圣节前夕场：用日本传统说书讲幽灵和妖怪故事，配现场音乐。日本文化加万圣节两样都占。可能冲突：和你已订的 Tina's 6:00–7:30 课首尾相接，赶不过去。",src:"https://www.jcccw.org/nikkei-news/2026/10/8/october-2026-community-events"},
{id:"kanpai",cat:"当季活动",title:"Tokyo Kanpai Boys 英文日本脱口秀",days:[0,1],start:"19:00",time:"周四 10/29 7:00 开门、周五 10/30 6:30 开门（开演时间页面没写）",place:"Laughs Comedy Club，5220 Roosevelt Way NE, Seattle",area:"Seattle",price:null,priceText:"页面没写价格，每人最低消费 2 个菜单项目",level:"18+",verdict:"低优先",clash:true,desc:"四位日本脱口秀演员用英文讲日本约会文化和东西方误会，有酒水和晚餐。两晚都和你已订的 Tina's 课时间撞。",src:"https://www.eventbrite.com/e/comedy-tokyo-kanpai-boys-live-show-is-performed-in-english-tickets-1996311920694"},
{id:"boo",cat:"当季活动",title:"BOO Seattle 万圣节电音节（GRiZ、Subtronics 等）",days:[1,2],start:"17:00",time:"周五 10/30、周六 10/31 5:00 PM 开门，到 1:30 AM",place:"WaMu Theater，800 Occidental Ave S, Seattle",area:"Seattle",price:191.99,priceText:"周五 GA $191.99，周六 GA $204.99，两天 $316.99（Seattle Refined 报道，未在官网核对）",level:"18+",verdict:"低优先",desc:"西雅图最大的万圣节电子音乐节，两个舞台，阵容有 GRiZ、Subtronics、Sara Landry、KAYZO 等。票价高，不是 K-pop 路线，列出来供参考。",src:"https://seattle.boo-halloween.com/"},
{id:"monstermash",cat:"当季活动",title:"Monster Mash Halloween Bash（Bellevue）",days:[1],start:"17:30",time:"5:30–8:00 PM",place:"Northwest Arts Center，9825 NE 24th St, Bellevue",area:"Eastside",price:0,priceText:"免费，不用预约",level:"全年龄，亲子为主",verdict:"低优先",clash:true,desc:"市政府办的亲子万圣节：trick-or-treat、主题活动和手工，另有幼儿游戏室。偏小朋友，而且和你已订的 Tina's 周五 6:00 课撞时间。",src:"https://bellevuewa.gov/events/monster-mash-halloween-bash-0"}
];
D=D.concat(N);
const keys=["id","cat","title","days","dateText","start","time","place","area","price","priceText","level","verdict","clash","verify","booked","desc","src"];
const lines=D.map(d=>{const o={};for(const k of keys)if(d[k]!==undefined)o[k]=d[k];for(const k of Object.keys(d))if(!keys.includes(k))throw new Error("key "+k);return JSON.stringify(o)});
fs.writeFileSync("/workspace/data-1029.js","const DATA=[\n"+lines.join(",\n")+"\n];\n");
console.log(D.length);
