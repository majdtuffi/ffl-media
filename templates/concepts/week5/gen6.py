# Batch 16-22 Dec 2026: humour-first, 50/50 AR/EN. Output HTML into f/, rendered by shot6.py
HEAD='''<!doctype html><html lang="{lang}" dir="{dir}"><head><meta charset="utf-8"><style>
@import url(fonts.css);
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#000}
body{font-family:"Inter","Kufi",sans-serif;-webkit-font-smoothing:antialiased}
.sl{position:relative;width:1080px;height:{H}px;overflow:hidden}
.abs{position:absolute}
.c{left:0;right:0;text-align:center}
.dom{font-family:Inter;direction:ltr;unicode-bidi:isolate;display:inline-block;white-space:nowrap;font-weight:800;letter-spacing:-.02em;line-height:1}
.dom small{font-size:.36em;font-weight:600;letter-spacing:0;opacity:.6;margin-right:.12em}
.lat{font-family:Inter;direction:ltr;unicode-bidi:isolate;display:inline-block}
.lg{display:block;margin:0 auto}
{css}
</style></head><body><div class="sl">{body}</div></body></html>'''
DOM='<span class="dom"><small>www.</small>ffl.ae</span>'
def page(n,lang,css,body,H=1920):
    open('f/'+n+'.html','w').write(HEAD.replace('{lang}',lang).replace('{dir}','rtl' if lang=='ar' else 'ltr').replace('{H}',str(H)).replace('{css}',css).replace('{body}',body.replace('{DOM}',DOM)))

# ---------- s1 AR: مطلوب راكب أمامي (flyer with tear-off tabs)
tabs=''.join(f'<div class="tb{" off" if i==5 else ""}"><span>{DOM}</span></div>' for i in range(8))
page('s1','ar','''
.sl{background:#1E3A34;background-image:radial-gradient(circle at 30% 20%,#28504a 0,#1E3A34 55%,#15292a 100%)}
.fl{left:100px;top:285px;width:880px;transform:rotate(-1.3deg);filter:drop-shadow(0 30px 40px rgba(0,0,0,.45))}
.pp{background:#FBF6E9;padding:40px 64px 40px;color:#151515;text-align:center}
.tape{position:absolute;top:-30px;width:210px;height:64px;background:rgba(240,214,120,.82);box-shadow:0 2px 6px rgba(0,0,0,.2)}
.tape.a{left:60px;transform:rotate(-7deg)}.tape.b{right:60px;transform:rotate(6deg)}
.w{font-family:Lalezar;font-size:204px;line-height:1.1;color:#D4261C;letter-spacing:2px}
.r{font-family:Lalezar;font-size:104px;line-height:1.3;margin-top:0}
.k{font-size:32px;font-weight:700;color:#6b6457;line-height:1.6;margin-top:10px;letter-spacing:1px}
.hr{height:5px;background:#151515;margin:22px 0 18px}
.sh{font-size:44px;font-weight:900;text-align:right;line-height:1.6;margin-bottom:8px}
.pp ul{list-style:none;text-align:right}
.pp li{position:relative;font-size:43px;font-weight:700;line-height:1.6;padding:5px 66px 5px 0}
.pp li:before{content:"";position:absolute;right:4px;top:22px;width:36px;height:36px;border:5px solid #151515;border-radius:6px}
.sal{margin-top:26px;font-size:44px;font-weight:900;line-height:1.7}
.sal span{background:linear-gradient(transparent 12%,#FFE04A 12%,#FFE04A 90%,transparent 90%);padding:0 18px}
.tbs{display:flex;direction:ltr}
.tb{flex:1 1 0;min-width:0;overflow:hidden;height:176px;background:#FBF6E9;border-left:3px dashed #9a927f;display:flex;align-items:center;justify-content:center}
.tb:first-child{border-left:0}
.tb.off{background:transparent;border-left:0}
.tb.off+.tb{border-left:0}
.tb>span{transform:rotate(-90deg);display:block;white-space:nowrap}
.tb .dom{font-size:38px;color:#151515}
.tb.off>span{display:none}
.s{top:1690px;font-size:46px;font-weight:800;color:#fff;line-height:1.6}
''','''
<div class="abs fl"><div class="tape a"></div><div class="tape b"></div>
<div class="pp"><div class="w">مطلوب</div><div class="r">راكب أمامي</div><div class="k">دوام كامل · المباشرة فوراً</div>
<div class="hr"></div>
<div class="sh">الشروط:</div>
<ul><li>يختار أغاني عدلة.. ومن أول مرة</li><li>ما يرقد في الطريق</li><li>يصوّر زين.. ومن أول لقطة</li><li>يعرف وين أحسن كرك</li><li>ما يعلّق على السواقة</li></ul>
<div class="sal"><span>الراتب: كرك.. ومشاوير ما تنتسي</span></div></div>
<div class="tbs">'''+tabs+'''</div></div>
<div class="abs c s">طرّشها للمرشّح</div>
''')

