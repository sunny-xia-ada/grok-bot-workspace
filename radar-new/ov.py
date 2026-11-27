from playwright.sync_api import sync_playwright
import shutil
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',headless=True,args=['--no-sandbox'])
    for des in 'CDE':
        shutil.copy(f'/workspace/radar-{des}-d.html',f'/tmp/tt/{des}-d/index.html')
        for w in (320,375,430,640):
            pg=b.new_page(viewport={'width':w,'height':900}); errs=[]
            pg.on('pageerror',lambda e: errs.append(str(e)))
            pg.goto(f'http://localhost:8810/{des}-d/index.html'); pg.wait_for_timeout(600)
            pg.evaluate("document.querySelectorAll('.card').forEach(c=>c.click())")
            print(des,w,'scrollW',pg.evaluate('document.documentElement.scrollWidth'),'bodyW',pg.evaluate('document.body.scrollWidth'),errs)
            if des=='B' and w==320: pg.screenshot(path='/tmp/shots/B320.png')
            if des=='A' and w==320: pg.screenshot(path='/tmp/shots/A320.png')
            pg.close()
    b.close()
