# yidan-outfit-feedback — maintenance hand booklet
online API: https://yidan-outfit-feedback.vercel.app(Vercel project `yidan-outfit-feedback`, team `sunny-yidans-projects` = `team_P5suEQI3DlvklWwREotOashv`, project id `prj_w9Cs82Q9XaMnH3ABdsimicYAJYXK`; ** not even GitHub**). 
private has  Blob store: `yidan-outfit-feedback-inbox`(`store_lBqOQ1BkoPLYVQHA`, pdx1). env: `BLOB_READ_WRITE_TOKEN`, `APP_KEY`, `ADMIN_KEY`( after two sensitive, production+preview). 
don’t bump yidan-resale / seattle-events / K-pop / resale-tracking. 

## interface (api/[op].js,  one  letter number)
- `POST /api/click`(head `x-key: <APP_KEY>`; CORS  only allow https://sunny-xia-ada.github.io; Origin  not  for 403,  no key 401)
  school experience click_id(uuid), action∈{adopt,swap}, rec_id at `api/_allow.js` white  name  single, swap   replaced_by_rec_id must  is  same  one events   other  one  looks; 
  event_id/event_name/date/items the server allowlist is authoritative.  same click_id again send power wait. limit flow:  each IP 60  times/ , auth failure 20  times/10  ,  full office 300  times/ hours( single real example  inside  save, fully power  and  for). 
   save  for Blob `pending/<click_id>.json`. 
- `GET /api/admin/list?status=pending|synced`, `POST /api/admin/mark-synced {ids:[]}`(pending→synced/), `DELETE /api/admin/delete?id=`(head `x-admin-key`,  not accept bring Origin  browse exhibition device please request). 
- `/api/admin/:action` against vercel.json again write  to `/api/admin?sub=:action`. 

## file
`.secret`(chmod 600, gitignore: APP_KEY / ADMIN_KEY / BASE), `install_link.txt`(chmod 600, the complete link for Yidan, includes key), 
`make_allowlist.py`( from /workspace/data/flow/outfit_recs.json generate api/_allow.js; Recommended if it changes, rerun and redeploy). 

##  part office ( and  yidan-resale  one kind use Vercel connector, no need to CLI)
`create_deployment`(namespace user-Vercel, teamId  if  on): name/project=`yidan-outfit-feedback`, target=production, projectSettings.framework=null, 
files = api/[op].js, api/_allow.js, index.html, vercel.json(`$file:`,  each  times  most  many 4  )+ package.json( letters  side content). 
 swap key: write the new values to a temp file → `create_project_env`(upsert, type=sensitive, value=`$file:`)→ again new  part office → update .secret / install_link.txt → have Yidan add the app to the home screen again with the new link. 

##  take data
`/workspace/data/flow/sync_outfit_feedback.sh`(`--dry-run`  first see; `delete <click_id>...`  delete test data,  same  time  delete CSV  ok)→ `/workspace/data/flow/outfit_feedback.csv`. 

## page  side
/workspace/wardrobe/build_types_cal.py + build_page.py(`PAGEV`  is  page_version, is also chain connect in   `?v=`)→ `deploy_site.sh` → GitHub Pages `sunny-xia-ada/wardrobe`. 
key  only at she  hand machine localStorage  in (`yidanOutfitKey_v1`), public  store in no. 

## Shuffle (S-ids), pools, scale  (added 2026-11-04)
- "Try another look" after primary/A1/A2 generates deterministic S rec_ids in the page; the server (`api/_allow.js`: `POOLS`) re-derives and validates them
  (pool membership, 1 top + 1 bottom, <=1 outer/bag/shoes, FNV hash). Sync appends S recs to `/workspace/data/flow/outfit_recs.json` (role=shuffled).
- Pools come from `/workspace/wardrobe/pools.py` (status=='shipped' only, max `MAXSLOT`=120 per slot per event, hash-ordered, deterministic).
  Whenever inventory/pools change: `build_types_cal.py` -> `build_page.py` -> `make_allowlist.py` -> redeploy the API (else the server rejects S-ids built from new items) -> `deploy_site.sh`.
- Scale (3000 shipped + 600 photo items synthetic): build+export 0.05 s, page pool ~160 KB, server POOLS ~19 KB.

## Photo-entered items (P-*)  — PRIVATE
- `/workspace/wardrobe/add_photo_item.py` adds items (status 'owned', store ' its own/photo intake') + thumbnail in `wardrobe/photo_items/` (local only).
- They are excluded from pools / allowlist / public page by construction (status!='shipped', explicit P- filter in pools.py) and
  `build_page.py` asserts no P- id, name, `photo_items` or `source_photo` string reaches the public HTML. Do NOT change this without Yidan’s approval.

## 📷 Photos (added 2026-11-04, page v20261104-ph1/ph2)
- Page: 📷"Log what I wore" on every outfit card (occasion = that event) + global 📷 button (pick a calendar event or Power Jazz / Jazz Funk / Hip-hop / choreography / K-pop / Heels / everyday / other, optional note). 1–6 photos, downscaled to 1600px JPEG 0.85 in the browser.
  Photos live only in IndexedDB on her phone until uploaded (offline queue + retry like clicks); never in the page, localStorage or repo.
- API `POST /api/photo` (user key, CORS github.io only): `image/jpeg` part (headers x-click-id, x-idx 1..6; <=3.5 MB, JPEG magic) -> `photos/<click_id>/<n>.jpg`;
  then JSON finalize {click_id, photo_count, rec_id, event_id?, occasion, note<=300, timestamp_pt,...} -> `pending/<click_id>.json` (action=photo). rec_id = `<primary rec_id>-P-<click_id[:6]>` (card) or `P-<YYYYMMDD>-<click_id[:6]>` (global).
  Rate limits: 80 req/min/IP, 400 photos/h, 20 bad-key/10 min. Admin: `GET /api/admin/photo?id=&idx=` (stream), `mark-synced` {ids, purge_photos}, `delete` (also removes photos).
- CSV `/workspace/data/flow/outfit_feedback.csv`: the 12 original columns + `occasion,note,photo_paths,matched_items,match_status` (old rows empty), and (2026-11-15) optional `outfit_rec_id,swapped_out,swapped_in` for per-outfit 📸 "was swapped" (old rows empty; live page without these fields is unchanged). Photos -> `/workspace/data/flow/outfit_photos/<date>/<click_id>_<n>.jpg` (dir 700).
- Photo finalize may include `outfit_rec_id` (the actual variant, including -A# / -S#), `swapped_out` (item ids from that outfit) and `swapped_in` (same-length list of closet ids or `not_in_closet`). Sync copies them onto the CSV row and the role=user_photo rec. `photo_to_wear_log.py` leaves wear_log columns unchanged and, once a photo is matched, appends was swapped/switch to   into the notes field.
- `/workspace/data/flow/match_photo_outfits.py pending | show <id> | set <id> --items ... --status matched|partial|new_items` (updates CSV + outfit_recs.json role=user_photo + inventory last_worn).
- Deploy: API via create_deployment (as above); page via build_page.py -> deploy_site.sh. Test cleanup: `sync_outfit_feedback.sh delete <click_id>...` (server, CSV row, local photos, user_photo recs).