# ---------- s2 EN: flowchart
page('s2','en','''
.sl{background:#0E0E10;color:#fff}
.h{top:236px;font-family:Playfair;font-weight:900;font-size:98px;line-height:1.1;letter-spacing:-1px}
.h i{color:#D9AB2F;font-weight:700}
.n{display:flex;align-items:center;justify-content:center;text-align:center;font-weight:800;line-height:1.2}
.q{border:4px solid #D9AB2F;border-radius:999px;font-size:44px;height:124px;background:#0E0E10}
.g{background:#D9AB2F;color:#111;border-radius:30px;font-size:50px;font-weight:900}
.b{background:#1d1d21;border:3px solid #3a3a40;border-radius:26px;font-size:38px;font-weight:700;color:#f1f1f1}
.b small{display:block;font-size:30px;font-weight:600;color:#a9a9b2;margin-top:6px}
.y{font-size:30px;font-weight:900;letter-spacing:2px;padding:4px 14px;border-radius:8px;background:#0E0E10}
.y.yes{color:#7ddc8c}.y.no{color:#ff8a7a}
svg{position:absolute;left:0;top:0}
.d{top:1500px}.d .dom{font-size:104px;color:#fff}.d .dom small{color:#D9AB2F;opacity:1}
.lgw{top:1622px}
''','''
<div class="abs c h">Should I take<br>the <i>long way</i><br>home?</div>
<svg width="1080" height="1920" viewBox="0 0 1080 1920" fill="none" stroke="#D9AB2F" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
<defs><marker id="a" markerWidth="10" markerHeight="10" refX="7" refY="5" orient="auto"><path d="M1 1 L8 5 L1 9" fill="none" stroke="#D9AB2F" stroke-width="2"/></marker></defs>
<path d="M420 772 C330 800 285 830 285 902" marker-end="url(#a)"/>
<path d="M660 772 C750 800 790 835 790 918" marker-end="url(#a)"/>
<path d="M285 1090 L285 1196" marker-end="url(#a)"/>
<path d="M700 1050 C650 1090 640 1130 640 1196" marker-end="url(#a)"/>
<path d="M880 1050 C925 1090 935 1130 935 1196" marker-end="url(#a)"/>
<path d="M935 1380 C935 1450 880 1490 800 1530" marker-end="url(#a)"/>
</svg>
<div class="abs n q" style="left:280px;top:650px;width:520px">Is the car nice?</div>
<div class="abs y yes" style="left:262px;top:790px">YES</div>
<div class="abs y no" style="left:748px;top:800px">NO</div>
<div class="abs n g" style="left:80px;top:912px;width:410px;height:178px">Take the<br>long way.</div>
<div class="abs n q" style="left:570px;top:928px;width:440px">Is it one of ours?</div>
<div class="abs y yes" style="left:596px;top:1096px">YES</div>
<div class="abs y no" style="left:912px;top:1096px">NO</div>
<div class="abs n b" style="left:80px;top:1206px;width:410px;height:170px"><div>Arrive late.<small>Smiling.</small></div></div>
<div class="abs n b" style="left:520px;top:1206px;width:250px;height:170px"><div>Then it's nice.<small>Start again.</small></div></div>
<div class="abs n b" style="left:800px;top:1206px;width:250px;height:170px"><div>We can<br>fix that.</div></div>
<div class="abs c d">{DOM}</div>
<div class="abs c lgw"><img class="lg" src="logo.png" width="160"></div>
''')

