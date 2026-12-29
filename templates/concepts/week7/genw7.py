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

# ================= WED 30 DEC =================
# a1 AR: true / false about us (service) - Defender Octa
def card(q,st,cls,ans): return f'<div class="cd"><div class="st {cls}">{st}</div><q>«{q}»</q><p>{ans}</p></div>'
page('a1','ar','''
.sl{background:#0a0b0f}
.ph{left:0;top:0;width:1080px;height:770px;background:#0a0b0f url(m_defender.jpg) 50% 100%/1150px auto no-repeat}
.ph:after{content:"";position:absolute;left:0;top:0;right:0;bottom:0;background:linear-gradient(180deg,#0a0b0f 0%,rgba(10,11,15,.55) 16%,rgba(10,11,15,0) 36%,rgba(10,11,15,0) 70%,#0a0b0f 100%)}
.ey{top:704px;font-size:32px;line-height:1.6;font-weight:800;color:#E7C56B}
.hl{top:750px;font-size:92px;font-weight:900;line-height:1.5}
.cards{left:56px;right:56px;top:922px}
.cd{position:relative;height:192px;margin-bottom:22px;border-radius:30px;background:#14161d;border:1.5px solid rgba(255,255,255,.1);padding:24px 40px 0 214px;text-align:right}
.cd q{display:block;quotes:none;font-size:37px;font-weight:800;line-height:1.6;color:#fff;white-space:nowrap}
.cd p{font-size:29px;font-weight:600;line-height:1.6;color:#E7C56B;margin-top:14px;white-space:nowrap}
.st{position:absolute;left:34px;top:50%;margin-top:-44px;transform:rotate(-7deg);width:150px;height:88px;border-radius:16px;border:5px solid;display:flex;align-items:center;justify-content:center;font-size:40px;font-weight:900;line-height:1;padding-bottom:12px}
.no{color:#FF6B6B;border-color:#FF6B6B}.yes{color:#4ADE80;border-color:#4ADE80}
''','''
<div class="abs ph"></div>
<div class="abs c ey">اختبر معلوماتك عنّا</div>
<div class="abs c hl">صح ولا خطأ؟</div>
<div class="abs cards">'''+card('لازم أجي المكتب عشان أستلم السيارة','خطأ','no','نوصلها لك مجاناً: الفندق، البيت أو المطار')
+card('لازم أدفع وديعة تأمين','خطأ','no','عندنا بدون وديعة تأمين')
+card('أقدر أحجز اليوم وأستلم اليوم','صح','yes','نوصلها من ٢٠ دقيقة.. للمطار أو فندقك')+'''</div>
'''+SIG)

# e1 EN: NYE hour by hour (timeline) - Aventador with Burj Khalifa. Facts: RTA 22 Dec 2026
def it(t,b,p,last=False): return f'<div class="it{" last" if last else ""}"><div class="t">{t}</div><div class="d"></div><div><b>{b}</b><p>{p}</p></div></div>'
page('e1','en','''
.sl{background:#070910}
.ph{left:0;top:0;width:1080px;height:700px;background:url(m_aventador.jpg) 50% 20%/cover}
.ph:after{content:"";position:absolute;left:0;top:0;right:0;bottom:0;background:linear-gradient(180deg,rgba(7,9,16,.5) 0%,rgba(7,9,16,0) 28%,rgba(7,9,16,0) 62%,#070910 96%)}
.ey{top:600px}
.hl{top:646px;font-family:Playfair;font-weight:900;font-size:84px;line-height:1.2}
.tl{left:64px;right:60px;top:812px}
.it{position:relative;display:flex;gap:30px;height:152px}
.it .t{flex:none;width:150px;text-align:right;font-family:Plex;font-weight:600;font-size:33px;color:#E7C56B;line-height:1.3;padding-top:3px}
.it .d{flex:none;width:22px;position:relative}
.it .d:before{content:"";position:absolute;left:0;top:13px;width:22px;height:22px;border-radius:50%;background:#E7C56B}
.it .d:after{content:"";position:absolute;left:10px;top:44px;bottom:-6px;width:2px;background:rgba(231,197,107,.35)}
.it.last .d:after{display:none}
.it b{display:block;font-size:38px;font-weight:800;line-height:1.3}
.it p{font-size:27px;line-height:1.45;color:rgba(255,255,255,.72);margin-top:8px}
''','''
<div class="abs ph"></div>
<div class="abs c ey plex">THURSDAY, 31 DECEMBER</div>
<div class="abs c hl">NYE, hour by hour.</div>
<div class="abs tl">'''+it('2 PM','Your car arrives','Delivered free to your hotel or home.')
+it('4 PM','Downtown starts to close','Roads around Burj Khalifa shut in phases until 11 PM.')
+it('6 PM','Be parked. Be fed.','Early is the whole trick tonight.')
+it('12 AM','Hello, 2027','42 fireworks shows across Dubai.')
+it('LATER','Skip the taxi queue','Your car is right where you left it.',True)+'''</div>
'''+SIG)

