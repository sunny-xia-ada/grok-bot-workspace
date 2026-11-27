# Yidan’s resale — maintenance hand booklet (PWA  version)

online: https://yidan-resale.vercel.app  (Vercel project `yidan-resale`, team `sunny-yidans-projects`, 
team id `team_P5suEQI3DlvklWwREotOashv`, project id `prj_RANv1RbLoY3iFWHHg7ciSVMES7VQ`)
**don’t bump `resale-tracking`(Muse  ). **

## 1. structure
| file |  work  use |
|---|---|
| `index.html` | whole  App(photos page + inventory page,  single file) |
| `items.json` | inventory data `{"updated":"YYYY-MM-DD","items":[...]}`(now at  is empty list) |
| `sw.js` |  extremely simple service worker(web network first,  not bump /api/) |
| `api/[op].js` | the only serverless function: manifest / photo / submit / mine / img / admin |
| `vercel.json`, `package.json` | road rebuild write, depends on `@vercel/blob` |
| `icon-192.png` `icon-512.png` `icon-maskable-512.png` `apple-touch-icon.png` `favicon.ico` `favicon-32.png` | App icon( come self Yidan  choose   fleece  small  bear  image `dev/icon-source.jpg`; `icon.svg`  is  vintage  flat version,  already abandon use) |
| `.secret`(chmod 600,  already gitignore) | `APP_KEY` / `ADMIN_KEY` / `INSTALL_URL`. **don’t  stick  to chat days  in**(INSTALL_URL except outer,  is  need  send give Yidan  ) |
| `inbox.sh` | manage member  foot  this:  take/mark/ delete except submit |
| `inbox/<id>/` | below load below  come   submit(meta.json + photo-N.jpg),  already gitignore |

-  save store: Vercel Blob **private has ** store `yidan-resale-inbox`. env: `BLOB_READ_WRITE_TOKEN`, `APP_KEY`, `ADMIN_KEY`(production+preview, sensitive). 
-  each  times submit = `submissions/<id>/photo-1..N.jpg` + `submissions/<id>/meta.json`(status Pending → Processed). photo-1 overall, photo-2 tag/care label, photo-3 flaws, 4+  fill in fill. 
- visit ask control: the key in the install link `https://yidan-resale.vercel.app/k/<APP_KEY>/`. secret key at road path in,    iOS"Add to Home Screen" after (standalone save store) still bring  ; 
  manifest   `start_url` is also `/k/<APP_KEY>/`. the page itself is publicly accessible,  no secret key only  can see  to"chain connect few   key"  notice,  send  not  things. 
  photos can only be sent through the key-protected `/api/img` see. 
-  swap secret key:  change Vercel project env `APP_KEY`(connector   env tools)→ again new  part office → update `.secret` → Resend the new link to Yidan and have her add it to the home screen again. 

## 1b.  small  bear (original character)
-  small  bear  is  inside join SVG(`index.html`  in   `Bear(kind)`, kind = head/peek/paws/hold/happy/sleep)+ CSS move painting (blink/wave hand/ dance  dance/Zzz, `prefers-reduced-motion` below Close). bear   fleece   regular, collar tie/T shirt/heart follow 4   theme  and  dark  model style. 
-  spots  place: the bear peeking from the upper right of the shutter on the photo page, page  head logo,  become work page  open heart small  bear, the bear holding a hanger at the top of the inventory page, inventory empty status  in sleep  small  bear. 
- App icon = Yidan  choose   fleece  small  bear  image (white fleece bear  head+pink butterfly butterfly tie+scent top grass top rack, "yidan resale").  from `dev/icon-source.jpg`(1024×1024)generate: apple-touch 180, 192, 512  for whole image shrink small; `icon-maskable-512.png`  whole image shrink to 80%  put at  take self image  photo  side edge  pink (245,174,192) bottom on ( side edge down , ensure at safe full  area  inside); `favicon.ico`/`favicon-32.png`  take  bear  head crop. again new generate  use PIL(see history make  method),  on  send see No. 2 festival   upload_file. icon pull use now at  bring `?v=3`(index.html   link + api/[op].js   manifest icons, maskable  use `/icon-maskable-512.png`);  then  change icon  please  change  become `?v=4`. App  inside   SVG  small  bear keep not change. 
- `dev/` contains the bear design sketches and original icon art(bear.js / bear.css / gallery.html / icon-source.jpg), online  not  part office. 

