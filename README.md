# Grok Bot 工作区（代码与设计）

这是一丹用 Grok Bot 做的时尚生活系统里，**适合公开**的代码和设计稿。

仓库里没有密钥、衣橱库存、订单邮件、Outlook 日历原文，也没有个人地址或穿着记录。衣橱网页、西雅图活动雷达、K-pop 追踪站已经分别发布在：

- 衣橱应用：https://sunny-xia-ada.github.io/wardrobe/
- 西雅图活动雷达：https://sunny-xia-ada.github.io/seattle-events/
- K-pop 追踪：https://yidan-kpop-tracker.vercel.app/

## 目录说明

### `outfit-feedback/`
穿搭反馈接口（Vercel Serverless）。衣橱网页上的「采纳 / 换一套」会把点击写到这里。密钥通过环境变量配置，不在仓库里。

### `resale-site/`
旧衣转卖小程序（PWA）的源码和界面截图。同样用环境变量存放访问密钥。

### `webpush-draft/`
活动雷达的 Web Push 草稿：前端订阅脚本、Service Worker，以及用 GitHub Actions 发送推送的示例。发送时需要的 VAPID 私钥只放在 GitHub Secrets 里。

### `radar-new/` 与 `radar-ui/`
西雅图活动雷达较新一版的生成脚本、样式和日历界面。`radar-new/` 里按周的预览导出没有放进来。

### `design-mockups/`
衣橱应用的设计迭代（生成脚本、图标、说明）。带个人日程或朋友生日的界面截图、以及内嵌日历/库存数据的 HTML 快照都没有放进来。

### `wardrobe-src/`
「粉粉衣橱」的构建脚本和前端源码（模板、样式、图标），不含库存表、订单原始邮件或单品照片。

### `data/viewer-app/`
加密数据仓库查看页的前端源码和打包脚本。密码和加密后的数据文件不在本仓库。

### `data/flow/` 与 `data/misc/`
日常同步、日历整理、穿搭推荐和数据目录相关的 Python / Shell 脚本。脚本会读本地数据文件，那些数据文件没有纳入本仓库。

### `audit/`
穿搭视觉审核用的一个静态小页面。

### `ics/`
公开活动「SEOULFUL SEATTLE Vol.4」的日历文件。

### `resume/`
项目经历整理稿，可改完用在简历里。

### `share/`
系统关系示意图。

### 仓库根目录
活动雷达的生成脚本（`.py` / `.js`）和界面预览图。预览图展示的是公开活动列表，不是私人日历。

## 使用说明

多数脚本当初是在本地工作目录里跑的，路径可能仍写着 `/workspace/...`。要复用的话，先改路径，并自己准备数据文件和环境变量（例如 `APP_KEY`、`ADMIN_KEY`、VAPID 密钥）。不要把密钥提交进 git。
