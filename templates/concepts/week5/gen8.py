# Batch 23–29 Dec 2026: each day one Arabic + one English story (different ideas), + 2 posts
src=open('gen6.py').read()
exec(src[:src.index('# ---------- s1')])   # HEAD, DOM, page()

# ======================= ARABIC =======================

# b1 AR Wed 23: voice note 7:42
bars=''.join(f'<i style="height:{h}px"></i>' for h in [18,34,52,26,60,44,22,70,38,56,30,64,48,20,58,36,72,28,50,40,62,24,46,66,32,54,20,42,60,30])
page('b1','ar','''
.sl{background:#ECE5DD;background-image:radial-gradient(circle at 20% 20%,rgba(255,255,255,.5) 0,transparent 40%)}
.top{left:0;right:0;top:0;height:220px;background:#1F6E5B}
.hdr{right:60px;left:60px;top:248px;display:flex;align-items:center;gap:22px}
.av{width:96px;height:96px;border-radius:50%;background:#c9d6d1;display:flex;align-items:center;justify-content:center;font-family:Lalezar;font-size:56px;color:#1F6E5B;padding-top:6px}
.nm b{display:block;font-size:44px;font-weight:900;line-height:1.5;color:#15241f}
.nm span{display:block;font-size:30px;font-weight:600;color:#5b6b66;line-height:1.6;margin-top:2px}
.msgs{right:60px;left:60px;top:430px}
.b{max-width:760px;border-radius:30px;padding:16px 30px 22px;font-size:42px;font-weight:600;line-height:1.6;margin-bottom:24px;position:relative;box-shadow:0 2px 0 rgba(0,0,0,.06)}
.b small{display:block;font-family:Inter;font-size:24px;color:#7a8a84;text-align:left;margin-top:4px;line-height:1.2}
.me{background:#D9FDD3;margin-right:auto}
.him{background:#fff;margin-left:auto}
.vn{background:#fff;margin-left:auto;width:840px;max-width:840px;padding:26px 30px 20px}
.vr{display:flex;align-items:center;gap:22px;direction:ltr}
.pl{flex:none;width:84px;height:84px;border-radius:50%;background:#1F6E5B;display:flex;align-items:center;justify-content:center}
.wv{flex:1;display:flex;align-items:center;gap:7px;height:80px}
.wv i{flex:1;background:#8fb5aa;border-radius:4px}
.wv i:nth-child(-n+4){background:#1F6E5B}
.tm{font-family:Inter;font-weight:800;font-size:34px;color:#1F6E5B}
.cap{left:60px;right:60px;top:1070px;text-align:center}
.cap b{display:inline-block;background:#15241f;color:#fff;font-family:Lalezar;font-weight:400;font-size:78px;line-height:1.45;padding:6px 40px 14px;border-radius:22px;transform:rotate(-2deg)}
.cap p{font-family:Lalezar;font-size:150px;line-height:1.35;margin-top:30px;color:#1F6E5B}
.s{top:1540px;font-size:40px;font-weight:800;color:#15241f;line-height:1.6}
.d{top:1630px}.d .dom{font-size:66px;color:#15241f}
''','''
<div class="abs top"></div>
<div class="abs hdr"><div class="av">م</div><div class="nm"><b>مشعل</b><span>متصل الآن</span></div></div>
<div class="abs msgs">
<div class="b me">وينك؟ السيارة تحت من ربع ساعة<small>9:41</small></div>
<div class="b vn"><div class="vr"><div class="pl"><svg width="34" height="38" viewBox="0 0 34 38"><path d="M4 3 L31 19 L4 35 Z" fill="#fff"/></svg></div><div class="wv">'''+bars+'''</div><div class="tm">7:42</div></div><small>9:43</small></div>
<div class="b me">ما عندي وقت أسمع سبع دقايق.. وش قلت؟<small>9:44</small></div>
</div>
<div class="abs cap"><b>محتوى الفويس:</b><p>"أنا تحت"</p></div>
<div class="abs c s">منشن صاحب الفويسات الطويلة</div>
<div class="abs c d">{DOM}</div>
''')

# b2 AR Thu 24: kashta checklist
def ck(t,ok=True,note=''):
    m='<i class="ok">✓</i>' if ok else '<i class="no">✗</i>'
    n=f'<em>{note}</em>' if note else ''
    return f'<div class="rw">{m}<span>{t}{n}</span></div>'
page('b2','ar','''
.sl{background:#1b1430;background-image:radial-gradient(circle at 50% 110%,#ff8a3d 0,#c2412b 18%,#3a1d3e 45%,#1b1430 70%)}
.st{position:absolute;width:6px;height:6px;border-radius:50%;background:#fff;opacity:.8}
.pp{left:90px;top:250px;width:900px;background:#FDF6E6;color:#2a1c10;border-radius:16px;transform:rotate(-1.2deg);box-shadow:0 30px 50px rgba(0,0,0,.45);padding:40px 60px 46px}
.pp:before{content:"";position:absolute;top:-22px;left:380px;width:140px;height:44px;background:#9c8b6e;border-radius:10px}
.t{font-family:Lalezar;font-size:118px;line-height:1.3;text-align:center;color:#c2412b}
.sb{text-align:center;font-size:32px;font-weight:700;color:#7a6a55;line-height:1.6;margin-bottom:18px}
.rw{display:flex;align-items:center;gap:26px;border-bottom:3px dashed #d9c9a8;padding:12px 0 16px}
.rw i{flex:none;width:62px;height:62px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-style:normal;font-family:Inter;font-weight:900;font-size:44px;line-height:1}
.rw i.ok{background:#2f7d4f;color:#fff}
.rw i.no{background:#c2412b;color:#fff}
.rw span{font-size:42px;font-weight:700;line-height:1.6}
.rw em{display:block;font-style:normal;font-size:30px;font-weight:600;color:#8a7a62;line-height:1.6;margin-top:2px}
.s{top:1600px;color:#fff;font-size:42px;font-weight:800;line-height:1.6}
.d{top:1690px}.d .dom{font-size:64px;color:#fff}
''','''
<div class="abs pp">
<div class="t">أغراض الكشتة</div>
<div class="sb">الشتا وصل.. جهّز نفسك</div>
'''+ck('حطب')+ck('دلّة وكرك')+ck('بطانيات')+ck('سماعة وبلاي لست')+ck('ديفندر',True,'(لازم ٤×٤.. الرمل ما يرحم)')+ck('واحد يقول "نرجع بدري"',False,'(ما له مكان معنا)')+'''
</div>
<div class="abs c s">طرّشها للي بيجيب الحطب</div>
<div class="abs c d">{DOM}</div>
''')