# ---------- s3 EN: excuse generator
L=[('JAN','I urgently need'),('FEB','Someone must go get'),('MAR',"We've run out of"),('APR','The doctor prescribed'),('MAY',"I can't sleep without"),('JUN','My cousin begged for'),('JUL','The group voted for'),('AUG',"It's a perfect night for"),('SEP','I truly deserve'),('OCT','I woke up craving'),('NOV',"I'd drive two hours for"),('DEC','Tonight calls for')]
R=['karak from the far place','one single lemon','shawarma at 1am','a charger from Abu Dhabi','ice cream across town','fresh air, windows down','the Marina lights','the fancy milk','a sunrise in Hatta','the long way to nowhere']
lh=''.join(f'<div class="rw"><b>{a}</b><span>{b}…</span></div>' for a,b in L)
rh=''.join(f'<div class="rw"><b>{i}</b><span>…{b}</span></div>' for i,b in enumerate(R))
page('s3','en','''
.sl{background:#14213D;color:#fff}
.k{top:240px;font-size:30px;font-weight:800;letter-spacing:6px;color:#FCA311}
.h{top:296px;font-size:86px;font-weight:900;line-height:1.08;letter-spacing:-2.5px}
.h i{font-style:normal;color:#FCA311}
.col{top:590px;width:478px;background:#fff;color:#14213D;border-radius:30px;overflow:hidden;box-shadow:0 20px 40px rgba(0,0,0,.3)}
.col.l{left:50px}.col.r{left:552px}
.ct{background:#FCA311;color:#14213D;font-size:23px;font-weight:900;letter-spacing:.6px;padding:0 26px;text-align:center;height:76px;display:flex;align-items:center;justify-content:center}
.rw{display:flex;align-items:center;gap:16px;padding:0 20px;border-top:2px solid #e6e8ee}
.l .rw{height:74px}.r .rw{height:88.8px}
.rw b{flex:none;width:74px;height:44px;border-radius:10px;background:#14213D;color:#fff;font-size:22px;font-weight:900;letter-spacing:1px;display:flex;align-items:center;justify-content:center}
.r .rw b{width:50px;height:50px;border-radius:50%;font-size:26px}
.rw span{font-size:28px;font-weight:700;line-height:1.2;letter-spacing:-.3px}
.plus{left:509px;top:597px;width:62px;height:62px;border-radius:50%;background:#FCA311;color:#14213D;font-size:48px;font-weight:900;display:flex;align-items:center;justify-content:center;line-height:1;border:5px solid #14213D;padding-bottom:5px}
.s{top:1594px;font-size:42px;font-weight:800;line-height:1.3}
.s span{color:#FCA311}
.d{top:1672px}.d .dom{font-size:70px;color:#fff}
''','''
<div class="abs c k">TONIGHT'S EXCUSE GENERATOR</div>
<div class="abs c h">Your reason to go<br>for a <i>drive tonight</i></div>
<div class="abs col l"><div class="ct">YOUR BIRTH MONTH</div>'''+lh+'''</div>
<div class="abs col r"><div class="ct">LAST DIGIT OF YOUR BATTERY %</div>'''+rh+'''</div>
<div class="abs plus">+</div>
<div class="abs c s">Screenshot it. <span>Send it to your driver.</span></div>
<div class="abs c d">{DOM}</div>
''')

