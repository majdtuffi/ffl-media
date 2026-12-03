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
random.seed(5)
def bars(n,h):
    return ''.join(f'<i style="display:block;background:#111;width:{random.choice([2,3,3,5,7])}px;margin-right:{random.choice([3,4,5])}px;height:{h}px"></i>' for _ in range(n))
CAR='<svg viewBox="0 0 150 110" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><path d="M22 62l12-30q4-10 15-10h52q11 0 15 10l12 30"/><rect x="14" y="62" width="122" height="28" rx="10"/><circle cx="40" cy="92" r="11"/><circle cx="110" cy="92" r="11"/></svg>'

# s1 LUGGAGE TAG (AR)
page('s1','ar','''
.sl{background:#0C0C0E;color:#F5F5F7}
.h{top:250px;font-size:96px;font-weight:800;line-height:1.35}
.h b{color:#E3B63F}
.strap{left:532px;top:520px;width:16px;height:200px;background:linear-gradient(90deg,#6e4f0c,#C99A20,#6e4f0c);border-radius:8px}
.tg{left:200px;top:640px;width:680px;height:700px;border-radius:70px 70px 40px 40px;background:#F3EFE6;color:#111;transform:rotate(-6deg);box-shadow:0 40px 90px rgba(0,0,0,.6);direction:rtl;padding:150px 64px 0}
.tg .ho{position:absolute;left:50%;top:50px;width:70px;height:70px;margin-left:-35px;border-radius:50%;background:#0C0C0E;border:10px solid #C99A20}
.tg .k{font-size:30px;font-weight:700;color:#857f72}
.tg .v{font-size:52px;font-weight:800;margin:2px 0 18px;border-bottom:3px solid #d9d3c5;padding-bottom:14px}
.tg .v:last-child{border-bottom:0}
.s{top:1480px;font-size:44px;font-weight:700}
.d{top:1565px}.d .dom{font-size:96px;color:#E3B63F}.d .dom small{color:#F5F5F7}
''','''
<div class="abs c h">الشنطة جاهزة<br><b>والسيارة؟</b></div>
<div class="abs strap"></div>
<div class="abs tg"><div class="ho"></div>
<div class="k">الوجهة</div><div class="v">دبي</div>
<div class="k">الاستلام</div><div class="v">المطار أو الفندق</div>
<div class="k">الوديعة</div><div class="v">بدون وديعة تأمين</div>
</div>
<div class="abs c s">احجز سيارتك من الموقع قبل لا توصل</div>
<div class="abs c d">{DOM}</div>
''')

# s2 WIFI CARD (EN)
page('s2','en','''
.sl{background:#F2EEE5;color:#111}
.h{top:270px;font-size:92px;font-weight:800;letter-spacing:-2px;line-height:1.08}
.cd{left:150px;right:150px;top:560px;height:820px;border-radius:30px;background:#0C0C0E;color:#F5F5F7;text-align:center;padding-top:80px;box-shadow:0 40px 80px rgba(0,0,0,.3)}
.cd:before{content:"";position:absolute;inset:22px;border:2px solid rgba(201,154,32,.5);border-radius:18px}
.cd img{width:200px}
.cd svg{display:block;margin:50px auto 30px;width:150px;height:110px}
.cd .k{font-size:28px;font-weight:700;letter-spacing:4px;color:rgba(245,245,247,.55)}
.cd .v{font-size:58px;font-weight:800;margin:8px 0 36px}
.cd .v.g{color:#E3B63F;font-size:84px}
.s{top:1470px;font-size:42px;font-weight:600;color:#3a3a3a}
.s b{color:#111}
''','''
<div class="abs c h">Connect to<br>Dubai.</div>
<div class="abs cd"><img src="logo_t.png">
<svg viewBox="0 0 150 110" fill="none" stroke="#E3B63F" stroke-width="10" stroke-linecap="round"><path d="M10 40a95 95 0 0 1 130 0"/><path d="M33 64a62 62 0 0 1 84 0"/><path d="M56 88a30 30 0 0 1 38 0"/><circle cx="75" cy="104" r="5" fill="#E3B63F"/></svg>
<div class="k">NETWORK</div><div class="v">Dubai Weekend</div>
<div class="k">PASSWORD</div><div class="v g">ffl.ae</div></div>
<div class="abs c s"><b>Book your car online.</b> Free delivery in Dubai.</div>
''')

