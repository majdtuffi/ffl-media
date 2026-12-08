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
import random
random.seed(11)

# s1 SNOW GLOBE (EN) Thu 10
snow=''.join(f'<i style="left:{random.choice([random.randint(10,150),random.randint(930,1070)])}px;top:{random.randint(0,1900)}px;width:{(s:=random.choice([6,8,10,14]))}px;height:{s}px;opacity:{random.choice([.35,.5,.7])}"></i>' for _ in range(90))
page('s1','en','''
.sl{background:linear-gradient(#24324a,#3d5272 60%,#5a6f8e);color:#fff}
.sn i{position:absolute;border-radius:50%;background:#fff}
.h{top:200px;font-size:96px;font-weight:800;letter-spacing:-2px;line-height:1.05}
.h b{color:#F3C95A}
.gl{left:180px;top:470px;width:720px;height:720px;border-radius:50%;overflow:hidden;background:radial-gradient(circle at 50% 30%,#ffd98a,#f39a4a 45%,#d9663a 75%,#b14a35);box-shadow:inset -30px -40px 80px rgba(0,0,0,.25),inset 30px 30px 60px rgba(255,255,255,.25),0 30px 80px rgba(0,0,0,.45)}
.gl .sun{position:absolute;left:420px;top:170px;width:150px;height:150px;border-radius:50%;background:#fff3c4;box-shadow:0 0 80px 30px rgba(255,236,170,.6)}
.gl svg{position:absolute;left:0;bottom:0;width:720px;height:720px}
.gl .shine{position:absolute;left:110px;top:70px;width:200px;height:110px;border-radius:50%;background:rgba(255,255,255,.35);transform:rotate(-30deg);filter:blur(6px)}
.bs{left:250px;top:1150px;width:580px;height:170px;background:linear-gradient(#2a2a2e,#0d0d10);clip-path:polygon(8% 0,92% 0,100% 100%,0 100%);display:flex;align-items:center;justify-content:center}
.bs span{font-family:Inter;font-weight:800;font-size:52px;letter-spacing:14px;color:#E3B63F;margin-top:20px}
.s{top:1420px;font-size:46px;font-weight:700;line-height:1.35}
.s span{color:rgba(255,255,255,.75);font-weight:600;font-size:38px}
.d{top:1600px}.d .dom{font-size:100px;color:#F3C95A}.d .dom small{color:#fff}
''','''
<div class="sn">'''+snow+'''</div>
<div class="abs c h">Swap the snow<br><b>for sunshine.</b></div>
<div class="abs gl"><div class="sun"></div>
<svg viewBox="0 0 720 720"><g fill="#3a1f2b" opacity=".85">
<rect x="150" y="380" width="40" height="150"/><rect x="200" y="330" width="34" height="200"/><rect x="250" y="400" width="44" height="130"/>
<path d="M352 150 L358 300 L366 300 L370 360 L380 360 L384 530 L320 530 L324 360 L334 360 L338 300 L346 300 Z"/>
<rect x="410" y="360" width="40" height="170"/><rect x="462" y="410" width="50" height="120"/><rect x="525" y="380" width="34" height="150"/></g>
<path d="M0 560 Q180 480 360 545 T720 520 L720 720 L0 720Z" fill="#e7b46a"/>
<path d="M0 620 Q220 560 420 615 T720 600 L720 720 L0 720Z" fill="#d49a52"/>
<g transform="translate(270 560)" fill="#111"><path d="M20 40 L45 12 Q52 4 64 4 L120 4 Q132 4 140 12 L162 40 Z"/><rect x="0" y="38" width="180" height="34" rx="12"/><circle cx="40" cy="74" r="16" fill="#222" stroke="#999" stroke-width="5"/><circle cx="142" cy="74" r="16" fill="#222" stroke="#999" stroke-width="5"/></g>
</svg><div class="shine"></div></div>
<div class="abs bs"><span>DUBAI</span></div>
<div class="abs c s">Your car, delivered to your hotel.<br><span>Free delivery in Dubai · No security deposit</span></div>
<div class="abs c d">{DOM}</div>
''')

