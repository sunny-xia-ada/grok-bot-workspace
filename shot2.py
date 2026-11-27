from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',headless=True,args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':430,'height':900},device_scale_factor=2,timezone_id='America/Los_Angeles')
    errs=[]
    pg.on('console',lambda m: errs.append((m.type,m.text)) if m.type in('error','warning') else None)
    pg.on('pageerror',lambda e: errs.append(('pageerror',str(e))))
    pg.goto('file:///workspace/seattle-events/index.html'); pg.wait_for_timeout(800)
    print('default:',pg.inner_text('#cnt'))
    pg.screenshot(path='/workspace/radar-preview2.png',full_page=True)
    print('chips:',pg.evaluate("[...document.querySelectorAll('#days .chip')].map(c=>c.textContent)"))
    pg.evaluate("document.getElementById('sk').click()"); pg.wait_for_timeout(200)
    print('with skip cards:',pg.locator('.card').count(),'DATA',pg.evaluate('DATA.length'))
    print('cats',pg.evaluate("JSON.stringify(DATA.reduce((a,d)=>(a[d.cat]=(a[d.cat]||0)+1,a),{}))"))
    print('verdicts',pg.evaluate("JSON.stringify(DATA.reduce((a,d)=>(a[d.verdict]=(a[d.verdict]||0)+1,a),{}))"))
    print('booked',pg.evaluate("DATA.filter(d=>d.booked).map(d=>d.id)"),'clash',pg.evaluate("DATA.filter(d=>d.clash).map(d=>d.id)"))
    pg.evaluate("document.getElementById('sk').click()")
    for i in range(9):
        pg.evaluate(f"document.querySelector('[data-day=\"{i}\"]').click()")
        print('day',i,pg.evaluate("document.querySelector('#days .chip.on').textContent"),pg.evaluate("document.getElementById('cnt').textContent"),
              '| first when:',pg.evaluate("document.querySelector('.card .when')?.innerText.replace(/\\n/g,' ')"))
    pg.evaluate("document.querySelector('[data-day=\"\"]').click()")
    pg.evaluate("document.querySelectorAll('.card').forEach(c=>c.click())")
    pg.screenshot(path='/workspace/radar-preview2-expanded.png',full_page=True)
    print('errors:',errs)
    b.close()