# b3 AR Fri 25: passenger rating card
def rt(t,n,note):
    stars=''.join(f'<i class="{"on" if i<n else ""}">★</i>' for i in range(5))
    return f'<div class="rw"><div class="lb"><b>{t}</b><span>{note}</span></div><div class="sr">{stars}</div></div>'
page('b3','ar','''
.sl{background:#0F2B46;background-image:radial-gradient(circle at 80% 10%,#1d4a74 0,#0F2B46 55%)}
.k{top:240px;font-size:34px;font-weight:800;color:#9ec3e6;line-height:1.6}
.h{top:296px;font-family:Lalezar;font-size:116px;line-height:1.3;color:#fff}
.cd{left:70px;right:70px;top:500px;background:#fff;border-radius:40px;padding:30px 46px 26px;box-shadow:0 30px 50px rgba(0,0,0,.35)}
.pf{display:flex;align-items:center;gap:26px;border-bottom:3px solid #e8edf2;padding-bottom:22px;margin-bottom:8px}
.pf .av{width:110px;height:110px;border-radius:50%;background:#FFC93C;display:flex;align-items:center;justify-content:center;font-family:Lalezar;font-size:62px;color:#0F2B46;padding-top:8px}
.pf b{display:block;font-size:48px;font-weight:900;color:#0F2B46;line-height:1.5}
.pf span{display:block;font-size:30px;font-weight:700;color:#6a7d90;line-height:1.6}
.rw{display:flex;align-items:center;justify-content:space-between;gap:20px;padding:14px 0 16px;border-bottom:2px solid #f0f3f6}
.rw:last-child{border-bottom:0}
.lb b{display:block;font-size:40px;font-weight:800;color:#0F2B46;line-height:1.55}
.lb span{display:block;font-size:28px;font-weight:600;color:#7d8fa1;line-height:1.6}
.sr{flex:none;direction:ltr;display:flex;gap:4px}
.sr i{font-style:normal;font-size:46px;line-height:1;color:#dde3ea}
.sr i.on{color:#FFB400}
.tt{left:70px;right:70px;top:1450px;display:flex;align-items:center;justify-content:space-between;background:#FFC93C;border-radius:30px;padding:20px 40px 26px;color:#0F2B46}
.tt b{font-size:44px;font-weight:900;line-height:1.5}
.tt span{font-family:Inter;font-weight:900;font-size:66px;direction:ltr}
.s{top:1600px;color:#fff;font-size:40px;font-weight:800;line-height:1.6}
.d{top:1686px}.d .dom{font-size:62px;color:#fff}
''','''
<div class="abs c k">تطبيق تقييم الربع</div>
<div class="abs c h">قيّم الراكب</div>
<div class="abs cd">
<div class="pf"><div class="av">ف</div><div><b>فهد</b><span>راكب أمامي منذ ٢٠١٩</span></div></div>
'''+rt('اختيار الأغاني',5,'ذوقه عالي')+rt('التصوير',5,'يطلّعك أحلى من الحقيقة')+rt('الالتزام بالوقت',2,'"خمس دقايق" = ساعة')+rt('دفع البترول',1,'دايماً "نسيت البوك"')+'''
</div>
<div class="abs tt"><b>التقييم النهائي</b><span>3.2</span></div>
<div class="abs c s">منشن الراكب اللي يستاهل نجمة وحدة</div>
<div class="abs c d">{DOM}</div>
''')