# ================= THU 31 DEC =================
# a2 AR: 2027 resolutions in a notes app (humour) - McLaren 750S
CK='<svg viewBox="0 0 24 24" width="30" height="30"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#0a0b0f" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def li(t,s='',on=False): return f'<div class="li{" on" if on else ""}"><div class="ck">{CK if on else ""}</div><div><b>{t}</b>{"<small>"+s+"</small>" if s else ""}</div></div>'
page('a2','ar','''
.sl{background:#000}
.bar{top:238px;left:60px;right:60px;display:flex;justify-content:space-between;align-items:center;color:#E7C56B;font-size:34px;font-weight:700;line-height:1.6}
.dt{top:316px;font-size:26px;line-height:1.6;color:#8e8e93}
.tt{top:372px;right:64px;left:64px;text-align:right;font-size:72px;font-weight:900;line-height:1.5}
.ls{top:528px;left:64px;right:64px}
.li{display:flex;align-items:flex-start;gap:26px;margin-bottom:24px}
.ck{flex:none;width:52px;height:52px;border-radius:50%;border:3.5px solid #5a5a5e;margin-top:8px;display:flex;align-items:center;justify-content:center}
.li b{display:block;font-size:41px;font-weight:700;line-height:1.6;color:#f2f2f7}
.li small{display:block;font-size:27px;line-height:1.6;color:#8e8e93;margin-top:4px}
.li.on .ck{background:#E7C56B;border-color:#E7C56B}
.li.on b{color:#E7C56B;font-weight:900}
.li.on small{color:#fff}
.pc{left:64px;top:1124px;width:952px;height:500px;border-radius:34px;background:url(m_750s.jpg) 50% 84%/cover}
''','''
<div class="abs bar"><span>الملاحظات ›</span><span>تم</span></div>
<div class="abs c dt">٣١ ديسمبر ٢٠٢٦ · ١١:٥٩ م</div>
<div class="abs tt">قراراتي لسنة ٢٠٢٧</div>
<div class="abs ls">'''+li('أروح النادي ٥ أيام بالأسبوع','نفس قرار السنة اللي فاتت')+li('أنام قبل الساعة ١٢')+li('أقرأ كتاب كل شهر')+li('أرد على الرسايل بسرعة')
+li('أسوق السيارة اللي أحلم فيها','الوحيد المضمون.. وهذا علينا',True)+'''</div>
<div class="abs pc"></div>
'''+SIG)

# e2 EN: odometer rolling 2026 -> 2027 (seasonal thank-you) - Ferrari Roma driving away
page('e2','en','''
.sl{background:radial-gradient(900px 700px at 50% 30%,#1b1d24,#07080b 72%)}
.ey{top:262px}
.od{left:120px;top:356px;width:840px;height:330px;border-radius:40px;background:linear-gradient(180deg,#30333b,#121418);box-shadow:inset 0 2px 0 rgba(255,255,255,.14),inset 0 -2px 0 rgba(0,0,0,.6),0 30px 60px rgba(0,0,0,.6);padding:34px;display:flex;gap:16px}
.dr{flex:1;position:relative;border-radius:14px;overflow:hidden;background:#0b0c0f;box-shadow:inset 0 0 0 2px #000}
.dr span{position:absolute;left:0;right:0;text-align:center;font-family:Inter;font-weight:800;font-size:226px;line-height:262px;color:#f2f2f2}
.dr:after{content:"";position:absolute;left:0;top:0;right:0;bottom:0;background:linear-gradient(180deg,rgba(0,0,0,.9) 0%,rgba(0,0,0,0) 28%,rgba(255,255,255,.07) 50%,rgba(0,0,0,0) 72%,rgba(0,0,0,.9) 100%)}
.dr.l{background:#efe9d8}.dr.l span{color:#16171b}
.dr.l:after{background:linear-gradient(180deg,rgba(0,0,0,.6) 0%,rgba(0,0,0,0) 28%,rgba(255,255,255,.25) 50%,rgba(0,0,0,0) 72%,rgba(0,0,0,.6) 100%)}
.lb{top:704px;left:130px;right:130px;display:flex;justify-content:space-between;font-family:Plex;font-size:22px;letter-spacing:5px;color:rgba(255,255,255,.45);line-height:1.4}
.hl{top:786px;font-family:Playfair;font-weight:900;font-size:98px;line-height:1.2}
.sb{top:920px;font-size:35px;font-weight:500;line-height:1.5;color:rgba(255,255,255,.8)}
.ph{left:0;top:1010px;width:1080px;height:640px;background:url(m_roma.jpg) 50% 72%/cover}
.ph:after{content:"";position:absolute;left:0;top:0;right:0;bottom:0;background:linear-gradient(180deg,#07080b 0%,rgba(7,8,11,0) 26%,rgba(7,8,11,0) 76%,#07080b 100%)}
''','''
<div class="abs ph"></div>
<div class="abs c ey plex">31 DECEMBER 2026</div>
<div class="abs od"><div class="dr"><span>2</span></div><div class="dr"><span>0</span></div><div class="dr"><span>2</span></div><div class="dr l"><span style="top:-196px">6</span><span style="top:66px">7</span></div></div>
<div class="abs lb"><span>ODOMETER</span><span>YEARS</span></div>
<div class="abs c hl">Rolling into 2027.</div>
<div class="abs c sb">Thank you for every kilometre this year.</div>
'''+SIG)

