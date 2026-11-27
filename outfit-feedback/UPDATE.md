# yidan-outfit-feedback — 维护手册
线上 API：https://yidan-outfit-feedback.vercel.app（Vercel 项目 `yidan-outfit-feedback`，team `sunny-yidans-projects` = `team_P5suEQI3DlvklWwREotOashv`，project id `prj_w9Cs82Q9XaMnH3ABdsimicYAJYXK`；**未连 GitHub**）。
私有 Blob store：`yidan-outfit-feedback-inbox`（`store_lBqOQ1BkoPLYVQHA`，pdx1）。env：`BLOB_READ_WRITE_TOKEN`、`APP_KEY`、`ADMIN_KEY`（后两个 sensitive，production+preview）。
不要碰 yidan-resale / seattle-events / K-pop / resale-tracking。

## 接口（api/[op].js，一个函数）
- `POST /api/click`（头 `x-key: <APP_KEY>`；CORS 只允许 https://sunny-xia-ada.github.io；Origin 不对 403，没 key 401）
  校验 click_id(uuid)、action∈{adopt,swap}、rec_id 在 `api/_allow.js` 白名单、swap 的 replaced_by_rec_id 必须是同一活动的另一套；
  event_id/event_name/date/items 以服务器白名单为准。同 click_id 重发幂等。限流：每 IP 60 次/分，失败鉴权 20 次/10 分，全局 300 次/小时（单实例内存，尽力而为）。
  存为 Blob `pending/<click_id>.json`。
- `GET /api/admin/list?status=pending|synced`、`POST /api/admin/mark-synced {ids:[]}`（pending→synced/）、`DELETE /api/admin/delete?id=`（头 `x-admin-key`，不接受带 Origin 的浏览器请求）。
- `/api/admin/:action` 靠 vercel.json 重写到 `/api/admin?sub=:action`。

## 文件
`.secret`（chmod 600，gitignore：APP_KEY / ADMIN_KEY / BASE）、`install_link.txt`（chmod 600，给一丹的完整链接，含钥匙）、
`make_allowlist.py`（从 /workspace/data/flow/outfit_recs.json 生成 api/_allow.js；推荐变了就重跑再部署）。

## 部署（和 yidan-resale 一样用 Vercel connector，不用 CLI）
`create_deployment`（namespace user-Vercel，teamId 如上）：name/project=`yidan-outfit-feedback`，target=production，projectSettings.framework=null，
files = api/[op].js、api/_allow.js、index.html、vercel.json（`$file:`，每次最多 4 个）+ package.json（字面内容）。
换钥匙：写新值到临时文件 → `create_project_env`（upsert，type=sensitive，value=`$file:`）→ 重新部署 → 更新 .secret / install_link.txt → 让一丹用新链接重新添加主屏幕。

## 取数据
`/workspace/data/flow/sync_outfit_feedback.sh`（`--dry-run` 先看；`delete <click_id>…` 删测试数据，同时删 CSV 行）→ `/workspace/data/flow/outfit_feedback.csv`。

## 页面
/workspace/wardrobe/build_types_cal.py + build_page.py（`PAGEV` 是 page_version，也是链接里的 `?v=`）→ `deploy_site.sh` → GitHub Pages `sunny-xia-ada/wardrobe`。
钥匙只在她手机 localStorage 里（`yidanOutfitKey_v1`），公开仓库里没有。

## Shuffle (S-ids), pools, scale  (added 2026-11-04)
- 「换一套」 after primary/A1/A2 generates deterministic S rec_ids in the page; the server (`api/_allow.js`: `POOLS`) re-derives and validates them
  (pool membership, 1 top + 1 bottom, <=1 outer/bag/shoes, FNV hash). Sync appends S recs to `/workspace/data/flow/outfit_recs.json` (role=shuffled).
- Pools come from `/workspace/wardrobe/pools.py` (status=='shipped' only, max `MAXSLOT`=120 per slot per event, hash-ordered, deterministic).
  Whenever inventory/pools change: `build_types_cal.py` -> `build_page.py` -> `make_allowlist.py` -> redeploy the API (else the server rejects S-ids built from new items) -> `deploy_site.sh`.
- Scale (3000 shipped + 600 photo items synthetic): build+export 0.05 s, page pool ~160 KB, server POOLS ~19 KB.

## Photo-entered items (P-*)  — PRIVATE
- `/workspace/wardrobe/add_photo_item.py` adds items (status 'owned', store '自有/照片录入') + thumbnail in `wardrobe/photo_items/` (local only).
- They are excluded from pools / allowlist / public page by construction (status!='shipped', explicit P- filter in pools.py) and
  `build_page.py` asserts no P- id, name, `photo_items` or `source_photo` string reaches the public HTML. Do NOT change this without Yidan's approval.

## 📷 Photos (added 2026-11-04, page v20261104-ph1/ph2)
- Page: 📷「拍下我的穿搭」 on every outfit card (occasion = that event) + global 📷 button (pick a calendar event or Power Jazz / Jazz Funk / Hip-hop / 编舞 / K-pop / Heels / 日常 / 其他, optional note). 1–6 photos, downscaled to 1600px JPEG 0.85 in the browser.
  Photos live only in IndexedDB on her phone until uploaded (offline queue + retry like clicks); never in the page, localStorage or repo.
- API `POST /api/photo` (user key, CORS github.io only): `image/jpeg` part (headers x-click-id, x-idx 1..6; <=3.5 MB, JPEG magic) -> `photos/<click_id>/<n>.jpg`;
  then JSON finalize {click_id, photo_count, rec_id, event_id?, occasion, note<=300, timestamp_pt,...} -> `pending/<click_id>.json` (action=photo). rec_id = `<primary rec_id>-P-<click_id[:6]>` (card) or `P-<YYYYMMDD>-<click_id[:6]>` (global).
  Rate limits: 80 req/min/IP, 400 photos/h, 20 bad-key/10 min. Admin: `GET /api/admin/photo?id=&idx=` (stream), `mark-synced` {ids, purge_photos}, `delete` (also removes photos).
- CSV `/workspace/data/flow/outfit_feedback.csv`: the 12 original columns + `occasion,note,photo_paths,matched_items,match_status` (old rows empty), and (2026-11-15) optional `outfit_rec_id,swapped_out,swapped_in` for per-outfit 📸 “换掉了” (old rows empty; live page without these fields is unchanged). Photos -> `/workspace/data/flow/outfit_photos/<date>/<click_id>_<n>.jpg` (dir 700).
- Photo finalize may include `outfit_rec_id` (the actual variant, including -A# / -S#), `swapped_out` (item ids from that outfit) and `swapped_in` (same-length list of closet ids or `not_in_closet`). Sync copies them onto the CSV row and the role=user_photo rec. `photo_to_wear_log.py` leaves wear_log columns unchanged and, once a photo is matched, appends 换掉了/换成了 into the notes field.
- `/workspace/data/flow/match_photo_outfits.py pending | show <id> | set <id> --items … --status matched|partial|new_items` (updates CSV + outfit_recs.json role=user_photo + inventory last_worn).
- Deploy: API via create_deployment (as above); page via build_page.py -> deploy_site.sh. Test cleanup: `sync_outfit_feedback.sh delete <click_id>…` (server, CSV row, local photos, user_photo recs).
