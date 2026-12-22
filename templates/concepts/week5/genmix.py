# Batch 23-29 Dec (v2, MIXED): guides, car spotlights, service, this-or-that. Photo-led premium look.
src=open('gen6.py').read()
exec(src[:src.index('# ---------- s1')])   # HEAD, DOM, page()
SIG='<div class="abs sig"><img src="logo.png" width="{w}"><u></u>{DOM}</div>'
BASE='''
.bg{left:0;top:0;right:0;bottom:0;background-size:cover;background-position:center}
.sig{left:0;right:0;top:1672px;display:flex;align-items:center;justify-content:center;gap:24px;direction:ltr}
.sig img{display:block}
.sig u{display:block;width:2px;height:50px;background:rgba(231,197,107,.75);text-decoration:none}
.sig .dom{font-size:50px;color:#fff}
.gb{left:0;right:0;bottom:0;height:420px;background:linear-gradient(0deg,rgba(3,5,12,.9) 0%,rgba(3,5,12,.6) 45%,rgba(3,5,12,0) 100%)}
.ey{font-weight:800;color:#E7C56B}
.rows{left:70px;right:70px}
.rw{display:flex;align-items:center;justify-content:space-between;gap:24px;background:rgba(8,12,24,.56);border:1.5px solid rgba(255,255,255,.2);border-radius:26px;margin-bottom:16px;backdrop-filter:blur(10px)}
.rw .tm{flex:none;background:#E7C56B;color:#10131c;border-radius:999px;font-weight:900}
'''
def sig(w=150): return SIG.replace('{w}',str(w))

# ---------- g1 AR Wed: weekend drives guide (Range Rover, Hatta)
page('g1','ar',BASE+'''
.bg{background-image:url(m_hatta.jpg)}
.gt{left:0;right:0;top:0;height:1100px;background:linear-gradient(180deg,rgba(6,10,24,.62) 0%,rgba(6,10,24,.42) 55%,rgba(6,10,24,0) 100%)}
.ey{top:246px;font-size:32px;line-height:1.6}
.hl{top:300px;font-size:92px;font-weight:900;line-height:1.5;color:#fff;text-shadow:0 4px 26px rgba(0,0,0,.45)}
.sb{top:446px;font-size:38px;font-weight:700;line-height:1.6;color:#fff}
.rows{top:540px}
.rw{padding:8px 34px 14px 26px;margin-bottom:14px}
.rw b{display:block;font-size:43px;font-weight:900;line-height:1.45;color:#fff}
.rw span{display:block;font-size:28px;font-weight:600;line-height:1.55;color:#dfe5f2}
.rw .tm{font-size:30px;line-height:1.5;padding:8px 26px 14px}
.fn{top:972px;font-size:25px;font-weight:600;line-height:1.6;color:rgba(255,255,255,.85);text-shadow:0 2px 10px rgba(0,0,0,.6)}
''','''
<div class="abs bg"></div><div class="abs gt"></div><div class="abs gb"></div>
<div class="abs c ey">دليل الويكند</div>
<div class="abs c hl">وين نروح هالويكند؟</div>
<div class="abs c sb">٣ مشاوير شتوية من دبي</div>
<div class="abs rows">
<div class="rw"><div><b>حتّا</b><span>جبال، سد، وهوا بارد</span></div><div class="tm">ساعة ونص</div></div>
<div class="rw"><div><b>جبل جيس</b><span>أعلى قمة في الإمارات</span></div><div class="tm">ساعتين</div></div>
<div class="rw"><div><b>بحيرات القدرة</b><span>غروب وهدوء وسط الصحرا</span></div><div class="tm">٤٥ دقيقة</div></div>
</div>
<div class="abs c fn">الوقت تقريبي من وسط دبي</div>
'''+sig())

