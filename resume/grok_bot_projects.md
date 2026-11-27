# Grok Bot 项目整理（简历用）

> 初稿日期：2026-11-15（America/Los_Angeles）。只根据 box 上的文件、仓库和线上页面核实，没有编造指标、用户数或尚未发生的成果。  
> 给一丹自己看的说明和「请你确认」都写在文末；上面英文段可直接改完贴进简历。

---

## 1. 项目全貌（中文说明，给你自己看）

这是你从 2026 年 1 月开始、并在 10–11 月收成一套完整生态的个人 AI 时尚生活系统。你作为产品负责人和决策者，用 7 个分工明确的 Grok Bot（项目经理总管、电子衣橱、西雅图活动雷达、K-pop 追踪、复盘日记、旧衣转卖、数据仓库）协作完成设计和落地：衣橱库存来自 Musinsa、Lewkin 订单邮件，共 375 件（其中 303 件已发货、进入推荐池）；每天早上约 7:30（PT）会把 Outlook 日历、活动雷达已确认的行程和天气预报合在一起，按 10 种场合规则（Power Jazz、Jazz Funk、Hip-hop、编舞、K-pop 课、Heels、线上/其他、社交、演唱会、蹦迪）生成穿搭，K-pop 舞蹈课还会参考对应歌曲的舞台造型；推荐出现在可添加到 iPhone 主屏幕的「粉粉衣橱」网页应用里，你可以点「采纳 / 换一套」或拍照记录，数据经 Vercel 接口写回仓库。所有对外发消息、上架、购买、删除或覆盖数据，都必须先得到你确认。配套还有西雅图活动雷达周刊（舞蹈课、AI 活动、当季活动和演唱会）、西雅图及周边的 K-pop 追踪站（巡演、回归、舞台和偶像衣橱），以及一个加密的数据仓库查看页。转卖应用和 40 件候选清单已经建好，但线上货架目前是空的，穿着记录和四个周指标也还没有填上数字——这些都不要写进简历当成果。

---

## 2. Resume-ready English

### Personal AI Fashion-Life System

**Multi-agent wardrobe, events, and style platform**  
Seattle, WA · [日期请确认，建议：Oct 2026 – Present；若计入最早的 K-pop 追踪项目，可用 Jan 2026 – Present]

Built a personal, in-production system that turns a digitized wardrobe, Outlook calendar, local events, and K-pop stage references into daily outfit recommendations on an iPhone home-screen app, with human approval required before any outbound message, listing, purchase, or destructive data change.

**Tech:** Python; vanilla HTML/CSS/JavaScript (no frontend framework); GitHub Pages; GitHub Actions; Vercel Serverless Functions (Node.js); Vercel Blob; Microsoft Graph (Outlook Calendar); Open-Meteo; Excel as system of record; PBKDF2 + AES-GCM encrypted static PWA; Web Push (VAPID)