# s2 TRAVEL ADAPTER (EN) Fri 11
page('s2','en','''
.sl{background:#EFE9DD;color:#111}
.h{top:230px;font-size:94px;font-weight:800;letter-spacing:-2px;line-height:1.08}
.h b{color:#A67C12}
.ad{left:250px;top:720px;width:580px;height:560px;border-radius:60px;background:linear-gradient(145deg,#ffffff,#e4e0d8);box-shadow:0 40px 80px rgba(0,0,0,.22),inset 0 -12px 0 rgba(0,0,0,.06)}
.pin{position:absolute;background:linear-gradient(90deg,#9a9a9e,#e9e9ec,#9a9a9e);border-radius:6px}
.p1{left:216px;top:-150px;width:48px;height:160px}
.p2{left:96px;top:-120px;width:48px;height:130px;transform:rotate(90deg);transform-origin:50% 100%}
.ad .lb{position:absolute;left:0;right:0;top:160px;text-align:center}
.ad .lb img{width:260px;filter:brightness(0)}
.ad .lb .t{font-size:30px;font-weight:800;letter-spacing:6px;color:#857f72;margin-top:20px}
.ad .lb .v{font-size:52px;font-weight:800;margin-top:8px}
.ad .led{position:absolute;right:50px;bottom:50px;width:22px;height:22px;border-radius:50%;background:#3ccf6e;box-shadow:0 0 18px #3ccf6e}
.s{top:1390px;font-size:46px;font-weight:700;line-height:1.4}
.s span{display:block;font-size:38px;font-weight:600;color:#5c574d}
.d{top:1600px}.d .dom{font-size:110px;color:#111}
''','''
<div class="abs c h">Packed the adapter?<br><b>We'll bring the car.</b></div>
<div class="abs ad"><div class="pin" style="left:262px;top:-170px;width:56px;height:180px"></div>
<div class="pin" style="left:110px;top:-130px;width:70px;height:140px"></div><div class="pin" style="left:400px;top:-130px;width:70px;height:140px"></div>
<div class="lb"><img src="logo_t.png"><div class="t">CHARGED FOR</div><div class="v">Dubai</div></div><div class="led"></div></div>
<div class="abs c s">Delivered to your hotel or the airport<span>Free delivery in Dubai · No security deposit</span></div>
<div class="abs c d">{DOM}</div>
''')

# s3 FRIDGE STICKY NOTES (AR) Sat 12
page('s3','ar','''
.sl{background:linear-gradient(100deg,#d8dadd,#f4f5f6 35%,#cfd2d6 60%,#eceef0);color:#111}
.sl:after{content:"";position:absolute;left:70px;top:0;bottom:0;width:26px;background:linear-gradient(90deg,#b9bcc1,#e7e9eb,#a9adb3);border-radius:0 0 14px 14px}
.h{top:200px;font-size:92px;font-weight:800;line-height:1.35}
.nt{width:520px;height:440px;padding:70px 46px 0;box-shadow:0 22px 40px rgba(0,0,0,.18);font-size:56px;font-weight:800;line-height:1.45;direction:rtl}
.nt .mg{position:absolute;left:50%;top:-26px;width:64px;height:64px;margin-left:-32px;border-radius:50%;box-shadow:0 6px 12px rgba(0,0,0,.3)}
.nt s{text-decoration-thickness:6px;text-decoration-color:rgba(0,0,0,.55)}
.nt small{display:block;font-size:36px;font-weight:700;opacity:.65;margin-top:10px}
.n1{left:500px;top:470px;width:490px;height:330px;background:#f9e27c;transform:rotate(4deg)}
.n2{left:130px;top:620px;width:440px;height:330px;background:#f7b9c4;transform:rotate(-5deg)}
.n3{left:200px;top:1060px;width:680px;height:420px;background:#bfe3c9;transform:rotate(-2deg)}
.n3 .dom{font-size:96px;color:#111;margin-top:10px}
.s{top:1560px;font-size:46px;font-weight:700;line-height:1.5}
.s span{display:block;font-size:38px;font-weight:600;color:#4a4a4a}
''','''
<div class="abs c h">قبل السفر لدبي..</div>
<div class="abs nt n1"><div class="mg" style="background:#d0442f"></div><s>تذاكر الطيارة</s><small>تم</small></div>
<div class="abs nt n2"><div class="mg" style="background:#2f6fd0"></div><s>حجز الفندق</s><small>تم</small></div>
<div class="abs nt n3"><div class="mg" style="background:#111"></div>السيارة؟ من الموقع<br>{DOM}</div>
<div class="abs c s">احجز سيارتك قبل لا توصل<span>توصيل مجاني داخل دبي · بدون وديعة تأمين</span></div>
''')

