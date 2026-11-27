from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',headless=True,args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':430,'height':900},device_scale_factor=2)
    pg=ctx.new_page(); pg.goto('http://localhost:8801/index.html#ev-cd-tue10-canada')
    for t in (500,1500,3000):
        pg.wait_for_timeout(t if t==500 else 1000)
        print(pg.evaluate("(()=>{const c=document.getElementById('ev-cd-tue10-canada');const r=c.getBoundingClientRect();return [Math.round(r.top),Math.round(r.bottom),scrollY,c.classList.contains('hl')]})()"))
    print(pg.evaluate('[document.documentElement.scrollHeight,innerHeight,scrollY]'));pg.screenshot(path='/tmp/shots/dl900.png')
    b.close()