# s3 VALET TICKET (AR)
page('s3','ar','''
.sl{background:#131315;color:#F5F5F7}
.h{top:250px;font-size:92px;font-weight:800;line-height:1.35}
.h b{color:#E3B63F}
.tk{left:300px;top:560px;width:480px;height:900px;background:#E3B63F;color:#111;transform:rotate(4deg);box-shadow:0 40px 90px rgba(0,0,0,.6);text-align:center;padding-top:60px;direction:rtl}
.tk .ho{position:absolute;left:50%;top:26px;width:34px;height:34px;margin-left:-17px;border-radius:50%;background:#131315}
.tk .a{font-size:36px;font-weight:800;letter-spacing:2px;margin-top:20px}
.tk .n{font-family:Inter;font-weight:800;font-size:200px;line-height:1;margin:20px 0 10px}
.tk .ln{border-top:4px dashed rgba(0,0,0,.45);margin:30px 40px}
.tk .r{font-size:40px;font-weight:800;line-height:1.5}
.tk .r2{font-size:32px;font-weight:700;opacity:.75;margin-top:6px}
.tk .bc{display:flex;justify-content:center;align-items:flex-end;margin-top:40px;direction:ltr}
.s{top:1530px;font-size:44px;font-weight:700}
.d{top:1615px}.d .dom{font-size:92px;color:#E3B63F}.d .dom small{color:#F5F5F7}
''','''
<div class="abs c h">سيارتك جاهزة<br><b>عند الباب</b></div>
<div class="abs tk"><div class="ho"></div><div class="a">تذكرة السيارة</div><div class="n">001</div><div class="ln"></div>
<div class="r">التوصيل لباب الفندق</div><div class="r2">مجاني داخل دبي</div><div class="ln"></div>
<div class="r">بدون وديعة تأمين</div><div class="bc">'''+bars(30,80)+'''</div></div>
<div class="abs c s">احجز سيارتك من الموقع</div>
<div class="abs c d">{DOM}</div>
''')

# s4 HOTEL SERVICE MENU (AR)
page('s4','ar','''
.sl{background:#EFEBE2;color:#111}
.mn{left:130px;right:130px;top:250px;height:1120px;background:#FBF9F4;border:2px solid #d9d3c5;box-shadow:0 30px 70px rgba(0,0,0,.15);text-align:center;padding:90px 70px 0;direction:rtl}
.mn:before{content:"";position:absolute;inset:20px;border:2px solid #C99A20}
.mn .t{font-size:36px;font-weight:700;letter-spacing:6px;color:#A67C12}
.mn .h{font-size:84px;font-weight:800;line-height:1.3;margin-top:14px}
.mn .or{display:flex;align-items:center;gap:20px;margin:36px 0 30px;color:#C99A20}
.mn .or i{flex:1;height:2px;background:#C99A20}
.it{display:flex;align-items:baseline;margin:34px 0;font-size:44px;font-weight:700}
.it i{flex:1;border-bottom:4px dotted #b9b2a2;margin:0 18px;position:relative;top:-8px}
.it b{font-weight:800;color:#A67C12}
.mn .ft{margin-top:70px;font-size:34px;font-weight:600;color:#5c574d}
.d{top:1470px}.d .dom{font-size:100px;color:#111}
''','''
<div class="abs mn"><div class="t">خدمة الغرف</div><div class="h">طلب جديد<br>على القائمة</div>
<div class="or"><i></i>◆<i></i></div>
<div class="it"><span>سيارتك لباب الفندق</span><i></i><b>مجاناً</b></div>
<div class="it"><span>الاستلام بعد الرحلة</span><i></i><b>مجاناً</b></div>
<div class="it"><span>وديعة التأمين</span><i></i><b>بدون</b></div>
<div class="it"><span>السائق</span><i></i><b>حسب رغبتك</b></div>
<div class="ft">التوصيل والاستلام مجاني داخل دبي</div></div>
<div class="abs c d">{DOM}</div>
''')

# s5 DECEMBER CALENDAR (AR)
days=''
start=1  # Dec 1 2026 = Tuesday
lead=2   # Sun,Mon blank (week starts Sunday)
cells=['']*lead+[str(i) for i in range(1,32)]
while len(cells)%7: cells.append('')
for i,ch in enumerate(cells):
    cls=''
    if ch in ('24','25','26','27','28','29','30','31'): cls=' hl'
    days+=f'<div class="dc{cls}">{ch}</div>'