# b4 AR Sat 26: certificate
page('b4','ar','''
.sl{background:#123524;background-image:radial-gradient(circle at 50% 30%,#1c4d35 0,#123524 60%,#0b2418 100%)}
.ce{left:70px;top:250px;width:940px;height:1300px;background:#FBF7EC;border-radius:6px;box-shadow:0 30px 50px rgba(0,0,0,.45);padding:34px}
.in{position:relative;width:100%;height:100%;border:6px double #B8860B;padding:50px 50px 0;text-align:center;color:#1d1d1d}
.co{position:absolute;width:70px;height:70px;border:5px solid #B8860B}
.co.a{top:14px;right:14px;border-left:0;border-bottom:0}.co.b{top:14px;left:14px;border-right:0;border-bottom:0}.co.c{bottom:14px;right:14px;border-left:0;border-top:0}.co.d{bottom:14px;left:14px;border-right:0;border-top:0}
.t1{font-family:Ruqaa;font-weight:700;font-size:118px;line-height:1.4;color:#123524}
.t2{font-size:34px;font-weight:700;color:#7a6a45;line-height:1.7;margin-top:6px}
.nm{font-family:Ruqaa;font-weight:700;font-size:96px;line-height:1.45;color:#B8860B;border-bottom:3px solid #1d1d1d;display:inline-block;padding:0 40px;margin-top:20px}
.t3{font-size:38px;font-weight:600;line-height:1.75;margin-top:34px}
.t3 b{display:block;font-size:52px;font-weight:900;line-height:1.6;margin-top:10px;color:#123524}
.t4{font-size:30px;font-weight:600;color:#6b6457;line-height:1.7;margin-top:26px}
.seal{position:absolute;left:70px;bottom:70px;width:220px;height:220px;border-radius:50%;background:radial-gradient(circle,#d9ab2f 0,#B8860B 60%,#8a6510 100%);display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;box-shadow:0 6px 14px rgba(0,0,0,.25)}
.seal:before{content:"";position:absolute;inset:12px;border:3px dashed rgba(255,255,255,.7);border-radius:50%}
.seal span{font-size:28px;font-weight:800;line-height:1.5}
.seal .dom{font-size:44px;color:#fff;margin-top:2px}
.sg{position:absolute;right:90px;bottom:90px;text-align:center;font-size:28px;font-weight:700;color:#6b6457;line-height:1.6}
.sg svg{display:block;margin:0 auto 6px}
.s{top:1640px;color:#fff;font-size:42px;font-weight:800;line-height:1.6}
''','''
<div class="abs ce"><div class="in">
<i class="co a"></i><i class="co b"></i><i class="co c"></i><i class="co d"></i>
<div class="t1">شهادة تقدير</div>
<div class="t2">تُمنح هذه الشهادة إلى</div>
<div class="nm">ربيعنا العزيز</div>
<div class="t3">تقديراً لإنجازه التاريخي في<b>أطول "خمس دقايق" في تاريخ القروب</b></div>
<div class="t4">المدة المسجّلة: ساعة وأربعين دقيقة<br>وما زال يقول "قريب"</div>
<div class="seal"><span>معتمدة من</span>{DOM}</div>
<div class="sg"><svg width="240" height="90" viewBox="0 0 240 90"><path d="M10 60 C40 10 60 80 90 40 C110 15 120 75 150 45 C170 25 180 65 230 30" fill="none" stroke="#1a3fa8" stroke-width="5" stroke-linecap="round"/></svg>لجنة الربع</div>
</div></div>
<div class="abs c s">طرّشها للي يستاهلها</div>
''')

# b5 AR Sun 27: patience gauge
import math
ticks=''
for i in range(11):
    a=math.radians(180-18*i)
    x1,y1=540+330*math.cos(a),830-330*math.sin(a)
    x2,y2=540+290*math.cos(a),830-290*math.sin(a)
    ticks+=f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'
na=math.radians(180-168)
nx,ny=540+270*math.cos(na),830-270*math.sin(na)
page('b5','ar','''
.sl{background:#0b0b0d;background-image:radial-gradient(circle at 50% 36%,#22232a 0,#0b0b0d 60%);color:#fff}
.k{top:236px;font-size:34px;font-weight:800;color:#9aa0ad;line-height:1.6}
.h{top:292px;font-family:Lalezar;font-size:120px;line-height:1.3}
svg.g{position:absolute;left:0;top:0}
.lb{font-size:34px;font-weight:800;line-height:1.5}
.l1{left:150px;top:880px;color:#3ddc84}.l2{right:150px;top:880px;color:#ff4d4d}
.l3{left:0;right:0;top:470px;text-align:center;color:#ffd23f}
.rd{left:0;right:0;top:760px;text-align:center}
.rd b{display:block;font-family:Inter;font-weight:900;font-size:120px;line-height:1;color:#ff4d4d;direction:ltr}
.rd span{display:block;font-size:34px;font-weight:700;color:#9aa0ad;line-height:1.6;margin-top:14px}
.rs{left:80px;right:80px;top:1010px}
.rw{display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #2a2b33;padding:16px 0 20px;font-size:40px;font-weight:700;line-height:1.6}
.rw b{font-family:Inter;font-weight:900;direction:ltr;font-size:38px}
.rw:nth-child(1) b{color:#3ddc84}.rw:nth-child(2) b{color:#ffd23f}.rw:nth-child(3) b{color:#ff9f43}.rw:nth-child(4) b{color:#ff4d4d}
.s{top:1580px;font-size:40px;font-weight:800;line-height:1.6}
.d{top:1670px}.d .dom{font-size:64px;color:#fff}
''','''
<div class="abs c k">لوحة القيادة</div>
<div class="abs c h">عدّاد الصبر</div>
<svg class="g" width="1080" height="1000" viewBox="0 0 1080 1000">
<defs><linearGradient id="gr" x1="0" x2="1"><stop offset="0" stop-color="#3ddc84"/><stop offset=".5" stop-color="#ffd23f"/><stop offset="1" stop-color="#ff4d4d"/></linearGradient></defs>
<path d="M190 830 A350 350 0 0 1 890 830" fill="none" stroke="#24252c" stroke-width="56" stroke-linecap="round"/>
<path d="M190 830 A350 350 0 0 1 890 830" fill="none" stroke="url(#gr)" stroke-width="40" stroke-linecap="round"/>
'''+ticks+f'''
<line x1="540" y1="830" x2="{nx:.0f}" y2="{ny:.0f}" stroke="#fff" stroke-width="14" stroke-linecap="round"/>
<circle cx="540" cy="830" r="34" fill="#fff"/><circle cx="540" cy="830" r="14" fill="#0b0b0d"/>
</svg>
<div class="abs lb l1">هادي</div><div class="abs lb l2">انفجار</div>
<div class="abs rs">
<div class="rw"><span>الربع قالوا "نازلين"</span><b>5%</b></div>
<div class="rw"><span>عشر دقايق ومحّد نزل</span><b>40%</b></div>
<div class="rw"><span>"لحظة بس ألبس"</span><b>75%</b></div>
<div class="rw"><span>"نسيت المحفظة، اطلع لي"</span><b>99%</b></div>
</div>
<div class="abs c s">السيارة جاهزة.. المشكلة في الربع</div>
<div class="abs c d">{DOM}</div>
''')