# ================= FRI 1 JAN =================
# a3 AR: New Year greeting - Rolls-Royce Ghost, Dubai skyline
page('a3','ar','''
.sl{background:linear-gradient(180deg,#0c1224 0%,#080a14 55%,#05060a 100%)}
.yr{top:226px;font-family:Ruqaa;font-weight:700;font-size:290px;line-height:1.3;color:#E7C56B}
.hl{top:604px;font-size:84px;font-weight:900;line-height:1.5}
.sb{top:748px;font-size:38px;font-weight:600;line-height:1.6;color:rgba(255,255,255,.82)}
.cd{left:50px;top:880px;width:980px;height:716px;border-radius:44px;background:url(m_ghost.jpg) 42% 62%/cover;box-shadow:0 0 0 2px rgba(231,197,107,.55),0 40px 80px rgba(0,0,0,.6)}
.sig{top:1690px}
''','''
<div class="abs c yr">٢٠٢٧</div>
<div class="abs c hl">كل عام وأنتم بخير</div>
<div class="abs c sb">سنة جديدة.. ومشاوير أحلى ويّانا</div>
<div class="abs cd"></div>
'''+SIG)

# e3 EN: first drive of the year? (poll) - Ferrari Purosangue
def op(l,b,p): return f'<div class="o"><i>{l}</i><div><b>{b}</b><p>{p}</p></div></div>'
page('e3','en','''
.sl{background:#08090d}
.ph{left:0;top:0;width:1080px;height:780px;background:#08090d url(m_purosangue.jpg) 50% 100%/1080px auto no-repeat}
.ph:after{content:"";position:absolute;left:0;top:0;right:0;bottom:0;background:linear-gradient(180deg,#08090d 0%,#08090d 9%,rgba(8,9,13,.5) 20%,rgba(8,9,13,0) 36%,rgba(8,9,13,0) 74%,#08090d 100%)}
.ey{top:752px}
.hl{top:798px;font-family:Playfair;font-weight:900;font-size:80px;line-height:1.2}
.op{left:70px;right:70px;top:930px}
.o{display:flex;align-items:center;gap:30px;height:172px;border-bottom:1.5px solid rgba(255,255,255,.14)}
.o:last-child{border-bottom:0}
.o i{flex:none;width:120px;font-family:Playfair;font-style:italic;font-weight:700;font-size:116px;line-height:1;color:#E7C56B;text-align:center;padding-bottom:14px}
.o b{display:block;font-size:44px;font-weight:800;line-height:1.25}
.o p{font-size:28px;color:rgba(255,255,255,.7);line-height:1.4;margin-top:8px}
.ct{top:1482px;font-size:33px;font-weight:700;line-height:1.5}
.ct span{display:inline-block;border:2px solid rgba(231,197,107,.8);border-radius:999px;padding:12px 38px 14px}
''','''
<div class="abs ph"></div>
<div class="abs c ey plex">1 JANUARY 2027</div>
<div class="abs c hl">First drive of the year?</div>
<div class="abs op">'''+op('A','Jebel Jais','Sunrise, hairpins, cold air.')+op('B','Hatta','Mountains and a long lunch.')+op('C','Sheikh Zayed Road','No plan. Just the skyline.')+'''</div>
<div class="abs c ct"><span>Reply with A, B or C</span></div>
'''+SIG)

# ================= SAT 2 JAN =================
# a4 AR: Huracan STO by the numbers (car)
def nb(b,s): return f'<div class="n"><b>{b}</b><span>{s}</span></div>'
page('a4','ar','''
.sl{background:#0a0b0f}
.ey{top:246px;font-size:34px;font-weight:800;line-height:1.6;color:#E7C56B}
.hl{top:300px;font-size:84px;font-weight:900;line-height:1.5}
.hl .lat{font-weight:900;letter-spacing:-1px}
.md{top:446px;font-family:Inter;font-size:25px;font-weight:600;letter-spacing:9px;padding-left:9px;color:rgba(255,255,255,.6);line-height:1.4}
.ph{left:0;top:500px;width:1080px;height:650px;background:url(m_sto.jpg) 50% 70%/cover}
.ph:after{content:"";position:absolute;left:0;top:0;right:0;bottom:0;background:linear-gradient(180deg,#0a0b0f 0%,rgba(10,11,15,0) 24%,rgba(10,11,15,0) 80%,#0a0b0f 100%)}
.gr{left:56px;right:56px;top:1176px;display:grid;grid-template-columns:1fr 1fr;gap:20px}
.n{height:204px;border-radius:28px;background:#14161d;border:1.5px solid rgba(255,255,255,.08);padding:16px 36px 0;text-align:right}
.n b{display:block;font-size:84px;font-weight:900;line-height:1.35;color:#E7C56B}
.n b .lat{font-weight:900}
.n>span{display:block;font-size:29px;font-weight:600;line-height:1.6;color:#fff;margin-top:6px}
.sig{top:1690px}
''','''
<div class="abs ph"></div>
<div class="abs c ey">بالأرقام</div>
<div class="abs c hl">هوراكان <span class="lat">STO</span></div>
<div class="abs c md">LAMBORGHINI HURACÁN STO</div>
<div class="abs gr">'''+nb('٦٣١','حصان')+nb('٣٫٠','ثواني من صفر إلى ١٠٠')+nb('٣١٠','كم/س أقصى سرعة')+nb('<span class="lat">V10</span>','محرك تنفّس طبيعي')+'''</div>
'''+SIG)