# ---------- s4 AR: مفقود
page('s4','ar','''
.sl{background:#3b3f46;background-image:linear-gradient(#444851 2px,transparent 2px),linear-gradient(90deg,#444851 2px,transparent 2px);background-size:270px 120px}
.ps{left:110px;top:250px;width:860px;background:#fff;color:#111;transform:rotate(1.2deg);box-shadow:0 30px 50px rgba(0,0,0,.5);padding-bottom:44px}
.tape{position:absolute;top:-28px;left:320px;width:220px;height:60px;background:rgba(235,225,190,.85);transform:rotate(-3deg)}
.hd{background:#111;color:#fff;font-family:Lalezar;font-size:210px;line-height:1.15;text-align:center;padding:14px 0 0}
.ph{margin:36px auto 0;width:430px;height:400px;background:#d9d9d9;border:6px solid #111;position:relative;overflow:hidden}
.ph svg{position:absolute;left:0;top:0}
.cap{text-align:center;font-size:30px;font-weight:700;color:#666;line-height:1.6;margin-top:12px}
.rows{margin:18px 56px 0}
.rw{display:flex;gap:18px;align-items:baseline;border-bottom:3px solid #111;padding:13px 0 15px;font-size:39px;line-height:1.6}
.rw b{flex:none;font-weight:900}
.rw span{font-weight:600}
.ft{margin:30px 50px 0;text-align:center;font-family:Lalezar;font-size:66px;line-height:1.45;color:#D4261C}
.d{top:1668px;color:#fff;font-size:40px;font-weight:700;line-height:1.6}
.d .dom{font-size:66px;color:#fff;vertical-align:middle;margin-right:14px}
''','''
<div class="abs ps"><div class="tape"></div>
<div class="hd">مفقود</div>
<div class="ph"><svg width="430" height="400" viewBox="0 0 430 400"><circle cx="215" cy="150" r="82" fill="#9a9a9a"/><path d="M60 400 C60 290 130 250 215 250 C300 250 370 290 370 400 Z" fill="#9a9a9a"/><rect x="150" y="128" width="130" height="34" rx="14" fill="#111"/><rect x="205" y="136" width="20" height="8" fill="#111"/><path d="M178 196 Q215 226 252 196" stroke="#111" stroke-width="8" fill="none" stroke-linecap="round"/></svg></div>
<div class="cap">آخر صورة له.. وهو مستانس</div>
<div class="rows">
<div class="rw"><b>الاسم:</b><span>ربيعنا سالم</span></div>
<div class="rw"><b>آخر مرة شفناه:</b><span>يوم استلم مفتاح الرنج</span></div>
<div class="rw"><b>العلامات:</b><span>مبتسم.. وما يرد على القروب</span></div>
<div class="rw"><b>آخر كلامه:</b><span>"بلف لفة وبرجع"</span></div>
</div>
<div class="ft">اللي يشوفه.. يخلّيه.<br>الريّال مستانس.</div></div>
<div class="abs c d"><span>السيارة من</span> {DOM}</div>
''')

