import random
HEAD='''<!doctype html><html lang="{lang}" dir="{dir}"><head><meta charset="utf-8"><style>
@import url(base.css);
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#000}
body{font-family:"Inter","Noto Kufi Arabic",sans-serif;-webkit-font-smoothing:antialiased}
.sl{position:relative;width:1080px;height:{H}px;overflow:hidden}
.abs{position:absolute}
.c{left:0;right:0;text-align:center}
.dom{font-family:Inter;direction:ltr;unicode-bidi:isolate;display:inline-block;white-space:nowrap;font-weight:800;letter-spacing:-.02em;line-height:1}
.dom small{font-size:.36em;font-weight:600;letter-spacing:0;opacity:.6;margin-right:.12em}
.lat{font-family:Inter;direction:ltr;unicode-bidi:isolate;display:inline-block}
{css}
</style></head><body><div class="sl">{body}</div></body></html>'''
DOM='<span class="dom"><small>www.</small>ffl.ae</span>'
def page(n,lang,css,body,H=1920):
    open(n+'.html','w').write(HEAD.replace('{lang}',lang).replace('{dir}','ltr').replace('{H}',str(H)).replace('{css}',css).replace('{body}',body.replace('{DOM}',DOM)))
CAR='<svg viewBox="0 0 150 110" fill="none" stroke="currentColor" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"><path d="M22 62l12-30q4-10 15-10h52q11 0 15 10l12 30"/><rect x="14" y="62" width="122" height="28" rx="10"/><circle cx="40" cy="92" r="11"/><circle cx="110" cy="92" r="11"/></svg>'
CSS='''
.sl{background:#F4F0E6;color:#111}
.h{font-size:88px;font-weight:800;letter-spacing:-2px;line-height:1.08}
.h i{font-style:normal;color:#A67C12}
.ph{background:#fff;border-radius:44px;box-shadow:0 34px 80px rgba(0,0,0,.18);overflow:hidden}
.ph .tb{background:#0C0C0E;color:#fff;padding:34px 44px;display:flex;justify-content:space-between;align-items:center}
.ph .tb b{font-size:40px;font-weight:800}
.ph .tb span{font-size:28px;font-weight:700;color:#E3B63F;letter-spacing:3px}
.eta{padding:40px 44px 10px}
.eta small{display:block;font-size:30px;font-weight:700;color:#857f72;letter-spacing:3px}
.eta b{display:block;font-size:104px;font-weight:900;letter-spacing:-3px;line-height:1.1;margin-top:6px}
.eta b em{font-style:normal;font-size:.5em;letter-spacing:0;font-weight:800}
.tr{margin:26px 44px 0;position:relative;height:120px}
.tr .ln{position:absolute;left:0;right:0;top:58px;height:10px;border-radius:5px;background:#e6e0d2}
.tr .ln i{display:block;width:66%;height:100%;border-radius:5px;background:#C99A20}
.tr .dot{position:absolute;top:44px;width:38px;height:38px;border-radius:50%;background:#C99A20;border:6px solid #fff;box-shadow:0 0 0 3px #C99A20}
.tr .dot.off{background:#fff;box-shadow:0 0 0 3px #cfc8b8}
.tr .car{position:absolute;left:60%;top:-6px;width:110px;height:82px;color:#111;background:#fff;padding:0 6px}
.st{display:flex;justify-content:space-between;margin:0 44px;font-size:28px;font-weight:700;color:#5c574d}
.st b{color:#111}
.od{margin:34px 44px 0;border-top:3px solid #eee8da;padding:30px 0 40px}
.od .r{display:flex;justify-content:space-between;font-size:38px;font-weight:700;line-height:1.3;margin-bottom:22px}
.od .r:last-child{margin-bottom:0}
.od .r span{color:#5c574d;font-weight:600}
.od .r b{font-weight:800}
.od .r b.g{color:#1f8a5b}
.s{font-size:44px;font-weight:700;line-height:1.4}
.s span{display:block;font-size:36px;font-weight:600;color:#5c574d;margin-top:10px}
.d .dom{color:#111}
'''
BODY='''
<div class="abs c h" style="top:{ht}px">Order a car like<br>you order <i>dinner.</i></div>
<div class="abs ph" style="left:90px;right:90px;top:{pt}px;transform:scale({sc});transform-origin:50% 0">
<div class="tb"><b>Your order</b><span>ON THE WAY</span></div>
<div class="eta"><small>AT YOUR HOTEL IN DUBAI FROM</small><b>20 <em>minutes</em></b></div>
<div class="tr"><div class="ln"><i></i></div><div class="dot" style="left:0"></div><div class="dot" style="left:31%"></div><div class="car">'''+CAR+'''</div><div class="dot off" style="right:0"></div></div>
<div class="st"><b>Booked</b><b>Car ready</b><b>On the way</b><span>Delivered</span></div>
<div class="od"><div class="r"><span>1 × Car of your choice</span><b>from AED 399/day</b></div><div class="r"><span>Delivery in Dubai</span><b class="g">Free</b></div><div class="r"><span>Cancellation</span><b class="g">Free</b></div></div></div>
<div class="abs c s" style="top:{st}px">Book online in minutes{extra}</div>
<div class="abs c d" style="top:{dt}px"><span style="font-size:{ds}px">{DOM}</span></div>
'''
def mk(n,H,ht,pt,st,dt,ds,extra,sc=1):
    b=BODY.replace('{sc}',str(sc))
    for k,v in dict(ht=ht,pt=pt,st=st,dt=dt,ds=ds,extra=extra).items(): b=b.replace('{'+k+'}',str(v))
    page(n,'en',CSS,b,H)
mk('feed',1350,70,300,1120,1200,92,'')
mk('story',1920,250,490,-500,1168,80,'',0.79)
