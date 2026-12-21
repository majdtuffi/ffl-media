import sys,asyncio
from playwright.async_api import async_playwright
names=sys.argv[1:] or ['s1','s2','s3','s4','s5','s6','s7','p1','p2','s1e','s2a','s3a','s4e','s5a','s6e','s7e']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for n in names:
            H=1350 if (n[0] in 'pq' or n in ('x1','x2')) else 1920
            pg=await b.new_page(viewport={'width':1080,'height':H})
            await pg.goto(f'file:///home/claude/work/w6/f/{n}.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'out/{n}.png'); await pg.close()
        await b.close()
asyncio.run(main())
