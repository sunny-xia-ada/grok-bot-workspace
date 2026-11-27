import os,json,datetime,zoneinfo,shutil
W='/workspace';tz=zoneinfo.ZoneInfo('America/Los_Angeles')
C=[ # project, path, desc, count, status
('seattle-events','mom.json','Momence 舞蹈课程/活动导出（西雅图舞室课表，含 type: Regular/Course event/Workshop 等）','1139 条','current'),
('seattle-events','cd_1105.txt','CoffeeDance 周课表页面抓取文本（11月）','1082 行','current'),
('seattle-events','pr_1105.txt','Poprox Dance 工作坊/课表页面抓取文本（11月）','374 行','current'),
('seattle-events','tina_1105.txt',"Tina's Dance Studios 课表（日期|时间|课程|风格|老师）",'68 行','current'),
('seattle-events','cd_out.txt','CoffeeDance 课表抓取（10月旧版）','316 行','historical'),
('seattle-events','pr_out.txt','Poprox 课表抓取（10月31日旧版）','642 行','historical'),
('seattle-events','pr_out2.txt','Poprox 课表抓取（10月旧版2）','—','historical'),
('seattle-events','txt-cd.txt','CoffeeDance 页面文本（11/02 版）','301 行','historical'),
('seattle-events','txt-pr.txt','Poprox 页面文本（11/02 版）','—','historical'),
('seattle-events','txt-tina.txt',"Tina's 页面文本（11/02 版）",'—','historical'),
('seattle-events','render/urls.txt','雷达抓取来源 URL 列表','23 行','current'),
('seattle-events','data-1029.js','雷达活动数据（嵌在 JS 里，10/29 版）','—','historical'),
('seattle-events','radar-1031.js','雷达活动数据（嵌在 JS 里，10/31 版）','—','historical'),
('wardrobe','wardrobe/inventory.csv','衣橱库存主表（订单/商品/品牌/类别/颜色/尺码/价格）','375 条','current'),
('wardrobe','wardrobe/inventory.json','衣橱库存主表 JSON 版（与 CSV 同内容）','375 条','current'),
('wardrobe','wardrobe/inventory_pre_1104.csv','库存快照（与当前 inventory.csv 完全相同）','375 条','historical'),
('wardrobe','wardrobe/inventory_pre_1104.json','库存快照 JSON（与当前完全相同）','375 条','historical'),
('wardrobe','wardrobe/inventory_pre_doja.csv','库存快照（doja 修改前）','375 条','historical'),
('wardrobe','wardrobe/inventory_pre_doja.json','库存快照 JSON（doja 修改前）','375 条','historical'),
('wardrobe','wardrobe/inventory_pre_powerjazz.csv','库存快照（powerjazz 修改前）','375 条','historical'),
('wardrobe','wardrobe/inventory_pre_powerjazz.json','库存快照 JSON（powerjazz 修改前）','375 条','historical'),
('wardrobe','wardrobe/inventory_pre_unique.csv','库存快照（去重前，带 BOM）','375 条','historical'),
('wardrobe','wardrobe/inventory_pre_unique.json','库存快照 JSON（去重前）','375 条','historical'),
('wardrobe','wardrobe/rows_raw.json','从订单邮件解析出的原始行（库存来源）','375 条','historical'),
('wardrobe','wardrobe/lewkin_raw.json','Lewkin 订单原始抓取（按订单号）','7 单','historical'),
('wardrobe','wardrobe/musinsa_raw.json','Musinsa 订单确认/发货/退款原始数据','13 确认/13 发货/4 退款','historical'),
('wardrobe','wardrobe/_types.json','舞蹈穿搭类型定义（标签/说明/选项）','9 类','current'),
('wardrobe','wardrobe/_types_pre_recurate.json','类型定义快照','—','historical'),
('wardrobe','wardrobe/_types_pre_jazzfunk.json','类型定义快照','—','historical'),
('wardrobe','wardrobe/_types_pre_jeans.json','类型定义快照','—','historical'),
('wardrobe','wardrobe/_types_pre_tinas.json','类型定义快照','—','historical'),
('wardrobe','wardrobe/_types_pre_unique.json','类型定义快照','—','historical'),
('wardrobe','wardrobe/_events.json','11月课程/活动 + 天气 + 穿搭建议','20 条','current'),
('wardrobe','wardrobe/_newopts.json','新穿搭选项（heels/hiphop）','4 组','current'),
('wardrobe','wardrobe/_wx_daily.json','西雅图每日天气（Open-Meteo）','5 天','current'),
('wardrobe','wardrobe/_wx_hourly.json','西雅图逐小时天气','—','current'),
('wardrobe','wardrobe/_wxsum.json','天气摘要','—','current'),
('wardrobe','wardrobe/outfits_nov.md','11月穿搭计划','—','current'),
('wardrobe','wardrobe/dance_items.md','舞蹈可穿单品清单','—','current'),
('wardrobe','wardrobe/dance_jazz.txt','爵士舞可穿单品','37 行','current'),
('wardrobe','wardrobe/dance_heels.txt','Heels 可穿单品','—','current'),
('wardrobe','wardrobe/dance_both.txt','两者通用单品','—','current'),
('wardrobe','wardrobe/assets/imgs.json','配色插图资源映射','4 色','current'),
('wardrobe','wardrobe/txt/','订单邮件正文抓取（67 个 txt）','67 文件','historical'),
('wardrobe','wardrobe/ids/','订单邮件 ID 列表 + meta.json（75 文件）','75 文件','historical'),
('resale','wardrobe/resale_candidates.csv','可转卖候选（原因、重复款 twin_id）','40 条','current'),
('resale','wardrobe/resale_candidates.md','可转卖候选说明','—','current'),
('resale','resale-site/items.json','转卖站上架商品','0 条','current'),
('resale','resale-site/UPDATE.md','转卖站更新说明/操作文档','—','current'),
('resale','resale-site/vercel.json','转卖站部署配置','—','current'),
('kpop','rebuild/yidan-kpop-tracker/data/comebacks.json','回归/官宣（站点数据，线上发布源）','66 条','current'),
('kpop','rebuild/yidan-kpop-tracker/data/tours.json','西雅图巡演（即将/已结束，含 TXT Tacoma）','9 即将 + 8 已结束','current'),
('kpop','rebuild/yidan-kpop-tracker/data/stages.json','舞台穿搭','2 个分区','current'),
('kpop','rebuild/yidan-kpop-tracker/data/closet.json','女团穿搭 lookbook/卡片','33 looks','current'),
('kpop','rebuild/yidan-kpop-tracker/data/site.json','站点标题/文案配置','—','current'),
('kpop','rebuild/yidan-kpop-tracker/data/closet-bloggers.json','穿搭博主名单（站点用）','10 个账号','current'),
('kpop','/home/box/agent-data/kpop/closet-bloggers.json','穿搭博主名单长期副本（top10/备选/排除）','10+1 备选','current'),
('kpop','comebacks.json','旧副本，已不维护（以 rebuild/yidan-kpop-tracker/data/ 为准）','49 条','historical'),
('kpop','comebacks.new.json','旧副本，已不维护','51 条','historical'),
('kpop','rebuild/comebacks.raw.json','回归原始提取（与站点版近似）','46 条','historical'),
('kpop','rebuild/stages.raw.json','舞台原始提取','2 个分区','historical'),
('kpop','rebuild/books.raw.json','lookbook 原始提取','11 条','historical'),
('kpop','rebuild/yidan-kpop-tracker/README.md','追踪站说明','—','current'),
('kpop','old/kpop_intelligence.json','旧版 K-pop 机器人新闻/情报（artist/topic/url/日期）','218 条','historical'),
('kpop','old/summary.md','旧版情报摘要','222 行','historical'),
('kpop','old/README.md','旧版机器人说明','—','historical'),
('pm','webpush-draft/README.md','Web Push 草稿说明','—','current'),
]
SKIPDIR={'wardrobe/txt/','wardrobe/ids/'}
out=[]
for p,f,d,n,s in C:
  fp=os.path.join(W,f); st=os.stat(fp)
  size=sum(os.path.getsize(os.path.join(fp,x)) for x in os.listdir(fp)) if os.path.isdir(fp) else st.st_size
  out.append(dict(project=p,path=fp,desc=d,count=n,format=('dir' if f.endswith('/') else f.rsplit('.',1)[1]),size=size,
   modified=datetime.datetime.fromtimestamp(st.st_mtime,tz).strftime('%Y-%m-%d %H:%M PST'),status=s))
