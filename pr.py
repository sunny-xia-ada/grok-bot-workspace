from playwright.sync_api import sync_playwright
import re
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',headless=True,args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':1300,'height':2200},timezone_id='America/Los_Angeles',locale='en-US')
    pg=ctx.new_page()
    pg.goto('https://www.poproxdance.com/book-a-class',wait_until='domcontentloaded')
    pg.wait_for_timeout(10000)
    def dump(label):
        t=pg.inner_text('body'); i=t.find('Today') if 'Today' in t else t.find('Teacher'); j=t.find('Our kids + adult')
        print('=====',label); print(t[t.find('Teacher')-60:j])
    def clk(txt):
        loc=pg.get_by_text(re.compile(r'^'+txt+r'$')).first
        loc.click(); pg.wait_for_timeout(4000)
    clk('31'.join(['Oct ','']))  if False else None
    ids=['29102026','30102026','31102026','01112026','02112026','03112026','04112026','05112026','06112026']
    for i in ids:
        loc=pg.locator('[id="'+i+'"]')
        if loc.count()==0:
            arrows=pg.locator('.week_arrow, [class*=arrow], [class*=next]')
            print('arrows',arrows.count(), [arrows.nth(k).get_attribute('class') for k in range(arrows.count())])
            pg.get_by_text('→',exact=True).first.click(force=True); pg.wait_for_timeout(3000)
        pg.locator('[id="'+i+'"]').first.click(force=True); pg.wait_for_timeout(3500); dump(i)
    b.close()