## 2.  change items.json  and again new  part office
1. edit `/workspace/resale-site/items.json`( letters  section see current has  index.html  in  render: id, name, size, condition, price, platforms[], status, photo, updated; status  take Pending/ already listed/people have asked/Sold  out),  change `updated` date. 
2.  part office (Vercel connector, namespace `user-Vercel`, tools `create_deployment`, teamId  if  on). `$file:`  each  times  tone  use  most  many 4  ,   : 
   4   text  this file  use `$file:`, `vercel.json`/`package.json` directly write  become  letters  side content, 3  photos PNG  use  matter  first `upload_file`    sha pull use. 
   ```
   requestBody: {
     name:"yidan-resale", project:"yidan-resale", target:"production", projectSettings:{framework:null},
     files:[
      {file:"index.html", encoding:"utf-8", data:"$file:/workspace/resale-site/index.html"},
      {file:"items.json", encoding:"utf-8", data:"$file:/workspace/resale-site/items.json"},
      {file:"sw.js",      encoding:"utf-8", data:"$file:/workspace/resale-site/sw.js"},
      {file:"api/[op].js",encoding:"utf-8", data:"$file:/workspace/resale-site/api/[op].js"},
      {file:"vercel.json", encoding:"utf-8", data:"<vercel.json   complete  letters  side content>"},
      {file:"package.json",encoding:"utf-8", data:"<package.json   complete  letters  side content>"},
      {file:"icon-192.png", sha:"7e178925b516126708ccab238af1f0348287e2f7", size:37298},
      {file:"icon-512.png", sha:"6b1df8ed6ef95a2261f656d54d8069116a40332f", size:186710},
      {file:"icon-maskable-512.png", sha:"5f1b7b0d7dc4f3f95a3a43bbb05a27cce1cfeb6d", size:123461},
      {file:"apple-touch-icon.png", sha:"7cefc0f89d3552666e661f2cefa63665c13f8b8a", size:33398},
      {file:"favicon-32.png", sha:"5b948751dfef9d21acd60027c10c9332d6802a7a", size:1706},
      {file:"favicon.ico", sha:"b17aa138ae45ef4df45c556ee20116a4dcd7a29a", size:5808}
     ]}
   ```
   `target:"production"`  will automatic  yidan-resale.vercel.app finger to  new  version  this. 
    if if icon  change  ( total 6   two  enter system: 192/512/maskable/apple-touch/favicon-32/favicon.ico):  first `base64 -w0 x.png > x.png.b64`,  use `upload_file`(body=`$file:...b64`, `xVercelDigest`=file SHA1, `contentLength`= letters  festival  number),  then   new sha/size  fill  enter  on  side. 
3. verify (30 second after): 
   ```
   K=$(grep '^APP_KEY=' /workspace/resale-site/.secret | cut -d= -f2)
   curl -s https://yidan-resale.vercel.app/items.json
   curl -s -o /dev/null -w '%{http_code}\n' https://yidan-resale.vercel.app/k/$K/
   curl -s -o /dev/null -w '%{http_code} %{content_type}\n' https://yidan-resale.vercel.app/k/$K/manifest.webmanifest
   ```
    all  should 200,  and items.json  is  you  just  change   content. 