# s4 SKI PASS (EN) Sun 13
page('s4','en','''
.sl{background:#0F1B2D;color:#fff}
.h{top:180px;font-size:92px;font-weight:800;letter-spacing:-2px;line-height:1.08}
.h b{color:#F3C95A}
.ly{left:490px;top:500px;width:100px;height:150px;background:repeating-linear-gradient(0deg,#E3B63F 0 30px,#c99a20 30px 60px);clip-path:polygon(0 0,100% 0,62% 100%,38% 100%)}
.cl{left:510px;top:615px;width:60px;height:70px;border-radius:12px;background:linear-gradient(90deg,#888,#eee,#888)}
.ps{left:190px;top:680px;width:700px;height:780px;border-radius:40px;background:#fff;color:#111;overflow:hidden;box-shadow:0 40px 90px rgba(0,0,0,.6);transform:rotate(-3deg)}
.ps .tp{height:230px;background:linear-gradient(120deg,#f39a4a,#E3B63F);padding:40px 50px;position:relative}
.ps .tp .slot{position:absolute;left:50%;top:22px;width:120px;height:22px;margin-left:-60px;border-radius:11px;background:#0F1B2D}
.ps .tp b{display:block;font-size:30px;font-weight:800;letter-spacing:8px;margin-top:40px;color:rgba(0,0,0,.6)}
.ps .tp span{display:block;font-size:76px;font-weight:800;letter-spacing:-1px}
.ps .rw{display:flex;justify-content:space-between;padding:30px 50px 0;font-size:40px}
.ps .rw i{font-style:normal;color:#857f72;font-weight:600}
.ps .rw b{font-weight:800}
.ps .rw b.g{color:#A67C12}
.ps .qr{position:absolute;left:50px;bottom:44px;width:130px;height:130px;background:conic-gradient(#111 25%,#fff 0 50%,#111 0 75%,#fff 0);background-size:26px 26px}
.ps .dom{position:absolute;right:50px;bottom:60px;font-size:80px;color:#111}
.s{top:1560px;font-size:44px;font-weight:700}
.s2{top:1630px;font-size:36px;font-weight:600;color:rgba(255,255,255,.7)}
''','''
<div class="abs" style="left:500px;top:440px;width:80px;height:80px;border-radius:50%;border:12px solid #b9b9bf"></div><div class="abs ly"></div><div class="abs cl"></div>
<div class="abs c h">Skip the ski lift.<br><b>Take the coast road.</b></div>
<div class="abs ps"><div class="tp"><div class="slot"></div><b>WINTER PASS</b><span>Dubai</span></div>
<div class="rw"><i>Valid</i><b>All December</b></div>
<div class="rw"><i>Car</i><b>Delivered to you</b></div>
<div class="rw"><i>Delivery</i><b>Free in Dubai</b></div>
<div class="rw"><i>Deposit</i><b class="g">None</b></div>
<div class="qr"></div>{DOM}</div>
<div class="abs c s">Book your car online</div>
<div class="abs c s2">or message us on WhatsApp</div>
''')

# s5 PHRASEBOOK (EN) Mon 14
def ph(ar,lat,en,hl=False):
    return f'<div class="e{" hl" if hl else ""}"><div class="l"><b>{lat}</b><span>{en}</span></div><div class="a">{ar}</div></div>'