# ---------- g2 EN Sat: winter drives guide (GT3 RS, desert)
page('g2','en',BASE+'''
.bg{background-image:url(m_desert.jpg)}
.gt{left:0;right:0;top:0;height:1100px;background:linear-gradient(180deg,rgba(20,10,30,.5) 0%,rgba(20,10,30,.3) 60%,rgba(20,10,30,0) 100%)}
.ey{top:252px;font-family:Plex;font-weight:600;font-size:26px;letter-spacing:9px;padding-left:9px}
.hl{top:306px;font-family:Playfair;font-weight:900;font-size:104px;line-height:1.02;letter-spacing:-1px;color:#fff;text-shadow:0 4px 26px rgba(0,0,0,.4)}
.hl i{font-weight:700;color:#FFE08A}
.rows{top:556px}
.rw{padding:15px 26px 17px 36px;margin-bottom:14px}
.rw b{display:block;font-size:44px;font-weight:800;letter-spacing:-1px;color:#fff;line-height:1.15}
.rw span{display:block;font-size:29px;font-weight:500;color:#eef0f6;margin-top:6px}
.rw .tm{font-size:30px;padding:12px 26px;letter-spacing:-.3px}
.fn{top:984px;font-family:Plex;font-size:22px;letter-spacing:2px;color:rgba(255,255,255,.9);text-shadow:0 2px 10px rgba(0,0,0,.5)}
.tg{top:1508px;font-family:Playfair;font-style:italic;font-weight:700;font-size:50px;color:#fff;text-shadow:0 3px 20px rgba(0,0,0,.7)}
''','''
<div class="abs bg"></div><div class="abs gt"></div><div class="abs gb"></div>
<div class="abs c ey">WEEKEND GUIDE</div>
<div class="abs c hl">Three winter drives<br><i>from Dubai</i></div>
<div class="abs rows">
<div class="rw"><div><b>Hatta</b><span>Mountains, a dam and cool air</span></div><div class="tm">1.5 hrs</div></div>
<div class="rw"><div><b>Jebel Jais</b><span>The UAE’s highest peak</span></div><div class="tm">2 hrs</div></div>
<div class="rw"><div><b>Al Qudra Lakes</b><span>Desert sunsets and silence</span></div><div class="tm">45 min</div></div>
</div>
<div class="abs c fn">APPROX. DRIVE TIME FROM CENTRAL DUBAI</div>
<div class="abs c tg">We bring the car. You pick the road.</div>
'''+sig())

# ---------- n1 AR Sun: where to watch NYE fireworks (Ferrari)
page('n1','ar',BASE+'''
.bg{background-image:url(m_nye.jpg)}
.gt{left:0;right:0;top:0;height:760px;background:linear-gradient(180deg,rgba(2,4,14,.75) 0%,rgba(2,4,14,.5) 70%,rgba(2,4,14,0) 100%)}
.ey{top:244px;font-size:32px;line-height:1.6}
.hl{top:296px;font-size:74px;font-weight:900;line-height:1.5;color:#fff}
.gr{left:60px;right:60px;top:432px;display:grid;grid-template-columns:1fr 1fr;gap:14px}
.ch{background:rgba(10,14,30,.62);border:1.5px solid rgba(231,197,107,.55);border-radius:22px;padding:8px 22px 14px;text-align:center}
.ch b{display:block;font-size:35px;font-weight:900;line-height:1.5;color:#fff}
.ch span{display:block;font-size:25px;font-weight:600;line-height:1.5;color:#E7C56B}
.tp{top:1516px}
.tp span{display:inline-block;background:rgba(4,8,22,.72);border-radius:999px;padding:6px 34px 12px;font-size:32px;font-weight:700;line-height:1.6;color:#fff}
''','''
<div class="abs bg"></div><div class="abs gt"></div><div class="abs gb"></div>
<div class="abs c ey">ليلة رأس السنة ٢٠٢٧ في دبي</div>
<div class="abs c hl">وين تشوف الألعاب النارية؟</div>
<div class="abs gr">
<div class="ch"><b>برج خليفة</b><span>داون تاون دبي</span></div>
<div class="ch"><b>برج العرب</b><span>من شاطئ أم سقيم</span></div>
<div class="ch"><b>القرية العالمية</b><span>أكثر من عرض بالليلة</span></div>
<div class="ch"><b>السيف</b><span>على خور دبي</span></div>
</div>
<div class="abs c tp"><span>تحرّك بدري.. الزحمة تبدأ قبل العرض بساعات</span></div>
'''+sig())

