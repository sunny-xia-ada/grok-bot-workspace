#!/bin/bash
# Admin tool for Yidan’s resale submissions. Reads keys from /workspace/resale-site/.secret (never print them).
#   ./inbox.sh list            -> pending (Pending) submissions, one line each
#   ./inbox.sh fetch           -> download every pending submission to inbox/<id>/ (meta.json + photo-N.jpg)
#   ./inbox.sh done <id> [note]-> mark processed (it will  from  she  hand machine " inventory" in disappear)
#   ./inbox.sh rm <id>         -> permanently delete a submission (blobs + record)
#   ./inbox.sh all             -> JSON of ALL submissions (any status)
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
ADMIN_KEY="$(grep '^ADMIN_KEY=' "$HERE/.secret" | cut -d= -f2)"
BASE="${RESALE_BASE:-https://yidan-resale.vercel.app}"
H=(-H "x-admin-key: $ADMIN_KEY")
cmd="${1:-list}"
case "$cmd" in
  list)  curl -fsS "${H[@]}" "$BASE/api/admin?status=%E5%BE%85%E5%A4%84%E7%90%86" | python3 -c '
import json,sys
d=json.load(sys.stdin)
print(d["count"],"pending")
for s in d["submissions"]:
    f=s["fields"]; print(s["id"],s["created"],"photos=%d"%len(s["photos"]),"size=%s cond=%s price=%s note=%s"%(f.get("size"),f.get("condition"),f.get("price"),f.get("note")))'
  ;;
  all)   curl -fsS "${H[@]}" "$BASE/api/admin" ;;
  fetch) tmp="$(mktemp)"; curl -fsS "${H[@]}" "$BASE/api/admin?status=%E5%BE%85%E5%A4%84%E7%90%86" > "$tmp"
         python3 - "$tmp" "$HERE" "$BASE" "$ADMIN_KEY" <<'PY'
import json,sys,os,urllib.request,urllib.parse
tmp,here,base,key=sys.argv[1:5]
d=json.load(open(tmp))
for s in d["submissions"]:
    out=os.path.join(here,"inbox",s["id"]); os.makedirs(out,exist_ok=True)
    json.dump(s,open(os.path.join(out,"meta.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=2)
    for p in s["photos"]:
        name=os.path.basename(p["pathname"]); dest=os.path.join(out,name)
        if os.path.exists(dest) and os.path.getsize(dest)==p["size"]: continue
        req=urllib.request.Request(base+"/api/img?p="+urllib.parse.quote(p["pathname"]),headers={"x-admin-key":key})
        open(dest,"wb").write(urllib.request.urlopen(req).read())
    print("fetched",s["id"],"->",out,"(%d photos)"%len(s["photos"]))
if not d["submissions"]: print("no pending submissions")
PY
         rm -f "$tmp" ;;
  done)  id="${2:?id}"; note="${3:-}"; curl -fsS "${H[@]}" -H 'content-type: application/json' -X POST "$BASE/api/admin" -d "$(python3 -c 'import json,sys;print(json.dumps({"id":sys.argv[1],"status":" Processed","note":sys.argv[2]}))' "$id" "$note")"; echo ;;
  rm)    id="${2:?id}"; curl -fsS "${H[@]}" -X DELETE "$BASE/api/admin?id=$id"; echo ;;
  *) echo "usage: $0 list|fetch|done <id> [note]|rm <id>|all"; exit 1 ;;
esac
