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
E(id="tina-thu5",cat=" Dance class",title="Intermediate Power Jazz(Tina’s regular class)",days=[0],start="19:00",time="7:00–8:30 PM",place=TINA,priceText=TP,level="JAZZ｜Ella",verdict=" Top pick",booked=True,desc=" your Thu 7:00 Jazz regular class, already on the Outlook calendar, Booked. the same night Coffee Dance 7:10 class  and it conflicts with. ",src=TS),
E(id="tina-fri6",cat=" Dance class",title="Old School Hiphop - Beginner Plus(Tina’s regular class)",days=[1],start="18:00",time="6:00–7:30 PM",place=TINA,priceText=TP,level="HIPHOP｜Akai",verdict=" Recommended",booked=True,desc=" Fri 6:00   regular class, on the calendar already have, Booked. Beginner Plus a bit easy for you, when work  hit basics. goes straight into 7:30 Lexi   Choreography class. ",src=TS),
E(id="tina-lexi",cat=" Dance class",title="Choreography by Lexi(Tina’s)",days=[1],start="19:30",time="7:30–9:00 PM",place=TINA,priceText=TP,level=" level not listed｜Lexi",verdict=" Recommended",booked=True,desc=" this Fri  new  plus   one class Choreography class, schedule at you 6:00 regular class later, you on the calendar already booked,  can  even on 3  hours. official site not listed style, level  and  song,  go of before  can   ask  one below. ",src=TS),
E(id="tina-sat",cat=" Dance class",title="Intermediate Choreography★★(Tina’s regular class)",days=[2],start="17:00",time="5:00–6:30 PM",place=TINA,priceText=TP,level="HIPHOP｜Darina",verdict=" Top pick",desc=" your Saturday 5:00 regular class, official site schedule  on 11/7  has  this class. not yet on the Outlook calendar, you may not have signed up yet, so it’s not flagged as booked. ",src=TS),
E(id="tina-sun-kpop",cat=" Dance class",title="Kpop - Tambourine by Eve(Tina’s)",days=[3],start="16:30",time="4:30–6:00 PM",place=TINA,priceText=TP,level="KPOP｜level not listed｜Zonya",verdict=" Top pick",booked=True,desc=" these few days Tina’s the only class K-pop, you on the calendar already booked. official site not flagged level  and  style.  same  one time slot PopRox   Vogue workshop  and it conflicts with. ",src=TS),
E(id="cd-thu5-hearts",cat=" Dance class",title="K-pop: Iconic Heart-Hearts2hearts(Coffee Dance)",days=[0],start="19:10",time="7:10–8:40 PM",place=CDP,price=23,priceText="$23",level="Level 1–2, Chorus｜Isha",verdict=" Low priority",clash=True,desc=" girl group song, Level 1–2, a bit easy for you. and the one you already booked,  Intermediate Power Jazz(Thu 7:00)fully overlaps. ",src=CD),
E(id="cd-fri6-hush",cat=" Dance class",title="K-pop: Hush-XLOV(Coffee Dance)",days=[1],start="19:30",time="7:30–9:00 PM",place=CDP,price=23,priceText="$23",level="Level 1–2, Chorus｜Taylor",verdict=" Low priority",clash=True,desc="Level 1–2,  a bit simple single. and the one you already booked,  Choreography by Lexi(Fri 7:30)at the same time, counts as a conflict. ",src=CD),
E(id="cd-mon9-young",cat=" Dance class",title="Pop: Young and Dumb-GirlSet(Coffee Dance)",days=[4],start="19:45",time="7:45–9:15 PM",place=CDP,price=23,priceText="$23",level="Level 1, Chorus｜Dio",verdict=" Low priority",desc="Level 1   girl group pop, a bit easy for you, is not men’s solo groove line. Mon evening has no conflict, worth considering if you want one more class. ",src=CD),
E(id="cd-tue10-canada",cat=" Dance class",title="Jazz Funk: Canada Dry-Troye Sivan(Coffee Dance)",days=[5],start="19:10",time="7:10–8:40 PM",place=CDP,price=23,priceText="$23",level="Level 1–2｜Jennie",verdict=" Top pick",desc="Troye Sivan  “Canada Dry”, male artist solo, groove line, Eastside. level Level 1–2, a bit easy for you, when work practice texture. and the same night   AI Agents Seattle, New Tech Seattle times overlap, pick one of the two. ",src=CD),
E(id="tina-guofeng",cat=" Dance class",title=" Chinese-style jazz(Tina’s)",days=[5],start="18:30",time="6:30–8:00 PM",place=TINA,priceText=TP,level="JAZZ｜Akai",verdict=" Low priority",desc=" Chinese-style jazz, level not flagged, is not K-pop line. and the same night 7:10 Coffee Dance  “Canada Dry”times overlap,  need  choose Canada Dry if so this class  slightly  . ",src=TS),
E(id="cd-wed11-bubblegum",cat=" Dance class",title="Jazzfunk: Bubblegum-mulan(Coffee Dance)",days=[6],start="19:45",time="7:45–9:15 PM",place=CDP,price=23,priceText="$23",level="Level 1｜yy",verdict=" Low priority",desc="Level 1   Jazz Funk, a bit easy for you. Wed evening has no conflict,  can  when light  loose practice. ",src=CD),
E(id="tina-thu12",cat=" Dance class",title="Intermediate Power Jazz(Tina’s regular class)",days=[7],start="19:00",time="7:00–8:30 PM",place=TINA,priceText=TP,level="JAZZ｜Ella",verdict=" Top pick",desc=" next Thursday   Jazz regular class, listed on the official schedule. not yet on the Outlook calendar 11/12 this class, you may not have signed up yet, so it’s not flagged as booked. ",src=TS),
E(id="cd-thu12-energy",cat=" Dance class",title="Kpop: ENERGY-UNCHILD(Coffee Dance)",days=[7],start="19:10",time="7:10–8:40 PM",place=CDP,price=23,priceText="$23",level="Level 2, Chorus｜Mia",verdict=" Low priority",clash=True,desc="Level 2   K-pop, the level is a good fit,  but and your Thu 7:00   Tina’s Jazz regular class fully overlaps. ",src=CD),
E(id="tina-fri13",cat=" Dance class",title="Old School Hiphop - Beginner Plus(Tina’s regular class)",days=[8],start="18:00",time="6:00–7:30 PM",place=TINA,priceText=TP,level="HIPHOP｜Akai",verdict=" Recommended",desc=" next Friday 6:00   regular class, listed on the official schedule. not yet on the calendar 11/13 this class, so it’s not flagged as booked. ",src=TS),
E(id="cd-fri13-ispy",cat=" Dance class",title="Kpop: I SPY-NCT WISH(Coffee Dance)",days=[8],start="19:30",time="7:30–9:00 PM",place=CDP,price=23,priceText="$23",level="Level 2, Ending Chorus｜Jae",verdict=" Recommended",clash=True,desc=" boy group NCT WISH song, Level 2, learn the last chorus,  is  This edition Coffee Dance the class that best fits your taste.  can regret Tina’s Fri 6:00 class 7:30  only then below class, you won’t make it in time, counts as a conflict; you’d have to skip that class to go regular class. ",src=CD),
O('pr-ws-delmar',days=[2],desc=" same  one  evening   Beginner  event, song  is  Ozuna, Doja Cat  “Del Mar”, a bit easy for you. 6:00 class starts,  and  Tina’s Sat 5:00–6:30   regular class overlap, Bellevue   go  also won’t make it. "),
O('pr-ws-justus',days=[2]),
O('pr-ws-vogue',days=[3],clash=True,desc=" instructor Hiero Saunders  bring   Vogue Femme  enter  door workshop(hands, catwalk, duckwalk, spins & dips, floorwork), style is not K-pop or groove, recommended  bring knee pads. and the one you already booked,  Kpop - Tambourine by Eve(Sun 4:30–6:00, Bellevue)times overlap. "),
O('pr-ws-line',days=[3],desc=" instructor Nat Robine teach “Cotton Eye Joe” / “Footloose” this  category already ceremony schedule dance, light  loose  good  play.  a bit casual, and your   K-pop／groove line  not  too  pair with; 7:00 start, Tambourine 6:00 below you can make it if you drive over after class. "),
O('pr-ws-chanel'),
O('pr-ws-circus'),
E(id="pr-ws-easy",cat=" Dance class",title="Stray Kids Night! “Easy”(PopRox master class)",days=[],dateText="11/22 Sun",time="8:30–9:30 PM",place=PR,area="Seattle",price=22,priceText="$22 or 1 class sessions(credit)",level="Intermediate + Advanced｜K-Pop｜Luna Kwan｜16+",verdict=" Recommended",desc="Stray Kids“Easy”  Int + Adv workshop(study 2:36–3:04  that  section), festival perform quick, move work fine, boy group  power  amount  feel line, very much your taste. the same night 7:00  has  Beginner  event. Sun  evening  and  Tina’s regular class  not conflict. time at This edition and later, a preview first. ",src="https://momence.com/l/ymhqw2j4"),
O('pr-ws-2on'),
O('pr-prog-fire'),
# ---- AI ----
O('ai4life',days=[1],desc=" your Outlook on the calendar  has  this online monthly share(Fri 11:30 AM–1:00 PM  too Pacific time), so it’s flagged as Booked. detailed agenda on the calendar not listed, I have not checked the organizer’s page. "),
O('devfest',days=[2]),
O('overales',days=[4]),
O('agents1110',days=[5],desc=" monthly agent theme meetup: Arize AI   Jim Bennett  talk observability + evals + coding agent auto- PR  fix bug  closed loop,  two  spots Amazon the speaker talks about how data teams can pivot agentic AI.  need  main organizer approval. at Capitol Hill, and the same night Coffee Dance  “Canada Dry”overlap, pick one of the two. "),
E(id="newtech",cat=" AI event",title="New Tech Seattle November 2026 Meetup",days=[5],start="17:30",time="5:30–7:45 PM(of after  has  afterparty)",place="The Collective, 400 Dexter Ave N Ste 100, Seattle",area="Seattle",price=20,priceText=" mention before  buy $20, that day $27",level="8  minutes create start  people share｜includes AI  work  work  flow product",verdict=" Low priority",desc=" the Northwest’s largest monthly tech-community meetup, block party  style social,  three  spots create start  people  short  talk, only #1  talk AI.  a bit comprehensive social, AI includes amount  not  if the same night   AI Agents Seattle,  also  and “Canada Dry”overlap. ",src="https://luma.com/mz9vzii6"),
E(id="designai",cat=" AI event",title="Vol 5: Designing with AI(Frontier Creatives)",days=[6],start="17:00",time="5:00–7:00 PM",place="Pioneer Square Labs, 240 2nd Ave S #300, Seattle",area="Seattle",priceText=" not listed( has  free meal drink)",level=" design plan  instructor  how   use AI｜Amazon original style design plan  instructor  wait",verdict=" Recommended",desc=" design plan  instructor share  truly real  AI  work  work  flow  process, including the parts that still don’t work well,  several  event  short  talk  plus  very  many social time. this year  most  after an event,  before  several  event  all full ,  want  go fully morning registration. Wed evening has no conflict. ",src="https://luma.com/1gi3af7k"),
O('dremio',days=[7],dateText=None,desc="Eastside   AI data architecture meetup: Iceberg current state and  use PuppyGraph give agent  build  this body image, one hour talk plus one hour social. 6:30 end,  from Bellevue Square drive to Tina’s  rush 7:00   Jazz class  has  tap  tight  but  can  ok; 4  tap start, you would need to leave work early. "),
E(id="identity",cat=" AI event",title="Identity, AI & Cybersecurity: Securing the Enterprise in an Agentic World",days=[7],start="16:30",time="4:30–8:00 PM",place="Bellevue City Hall, 450 110th Ave NE, Bellevue",priceText=" not listed(third-party listing  write free)",level="AI agent -era body share and safe full｜Microsoft  talk  person",verdict=" Low priority",clash=True,desc="Microsoft safe full  group  team  talk AI -era body share confirm proof,  no Password log record  and  agent  bring  come  safe full  ask topic, Eastside.  a bit safe full side toward, perform  talk 5:30–7:00, and your Thu 7:00   Tina’s Jazz regular class overlap. ",src="https://www.meetup.com/seattledataaiandsecurity/events/316481475/"),
O('agentic1117'),O('langchain'),
E(id="wia1124",cat=" AI event",title="Women in AI - Builders Track(AI Tinkerers Seattle)",days=[],dateText="11/24 Tue",time="5:00–8:00 PM",place="Seattle, specific address official site not listed",area="Seattle",priceText=" not listed, requires approval",level=" women’s and  not  two yuan AI developers｜demo + developer tools discussion",verdict=" Recommended",desc="AI Tinkerers below an event  is  11/24   Women in AI special event, real hit real  demo  and  work  process discussion. time at This edition and later, a preview first, need apply please approval. ",src="https://seattle.aitinkerers.org/"),
# ---- seasonal ----
O('sam-dia',days=[0]),
O('sjg',days=[0]),
O('morgue',days=[1,2],desc=" Seattle the longest-running haunted house, open at in the old morgue. third-party reports say this season runs through 11/7 end, Fri, Sat  is  most  after  two  evening, open day  please  out  send  before at official site  confirm  confirm. Fri you 6:00–9:00 even  two classes Booked class, Sat 6:30 of after  go  compared relatively suitable. "),
O('phinney',days=[2]),
O('diwali',days=[2]),
O('jfair',days=[2]),
E(id="sauna",cat=" Seasonal event",title="Seattle Sauna Festival",days=[2,3],start="09:00",time=" Sat, Sun 9:00 AM–8:00 PM(90  minutes an event)",place="National Nordic Museum, 2655 NW Market St, Seattle(Ballard)",area="Seattle",price=79,priceText=" ordinary ticket $79(90  minutes), VIP $189( single   all day)",level="—",verdict=" Recommended",desc=" Nordic sauna take  festival: outdoor multiple saunas plus a cold plunge, the ticket includes the museum exhibits. first winter  very  should  scene. Sat  note  get 5:00  before  back Bellevue have class, Sun  choose 3  tap  before sessions  most stable. ",src="https://www.seattlesaunafestival.com/"),
E(id="lanterns",cat=" Seasonal event",title="WildLanterns(Woodland Park Zoo lantern festival opening)",days=[8],start="16:00",time="4:00–9:00 PM(last entry 8:30)",place="Woodland Park Zoo, 5500 Phinney Ave N, Seattle",area="Seattle",priceText=" not listed(official site   time slot ticket)",level=" all ages",verdict=" Recommended",desc=" a large lantern festival at the zoo, 11/13 opening, ongoing to bright year 1/17. on opening night you 6:00  has  Tina’s regular class, if it’s not urgent, you can go on a later evening. ",src="https://zoo.org/wildlanterns/"),
O('sumo'),
E(id="chanoyu",cat=" Seasonal event",title="Chanoyu: Tea Culture of Japan Demonstration(SAM)",days=[],dateText="11/14 Sat",time="3:00–4:00 PM",place="Seattle Art Museum, 1300 First Ave, Seattle",area="Seattle",priceText=" includes at museum tickets  in,  first  to  first  sit",level="—",verdict=" Recommended",desc="SAM a Japanese tea-ceremony demonstration in the tea room, audience not  drink  tea. 11/14, 11/21  all  has . time at This edition and later, a preview first; 4  tap end rush back Bellevue 5:00 class  has  tap  tight. ",src="https://www.seattleartmuseum.org/whats-on/programs/chanoyu-tea-culture"),
# ---- concerts ----
O('bnd'),O('katseye'),
E(id="oneus",cat=" K-pop concert",title="ONEUS〔2026 World Tour: Full Moon〕",days=[],dateText="12/6 Sun",time="7:30 PM",place="Showbox SoDo, 1700 1st Ave S, Seattle",area="Seattle",priceText=" Ticket price not listed",level="—",verdict=" Recommended",desc=" known for stage presence boy group,  small  event  place see  get  near. time at This edition and later, a preview first. ",src="https://www.showboxpresents.com/events/detail/1593480"),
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
sub('const DAYS=[" Mon"," Tue"," Wed"," Thu"," Fri"," Sat"," Sun"," Mon"," Tue"," Wed"],SD=[" one"," two"," three"," four"," five"," six"," "," one"," two"," three"],DATES=["11/2","11/3","11/4","11/5","11/6","11/7","11/8","11/9","11/10","11/11"];',
    'const DAYS=[" Thu"," Fri"," Sat"," Sun"," Mon"," Tue"," Wed"," Thu"," Fri"],SD=[" four"," five"," six"," "," one"," two"," three"," four"," five"],DATES=["11/5","11/6","11/7","11/8","11/9","11/10","11/11","11/12","11/13"];')