# e4 EN: the menu (service) - typographic
def sec(k,d,s): return f'<div class="sec"><div class="k">{k}</div><div class="d">{d}</div><div class="s">{s}</div></div>'
page('e4','en','''
.sl{background:radial-gradient(1000px 900px at 50% 40%,#17211c,#080b0a 75%)}
.card{left:90px;top:236px;width:900px;height:1392px;background:#F6F1E4;border-radius:6px;box-shadow:0 40px 90px rgba(0,0,0,.65);color:#1b1a17;text-align:center}
.card:before{content:"";position:absolute;left:22px;top:22px;right:22px;bottom:22px;border:1.5px solid #b89b5e}
.card:after{content:"";position:absolute;left:31px;top:31px;right:31px;bottom:31px;border:1px solid rgba(184,155,94,.55)}
.br{position:absolute;left:0;right:0;top:86px;font-family:Plex;font-weight:600;font-size:22px;letter-spacing:9px;padding-left:9px;color:#8a7340;line-height:1.4}
.mn{position:absolute;left:0;right:0;top:128px;font-family:Playfair;font-weight:900;font-size:124px;line-height:1.2}
.orn{position:absolute;left:390px;top:300px;width:120px;height:2px;background:#b89b5e}
.secs{position:absolute;left:60px;right:60px;top:344px}
.sec{height:212px}
.sec .k{font-family:Plex;font-weight:600;font-size:21px;letter-spacing:7px;padding-left:7px;color:#8a7340;line-height:1.4}
.sec .d{font-family:Playfair;font-weight:700;font-size:54px;line-height:1.25;margin-top:12px}
.sec .s{font-family:Playfair;font-style:italic;font-size:30px;line-height:1.4;color:#5c574c;margin-top:10px}
.ft{position:absolute;left:0;right:0;top:1218px;font-family:Playfair;font-weight:700;font-size:40px;line-height:1.3}
.ft em{color:#8a7340}
.fs{position:absolute;left:0;right:0;top:1284px;font-family:Plex;font-size:20px;letter-spacing:5px;padding-left:5px;color:#8a7340;line-height:1.4}
.sig{top:1700px}
''','''
<div class="abs card"><div class="br">FAST FLEET · DUBAI</div><div class="mn">Menu</div><div class="orn"></div>
<div class="secs">'''+sec('TO START','Free delivery','To your hotel, your home or DXB')+sec('THE MAIN','Your pick of 150+ cars','Sports cars, SUVs and everything in between')
+sec('ON THE SIDE','Insurance, included','Basic cover comes with every rental')+sec('TO FINISH','Free collection','Anywhere in Dubai, when you are done')+'''</div>
<div class="ft">Deposit: <em>none.</em></div><div class="fs">RESERVATIONS · FFL.AE</div></div>
'''+SIG)

# ================= SUN 3 JAN =================
# a5 AR: night-drive playlist (guide) - AMG GT
def tr(i,b,s,on=False): return f'<div class="tr{" on" if on else ""}"><i>{i}</i><div><b>{b}</b><span>{s}</span></div></div>'
page('a5','ar','''
.sl{background:linear-gradient(180deg,#232c38 0%,#0d1016 42%,#07080b 100%)}
.ey{top:244px;font-size:28px;font-weight:600;line-height:1.6;color:rgba(255,255,255,.62)}
.art{left:280px;top:308px;width:520px;height:520px;border-radius:34px;background:url(m_amggt.jpg) 50% 40%/cover;box-shadow:0 40px 80px rgba(0,0,0,.6)}
.tt{top:852px;font-size:72px;font-weight:900;line-height:1.5}
.ar{top:968px;font-size:29px;font-weight:500;line-height:1.6;color:rgba(255,255,255,.62)}
.pb{left:96px;right:96px;top:1052px;height:6px;border-radius:3px;background:rgba(255,255,255,.2)}
.pb u{position:absolute;right:0;top:0;height:6px;width:36%;border-radius:3px;background:#E7C56B}
.pb u:after{content:"";position:absolute;left:-9px;top:-7px;width:20px;height:20px;border-radius:50%;background:#fff}
.ctl{top:1090px;left:0;right:0;display:flex;align-items:center;justify-content:center;gap:76px;direction:ltr}
.trk{left:64px;right:64px;top:1238px}
.tr{display:flex;align-items:center;gap:24px;height:98px;border-top:1px solid rgba(255,255,255,.1)}
.tr i{flex:none;width:46px;font-style:normal;font-size:30px;font-weight:700;color:rgba(255,255,255,.45);text-align:center;line-height:1.5}
.tr b{display:block;font-size:35px;font-weight:800;line-height:1.5}
.tr span{display:block;font-size:24px;font-weight:500;line-height:1.5;color:rgba(255,255,255,.6);margin-top:2px}
.tr.on b,.tr.on i{color:#E7C56B}
.sig{top:1700px}
''','''
<div class="abs c ey">قائمة تشغيل · من فاست فليت</div>
<div class="abs art"></div>
<div class="abs c tt">مشوار الليل</div>
<div class="abs c ar">٤ طرق في دبي تستاهل تفتح لها الشباك</div>
<div class="abs pb"><u></u></div>
<div class="abs ctl">
<svg width="60" height="60" viewBox="0 0 24 24"><path d="M19 5v14l-9-7zM7 5v14H5V5z" fill="#fff"/></svg>
<svg width="100" height="100" viewBox="0 0 100 100"><circle cx="50" cy="50" r="50" fill="#fff"/><path d="M40 30v40l32-20z" fill="#0b0d12"/></svg>
<svg width="60" height="60" viewBox="0 0 24 24"><path d="M5 5v14l9-7zM17 5v14h2V5z" fill="#fff"/></svg>
</div>
<div class="abs trk">'''+tr('١','شارع الشيخ زايد','الأبراج عن يمينك ويسارك',True)+tr('٢','شارع جميرا','على البحر.. وعلى مهلك')+tr('٣','هلال النخلة','أتلانتس قدامك')+tr('٤','بوليفارد داون تاون','برج خليفة فوقك')+'''</div>
'''+SIG)

