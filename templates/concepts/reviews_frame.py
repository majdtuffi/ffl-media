import os
from playwright.sync_api import sync_playwright
from PIL import Image
T='''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>
html,body{margin:0}
.sl{position:relative;width:1080px;height:1920px;background:radial-gradient(1200px 900px at 50% 30%,#1b1a17,#0C0C0E 70%);overflow:hidden;font-family:"Noto Kufi Arabic","Inter",sans-serif;color:#F5F5F7}
.k{position:absolute;left:0;right:0;top:318px;text-align:center;font-size:34px;font-weight:700;letter-spacing:1px;color:#DDB967;line-height:1.6}
.t{position:absolute;left:0;right:0;top:255px;text-align:center;font-size:56px;font-weight:800;line-height:1.5;white-space:nowrap}
.wrap{position:absolute;left:80px;right:80px;top:420px;height:1180px;display:flex;align-items:center;justify-content:center}
.wrap img{border-radius:36px;box-shadow:0 30px 80px rgba(0,0,0,.6);border:3px solid rgba(221,185,103,.55)}
.f{position:absolute;left:0;right:0;top:1630px;text-align:center;direction:ltr}
.f img{height:74px;vertical-align:middle;margin-right:26px}
.f span{font-family:Inter;font-weight:800;font-size:60px;vertical-align:middle;color:#F5F5F7}
.f small{font-size:.36em;font-weight:500;letter-spacing:1px;margin-right:6px;color:#DDB967}
</style></head><body><div class="sl">
<div class="t">ثقة عملائنا هي أفضل تعريف بنا</div>
<div class="wrap"><img src="cN.png"></div>
<div class="f"><img src="logo_t.png"><span><small>www.</small>ffl.ae</span></div>
</div></body></html>'''
with sync_playwright() as p:
    b=p.chromium.launch()
    for i in range(1,11):
        w,h=Image.open(f'c{i}.png').size; k=min(920/w,1180/h); open('f.html','w').write(T.replace('<img src="cN.png">',f'<img src="c{i}.png" style="width:{int(w*k)}px;height:{int(h*k)}px">'))
        pg=b.new_page(viewport={'width':1080,'height':1920}); pg.goto(f'file://{os.getcwd()}/f.html'); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(700)
        pg.screenshot(path=f's{i}.png'); pg.close()
        Image.open(f's{i}.png').convert('RGB').save(f'review_story_{i:02d}.jpg',quality=93)
    b.close()
sh=Image.new('RGB',(5*324,2*576),'#333')
for k in range(10):
    sh.paste(Image.open(f's{k+1}.png').convert('RGB').resize((324,576)),((k%5)*324,(k//5)*576))
sh.save('reviews_overview.jpg',quality=90)
