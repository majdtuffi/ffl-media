src=open('gen6.py').read()
exec(src[:src.index('# ---------- s1')])
import math, random
random.seed(7)
# zigzag switchback road forming a tree: rows from top (narrow) to bottom (wide)
top=330; rows=7; h=105
pts=[]
for i in range(rows+1):
    y=top+i*h
    w=40+i*58
    x=540-w if i%2==0 else 540+w
    pts.append((x,y))
d='M540 300 L'+' L'.join(f'{x} {y}' for x,y in pts)
# rounded path via stroke-linejoin round
lights=''
cols=['#FFD23F','#FF5C5C','#7FE3FF','#FFFFFF']
for i in range(len(pts)-1):
    (x1,y1),(x2,y2)=pts[i],pts[i+1]
    n=4+i
    for k in range(1,n):
        t=k/n
        x=x1+(x2-x1)*t; y=y1+(y2-y1)*t
        lights+=f'<circle cx="{x:.0f}" cy="{y-26:.0f}" r="9" fill="{cols[(i+k)%4]}"/><circle cx="{x:.0f}" cy="{y-26:.0f}" r="20" fill="{cols[(i+k)%4]}" opacity=".18"/>'
last=pts[-1]
page('q3','en','''
.sl{background:#0D3B2E;background-image:radial-gradient(circle at 50% 35%,#16573f 0,#0D3B2E 55%,#082619 100%);color:#fff}
svg.t{position:absolute;left:0;top:0}
.k{top:60px;font-family:Plex;font-weight:600;font-size:26px;letter-spacing:8px;color:#d9b45a}
.h{top:104px;font-family:Playfair;font-weight:900;font-size:110px;line-height:1;letter-spacing:-1px}
.h i{font-weight:700;color:#d9b45a}
.cp{top:1185px;font-family:Playfair;font-style:italic;font-size:46px;line-height:1.25;color:#e9dfc4}
.ft{left:70px;right:70px;top:1270px;display:flex;justify-content:space-between;align-items:center}
.ft .lb{font-family:Plex;font-size:24px;letter-spacing:4px;color:#d9b45a}
.ft .dom{font-size:52px;color:#fff}
''','''
<svg class="t" width="1080" height="1350" viewBox="0 0 1080 1350">
<path d="'''+d+'''" fill="none" stroke="#1d1d1f" stroke-width="58" stroke-linejoin="round" stroke-linecap="round"/>
<path d="'''+d+'''" fill="none" stroke="#3a3a3e" stroke-width="46" stroke-linejoin="round" stroke-linecap="round"/>
<path d="'''+d+'''" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="18 16" stroke-linejoin="round" opacity=".85"/>
'''+lights+f'''
<rect x="500" y="1036" width="80" height="78" rx="8" fill="#6b4226"/>
<g transform="translate(540 292)"><path d="M0 -46 L13 -14 L47 -14 L20 6 L30 40 L0 20 L-30 40 L-20 6 L-47 -14 L-13 -14 Z" fill="#FFD23F"/></g>
<g transform="translate({pts[1][0]-4} {pts[1][1]-34})"><rect x="-34" y="-8" width="68" height="26" rx="10" fill="#d9b45a"/><rect x="-22" y="-24" width="40" height="20" rx="7" fill="#d9b45a"/><circle cx="-18" cy="20" r="8" fill="#111"/><circle cx="18" cy="20" r="8" fill="#111"/></g>
</svg>
<div class="abs c k">SEASON'S GREETINGS FROM DUBAI</div>
<div class="abs c h">Merry <i>Christmas</i></div>
<div class="abs c cp">This year, take the scenic route home.</div>
<div class="abs ft"><span class="lb">FAST FLEET</span>{DOM}</div>
''',1350)
