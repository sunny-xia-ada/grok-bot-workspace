from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',headless=True,args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':430,'height':1400},device_scale_factor=2)
    a=ctx.new_page(); a.goto('file:///workspace/wardrobe/yidans-pink-wardrobe.html'); a.wait_for_timeout(1500)
    a.screenshot(path='/tmp/shots/ref_a.png',clip={'x':0,'y':0,'width':430,'height':1400})
    r=ctx.new_page(); r.goto('http://localhost:8801/index.html'); r.wait_for_timeout(1500)
    r.screenshot(path='/tmp/shots/ref_r.png',clip={'x':0,'y':0,'width':430,'height':1400})
    b.close()
from PIL import Image
a=Image.open('/tmp/shots/ref_a.png');r=Image.open('/tmp/shots/ref_r.png')
im=Image.new('RGB',(a.width+r.width+40,a.height),(255,255,255));im.paste(a,(0,0));im.paste(r,(a.width+40,0))
im.save('/workspace/wardrobe-ref.png')
a.save('/tmp/shots/wardrobe_only.png')