page('s5','ar','''
.sl{background:#0C0C0E;color:#F5F5F7}
.h{top:240px;font-size:88px;font-weight:800;line-height:1.35}
.h b{color:#E3B63F}
.cal{left:110px;right:110px;top:530px;border-radius:40px;background:#F3EFE6;color:#111;padding:44px 40px 50px;box-shadow:0 40px 80px rgba(0,0,0,.55)}
.cal .m{display:flex;justify-content:space-between;align-items:center;direction:rtl;margin-bottom:26px}
.cal .m b{font-size:60px;font-weight:800}
.cal .m span{font-family:Inter;font-size:44px;font-weight:700;color:#857f72}
.wk,.gr{display:grid;grid-template-columns:repeat(7,1fr);direction:rtl;text-align:center}
.wk div{font-size:26px;font-weight:700;color:#857f72;padding-bottom:16px}
.dc{font-family:Inter;font-size:40px;font-weight:700;height:96px;line-height:96px}
.dc.hl{background:#E3B63F;color:#111}
.s{top:1430px;font-size:44px;font-weight:700;line-height:1.5}
.d{top:1560px}.d .dom{font-size:96px;color:#E3B63F}.d .dom small{color:#F5F5F7}
''','''
<div class="abs c h">عطلة ديسمبر<br><b>في دبي؟</b></div>
<div class="abs cal"><div class="m"><b>ديسمبر</b><span>2026</span></div>
<div class="wk"><div>أحد</div><div>اثنين</div><div>ثلاثاء</div><div>أربعاء</div><div>خميس</div><div>جمعة</div><div>سبت</div></div>
<div class="gr">'''+days+'''</div></div>
<div class="abs c s">احجز سيارتك من الحين</div>
<div class="abs c d">{DOM}</div>
''')

# s6 BAGGAGE CLAIM BOARD (AR)
page('s6','ar','''
.sl{background:#0d0d10;color:#F5F5F7}
.h{top:250px;font-size:88px;font-weight:800;line-height:1.35}
.bd{left:80px;right:80px;top:560px;border-radius:24px;background:#16161a;border:3px solid #2c2c33;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.6)}
.bd .top{background:#E3B63F;color:#111;padding:24px 40px;display:flex;justify-content:space-between;align-items:center;direction:rtl}
.bd .top b{font-size:48px;font-weight:800}
.bd .top span{font-family:Inter;font-size:40px;font-weight:800}
.row{display:flex;align-items:center;justify-content:space-between;padding:44px 44px;border-top:2px solid #2c2c33;direction:rtl}
.row .n{font-family:Inter;font-weight:800;font-size:84px;color:#E3B63F;width:120px;text-align:center}
.row .t{flex:1;font-size:54px;font-weight:800;margin:0 30px}
.row .st{font-size:34px;font-weight:800;padding:12px 26px;border-radius:12px;background:#1f3b26;color:#7ee29a}
.row.dim .t{color:rgba(245,245,247,.45)}
.row.dim .st{background:#2a2a30;color:rgba(245,245,247,.55)}
.s{top:1420px;font-size:44px;font-weight:700}
.d{top:1505px}.d .dom{font-size:96px;color:#E3B63F}.d .dom small{color:#F5F5F7}
''','''
<div class="abs c h">بعد ما تستلم شنطتك..</div>
<div class="abs bd"><div class="top"><b>استلام</b><span>DXB</span></div>
<div class="row dim"><div class="n">1</div><div class="t">الجواز</div><div class="st">تم</div></div>
<div class="row dim"><div class="n">2</div><div class="t">الشنطة</div><div class="st">تم</div></div>
<div class="row"><div class="n">3</div><div class="t">سيارتك</div><div class="st">جاهزة</div></div></div>
<div class="abs c s">نوصلها لك للمطار أو الفندق</div>
<div class="abs c d">{DOM}</div>
''')

# s7 ELEVATOR PANEL (AR)
def btn(lbl,txt,on=False):
    return f'<div class="bt{" on" if on else ""}"><span class="b">{lbl}</span><span class="t">{txt}</span></div>'
page('s7','ar','''
.sl{background:#15151a;color:#F5F5F7}
.h{top:250px;font-size:88px;font-weight:800;line-height:1.35}
.h b{color:#E3B63F}
.pn{left:250px;right:250px;top:560px;height:860px;border-radius:30px;background:linear-gradient(135deg,#3a3a40,#1d1d22 50%,#2c2c32);border:2px solid #4a4a52;box-shadow:0 30px 70px rgba(0,0,0,.6);padding:70px 60px}
.bt{display:flex;align-items:center;gap:34px;margin-bottom:46px;direction:rtl}
.bt .b{width:140px;height:140px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#55555c,#26262b);border:5px solid #6a6a72;display:flex;align-items:center;justify-content:center;font-family:Inter;font-weight:800;font-size:54px;color:#c9c9cf}
.bt .t{font-size:44px;font-weight:700;color:rgba(245,245,247,.55)}
.bt.on .b{border-color:#E3B63F;color:#E3B63F;box-shadow:0 0 0 8px rgba(227,182,63,.18)}
.bt.on .t{color:#F5F5F7;font-weight:800}
.s{top:1500px;font-size:44px;font-weight:700}
.d{top:1585px}.d .dom{font-size:96px;color:#E3B63F}.d .dom small{color:#F5F5F7}
''','''
<div class="abs c h">انزل تحت<br><b>سيارتك تنتظرك</b></div>
<div class="abs pn">'''+btn('12','غرفتك')+btn('3','المسبح')+btn('1','المطعم')+btn('G','سيارتك',True)+'''</div>
<div class="abs c s">نوصل سيارتك لباب الفندق</div>
<div class="abs c d">{DOM}</div>
''')

