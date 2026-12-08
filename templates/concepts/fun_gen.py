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
    open(n+'.html','w').write(HEAD.replace('{lang}',lang).replace('{dir}','rtl' if lang=='ar' else 'ltr').replace('{H}',str(H)).replace('{css}',css).replace('{body}',body.replace('{DOM}',DOM)))

# p1 WARNING LABEL (EN feed)
page('p1','en','''
.sl{background:#111}
.st{left:70px;top:70px;width:940px;height:1210px;background:#F6C915;color:#111;border-radius:36px;transform:rotate(-1.5deg);overflow:hidden}
.st .hz{height:70px;background:repeating-linear-gradient(-45deg,#111 0 40px,#F6C915 40px 80px)}
.st .w{display:flex;align-items:center;gap:30px;padding:44px 60px 0}
.st .w svg{width:150px;height:135px;flex:none}
.st .w b{font-size:120px;font-weight:900;letter-spacing:-3px;line-height:1}
.st .t{padding:26px 60px 10px;font-size:44px;font-weight:800;line-height:1.25}
.st ul{list-style:none;padding:10px 60px 0}
.st li{font-size:46px;font-weight:700;line-height:1.25;padding:20px 0 20px 64px;border-top:4px solid rgba(0,0,0,.85);position:relative}
.st li:before{content:"";position:absolute;left:6px;top:36px;width:26px;height:26px;background:#111;transform:rotate(45deg)}
.st .f{position:absolute;left:0;right:0;bottom:0;background:#111;color:#F6C915;padding:30px 60px;display:flex;justify-content:space-between;align-items:center}
.st .f span{font-size:36px;font-weight:700;line-height:1.25;color:#fff}
.st .f .dom{font-size:76px;color:#F6C915}.st .f .dom small{color:#fff}
''','''
<div class="abs st"><div class="hz"></div>
<div class="w"><svg viewBox="0 0 150 135"><path d="M75 8 L144 127 L6 127 Z" fill="#111"/><rect x="68" y="48" width="14" height="44" rx="6" fill="#F6C915"/><circle cx="75" cy="108" r="9" fill="#F6C915"/></svg><b>WARNING</b></div>
<div class="t">Side effects of driving this car may include:</div>
<ul><li>Taking the long way home. Every time.</li><li>Volunteering for every single errand.</li><li>Suddenly "needing" milk at 11pm.</li><li>Looking back at it after you park. Twice.</li></ul>
<div class="f"><span>If symptoms persist,<br>extend your booking.</span>{DOM}</div></div>
''',1350)

# p2 PIE CHART (EN feed)
page('p2','en','''
.sl{background:#F4F0E6;color:#111}
.h{top:90px;font-size:84px;font-weight:800;letter-spacing:-2px;line-height:1.05}
.h i{font-style:normal;color:#A67C12}
.pie{left:90px;top:330px;width:560px;height:560px;border-radius:50%;background:conic-gradient(#3aa7d8 0 6%,#e8743b 6% 16%,#111 16% 100%);box-shadow:0 30px 60px rgba(0,0,0,.2)}
.pl{left:230px;top:640px;width:300px;text-align:center;color:#F6C915;font-size:96px;font-weight:900;line-height:1}
.lg{left:700px;top:380px;width:330px}
.lg div{display:flex;gap:20px;align-items:flex-start;margin-bottom:44px;font-size:38px;font-weight:700;line-height:1.2}
.lg i{flex:none;width:40px;height:40px;border-radius:10px;margin-top:4px}
.lg small{display:block;font-size:30px;font-weight:600;color:#6b6457}
.s{top:980px;font-size:44px;font-weight:700;line-height:1.35}
.s span{color:#6b6457;font-weight:600;font-size:38px}
.d{top:1170px}.d .dom{font-size:96px;color:#111}
''','''
<div class="abs c h">My Dubai holiday,<br><i>honestly.</i></div>
<div class="abs pie"></div><div class="abs pl">84%</div>
<div class="abs lg"><div><i style="background:#3aa7d8"></i><span>Beach<small>6%</small></span></div>
<div><i style="background:#e8743b"></i><span>Food<small>10%</small></span></div>
<div><i style="background:#111"></i><span>Finding reasons to drive somewhere<small>84%</small></span></div></div>
<div class="abs c s">Send this to the friend who'd be 100%.<br><span>Cars worth the detour, delivered to your hotel.</span></div>
<div class="abs c d">{DOM}</div>
''',1350)