page('s5','en','''
.sl{background:#1a1410;color:#fff}
.h{top:200px;font-size:92px;font-weight:800;letter-spacing:-2px;line-height:1.08}
.h b{color:#F3C95A}
.bk{left:110px;top:520px;width:860px;height:1000px;background:#F6F0E2;color:#111;border-radius:10px 26px 26px 10px;box-shadow:0 40px 90px rgba(0,0,0,.6),inset 18px 0 0 #2f5d8a;padding:60px 70px 0 100px}
.bk .t{font-size:28px;font-weight:800;letter-spacing:6px;color:#2f5d8a}
.bk .t2{font-size:52px;font-weight:800;margin:6px 0 20px;border-bottom:3px solid #2f5d8a;padding-bottom:22px}
.e{display:flex;justify-content:space-between;align-items:center;padding:30px 0;border-bottom:2px dashed #d3c9b2}
.e .l b{display:block;font-size:56px;font-weight:800;font-style:italic}
.e .l span{font-size:34px;color:#6b6457;font-weight:600}
.e .a{font-family:"Noto Kufi Arabic";font-size:54px;font-weight:700;color:#A67C12;direction:rtl}
.e.hl{border-bottom:0;background:#E3B63F;margin:20px -30px 0;padding:26px 30px;border-radius:16px}
.e.hl .l b{font-style:normal}
.e.hl .l span{color:#111}
.e.hl .a{color:#111;font-size:40px}
.s{top:1620px;font-size:42px;font-weight:600;color:rgba(255,255,255,.85)}
''','''
<div class="abs c h">Three words<br><b>and a website.</b></div>
<div class="abs bk"><div class="t">POCKET PHRASEBOOK</div><div class="t2">Dubai</div>
'''+ph('مرحبا','Marhaba','Hello')+ph('يلا','Yalla',"Let's go")+ph('شكراً','Shukran','Thank you')+'''
<div class="e hl"><div class="l">'''+DOM.replace('class="dom"','class="dom" style="font-size:72px"')+'''<br><span>Your car, delivered to your hotel.</span></div><div class="a">سيارتك</div></div></div>
<div class="abs c s">Free delivery in Dubai · No security deposit</div>
''')

# s6 COFFEE CUP (AR) Tue 15
page('s6','ar','''
.sl{background:#2b1d16;color:#F5F5F7}
.h{top:200px;font-size:92px;font-weight:800;line-height:1.35}
.h b{color:#E3B63F}
.cup{left:290px;top:640px;width:500px;height:800px;background:linear-gradient(90deg,#e9e4da,#fbfaf6 40%,#ddd7cb);clip-path:polygon(0 0,100% 0,88% 100%,12% 100%);border-radius:0 0 30px 30px}
.lid{left:260px;top:570px;width:560px;height:90px;border-radius:30px 30px 14px 14px;background:linear-gradient(#3a3a3e,#111);box-shadow:0 12px 20px rgba(0,0,0,.4)}
.lid2{left:330px;top:540px;width:420px;height:50px;border-radius:20px 20px 0 0;background:#2a2a2e}
.slv{left:310px;top:930px;width:460px;height:280px;background:#A67C12;clip-path:polygon(0 0,100% 0,97% 100%,3% 100%);display:flex;align-items:center;justify-content:center}
.slv img{width:260px;filter:brightness(0) invert(1)}
.mk{left:350px;top:700px;width:380px;color:#1d3f8a;font-size:44px;font-weight:800;line-height:1.35;text-align:center;transform:rotate(-4deg)}
.mk2{left:370px;top:1235px;width:340px;color:#1d3f8a;font-size:38px;font-weight:800;line-height:1.5;text-align:center;transform:rotate(3deg)}
.s{top:1500px;font-size:46px;font-weight:700}
.d{top:1585px}.d .dom{font-size:96px;color:#E3B63F}.d .dom small{color:#F5F5F7}
''','''
<div class="abs c h">قهوتك جاهزة..<br><b>وسيارتك بعد</b></div>
<div class="abs lid2"></div><div class="abs cup"></div><div class="abs lid"></div>
<div class="abs mk">الطلب: سيارة<br>التوصيل: للفندق</div>
<div class="abs slv"><img src="logo_t.png"></div>
<div class="abs mk2">بدون وديعة تأمين ✓</div>
<div class="abs c s">احجز سيارتك من الموقع</div>
<div class="abs c d">{DOM}</div>
''')