# b6 AR Mon 28: the car's diary
page('b6','ar','''
.sl{background:#5a3a24;background-image:repeating-linear-gradient(0deg,rgba(0,0,0,.05) 0 2px,transparent 2px 9px),radial-gradient(circle at 50% 40%,#7a5034 0,#5a3a24 70%)}
.bk{left:90px;top:240px;width:900px;height:1340px;background:#FFFBF0;border-radius:8px 24px 24px 8px;box-shadow:0 30px 50px rgba(0,0,0,.5),inset -14px 0 0 #efe5cc;transform:rotate(1deg);background-image:repeating-linear-gradient(#FFFBF0 0 92px,#c9d8ea 92px 94px);background-position:0 230px}
.bk:before{content:"";position:absolute;right:110px;top:0;bottom:0;width:3px;background:#e8a0a0}
.hd{position:absolute;right:140px;left:50px;top:50px}
.hd b{display:block;font-family:Ruqaa;font-weight:700;font-size:92px;line-height:1.35;color:#5a3a24}
.hd span{display:block;font-size:30px;font-weight:700;color:#9a8a70;line-height:1.6;margin-top:4px}
.tx{position:absolute;right:140px;left:50px;top:300px;font-family:Ruqaa;font-weight:700;font-size:50px;line-height:94px;color:#1a3fa8}
.ps{position:absolute;left:60px;bottom:60px;transform:rotate(-4deg);background:#FFE58A;padding:16px 30px 24px;font-family:Ruqaa;font-weight:700;font-size:40px;line-height:1.6;color:#2a1c10;box-shadow:0 6px 12px rgba(0,0,0,.18)}
.s{top:1640px;color:#fff;font-size:42px;font-weight:800;line-height:1.6}
.d{top:1724px}.d .dom{font-size:60px;color:#fff}
''','''
<div class="abs bk">
<div class="hd"><b>مذكّرات رنج</b><span>الإثنين · موقف الفندق</span></div>
<div class="tx">عزيزتي المذكّرات..<br>اليوم ركبوا عندي أربعة.<br>كل واحد يبي يختار الأغاني.<br>واحد صوّرني ٤٠ صورة.<br>وواحد نام من أول دوّار.<br>رحنا العشا بالطريق الطويل..<br>ورجعنا بالأطول.<br>تعبت.. بس انبسطت.</div>
<div class="ps">بكرة عندي سيّاح من لندن</div>
</div>
<div class="abs c s">لو سيارتك تكتب.. وش بتقول عنك؟</div>
<div class="abs c d">{DOM}</div>
''')

# b7 AR Tue 29: map route
page('b7','ar','''
.sl{background:#F2EEE6;color:#1d1d1d}
.k{top:236px;font-size:34px;font-weight:800;color:#8a8375;line-height:1.6}
.h{top:290px;font-family:Lalezar;font-size:112px;line-height:1.3}
.mp{left:60px;top:500px;width:960px;height:1000px;border-radius:40px;overflow:hidden;background:#e4ecd9;box-shadow:0 20px 40px rgba(0,0,0,.12)}
.mp svg{position:absolute;left:0;top:0}
.pin{position:absolute;display:flex;flex-direction:column;align-items:center;font-size:30px;font-weight:800;line-height:1.5}
.pin i{width:44px;height:44px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);margin-bottom:10px}
.lab{position:absolute;background:#fff;border-radius:16px;padding:6px 18px 10px;font-size:28px;font-weight:700;line-height:1.5;box-shadow:0 4px 10px rgba(0,0,0,.12)}
.lg{left:60px;right:60px;top:1530px;display:flex;justify-content:center;gap:50px;font-size:34px;font-weight:800;line-height:1.6}
.lg span{display:flex;align-items:center;gap:14px}
.lg i{width:60px;height:12px;border-radius:6px}
.d{top:1650px}.d .dom{font-size:66px;color:#1d1d1d}
''','''
<div class="abs c k">تطبيق الخرائط</div>
<div class="abs c h">الطريق للبيت</div>
<div class="abs mp">
<svg width="960" height="1000" viewBox="0 0 960 1000">
<rect width="960" height="1000" fill="#e4ecd9"/>
<path d="M0 640 C200 600 300 700 520 660 S860 560 960 600 L960 1000 L0 1000Z" fill="#b9dcf0"/>
<g stroke="#fff" stroke-width="26" fill="none"><path d="M0 300 H960"/><path d="M300 0 V1000"/><path d="M680 0 V560"/><path d="M0 520 C300 500 600 540 960 470"/></g>
<path d="M180 160 L790 860" stroke="#9aa0ad" stroke-width="12" stroke-dasharray="4 22" stroke-linecap="round" fill="none"/>
<path d="M180 160 C60 300 260 420 420 330 C600 230 820 260 760 420 C700 580 420 520 360 640 C300 760 520 900 600 780 C680 660 900 700 860 820 C840 880 800 880 790 860" stroke="#E0452E" stroke-width="14" stroke-linecap="round" fill="none"/>
<circle cx="180" cy="160" r="26" fill="#1d1d1d"/><circle cx="790" cy="860" r="26" fill="#2f7d4f"/>
</svg>
<div class="lab" style="left:220px;top:90px">البداية: المطعم</div>
<div class="lab" style="left:600px;top:910px">البيت</div>
<div class="lab" style="left:470px;top:200px">محل الكرك</div>
<div class="lab" style="left:80px;top:580px">الكورنيش</div>
<div class="lab" style="left:560px;top:640px">"لفّة أخيرة"</div>
</div>
<div class="abs lg"><span><i style="background:#9aa0ad"></i>حسب الخرائط: ١٠ دقايق</span><span><i style="background:#E0452E"></i>حسب السايق: ساعة</span></div>
<div class="abs c d">{DOM}</div>
''')

