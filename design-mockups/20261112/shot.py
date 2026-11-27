import sys, asyncio
from playwright.async_api import async_playwright
async def main(url,out,full=False,scroll=0,click=None,h=844):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg=await b.new_page(viewport={"width":390,"height":h},device_scale_factor=3)
        msgs=[]
        pg.on("console",lambda m:msgs.append(m.text))
        pg.on("pageerror",lambda e:msgs.append("ERR "+str(e)))
        await pg.goto(url,wait_until="networkidle")
        await pg.wait_for_timeout(1500)
        if click:
            for c in click.split(";;"):
                await pg.click(c); await pg.wait_for_timeout(900)
        if scroll: await pg.evaluate(f"window.scrollTo(0,{scroll})"); await pg.wait_for_timeout(600)
        await pg.screenshot(path=out,full_page=full)
        # broken images
        bad=await pg.evaluate("[...document.images].filter(i=>i.complete&&i.naturalWidth===0&&i.offsetParent).map(i=>i.src.slice(0,80))")
        ow=await pg.evaluate("document.documentElement.scrollWidth")
        print("errors:",msgs[:8],"broken:",bad[:5],"scrollWidth:",ow)
        await b.close()
a=sys.argv
asyncio.run(main(a[1],a[2],full=("full" in a[3:]),scroll=int(next((x[2:] for x in a[3:] if x.startswith("s=")),0)),click=next((x[2:] for x in a[3:] if x.startswith("c=")),None)))
