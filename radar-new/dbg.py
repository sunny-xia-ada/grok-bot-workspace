from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',headless=True,args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':430,'height':1400})
    pg.goto('http://localhost:8810/A-d/index.html'); pg.wait_for_timeout(1000)
    pg.click('[data-id="cd-tue10-canada"] .title'); pg.wait_for_timeout(1500)
    print(pg.evaluate("[scrollY,document.documentElement.scrollHeight,document.body.scrollHeight,document.querySelector('[data-id=cd-tue10-canada]').getBoundingClientRect().top, document.querySelector('[data-id=cd-tue10-canada]').offsetTop]"))
    b.close()