# ======================= ENGLISH =======================

# f1 EN Wed 23: letter to Santa
page('f1','en','''
.sl{background:#7A1B1B;background-image:radial-gradient(circle at 50% 20%,#a52a2a 0,#7A1B1B 55%,#4e0f0f 100%)}
.sn{position:absolute;border-radius:50%;background:#fff;opacity:.75}
.lt{left:110px;top:260px;width:860px;height:1250px;background:#FFFDF6;transform:rotate(-1.5deg);box-shadow:0 30px 50px rgba(0,0,0,.45);padding:70px 70px 0;background-image:repeating-linear-gradient(#FFFDF6 0 86px,#d8e2f0 86px 88px);background-position:0 40px}
.lt p{font-family:Caveat;font-weight:700;font-size:64px;line-height:86px;color:#1a3fa8}
.lt p.dr{font-size:76px}
.lt s{text-decoration:none;position:relative;color:#7e8fbf}
.lt s:after{content:"";position:absolute;left:-6px;right:-6px;top:52%;height:6px;background:#D4261C;border-radius:3px;transform:rotate(-3deg)}
.ps{position:absolute;right:60px;bottom:60px;transform:rotate(3deg);font-family:Caveat;font-weight:700;font-size:54px;line-height:1.1;color:#D4261C}
.lt .dom{position:absolute;left:70px;bottom:52px;font-size:46px;color:#1d1d1d}
.s{top:1600px;color:#fff;font-size:42px;font-weight:800}
''','''
<div class="abs lt">
<p class="dr">Dear Santa,</p>
<p>I've been very good this year.</p>
<p>I don't want <s>socks</s>.</p>
<p>I don't want <s>a jumper</s>.</p>
<p>I want a G-Class for the weekend.</p>
<p>In Dubai. With the long way home.</p>
<p>Thank you,</p>
<p>Me</p>
<div class="ps">P.S. No chimney needed.<br>They deliver.</div>
{DOM}
</div>
<div class="abs c s">Send this to your Santa.</div>
''')

# f2 EN Thu 24: holiday packing list
def pk(t,ok=True,note=''):
    m='<i class="ok">✓</i>' if ok else '<i class="no">✗</i>'
    n=f'<em>{note}</em>' if note else ''
    return f'<div class="rw">{m}<span>{t}{n}</span></div>'
page('f2','en','''
.sl{background:#3FA7D6;background-image:radial-gradient(circle at 80% 10%,#7fd0f0 0,#3FA7D6 50%,#2a7fb0 100%)}
.cs{left:110px;top:250px;width:860px;height:1300px;background:#F4B942;border-radius:60px;box-shadow:0 30px 50px rgba(0,0,0,.3)}
.cs:before{content:"";position:absolute;left:300px;top:-60px;width:260px;height:90px;border:20px solid #c8902a;border-bottom:0;border-radius:40px 40px 0 0}
.tg{position:absolute;right:-30px;top:80px;width:220px;height:110px;background:#fff;border-radius:16px;transform:rotate(12deg);display:flex;align-items:center;justify-content:center;font-family:Plex;font-weight:600;font-size:38px;color:#1d1d1d;box-shadow:0 6px 12px rgba(0,0,0,.2)}
.pp{position:absolute;left:50px;right:50px;top:150px;background:#fff;border-radius:24px;padding:36px 44px 30px;color:#1d1d1d}
.pp h2{font-size:64px;font-weight:900;letter-spacing:-2px;line-height:1.05}
.pp .sb{font-size:30px;font-weight:600;color:#7a8087;margin:10px 0 16px}
.rw{display:flex;align-items:center;gap:24px;border-bottom:2px solid #eef1f4;padding:16px 0}
.rw i{flex:none;width:56px;height:56px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:900;font-size:38px;line-height:1}
.rw i.ok{background:#2f7d4f;color:#fff}.rw i.no{background:#E0452E;color:#fff}
.rw span{font-size:40px;font-weight:700;line-height:1.2;letter-spacing:-.5px}
.rw em{display:block;font-style:normal;font-size:28px;font-weight:600;color:#7a8087;margin-top:6px}
.s{top:1620px;color:#fff;font-size:42px;font-weight:800}
.d{top:1690px}.d .dom{font-size:66px;color:#fff}
''','''
<div class="abs cs"><div class="tg">DXB</div>
<div class="pp"><h2>Dubai packing list</h2><div class="sb">Christmas edition</div>
'''+pk('Sunglasses')+pk('Sunscreen (in December)')+pk('Out-of-office reply')+pk('Seven outfits for four days')+pk('A Christmas jumper',False,"It's 26°C.")+pk('A car',False,"Don't pack it. It gets delivered.")+'''
</div></div>
<div class="abs c s">Tag who's coming with you.</div>
<div class="abs c d">{DOM}</div>
''')