# e5 EN: magazine cover (car) - G63
page('e5','en','''
.sl{background:#000}
.ph{left:0;top:0;width:1080px;height:1623px;background:url(m_g63arch.jpg) 50% 0/1080px auto no-repeat}
.bt{left:0;right:0;top:1180px;height:740px;background:linear-gradient(180deg,rgba(0,0,0,0) 0%,rgba(0,0,0,.72) 34%,#000 62%)}
.mh{top:228px;font-family:Playfair;font-weight:900;font-size:148px;letter-spacing:-3px;line-height:1.1;color:#101114}
.is{top:402px;font-family:Plex;font-weight:600;font-size:23px;letter-spacing:7px;padding-left:7px;color:#101114;line-height:1.4}
.cl{top:548px;width:330px;color:#101114}
.cl small{display:block;font-family:Plex;font-weight:600;font-size:20px;letter-spacing:5px;line-height:1.4}
.cl b{display:block;font-family:Playfair;font-weight:900;font-size:42px;line-height:1.2;margin-top:10px}
.l1{left:56px}.l2{right:56px;text-align:right}
.ft{top:1376px}
.big{top:1424px;font-family:Playfair;font-style:italic;font-weight:700;font-size:72px;line-height:1.2}
.sm{top:1530px;font-size:30px;font-weight:500;line-height:1.5;color:rgba(255,255,255,.8)}
.sig{top:1696px}
''','''
<div class="abs ph"></div><div class="abs bt"></div>
<div class="abs c mh">FAST FLEET</div>
<div class="abs c is">THE WINTER ISSUE · JANUARY 2027</div>
<div class="abs cl l1"><small>INSIDE</small><b>Free delivery,<br>all of Dubai</b></div>
<div class="abs cl l2"><small>ALSO</small><b>No deposit.<br>No drama.</b></div>
<div class="abs c ft plex">MERCEDES-AMG G 63</div>
<div class="abs c big">The one everyone asks for.</div>
<div class="abs c sm">On the cover, and in our fleet.</div>
'''+SIG)

# ================= MON 4 JAN =================
# a6 AR: guess the car (engagement) - Huracan Spyder wheel crop
page('a6','ar','''
.sl{background:#07080b}
.ph{left:0;top:0;width:1080px;height:1440px;background:url(m_huracan_wheel.jpg) 50% 0/cover}
.ph:after{content:"";position:absolute;left:0;top:0;right:0;bottom:0;background:linear-gradient(180deg,rgba(7,8,11,.9) 0%,rgba(7,8,11,.72) 26%,rgba(7,8,11,0) 44%,rgba(7,8,11,0) 76%,#07080b 100%)}
.ey{top:248px;font-size:34px;font-weight:800;line-height:1.6;color:#E7C56B}
.hl{top:300px;font-size:108px;font-weight:900;line-height:1.5}
.hn{top:1338px;font-size:34px;font-weight:700;line-height:1.6}
.hn span{display:inline-block;background:rgba(10,12,18,.72);border:2px solid rgba(231,197,107,.8);border-radius:999px;padding:12px 42px 16px}
.ct{top:1472px;font-size:44px;font-weight:900;line-height:1.6}
.sb{top:1556px;font-size:30px;font-weight:600;line-height:1.6;color:rgba(255,255,255,.65)}
.sig{top:1696px}
''','''
<div class="abs ph"></div>
<div class="abs c ey">تحدي اليوم</div>
<div class="abs c hl">خمّن السيارة</div>
<div class="abs c hn"><span>تلميح: إيطالية.. وصوتها يوصل قبلها</span></div>
<div class="abs c ct">اكتب جوابك بالرد 👇</div>
<div class="abs c sb">الجواب بكرا بالستوري</div>
'''+SIG)