# ---------- s5 EN: dictionary
page('s5','en','''
.sl{background:#F6F1E7;color:#151515}
.bar{left:90px;top:250px;width:900px;height:8px;background:#151515}
.k{left:90px;top:286px;font-family:Plex;font-size:30px;font-weight:600;letter-spacing:4px;color:#7a7263}
.w{left:84px;top:350px;font-family:Playfair;font-weight:900;font-size:230px;line-height:1.1;letter-spacing:-4px}
.p{left:92px;top:630px;font-family:Plex;font-size:42px;color:#7a7263}
.p i{font-family:Playfair;font-style:italic;color:#151515;margin-left:22px}
.df{left:90px;top:760px;width:900px}
.it{display:flex;gap:30px;margin-bottom:44px}
.it b{flex:none;font-family:Playfair;font-weight:900;font-size:60px;line-height:1.15;color:#B8860B;width:54px}
.it div{font-family:Playfair;font-size:58px;line-height:1.28}
.it mark{background:linear-gradient(transparent 55%,#FFDD55 55%);color:inherit}
.ex{left:90px;top:1200px;width:900px;border-left:8px solid #B8860B;padding-left:34px;font-family:Playfair;font-style:italic;font-size:48px;line-height:1.4;color:#3d382f}
.sm{left:90px;top:1420px;width:900px;font-family:Plex;font-size:32px;color:#7a7263;line-height:1.6}
.sm span{display:inline-block;border:3px solid #151515;color:#151515;border-radius:999px;padding:6px 26px;margin:10px 12px 0 0;font-family:Inter;font-weight:700;font-size:32px}
.d{top:1650px}.d .dom{font-size:84px;color:#151515}
''','''
<div class="abs bar"></div>
<div class="abs k">THE DUBAI DRIVER'S DICTIONARY</div>
<div class="abs w">detour</div>
<div class="abs p">/ˈdiː.tʊə/<i>noun</i></div>
<div class="abs df">
<div class="it"><b>1</b><div>The route you take when <mark>the car is nicer than the destination.</mark></div></div>
<div class="it"><b>2</b><div>“A shortcut”, according to the person driving.</div></div>
</div>
<div class="abs ex">“We left for dinner at seven. Took a small detour. It's eleven now.”</div>
<div class="abs sm">SIMILAR<br><span>scenic route</span><span>“I know a way”</span><span>one more lap</span></div>
<div class="abs c d">{DOM}</div>
''')

# ---------- s6 AR: exam
def q(n,t,opts,ok,row=False):
    o=''.join(f'<div class="op{" ok" if i==ok else ""}"><i>{"أبج"[i]}</i><span>{x}</span></div>' for i,x in enumerate(opts))
    return f'<div class="q"><div class="qt"><b>السؤال {n}:</b> {t}</div><div class="ops{" row" if row else ""}">{o}</div></div>'