## 3. pick up what Yidan submitted( verify heart flow  process)
All at `/workspace/resale-site/` below, foot  this yourself from `.secret`  read ADMIN_KEY. 
```
cd /workspace/resale-site
./inbox.sh list            # lists Pending: id, time,  several  photos, size, condition, price, notes
./inbox.sh fetch           #    has  Pending below load to inbox/<id>/ (meta.json + photo-1.jpg ...)
./inbox.sh done <id> [notes]  #  place manage done mark  for Processed( from Pending  in disappear, Yidan’s inventory page is no longer shown either)
./inbox.sh rm <id>         # permanently delete this submission and its photos(test data  use)
./inbox.sh all             # see All(includes Processed)
```
 wait price  curl(no need to foot  this  time): 
```
ADMIN_KEY=$(grep '^ADMIN_KEY=' /workspace/resale-site/.secret | cut -d= -f2)
B=https://yidan-resale.vercel.app
# list Pending
curl -s -H "x-admin-key: $ADMIN_KEY" "$B/api/admin?status=%E5%BE%85%E5%A4%84%E7%90%86"
# below load one  photos photos(pathname  come self on  side  return  back   photos[].pathname)
mkdir -p inbox/<id> && curl -s -H "x-admin-key: $ADMIN_KEY" "$B/api/img?p=submissions/<id>/photo-1.jpg" -o inbox/<id>/photo-1.jpg
# mark Processed
curl -s -X POST -H "x-admin-key: $ADMIN_KEY" -H 'content-type: application/json' -d '{"id":"<id>","status":" Processed","note":" can  choose notes"}' "$B/api/admin"
#  delete except
curl -s -X DELETE -H "x-admin-key: $ADMIN_KEY" "$B/api/admin?id=<id>"
```
photos  already at hand client-side compression ( long  side ≤1600px, JPEG≈0.8,  already  press EXIF set proper side toward). 
 place manage flow  process: fetch → see photos/ letters  section → help Yidan  write title  and  description, pricing → at chat days  in tell she → `done <id>`. 

## 4. iPhone safe pack  step sudden ( send give Yidan)
1. at **Safari**  in open I  send   chain connect (must  is  Safari, is not WeChat/Chrome  inside  place browse exhibition device). 
2.  tap bottom part  mid between  **share** button(box+ toward  on arrow head). 
3. toward below  swipe,  tap **Add to Home Screen**. 
4. name silent confirm"resale",  tap right on  corner **add plus**. 
5. back to table side,  tap  that   pink  top rack small T icon →  full screen open, it is simply a big camera shutter button. 
Android Chrome: right on  corner ⋮ → Add to Home Screen / safe pack  should  use. 

## 4b. key lost time (2026-11-12  fix)
-  before end take key smooth order: road path `/k/<key>/` → `?k=` → localStorage → cookie `yr_k`;  take  to  after  save localStorage+cookie,  and   address bar change  become `/k/<key>/`(   from root address"Add to Home Screen" also  will  bring key). 
- root address   manifest  will  read cookie `yr_k`,  has effect then   start_url  write  become `/k/<key>/`. 
-  no key/key expired: the yellow card at the top of the page,  can paste directly stick private link → school experience →  dance  to `/k/<key>/`(main screen app paste it in once and it’s fixed,  not  must again pack). submit button  not  then  gray drop,  tap   will bright confirm  say why  send  not  out  go . 
- diagnostics: letter number  ambition will  write `manifest keyed|NO KEY <UA>`, `401 <method> <op> <UA>`, `photo ok`, `submit ok`, `photo too large`. Hobby  only keep about  1  hours  ambition. 
- `GET /api/admin?raw=1`(x-admin-key)lists Blob  in   has  file,  use  come  check"the photos uploaded but the submit did not go through" leftover. 

## 5.  already know note  tap
- iOS   `capture="environment"`  tap  one below directly open  after  place camera; when you allow camera access, choose"allow". for real-device behavior I can only use headless Chrome simulate,  not at  truly iPhone  on  run  . 
-  single  photos photos >4.5MB  will   Vercel function decline;  before client compression after  one kind ~200KB–1MB,  super 3.8MB  will automatic then press one  times. 
- the key in the link is the only access gate,  don’t public turn send. 
