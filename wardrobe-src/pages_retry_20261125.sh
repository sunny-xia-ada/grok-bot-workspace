#!/bin/bash
# Retry GitHub Pages deploy for 20261125-d1 after GitHub outage
LOG=/workspace/wardrobe/pages_retry_20261125.log
for i in $(seq 1 30); do
  v=$(curl -s "https://sunny-xia-ada.github.io/wardrobe/version.json?t=$(date +%s)")
  if echo "$v" | grep -q 20261125-d1; then echo "$(date) LIVE $v" >> $LOG; exit 0; fi
  st=$(curl -s https://www.githubstatus.com/api/v2/components.json | python3 -c "import json,sys;print([c['status'] for c in json.load(sys.stdin)['components'] if c['name']=='Pages'][0])")
  echo "$(date) try $i pages=$st live=$v" >> $LOG
  if [ "$st" = "operational" ]; then
    cd /tmp/wardrobe-site && git pull -q --rebase && git commit --allow-empty -qm "retrigger pages deploy 20261125-d1" && git push -q >> $LOG 2>&1
    sleep 300
    v=$(curl -s "https://sunny-xia-ada.github.io/wardrobe/version.json?t=$(date +%s)")
    if echo "$v" | grep -q 20261125-d1; then echo "$(date) LIVE $v" >> $LOG; exit 0; fi
  fi
  sleep 600
done
echo "$(date) GAVE UP" >> $LOG; exit 1
