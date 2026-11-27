#!/bin/bash
# Local preview with SAMPLE data on :8812 (never deployed).
rm -rf /tmp/prev && mkdir -p /tmp/prev && cp /workspace/resale-site/index.html /workspace/resale-site/apple-touch-icon.png /tmp/prev/
cat > /tmp/prev/items.json <<'JSON'
{"updated":"2026-11-02","items":[
{"id":"a1","name":"Patagonia fleece outerwear","size":"M","condition":" excellent condition","price":"$45","platforms":[{"name":"Poshmark","url":"https://poshmark.com"},{"name":"eBay","url":"https://ebay.com"}],"status":" people have asked","updated":"2026-11-02"},
{"id":"a2","name":"Levi’s 501 jeans","size":"W30","condition":"8 become  new","price":"$30","platforms":[{"name":"Depop"}],"status":" Sold  out","updated":"2026-11-01"},
{"id":"a3","name":"Uniqlo sheep  fleece shirt","size":"S","condition":" brand new with tags","price":"$20","platforms":[],"status":" Pending","updated":"2026-10-31"},
{"id":"a4","name":"Lululemon yoga pants","size":"6","condition":" excellent condition","price":"$38","platforms":[{"name":"Facebook Marketplace"},{"name":"Poshmark","url":"https://poshmark.com"}],"status":" already listed","updated":"2026-10-30"}]}
JSON
pkill -f "http.server 8812"; cd /tmp/prev && (python3 -m http.server 8812 >/dev/null 2>&1 &); sleep 1