# ---------- spotlight template (real fleet photos)
SPOT=BASE+'''
.sl{background:#0a0b0f}
.bl{left:-80px;right:-80px;top:420px;height:1300px;background-size:cover;filter:blur(50px) brightness(.55) saturate(1.1);opacity:.9}
.ph{left:0;right:0;top:__TOP__px;height:__H__px;background-size:cover;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 24%,#000 84%,transparent 100%);mask-image:linear-gradient(180deg,transparent 0,#000 24%,#000 84%,transparent 100%)}
.vg{left:0;right:0;top:0;height:700px;background:linear-gradient(180deg,#0a0b0f 0%,rgba(10,11,15,.85) 55%,rgba(10,11,15,0) 100%)}
.gb{height:520px;background:linear-gradient(0deg,#0a0b0f 0%,rgba(10,11,15,.85) 45%,rgba(10,11,15,0) 100%)}
.ln{left:440px;top:560px;width:200px;height:3px;background:#E7C56B}
'''
def spot(name,lang,img,pos,top,h,head_html,css_extra):
    css=SPOT.replace('__TOP__',str(top)).replace('__H__',str(h))+f'.bl{{background-image:url({img});background-position:{pos}}}.ph{{background-image:url({img});background-position:{pos}}}'+css_extra
    page(name,lang,css,'<div class="abs bl"></div><div class="abs ph"></div><div class="abs vg"></div><div class="abs gb"></div>'+head_html+sig())

AR_SPOT='''
.ey{top:246px;font-size:32px;line-height:1.6}
.hl{top:296px;font-size:124px;font-weight:900;line-height:1.45;color:#fff}
.md{top:506px;font-family:Inter;font-size:34px;font-weight:600;letter-spacing:10px;padding-left:10px;color:rgba(255,255,255,.75);direction:ltr}
.ln{top:582px}
.tg{top:1508px;font-size:44px;font-weight:800;line-height:1.6;color:#fff}
'''
# s1 AR Thu: Bentley Continental GTC
spot('k1','ar','m_bentley.jpg','59% 50%',660,780,'''
<div class="abs c ey">سيارة اليوم</div>
<div class="abs c hl">بنتلي</div>
<div class="abs c md">CONTINENTAL GTC</div>
<div class="abs ln"></div>
<div class="abs c tg">سقفها ينفتح.. وشتا دبي يكمّل الباقي</div>
''',AR_SPOT)
# s3 AR Mon: Range Rover
spot('k3','ar','m_rr.jpg','48% 62%',640,880,'''
<div class="abs c ey">سيارة اليوم</div>
<div class="abs c hl">رنج روفر</div>
<div class="abs c md">RANGE ROVER</div>
<div class="abs ln"></div>
<div class="abs c tg">هيبة.. بدون ما ترفع صوتها</div>
''',AR_SPOT)
# s2 EN Sun: Lamborghini Revuelto (replaces Urus - owner: same yellow Urus posted too often)
spot('k2','en','m_rev.jpg','50% 50%',640,860,'''
<div class="abs c ey">CAR OF THE DAY</div>
<div class="abs c md">LAMBORGHINI</div>
<div class="abs c hl">Revuelto</div>
<div class="abs ln"></div>
<div class="abs c tg">Twelve cylinders. Three electric motors.<br>Zero subtlety.</div>
''','''
.ey{top:252px;font-family:Plex;font-weight:600;font-size:26px;letter-spacing:9px;padding-left:9px}
.md{top:322px;font-family:Inter;font-size:34px;font-weight:600;letter-spacing:12px;padding-left:12px;color:rgba(255,255,255,.75)}
.hl{top:382px;font-family:Playfair;font-weight:900;font-size:168px;line-height:1;letter-spacing:-3px;color:#fff}
.ln{top:598px}
.tg{top:1476px;font-family:Playfair;font-style:italic;font-weight:700;font-size:48px;line-height:1.4;color:#fff}
''')

