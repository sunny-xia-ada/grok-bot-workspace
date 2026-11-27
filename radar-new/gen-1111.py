import json,re
P='/workspace/seattle-events/index.html'
s=open(P,encoding='utf-8').read()
i=s.find('const DATA=')+11;j=s.find('];',i)+1
old={e['id']:e for e in json.loads(s[i:j])}
TINA="Tina’s Dance Studios, 655 156th Ave SE, Bellevue";TS="https://app.tinasdancestudios.com/schedule"
CD="https://www.coffeedance.org/book-online";CDP="Coffee Dance, 12021 Northup Way Ste 202, Bellevue"
PR="PopRox Dance Studio Capitol Hill, 1429 12th Ave, Seattle(Studio Biggie)"
TP=" Price not listed on the page; usually billed to a class card"
def E(**k):
    k.setdefault('area','Eastside');k.setdefault('price',None);k.setdefault('level','—');return k
def O(id,**k):
    e=dict(old[id]);e.update(k);return e
D=[
# ---- dance ----
O('tina-thu12',days=[0],verdict=" Low priority",clash=True,desc=" this Thu   Jazz regular class, listed on the official schedule. but you already have something else that evening, so this is marked as a conflict for now.next Thursday 11/19  that  festival is unaffected. Outlook  in  also not yet this class,  not  flagged as booked. "),
O('cd-thu12-energy',days=[0],desc="Level 2   K-pop, the level is a good fit, but it conflicts with an existing plan(Thu 7:00),  also  and  Tina’s Jazz regular class fully overlaps. "),
O('tina-fri13',days=[1],booked=True,desc=" Fri 6:00   regular class, already on the Outlook calendar, Booked. Beginner Plus a bit easy for you, goes straight into 7:30 Lexi   K-pop class. "),
E(id="tina-fri13-xg",cat=" Dance class",title="KPOP - xg depends(Tina’s)",days=[1],start="19:30",time="7:30–9:00 PM",place=TINA,priceText=TP,level="KPOP｜level not listed｜Lexi",verdict=" Top pick",booked=True,desc="XG song, hip-hop groove feel strong, you on the calendar already booked,  and  6:00   regular class take them back-to-back 3  hours. official site not flagged level. ",src=TS),
O('cd-fri13-ispy',days=[1],verdict=" Low priority",desc=" boy group NCT WISH song, Level 2, learn the last chorus,  this  come very much your taste.  can regret and the one you already booked,  KPOP - xg depends(Fri 7:30)at the same time, counts as a conflict. "),
O('tina-sat',days=[2],desc=" your Saturday 5:00 regular class, official site schedule  on 11/14  has  this class. not yet on the Outlook calendar, you may not have signed up yet, so it’s not flagged as booked. "),
E(id="cd-sat14-python",cat=" Dance class",title="Hiphop: Python-Funk(Coffee Dance)",days=[2],start="15:15",time="3:15–4:45 PM",place=CDP,price=23,priceText="$23",level="Level 1–2｜Shirley",verdict=" Low priority",desc="Level 1–2   hip-hop, a bit easy for you. 4:45 below after class, drive to Tina’s  rush 5:00   regular class  very  tight, if you want to go back-to-back, budget the travel time. ",src=CD),
O('pr-ws-chanel',days=[],start="19:30",verdict=" Low priority",clash=True,desc="Tyla theme workshop, Int + Adv level, Dance After Dark  and  Jazz Funk mixed, instructor Hiero Saunders. the same night 6:00  “That Girl” is  Beginner  event.  conflicts with: Heels Camp(Sat 7:30), time fully overlaps. "),
E(id="tina-sun15-ive",cat=" Dance class",title="Kpop - Looks Can Kill by IVE(Tina’s)",days=[3],start="16:30",time="4:30–6:00 PM",place=TINA,priceText=TP,level="KPOP｜level not listed｜Zonya",verdict=" Top pick",booked=True,desc="IVE new song, you on the calendar already booked. 6:00 below after class  go  SoDo see BOYNEXTDOOR(7:30 opening)time enough. PopRox the same time slot  “Circus” and it conflicts with. ",src=TS),
O('pr-ws-circus',days=[],start="17:00",verdict=" Low priority",clash=True,desc="Britney“Circus”Jazz Funk workshop, Int + Adv, instructor Friday James. and the one you already booked,  Kpop - Looks Can Kill(Sun 4:30–6:00, Bellevue)times overlap. "),
E(id="pr-ws-itsok",cat=" Dance class",title="Tate McRae Night! “it’s ok, i’m ok” (PopRox master class)",days=[3],start="18:30",time="6:30–8:00 PM",place=PR,area="Seattle",price=33,priceText="$33 or 1.5 class sessions(credit)",level="Intermediate｜PopRox master class",verdict=" Low priority",clash=True,desc="Tate McRae theme   Intermediate workshop, level suitable,  but and your on the calendar   Boynextdoor tour(Sun 7:00–9:00 PM) conflicts with  . ",src="https://momence.com/l/QQhE0xWn"),
E(id="cd-mon16-ive",cat=" Dance class",title="K-pop: Looks Can Kill-IVE(Coffee Dance)",days=[4],start="20:00",time="8:00–9:30 PM",place=CDP,price=23,priceText="$23",level="Level 1–2, Chorus｜Dio",verdict=" Low priority",desc=" and your Sun at Tina’s study  is  the same song, try another instructor it’s also fine to run the chorus one more time. Level 1–2 on the relaxed side, Mon evening has no conflict. ",src=CD),
O('tina-guofeng',days=[5],clash=True,desc=" Chinese-style jazz, level not flagged, is not K-pop line.  conflicts with: Tyla concert(Tue you have plans all evening). "),
E(id="cd-tue17-firestarter",cat=" Dance class",title="K-POP: FIRESTARTER-K/DA(Coffee Dance)",days=[5],start="19:10",time="7:10–8:40 PM",place=CDP,price=23,priceText="$23",level="Level 1–2, Last Chorus｜Rue",verdict=" Low priority",clash=True,desc="K/DA song, learn the last chorus, Level 1–2 on the relaxed side.  conflicts with: Tyla concert(Tue you have plans all evening). ",src=CD),
E(id="cd-wed18-neon",cat=" Dance class",title="K-POP: NEON-A2OLITE(Coffee Dance)",days=[6],start="20:00",time="8:00–9:30 PM",place=CDP,price=23,priceText="$23",level="Level 2, Last Chorus｜Isha",verdict=" Recommended",desc="Level 2, learn the last chorus, difficulty  for  you suitable, Eastside. Wed  evening AI event crowded together,  want  dance  dance if so this class  most suitable. ",src=CD),
E(id="tina-thu19",cat=" Dance class",title="Intermediate Power Jazz(Tina’s regular class)",days=[7],start="19:00",time="7:00–8:30 PM",place=TINA,priceText=TP,level="JAZZ｜Ella",verdict=" Top pick",desc=" next Thursday   Jazz regular class, listed on the official schedule. not yet on the calendar 11/19 this class, so it’s not flagged as booked. ",src=TS),
E(id="cd-thu19-harlys",cat=" Dance class",title="Jazzfunk: Harlysinhawaii-shirley(Coffee Dance)",days=[7],start="19:10",time="7:10–8:40 PM",place=CDP,price=23,priceText="$23",level="Level all｜yy",verdict=" Low priority",clash=True,desc="Katy Perry“Harleys in Hawaii”  Jazz Funk,   has  level. and your Thu 7:00   Tina’s Jazz regular class fully overlaps. ",src=CD),
E(id="tina-fri20",cat=" Dance class",title="Old School Hiphop - Beginner Plus(Tina’s regular class)",days=[8],start="18:00",time="6:00–7:30 PM",place=TINA,priceText=TP,level="HIPHOP｜Akai",verdict=" Recommended",desc=" next Friday 6:00   regular class, listed on the official schedule. not yet on the calendar 11/20 this class, so it’s not flagged as booked. ",src=TS),
O('pr-ws-easy'),
E(id="cd-mon23-siren",cat=" Dance class",title="Kpop: Siren-RIIZE(Coffee Dance)",days=[],dateText="11/23 Mon",time="8:00–9:30 PM",place=CDP,price=23,priceText="$23",level="Level 2, Last Chorus｜Dio",verdict=" Recommended",desc="RIIZE   boy group song, Level 2, Eastside,  very  for your line. time at This edition and later, a preview first. ",src=CD),
O('pr-ws-2on'),
O('pr-prog-fire'),
# ---- AI ----
O('dremio',days=[0],start="16:00",priceText=" free(Luma)",desc="Eastside   AI data architecture meetup: Iceberg current state and  use PuppyGraph give agent  build  this body image, talk plus social. 6:30 end, you have something else at 7:00, which connects just in time; 4  tap start, you would need to leave work early. "),
E(id="claude-bellevue",cat=" AI event",title="Claude Builders Bellevue Monthly Event",days=[2],start="11:00",time="11:00 AM–2:00 PM",place="Capital One Café, 400 Bellevue Way NE, Bellevue",priceText=" free(Luma shows it is full)",level=" bring  electric brain co-working｜AI builder community",verdict=" Low priority",desc=" monthly Eastside AI builder  total  same  work  work time, bring a laptop and work on your own project,  confirm recognize local AI circle  people. Luma now at show name amount full,  want  go  can   see  see  has  no waitlist. weekend parking free. ",src="https://luma.com/iz3quk41"),
O('agentic1117',days=[],start="17:00",verdict=" Low priority",clash=True,time="5:00–8:30 PM",priceText=" free, requires host approval(Luma shows it is full)",desc=" that series you wanted to go to,  this  times at Bellevue Databricks office,  talk Genie Agents  how   use eval  and monitoring and quality amount, and  use Neon Realtime  make agentic app. Luma now at show full.  conflicts with: Tyla concert(Tue 5:00 on you have plans all evening),  go  not   this  event. "),
O('langchain',days=[],start="17:45",verdict=" Top pick",time="5:45–8:00 PM",desc="LangChain No. one  times at Seattle handle meetup: CEO Harrison Chase talks about how to let agent continuous improvement,  then  and  Expedia  first seat AI official  for talk agent  on  student production. pure  line below,  not  record broadcast,  need approval,  want  go fully morning apply please. Wed  evening AI event crowded together,  this  event   amount  most again. "),
E(id="aitk1118",cat=" AI event",title="Agents as Teammates(AI Tinkerers Seattle)",days=[6],start="18:00",time="6:00–9:00 PM",place="Seattle,  confirm  confirm participate plus  after  only then give address",area="Seattle",priceText=" not listed, requires host approval",level="10  minutes demo｜AI real production stories from teammates",verdict=" Recommended",desc="AI Tinkerers this    event:   agent when team  friend  use   truly real demo,  talk permission,  become  this, failure cases example  and monitoring, limit 50  people. and the same night   LangChain meetup times overlap, pick one of the two. ",src="https://seattle.aitinkerers.org/p/agents-as-teammates"),
E(id="postalley",cat=" AI event",title="Seattle AI Meetup - Post Alley",days=[6],start="17:00",time="5:00–8:00 PM(6:00 start demo)",place="Downtown Seattle, registration only given after you’re accepted address",area="Seattle",priceText=" free, requires host approval",level="AI practical cases and new tools demo",verdict=" Low priority",desc=" original come  is  React developers meetup, now at  full  is  AI demo, on the relaxed side social. and the same night   LangChain, AI Tinkerers  conflicts with, excellent first  level schedule at it s later. ",src="https://luma.com/1fwr60j0"),
E(id="belle-showcase",cat=" AI event",title="Seattle AI Startup Showcase in Nov(B.E.L.L.E)",days=[8],start="13:00",time="1:00–4:30 PM",place="Bellevue, registration  after  only then give specific address",price=20,priceText="$20(Luma),  morning  bird  ticket Sold  done",level="AI create work project road  perform｜judges' comments",verdict=" Low priority",desc="Bellevue   AI startup pitch, judges has investment people  and  Microsoft   AI product lead people. weekdays afternoon, more of a startup crowd social. ",src="https://luma.com/gh5ywook"),
O('wia1124'),
# ---- seasonal ----
O('lanterns',days=[1],title="WildLanterns(Woodland Park Zoo lantern festival)",desc=" a large lantern festival at the zoo, 11/13 opening, ongoing to bright year 1/17. on opening night you 6:00–9:00  has  two classes Booked class, if it’s not urgent, pick a later evening, open time confirm on the official site. "),
E(id="icerink",cat=" Seasonal event",title="Bellevue Downtown Ice Rink(opening)",days=[1],start="10:00",time="11/13 opening, every day open  to 1/18, every day time different(confirm on the official site)",place="Bellevue Downtown Park, 10201 NE 4th St, Bellevue",priceText=" third-party listing: weekdays $16, weekend $22, part Mon $12(includes rental shoes)",level=" all ages｜a covered outdoor ice rink",verdict=" Recommended",desc="Bellevue a downtown holiday ice rink,  has canopy, see  get  to  days inter line, 11/13 opening. walk-up name amount has limit,  most  good mention before at official site buy tickets. ",src="https://bellevueicerink.com/"),
E(id="ayamekai",cat=" Seasonal event",title="Ayame Kai Holiday Market",days=[2],start="10:00",time="10:00 AM–3:00 PM",place="Tukwila Community Center, 12424 42nd Ave S, Tukwila",area="Seattle",priceText=" not listed",level="50  many  stall spots｜hand  work, Asia continent  style  small item, bake sale sell",verdict=" Low priority",desc=" an annual festival in the Japanese-American community market,  collect  enter support Keiro Northwest   long  person  photo protect.  leave Bellevue  has  tap  far, 3  tap end,  come  get  and  back  go  on 5:00 class. ",src="https://www.jcccw.org/nikkei-news/november-2026-community-events"),
O('chanoyu',days=[2],start="15:00",dateText=None,desc="SAM a Japanese tea-ceremony demonstration in the tea room, audience not  drink  tea, includes at museum tickets  in.  each   No. two, No. three   Sat  all  has (11/21 also an event). 4  tap end rush back Bellevue 5:00   regular class  has  tap  tight. ",src="https://www.seattleartmuseum.org/whats-on/events/chanoyu-tea-culture-of-japan-demonstration-nov-14-26"),
E(id="sankai",cat=" Seasonal event",title="Sankai Juku “KOSA – Between Two Mirrors”",days=[5],start="19:30",time="7:30 PM(6:30 doors)",place="The Moore Theatre, 1932 2nd Ave, Seattle",area="Seattle",priceText=" official site not listed(Ticketmaster buy tickets)",level=" for  number  enter  seat｜all ages",verdict=" Low priority",clash=True,desc="  this  dance step (Butoh) name  group  mountain  sea school  Seattle performance,  seven  spots  dance  person, visuals  feel  very strong.  dance  dance   people see  will  very  has  collect get.  conflicts with: Tyla concert(Tue you have plans all evening). ",src="https://www.stgpresents.org/events/sankai-juku/"),
E(id="xmasmarket",cat=" Seasonal event",title="Seattle Christmas Market(opening)",days=[8],start="16:00",time=" weekdays 4:00–9:00 PM, weekend 11:30 AM–9:00 PM",place="Seattle Center(Fisher Pavilion attach near)",area="Seattle",price=6.99,priceText="$6.99 on, web  on buy tickets  need  choose 30  minutes admission time slot",level=" all ages",verdict=" Recommended",desc=" virtue style  saint  Christmas market, 11/20 opening. opening that day you 6:00  has  Tina’s regular class, weekend Daytime  go  more  from capacity. ",src="https://seattlechristmasmarket.com/"),
O('sumo',days=[8],dateText=None,desc=" sumo, sushi bento, and a culture talk, Eastside Japanese Culture event, 11/20–22, 11/28  has  event  times. official site  write Sold  out 70%. opening time not listed on the page, Fri  event may  and  Tina’s 6:00 regular class  conflicts with, Sun  event all ages,  more  good plans. "),
# ---- concerts ----
O('bnd',days=[3],start="19:30",dateText=None,verdict=" Top pick",booked=True,desc=" you on the calendar already have“Boynextdoor tour”,  flag  for Booked. ZICO company KOZ   boy group, the first world tour, the venue is small, close to the stage. afternoon Tina’s   IVE class 6:00 below class, open  go  SoDo  come  get  and. "),
O('katseye',days=[5],start="20:00",dateText=None,clash=True,desc=" worldwide girl group   arena tour, strictly speaking, not a K-pop group, but going K-pop training system, see personal taste.  conflicts with: Tyla concert(the same night you already have concert plans). "),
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
sub('const DAYS=[" Thu"," Fri"," Sat"," Sun"," Mon"," Tue"," Wed"," Thu"," Fri"],SD=[" four"," five"," six"," "," one"," two"," three"," four"," five"],DATES=["11/5","11/6","11/7","11/8","11/9","11/10","11/11","11/12","11/13"];',
    'const DAYS=[" Thu"," Fri"," Sat"," Sun"," Mon"," Tue"," Wed"," Thu"," Fri"],SD=[" four"," five"," six"," "," one"," two"," three"," four"," five"],DATES=["11/12","11/13","11/14","11/15","11/16","11/17","11/18","11/19","11/20"];')
sub('radar  ·  11/5–11/13</title>','radar  ·  11/12–11/20</title>')
sub('<span class="dr">11/5 Thu – 11/13 Fri </span>','<span class="dr">11/12 Thu – 11/20 Fri </span>')
a=s.index('<h2>★ This edition Top pick </h2><ul>')+len('<h2>★ This edition Top pick </h2><ul>');b=s.index('</ul></section>',a)
s=s[:a]+'''
<li class="dance"><b> Fri 11/13</b><span>7:30 Tina’s KPOP“xg depends”(Booked)</span></li>
<li class="dance"><b> Sat 11/14</b><span>5:00 Tina’s Intermediate Choreography</span></li>
<li class="dance"><b> Sun 11/15</b><span>4:30 Tina’s Kpop“Looks Can Kill”(Booked)</span></li>
<li class="con"><b> Sun 11/15</b><span>BOYNEXTDOOR concert(Booked)</span></li>
<li class="ai"><b> Thu 11/12</b><span>Dremio Open Lakehouse + AI(Bellevue, 4–6:30)</span></li>
<li class="ai"><b> Wed 11/18</b><span>LangChain Seattle Meetup(Harrison Chase)</span></li>
<li class="dance"><b> Thu 11/19</b><span>7:00 Tina’s Power Jazz</span></li>
'''+s[b:]
fa=s.index('<footer class="foot"><p class="src">');fb=s.index('</p>',fa)
s=s[:fa]+'<footer class="foot"><p class="src">"!"= time To confirm or conflicts with your calendar  ·  already checked Outlook  and  iPhone calendar(11/12–11/20): "✓"= on the calendar already have(Booked); conflict =  and  calendar event, or Tina\'s regular class(Thu 7:00, Fri 6:00, Sat 5:00)time conflict  ·  this page 11/11(Wed)refresh, covers 11/12 Thu  to 11/20 Fri(9  days); Dance class time  and  spots according to each studio official site is authoritative'+s[fb:]
open(P,'w',encoding='utf-8').write(s)
from collections import Counter
print(len(D),Counter(e['cat'] for e in D),Counter(e['verdict'] for e in D))
print('in-window',sum(1 for e in D if e.get('days')))
