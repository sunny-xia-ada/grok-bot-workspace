#!/bin/bash
# Local preview with SAMPLE data on :8812 (never deployed).
rm -rf /tmp/prev && mkdir -p /tmp/prev && cp /workspace/resale-site/index.html /workspace/resale-site/apple-touch-icon.png /tmp/prev/
cat > /tmp/prev/items.json <<'JSON'
{"updated":"2026-11-02","items":[
{"id":"a1","name":"Patagonia 抓绒外套","size":"M","condition":"9成新","price":"$45","platforms":[{"name":"Poshmark","url":"https://poshmark.com"},{"name":"eBay","url":"https://ebay.com"}],"status":"有人问","updated":"2026-11-02"},
{"id":"a2","name":"Levi's 501 牛仔裤","size":"W30","condition":"8成新","price":"$30","platforms":[{"name":"Depop"}],"status":"已售出","updated":"2026-11-01"},
{"id":"a3","name":"Uniqlo 羊毛衫","size":"S","condition":"全新带吊牌","price":"$20","platforms":[],"status":"待处理","updated":"2026-10-31"},
{"id":"a4","name":"Lululemon 瑜伽裤","size":"6","condition":"9成新","price":"$38","platforms":[{"name":"Facebook Marketplace"},{"name":"Poshmark","url":"https://poshmark.com"}],"status":"已上架","updated":"2026-10-30"}]}
JSON
pkill -f "http.server 8812"; cd /tmp/prev && (python3 -m http.server 8812 >/dev/null 2>&1 &); sleep 1