json.dump(dict(generated=datetime.datetime.now(tz).strftime('%Y-%m-%d %H:%M PST'),files=out),open(W+'/data/catalog.json','w'),ensure_ascii=False,indent=1)
names={'seattle-events':'西雅图活动雷达','wardrobe':'电子衣橱','resale':'转卖','kpop':'K-pop 追踪','pm':'项目管理','misc':'其他'}
md=['# 数据目录 CATALOG','','生成时间：'+datetime.datetime.now(tz).strftime('%Y-%m-%d %H:%M')+'（PST）。状态：current=当前/主文件，historical=历史快照。原文件未移动。','']
for k,v in names.items():
  rows=[r for r in out if r['project']==k]
  md+=[f'## {v}（{k}）','','| 原路径 | 内容 | 记录数 | 格式 | 最后修改 | 状态 |','|---|---|---|---|---|---|']
  md+=[f"| `{r['path']}` | {r['desc']} | {r['count']} | {r['format']} | {r['modified']} | {'当前' if r['status']=='current' else '历史快照'} |" for r in rows] or ['| （暂无数据文件） | | | | | |']
  md.append('')
md+=['## 敏感文件（未备份，仅记录路径）','','- `/workspace/resale-site/.secret`','- `/workspace/.vapid/private.txt`（VAPID 私钥）','- `/workspace/mom.json` 有 streamPassword 字段，但 1139 条全部为空，不算敏感','']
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
