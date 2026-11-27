from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',headless=True,args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':1300,'height':2200})
    pg.goto('https://www.coffeedance.org/book-online',wait_until='domcontentloaded')
    pg.wait_for_timeout(12000)
    for _ in range(6):
        pg.mouse.wheel(0,1200); pg.wait_for_timeout(1500)
    fr=[f for f in pg.frames]
    print([f.url[:80] for f in fr])
    for f in fr:
        t=f.inner_text('body')
        if 'Book Now' in t or 'Loading' in t:
            print(t[:4000]); break
    pg.screenshot(path='cd.png',full_page=True)
    b.close()