page('s6','ar','''
.sl{background:#2E4A3D;background-image:radial-gradient(circle at 70% 15%,#3b5e4d 0,#2E4A3D 55%,#21372d 100%)}
.pp{left:70px;top:240px;width:940px;height:1400px;background:#fff;color:#141414;transform:rotate(-.8deg);box-shadow:0 30px 50px rgba(0,0,0,.45);padding:44px 56px 0}
.hd{text-align:right;border-bottom:5px double #141414;padding-bottom:20px}
.hd b{display:block;font-size:60px;font-weight:900;line-height:1.5}
.hd span{display:block;font-size:30px;font-weight:700;color:#555;line-height:1.7;margin-top:6px}
.nm{display:flex;justify-content:space-between;align-items:baseline;font-size:32px;font-weight:700;line-height:1.9;margin-top:14px;color:#333}
.nm u{text-decoration:none;font-family:Ruqaa;font-weight:700;font-size:54px;line-height:1.2;color:#1a3fa8;padding:0 8px}
.q{margin-top:26px}
.qt{font-size:39px;font-weight:700;line-height:1.65;margin-bottom:8px}
.qt b{font-weight:900}
.op{position:relative;display:flex;width:fit-content;align-items:center;gap:20px;font-size:38px;font-weight:600;line-height:1.6;padding:5px 12px 7px 0;margin-right:12px}
.ops.row{display:flex;gap:90px;margin-top:6px}
.op i{flex:none;font-style:normal;width:54px;height:54px;border:4px solid #141414;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:800;line-height:1;padding-bottom:6px}
.op.ok:after{content:"";position:absolute;right:-26px;left:-40px;top:-5px;bottom:-5px;border:6px solid #D4261C;border-radius:50%;transform:rotate(-1.5deg)}
.op.ok:before{content:"✓";position:absolute;left:-118px;top:-20px;font-family:Inter;font-size:76px;font-weight:900;color:#D4261C;transform:rotate(8deg)}
.gr{position:absolute;left:28px;top:26px;width:176px;height:176px;border:8px solid #D4261C;border-radius:50%;transform:rotate(-12deg);display:flex;flex-direction:column;align-items:center;justify-content:center;color:#D4261C;font-family:Ruqaa;font-weight:700;background:rgba(255,255,255,.9)}
.gr{font-family:Lalezar}
.gr b{font-weight:400;font-size:62px;line-height:1.15;border-bottom:6px solid #D4261C;padding:0 16px}
.gr span{font-size:62px;line-height:1.15}
.nt{position:absolute;left:60px;right:60px;bottom:30px;text-align:center;font-family:Ruqaa;font-weight:700;font-size:62px;line-height:1.5;color:#D4261C;transform:rotate(-2deg)}
.s{top:1668px;color:#fff;font-size:42px;font-weight:800;line-height:1.6}
.d{top:1748px}.d .dom{font-size:64px;color:#fff}
''','''
<div class="abs pp">
<div class="hd"><b>اختبار نهاية الأسبوع</b><span>المادة: المشاوير · الزمن: الويكند كله</span></div>
<div class="nm"><div>الاسم: <u>اللي يسوق</u></div><div>الصف: <u>المقعد الأمامي</u></div></div>
<div class="gr"><b>١٠</b><span>١٠</span></div>
'''+q('١','ربيعك: "خمس دقايق وأوصل". متى يوصل؟',['بعد خمس دقايق','بعد ساعة','توّه يتسبّح'],2)
+q('٢','البيت عشر دقايق. كم ياخذ والسيارة حلوة؟',['عشر دقايق','ربع ساعة','لين تخلص البلاي لست'],2)
+q('٣','منو يسوق اليوم؟',['أنا','أنا','قلت أنا'],2,True)+'''
<div class="nt">ممتاز! ناجح في اللفّ والدوران</div>
</div>
<div class="abs c s">طرّشها للي بيرسب في السؤال الأول</div>
<div class="abs c d">{DOM}</div>
''')

# ---------- s7 AR: الخطة vs الواقع
def tl(rows):
    return ''.join(f'<div class="rw"><b class="lat">{t}</b><span>{x}</span></div>' for t,x in rows)
page('s7','ar','''
.sl{background:#101826;color:#fff}
.k{top:240px;font-size:34px;font-weight:800;color:#8fa0bd;line-height:1.6}
.h{top:286px;font-family:Lalezar;font-size:150px;line-height:1.3}
.cd{border-radius:34px;padding:24px 40px 28px}
.cd h3{font-family:Lalezar;font-weight:400;font-size:74px;line-height:1.35;margin-bottom:2px}
.rw{display:flex;align-items:baseline;gap:28px;padding:6px 0 8px;font-size:41px;font-weight:700;line-height:1.6}
.rw b{flex:none;width:118px;font-weight:900;font-size:42px;text-align:left}
.pl{left:60px;right:60px;top:500px;background:#15b37a;color:#06281b}
.pl .rw b{color:#06281b}
.re{left:60px;right:60px;top:958px;background:#fff;color:#151515;transform:rotate(-1deg);box-shadow:0 24px 40px rgba(0,0,0,.4)}
.re h3{color:#E4572E}
.re .rw{border-top:3px dashed #d7d7d7}
.re .rw:nth-child(2){border-top:0}
.re .rw b{color:#E4572E}
.vs{left:460px;top:872px;width:160px;height:110px;z-index:3;background:#FFD23F;color:#151515;border-radius:999px;font-family:Inter;font-weight:900;font-size:56px;display:flex;align-items:center;justify-content:center;transform:rotate(-6deg);box-shadow:0 10px 20px rgba(0,0,0,.35)}
.s{top:1566px;font-size:40px;font-weight:800;line-height:1.6}
.s i{font-style:normal;color:#FFD23F}
.d{top:1660px}.d .dom{font-size:66px;color:#fff}
''','''
<div class="abs c k">طلعة الويكند</div>
<div class="abs c h">الخطة <span style="color:#8fa0bd">و</span>الواقع</div>
<div class="abs cd pl"><h3>الخطة</h3>'''+tl([('5:00','نطلع كلنا'),('5:15','نمر ناخذ كرك'),('6:00','واصلين')])+'''</div>
<div class="abs vs">VS</div>
<div class="abs cd re"><h3>الواقع</h3>'''+tl([('5:00','"وينكم؟"'),('5:40','"نازل نازل"'),('6:20','واحد توّه قام من النوم'),('7:15','طلعنا أخيراً'),('7:16','"نسيت الشاحن، ارجعوا"')])+'''</div>
<div class="abs c s">إحنا نوصّل السيارة على الوقت. <i>الربع؟ الله يعين.</i></div>
<div class="abs c d">{DOM}</div>
''')

