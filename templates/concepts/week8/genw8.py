# Batch 30 Dec 2026 - 5 Jan 2027: NEW formats (quiz, timeline, notes app, odometer, greeting, poll,
# numbers, menu, playlist, magazine cover, guess-the-car, out-of-office, reveal, luggage tags).
# Real fleet photos with logo plates. No yellow Urus. Output HTML into f/, rendered by shot7.py
HEAD='''<!doctype html><html lang="{lang}" dir="{dir}"><head><meta charset="utf-8"><style>
@import url(fonts.css);
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#000}
body{font-family:"Inter","Kufi",sans-serif;-webkit-font-smoothing:antialiased}
.sl{position:relative;width:1080px;height:{H}px;overflow:hidden;color:#fff}
.abs{position:absolute}
.c{left:0;right:0;text-align:center}
.dom{font-family:Inter;direction:ltr;unicode-bidi:isolate;display:inline-block;white-space:nowrap;font-weight:800;letter-spacing:-.02em;line-height:1}
.dom small{font-size:.36em;font-weight:600;letter-spacing:0;opacity:.6;margin-right:.12em}
.lat{font-family:Inter;direction:ltr;unicode-bidi:isolate;display:inline-block}
.sig{left:0;right:0;top:1684px;display:flex;align-items:center;justify-content:center;gap:24px;direction:ltr}
.sig img{display:block}
.sig u{display:block;width:2px;height:50px;background:rgba(231,197,107,.75);text-decoration:none}
.sig .dom{font-size:50px;color:#fff}
.gold{color:#E7C56B}
.plex{font-family:Plex;font-weight:600;letter-spacing:7px;padding-left:7px;color:#E7C56B;font-size:26px;line-height:1.4}
{css}
</style></head><body><div class="sl">{body}</div></body></html>'''
DOM='<span class="dom"><small>www.</small>ffl.ae</span>'
SIG='<div class="abs sig"><img src="logo.png" width="140"><u></u>'+DOM+'</div>'
def page(n,lang,css,body,H=1920):
    open('f/'+n+'.html','w').write(HEAD.replace('{lang}',lang).replace('{dir}','rtl' if lang=='ar' else 'ltr').replace('{H}',str(H)).replace('{css}',css).replace('{body}',body))

# Batch 6-12 Jan 2027: CARS FIRST (owner 29 Dec). Every story = big real fleet photo + short headline + 1-3 clean lines.
def hero(n,lang,img,bw,bh,xoff,pt,ph,yoff,ey,hl,body,ct,hls=None,extra=''):
    ar=lang=='ar'
    hl_css=('.hl{top:300px;font-size:%dpx;font-weight:900;line-height:1.5}'%(hls or 92)) if ar else ('.hl{top:304px;font-family:Playfair;font-weight:900;font-size:%dpx;line-height:1.16}'%(hls or 88))
    ey_css='.ey{top:246px;font-size:32px;font-weight:800;line-height:1.6;color:#E7C56B}' if ar else '.ey{top:252px}'
    css='''
.sl{background:#08090d}
.ph{left:0;top:PTpx;width:1080px;height:PHpx;background:url(IMG) XOpx YOpx/BWpx BHpx no-repeat}
.ph:after{content:"";position:absolute;left:0;top:0;right:0;bottom:0;background:linear-gradient(180deg,#08090d 0%,rgba(8,9,13,.55) 9%,rgba(8,9,13,0) 24%,rgba(8,9,13,0) 74%,#08090d 99%)}
EYCSS
HLCSS
.bd{left:70px;right:70px;top:CTpx;text-align:center}
.bd p{font-size:37px;font-weight:700;line-height:1.6;color:#fff}
.bd p.s{font-size:30px;font-weight:500;color:rgba(255,255,255,.72);margin-top:10px}
.chips{display:flex;justify-content:center;gap:16px;flex-wrap:wrap;margin-bottom:26px}
.chips span{display:block;border:2px solid rgba(231,197,107,.8);border-radius:999px;padding:CHP;font-size:31px;font-weight:800;line-height:1.5;background:rgba(10,12,18,.6)}
.sig{top:1696px}
'''+extra
    for k,v in [('PT',pt),('PH',ph),('IMG',img),('XO',xoff),('YO',yoff),('BW',bw),('BH',bh),('EYCSS',ey_css),('HLCSS',hl_css),('CT',ct),('CHP','8px 34px 12px' if ar else '10px 32px')]:
        css=css.replace(k,str(v))
    page(n,lang,css,'<div class="abs ph"></div><div class="abs c ey%s">%s</div><div class="abs c hl">%s</div><div class="abs bd">%s</div>'%('' if ar else ' plex',ey,hl,body)+SIG)

