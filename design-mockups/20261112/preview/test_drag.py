import asyncio, json, sys
from playwright.async_api import async_playwright
URL="http://localhost:8765/wardrobe/preview/"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
    ctx=await b.new_context(viewport={"width":390,"height":844},device_scale_factor=2,is_mobile=True,has_touch=True)
    await ctx.route("**/yidan-outfit-feedback.vercel.app/**",lambda r:r.fulfill(status=200,body="{}"))
    pg=await ctx.new_page(); await pg.goto(URL,wait_until="networkidle"); await pg.wait_for_timeout(1500)
    await pg.evaluate("""window._log=[];document.addEventListener('touchmove',e=>_log.push('tm c='+e.cancelable+' dp='+e.defaultPrevented),{capture:false});""")
    cdp=await ctx.new_cdp_session(pg)
    async def touch(t,x,y): await cdp.send("Input.dispatchTouchEvent",{"type":t,"touchPoints":([] if t=="touchEnd" else [{"x":x,"y":y}])})
    await pg.evaluate("scrollTo(0,document.querySelector('.zboard').getBoundingClientRect().top+scrollY-200)"); await pg.wait_for_timeout(1500)
    for mode in ["long","swipe","long"]:
      s1=await pg.evaluate("(()=>{const s=document.querySelector('.zst');const r=s.getBoundingClientRect();return {x:r.left,y:r.top,w:r.width,sy:scrollY}})()")
      cx=s1["x"]+s1["w"]/2; cy=s1["y"]+40
      await touch("touchStart",cx,cy)
      if mode=="long":
        await pg.wait_for_timeout(450); cls=await pg.evaluate("document.querySelector('.zst').className")
        for k in range(1,11): await touch("touchMove",cx+k*6,cy+k*9); await pg.wait_for_timeout(16)
      else:
        cls=""
        for k in range(1,13): await touch("touchMove",cx,cy-k*20); await pg.wait_for_timeout(16)
      await touch("touchEnd",0,0); await pg.wait_for_timeout(1500)
      s2=await pg.evaluate("(()=>{const s=document.querySelector('.zst');const r=s.getBoundingClientRect();return {x:r.left,y:r.top,sy:scrollY}})()")
      print(mode,"cls@hold:",cls,"scroll",s1["sy"],"->",s2["sy"],"moved",round(s2["x"]-s1["x"]),round(s2["y"]-s1["y"]), (await pg.evaluate("_log.splice(0).slice(0,3)")))
    await b.close()
asyncio.run(main())