# ---------- t1 EN Thu: three steps (Porsche 911)
page('t1','en','''
.sl{background:#F3EEE4;color:#15161a}
.ph{left:60px;right:60px;top:240px;height:520px;border-radius:36px;background:url(m_porsche.jpg) 50% 88%/118% auto no-repeat;box-shadow:0 24px 50px rgba(40,30,10,.18)}
.ey{left:70px;top:806px;font-family:Plex;font-weight:600;font-size:25px;letter-spacing:8px;color:#A67C1E}
.hl{left:66px;top:848px;font-family:Playfair;font-weight:900;font-size:86px;line-height:1.04;letter-spacing:-1px}
.hl i{font-weight:700;color:#A67C1E}
.st{left:70px;right:70px;top:1068px}
.rw{display:flex;align-items:center;gap:34px;padding:30px 0;border-top:2px solid #dcd3c2}
.rw:first-child{border-top:0}
.rw em{flex:none;width:92px;font-family:Playfair;font-style:normal;font-weight:900;font-size:108px;line-height:.9;color:#A67C1E;text-align:center}
.rw b{display:block;font-size:44px;font-weight:800;letter-spacing:-1px}
.rw span{display:block;font-size:30px;font-weight:500;color:#5d5a52;margin-top:8px;letter-spacing:-.2px}
.sig{left:0;right:0;top:1672px;display:flex;align-items:center;justify-content:center;gap:24px}
.sig u{display:block;width:2px;height:50px;background:#A67C1E}
.sig .dom{font-size:50px;color:#15161a}
.wa{font-size:30px;font-weight:700;color:#15161a;letter-spacing:-.2px}
''','''
<div class="abs ph"></div>
<div class="abs ey">HOW IT WORKS</div>
<div class="abs hl">Your car in Dubai,<br><i>in three steps.</i></div>
<div class="abs st">
<div class="rw"><em>1</em><div><b>Choose your car</b><span>Browse the full fleet at ffl.ae.</span></div></div>
<div class="rw"><em>2</em><div><b>Book online</b><span>Pick your dates and pay securely.</span></div></div>
<div class="rw"><em>3</em><div><b>We bring it to you</b><span>Hotel, home or airport. Free in Dubai.</span></div></div>
</div>
<div class="abs sig">{DOM}<u></u><span class="wa">WhatsApp +971 50 501 3635</span></div>
''')

