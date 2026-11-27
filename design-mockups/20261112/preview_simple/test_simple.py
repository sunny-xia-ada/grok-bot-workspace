import sys, asyncio, json
from playwright.async_api import async_playwright
URL=sys.argv[1] if len(sys.argv)>1 else "http://localhost:8777/wardrobe/preview/"
OUT="/workspace/design-mockups/20261112/preview_simple/"
SHOTS="noshots" not in sys.argv
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
    ctx=await b.new_context(viewport={"width":390,"height":844},device_scale_factor=2,is_mobile=True,has_touch=True,
        user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1")
    reqs=[]
    async def fb(route):
      r=route.request; reqs.append({"url":r.url,"body":r.post_data})
      await route.fulfill(status=200,content_type="application/json",body='{"ok":true}')
    await ctx.route("**/yidan-outfit-feedback.vercel.app/**",fb)
    await ctx.add_init_script("try{localStorage.setItem('yidanOutfitKey_v1','TEST-KEY-NOT-REAL')}catch(e){}")
    pg=await ctx.new_page(); errs=[]
    pg.on("console",lambda m:errs.append("console."+m.type+": "+m.text) if m.type in("error","warning") else None)
    pg.on("pageerror",lambda e:errs.append("pageerror: "+str(e)))
    await pg.goto(URL,wait_until="networkidle"); await pg.wait_for_timeout(2000)
    R={}
    R["robots"]=await pg.get_attribute('meta[name=robots]','content')
    R["cnt_line"]=await pg.inner_text(".sline span")
    R["has_old"]=await pg.evaluate("['.zboard','.zst','.zstage','.zdt','.zstamp','.zmast'].filter(s=>document.querySelector(s))")
    fit="""(()=>{const b=document.querySelector('.sbtns').getBoundingClientRect();const t=document.querySelector('.sph').getBoundingClientRect();return {btnBottom:Math.round(b.bottom),photoTop:Math.round(t.top),vh:innerHeight,sw:document.documentElement.scrollWidth}})()"""
    if SHOTS: await pg.screenshot(path=OUT+"s1.png")
    chips=await pg.eval_on_selector_all(".sch","els=>els.map(e=>e.getAttribute('data-ev'))")
    R["n_events"]=len(chips); fits=[]
    for ev in chips:
      await pg.evaluate("scrollTo(0,0)"); await pg.click(f'.sch[data-ev="{ev}"]'); await pg.wait_for_timeout(600)
      f=await pg.evaluate(fit); f["ev"]=ev; f["h2"]=await pg.inner_text(".sinfo h2"); f["tag"]=await pg.inner_text(".stag")
      f["ok"]=f["btnBottom"]<=f["vh"] and f["sw"]<=390; fits.append(f)
    R["fit_all"]=all(x["ok"] for x in fits); R["fits"]=fits
    await pg.click(f'.sch[data-ev="{chips[0]}"]'); await pg.wait_for_timeout(800)
    seq=[await pg.inner_text(".stag")]
    for i in range(4):
      await pg.click(".sswap"); await pg.wait_for_timeout(1500); seq.append(await pg.inner_text(".stag"))
      if i==0 and SHOTS: await pg.screenshot(path=OUT+"s2.png")
    R["swap_seq"]=seq
    await pg.click(".sback0"); await pg.wait_for_timeout(700); R["after_back"]=await pg.inner_text(".stag")
    await pg.click(".sadopt"); await pg.wait_for_timeout(400); R["adopt_btn"]=await pg.inner_text(".sadopt")
    await pg.click(".slike"); await pg.wait_for_timeout(200); R["liked"]=await pg.get_attribute(".slike","aria-pressed")
    await pg.click(".sth >> nth=1"); await pg.wait_for_timeout(700)
    R["sheet"]=await pg.inner_text(".ssheet .sst b")
    if SHOTS: await pg.screenshot(path=OUT+"s3.png")
    await pg.mouse.click(195,100); await pg.wait_for_timeout(300); R["sheet_closed"]=await pg.evaluate("!document.getElementById('ssheet')")
    await pg.click(".smore"); await pg.wait_for_timeout(300); R["more_open"]=await pg.evaluate("document.querySelector('.smorebox').classList.contains('show')")
    R["more_text"]=(await pg.inner_text(".smorebox"))[:80]
    await pg.evaluate("scrollTo(0,0)"); await pg.click(".scam"); await pg.wait_for_timeout(500)
    R["cam_open"]=await pg.evaluate("!!document.querySelector('.pov')&&getComputedStyle(document.querySelector('.pov')).display!=='none'")
    await pg.keyboard.press("Escape"); await pg.wait_for_timeout(200)
    await pg.wait_for_timeout(2500)
    R["fb_posts"]=[ (lambda d:(d.get("action"),d.get("rec_id"),d.get("replaced_by_rec_id"),d.get("page_version")))(json.loads(x["body"])) if x["body"] and x["body"].startswith("{") else x["url"][-60:] for x in reqs]
    R["version_json"]=await pg.evaluate("fetch('version.json',{cache:'no-store'}).then(r=>r.text())")
    R["errors"]=errs
    print(json.dumps(R,ensure_ascii=False,indent=1))
    await b.close()
asyncio.run(main())