# f3 EN Fri 25: 12 days of Christmas in Dubai
D=[('12','brunch invites'),('11','shopping bags'),('10','mall selfies'),('9','“where are we?”s'),('8','karak stops'),('7','beach plans (cancelled)'),('6','desert photos'),('5','golden sunsets'),('4','friends in the back'),('3','wrong turns (on purpose)'),('2','playlists'),('1','car waiting at the hotel')]
rows=''.join(f'<div class="rw{" last" if n=="1" else ""}"><b>{n}</b><span>{t}</span></div>' for n,t in D)
page('f3','en','''
.sl{background:#0E3B2E;background-image:radial-gradient(circle at 50% 0%,#1d6b52 0,#0E3B2E 55%,#082619 100%);color:#fff}
.k{top:236px;font-family:Plex;font-weight:600;font-size:28px;letter-spacing:8px;color:#d9b45a}
.h{top:282px;font-family:Playfair;font-weight:900;font-size:76px;line-height:1.08;letter-spacing:-1px}
.h i{font-weight:700;color:#d9b45a}
.ls{left:120px;right:120px;top:600px}
.rw{display:flex;align-items:baseline;gap:30px;border-bottom:1px solid rgba(217,180,90,.3);padding:10px 0 12px}
.rw b{flex:none;width:90px;text-align:right;font-family:Playfair;font-weight:900;font-size:56px;line-height:1;color:#d9b45a}
.rw span{font-family:Playfair;font-size:44px;line-height:1.1}
.rw.last{border:0;margin-top:10px;background:#d9b45a;color:#0E3B2E;border-radius:22px;padding:18px 26px 20px}
.rw.last b{color:#0E3B2E}
.rw.last span{font-weight:900;font-style:italic}
.d{top:1660px}.d .dom{font-size:66px;color:#fff}.d .dom small{color:#d9b45a;opacity:1}
''','''
<div class="abs c k">MERRY CHRISTMAS FROM DUBAI</div>
<div class="abs c h">On the 12th day<br>of Christmas, <i>Dubai</i><br><i>gave to me…</i></div>
<div class="abs ls">'''+rows+'''</div>
<div class="abs c d">{DOM}</div>
''')

# f4 EN Sat 26: local words for tourists
def wd(w,p,m):
    return f'<div class="wd"><div class="w"><b>{w}</b><span>{p}</span></div><p>{m}</p></div>'
page('f4','en','''
.sl{background:#FFF4E0;color:#1d1d1d}
.k{left:80px;top:240px;font-family:Plex;font-weight:600;font-size:28px;letter-spacing:6px;color:#C8553D}
.h{left:76px;top:284px;font-size:96px;font-weight:900;letter-spacing:-4px;line-height:1}
.h i{font-style:normal;color:#C8553D}
.ls{left:80px;right:80px;top:530px}
.wd{background:#fff;border-radius:30px;padding:26px 34px 30px;margin-bottom:26px;box-shadow:0 8px 0 #f0dcbc}
.w{display:flex;align-items:baseline;justify-content:space-between;gap:20px}
.w b{font-size:62px;font-weight:900;letter-spacing:-2px;line-height:1.05}
.w span{font-family:Kufi;font-weight:700;font-size:40px;color:#C8553D;line-height:1.3}
.wd p{font-size:34px;font-weight:600;line-height:1.3;color:#4a4a4a;margin-top:10px;letter-spacing:-.3px}
.d{top:1680px}.d .dom{font-size:66px;color:#1d1d1d}
''','''
<div class="abs k">DUBAI 101</div>
<div class="abs h">Words you'll<br><i>hear this week</i></div>
<div class="abs ls">
'''+wd('Yalla','يلا','Let\'s go. Said five times before anyone actually moves.')+wd('Khalas','خلاص','Done. Finished. Also: “stop talking about the beach, we\'re driving.”')+wd('Habibi','حبيبي','My friend. Applies to anyone who lets you pick the music.')+wd('Shway shway','شوي شوي','Slowly. As in the slow, scenic way home.')+'''
</div>
<div class="abs c d">{DOM}</div>
''')

# f5 EN Sun 27: NYE countdown
page('f5','en','''
.sl{background:#07070b;background-image:radial-gradient(circle at 50% 30%,#1f1a3a 0,#07070b 60%);color:#fff}
.fw{position:absolute;border-radius:50%}
.k{top:250px;font-family:Plex;font-weight:600;font-size:30px;letter-spacing:8px;color:#b9a7ff}
.box{left:90px;right:90px;border-radius:40px;padding:34px 40px 40px;text-align:center}
.b1{top:330px;background:rgba(255,255,255,.06);border:3px solid rgba(255,255,255,.18)}
.b2{top:820px;background:#FFD23F;color:#07070b}
.box span{display:block;font-size:40px;font-weight:800;letter-spacing:-.5px;line-height:1.2}
.box b{display:block;font-size:250px;font-weight:900;letter-spacing:-10px;line-height:1;margin-top:10px}
.eq{top:1300px;font-size:54px;font-weight:900;letter-spacing:-1.5px;line-height:1.15}
.eq i{font-style:normal;color:#FFD23F}
.d{top:1600px}.d .dom{font-size:70px;color:#fff}
''','''
<div class="fw" style="left:-80px;top:120px;width:300px;height:300px;background:radial-gradient(circle,rgba(255,92,138,.6) 0,transparent 65%)"></div>
<div class="fw" style="right:-60px;top:1050px;width:360px;height:360px;background:radial-gradient(circle,rgba(91,140,255,.55) 0,transparent 65%)"></div>
<div class="abs c k">COUNTDOWN</div>
<div class="abs box b1"><span>Days until 2027</span><b>4</b></div>
<div class="abs box b2"><span>Days left of your Dubai holiday</span><b>4</b></div>
<div class="abs c eq">Same number.<br><i>Use them wisely.</i></div>
<div class="abs c d">{DOM}</div>
''')

