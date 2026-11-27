import shutil,sys
from playwright.sync_api import sync_playwright
shutil.copy('/workspace/radar-B-cal.html','/tmp/tt/cal/index.html')
base='http://localhost:8811/index.html'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',headless=True,args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,timezone_id='America/Los_Angeles',has_touch=True,is_mobile=True)
    pg=ctx.new_page();errs=[]
    pg.on('console',lambda m: errs.append((m.type,m.text)) if m.type in('error','warning') else None)
    pg.on('pageerror',lambda e: errs.append(('pageerror',str(e))))
    pg.goto(base);pg.wait_for_timeout(1200)
    ovf="""()=>{const W=innerWidth,bad=[];document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.right>W+0.5||r.left<-0.5)&&getComputedStyle(e).position!=='fixed'&&!e.closest('#dkw')&&!e.closest('.dstrip'))bad.push(e.tagName+'.'+e.className+' '+Math.round(r.left)+'-'+Math.round(r.right))});return {sw:document.documentElement.scrollWidth,bw:document.body.scrollWidth,bad:bad.slice(0,8)}}"""
    print('list view',pg.evaluate(ovf),'cards',pg.locator('.card').count())
    pg.click('#vwc');pg.wait_for_timeout(500)
    print('cal view',pg.evaluate(ovf),'ls',pg.evaluate("localStorage.sdView"))
    print('chips',pg.locator('.kc').count(),'later',pg.locator('.lt').count(),'today',pg.evaluate("document.querySelector('.cd.td')?.dataset.k"),'cells',pg.locator('.cd').count())
    pg.screenshot(path='/workspace/radar-cal-1.png')
    pg.screenshot(path='/workspace/radar-cal-full.png',full_page=True)
    pg.click('.kc[data-cal="cd-tue10-canada"]');pg.wait_for_timeout(500)
    pg.screenshot(path='/workspace/radar-cal-2.png')
    print('sheet',pg.evaluate("document.querySelector('.sh').innerText.slice(0,120)"),pg.evaluate(ovf)['bad'])
    pg.click('[data-sh=go]');pg.wait_for_timeout(1200)
    print('goList',pg.evaluate("(()=>{const c=document.getElementById('ev-cd-tue10-canada');const r=c.getBoundingClientRect();return {open:c.classList.contains('open'),hl:c.classList.contains('hl'),top:Math.round(r.top),calmode:document.body.classList.contains('calmode')}})()"),pg.evaluate("localStorage.sdView"))
    # persistence
    pg.click('#vwc');pg.reload();pg.wait_for_timeout(800);print('persisted cal',pg.evaluate("document.body.classList.contains('calmode')"))
    # later chip
    pg.click('.lt[data-cal=bnd]');pg.wait_for_timeout(400);print('later sheet',pg.evaluate("document.querySelector('.sh .title').innerText"));pg.screenshot(path='/workspace/radar-cal-3.png')
    pg.click('[data-sh=x]')
    # star in sheet
    pg.click('.kc[data-cal=aitink]');pg.click('.sh [data-star]');print('fav',pg.evaluate("[...favs]"),pg.evaluate("document.querySelector('.sh .star').classList.contains('on')"));pg.click('.sh [data-star]');pg.click('[data-sh=x]')
    # filter applies
    pg.click('[data-cat=" AI event"]');print('AI chips',pg.locator('.kc').count());pg.click('#rs');print('reset chips',pg.locator('.kc').count())
    # deep link w/ saved cal view
    pg2=ctx.new_page();pg2.on('pageerror',lambda e: errs.append(('pageerror2',str(e))))
    pg2.goto(base+'#ev-cd-tue10-canada');pg2.wait_for_timeout(3000)
    print('deeplink',pg2.evaluate("(()=>{const c=document.getElementById('ev-cd-tue10-canada');const r=c.getBoundingClientRect();return {hl:c.classList.contains('hl'),top:Math.round(r.top),bot:Math.round(r.bottom),calmode:document.body.classList.contains('calmode'),ls:localStorage.sdView}})()"))
    # hashchange while in cal view
    pg2.evaluate("document.getElementById('vwc').click()");pg2.wait_for_timeout(200)
    pg2.evaluate("location.hash='#ev-aitink'");pg2.wait_for_timeout(1500)
    print('hashchange',pg2.evaluate("(()=>{const c=document.getElementById('ev-aitink');const r=c.getBoundingClientRect();return {hl:c.classList.contains('hl'),top:Math.round(r.top),calmode:document.body.classList.contains('calmode')}})()"))
    print('hooks',pg.evaluate("['rs','sk','cnt','pushbar'].map(i=>!!document.getElementById(i))"))
    print('ERRORS',errs)
    # 360 and desktop
    for w in (360,430,800):
        pg3=b.new_context(viewport={'width':w,'height':800}).new_page();pg3.goto(base);pg3.evaluate("localStorage.sdView='cal'");pg3.reload();pg3.wait_for_timeout(600)
        print(w,pg3.evaluate(ovf));pg3.screenshot(path=f'/tmp/cal-{w}.png',full_page=(w==800))
    b.close()
