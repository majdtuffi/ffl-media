import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':3104,'height':1350})
        await pg.goto('file:///home/claude/work/w6/f/xrow.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(1200)
        await pg.screenshot(path='out/xrow_full.png')
        for i,n in enumerate(['L','C','R']):
            await pg.screenshot(path=f'out/xrow_{n}.png', clip={'x':i*1012,'y':0,'width':1080,'height':1350})
        await b.close()
asyncio.run(main())
