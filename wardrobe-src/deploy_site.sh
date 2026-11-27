#!/bin/bash
# copy page + icons + manifest + version.json into the gh-pages clone, commit and push
# version.json drives the page’s auto-update checker (home-screen app reloads itself when it changes)
set -e
W=/workspace/wardrobe
cd /tmp/wardrobe-site && git pull -q --rebase
cp "$W/yidans-pink-wardrobe.html" index.html
cp "$W"/site_icons/* . && cp "$W/manifest.webmanifest" .
# version.json must match the version baked into the page (written by build_page.py); fall back to page_version.txt
PV=$(grep -o 'var PV0="[^"]*"' index.html | head -1 | sed 's/.*="//;s/"//')
[ -n "$PV" ] || PV=$(tr -d '[:space:]' < /workspace/data/flow/page_version.txt)
printf '{"v": "%s"}\n' "$PV" > version.json
git add -A && git commit -q -m "${1:-update}" && git push origin main