# e6 EN: out-of-office auto reply (humour) - McLaren 720S
page('e6','en','''
.sl{background:#0a0b0f}
.ph{left:0;top:900px;width:1080px;height:780px;background:url(m_720s.jpg) 50% 66%/cover}
.ph:after{content:"";position:absolute;left:0;top:0;right:0;bottom:0;background:linear-gradient(180deg,#0a0b0f 0%,rgba(10,11,15,0) 30%,rgba(10,11,15,0) 74%,#0a0b0f 100%)}
.ey{top:252px}
.mail{left:56px;top:322px;width:968px;border-radius:34px;background:#F5F5F7;color:#15161a;box-shadow:0 40px 90px rgba(0,0,0,.6);overflow:hidden}
.mail .hd{padding:14px 44px 6px}
.rw{display:flex;gap:18px;font-size:29px;line-height:1.5;padding:15px 0;border-bottom:1.5px solid #dcdce0}
.rw i{flex:none;width:122px;font-style:normal;color:#8a8a90}
.rw b{font-weight:600}
.rw.sj b{font-weight:800}
.bd{padding:30px 44px 44px;font-size:37px;line-height:1.5;font-weight:500}
.bd p{margin-bottom:24px}
.bd p:last-child{margin-bottom:0;color:#6c6c72}
.sig{top:1696px}
''','''
<div class="abs ph"></div>
<div class="abs c ey plex">MONDAY, 4 JANUARY</div>
<div class="abs mail"><div class="hd">
<div class="rw"><i>From</i><b>You</b></div>
<div class="rw"><i>To</i><b>Everyone at work</b></div>
<div class="rw sj"><i>Subject</i><b>Automatic reply: Out of office</b></div></div>
<div class="bd"><p>Hi,</p><p>I am out of the office until further notice.</p><p>I am in Dubai, in a McLaren, with no plans to check my email.</p><p>For anything urgent, please contact someone who is not currently driving a McLaren.</p><p>Kind regards</p></div></div>
'''+SIG)

# ================= TUE 5 JAN =================
# a7 AR: reveal of yesterday's car - Huracan Spyder
page('a7','ar','''
.sl{background:#07080b}
.ph{left:0;top:0;width:1080px;height:1440px;background:url(m_huracan_f.jpg) 50% 0/cover}
.ph:after{content:"";position:absolute;left:0;top:0;right:0;bottom:0;background:linear-gradient(180deg,rgba(7,8,11,.9) 0%,rgba(7,8,11,.7) 26%,rgba(7,8,11,0) 42%,rgba(7,8,11,0) 78%,#07080b 100%)}
.ey{top:248px;font-size:34px;font-weight:800;line-height:1.6;color:#E7C56B}
.hl{top:300px;font-size:92px;font-weight:900;line-height:1.5}
.md{top:452px;font-family:Inter;font-size:25px;font-weight:600;letter-spacing:8px;padding-left:8px;color:rgba(255,255,255,.7);line-height:1.4}
.ch{top:1330px;left:0;right:0;display:flex;justify-content:center;gap:18px}
.ch>span{display:block;background:rgba(10,12,18,.72);border:2px solid rgba(231,197,107,.8);border-radius:999px;padding:10px 38px 14px;font-size:33px;font-weight:800;line-height:1.6}
.tg{top:1478px;font-size:44px;font-weight:900;line-height:1.6}
.sb{top:1562px;font-size:30px;font-weight:600;line-height:1.6;color:rgba(255,255,255,.65)}
.sig{top:1696px}
''','''
<div class="abs ph"></div>
<div class="abs c ey">جواب تحدي أمس</div>
<div class="abs c hl">هوراكان سبايدر</div>
<div class="abs c md">LAMBORGHINI HURACÁN SPYDER</div>
<div class="abs ch"><span>٦٣١ حصان</span><span><span class="lat">V10</span></span><span>مكشوفة</span></div>
<div class="abs c tg">جاهزة لك في دبي.. متى تبيها؟</div>
<div class="abs c sb">واتساب أو من الموقع</div>
'''+SIG)