# p1 PASSPORT STAMPS (AR feed)
page('p1','ar','''
.sl{background:#0C0C0E;color:#F5F5F7}
.h{top:110px;font-size:68px;font-weight:800;line-height:1.3;white-space:nowrap}
.h b{color:#E3B63F}
.pp{left:130px;top:300px;width:820px;height:760px;border-radius:24px;background:#EAE3D2;color:#3b2f1a;box-shadow:0 40px 90px rgba(0,0,0,.6);background-image:repeating-linear-gradient(135deg,rgba(166,124,18,.05) 0 2px,transparent 2px 14px)}
.pp .hd{position:absolute;top:34px;left:0;right:0;text-align:center;font-size:28px;font-weight:700;letter-spacing:4px;color:#8a7a55}
.st1{left:90px;top:120px;width:360px;height:250px;border:8px solid #2f5d8a;border-radius:24px;color:#2f5d8a;transform:rotate(-8deg);text-align:center;padding-top:28px;opacity:.9}
.st1 b{display:block;font-size:68px;font-weight:800}
.st1 span{font-family:Inter;font-size:30px;font-weight:800;letter-spacing:3px}
.st2{left:370px;top:360px;width:380px;height:380px;border:9px solid #A67C12;border-radius:50%;color:#A67C12;transform:rotate(10deg);text-align:center;display:flex;flex-direction:column;align-items:center;justify-content:center;outline:3px solid #A67C12;outline-offset:-26px}
.st2 b{font-size:62px;font-weight:800;line-height:1.2}
.st2 i{font-style:normal;font-size:34px;font-weight:800;margin-top:6px}
.st2 .dom{font-size:50px;color:#A67C12;margin-top:10px}
.st2 .dom small{opacity:.8}
.s{top:1110px;font-size:44px;font-weight:700}
.s2{top:1190px;font-size:36px;font-weight:600;color:rgba(245,245,247,.75)}
''','''
<div class="abs c h">ختم الدخول.. <b>وختم السيارة</b></div>
<div class="abs pp"><div class="hd">صفحة التأشيرات</div>
<div class="abs st1"><b>دبي</b><span>ARRIVAL · DXB</span></div>
<div class="abs st2"><b>سيارتك</b><i>جاهزة</i>{DOM}</div></div>
<div class="abs c s">احجزها من الموقع قبل لا توصل</div>
<div class="abs c s2">توصيل للمطار أو الفندق · بدون وديعة تأمين</div>
''',1350)

# p2 POSTCARD (EN feed)
page('p2','en','''
.sl{background:#F2EEE5;color:#111}
.h{top:80px;font-size:92px;font-weight:800;letter-spacing:-2px;line-height:1.05}
.pc{left:70px;top:290px;width:940px;height:620px;background:#FBF9F4;box-shadow:0 30px 70px rgba(0,0,0,.25);transform:rotate(-2.5deg);display:flex;padding:30px}
.pc .im{width:470px;height:100%;object-fit:cover;object-position:38% 65%}
.pc .rt{flex:1;padding:20px 10px 20px 40px;position:relative}
.pc .stp{position:absolute;right:10px;top:10px;width:120px;height:150px;border:4px dashed #A67C12;display:flex;align-items:center;justify-content:center;flex-direction:column;color:#A67C12}
.pc .stp img{width:86px;filter:none}
.pc .msg{margin-top:190px;font-size:40px;font-weight:600;font-style:italic;line-height:1.4;color:#222}
.pc .ln{border-bottom:2px solid #d9d3c5;margin-top:22px}
.pc .sg{font-size:30px;font-weight:700;color:#857f72;margin-top:22px}
.s{top:990px;font-size:44px;font-weight:700}
.d{top:1070px}.d .dom{font-size:110px;color:#111}
.s2{top:1225px;font-size:32px;font-weight:600;color:#5c574d}
''','''
<div class="abs c h">Greetings from Dubai.</div>
<div class="abs pc"><img class="im" src="urus.jpg"><div class="rt"><div class="stp"><img src="logo_t.png"></div>
<div class="msg">Wish you were driving here.</div><div class="ln"></div><div class="ln"></div><div class="sg">— Fast Fleet</div></div></div>
<div class="abs c s">Book your car online</div>
<div class="abs c d">{DOM}</div>
<div class="abs c s2">Free delivery &amp; pickup in Dubai · No security deposit</div>
''',1350)
