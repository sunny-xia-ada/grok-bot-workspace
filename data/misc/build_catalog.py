import os,json,datetime,zoneinfo,shutil
W='/workspace';tz=zoneinfo.ZoneInfo('America/Los_Angeles')
C=[ # project, path, desc, count, status
('seattle-events','mom.json','Momence Dance class  process/events lead out (Seattle dance  room schedule, includes type: Regular/Course event/Workshop  wait)','1139  items','current'),
('seattle-events','cd_1105.txt','CoffeeDance  week schedule page  side scrape  text  this (11/)','1082  ok','current'),
('seattle-events','pr_1105.txt','Poprox Dance workshop/schedule page  side scrape  text  this (11/)','374  ok','current'),
('seattle-events','tina_1105.txt',"Tina’s Dance Studios schedule(date|time|class  process|style|instructor)",'68  ok','current'),
('seattle-events','cd_out.txt','CoffeeDance schedule scrape(10/ vintage  version)','316  ok','historical'),
('seattle-events','pr_out.txt','Poprox schedule scrape(10/31 vintage  version)','642  ok','historical'),
('seattle-events','pr_out2.txt','Poprox schedule scrape(10/ vintage  version 2)','—','historical'),
('seattle-events','txt-cd.txt','CoffeeDance page copy(11/02  version)','301  ok','historical'),
('seattle-events','txt-pr.txt','Poprox page copy(11/02  version)','—','historical'),
('seattle-events','txt-tina.txt',"Tina’s page copy(11/02  version)",'—','historical'),
('seattle-events','render/urls.txt',' thunder arrive scrape source URL list','23  ok','current'),
('seattle-events','data-1029.js',' thunder arrive events data(inlay at JS  in, 10/29  version)','—','historical'),
('seattle-events','radar-1031.js',' thunder arrive events data(inlay at JS  in, 10/31  version)','—','historical'),
('wardrobe','wardrobe/inventory.csv',' Wardrobe inventory main show ( book  single/item/brand/Category/color/size/price)','375  items','current'),
('wardrobe','wardrobe/inventory.json',' Wardrobe inventory main show JSON  version (and CSV  same content)','375  items','current'),
('wardrobe','wardrobe/inventory_pre_1104.csv',' inventory snapshot(and current inventory.csv  done  full mutual same)','375  items','historical'),
('wardrobe','wardrobe/inventory_pre_1104.json',' inventory snapshot JSON(and current  done  full mutual same)','375  items','historical'),
('wardrobe','wardrobe/inventory_pre_doja.csv',' inventory snapshot(doja before the edit)','375  items','historical'),
('wardrobe','wardrobe/inventory_pre_doja.json',' inventory snapshot JSON(doja before the edit)','375  items','historical'),
('wardrobe','wardrobe/inventory_pre_powerjazz.csv',' inventory snapshot(powerjazz before the edit)','375  items','historical'),
('wardrobe','wardrobe/inventory_pre_powerjazz.json',' inventory snapshot JSON(powerjazz before the edit)','375  items','historical'),
('wardrobe','wardrobe/inventory_pre_unique.csv',' inventory snapshot( go again before,  bring BOM)','375  items','historical'),
('wardrobe','wardrobe/inventory_pre_unique.json',' inventory snapshot JSON( go again before)','375  items','historical'),
('wardrobe','wardrobe/rows_raw.json',' raw rows parsed from order emails(store save source)','375  items','historical'),
('wardrobe','wardrobe/lewkin_raw.json','Lewkin  book  single original start scrape( press  book  single  number)','7  single','historical'),
('wardrobe','wardrobe/musinsa_raw.json','Musinsa  book  single  confirm  confirm/shipped/ back  style original start data','13  confirm  confirm/13 shipped/4  back  style','historical'),
('wardrobe','wardrobe/_types.json',' dance outfit type definition ( flag sign/notes/options)','9  category','current'),
('wardrobe','wardrobe/_types_pre_recurate.json',' type definition snapshot','—','historical'),
('wardrobe','wardrobe/_types_pre_jazzfunk.json',' type definition snapshot','—','historical'),
('wardrobe','wardrobe/_types_pre_jeans.json',' type definition snapshot','—','historical'),
('wardrobe','wardrobe/_types_pre_tinas.json',' type definition snapshot','—','historical'),
('wardrobe','wardrobe/_types_pre_unique.json',' type definition snapshot','—','historical'),
('wardrobe','wardrobe/_events.json','11/class  process/events + weather + outfit recommended','20  items','current'),
('wardrobe','wardrobe/_newopts.json',' new outfit options(heels/hiphop)','4 group','current'),
('wardrobe','wardrobe/_wx_daily.json',' Seattle  each   weather(Open-Meteo)','5  days','current'),
('wardrobe','wardrobe/_wx_hourly.json',' Seattle one by one hours weather','—','current'),
('wardrobe','wardrobe/_wxsum.json',' weather pick need','—','current'),
('wardrobe','wardrobe/outfits_nov.md','11/ outfit  plan plan','—','current'),
('wardrobe','wardrobe/dance_items.md',' dance  can  wear item list','—','current'),
('wardrobe','wardrobe/dance_jazz.txt',' jazz dance  can  wear item','37  ok','current'),
('wardrobe','wardrobe/dance_heels.txt','Heels  can  wear item','—','current'),
('wardrobe','wardrobe/dance_both.txt',' two  person through use item','—','current'),
('wardrobe','wardrobe/assets/imgs.json',' color story insert image resource mapping','4  ','current'),
('wardrobe','wardrobe/txt/',' parsed from the body of order emails(67   txt)','67 file','historical'),
('wardrobe','wardrobe/ids/',' book  single mail items ID list + meta.json(75 file)','75 file','historical'),
('resale','wardrobe/resale_candidates.csv',' can resale candidates(original because, duplicate style twin_id)','40  items','current'),
('resale','wardrobe/resale_candidates.md',' can resale candidates notes','—','current'),
('resale','resale-site/items.json',' resale  stand listed item','0  items','current'),
('resale','resale-site/UPDATE.md',' resale  stand update notes/operate work  text file','—','current'),
('resale','resale-site/vercel.json',' resale  stand  part office with  place','—','current'),
('kpop','rebuild/yidan-kpop-tracker/data/comebacks.json',' back return/official announcement(site data, published source of record)','66  items','current'),
('kpop','rebuild/yidan-kpop-tracker/data/tours.json',' Seattle tour(upcoming/past, including TXT Tacoma)','9 immediately will + 8  already end','current'),
('kpop','rebuild/yidan-kpop-tracker/data/stages.json',' stage looks','2    area','current'),
('kpop','rebuild/yidan-kpop-tracker/data/closet.json',' girl-group lookbook/cards','33 looks','current'),
('kpop','rebuild/yidan-kpop-tracker/data/site.json',' site title/copy config','—','current'),
('kpop','rebuild/yidan-kpop-tracker/data/closet-bloggers.json',' style-blogger list (for the site)','10  account number','current'),
('kpop','/home/box/agent-data/kpop/closet-bloggers.json',' a long-term copy of the outfit-blogger list(top10/alternate/exclude)','10+1 alternate','current'),
('kpop','comebacks.json',' legacy copy, no longer maintained (rebuild/yidan-kpop-tracker/data/ is source of record)','49  items','historical'),
('kpop','comebacks.new.json',' vintage vice this,  already  not maintenance','51  items','historical'),
('kpop','rebuild/comebacks.raw.json',' back restore start mention take (and  stand  tap  version  near like)','46  items','historical'),
('kpop','rebuild/stages.raw.json',' stage original start mention take','2    area','historical'),
('kpop','rebuild/books.raw.json','lookbook original start mention take','11  items','historical'),
('kpop','rebuild/yidan-kpop-tracker/README.md',' tracker site notes','—','current'),
('kpop','old/kpop_intelligence.json',' vintage  version K-pop machine people  new hear/ report (artist/topic/url/date)','218  items','historical'),
('kpop','old/summary.md',' vintage  version  clipping need','222  ok','historical'),
('kpop','old/README.md',' vintage  version machine people notes','—','historical'),
('pm','webpush-draft/README.md','Web Push draft notes','—','current'),
]
SKIPDIR={'wardrobe/txt/','wardrobe/ids/'}
out=[]
for p,f,d,n,s in C:
  fp=os.path.join(W,f); st=os.stat(fp)
  size=sum(os.path.getsize(os.path.join(fp,x)) for x in os.listdir(fp)) if os.path.isdir(fp) else st.st_size
  out.append(dict(project=p,path=fp,desc=d,count=n,format=('dir' if f.endswith('/') else f.rsplit('.',1)[1]),size=size,
   modified=datetime.datetime.fromtimestamp(st.st_mtime,tz).strftime('%Y-%m-%d %H:%M PST'),status=s))