**Optional links (public):**
- Wardrobe PWA: https://sunny-xia-ada.github.io/wardrobe/
- Seattle Events Radar: https://sunny-xia-ada.github.io/seattle-events/
- K-pop Tracker: https://yidan-kpop-tracker.vercel.app/
- GitHub: [sunny-xia-ada/wardrobe](https://github.com/sunny-xia-ada/wardrobe), [sunny-xia-ada/seattle-events](https://github.com/sunny-xia-ada/seattle-events), [sunny-xia-ada/yidan-kpop-tracker](https://github.com/sunny-xia-ada/yidan-kpop-tracker)

*不要把数据仓库、转卖站或 feedback API 的网址放进对外简历（它们带访问密钥或加密，且转卖货架为空）。*

### Full bullets (pick 4–6)

- Designed and directed a 7-agent system (PM coordinator, digital wardrobe, Seattle events radar, K-pop tracker, outfit review, resale, and a central data warehouse) with a documented closed-loop workflow and a single system of record; each bot has a bounded role, and the coordinator handles tasking and data handoffs rather than storing data itself.
- Built a daily 7:30 AM PT recommendation pipeline that merges Microsoft Graph / Outlook calendar events (plus manual iPhone/iCloud items) with confirmed radar events and an Open-Meteo forecast, then applies 10 occasion-specific style rules (dance-class styles, social, concert, club) and optional song-level K-pop stage references; user-locked outfits are preserved across refreshes, and no item is repeated on the page.
- Shipped an installable iOS home-screen PWA (GitHub Pages) for daily outfit cards—accept, shuffle a new look, or photo-log what was worn—with a version-file auto-update checker so the app reloads when a new build is published, plus a Vercel serverless feedback API that allowlists valid recommendation IDs, enforces CORS and rate limits, stores submissions in a private Blob store, and syncs results back to the warehouse.
- Digitized a 375-item wardrobe catalog from Musinsa and Lewkin order emails (303 shipped items eligible for recommendations; 13 categories) and designed a 7-sheet Excel warehouse (recommendations, wear log, resale, interventions, weekly KPIs, and metric definitions) with a password-protected PWA viewer that decrypts data in the browser (PBKDF2-SHA256 + AES-GCM).
- Specified a human-in-the-loop control model: no outbound messages, marketplace listings, purchases, or deletes/overwrites proceed without explicit confirmation; also defined four weekly KPIs (recommendation adoption rate, wardrobe utilization, resale net proceeds, and human interventions) with formulas in the warehouse — measured values are not yet populated, so do not cite rates or dollar amounts.
- Launched companion products still in active use: a weekly Seattle events digest PWA (dance studios, AI meetups, seasonal events, and concerts — e.g. 40 events in the Nov 12–20, 2026 edition, with list/calendar views and optional Web Push) and a Seattle-area K-pop tracker (66 announced comebacks, 9 upcoming and 8 past regional tours, 33 idol-closet looks, 36 stage looks, plus .ics downloads, Outlook calendar deep links, and on-sale reminders).

### Shorter version (2–3 bullets)

- Designed a 7-agent personal fashion-life system that turns a 375-item wardrobe, Outlook calendar, local events, and K-pop stage references into daily, occasion-ruled outfit recommendations on an iPhone home-screen PWA.
- Built the end-to-end pipeline and products: a 7:30 AM PT refresh (calendar + events radar + weather + 10 style rules), a GitHub Pages PWA with accept/shuffle/photo feedback, and a Vercel serverless API with allowlisted IDs, rate limits, and private Blob storage.
- Centralized data in a 7-sheet Excel warehouse with an encrypted browser PWA viewer, and required explicit confirmation before any outbound message, listing, purchase, or destructive data change.

---

## 3. Optional per-sub-project bullets

若简历空间够，或想把其中一个单独写成项目，可以用下面这些（同样只含已核实的事实）。

### Digital wardrobe PWA（电子衣橱 / 粉粉衣橱）

- Inventories 375 garments and accessories parsed from Musinsa (240) and Lewkin (135) order emails; recommendation pools use shipped items only (303).
- Live at https://sunny-xia-ada.github.io/wardrobe/ (public GitHub Pages PWA, first published Nov 3, 2026); current production skin is a “closet hanger” design (go-live Nov 15, 2026, after user sign-off).
- Daily refresh at 7:30 AM PT publishes a main look plus alternatives per upcoming calendar event; 10 occasion rules encode fit and garment constraints (e.g. no leggings or other athletic bottoms for social events; flashier scoring for concerts and clubbing; Jazz Funk = fitted top + loose jeans; Hip-hop = loose tops only).
- Home-screen app auto-checks `version.json` on load, on resume, and every 3 minutes, then cache-busts to the new build; supports 采纳 / 换一套 and private photo upload (photo-entered items stay off the public page).

### Outfit feedback API

- Vercel serverless app (`yidan-outfit-feedback`, Node.js, region pdx1) with a private Vercel Blob store.
- `POST /api/click` accepts only allowlisted recommendation IDs, scoped CORS (GitHub Pages origin), API-key auth, idempotent click IDs, and in-memory rate limits; shuffle IDs are re-derived and validated server-side from per-event item pools.
- Also accepts private outfit photos; a sync job writes clicks and photos into the warehouse without inventing adoption outcomes.

### Data warehouse and viewer

- System of record: `fashion-system.xlsx` with 7 sheets — 说明, Resale库存与销售, 穿搭推荐记录, 穿着记录, 人工干预记录, 每周关键指标, 指标定义.
- As of Nov 15, 2026: 65 recommendation rows have been synced into 穿搭推荐记录; wear log, resale sales, intervention log, and weekly KPI values are still empty (headers/formulas only). Do not claim adoption or utilization rates.
- Password-protected static PWA at https://yidan-data.vercel.app (not for a public resume): payload is `data.enc.json`, decrypted client-side with PBKDF2-SHA256 + AES-GCM; production responses send `X-Robots-Tag: noindex, nofollow`.

### Seattle Events Radar（西雅图活动雷达）

- Weekly digest PWA at https://sunny-xia-ada.github.io/seattle-events/ (repo created Oct 2026); latest published edition covers Nov 12–20, 2026 and lists 40 events (22 dance classes, 8 AI events, 7 seasonal events, 3 K-pop concerts).
- Sources include studio schedules (Coffee Dance, Tina’s, PopRox / Momence exports) plus local event pages (Luma, Meetup, Showbox, etc.); confirmed vs. candidate status is handed to the wardrobe pipeline as JSON.
- Features: list/calendar toggle, clash flags against the personal calendar, home-screen install, an auto-refresh checker, and optional iOS Web Push via a GitHub Actions sender (VAPID). Treat Web Push as a built capability, not a measured notification program, unless you want to confirm usage.

### K-pop Tracker（K-pop 追踪）

- Seattle-region fan site (Seattle, Tacoma, Eastside and nearby venues): tours, announced comebacks, stage recaps, and an idol-closet lookbook. Live at https://yidan-kpop-tracker.vercel.app/ (vanilla HTML/JS static site, data in JSON, Vercel).
- Current data (as of the Nov 12, 2026 content update): 66 announced comebacks, 9 upcoming and 8 past area tours, 33 closet looks, 36 stage looks (23 in the past-month section, 13 in the past-three-months section), plus a 10-account blogger allowlist.
- Build step generates per-show `.ics` files (America/Los_Angeles VTIMEZONE, venue, ticket URL, optional on-sale alarms) and Outlook web compose deep links; on-sale times are included only when verified from official sources.
- Feeds a song-vibe file used by the wardrobe daily refresh so K-pop / choreo classes can be biased toward a named member’s stage look (e.g. IVE classes use Jang Wonyoung only).
- Earlier prototype: a Jan 2026 Python comeback/tour dashboard at [sunny-xia-ada/kpop-come-back-trackers](https://github.com/sunny-xia-ada/kpop-come-back-trackers); the current product is the Nov 2026 rebuild.

### Resale PWA（旧衣转卖）— use carefully

- Installable PWA with in-app camera capture, key-in-URL access control, and a Vercel serverless + private Blob inbox for photo submissions; live app exists at a private URL (do not list on a public resume).
- 40 resale candidates have been identified from the wardrobe (near-duplicates / idle items). The live catalog is currently empty (`items: []` as of Nov 15, 2026). No listings, sales, or net-proceeds figures should appear on the resume until that changes.

### Outfit review diary（复盘日记）

- Schema and sync path exist (wear log CSV, photo-to-wear matching, adoption fields including “自选” when a self-photo is logged instead of the recommended look). The wear log file is still headers only. Skip this as a standalone resume project until there is real usage data.

---

## 4. 请你确认的问题和占位

1. **角色怎么写？** 代码和部署是你指挥一组 Grok Bot 完成的，不是你逐行手写后再声称 “sole engineer”。比较诚实、也适合求职的写法是：*Designed and directed / product-owned a multi-agent system, implemented with specialized AI agents under my direction.* 如果你投的是纯软件工程岗位，建议把 “Built” 改成 “Designed and shipped with AI-agent implementation，” 或按面试官能接受的程度再改一版。请告诉我目标岗位（产品 / AI PM / 数据 / 全栈等），我可以再收一版语气。
2. **时间怎么写？** 可核实的时间线：K-pop 初版仓库 2026-01-27 起；西雅图活动雷达 2026-10-10 起；衣橱 Pages 站 2026-11-03 起；七 bot 生态和数据仓库在 2026-11-04 书面定稿。建议对外写 **Oct 2026 – Present**，或若要把 1 月的追踪器算进来则写 **Jan 2026 – Present**。
3. **项目标题** 是否就用 “Personal AI Fashion-Life System”，还是你想改成更偏产品、更偏 AI agent、或中英文各一版？
4. **要不要放公开链接？** 衣橱、活动雷达、K-pop 追踪三个站目前是公开可访问的。数据仓库、转卖、feedback API 不建议放。
5. **不要写的数字（除非以后有真实数据再补）：**
   - 推荐采纳率、衣橱利用率、Resale 净收益、人工干预次数（周报里公式在，数值全是空的）
   - 穿着次数、已售件数、成交金额（转卖货架为 0；wear log 为空）
   - 用户量、日活、节省时间、准确率等（这是你的个人系统，没有这些度量）
   - 压测里出现过的 “3000 件合成库存”——那是测试数据，不是真实衣橱规模
6. **转卖** 目前只适合写 “built the app and identified 40 candidates”，不要写已经在卖或已经回款。
7. **Web Push** 代码和 GitHub Actions 工作流是有的；是否在你手机上稳定开启、是否经常推到，请你确认后再决定要不要写进主 bullet。
8. **中文简历** 需要的话告诉我，我可以按同一事实再出一版中文要点（本文件第 2 节是给英文简历用的）。

---

## 5. 核实过的关键数字（备查，不必整段贴进简历）

| 项目 | 数字 | 来源（截至 2026-11-15 PT） |
|---|---|---|
| 专项 Bot | 7（总管 + 5 个环节 agent + 数据仓库） | `ECOSYSTEM.md` |
| 衣橱库存 | 375 件（Musinsa 240，Lewkin 135）；已发货 303，退货 14，取消 2，仅下单无发货邮件 56 | `wardrobe/inventory.csv` |
| 场合规则 | 10：powerjazz, jazzfunk, hiphop, choreo, kpop, heels, online, social, concert, club | `wardrobe/pools.py` |
| 数据仓库表 | 7 张；穿搭推荐记录 65 条（含历史归档）；其余业务表尚无数据行 | `fashion-system.xlsx` |
| 转卖候选 / 已上架 | 40 / 0 | `resale_candidates.csv`；线上 `items.json` |
| 活动雷达当期 | 40 条（舞蹈课 22，AI 8，当季 7，K-pop 演唱会 3），窗口 11/12–11/20 | 线上 `seattle-events` 页 |
| K-pop 追踪 | 回归 66，即将巡演 9，已结束 8，衣橱造型 33，舞台 36 | `yidan-kpop-tracker/data/*.json` |
| 公开站点 | 衣橱、活动雷达、K-pop 追踪均 HTTP 200 | 2026-11-15 现场检查 |

日常刷新日志、白名单生成、Vercel 部署和 GitHub Pages 发布流程都在 `/workspace/data/flow/daily_outfit_refresh.md` 和各项目的维护手册里，此处不重复。