# ---------- v1 AR Fri: this or that (Ferrari 296 vs McLaren Artura) - spacing fixed 23 Dec
page('v1','ar',BASE+'''
.sl{background:#0a0b0f}
.ey{top:236px;font-size:32px;line-height:1.6}
.hl{top:282px;font-size:84px;font-weight:900;line-height:1.5;color:#fff}
.p{left:50px;right:50px;height:500px;border-radius:34px;background-size:cover;overflow:hidden}
.p1{top:470px;background-image:url(m_ferrari.jpg);background-position:52% 60%}
.p2{top:1040px;background-image:url(m_artura.jpg);background-position:50% 30%}
.p:after{content:"";position:absolute;left:0;right:0;bottom:0;height:250px;background:linear-gradient(0deg,rgba(0,0,0,.85),rgba(0,0,0,0))}
.lb{position:absolute;right:38px;bottom:30px;z-index:2;text-align:right}
.lb b{display:block;font-size:50px;font-weight:900;line-height:1.5;color:#fff}
.lb span{display:block;margin-top:14px;font-family:Inter;direction:ltr;font-size:24px;font-weight:600;line-height:1.3;letter-spacing:6px;color:#E7C56B}
.or{left:455px;top:920px;width:170px;height:170px;border-radius:50%;background:#E7C56B;color:#0a0b0f;display:flex;align-items:center;justify-content:center;font-size:56px;font-weight:900;line-height:1;padding-bottom:14px;border:10px solid #0a0b0f;z-index:3}
.ct{top:1574px;font-size:36px;font-weight:700;line-height:1.6;color:#fff}
.sig{top:1676px}
''','''
<div class="abs c ey">سؤال الويكند</div>
<div class="abs c hl">أي وحدة تختار؟</div>
<div class="abs p p1"><div class="lb"><b>فيراري 296</b><span>FERRARI 296</span></div></div>
<div class="abs or">ولا</div>
<div class="abs p p2"><div class="lb"><b>مكلارين أرتورا</b><span>McLAREN ARTURA</span></div></div>
<div class="abs c ct">رد علينا باختيارك 👇</div>
'''+sig(140))

# ---------- n2 AR Sun: NYE fireworks guide, REAL photo (replaces n1, owner: "مبينة كتير AI")
page('n2','ar',BASE+'''
.sl{background:#0a0b0f}
.glow{left:-200px;right:-200px;top:-260px;height:900px;background:radial-gradient(ellipse at 50% 40%,rgba(231,197,107,.16) 0,rgba(231,197,107,0) 62%)}
.ph{left:50px;right:50px;top:240px;height:470px;border-radius:34px;background:url(m_cullinan.jpg) 46% 50%/cover no-repeat;box-shadow:0 24px 60px rgba(0,0,0,.6)}
.ey{top:742px;font-size:31px;line-height:1.6}
.hl{top:792px;font-size:72px;font-weight:900;line-height:1.5;color:#fff}
.ls{left:70px;right:70px;top:926px}
.rw{display:flex;align-items:center;gap:30px;padding:9px 0 15px;border-top:1.5px solid rgba(255,255,255,.14);background:none;border-left:0;border-right:0;border-bottom:0;border-radius:0;margin:0;backdrop-filter:none;justify-content:flex-start}
.rw:first-child{border-top:0}
.rw em{flex:none;width:76px;height:76px;border-radius:50%;border:2.5px solid #E7C56B;color:#E7C56B;font-style:normal;font-weight:800;font-size:38px;line-height:1;display:flex;align-items:center;justify-content:center;padding-bottom:10px}
.rw b{display:block;font-size:44px;font-weight:900;line-height:1.5;color:#fff}
.rw span{display:block;font-size:29px;font-weight:600;line-height:1.55;color:#b9bdc9}
.tp{top:1508px;font-size:32px;font-weight:700;line-height:1.6;color:#E7C56B}
''','''
<div class="abs glow"></div>
<div class="abs ph"></div>
<div class="abs c ey">ليلة رأس السنة ٢٠٢٧ في دبي</div>
<div class="abs c hl">وين تشوف الألعاب النارية؟</div>
<div class="abs ls">
<div class="rw"><em>١</em><div><b>برج خليفة</b><span>داون تاون دبي</span></div></div>
<div class="rw"><em>٢</em><div><b>برج العرب</b><span>شوفها ببلاش من شاطئ أم سقيم</span></div></div>
<div class="rw"><em>٣</em><div><b>القرية العالمية</b><span>أكثر من عرض بالليلة</span></div></div>
<div class="rw"><em>٤</em><div><b>السيف</b><span>على خور دبي</span></div></div>
</div>
<div class="abs c tp">تحرّك بدري.. الزحمة تبدأ قبل العرض بساعات</div>
'''+sig())

