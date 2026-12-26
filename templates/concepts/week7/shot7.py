import sys,asyncio
from playwright.async_api import async_playwright
from PIL import Image
names=sys.argv[1:]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for n in names:
            H=1350 if n[0]=='p' else 1920
            pg=await b.new_page(viewport={'width':1080,'height':H})
            await pg.goto(f'file:///home/claude/work/w7/f/{n}.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(450)
            await pg.screenshot(path=f'out/{n}.png'); await pg.close()
            Image.open(f'out/{n}.png').convert('RGB').save(f'out/{n}_v.jpg',quality=86)
        await b.close()
asyncio.run(main())