json.dump(dict(generated=datetime.datetime.now(tz).strftime('%Y-%m-%d %H:%M PST'),files=out),open(W+'/data/catalog.json','w'),ensure_ascii=False,indent=1)
names={'seattle-events':' Seattle Events Radar','wardrobe':' digital wardrobe','resale':' resale','kpop':' K-pop tracker','pm':' project manage','misc':' other'}
md=['# data item record CATALOG','',' generate time: '+datetime.datetime.now(tz).strftime('%Y-%m-%d %H:%M')+'(PST). status: current=current/main file, historical=history snapshot. original file  not move. ','']
for k,v in names.items():
  rows=[r for r in out if r['project']==k]
  md+=[f'## {v}({k})','','| original road path | content | record  number | grid style |  most  after  fix  change | status |','|---|---|---|---|---|---|']
  md+=[f"| `{r['path']}` | {r['desc']} | {r['count']} | {r['format']} | {r['modified']} | {' current' if r['status']=='current' else ' history snapshot'} |" for r in rows] or ['| (No data yet file) | | | | | |']
  md.append('')
md+=['## sensitive feel file( not backup, only record road path)','','- `/workspace/resale-site/.secret`','- `/workspace/.vapid/private.txt`(VAPID private key)','- `/workspace/mom.json`  has  streamPassword  letters  section,  but 1139  items All  for empty,  not  calculate sensitive feel','']
open(W+'/data/CATALOG.md','w').write('\n'.join(md))
import sys
if '--backup' not in sys.argv: sys.exit(0)
B=W+'/data/_backups/'+datetime.datetime.now(tz).strftime('%Y-%m-%d_%H%M')+'_catalog'
for r in out:
  if not r['path'].startswith(W+'/'): continue
  if r['status']!='current': continue
  rel=os.path.relpath(r['path'],W); dst=os.path.join(B,r['project'],rel)
  os.makedirs(os.path.dirname(dst),exist_ok=True)
  os.system(f"cp -a '{r['path']}' '{dst}'")