# ---------- n3 AR Sun: NYE as a Dubai road gantry (owner rejected n1 "too AI" and n2 "plain list"); real G63 photo
ARW='<svg viewBox="0 0 100 100" class="aw" style="transform:rotate(%ddeg)"><path d="M50 6 L88 48 H64 V94 H36 V48 H12 Z" fill="#fff"/></svg>'
def dest(ar,en,rot): return f'<div class="ds">{ARW%rot}<div><b>{ar}</b><i>{en}</i></div></div>'
page('n3','ar',BASE+'''
.bg{background-image:url(m_road27.jpg)}
.tp{left:0;right:0;top:0;height:420px;background:linear-gradient(180deg,rgba(6,8,20,.55),rgba(6,8,20,0))}
.gb{height:640px;background:linear-gradient(0deg,rgba(6,7,11,.96) 0%,rgba(6,7,11,.86) 40%,rgba(6,7,11,0) 100%)}
.tr{left:-10px;right:-10px;top:222px;height:70px;filter:drop-shadow(0 10px 14px rgba(0,0,0,.45))}
.post{top:286px;width:16px;height:520px;background:linear-gradient(90deg,#4a505a,#9aa1ab 45%,#5a606a);box-shadow:0 0 0 1px rgba(0,0,0,.25)}
.pn{border-radius:20px;box-shadow:0 18px 34px rgba(0,0,0,.5),0 2px 0 rgba(255,255,255,.18) inset;overflow:hidden}
.pn:before{content:"";position:absolute;left:9px;top:9px;right:9px;bottom:9px;border:5px solid #fff;border-radius:13px}
.pn:after{content:"";position:absolute;left:0;top:0;right:0;bottom:0;background:linear-gradient(118deg,rgba(255,255,255,.16) 0%,rgba(255,255,255,0) 38%,rgba(0,0,0,.12) 100%)}
.blue{background:linear-gradient(180deg,#1d5fc4 0%,#124a9f 100%)}
.brown{background:linear-gradient(180deg,#8a5426 0%,#6c3f1a 100%)}
.pa{left:402px;top:306px;width:638px;height:226px}
.pb{left:40px;top:306px;width:338px;height:226px}
.pc{left:40px;top:556px;width:1000px;height:262px}
.in{position:absolute;left:0;top:0;right:0;bottom:0;z-index:2;color:#fff}
.aw{display:block;flex:none}
.pa .in{display:flex;align-items:center;justify-content:space-between;padding:0 50px 0 46px;direction:rtl}
.pa .aw{width:128px;height:128px}
.pa b{display:block;font-size:46px;font-weight:800;line-height:1.5;text-align:right}
.pa em{display:block;font-style:normal;font-size:118px;font-weight:900;line-height:1.25;text-align:right;margin-top:-22px}
.pb .tab{position:absolute;left:9px;right:9px;top:9px;height:64px;background:#F7C81E;border-radius:8px 8px 0 0;color:#111;display:flex;align-items:center;justify-content:center;gap:16px;direction:rtl;font-weight:900;font-size:30px;line-height:1;padding-bottom:8px}
.pb .tab i{font-family:Inter;font-style:normal;font-weight:800;font-size:25px;letter-spacing:1px;direction:ltr;padding-top:8px}
.pb .bd{position:absolute;left:0;right:0;top:80px;bottom:0;display:flex;align-items:center;justify-content:space-between;padding:0 34px 6px 30px;direction:rtl}
.pb .aw{width:74px;height:74px}
.pb b{display:block;font-size:34px;font-weight:800;line-height:1.5;text-align:right}
.pb em{display:block;font-style:normal;font-size:60px;font-weight:900;line-height:1.25;text-align:right;margin-top:-10px}
.pc .in{display:flex;direction:rtl;align-items:stretch;padding:9px}
.pc .hd{flex:none;width:292px;display:flex;flex-direction:column;align-items:center;justify-content:center;border-left:5px solid #fff;padding-bottom:6px}
.pc .hd svg{width:96px;height:96px;display:block}
.pc .hd b{display:block;font-size:33px;font-weight:900;line-height:1.5;margin-top:8px}
.pc .hd i{display:block;font-family:Inter;font-style:normal;font-weight:700;font-size:20px;letter-spacing:4px;line-height:1.3;margin-top:6px;direction:ltr}
.pc .gr{flex:1;display:grid;grid-template-columns:1.12fr 1fr;grid-template-rows:1fr 1fr;padding:6px 24px 8px 14px;column-gap:8px}
.ds{display:flex;align-items:center;gap:16px;direction:rtl}
.ds .aw{width:48px;height:48px}
.ds b{display:block;font-size:36px;font-weight:800;line-height:1.5;white-space:nowrap}
.ds i{display:block;font-family:Inter;font-style:normal;font-weight:600;font-size:19px;letter-spacing:2.5px;line-height:1.3;margin-top:4px;direction:ltr;text-align:right;opacity:.92}
.hl{top:1420px;font-size:88px;font-weight:900;line-height:1.5;color:#fff;text-shadow:0 4px 24px rgba(0,0,0,.6)}
.sb{top:1588px;font-size:35px;font-weight:700;line-height:1.6;color:#E7C56B}
.sig{top:1690px}
''','''
<div class="abs bg"></div><div class="abs tp"></div><div class="abs gb"></div>
<div class="abs post" style="left:150px"></div><div class="abs post" style="left:914px"></div>
<svg class="abs tr" viewBox="0 0 1100 70" preserveAspectRatio="none">
<defs><linearGradient id="st" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b3b9c2"/><stop offset=".5" stop-color="#7c838d"/><stop offset="1" stop-color="#4d535c"/></linearGradient>
<pattern id="lt" width="70" height="70" patternUnits="userSpaceOnUse"><path d="M0 62 L35 8 L70 62" fill="none" stroke="#6d747e" stroke-width="5"/><path d="M35 8 V62" stroke="#5d646e" stroke-width="3"/></pattern></defs>
<rect x="0" y="6" width="1100" height="58" fill="url(#lt)"/>
<rect x="0" y="0" width="1100" height="11" fill="url(#st)"/><rect x="0" y="59" width="1100" height="11" fill="url(#st)"/>
</svg>
<div class="abs pn blue pa"><div class="in"><div><b>السنة الجديدة</b><em>٢٠٢٧</em></div>'''+ARW%0+'''</div></div>
<div class="abs pn blue pb"><div class="in"><div class="tab">مخرج ٣١<i>EXIT 31</i></div><div class="bd"><div><b>وداعاً</b><em>٢٠٢٦</em></div>'''+ARW%-45+'''</div></div></div>
<div class="abs pn brown pc"><div class="in">
<div class="hd"><svg viewBox="0 0 100 100"><g stroke="#fff" stroke-width="6.5" stroke-linecap="round" fill="none">
<path d="M50 50 V14 M50 50 L75 25 M50 50 H86 M50 50 L75 75 M50 50 V86 M50 50 L25 75 M50 50 H14 M50 50 L25 25" stroke-dasharray="14 9" stroke-dashoffset="-12"/></g>
<circle cx="50" cy="50" r="5" fill="#fff"/></svg><b>الألعاب النارية</b><i>FIREWORKS</i></div>
<div class="gr">'''+dest('برج خليفة','BURJ KHALIFA',0)+dest('برج العرب','BURJ AL ARAB',-90)+dest('القرية العالمية','GLOBAL VILLAGE',90)+dest('السيف','AL SEEF',45)+'''</div>
</div></div>
<div class="abs c hl">ادخل ٢٠٢٧ صح</div>
<div class="abs c sb">احجز سيارة ليلة رأس السنة من الحين</div>
'''+sig(140))
