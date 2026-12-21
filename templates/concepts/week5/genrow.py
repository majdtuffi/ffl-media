# Christmas 2026 grid row: one panorama (3104x1350) -> 3 connected posts 1080x1350.
# Grid thumbnails are 3:4 (1012 px of each 1080 post), so tiles overlap by 68 px: tile i = x from i*1012.
DOM='<span class="dom"><small>www.</small>ffl.ae</span>'
def blk(i, ey, l1, l2):
    cx=i*1012+540
    return f'''<div class="tb" style="left:{cx-470}px"><div class="ey">{ey}</div><div class="hl">{l1}<br><i>{l2}</i></div></div>
<div class="sig" style="left:{cx-470}px"><img src="logo.png" width="124"><u></u>{DOM}</div>'''
html='''<!doctype html><html lang="en"><head><meta charset="utf-8"><style>
@import url(fonts.css);
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#000}
body{font-family:"Inter",sans-serif;-webkit-font-smoothing:antialiased}
.pn{position:relative;width:3104px;height:1350px;overflow:hidden;background:url(x_pano.jpg) center/3104px 1350px no-repeat}
.g1{position:absolute;left:0;right:0;top:120px;height:430px;background:linear-gradient(180deg,rgba(4,9,26,0) 0%,rgba(4,9,26,.5) 30%,rgba(4,9,26,.5) 65%,rgba(4,9,26,0) 100%)}
.g2{position:absolute;left:0;right:0;bottom:0;height:200px;background:linear-gradient(0deg,rgba(3,5,12,.86) 0%,rgba(3,5,12,.55) 45%,rgba(3,5,12,0) 100%)}
.tb{position:absolute;top:176px;width:940px;text-align:center}
.ey{font-family:Plex;font-weight:600;font-size:24px;letter-spacing:9px;color:#E7C56B;padding-left:9px}
.hl{margin-top:20px;font-family:Playfair;font-weight:900;font-size:90px;line-height:1.05;color:#fff;letter-spacing:-1px;text-shadow:0 4px 30px rgba(0,0,0,.55)}
.hl i{font-weight:700;color:#E7C56B}
.sig{position:absolute;top:1262px;width:940px;display:flex;align-items:center;justify-content:center;gap:22px}
.sig img{display:block}
.sig u{display:block;width:2px;height:46px;background:rgba(231,197,107,.7)}
.dom{font-family:Inter;display:inline-block;white-space:nowrap;font-weight:800;letter-spacing:-.02em;line-height:1;font-size:40px;color:#fff}
.dom small{font-size:.36em;font-weight:600;letter-spacing:0;opacity:.6;margin-right:.12em}
</style></head><body><div class="pn"><div class="g1"></div><div class="g2"></div>
'''+blk(0,'MERRY CHRISTMAS','Santa’s','new sleigh.')+blk(1,'FROM ALL OF US','Rudolph has','the night off.')+blk(2,'AT FAST FLEET','We deliver.','Even the tree.')+'''
</div></body></html>'''
open('f/xrow.html','w').write(html)