# p3 MOM CHAT (AR feed)
page('p3','ar','''
.sl{background:#0E1418;color:#fff}
.tp{left:0;right:0;top:0;height:200px;background:#1c262d;display:flex;align-items:center;padding:0 60px;gap:28px;direction:rtl}
.tp .av{width:104px;height:104px;border-radius:50%;background:#C99A20;display:flex;align-items:center;justify-content:center;font-size:52px;font-weight:800;color:#111}
.tp b{font-size:54px;font-weight:800;display:block;line-height:1.5;margin-bottom:16px}
.tp span{display:block;font-size:30px;color:#8fa3ad;line-height:1.5}
.ch{left:60px;right:60px;top:222px;display:flex;flex-direction:column;gap:12px;direction:ltr}
.m{max-width:820px;padding:14px 34px 12px;border-radius:30px;font-size:46px;font-weight:600;line-height:1.6;direction:rtl}
.m small{display:block;font-family:Inter;font-size:26px;color:rgba(255,255,255,.55);text-align:left;direction:ltr;margin-top:2px}
.in{align-self:flex-end;background:#232e36;border-top-right-radius:6px}
.out{align-self:flex-start;background:#7a5c10;border-top-left-radius:6px}
.tm{text-align:center}
.tm span{display:inline-block;background:#1c262d;color:#8fa3ad;font-size:30px;font-weight:600;padding:10px 30px;border-radius:14px}
.ft{left:0;right:0;bottom:0;height:150px;background:#F4F0E6;color:#111;display:flex;align-items:center;justify-content:space-between;padding:0 60px;direction:rtl}
.ft b{font-size:42px;font-weight:800}
.ft .dom{font-size:72px}
''','''
<div class="abs tp"><div class="av">أ</div><div><b>أمي</b><span>متصل الآن</span></div></div>
<div class="abs ch"><div class="m in">وين رحت؟<small>4:02 PM</small></div>
<div class="m out">البقالة يمه، خمس دقايق وراجع<small>4:03 PM</small></div>
<div class="tm"><span>بعد ساعتين</span></div>
<div class="m in">البقالة وين؟ في حتّا؟<small>6:10 PM</small></div>
<div class="m out">السيارة حلوة يمه..<br>ما قدرت أوقف<small>6:11 PM</small></div>
<div class="m in">زين، لا تنسى الخبز<small>6:11 PM</small></div></div>
<div class="abs ft"><b>سيارات تطوّل المشوار</b>{DOM}</div>
''',1350)

# s1 BINGO (EN story)
cells=["Said “it's actually warm!”","37 photos of Burj Khalifa","Got lost in Dubai Mall","Karak at midnight","Took the long way. On purpose.","Said “yalla” like a local","Shawarma at 2am","Sunset photo from the car","Already planning the next trip"]
grid=''.join(f'<div class="bc{" mid" if i==4 else ""}">{c}</div>' for i,c in enumerate(cells))
page('s1','en','''
.sl{background:#16324f;color:#fff}
.h{top:230px;font-size:100px;font-weight:900;letter-spacing:-2px;line-height:1.02}
.h i{font-style:normal;color:#F6C915}
.sb{top:470px;font-size:40px;font-weight:600;color:rgba(255,255,255,.8)}
.g{left:90px;top:580px;width:900px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.bc{height:280px;background:#F4F0E6;color:#111;border-radius:26px;display:flex;align-items:center;justify-content:center;text-align:center;padding:22px;font-size:37px;font-weight:800;line-height:1.22}
.bc.mid{background:#F6C915}
.d{top:1560px}.d .dom{font-size:84px;color:#F6C915}.d .dom small{color:#fff}
.s2{top:1500px;font-size:36px;font-weight:600;color:rgba(255,255,255,.75)}
''','''
<div class="abs c h">Dubai holiday<br><i>BINGO</i></div>
<div class="abs c sb">Screenshot. Tick yours. Share your score.</div>
<div class="abs g">'''+grid+'''</div>
<div class="abs c s2">Need a car for the middle square?</div>
<div class="abs c d">{DOM}</div>
''')

