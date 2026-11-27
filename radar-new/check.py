import sys,shutil
from playwright.sync_api import sync_playwright
des,n=sys.argv[1],sys.argv[2]; exp=37 if n=="d" else 29
shutil.copy(f'/workspace/radar-{des}-{n}.html',f'/tmp/tt/{des}-{n}/index.html')
base=f'http://localhost:8810/{des}-{n}/index.html'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',headless=True,args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':430,'height':1400},device_scale_factor=1,timezone_id='America/Los_Angeles')
    pg=ctx.new_page(); errs=[]
    pg.on('console',lambda m: errs.append((m.type,m.text)) if m.type in('error','warning') else None)
    pg.on('pageerror',lambda e: errs.append(('pageerror',str(e))))
    pg.goto(base); pg.wait_for_timeout(1500)
    k=pg.locator('.card').count(); print(des,n,'cards',k,'exp',exp,'cnt',pg.inner_text('#cnt'),'OK' if k==exp else 'MISMATCH')
    print('ids ok',pg.evaluate("[...document.querySelectorAll('.card')].every(c=>c.id==='ev-'+c.dataset.id)"),'scrollW',pg.evaluate("document.documentElement.scrollWidth"))
    if n=='d': pg.screenshot(path=f'/workspace/radar-{des}-top.png',clip={'x':0,'y':0,'width':430,'height':1400})
    res=[]
    for c in [' Dance class',' AI event',' Seasonal event',' K-pop concert','']:
        pg.click(f'[data-cat="{c}"]'); res.append(pg.inner_text('#cnt'))
    for i in [1,8,None]:
        pg.click(f'[data-day="{i if i is not None else ""}"]'); res.append(pg.inner_text('#cnt'))
    pg.click('details.more summary'); pg.fill('#q','jazz'); res.append('q:'+pg.inner_text('#cnt')); pg.fill('#q','')
    pg.select_option('#area','Eastside'); res.append('east:'+pg.inner_text('#cnt')); pg.select_option('#area','')
    pg.select_option('#sort','rank'); res.append(str(pg.evaluate("[...document.querySelectorAll('.gh')].length"))+' rank groups'); pg.select_option('#sort','time')
    pg.fill('#mp','30'); res.append('<=30:'+pg.inner_text('#cnt')); pg.fill('#mp','')
    pg.check('#hc'); res.append('hc:'+pg.inner_text('#cnt')); pg.uncheck('#hc')
    pg.check('#sk'); res.append('sk:'+pg.inner_text('#cnt')); pg.uncheck('#sk')
    print(res)
    pg.click('#rs'); pg.click('.card[data-id="cd-tue10-canada"] .title'); pg.wait_for_timeout(400)
    if n=='d':
        pg.evaluate('document.documentElement.style.scrollBehavior="auto"'); pg.wait_for_timeout(600)
        top=pg.evaluate("document.querySelector('.card[data-id=cd-tue10-canada]').getBoundingClientRect().top+scrollY-110")
        pg.evaluate('document.documentElement.style.scrollBehavior="auto"'); pg.evaluate(f'window.scrollTo(0,{top})'); pg.wait_for_timeout(400)
        print('card top',top); pg.screenshot(path=f'/workspace/radar-{des}-card.png',full_page=True,clip={'x':0,'y':max(0,top),'width':430,'height':1000})
    pg.click('[data-star="cd-tue10-canada"]'); f1=pg.evaluate('[...favs]')
    pg.click('[data-star="cd-tue10-canada"]'); print('favs',f1,pg.evaluate('[...favs]'))
    pg.evaluate("document.querySelectorAll('.card').forEach(c=>c.click())")
    if n=='d': pg.screenshot(path=f'/tmp/shots/{des}-allopen.png',full_page=True)
    pg.click('#tabd'); pg.wait_for_timeout(300)
    if n=='d': pg.screenshot(path=f'/tmp/shots/{des}-deck.png',clip={'x':0,'y':0,'width':430,'height':1100})
    d0=pg.inner_text('#dkn'); pg.click('#dkl'); pg.wait_for_timeout(450); pg.click('#dkx'); pg.wait_for_timeout(450)
    print('deck',d0,'->',pg.inner_text('#dkn'),pg.evaluate('[...favs]'))
    pg.evaluate("localStorage.removeItem('sdFavs')"); pg.click('#tabl')
    if n=='d':
        pg.fill('#q','zzzzqq'); pg.wait_for_timeout(300); pg.screenshot(path=f'/tmp/shots/{des}-empty.png',clip={'x':0,'y':0,'width':430,'height':900}); pg.fill('#q','')
    pg2=ctx.new_page(); pg2.on('pageerror',lambda e: errs.append(('pageerror2',str(e))))
    pg2.set_viewport_size({'width':430,'height':900})
    pg2.goto(base+'#ev-cd-tue10-canada'); pg2.wait_for_timeout(3000)
    print('deeplink',pg2.evaluate("(()=>{const c=document.getElementById('ev-cd-tue10-canada');const r=c.getBoundingClientRect();return {hl:c.classList.contains('hl'),open:c.classList.contains('open'),top:Math.round(r.top),bot:Math.round(r.bottom)}})()"))
    pg2.screenshot(path=f'/tmp/shots/{des}-{n}-deeplink.png')
    pg2.goto(base+'#cat=Dance class&day=1'); pg2.wait_for_timeout(500); print('hash filter',pg2.inner_text('#cnt'))
    print('pushbar',pg.evaluate("!!document.getElementById('pushbar')"),'ERRORS',errs)
    # reduced motion
    c2=b.new_context(viewport={'width':430,'height':900},reduced_motion='reduce'); p3=c2.new_page(); p3.goto(base); p3.wait_for_timeout(500)
    print('reduced-motion anim name:',p3.evaluate("getComputedStyle(document.querySelector('.card')).animationName"))
    b.close()
