#!/bin/bash
# copy page + icons + manifest into the gh-pages clone, commit and push
set -e
cd /tmp/wardrobe-site && git pull -q --rebase
cp /workspace/wardrobe/yidans-pink-wardrobe.html index.html
cp /workspace/wardrobe/site_icons/* . && cp /workspace/wardrobe/manifest.webmanifest .
git add -A && git commit -q -m "${1:-update}" && git push origin main