# ---------- p1 EN feed: weather
SUN='<svg viewBox="0 0 80 80" width="76" height="76"><circle cx="40" cy="40" r="17" fill="#FFC531"/><g stroke="#FFC531" stroke-width="6" stroke-linecap="round"><path d="M40 6v10M40 64v10M6 40h10M64 40h10M16 16l7 7M57 57l7 7M64 16l-7 7M23 57l-7 7"/></g></svg>'
W=[('MON','26°','Perfect for a drive.'),('TUE','25°','Also perfect for a drive.'),('WED','26°','Suspiciously perfect.'),('THU','24°','Windows down.'),('FRI','25°','Why are you indoors?')]
wr=''.join(f'<div class="rw"><b>{a}</b>{SUN}<em>{b}</em><span>{c}</span></div>' for a,b,c in W)
page('p1','en','''
.sl{background:linear-gradient(180deg,#2F80ED 0%,#56A8F5 45%,#FBC37A 100%);color:#fff}
.sun{right:-90px;top:-90px;width:460px;height:460px;border-radius:50%;background:radial-gradient(circle,#FFE27A 0,#FFC531 45%,rgba(255,197,49,.35) 46%,rgba(255,197,49,.35) 62%,rgba(255,197,49,.14) 63%,rgba(255,197,49,.14) 100%)}
.k{left:80px;top:74px;font-size:34px;font-weight:800;letter-spacing:5px;opacity:.9}
.h{left:76px;top:116px;font-size:170px;font-weight:900;letter-spacing:-6px;line-height:1.1}
.sb{left:82px;top:312px;font-size:44px;font-weight:700;opacity:.95}
.cd{left:60px;right:60px;top:420px;background:rgba(255,255,255,.22);border:2px solid rgba(255,255,255,.45);border-radius:44px;padding:10px 44px;backdrop-filter:blur(8px)}
.rw{display:flex;align-items:center;gap:26px;height:124px;border-top:2px solid rgba(255,255,255,.35)}
.rw:first-child{border-top:0}
.rw b{width:118px;font-size:40px;font-weight:900;letter-spacing:2px}
.rw em{font-style:normal;width:112px;font-size:52px;font-weight:800}
.rw span{font-size:40px;font-weight:700;letter-spacing:-.4px}
.f{left:60px;right:60px;top:1094px;background:#111;border-radius:36px;height:190px;display:flex;align-items:center;justify-content:space-between;padding:0 48px}
.f div{font-size:42px;font-weight:800;line-height:1.25}
.f div span{color:#FFC531}
.f .dom{font-size:70px;color:#fff}
''','''
<div class="abs sun"></div><div class="abs k">THIS WEEK'S FORECAST</div>
<div class="abs h">Dubai</div>
<div class="abs sb">December. Sunny. Again.</div>
<div class="abs cd">'''+wr+'''</div>
<div class="abs f"><div><span>100% chance</span> of taking<br>the long way home.</div>{DOM}</div>
''',1350)

