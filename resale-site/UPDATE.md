# 一丹的转卖 — 维护手册（PWA 版）

线上：https://yidan-resale.vercel.app  （Vercel 项目 `yidan-resale`，team `sunny-yidans-projects`，
team id `team_P5suEQI3DlvklWwREotOashv`，project id `prj_RANv1RbLoY3iFWHHg7ciSVMES7VQ`）
**不要碰 `resale-tracking`（Muse 的）。**

## 1. 结构
| 文件 | 作用 |
|---|---|
| `index.html` | 整个 App（拍照页 + 存货页，单文件） |
| `items.json` | 存货数据 `{"updated":"YYYY-MM-DD","items":[…]}`（现在是空列表） |
| `sw.js` | 极简 service worker（网络优先，不碰 /api/） |
| `api/[op].js` | 唯一的 serverless function：manifest / photo / submit / mine / img / admin |
| `vercel.json`, `package.json` | 路由重写、依赖 `@vercel/blob` |
| `icon-192.png` `icon-512.png` `icon-maskable-512.png` `apple-touch-icon.png` `favicon.ico` `favicon-32.png` | App 图标（来自一丹选的毛绒小熊图 `dev/icon-source.jpg`；`icon.svg` 是旧的扁平版，已弃用） |
| `.secret`（chmod 600，已 gitignore） | `APP_KEY` / `ADMIN_KEY` / `INSTALL_URL`。**不要贴到聊天里**（INSTALL_URL 除外，是要发给一丹的） |
| `inbox.sh` | 管理员脚本：取/标记/删除提交 |
| `inbox/<id>/` | 下载下来的提交（meta.json + photo-N.jpg），已 gitignore |

- 存储：Vercel Blob **私有** store `yidan-resale-inbox`。env：`BLOB_READ_WRITE_TOKEN`、`APP_KEY`、`ADMIN_KEY`（production+preview，sensitive）。
- 每次提交 = `submissions/<id>/photo-1..N.jpg` + `submissions/<id>/meta.json`（status 待处理 → 已处理）。photo-1 整体，photo-2 吊牌/洗标，photo-3 瑕疵，4+ 补充。
- 访问控制：安装链接里的密钥 `https://yidan-resale.vercel.app/k/<APP_KEY>/`。密钥在路径里，所以 iOS“添加到主屏幕”后（独立存储）仍然带着；
  manifest 的 `start_url` 也是 `/k/<APP_KEY>/`。页面本身公开可访问，没密钥只能看到“链接少了钥匙”的提示，传不了东西。
  照片只能通过带密钥的 `/api/img` 看。
- 换密钥：改 Vercel 项目 env `APP_KEY`（connector 的 env 工具）→ 重新部署 → 更新 `.secret` → 把新链接重发给一丹并让她重新添加到主屏幕。

## 1b. 小熊（原创角色）
- 小熊是内联 SVG（`index.html` 里的 `Bear(kind)`，kind = head/peek/paws/hold/happy/sleep）+ CSS 动画（眨眼/挥手/跳跳/Zzz，`prefers-reduced-motion` 下关闭）。熊的毛色固定，领结/T恤/爱心跟随 4 个主题和深色模式。
- 位置：拍照页快门右上角探头的小熊、页头 logo、成功页开心小熊、存货页顶部拿衣架的小熊、存货空状态里睡觉的小熊。
- App 图标 = 一丹选的毛绒小熊图（白色毛绒熊头+粉色蝴蝶结+薰衣草衣架，“yidan resale”）。从 `dev/icon-source.jpg`（1024×1024）生成：apple-touch 180、192、512 为整图缩小；`icon-maskable-512.png` 把整图缩到 80% 放在取自图片边缘的粉色 (245,174,192) 底上（边缘羽化，保证在安全区内）；`favicon.ico`/`favicon-32.png` 取熊头裁切。重新生成用 PIL（见历史做法），上传见第 2 节的 upload_file。图标引用现在带 `?v=3`（index.html 的 link + api/[op].js 的 manifest icons，maskable 用 `/icon-maskable-512.png`）；再改图标请改成 `?v=4`。App 内的 SVG 小熊保持不变。
- `dev/` 里是小熊的设计稿和图标原图（bear.js / bear.css / gallery.html / icon-source.jpg），线上不部署。

## 2. 改 items.json 并重新部署
1. 编辑 `/workspace/resale-site/items.json`（字段见现有 index.html 里的渲染：id, name, size, condition, price, platforms[], status, photo, updated；status 取 待处理/已上架/有人问/已售出），改 `updated` 日期。
2. 部署（Vercel connector，namespace `user-Vercel`，工具 `create_deployment`，teamId 如上）。`$file:` 每次调用最多 4 个，所以：
   4 个文本文件用 `$file:`，`vercel.json`/`package.json` 直接写成字面内容，3 张 PNG 用事先 `upload_file` 过的 sha 引用。
   ```
   requestBody: {
     name:"yidan-resale", project:"yidan-resale", target:"production", projectSettings:{framework:null},
     files:[
      {file:"index.html", encoding:"utf-8", data:"$file:/workspace/resale-site/index.html"},
      {file:"items.json", encoding:"utf-8", data:"$file:/workspace/resale-site/items.json"},
      {file:"sw.js",      encoding:"utf-8", data:"$file:/workspace/resale-site/sw.js"},
      {file:"api/[op].js",encoding:"utf-8", data:"$file:/workspace/resale-site/api/[op].js"},
      {file:"vercel.json", encoding:"utf-8", data:"<vercel.json 的完整字面内容>"},
      {file:"package.json",encoding:"utf-8", data:"<package.json 的完整字面内容>"},
      {file:"icon-192.png", sha:"7e178925b516126708ccab238af1f0348287e2f7", size:37298},
      {file:"icon-512.png", sha:"6b1df8ed6ef95a2261f656d54d8069116a40332f", size:186710},
      {file:"icon-maskable-512.png", sha:"5f1b7b0d7dc4f3f95a3a43bbb05a27cce1cfeb6d", size:123461},
      {file:"apple-touch-icon.png", sha:"7cefc0f89d3552666e661f2cefa63665c13f8b8a", size:33398},
      {file:"favicon-32.png", sha:"5b948751dfef9d21acd60027c10c9332d6802a7a", size:1706},
      {file:"favicon.ico", sha:"b17aa138ae45ef4df45c556ee20116a4dcd7a29a", size:5808}
     ]}
   ```
   `target:"production"` 会自动把 yidan-resale.vercel.app 指到新版本。
   如果图标改了（共 6 个二进制：192/512/maskable/apple-touch/favicon-32/favicon.ico）：先 `base64 -w0 x.png > x.png.b64`，用 `upload_file`（body=`$file:…b64`，`xVercelDigest`=文件 SHA1，`contentLength`=字节数），再把新 sha/size 填进上面。
