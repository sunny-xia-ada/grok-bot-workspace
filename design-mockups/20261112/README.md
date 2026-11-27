# 一丹的粉粉衣橱: 5 design options (2026-11-12, local mockups only, not published)

Data: a snapshot of the live page v20261112-d6, showing tonight's 示例活动 (11/12 周四 19:00, rec R-20261112-02 plus A1/A2, locked recs shown normally). No P- items, no photos. 本期 57 件单品，无重复 (computed from the page's TYPES).
Godly references were all seen today on https://godly.design/posts (the videos are at cdn.godly.design/posts/<id>.mp4).
Each option: opt*/index.html (open via http://127.0.0.1:8765/optN/index.html) and opt*/optN.png (390x844 @3x). 「换一套」 works in every mockup (cycles 主推荐 → 备选1 → 备选2).
Compatibility: these are static layouts. In production they would be emitted by build_page.py from the same TYPES, keep genOutfit()/newShuffle() for endless 换一套, keep the adopt/📷 calls to yidan-outfit-feedback.vercel.app with the same rec_ids, and keep the version.json auto-update script unchanged. None of these designs needs any change to those.

| # | 名称 | 截图 | 可爱的部分 | 借用的 Godly 手法 | 创新点 |
|---|---|---|---|---|---|
| 1 | 兔兔时装杂志 BUNNY | opt1/opt1.png | 粉色杂志封面，小兔从角落探头，蝴蝶结色的封面贴 | 漫画式文字闪现 reveal（Rajat Sethi “spider-verse inspired text reveal”，https://x.com/sethihq/status/2118550187840774366） | 每件单品变成封面标题，逐条“漫画弹出”；换一套＝翻到下一期（翻页动画＋期号变化） |
| 2 | 兔兔的一天 | opt2/opt2.png | 小兔沿着一周日期轨道一蹦一跳，打伞兔报天气 | 一天时间轴＋卡片滑入（Mike Andreuzza “They see me slidin'”，https://x.com/Mike_Andreuzza/status/2114698829803200682） | 单品拆解变成“穿衣打勾清单”，边穿边划掉；穿搭卡像手机一样从时间轴滑进来 |
| 3 | 贴纸手账 | opt3/opt3.png | 格子纸、和纸胶带、手写字、印章和兔兔贴纸 | 可拖拽的物件游乐场（cheryl aurelia 个人站 playground，https://x.com/cherylaureliawu/status/2115582557026660845 ，站点 https://cherylaurelia.com） | 单品是可以拿起来拖动的贴纸（抬起放大、落下回弹）；换一套是一枚可以按下去的大印章 |
| 4 | 蝴蝶结文件夹 | opt4/opt4.png | 粉色文件夹后面探出小兔，单品卡片扇形露出来 | 文件夹打开、卡片探出＋颜色圆点切换（Adi “Folder animation”，https://x.com/AdityaSur11/status/2116088350071558294） | 圆点就是每套的配色，点一下整个文件夹换成那套；点文件夹本身，翻盖会打开 |
| 5 | 兔兔便当格 | opt5/opt5.png | 奶油粉 bento 方块，打伞兔天气格，“今晚也要可可爱爱”格 | 极简 Bento 卡片：顶部内发光、1px 描边、多层投影（枯白啃设计，https://x.com/Kubai087/status/2116365715943170184） | 换一套是一个可以“拧一下”的旋钮；格子按下去会凹陷，有实体按键的手感 |

Caveats: fonts (Anton, Inter Tight, ZCOOL KuaiLe, Caveat, Noto Serif SC) load from Google Fonts. Option 3's sticker positions are tuned for 3-piece outfits. The mockups show only the next event (示例活动); in production the same layout would repeat for each event. Nothing in /workspace/wardrobe or /tmp/wardrobe-site was changed. The only extra file is the backup /workspace/backups/build_page_pre_redesign_20261112.py.
Files: gen.py (generator), data.json / ill.json (snapshot), shot2.py / swaptest.py (headless checks), base/ (local copy of the live page), src/core.js (abandoned earlier approach).