# ---------- p2 AR feed: روشتة
page('p2','ar','''
.sl{background:#CFE3D8;background-image:radial-gradient(circle at 20% 10%,#e2f0e7 0,#CFE3D8 60%,#b9d3c5 100%)}
.pd{left:90px;top:64px;width:900px;height:1222px;background:#fff;color:#141414;transform:rotate(1deg);box-shadow:0 30px 50px rgba(20,60,40,.28);border-radius:10px;overflow:hidden}
.hd{background:#12805C;color:#fff;height:190px;display:flex;align-items:center;justify-content:space-between;padding:0 54px}
.hd b{display:block;font-size:68px;font-weight:900;line-height:1.5}
.hd span{display:block;font-size:30px;font-weight:600;line-height:1.6;opacity:.9;margin-top:2px}
.hd i{font-family:Playfair;font-style:normal;font-weight:900;font-size:130px;line-height:1;direction:ltr}.hd i sub{font-size:.55em;vertical-align:baseline;position:relative;top:.22em;margin-left:-.08em}
.bd{padding:26px 54px 0}
.fd{display:flex;align-items:baseline;gap:18px;border-bottom:3px dotted #9aa7a0;padding:8px 0 12px}
.fd b{flex:none;font-size:34px;font-weight:800;color:#5c6b63;line-height:1.7}
.hw{font-family:Ruqaa;font-weight:700;color:#1a3fa8;font-size:56px;line-height:1.6}
.tt{font-size:34px;font-weight:800;color:#5c6b63;line-height:1.7;margin-top:22px}
.rx{margin-top:2px}
.rx div{font-family:Ruqaa;font-weight:700;color:#1a3fa8;font-size:55px;line-height:1.75;border-bottom:3px dotted #9aa7a0;padding-bottom:4px}
.rx div .lat{font-family:Ruqaa}
.wr{margin-top:24px;background:#FFF3C4;border-right:10px solid #E0A800;padding:12px 24px 16px;font-size:33px;font-weight:700;line-height:1.7;white-space:nowrap}
.sg{position:absolute;right:54px;bottom:34px;font-size:30px;font-weight:700;color:#5c6b63;line-height:1.6;text-align:center}
.sg svg{display:block}
.stp{position:absolute;left:60px;bottom:22px;width:236px;height:236px;border:8px solid #D4261C;border-radius:50%;transform:rotate(-14deg);color:#D4261C;display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:.88}
.stp:before{content:"";position:absolute;inset:12px;border:3px solid #D4261C;border-radius:50%}
.stp span{font-size:28px;font-weight:900;line-height:1.6}
.stp .dom{font-size:58px;color:#D4261C;margin-top:4px}
.stp .dom small{opacity:.8}
''','''
<div class="abs pd">
<div class="hd"><div><b>وصفة طبية</b><span>عيادة الويكند · قسم المشاوير</span></div><i>R<sub>x</sub></i></div>
<div class="bd">
<div class="fd"><b>المريض:</b><span class="hw">موظف تعبان من الدوام</span></div>
<div class="fd"><b>التشخيص:</b><span class="hw">نقص حاد في المشاوير</span></div>
<div class="tt">العلاج:</div>
<div class="rx"><div>١- <span class="lat">G63</span>.. مشوار بعد المغرب</div><div>٢- لفّتين على الكورنيش قبل النوم</div><div>٣- كرك عند اللزوم</div></div>
<div class="wr">تنبيه: ممنوع فتح إيميل الشغل أثناء العلاج.</div>
</div>
<div class="sg"><svg width="300" height="120" viewBox="0 0 300 120"><path d="M20 80 C50 10 70 110 100 50 C120 10 130 100 160 60 C180 30 190 90 220 55 C240 35 260 70 285 40" fill="none" stroke="#1a3fa8" stroke-width="6" stroke-linecap="round"/></svg>توقيع الدكتور</div>
<div class="stp"><span>يُصرف من</span>{DOM}</div>
</div>
''',1350)