3. 验证（30 秒后）：
   ```
   K=$(grep '^APP_KEY=' /workspace/resale-site/.secret | cut -d= -f2)
   curl -s https://yidan-resale.vercel.app/items.json
   curl -s -o /dev/null -w '%{http_code}\n' https://yidan-resale.vercel.app/k/$K/
   curl -s -o /dev/null -w '%{http_code} %{content_type}\n' https://yidan-resale.vercel.app/k/$K/manifest.webmanifest
   ```
   都应 200，且 items.json 是你刚改的内容。

## 3. 取走一丹提交的东西（核心流程）
全部在 `/workspace/resale-site/` 下，脚本自己从 `.secret` 读 ADMIN_KEY。
```
cd /workspace/resale-site
./inbox.sh list            # 列出待处理：id、时间、几张、尺码、成色、价格、备注
./inbox.sh fetch           # 把所有待处理下载到 inbox/<id>/ （meta.json + photo-1.jpg …）
./inbox.sh done <id> [备注]  # 处理完标记为 已处理（从待处理里消失，一丹的存货页也不再显示）
./inbox.sh rm <id>         # 彻底删除这条提交和照片（测试数据用）
./inbox.sh all             # 看全部（含已处理）
```
等价的 curl（不用脚本时）：
```
ADMIN_KEY=$(grep '^ADMIN_KEY=' /workspace/resale-site/.secret | cut -d= -f2)
B=https://yidan-resale.vercel.app
# 列待处理
curl -s -H "x-admin-key: $ADMIN_KEY" "$B/api/admin?status=%E5%BE%85%E5%A4%84%E7%90%86"
# 下载一张照片（pathname 来自上面返回的 photos[].pathname）
mkdir -p inbox/<id> && curl -s -H "x-admin-key: $ADMIN_KEY" "$B/api/img?p=submissions/<id>/photo-1.jpg" -o inbox/<id>/photo-1.jpg
# 标记已处理
curl -s -X POST -H "x-admin-key: $ADMIN_KEY" -H 'content-type: application/json' -d '{"id":"<id>","status":"已处理","note":"可选备注"}' "$B/api/admin"
# 删除
curl -s -X DELETE -H "x-admin-key: $ADMIN_KEY" "$B/api/admin?id=<id>"
```
照片已在手机端压缩（长边 ≤1600px，JPEG≈0.8，已按 EXIF 摆正方向）。
处理流程：fetch → 看照片/字段 → 帮一丹写标题和描述、定价 → 在聊天里告诉她 → `done <id>`。

## 4. iPhone 安装步骤（发给一丹）
1. 在 **Safari** 里打开我发的链接（必须是 Safari，不是微信/Chrome 内置浏览器）。
2. 点底部中间的 **分享** 按钮（方框+向上箭头）。
3. 往下滑，点 **添加到主屏幕**。
4. 名称默认“转卖”，点右上角 **添加**。
5. 回到桌面，点那个粉色衣架小 T 图标 → 全屏打开，直接就是大大的拍照按钮。
Android Chrome：右上角 ⋮ → 添加到主屏幕 / 安装应用。

## 4b. 钥匙丢失时（2026-11-12 修）
- 前端取钥匙顺序：路径 `/k/<key>/` → `?k=` → localStorage → cookie `yr_k`；拿到后存 localStorage+cookie，并把地址栏改成 `/k/<key>/`（所以从根地址“添加到主屏幕”也会带钥匙）。
- 根地址的 manifest 会读 cookie `yr_k`，有效就把 start_url 写成 `/k/<key>/`。
- 没钥匙/钥匙失效：页面顶部黄色卡片，可直接粘贴专属链接 → 校验 → 跳到 `/k/<key>/`（主屏幕 app 里粘贴一次就修好，不必重装）。提交按钮不再灰掉，点了会明确说为什么发不出去。
- 诊断：函数日志会写 `manifest keyed|NO KEY <UA>`、`401 <method> <op> <UA>`、`photo ok`、`submit ok`、`photo too large`。Hobby 只留约 1 小时日志。
- `GET /api/admin?raw=1`（x-admin-key）列出 Blob 里所有文件，用来查“照片传了但没提交成功”的残留。

## 5. 已知注意点
- iOS 的 `capture="environment"` 点一下直接开后置相机；允许相机权限时选“允许”。真机行为我只能用 headless Chrome 模拟，未在真 iPhone 上跑过。
- 单张照片 >4.5MB 会被 Vercel function 拒绝；前端压缩后一般 ~200KB–1MB，超 3.8MB 会自动再压一次。
- 链接里的密钥是唯一门槛，别公开转发。