sub('radar  ·  11/2–11/11</title>','radar  ·  11/5–11/13</title>')
sub('<span class="dr">11/2 Mon – 11/11 Wed </span>','<span class="dr">11/5 Thu – 11/13 Fri </span>')
sub('<u> All </u><b>10</b>','<u> All </u><b>9</b>')
a=s.index('<h2>★ This edition Top pick </h2><ul>')+len('<h2>★ This edition Top pick </h2><ul>');b=s.index('</ul></section>',a)
s=s[:a]+'''
<li class="dance"><b> Thu 11/5</b><span>7:00 Tina’s Power Jazz(Booked)</span></li>
<li class="dance"><b> Sat 11/7</b><span>5:00 Tina’s Intermediate Choreography</span></li>
<li class="dance"><b> Sun 11/8</b><span>4:30 Tina’s Kpop“Tambourine”(Booked)</span></li>
<li class="dance"><b> Tue 11/10</b><span>Coffee Dance“Canada Dry”( and  AI Agents Seattle pick one of the two)</span></li>
<li class="ai"><b> Wed 11/11</b><span>Designing with AI(Pioneer Square Labs)</span></li>
<li class="ai"><b> Thu 11/12</b><span>Dremio Open Lakehouse + AI(Bellevue, 4–6:30)</span></li>
<li class="sea"><b> Thu 11/5</b><span>SAM free day Día de los Muertos </span></li>
<li class="con"><b>BOYNEXTDOOR</b><span>11/15 buy tickets early </span></li>
'''+s[b:]
fa=s.index('<footer class="foot"><p class="src">');fb=s.index('</p>',fa)
s=s[:fa]+'<footer class="foot"><p class="src">"!"= time To confirm or conflicts with your calendar  ·  already checked Outlook calendar(11/5–11/13): "✓"= on the calendar already have(Booked); conflict =  and  calendar event, or Tina\'s regular class(Thu 7:00, Fri 6:00, Sat 5:00)time conflict  ·  this page 11/4(Wed)refresh, covers 11/5 Thu  to 11/13 Fri(9  days); Dance class time  and  spots according to each studio official site is authoritative'+s[fb:]
open(P,'w',encoding='utf-8').write(s)
print(len(D))