# WED 6
hero('a1','ar','m_rrsport.jpg',1600,1067,-260,400,1067,0,'توصيل سريع','تجيك من ٢٠&nbsp;دقيقة','<p>للفندق أو للمطار.. ومجاناً داخل دبي</p><p class="s">رنج روفر سبورت</p>',1478)
hero('e1','en','m_bentayga_int.jpg',1500,1000,-210,430,1000,0,'BENTLEY BENTAYGA',"It's in the details.",'<p>See every car, inside and out, before you book.</p><p class="s">ffl.ae</p>',1446)
# THU 7
hero('a2','ar','m_vclass.jpg',1350,1012,-108,420,1012,0,'مرسيدس <span class="lat">V-Class</span>','تكفي الكل','<p>العيلة، الشنط، والضيوف.. بسيارة وحدة</p>',1452)
hero('e2','en','m_f8.jpg',1300,812,-136,520,812,0,'FERRARI F8 SPIDER','The view<br>everyone else gets.','<p>Roof down. Sound up.</p><p class="s">Delivered free, anywhere in Dubai.</p>',1350,80)
# FRI 8
hero('a3','ar','m_boxster.jpg',1240,678,-80,560,678,0,'بورش <span class="lat">718</span> بوكستر','شتا دبي.. افتح السقف','<div class="chips"><span>مكشوفة</span><span>مقعدين</span><span>توصيل مجاني</span></div><p>أحلى وقت بالسنة للسيارة المكشوفة</p>',1290,84)
hero('e3','en','m_cayenne.jpg',1250,937,-147,430,937,0,'AIRPORT DELIVERY','Land. Walk out. Drive.','<p>We bring the car to you at DXB. Free.</p><p class="s">Porsche Cayenne Coupé</p>',1390,84)
# SAT 9
hero('a4','ar','m_patrol.jpg',1300,1159,-201,400,1080,-40,'نيسان باترول','٧&nbsp;مقاعد.. وراحة للكل','<p>للعيلة الكبيرة والطلعات الطويلة</p>',1494,88)
hero('e4','en','m_panamera.jpg',1500,998,-195,500,998,0,'PORSCHE PANAMERA','Business trip.<br>Not a boring one.','<p>Four doors. Four seats. Still a Porsche.</p>',1500,84)
# SUN 10
hero('a5','ar','m_wraith.jpg',1150,1150,0,410,1040,-40,'رولز رويس رايث','لمناسبة ما تتكرر','<div class="chips"><span>عرس</span><span>تخرّج</span><span>ذكرى زواج</span></div><p>ادخلها بالسيارة اللي تليق فيها</p>',1440)
page('e5','en','''
.sl{background:#08090d}
.ph{left:0;top:0;width:1080px;height:1920px;background:url(m_corvette.jpg) 50% 100%/1440px 1920px no-repeat}
.ph:after{content:"";position:absolute;left:0;top:0;right:0;bottom:0;background:linear-gradient(180deg,rgba(8,9,13,.8) 0%,rgba(8,9,13,.45) 26%,rgba(8,9,13,0) 44%,rgba(8,9,13,0) 78%,rgba(8,9,13,.92) 92%)}
.ey{top:252px}
.hl{top:304px;font-family:Playfair;font-weight:900;font-size:96px;line-height:1.16}
.chips{left:190px;right:190px;top:452px;display:flex;justify-content:center;gap:14px;flex-wrap:wrap}
.chips span{display:block;border:2px solid rgba(255,255,255,.85);border-radius:999px;padding:9px 30px;font-size:30px;font-weight:800;line-height:1.5;background:rgba(10,12,18,.45)}
.sig{top:1700px}
''','''<div class="abs ph"></div><div class="abs c ey plex">PAY YOUR WAY</div><div class="abs c hl">Card, cash or crypto.</div>
<div class="abs chips"><span>Card</span><span>Apple Pay</span><span>Tabby</span><span>Tamara</span><span>Cash</span><span>Crypto</span></div>'''+SIG)
# MON 11
hero('a6','ar','m_g63desert.jpg',1380,1024,-150,420,1024,0,'احجز وأنت مرتاح','الإلغاء مجاني','<p>لين آخر اليوم اللي قبل الاستلام</p><p class="s">مرسيدس <span class="lat">G63</span></p>',1460,100)
hero('e6','en','m_bentayga.jpg',1700,956,-310,450,956,0,'STAYING A WHILE?','Rent by the month.','<p>Monthly rates available. Ask us on WhatsApp.</p><p class="s">Bentley Bentayga</p>',1420,92)
# TUE 12
hero('a7','ar','m_ghost_int.jpg',1500,1000,-210,430,1000,0,'رولز رويس غوست','من جوّا أحلى','<p>اللي تشوفه بالصورة.. هو اللي يوصلك</p>',1450,100)
hero('e7','en','m_rev.jpg',2000,1125,-470,520,860,-170,'LAMBORGHINI REVUELTO','Some Tuesdays<br>need a V12.','<p>Delivered to your door in Dubai.</p>',1390,88)