# f6 EN Mon 28: terms & conditions
page('f6','en','''
.sl{background:#E7E9EE;color:#1d1d1d}
.dc{left:80px;right:80px;top:250px;height:1200px;background:#fff;border-radius:20px;box-shadow:0 20px 40px rgba(0,0,0,.12);padding:56px 60px}
.dc h2{font-family:Playfair;font-weight:900;font-size:64px;line-height:1.1;letter-spacing:-1px}
.dc .sb{font-family:Plex;font-size:26px;color:#7a8087;margin-top:12px;letter-spacing:1px}
.dc ol{margin-top:34px;padding-left:0;list-style:none;counter-reset:n}
.dc li{counter-increment:n;position:relative;padding-left:70px;font-family:Playfair;font-size:36px;line-height:1.38;margin-bottom:26px}
.dc li:before{content:counter(n) ".";position:absolute;left:0;top:0;font-family:Plex;font-weight:600;font-size:32px;color:#7a8087}
.dc li small{display:block;font-family:Plex;font-size:22px;color:#9aa0a8;line-height:1.4;margin-top:6px}
.ag{position:absolute;left:60px;right:60px;bottom:56px;display:flex;align-items:center;gap:24px;border-top:2px solid #eef0f3;padding-top:30px}
.ag i{flex:none;width:64px;height:64px;border-radius:14px;background:#2f6fed;display:flex;align-items:center;justify-content:center;color:#fff;font-style:normal;font-weight:900;font-size:44px}
.ag span{font-size:36px;font-weight:800;letter-spacing:-.5px}
.d{top:1520px}.d .dom{font-size:66px;color:#1d1d1d}
''','''
<div class="abs dc">
<h2>Terms &amp; Conditions</h2>
<div class="sb">OF YOUR DUBAI HOLIDAY · PLEASE READ CAREFULLY</div>
<ol>
<li>By opening this story, you agree to take the long way home at least once.</li>
<li>The passenger chooses the music. The driver may complain, but not change it.</li>
<li>“Five more minutes” at the beach is legally one hour.<small>Clause applies to sunsets too.</small></li>
<li>Photos of the car must be taken from at least three angles.</li>
<li>Returning home early is not covered by this agreement.</li>
</ol>
<div class="ag"><i>✓</i><span>I have read and agree. Obviously.</span></div>
</div>
<div class="abs c d">{DOM}</div>
''')

# f7 EN Tue 29: arrivals board
def fl(t,f,c,st,cls=''):
    return f'<div class="rw {cls}"><span class="t">{t}</span><span class="f">{f}</span><span class="c">{c}</span><span class="st">{st}</span></div>'
page('f7','en','''
.sl{background:#111214;color:#fff}
.k{left:70px;top:250px;display:flex;align-items:center;gap:20px;font-size:46px;font-weight:900;letter-spacing:4px}
.k i{width:70px;height:70px;border-radius:16px;background:#FFD23F;display:flex;align-items:center;justify-content:center}
.bd{left:40px;right:40px;top:380px;background:#000;border-radius:18px;padding:20px 24px;border:3px solid #26272b}
.hd{display:flex;font-family:Plex;font-weight:600;font-size:24px;letter-spacing:3px;color:#8a8d94;padding:10px 0 16px;border-bottom:2px solid #26272b}
.rw{display:flex;align-items:center;font-family:Plex;font-weight:600;font-size:34px;color:#FFD23F;padding:18px 0;border-bottom:2px solid #1a1b1e}
.t{width:120px}.f{width:150px}.c{flex:1}.st{width:250px;text-align:right}
.hd .t{width:120px}.hd .f{width:150px}.hd .c{flex:1}.hd .st{width:250px;text-align:right}
.rw .st{color:#3ddc84}
.rw.me{background:#FFD23F;color:#000;border-radius:12px;padding:22px 16px;margin-top:16px;border:0}
.rw.me .st{color:#000;font-weight:600}
.rw.me .c{font-weight:600}
.s{top:1330px;font-size:48px;font-weight:900;letter-spacing:-1.5px;line-height:1.2}
.s i{font-style:normal;color:#FFD23F}
.d{top:1560px}.d .dom{font-size:70px;color:#fff}
''','''
<div class="abs k"><i><svg width="40" height="40" viewBox="0 0 24 24"><path d="M2 16 L22 9 L20 6 L14 8 L8 2 L6 3 L10 10 L5 12 L3 10 L1 11 Z" fill="#111"/></svg></i>ARRIVALS · DXB</div>
<div class="abs bd">
<div class="hd"><span class="t">TIME</span><span class="f">FLIGHT</span><span class="c">FROM</span><span class="st">STATUS</span></div>
'''+fl('09:40','BA107','LONDON','LANDED')+fl('10:15','LH630','FRANKFURT','LANDED')+fl('11:05','AF662','PARIS','LANDED')+fl('11:50','KL427','AMSTERDAM','LANDED')+fl('12:20','LO141','WARSAW','LANDED')+fl('NOW','—','YOUR CAR','WAITING','me')+'''
</div>
<div class="abs c s">You land. <i>The car's already there.</i></div>
<div class="abs c d">{DOM}</div>
''')

