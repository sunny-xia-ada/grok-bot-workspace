from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',headless=True,args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':1300,'height':2200})
    pg.goto('https://www.coffeedance.org/book-online',wait_until='domcontentloaded')
    pg.wait_for_timeout(12000)
    btns=pg.locator('button[aria-label], [data-hook*="next"], [data-hook*="arrow"]')
    print([ (btns.nth(i).get_attribute('aria-label'),btns.nth(i).get_attribute('data-hook')) for i in range(min(btns.count(),40))])
    for w in range(3):
        print('=====WEEK',w)
        print(pg.locator('[data-hook="weekly-timetable"], body').first.inner_text()[:100] if False else '')
        t=pg.inner_text('body'); i=t.find('Weekly Class Schedule'); j=t.find('Contact Us')
        print(t[i:j])
        nx=pg.locator('[data-hook="next-arrow"]')
        print('next count',nx.count())
        if nx.count()==0: break
        nx.first.click(); pg.wait_for_timeout(6000)
    b.close()
