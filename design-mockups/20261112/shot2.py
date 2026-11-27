import sys,asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for k in sys.argv[1:]:
            pg=await b.new_page(viewport={"width":390,"height":844},device_scale_factor=3)
            msgs=[];pg.on("pageerror",lambda e:msgs.append(str(e)));pg.on("console",lambda m:msgs.append(m.text) if m.type=="error" else None)
            await pg.goto(f"http://127.0.0.1:8765/{k}/index.html",wait_until="networkidle");await pg.wait_for_timeout(2500)
            await pg.screenshot(path=f"{k}/{k}.png")
            bad=await pg.evaluate("[...document.images].filter(i=>i.naturalWidth===0).length")
            sw=await pg.evaluate("[document.documentElement.scrollWidth,document.documentElement.scrollHeight]")
            print(k,"errors",msgs,"broken",bad,"size",sw)
            await pg.close()
        await b.close()
asyncio.run(main())
