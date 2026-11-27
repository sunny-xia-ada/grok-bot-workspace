import sys
from playwright.sync_api import sync_playwright
port=sys.argv[1]; exp=int(sys.argv[2]); tag=sys.argv[3]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',headless=True,args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':430,'height':1400},device_scale_factor=2,timezone_id='America/Los_Angeles')
    pg=ctx.new_page(); errs=[]
    pg.on('console',lambda m: errs.append((m.type,m.text)) if m.type in('error','warning') else None)
    pg.on('pageerror',lambda e: errs.append(('pageerror',str(e))))
    pg.goto(f'http://localhost:{port}/index.html'); pg.wait_for_timeout(1200)
    n=pg.locator('.card').count(); print(tag,'cards',n,'expected',exp,'cnt',pg.inner_text('#cnt'),'DATA',pg.evaluate('DATA.length'),'OK' if n==exp else 'MISMATCH')
    print('ids ok',pg.evaluate("[...document.querySelectorAll('.card')].every(c=>c.id==='ev-'+c.dataset.id)"))
    print('overflow-x',pg.evaluate("document.documentElement.scrollWidth"),'vs',430)
    if tag=='d':
        pg.screenshot(path='/workspace/radar-ui-top.png',clip={'x':0,'y':0,'width':430,'height':1400})
        pg.screenshot(path='/tmp/shots/full.png',full_page=True)
    # filters
    for c in [' Dance class',' AI event',' Seasonal event',' K-pop concert','']:
        pg.click(f'[data-cat="{c}"]'); print(' cat',c,pg.inner_text('#cnt'))
    for i in [1,8,None]:
        pg.click(f'[data-day="{i if i is not None else ""}"]'); print(' day',i,pg.inner_text('#cnt'))
    pg.click('details.more summary'); pg.fill('#q','jazz'); print(' search jazz',pg.inner_text('#cnt')); pg.fill('#q','')
    pg.select_option('#area','Eastside'); print(' eastside',pg.inner_text('#cnt')); pg.select_option('#area','')
    pg.select_option('#sort','rank'); print(' rank groups',pg.evaluate("[...document.querySelectorAll('.gd')].map(x=>x.textContent)")); pg.select_option('#sort','time')
    pg.fill('#mp','30'); print(' <=30',pg.inner_text('#cnt')); pg.fill('#mp','')
    pg.check('#hc'); print(' hide clash',pg.inner_text('#cnt')); pg.uncheck('#hc')
    pg.check('#sk'); print(' skip',pg.inner_text('#cnt')); pg.uncheck('#sk')
    # expand a card + fav
    pg.click('#rs'); pg.click('[data-id="cd-tue10-canada"] .title'); pg.wait_for_timeout(300)
    pg.locator('[data-id="cd-tue10-canada"]').scroll_into_view_if_needed()
    if tag=='d':
        box=pg.locator('[data-id="cd-tue10-canada"]').bounding_box(); print('card box',box)
        pg.evaluate("window.scrollTo(0,%d)"%max(0,pg.evaluate("document.querySelector('[data-id=cd-tue10-canada]').getBoundingClientRect().top+scrollY-120")))
        pg.wait_for_timeout(300); pg.screenshot(path='/workspace/radar-ui-expanded.png',clip={'x':0,'y':0,'width':430,'height':1400})
    pg.click('[data-star="cd-tue10-canada"]'); print(' favs',pg.evaluate('[...favs]'))
    pg.click('[data-star="cd-tue10-canada"]'); print(' favs',pg.evaluate('[...favs]'))
    # expand all
    pg.evaluate("document.querySelectorAll('.card').forEach(c=>c.click())")
    # deck
    pg.click('#tabd'); pg.wait_for_timeout(200); print(' deck',pg.inner_text('#dkn'))
    if tag=='d': pg.screenshot(path='/tmp/shots/deck.png',clip={'x':0,'y':0,'width':430,'height':1400})
    pg.click('#dkl'); pg.wait_for_timeout(400); print(' after like',pg.inner_text('#dkn'),pg.evaluate('[...favs]'))
    pg.click('#dkx'); pg.wait_for_timeout(400); print(' after x',pg.inner_text('#dkn'))
    pg.evaluate("localStorage.removeItem('sdFavs')")
    pg.click('#tabl')
    # deep link in a fresh page
    pg2=ctx.new_page(); pg2.on('pageerror',lambda e: errs.append(('pageerror2',str(e))))
    pg2.goto(f'http://localhost:{port}/index.html#ev-cd-tue10-canada'); pg2.wait_for_timeout(2500)
    print('deeplink:',pg2.evaluate("(()=>{const c=document.getElementById('ev-cd-tue10-canada');const r=c.getBoundingClientRect();return {hl:c.classList.contains('hl'),open:c.classList.contains('open'),top:Math.round(r.top),bot:Math.round(r.bottom),vh:innerHeight}})()"))
    pg2.screenshot(path=f'/tmp/shots/deeplink-{tag}.png')
    # deeplink to a low-priority + theme
    pg.evaluate("document.querySelectorAll('#dots button')[1].click()"); print('theme',pg.evaluate("document.documentElement.dataset.theme+' '+localStorage.yidanWardrobeTheme"))
    if tag=='d': pg.screenshot(path='/tmp/shots/lav.png',clip={'x':0,'y':0,'width':430,'height':900})
    print('pushbar',pg.evaluate("!!document.getElementById('pushbar')"))
    print('ERRORS',errs)
    b.close()