# s7 SUNSCREEN (EN) Wed 16
page('s7','en','''
.sl{background:linear-gradient(#bfe6f2,#e8f6f8 55%,#f3e3c3 55%,#ead6ad);color:#111}
.h{top:200px;font-size:92px;font-weight:800;letter-spacing:-2px;line-height:1.08}
.h b{color:#c46a1b}
.tb{left:300px;top:500px;width:480px;height:1000px;border-radius:60px 60px 20px 20px;background:linear-gradient(90deg,#e8a33b,#F3C95A 40%,#d38c26);box-shadow:0 40px 80px rgba(0,0,0,.25)}
.cap{left:400px;top:430px;width:280px;height:100px;border-radius:24px 24px 8px 8px;background:linear-gradient(90deg,#ddd,#fff,#ccc)}
.lb{left:335px;top:620px;width:410px;height:700px;border-radius:24px;background:#fffaf0;padding:44px 34px;text-align:center}
.lb img{width:200px;filter:brightness(0)}
.lb .spf{font-size:110px;font-weight:900;letter-spacing:-3px;margin-top:20px;line-height:1}
.lb .sub{font-size:28px;font-weight:800;letter-spacing:2px;white-space:nowrap;color:#c46a1b;margin-top:6px}
.lb .dir{text-align:left;margin-top:36px;font-size:32px;line-height:1.45;color:#333;border-top:3px solid #eadfc8;padding-top:26px}
.lb .dir b{display:block;font-size:26px;letter-spacing:3px;color:#857f72;margin-bottom:8px}
.s{top:1560px;font-size:46px;font-weight:700}
.d{top:1640px}.d .dom{font-size:100px;color:#111}
''','''
<div class="abs c h">December<br><b>essentials.</b></div>
<div class="abs cap"></div><div class="abs tb"></div>
<div class="abs lb"><img src="logo_t.png"><div class="spf">SPF</div><div class="sub">SUNSHINE · DUBAI</div>
<div class="dir"><b>DIRECTIONS</b>Apply daily. Car delivered free to your hotel. No security deposit needed.</div></div>
<div class="abs c s">Book your car online</div>
<div class="abs c d">{DOM}</div>
''')

# p1 OUT OF OFFICE EMAIL (EN feed) Fri 11
page('p1','en','''
.sl{background:#E9E5DC;color:#111}
.h{top:80px;font-size:80px;font-weight:800;letter-spacing:-2px;line-height:1.05}
.h b{color:#A67C12}
.w{left:90px;right:90px;top:300px;height:730px;border-radius:24px;background:#fff;box-shadow:0 30px 70px rgba(0,0,0,.18);overflow:hidden}
.w .bar{height:64px;background:#f2f1ee;display:flex;align-items:center;padding:0 26px;gap:12px;border-bottom:2px solid #e4e2dd}
.w .bar i{width:20px;height:20px;border-radius:50%}
.w .bar span{margin-left:20px;font-size:24px;font-weight:700;color:#8a877f}
.w .f{padding:22px 44px;border-bottom:2px solid #eeece8;font-size:30px;color:#8a877f}
.w .f b{color:#111;font-weight:700}
.w .f .tg{display:inline-block;margin-left:14px;font-size:22px;font-weight:800;background:#fdf0cf;color:#A67C12;padding:6px 14px;border-radius:8px}
.w .bd{padding:34px 44px;font-size:39px;line-height:1.5;color:#222}
.w .bd p{margin-bottom:22px}
.w .bd .dom{font-size:1em;color:#A67C12}
.w .bd .dom small{font-size:.8em}
.tog{position:absolute;right:44px;top:86px;width:96px;height:52px;border-radius:26px;background:#34c759}
.tog:after{content:"";position:absolute;right:4px;top:4px;width:44px;height:44px;border-radius:50%;background:#fff}
.d{top:1120px}.d .dom{font-size:110px;color:#111}
''','''
<div class="abs c h">Set your <b>out-of-office.</b></div>
<div class="abs w"><div class="bar"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i><span>Automatic reply</span></div>
<div class="f">Subject: <b>Out of office</b><span class="tg">ON</span></div>
<div class="bd"><p>Hi,</p><p>I'm away and driving along the Dubai coast. Replies may be slow. For anything urgent, try the sunshine.</p><p>My car was delivered free to my hotel. No security deposit. Booked at '''+DOM+'''</p><p style="color:#8a877f;font-size:32px">Sent from Dubai</p></div></div>
<div class="abs c d">{DOM}</div>
''',1350)

