import asyncio
from playwright.async_api import async_playwright
B="/workspace/design-mockups/20261112/personal/"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
    for k in ["polaroid","closet","chat"]:
      ctx=await b.new_context(viewport={"width":390,"height":844},device_scale_factor=2,is_mobile=True,has_touch=True)
      pg=await ctx.new_page();errs=[];pg.on("pageerror",lambda e:errs.append(str(e)));pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
      await pg.goto("file://"+B+k+"/index.html",wait_until="networkidle");await pg.wait_for_timeout(1800)
      await pg.screenshot(path=B+k+"/"+k+".png")
      bad=await pg.evaluate("[...document.images].filter(i=>i.naturalWidth===0).length")
      sz=await pg.evaluate("[document.documentElement.scrollWidth,document.documentElement.scrollHeight]")
      await pg.click("#swap");await pg.wait_for_timeout(1200);await pg.screenshot(path=B+k+"/"+k+"_swap.png")
      await pg.click("#ok");await pg.wait_for_timeout(800);await pg.click("#cam");await pg.wait_for_timeout(600)
      print(k,"errs",errs,"broken",bad,"size",sz);await ctx.close()
    await b.close()
asyncio.run(main())
