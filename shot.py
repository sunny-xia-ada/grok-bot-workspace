from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',headless=True,args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':430,'height':900},device_scale_factor=2,timezone_id='America/Los_Angeles')
    errs=[]
    pg.on('console',lambda m: errs.append((m.type,m.text)) if m.type in('error','warning') else None)
    pg.on('pageerror',lambda e: errs.append(('pageerror',str(e))))
    pg.goto('file:///workspace/seattle-events/index.html'); pg.wait_for_timeout(800)
    print('cards default:',pg.locator('.card').count(), pg.inner_text('#cnt'))
    pg.screenshot(path='/workspace/radar-preview.png',full_page=True)
    # all entries incl. skip, all expanded
    pg.evaluate("document.getElementById('sk').click()"); pg.wait_for_timeout(300)
    print('cards with skip:',pg.locator('.card').count(), pg.evaluate('DATA.length'))
    from collections import Counter
    print(pg.evaluate("Object.entries(DATA.reduce((a,d)=>(a[d.cat]=(a[d.cat]||0)+1,a),{}))"))
    print(pg.evaluate("Object.entries(DATA.reduce((a,d)=>(a[d.verdict]=(a[d.verdict]||0)+1,a),{}))"))
    print('clash',pg.evaluate("DATA.filter(d=>d.clash).length"),'verify',pg.evaluate("DATA.filter(d=>d.verify).length"),'dateText-only',pg.evaluate("DATA.filter(d=>!d.days.length).length"))
    # expand all to catch render errors in details
    pg.evaluate("document.querySelectorAll('.card').forEach(c=>c.click())"); pg.wait_for_timeout(300)
    pg.screenshot(path='/workspace/radar-preview-expanded.png',full_page=True)
    # day chip clicks
    for i in range(7):
        pg.evaluate(f"document.querySelector('[data-day=\"{i}\"]').click()"); 
        print('day',i,pg.evaluate("document.getElementById('cnt').textContent"))
    print('errors:',errs)
    b.close()
