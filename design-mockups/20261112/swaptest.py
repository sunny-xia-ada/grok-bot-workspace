import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for k in ["opt4","opt5"]:
            pg=await b.new_page(viewport={"width":390,"height":844});errs=[]
            pg.on("pageerror",lambda e:errs.append(str(e)))
            await pg.goto(f"http://127.0.0.1:8765/{k}/index.html",wait_until="domcontentloaded");await pg.wait_for_timeout(800)
            sel=".dial" if k=="opt5" else ".sw"
            for _ in range(2): await pg.click(sel); await pg.wait_for_timeout(700)
            print(k,"vi after 3 swaps:",await pg.evaluate("vi"),"errors:",errs)
        await b.close()
asyncio.run(main())