# ======================= POSTS =======================
# q1 AR post Sat 26: which car are you
def cd(img,nm,tx):
    return f'<div class="cd"><div class="im" style="background-image:url({img})"></div><div class="tx"><b class="lat">{nm}</b><p>{tx}</p></div></div>'
page('q1','ar','''
.sl{background:#111;color:#fff}
.h{top:50px;font-family:Lalezar;font-size:96px;line-height:1.35}
.sb{top:190px;font-size:34px;font-weight:700;color:#bbb;line-height:1.6}
.ls{left:50px;right:50px;top:285px}
.cd{display:flex;gap:28px;align-items:center;background:#1c1c1e;border-radius:28px;padding:18px;margin-bottom:20px}
.im{flex:none;width:340px;height:220px;border-radius:20px;background-size:cover;background-position:center}
.tx b{display:block;font-family:Inter;font-weight:900;font-size:42px;letter-spacing:-1px;color:#FFC93C;line-height:1.2}
.tx p{font-size:34px;font-weight:700;line-height:1.6;margin-top:8px}
.ft{left:50px;right:50px;top:1150px;display:flex;justify-content:space-between;align-items:center}
.ft span{font-size:36px;font-weight:800;line-height:1.6}
.ft .dom{font-size:60px;color:#fff}
''','''
<div class="abs c h">أي سيارة تشبهك؟</div>
<div class="abs c sb">اختار وحدة.. ومنشن ربيعك وقول له وش هو</div>
<div class="abs ls">
'''+cd('rr.jpg','Range Rover','راقي، هادي، ما يحتاج يرفع صوته عشان يبيّن.')+cd('urus.jpg','Lamborghini Urus','أول ما يدخل المكان.. الكل يلتفت.')+cd('gt3.jpg','Porsche GT3','يحب التفاصيل.. ويعرف كل شي عن كل شي.')+'''
</div>
<div class="abs ft"><span>وأنت؟ قولها في الكومنت</span>{DOM}</div>
''',1350)

# q2 EN post Tue 29: 2027 starter pack
def it(icon,t):
    return f'<div class="it"><div class="ic">{icon}</div><span>{t}</span></div>'
SUNG='<svg viewBox="0 0 120 60" width="150"><rect x="4" y="12" width="48" height="34" rx="14" fill="#1d1d1d"/><rect x="68" y="12" width="48" height="34" rx="14" fill="#1d1d1d"/><path d="M52 24 Q60 16 68 24" stroke="#1d1d1d" stroke-width="6" fill="none"/></svg>'
CUP='<svg viewBox="0 0 100 100" width="110"><path d="M20 30 H72 L66 88 H26 Z" fill="#C8553D"/><path d="M72 42 C96 42 96 70 70 70" stroke="#C8553D" stroke-width="8" fill="none"/><path d="M34 6 C28 16 42 18 36 26 M52 6 C46 16 60 18 54 26" stroke="#bbb" stroke-width="5" fill="none" stroke-linecap="round"/></svg>'
NOTE='<svg viewBox="0 0 100 100" width="110"><path d="M38 70 V18 L82 10 V60" stroke="#2f6fed" stroke-width="8" fill="none"/><circle cx="28" cy="72" r="14" fill="#2f6fed"/><circle cx="72" cy="62" r="14" fill="#2f6fed"/></svg>'
KEY='<svg viewBox="0 0 100 100" width="110"><rect x="26" y="8" width="48" height="74" rx="20" fill="#1d1d1d"/><circle cx="50" cy="32" r="8" fill="#D9AB2F"/><rect x="40" y="50" width="20" height="8" rx="4" fill="#555"/><rect x="40" y="64" width="20" height="8" rx="4" fill="#555"/></svg>'
page('q2','en','''
.sl{background:#F5F1EA;color:#1d1d1d}
.k{left:70px;top:60px;font-family:Plex;font-weight:600;font-size:28px;letter-spacing:6px;color:#8a8375}
.h{left:66px;top:104px;font-size:110px;font-weight:900;letter-spacing:-5px;line-height:1}
.h i{font-style:normal;color:#C8553D}
.gr{left:60px;right:60px;top:360px;display:grid;grid-template-columns:1fr 1fr;gap:28px}
.it{background:#fff;border-radius:34px;height:380px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;box-shadow:0 8px 0 #e6dfd2}
.ic{height:130px;display:flex;align-items:center;justify-content:center}
.it span{font-size:38px;font-weight:800;letter-spacing:-.8px;text-align:center;line-height:1.15;padding:0 20px}
.ft{left:60px;right:60px;top:1200px;display:flex;justify-content:space-between;align-items:center}
.ft span{font-size:36px;font-weight:800;letter-spacing:-.5px}
.ft .dom{font-size:60px;color:#1d1d1d}
''','''
<div class="abs k">NEW YEAR, SAME PLANS</div>
<div class="abs h">2027<br><i>starter pack</i></div>
<div class="abs gr">'''+it(SUNG,'Sunglasses<br>(winter edition)')+it(CUP,'Karak,<br>non-negotiable')+it(NOTE,'A 3-hour<br>playlist')+it(KEY,'The key to<br>something nice')+'''</div>
<div class="abs ft"><span>Tag your 2027 co-pilot.</span>{DOM}</div>
''',1350)
