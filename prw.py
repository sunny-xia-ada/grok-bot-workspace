from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',headless=True,args=['--no-sandbox'])
    pg=b.new_context(viewport={'width':1300,'height':3000},timezone_id='America/Los_Angeles').new_page()
    for u in sys.argv[1:]:
        pg.goto(u,wait_until='domcontentloaded'); pg.wait_for_timeout(12000)
        print('#####',u); print(pg.inner_text('body')[:9000])
        print([a for a in pg.eval_on_selector_all('a','e=>e.map(x=>x.href)') if 'momence' in a][:60])
    b.close()