# e7 EN: what to bring (guide, luggage tags) - Cadillac Escalade. Facts: ffl.ae/en/faq
def tag(k,d,s=''): return f'<div class="tag"><div class="k">{k}</div><div class="d">{d}</div>{"<div class=s>"+s+"</div>" if s else ""}</div>'
page('e7','en','''
.sl{background:#090a0e}
.ph{left:0;top:0;width:1080px;height:740px;background:#090a0e url(m_escalade.jpg) 50% 100%/1080px auto no-repeat}
.ph:after{content:"";position:absolute;left:0;top:0;right:0;bottom:0;background:linear-gradient(180deg,#090a0e 0%,#090a0e 10%,rgba(9,10,14,.5) 21%,rgba(9,10,14,0) 37%,rgba(9,10,14,0) 74%,#090a0e 100%)}
.ey{top:716px}
.hl{top:762px;font-family:Playfair;font-weight:900;font-size:70px;line-height:1.2}
.tags{left:60px;right:60px;top:900px}
.tag{position:relative;height:196px;margin-bottom:18px;border-radius:22px;background:linear-gradient(180deg,#F6F0E2,#EDE5D2);color:#1b1a17;padding:0 44px 4px 128px;display:flex;flex-direction:column;justify-content:center;box-shadow:0 18px 30px rgba(0,0,0,.45)}
.tag:before{content:"";position:absolute;left:38px;top:50%;margin-top:-23px;width:46px;height:46px;border-radius:50%;background:#090a0e;box-shadow:0 0 0 5px #b89b5e}
.tag:after{content:"";position:absolute;left:14px;top:14px;right:14px;bottom:14px;border:1.5px dashed rgba(138,115,64,.55);border-radius:14px}
.tag .k{font-family:Plex;font-weight:600;font-size:22px;letter-spacing:5px;color:#8a7340;line-height:1.4}
.tag .d{font-size:29px;font-weight:800;line-height:1.4;margin-top:10px}
.tag .s{font-family:Playfair;font-style:italic;font-size:26px;line-height:1.4;color:#5c574c;margin-top:8px}
.fn{top:1556px;font-size:27px;font-weight:500;line-height:1.5;color:rgba(255,255,255,.7)}
.sig{top:1696px}
''','''
<div class="abs ph"></div>
<div class="abs c ey plex">BEFORE YOU FLY</div>
<div class="abs c hl">Renting in Dubai? Pack these.</div>
<div class="abs tags">'''+tag('UAE &amp; GCC RESIDENTS','Passport · Emirates or GCC ID · UAE or GCC licence')
+tag('UK, EU &amp; THE REST OF EUROPE','Passport · Entry visa · Home licence','No international permit needed.')
+tag('EVERYWHERE ELSE','Passport · Entry visa · Home licence<br>+ International Driving Permit')+'''</div>
<div class="abs c fn">Main driver aged 21 or over.</div>
'''+SIG)

# ================= FEED POSTS (1080x1350) - proposed as a set of three so the Christmas row stays aligned =================
# p1 AR: New Year greeting, odometer in Arabic digits - Rolls-Royce Cullinan (real photo)
page('p1','ar','''
.sl{background:radial-gradient(900px 700px at 50% 26%,#1b1d24,#07080b 72%)}
.ey{top:70px;font-size:32px;font-weight:800;line-height:1.6;color:#E7C56B}
.od{left:120px;top:150px;width:840px;height:330px;border-radius:40px;background:linear-gradient(180deg,#30333b,#121418);box-shadow:inset 0 2px 0 rgba(255,255,255,.14),inset 0 -2px 0 rgba(0,0,0,.6),0 30px 60px rgba(0,0,0,.6);padding:34px;display:flex;gap:16px;direction:ltr}
.dr{flex:1;position:relative;border-radius:14px;overflow:hidden;background:#0b0c0f;box-shadow:inset 0 0 0 2px #000}
.dr span{position:absolute;left:0;right:0;text-align:center;font-family:Kufi;font-weight:900;font-size:200px;line-height:262px;color:#f2f2f2}
.dr:after{content:"";position:absolute;left:0;top:0;right:0;bottom:0;background:linear-gradient(180deg,rgba(0,0,0,.9) 0%,rgba(0,0,0,0) 28%,rgba(255,255,255,.07) 50%,rgba(0,0,0,0) 72%,rgba(0,0,0,.9) 100%)}
.dr.l{background:#efe9d8}.dr.l span{color:#16171b}
.dr.l:after{background:linear-gradient(180deg,rgba(0,0,0,.6) 0%,rgba(0,0,0,0) 28%,rgba(255,255,255,.25) 50%,rgba(0,0,0,0) 72%,rgba(0,0,0,.6) 100%)}
.hl{top:520px;font-size:86px;font-weight:900;line-height:1.5}
.sb{top:660px;font-size:36px;font-weight:700;line-height:1.6;color:#E7C56B}
.ph{left:0;top:740px;width:1080px;height:470px;background:url(m_cullinan.jpg) 46% 30%/cover}
.ph:after{content:"";position:absolute;left:0;top:0;right:0;bottom:0;background:linear-gradient(180deg,#07080b 0%,rgba(7,8,11,0) 28%,rgba(7,8,11,0) 72%,#07080b 100%)}
.sig{top:1226px}
''','''
<div class="abs ph"></div>
<div class="abs c ey">٣١ ديسمبر ٢٠٢٦ · ١١:٥٩ م</div>
<div class="abs od"><div class="dr"><span>٢</span></div><div class="dr"><span>٠</span></div><div class="dr"><span>٢</span></div><div class="dr l"><span style="top:-206px">٦</span><span style="top:56px">٧</span></div></div>
<div class="abs c hl">كل عام وأنتم بخير</div>
<div class="abs c sb">ندخل ٢٠٢٧ ويّاكم.. مشوار بمشوار</div>
'''+SIG,1350)

# p2 AR: which car are you (was posts/week-2026-12-23, Urus replaced by Revuelto)
def cdq(img,nm,tx,pos='center'):
    return f'<div class="cd"><div class="im" style="background-image:url({img});background-position:{pos}"></div><div class="tx"><b class="lat">{nm}</b><p>{tx}</p></div></div>'