# d1: prayer story for the UAE, 2 Jan 2027 (regional attacks; owner request). No car, no CTA, logo only.
page('d1','ar','''
.sl{background:radial-gradient(1100px 1000px at 50% 42%,#14203a 0%,#0a0f1e 55%,#05070d 100%)}
.ln{left:440px;top:520px;width:200px;height:2px;background:linear-gradient(90deg,rgba(231,197,107,0),#E7C56B,rgba(231,197,107,0))}
.l2{top:1256px}
.d1{top:590px;font-family:Amiri;font-weight:700;font-size:118px;line-height:1.7;color:#fff}
.d2{top:1010px;font-family:Amiri;font-weight:400;font-size:62px;line-height:1.8;color:#E7C56B}
.lg{left:0;right:0;top:1640px;display:flex;justify-content:center}
''','''
<div class="abs ln"></div>
<div class="abs c d1">اللهم اجعل هذا البلد<br>آمناً مطمئناً</div>
<div class="abs c d2">واحفظ الإمارات وأهلها<br>وكل من على أرضها</div>
<div class="abs ln l2"></div>
<div class="abs lg"><img src="logo.png" width="170"></div>
''')

# d2: prayer story, light paper style the owner asked for (2 Jan 2027). No state emblem, no flag, no CTA.
page('d2','ar','''
.sl{background:#e8e7e5 url(paper.jpg) center/cover;color:#6a1313}
.lg{left:0;right:0;top:560px;display:flex;justify-content:center}
.v{top:800px;font-family:Amiri;font-weight:700;font-size:86px;line-height:1.9;color:#6a1313}
.ln{left:470px;top:990px;width:140px;height:2px;background:#6a1313;opacity:.45}
.d{top:1030px;font-family:Kufi;font-weight:500;font-size:44px;line-height:2;color:#6a1313}
''','''
<div class="abs lg"><img src="logo.png" width="230"></div>
<div class="abs c v">﴿ رَبِّ اجْعَلْ هَٰذَا الْبَلَدَ آمِنًا ﴾</div>
<div class="abs ln"></div>
<div class="abs c d">اللهم احفظ دولة الإمارات، أمنها<br>وأرضها وأهلها وحدودها، من كل شرٍّ وسوء<br>وأدم عليها نعمة الأمن والأمان</div>
''')