# s2 PASSENGER AGREEMENT (EN story)
page('s2','en','''
.sl{background:#2a2622;color:#111}
.pp{left:100px;top:250px;width:880px;height:1300px;background:#FBF8F0;transform:rotate(1.2deg);box-shadow:0 40px 80px rgba(0,0,0,.5);padding:80px 70px 0}
.pp .k{font-size:28px;font-weight:800;letter-spacing:6px;color:#A67C12}
.pp .t{font-family:Georgia,serif;font-size:84px;font-weight:700;line-height:1.05;margin:14px 0 26px;border-bottom:5px double #111;padding-bottom:30px}
.pp ol{list-style:none;counter-reset:a}
.pp li{counter-increment:a;position:relative;padding:20px 0 20px 84px;font-size:42px;font-weight:600;line-height:1.3;border-bottom:2px solid #e2dccd}
.pp li:before{content:counter(a) ".";position:absolute;left:0;top:14px;font-family:Georgia,serif;font-size:60px;font-weight:700;color:#A67C12}
.pp .sg{display:flex;gap:40px;margin-top:60px}
.pp .sg div{flex:1;border-top:3px solid #111;padding-top:10px;font-size:28px;font-weight:700;color:#6b6457}
.pp .sn{position:absolute;right:70px;top:70px;width:190px;height:190px;border:8px solid #b3261e;border-radius:50%;color:#b3261e;display:flex;align-items:center;justify-content:center;text-align:center;font-size:30px;font-weight:900;letter-spacing:2px;line-height:1.15;transform:rotate(-14deg);opacity:.85}
.s{top:1600px;font-size:40px;font-weight:700;color:#fff}
.d{top:1670px}.d .dom{font-size:76px;color:#F6C915}.d .dom small{color:#fff}
''','''
<div class="abs pp"><div class="k">OFFICIAL DOCUMENT</div><div class="t">Passenger<br>Agreement</div>
<ol><li>The driver picks the music. Always.</li><li>Nobody asks “are we there yet?”</li><li>Snacks are offered to the driver first.</li><li>The front seat stays awake.</li><li>“One more photo stop” is never refused.</li></ol>
<div class="sg"><div>Passenger signature</div><div>Date</div></div><div class="sn">NO<br>EXCEPTIONS</div></div>
<div class="abs c s">Send to your passenger. Get it signed.</div>
<div class="abs c d">{DOM}</div>
''')

# s3 TYPES OF FRIENDS (AR story)
def ty(n,t,d,col):
    return f'<div class="ty"><div class="n" style="background:{col}">{n}</div><div><b>{t}</b><span>{d}</span></div></div>'
page('s3','ar','''
.sl{background:#F4F0E6;color:#111}
.h{top:200px;font-size:100px;font-weight:800;line-height:1.4}
.h i{font-style:normal;color:#A67C12}
.ls{left:80px;right:80px;top:540px}
.ty{display:flex;align-items:center;gap:36px;background:#fff;border-radius:34px;padding:26px 40px 30px;margin-bottom:24px;box-shadow:0 14px 30px rgba(0,0,0,.08);direction:rtl}
.ty .n{flex:none;width:120px;height:120px;border-radius:50%;color:#fff;font-family:Inter;font-weight:900;font-size:64px;display:flex;align-items:center;justify-content:center}
.ty b{display:block;font-size:56px;font-weight:800;line-height:1.45;margin-bottom:14px}
.ty span{display:block;font-size:40px;font-weight:600;color:#5c574d;line-height:1.6}
.s{top:1500px;font-size:50px;font-weight:800}
.d{top:1620px}.d .dom{font-size:84px;color:#111}
''','''
<div class="abs c h">أنواع الربع<br><i>في السيارة</i></div>
<div class="abs ls">'''+ty(1,'الدي جي','ما يكمّل ولا أغنية للآخر','#e8743b')+ty(2,'المصوّر','٤٠ ستوري قبل لا نوصل','#3aa7d8')+ty(3,'النايم','يرقد قبل أول إشارة','#6b4fa0')+ty(4,'خبير الطرق','"خذ يمين".. بعد ما نعدّي المخرج','#1f8a5b')+'''</div>
<div class="abs c s">ارسلها للقروب.. منو أنت فيهم؟</div>
<div class="abs c d">{DOM}</div>
''')
