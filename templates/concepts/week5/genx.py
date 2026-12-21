# Christmas 2026: real fleet photos decorated (AI edit via Canva) + logo plate covers + typography
src=open('gen6.py').read()
exec(src[:src.index('# ---------- s1')])   # HEAD, DOM, page()
COMMON='''
.bg{left:0;top:0;right:0;bottom:0;background-size:cover;background-position:center}
.ey{font-family:Plex;font-weight:600;letter-spacing:9px;color:#E7C56B}
.hl{font-family:Playfair;font-weight:900;color:#fff;letter-spacing:-1px;text-shadow:0 4px 30px rgba(0,0,0,.45)}
.hl i{font-weight:700;color:#E7C56B}
.sig{display:flex;align-items:center;justify-content:center;gap:26px}
.sig img{display:block}
.sig u{display:block;width:2px;height:54px;background:rgba(231,197,107,.7);text-decoration:none}
.sig .dom{color:#fff}
'''
# ---------- x1 post: Cullinan + bow
page('x1','en',COMMON+'''
.bg{background-image:url(x_cullinan.jpg)}
.g1{left:0;right:0;top:0;height:560px;background:linear-gradient(180deg,rgba(4,9,26,.82) 0%,rgba(4,9,26,.55) 55%,rgba(4,9,26,0) 100%)}
.g2{left:0;right:0;bottom:0;height:300px;background:linear-gradient(0deg,rgba(3,5,12,.86) 0%,rgba(3,5,12,.5) 50%,rgba(3,5,12,0) 100%)}
.ey{left:74px;top:86px;font-size:25px}
.hl{left:70px;top:134px;font-size:96px;line-height:1.03}
.sig{left:0;right:0;top:1226px}
.sig .dom{font-size:46px}
''','''
<div class="abs bg"></div><div class="abs g1"></div><div class="abs g2"></div>
<div class="abs ey">MERRY CHRISTMAS</div>
<div class="abs hl">Some gifts<br>don’t fit under<br><i>the tree.</i></div>
<div class="abs sig"><img src="logo.png" width="150"><u></u>{DOM}</div>
''',1350)

# ---------- x2 post: Range Rover as Rudolph
page('x2','en',COMMON+'''
.bg{background-image:url(x_rr.jpg)}
.g1{left:0;right:0;top:0;height:520px;background:linear-gradient(180deg,rgba(4,9,26,.8) 0%,rgba(4,9,26,.5) 55%,rgba(4,9,26,0) 100%)}
.g2{left:0;right:0;bottom:0;height:300px;background:linear-gradient(0deg,rgba(3,5,12,.86) 0%,rgba(3,5,12,.5) 50%,rgba(3,5,12,0) 100%)}
.ey{top:78px;font-size:24px}
.hl{top:122px;font-size:86px;line-height:1.05}
.sb{top:316px;font-family:Playfair;font-style:italic;font-weight:700;font-size:46px;color:#E7C56B;text-shadow:0 3px 20px rgba(0,0,0,.5)}
.sig{left:0;right:0;top:1226px}
.sig .dom{font-size:46px}
''','''
<div class="abs bg"></div><div class="abs g1"></div><div class="abs g2"></div>
<div class="abs c ey">CHRISTMAS EVE · DUBAI</div>
<div class="abs c hl">Rudolph has<br>the night off.</div>
<div class="abs c sb">We’ll take it from here.</div>
<div class="abs sig"><img src="logo.png" width="150"><u></u>{DOM}</div>
''',1350)

# ---------- x3 story: Bentley as Santa's sleigh
page('x3','en',COMMON+'''
.bg{background-image:url(x_bentley.jpg)}
.g1{left:0;right:0;top:0;height:900px;background:linear-gradient(180deg,rgba(4,9,26,.8) 0%,rgba(4,9,26,.5) 55%,rgba(4,9,26,0) 100%)}
.g2{left:0;right:0;bottom:0;height:520px;background:linear-gradient(0deg,rgba(3,5,12,.88) 0%,rgba(3,5,12,.55) 50%,rgba(3,5,12,0) 100%)}
.ey{top:268px;font-size:26px}
.hl{top:322px;font-size:128px;line-height:1.02}
.sb{top:604px;font-family:Playfair;font-style:italic;font-weight:400;font-size:46px;line-height:1.25;color:#fff;text-shadow:0 3px 20px rgba(0,0,0,.5)}
.sig{left:0;right:0;top:1590px}
.sig .dom{font-size:52px}
''','''
<div class="abs bg"></div><div class="abs g1"></div><div class="abs g2"></div>
<div class="abs c ey">MERRY CHRISTMAS</div>
<div class="abs c hl">Santa’s<br><i>new sleigh.</i></div>
<div class="abs c sb">From all of us at Fast Fleet.</div>
<div class="abs sig"><img src="logo.png" width="170"><u></u>{DOM}</div>
''')