page('p2','ar','''
.sl{background:#111}
.h{top:50px;font-family:Lalezar;font-size:96px;line-height:1.35}
.sb{top:190px;font-size:34px;font-weight:700;color:#bbb;line-height:1.6}
.ls{left:50px;right:50px;top:285px}
.cd{display:flex;gap:28px;align-items:center;background:#1c1c1e;border-radius:28px;padding:18px;margin-bottom:20px}
.im{flex:none;width:340px;height:220px;border-radius:20px;background-size:cover}
.tx b{display:block;font-family:Inter;font-weight:900;font-size:42px;letter-spacing:-1px;color:#FFC93C;line-height:1.2}
.tx p{font-size:34px;font-weight:700;line-height:1.6;margin-top:12px}
.ft{left:50px;right:50px;top:1150px;display:flex;justify-content:space-between;align-items:center}
.ft span{font-size:36px;font-weight:800;line-height:1.6}
.ft .dom{font-size:60px;color:#fff}
''','''
<div class="abs c h">أي سيارة تشبهك؟</div>
<div class="abs c sb">اختار وحدة.. ومنشن ربيعك وقول له وش هو</div>
<div class="abs ls">
'''+cdq('rr.jpg','Range Rover','راقي، هادي، ما يحتاج يرفع صوته عشان يبيّن.')+cdq('m_rev.jpg','Lamborghini Revuelto','أول ما يدخل المكان.. الكل يلتفت.','50% 62%')+cdq('gt3.jpg','Porsche GT3','يحب التفاصيل.. ويعرف كل شي عن كل شي.')+'''
</div>
<div class="abs ft"><span>وأنت؟ قولها في الكومنت</span>'''+DOM+'''</div>
''',1350)

# p3 EN: magazine cover as a feed post - G63
page('p3','en','''
.sl{background:#000}
.ph{left:0;top:-150px;width:1080px;height:1623px;background:url(m_g63arch.jpg) 50% 0/1080px auto no-repeat}
.bt{left:0;right:0;top:860px;height:490px;background:linear-gradient(180deg,rgba(0,0,0,0) 0%,rgba(0,0,0,.74) 46%,#000 86%)}
.mh{top:56px;font-family:Playfair;font-weight:900;font-size:148px;letter-spacing:-3px;line-height:1.1;color:#101114}
.is{top:230px;font-family:Plex;font-weight:600;font-size:23px;letter-spacing:7px;padding-left:7px;color:#101114;line-height:1.4}
.cl{top:372px;width:330px;color:#101114}
.cl small{display:block;font-family:Plex;font-weight:600;font-size:20px;letter-spacing:5px;line-height:1.4}
.cl b{display:block;font-family:Playfair;font-weight:900;font-size:42px;line-height:1.2;margin-top:10px}
.l1{left:56px}.l2{right:56px;text-align:right}
.ft{top:1062px}
.big{top:1106px;font-family:Playfair;font-style:italic;font-weight:700;font-size:66px;line-height:1.2}
.sig{top:1228px}
''','''
<div class="abs ph"></div><div class="abs bt"></div>
<div class="abs c mh">FAST FLEET</div>
<div class="abs c is">THE WINTER ISSUE · JANUARY 2027</div>
<div class="abs cl l1"><small>INSIDE</small><b>Free delivery,<br>all of Dubai</b></div>
<div class="abs cl l2"><small>ALSO</small><b>No deposit.<br>No drama.</b></div>
<div class="abs c ft plex">MERCEDES-AMG G 63</div>
<div class="abs c big">The one everyone asks for.</div>
'''+SIG,1350)

# e4b EN Sat 2 Jan: replaces the text-only "Menu" (owner 29 Dec: cars first) - same facts over a real Porsche 911 photo
CHK='<svg viewBox="0 0 24 24" width="34" height="34"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#0a0b0f" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def inc(b,p): return f'<div class="r"><div class="k">{CHK}</div><div><b>{b}</b><p>{p}</p></div></div>'
page('e4b','en','''
.sl{background:#08090d}
.ph{left:0;top:0;width:1080px;height:1250px;background:url(m_porsche.jpg) -205px -130px/1380px 1380px no-repeat}
.ph:after{content:"";position:absolute;left:0;top:0;right:0;bottom:0;background:linear-gradient(180deg,rgba(8,9,13,.92) 0%,rgba(8,9,13,.74) 26%,rgba(8,9,13,0) 42%,rgba(8,9,13,0) 74%,#08090d 99%)}
.ey{top:252px}
.hl{top:300px;font-family:Playfair;font-weight:900;font-size:104px;line-height:1.15}
.rs{left:80px;right:70px;top:1090px}
.r{display:flex;align-items:center;gap:30px;height:128px;border-bottom:1.5px solid rgba(255,255,255,.12)}
.r:last-child{border-bottom:0}
.k{flex:none;width:58px;height:58px;border-radius:50%;background:#E7C56B;display:flex;align-items:center;justify-content:center}
.r b{display:block;font-size:42px;font-weight:800;line-height:1.25}
.r p{font-size:27px;line-height:1.4;color:rgba(255,255,255,.7);margin-top:6px}
.sig{top:1696px}
''','''
<div class="abs ph"></div>
<div class="abs c ey plex">WITH EVERY RENTAL</div>
<div class="abs c hl">It's all included.</div>
<div class="abs rs">'''+inc('Free delivery','To your hotel, your home or DXB')+inc('Insurance included','Basic cover with every rental')+inc('Free collection','Anywhere in Dubai, when you are done')+inc('No deposit','Just pick the car and go')+'''</div>
'''+SIG)