# p2 KEY FOB (AR feed) Tue 15
page('p2','ar','''
.sl{background:#0C0C0E;color:#F5F5F7}
.h{top:90px;font-size:76px;font-weight:800;line-height:1.35}
.h b{color:#E3B63F}
.rg{left:220px;top:300px;width:150px;height:150px;border-radius:50%;border:16px solid #b9b9bf;box-shadow:0 0 0 2px #77777d}
.fb{left:200px;top:420px;width:260px;height:620px;border-radius:120px;background:linear-gradient(110deg,#2c2c31,#141417 45%,#25252a);border:3px solid #3a3a40;box-shadow:0 40px 80px rgba(0,0,0,.7)}
.bn{position:absolute;left:55px;width:150px;height:130px;border-radius:40px;background:linear-gradient(#2f2f35,#1b1b1f);border:3px solid #48484f;display:flex;align-items:center;justify-content:center}
.bn svg{width:70px;height:70px}
.bn.g{border-color:#E3B63F}
.ln{height:3px;background:rgba(227,182,63,.6)}
.lb{font-size:48px;font-weight:800;line-height:1.3}
.lb small{display:block;font-size:32px;font-weight:600;color:rgba(245,245,247,.6)}
.lb .dom{font-size:64px;color:#E3B63F}
.lb .dom small{display:inline;color:#F5F5F7;font-size:.36em}
.s{top:1160px;font-size:40px;font-weight:700;color:rgba(245,245,247,.8)}
''','''
<div class="abs c h">المفتاح <b>يوصل لين عندك</b></div>
<div class="abs rg"></div>
<div class="abs fb">
<div class="bn" style="top:90px"><svg viewBox="0 0 24 24" fill="none" stroke="#c9c9cf" stroke-width="2.2" stroke-linecap="round"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg></div>
<div class="bn" style="top:250px"><svg viewBox="0 0 24 24" fill="none" stroke="#c9c9cf" stroke-width="2.2" stroke-linecap="round"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 7.5-2"/></svg></div>
<div class="bn g" style="top:410px"><svg viewBox="0 0 150 110" fill="none" stroke="#E3B63F" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"><path d="M22 62l12-30q4-10 15-10h52q11 0 15 10l12 30"/><rect x="14" y="62" width="122" height="28" rx="10"/><circle cx="40" cy="92" r="11"/><circle cx="110" cy="92" r="11"/></svg></div></div>
<div class="abs ln" style="left:410px;width:110px;top:574px"></div><div class="abs lb" style="left:540px;top:530px;width:470px">بدون وديعة تأمين</div>
<div class="abs ln" style="left:410px;width:110px;top:734px"></div><div class="abs lb" style="left:540px;top:670px;width:470px">التوصيل مجاني<small>داخل دبي، للمطار أو الفندق</small></div>
<div class="abs ln" style="left:410px;width:110px;top:894px"></div><div class="abs lb" style="left:540px;top:820px;width:470px">احجز من الموقع<br>'''+DOM+'''</div>
<div class="abs c s">أو راسلنا على الواتساب</div>
''',1350)
