import sys, asyncio, json
from playwright.async_api import async_playwright
URL=sys.argv[1] if len(sys.argv)>1 else "http://localhost:8765/wardrobe/preview/"
OUT="/workspace/design-mockups/20261112/preview/"
SHOTS="noshots" not in sys.argv
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
    ctx=await b.new_context(viewport={"width":390,"height":844},device_scale_factor=2,is_mobile=True,has_touch=True,
        user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1")
    reqs=[]
    async def fb(route):
      r=route.request; reqs.append({"url":r.url,"method":r.method,"headers":dict(r.headers),"body":r.post_data})
      await route.fulfill(status=200,content_type="application/json",body='{"ok":true}')
    await ctx.route("**/yidan-outfit-feedback.vercel.app/**",fb)   # mocked: nothing reaches the real API
    await ctx.add_init_script("try{localStorage.setItem('yidanOutfitKey_v1','TEST-KEY-NOT-REAL')}catch(e){}")
    pg=await ctx.new_page()
    msgs=[];errs=[]
    pg.on("console",lambda m:(msgs.append(m.type+": "+m.text)))
    pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.goto(URL,wait_until="networkidle"); await pg.wait_for_timeout(2500)
    res={}
    res["title_issue"]=await pg.inner_text(".zissue")
    res["event"]=await pg.inner_text(".zhead h2")
    res["strip"]=await pg.eval_on_selector_all(".zch:not(.flt)","els=>els.map(e=>e.innerText.replace(/\\n/g,' '))")
    res["robots"]=await pg.get_attribute('meta[name=robots]','content')
    res["count_text"]=await pg.inner_text(".zcnt")
    if SHOTS: await pg.screenshot(path=OUT+"preview1.png")
    # scroll whole page to trigger lazy images, then check broken
    h=await pg.evaluate("document.body.scrollHeight")
    for y in range(0,h,600): await pg.evaluate(f"scrollTo(0,{y})"); await pg.wait_for_timeout(120)
    await pg.wait_for_timeout(1500)
    res["broken_imgs"]=await pg.evaluate("[...document.images].filter(i=>i.complete&&i.naturalWidth===0).map(i=>i.src.slice(0,90))")
    res["n_imgs"]=await pg.evaluate("document.images.length")
    res["scrollWidth"]=await pg.evaluate("document.documentElement.scrollWidth")
    # screenshot 2: scrapbook / folder
    await pg.evaluate("scrollTo(0,document.getElementById('zbook').getBoundingClientRect().top+scrollY)"); await pg.wait_for_timeout(1300)
    if SHOTS: await pg.screenshot(path=OUT+"preview2.png")
    # Try another look cycle
    seq=[];recs=[]
    async def cur(): return await pg.inner_text(".zissue")
    seq.append(await cur())
    for i in range(4):
      await pg.click(".zstamp"); await pg.wait_for_timeout(700); seq.append(await cur())
    res["swap_seq"]=seq
    res["dots_after"]=await pg.eval_on_selector_all(".zdt","els=>els.map(e=>e.getAttribute('aria-label'))")
    await pg.wait_for_timeout(500)
    if SHOTS:
      await pg.evaluate("scrollTo(0,0)"); await pg.wait_for_timeout(1500); await pg.screenshot(path=OUT+"preview3.png")
      await pg.evaluate("scrollTo(0,document.getElementById('zbook').getBoundingClientRect().top+scrollY)"); await pg.wait_for_timeout(1300); await pg.screenshot(path=OUT+"preview3b.png")
    # dots switch
    await pg.click('.zdt[data-i="1"]'); await pg.wait_for_timeout(700); d1=await cur()
    await pg.click('.zdt[data-i="0"]'); await pg.wait_for_timeout(700); d0=await cur()
    res["dots"]=[d1,d0]
    # adopt
    await pg.click(".zadopt"); await pg.wait_for_timeout(1500)
    res["adopt_btn"]=await pg.inner_text(".zadopt")
    await pg.wait_for_timeout(1500)
    res["fb_requests"]=[json.loads(r["body"]) for r in reqs if r["body"]]
    res["fb_req_headers"]=[{k:v for k,v in r["headers"].items() if k in("x-key","content-type")} for r in reqs][:1]
    res["fb_urls"]=sorted({r["url"] for r in reqs})
    # sticker drag vs scroll (CDP touch)
    cdp=await ctx.new_cdp_session(pg)
    await pg.evaluate("scrollTo(0,document.querySelector('.zboard').getBoundingClientRect().top+scrollY-200)"); await pg.wait_for_timeout(900)
    async def stinfo(): return await pg.evaluate("(()=>{const s=document.querySelector('.zst');const r=s.getBoundingClientRect();return {x:r.left,y:r.top,w:r.width,h:r.height,sy:scrollY,left:s.style.left,top:s.style.top}})()")
    async def touch(t,x,y): await cdp.send("Input.dispatchTouchEvent",{"type":t,"touchPoints":([] if t=="touchEnd" else [{"x":x,"y":y}])})
    s0=await stinfo(); cx=s0["x"]+s0["w"]/2; cy=s0["y"]+40
    # (a) quick swipe up starting on a sticker -> page scrolls, sticker not moved
    await touch("touchStart",cx,cy)
    for k in range(1,13): await touch("touchMove",cx,cy-k*20); await pg.wait_for_timeout(16)
    await touch("touchEnd",0,0); await pg.wait_for_timeout(1800)
    s1=await stinfo()
    res["swipe_on_sticker"]={"scroll_before":s0["sy"],"scroll_after":s1["sy"],"sticker_style_before":[s0["left"],s0["top"]],"after":[s1["left"],s1["top"]]}
    # (b) long-press 450ms then drag -> sticker moves, page does not scroll
    await pg.evaluate("scrollTo(0,document.querySelector('.zboard').getBoundingClientRect().top+scrollY-200)"); await pg.wait_for_timeout(1500)
    s1=await stinfo(); cx=s1["x"]+s1["w"]/2; cy=s1["y"]+40
    await touch("touchStart",cx,cy); await pg.wait_for_timeout(450)
    for k in range(1,11): await touch("touchMove",cx+k*6,cy+k*9); await pg.wait_for_timeout(16)
    await touch("touchEnd",0,0); await pg.wait_for_timeout(400)
    s2=await stinfo()
    res["longpress_drag"]={"scroll_before":s1["sy"],"scroll_after":s2["sy"],"moved_px":[round(s2["x"]-s1["x"]),round(s2["y"]-s1["y"])]}
    # (c) grip drag (instant)
    g=await pg.evaluate("(()=>{const r=document.querySelectorAll('.zst .zgrip')[1].getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2,scrollY]})()")
    st_b=await pg.evaluate("(()=>{const r=document.querySelectorAll('.zst')[1].getBoundingClientRect();return [r.left,r.top]})()")
    await touch("touchStart",g[0],g[1])
    for k in range(1,9): await touch("touchMove",g[0]-k*5,g[1]+k*8); await pg.wait_for_timeout(16)
    await touch("touchEnd",0,0); await pg.wait_for_timeout(400)
    st_a=await pg.evaluate("(()=>{const r=document.querySelectorAll('.zst')[1].getBoundingClientRect();return [r.left,r.top,scrollY]})()")
    res["grip_drag"]={"moved_px":[round(st_a[0]-st_b[0]),round(st_a[1]-st_b[1])],"scroll_before":g[2],"scroll_after":st_a[2]}
    # cover horizontal swipe -> next event
    await pg.evaluate("scrollTo(0,0)"); await pg.wait_for_timeout(500)
    e0=await pg.inner_text(".zhead h2")
    r=await pg.evaluate("(()=>{const r=document.querySelector('.zph').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
    await touch("touchStart",r[0]+80,r[1])
    for k in range(1,11): await touch("touchMove",r[0]+80-k*18,r[1]+k); await pg.wait_for_timeout(16)
    await touch("touchEnd",0,0); await pg.wait_for_timeout(900)
    e1=await pg.inner_text(".zhead h2")
    res["cover_swipe"]=[e0,e1]
    # event strip tap + scene filter + liked
    await pg.click(".zch.flt"); await pg.wait_for_timeout(300)
    await pg.click(".zscn .pill:has-text(' concert')"); await pg.wait_for_timeout(600)
    res["filter_concert"]=await pg.eval_on_selector_all(".zch:not(.flt)","els=>els.map(e=>e.innerText.replace(/\\n/g,' '))")
    await pg.click(".zch:not(.flt) >> nth=1"); await pg.wait_for_timeout(700)
    res["strip_tap"]=await pg.inner_text(".zhead h2")
    await pg.click(".zlike"); await pg.wait_for_timeout(200)
    await pg.click(".zch.flt"); await pg.wait_for_timeout(300); await pg.click(".zscn .pill:has-text(' Like')"); await pg.wait_for_timeout(500)
    res["liked_view"]=await pg.eval_on_selector_all(".zch:not(.flt)","els=>els.map(e=>e.innerText.replace(/\\n/g,' '))")
    await pg.click(".zch.flt"); await pg.wait_for_timeout(300); await pg.click(".zscn .pill >> nth=0"); await pg.wait_for_timeout(500)
    # camera sheet
    await pg.click(".zcam"); await pg.wait_for_timeout(500)
    res["camera_sheet"]=await pg.evaluate("!!document.querySelector('.pov') && document.querySelector('.pov').innerText.slice(0,40)")
    await pg.click(".pcl"); await pg.wait_for_timeout(300)
    res["camera_closed"]=await pg.evaluate("!document.querySelector('.pov')")
    res["pfab"]=await pg.evaluate("!!document.querySelector('.pfab')")
    # wardrobe tab
    await pg.click("#tabs button >> nth=1"); await pg.wait_for_timeout(600)
    res["wardrobe"]=await pg.inner_text("#shown")
    await pg.fill("#q","black"); await pg.wait_for_timeout(300); res["wardrobe_search"]=await pg.inner_text("#shown")
    if SHOTS: await pg.screenshot(path=OUT+"preview_wardrobe.png")
    await pg.click("#tabs button >> nth=0"); await pg.wait_for_timeout(300)
    # auto-update: version check hits preview/version.json only
    res["console"]=[m for m in msgs if m.startswith("error") or m.startswith("warning")]
    res["pageerrors"]=errs
    print(json.dumps(res,ensure_ascii=False,indent=1))
    await b.close()
asyncio.run(main())
