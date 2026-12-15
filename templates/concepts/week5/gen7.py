# 7 more originals so every day has a DIFFERENT Arabic and English story (owner 16 Dec 02:51)
import re
src=open('gen6.py').read()
exec(src[:src.index('# ---------- s1')])   # HEAD, DOM, page()

# ---------- a1 AR: عاجل (group chat breaking news)
page('a1','ar','''
.sl{background:#071a3d;background-image:radial-gradient(circle at 80% 10%,#16408f 0,rgba(22,64,143,0) 55%),radial-gradient(circle at 10% 90%,#0e2f6e 0,rgba(14,47,110,0) 50%),repeating-linear-gradient(115deg,rgba(255,255,255,.035) 0 3px,transparent 3px 90px);color:#fff}
.ch{right:70px;top:250px;display:flex;align-items:center;gap:22px;font-size:38px;font-weight:800;line-height:1.6}
.ch i{width:74px;height:74px;border-radius:18px;background:#fff;color:#071a3d;display:flex;align-items:center;justify-content:center;font-style:normal;font-family:Lalezar;font-size:50px;line-height:1;padding-top:6px}
.lv{left:70px;top:262px;display:flex;align-items:center;gap:14px;background:rgba(255,255,255,.12);border-radius:999px;padding:6px 28px 10px;font-size:32px;font-weight:800;line-height:1.6}
.lv i{width:20px;height:20px;border-radius:50%;background:#ff3b30;margin-top:6px}
.br{right:0;top:400px;background:#E01B24;font-family:Lalezar;font-size:170px;line-height:1.25;padding:0 70px 0 90px;border-radius:999px 0 0 999px;box-shadow:0 20px 40px rgba(0,0,0,.35)}
.hl{right:70px;left:70px;top:650px;font-size:80px;font-weight:900;line-height:1.5}
.hl em{font-style:normal;color:#FFD23F}
.it{right:70px;left:70px;top:1050px}
.it div{background:#fff;color:#0b1b3a;border-right:16px solid #E01B24;border-radius:10px;padding:14px 30px 20px;margin-bottom:22px;font-size:39px;font-weight:700;line-height:1.6;white-space:nowrap}
.it b{font-weight:900;color:#E01B24}
.tk{left:0;right:0;top:1500px;height:96px;background:#FFD23F;color:#0b1b3a;display:flex;align-items:center;font-size:36px;font-weight:800;line-height:1.5;padding-bottom:6px;white-space:nowrap;overflow:hidden}
.tk b{flex:none;align-self:stretch;display:flex;align-items:center;background:#0b1b3a;color:#fff;font-family:Inter;font-weight:900;font-size:38px;padding:6px 30px 0;margin-left:30px}
.tk span{margin-left:44px}
.s{top:1624px;font-size:40px;font-weight:800;line-height:1.6}
.d{top:1706px}.d .dom{font-size:62px;color:#fff}
''','''
<div class="abs ch"><i>ق</i><span>أخبار القروب</span></div>
<div class="abs lv"><i></i><span>مباشر</span></div>
<div class="abs br">عاجل</div>
<div class="abs hl">القروب يتّفق على<br>مكان العشا..<br><em>من أول مرة</em></div>
<div class="abs it">
<div><b>خبراء:</b> حدث نادر ما تكرّر من سنين</div>
<div><b>مصدر:</b> الكل يبي يركب السيارة الجديدة</div>
<div><b>شاهد عيان:</b> محّد قال "أي شي" هالمرة</div>
</div>
<div class="abs tk"><b class="lat">9:41</b><span>الطقس: ٢٥ درجة ومناسب للمشاوير</span><span>•</span><span>الكرك: متوفر</span><span>•</span><span>البلاي لست: جاهزة</span></div>
<div class="abs c s">طرّشها للقروب اللي عمره ما اتفق</div>
<div class="abs c d">{DOM}</div>
''')

# ---------- a2 AR: مقادير الطلعة (recipe card)
page('a2','ar','''
.sl{background:#C8553D;background-image:radial-gradient(circle at 25% 15%,#d96a50 0,#C8553D 50%,#a8412c 100%)}
.cd{left:80px;top:250px;width:920px;background:#FFF9EE;color:#2b1d14;border-radius:26px;transform:rotate(.8deg);box-shadow:0 30px 50px rgba(60,20,10,.4);padding:40px 56px 44px}
.cd:before{content:"";position:absolute;inset:16px;border:3px dashed #d9b99a;border-radius:16px;pointer-events:none}
.k{font-size:32px;font-weight:800;color:#C8553D;line-height:1.6;text-align:center}
.t{font-family:Lalezar;font-size:132px;line-height:1.3;text-align:center}
.mt{display:flex;justify-content:center;gap:16px;margin:8px 0 22px}
.mt span{background:#F3E3CC;border-radius:999px;font-size:29px;font-weight:800;line-height:1.6;padding:4px 24px 8px}
.h2{font-family:Lalezar;font-size:62px;line-height:1.4;color:#C8553D;border-bottom:4px solid #2b1d14;margin-bottom:8px}
.cd ul{list-style:none;columns:2;column-gap:30px;margin-bottom:18px}
.cd li{font-size:40px;font-weight:700;line-height:1.6;padding:5px 34px 7px 0;position:relative;break-inside:avoid}
.cd li:before{content:"";position:absolute;right:0;top:30px;width:16px;height:16px;border-radius:50%;background:#C8553D}
.cd ol{list-style:none;counter-reset:n}
.cd ol li{counter-increment:n;padding:6px 76px 8px 0;font-size:40px}
.cd ol li:before{content:counter(n,arabic-indic);right:0;top:11px;width:56px;height:56px;background:#2b1d14;color:#FFF9EE;font-family:Kufi;font-weight:800;font-size:32px;line-height:1;display:flex;align-items:center;justify-content:center;padding-bottom:6px}
.nt{margin-top:22px;background:#FFE58A;border-radius:14px;padding:12px 28px 18px;font-size:37px;font-weight:800;line-height:1.6;text-align:center;transform:rotate(-1.2deg)}
.s{top:1622px;color:#fff;font-size:42px;font-weight:800;line-height:1.6}
.d{top:1704px}.d .dom{font-size:64px;color:#fff}
''','''
<div class="abs cd">
<div class="k">طريقة عمل</div>
<div class="t">طلعة مضبوطة</div>
<div class="mt"><span>التحضير: ٥ دقايق</span><span>المدة: لين الفجر</span><span>تكفي: ٤</span></div>
<div class="h2">المقادير</div>
<ul><li>٤ ربع فاضيين</li><li>سيارة حلوة</li><li>كرك لكل واحد</li><li>بلاي لست ٣ ساعات</li><li>صفر خطة</li><li>رشّة سوالف</li></ul>
<div class="h2">الطريقة</div>
<ol><li>اجمع الربع بعد المغرب.</li><li>أضف الكرك وشغّل البلاي لست.</li><li>حرّك على الكورنيش لين يطيب الخاطر.</li></ol>
<div class="nt">سر الطبخة: السيارة. لا تبدّلها بشي ثاني.</div>
</div>
<div class="abs c s">طرّشها للربع.. المقادير عندكم؟</div>
<div class="abs c d">{DOM}</div>
''')

# ---------- a3 AR: يقول / يقصد
def tr(a,b): return f'<div class="rw"><div class="sy">"{a}"</div><svg width="90" height="50" viewBox="0 0 90 50"><path d="M84 25 H10 M30 8 L8 25 L30 42" fill="none" stroke="#111" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg><div class="mn">{b}</div></div>'
page('a3','ar','''
.sl{background:#FFC93C;color:#111}
.k{top:242px;font-size:36px;font-weight:800;line-height:1.6}
.h{top:300px;font-family:Lalezar;font-size:128px;line-height:1.3}
.hd{left:70px;right:70px;top:540px;display:flex;justify-content:space-between;font-family:Lalezar;font-size:58px;line-height:1.4}
.hd span{width:400px;text-align:center}
.tb{left:70px;right:70px;top:640px}
.rw{display:flex;align-items:center;justify-content:space-between;margin-bottom:26px}
.sy,.mn{width:400px;min-height:150px;border-radius:30px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:46px;font-weight:800;line-height:1.5;padding:10px 20px 18px}
.sy{background:#fff;border:6px solid #111;box-shadow:-8px 8px 0 #111}
.mn{background:#111;color:#FFC93C}
.s{top:1600px;font-size:44px;font-weight:900;line-height:1.6}
.d{top:1690px}.d .dom{font-size:66px;color:#111}
''','''
<div class="abs c k">خدمة الترجمة الفورية</div>
<div class="abs c h">كلام اللي يسوق</div>
<div class="abs hd"><span>يقول</span><span>يقصد</span></div>
<div class="abs tb">'''+tr('قريب','٤٥ دقيقة')+tr('لفّة وحدة بس','ثلاث لفّات')+tr('مشوار صغير','بوظبي')+tr('منو يبي يروح معاي؟','أبي أحد يصوّرني')+tr('بنرجع بدري','بنرجع')+'''</div>
<div class="abs c s">منشن السايق اللي يحتاج مترجم</div>
<div class="abs c d">{DOM}</div>
''')

# ---------- e1 EN: Holiday Wrapped
page('e1','en','''
.sl{background:#2A1458;color:#fff}
.bl{border-radius:50%;filter:blur(2px)}
.b1{left:-160px;top:120px;width:520px;height:520px;background:#FF5C8A}
.b2{right:-200px;top:820px;width:560px;height:560px;background:#C6FF4A}
.b3{left:-120px;top:1420px;width:420px;height:420px;background:#5B8CFF}
.k{left:80px;top:250px;font-size:32px;font-weight:900;letter-spacing:5px}
.h{left:76px;top:304px;font-size:108px;font-weight:900;line-height:1;letter-spacing:-4px}
.h i{font-style:normal;color:#C6FF4A}
.cd{left:80px;border-radius:34px;padding:30px 40px 32px}
.cd small{display:block;font-size:30px;font-weight:800;letter-spacing:2px;opacity:.75;margin-bottom:10px}
.cd b{display:block;font-size:92px;font-weight:900;letter-spacing:-3px;line-height:1}
.cd b.t{font-size:62px;letter-spacing:-1.5px;line-height:1.08}
.c1{top:672px;width:500px;background:#C6FF4A;color:#1b0f3a;transform:rotate(-2deg)}
.c2{left:auto;right:70px;top:770px;width:400px;background:#fff;color:#1b0f3a;transform:rotate(2.5deg)}
.c3{top:1000px;width:540px;background:#FF5C8A;color:#1b0f3a;transform:rotate(1deg)}
.c4{left:auto;right:70px;top:1090px;width:360px;background:#1b0f3a;border:5px solid #C6FF4A;transform:rotate(-3deg)}
.c5{left:70px;right:70px;top:1338px;background:#fff;color:#1b0f3a;font-size:50px;font-weight:900;line-height:1.15;letter-spacing:-1.2px}
.c5 i{font-style:normal;background:#C6FF4A;padding:0 10px;border-radius:8px}
.s{top:1584px;font-size:40px;font-weight:800}
.d{top:1660px}.d .dom{font-size:70px;color:#fff}
''','''
<div class="abs bl b1"></div><div class="abs bl b2"></div><div class="abs bl b3"></div>
<div class="abs k">2026 IN REVIEW</div>
<div class="abs h">Your Dubai<br>Holiday, <i>Wrapped</i></div>
<div class="abs cd c1"><small>MINUTES SPENT DRIVING</small><b>4,812</b></div>
<div class="abs cd c2"><small>TOP GENRE</small><b class="t">Scenic routes</b></div>
<div class="abs cd c3"><small>TOP DESTINATION</small><b class="t">“Nowhere in particular”</b></div>
<div class="abs cd c4"><small>BEACH DAYS</small><b style="white-space:nowrap">1<span style="font-size:.3em;letter-spacing:0;opacity:.75"> of 5 planned</span></b></div>
<div class="abs cd c5">You were in the <i>top 1%</i> of people who said “one more lap.”</div>
<div class="abs c s">Send this to your co-pilot.</div>
<div class="abs c d">{DOM}</div>
''')

# ---------- e2 EN: Do Not Disturb door hanger
page('e2','en','''
.sl{background:#3a2416;background-image:linear-gradient(90deg,rgba(0,0,0,.28) 0,rgba(0,0,0,0) 18%,rgba(0,0,0,0) 82%,rgba(0,0,0,.28) 100%),repeating-linear-gradient(90deg,#4a2e1c 0 6px,#44291a 6px 14px,#4e311e 14px 23px)}
.pn{left:60px;top:150px;width:960px;height:1700px;border:6px solid rgba(0,0,0,.25);border-radius:14px;box-shadow:inset 0 0 0 14px rgba(255,255,255,.03)}
.kn{left:400px;top:236px;width:280px;height:280px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffe9a8 0,#d9ab2f 40%,#8a6510 100%);box-shadow:0 26px 40px rgba(0,0,0,.55)}
.hg{left:210px;top:270px;width:660px;height:1380px;background:#F7F1E3;color:#1c1c1c;border-radius:40px;box-shadow:0 30px 50px rgba(0,0,0,.55);transform:rotate(-2.2deg);text-align:center}
.hg:before{content:"";position:absolute;left:210px;top:44px;width:240px;height:240px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffe9a8 0,#d9ab2f 40%,#8a6510 100%);box-shadow:inset 0 0 0 10px #F7F1E3,inset 0 0 0 14px rgba(0,0,0,.12)}
.hg .in{position:absolute;left:34px;right:34px;top:330px;bottom:34px;border:4px solid #1c1c1c;border-radius:22px;padding:44px 30px 0}
.t1{font-family:Plex;font-weight:600;font-size:38px;letter-spacing:8px}
.t2{font-family:Playfair;font-weight:900;font-size:122px;line-height:.98;letter-spacing:-2px;margin-top:26px}
.ln{width:120px;height:6px;background:#B8860B;margin:40px auto 34px}
.t3{font-family:Playfair;font-style:italic;font-weight:700;font-size:84px;line-height:1.05;color:#B8860B}
.t4{font-family:Playfair;font-size:44px;line-height:1.3;margin-top:28px}
.t5{position:absolute;left:0;right:0;bottom:116px;border-top:2px solid #cfc6b0;margin:0 60px;padding-top:20px;font-family:Plex;font-size:28px;line-height:1.45;color:#6b6457}
.hg .dom{position:absolute;left:0;right:0;bottom:36px;font-size:54px;color:#1c1c1c;text-align:center;display:block}
.s{top:1700px;color:#fff;font-size:40px;font-weight:800}
''','''
<div class="abs pn"></div>
<div class="abs hg"><div class="in">
<div class="t1">PLEASE</div>
<div class="t2">Do not<br>disturb.</div>
<div class="ln"></div>
<div class="t3">Out for<br>a drive.</div>
<div class="t4">Back whenever<br>the road ends.</div>
<div class="t5">Housekeeping: the room<br>is basically unused.</div>
{DOM}
</div></div>
<div class="abs c s">Hang this on your door. We'll bring the car.</div>
''')

# ---------- e3 EN: museum placard
page('e3','en','''
.sl{background:#E9E5DD;background-image:radial-gradient(ellipse 760px 900px at 50% 36%,#ffffff 0,#f2efe8 45%,#d9d4c9 100%);color:#1a1a1a}
.k{top:246px;font-family:Plex;font-weight:600;font-size:28px;letter-spacing:8px;color:#8a8375}
.fr{left:110px;top:330px;width:860px;height:640px;background:#111;padding:26px;box-shadow:0 40px 60px rgba(0,0,0,.35),inset 0 0 0 10px #c79a2a,inset 0 0 0 16px #8a6510,inset 0 0 0 26px #e0bb55;}
.fr div{width:100%;height:100%;background:url(urus.jpg) center/cover;box-shadow:inset 0 0 0 4px rgba(0,0,0,.5)}
.pl{left:230px;top:1060px;width:620px;background:#fff;padding:36px 44px 40px;box-shadow:0 14px 26px rgba(0,0,0,.18);border-top:1px solid #eee}
.pl h3{font-family:Playfair;font-weight:900;font-size:50px;line-height:1.12}
.pl h3 i{font-weight:400}
.pl .y{font-family:Plex;font-size:27px;color:#6b6457;margin-top:10px;letter-spacing:1px}
.pl p{font-family:Playfair;font-size:35px;line-height:1.35;margin-top:22px}
.pl .o{margin-top:22px;padding-top:18px;border-top:2px solid #1a1a1a;font-family:Plex;font-size:27px;line-height:1.5;color:#1a1a1a}
.pl .o b{font-family:Inter;font-weight:800}
.s{top:1590px;font-size:44px;font-weight:800;letter-spacing:-.5px}
.d{top:1668px}.d .dom{font-size:70px;color:#1a1a1a}
''','''
<div class="abs c k">GALLERY 1 · DUBAI</div>
<div class="abs fr"><div></div></div>
<div class="abs pl">
<h3>Untitled <i>(Yellow)</i></h3>
<div class="y">ITALY, 21ST CENTURY</div>
<p>Steel, carbon fibre, leather and one very loud V8.</p>
<div class="o">On loan from <b>ffl.ae</b><br>Visitors are encouraged to drive the artwork.</div>
</div>
<div class="abs c s">Please do touch the art.</div>
<div class="abs c d">{DOM}</div>
''')

# ---------- e4 EN: hotel notepad
def it(t,x=True):
    return f'<div class="li{" x" if x else ""}"><span>{t}</span></div>'
page('e4','en','''
.sl{background:#1f2a2e;background-image:radial-gradient(circle at 70% 20%,#30424a 0,#1f2a2e 55%,#141c1f 100%)}
.np{left:120px;top:250px;width:840px;height:1330px;background:#fffdf7;color:#1a1a1a;transform:rotate(-1.6deg);box-shadow:0 34px 50px rgba(0,0,0,.5);border-radius:6px}
.np .hd{height:170px;border-bottom:3px solid #1a1a1a;margin:0 50px;display:flex;flex-direction:column;align-items:center;justify-content:center}
.np .hd b{font-family:Playfair;font-weight:900;font-size:46px;letter-spacing:10px}
.np .hd span{font-family:Plex;font-size:22px;letter-spacing:7px;color:#8a8375;margin-top:8px}
.tt{margin:34px 60px 6px;font-family:Plex;font-weight:600;font-size:30px;letter-spacing:4px;color:#8a8375}
.ls{margin:0 60px}
.li{height:122px;border-bottom:2px solid #cfd8e6;display:flex;align-items:flex-end;padding-bottom:6px}
.li span{font-family:Caveat;font-weight:700;font-size:84px;line-height:1;color:#1a3fa8;position:relative;padding:0 8px}
.li.x span{color:#7e8fbf}
.li.x span:after{content:"";position:absolute;left:-8px;right:-14px;top:52%;height:7px;background:#D4261C;border-radius:4px;transform:rotate(-2deg)}
.big{position:absolute;left:60px;top:890px;font-size:190px;font-family:Caveat;font-weight:700;line-height:1;color:#1a3fa8;transform:rotate(-4deg)}
.big svg{position:absolute;left:-36px;top:-6px}
.nt{position:absolute;left:66px;right:50px;top:1096px;font-family:Caveat;font-weight:700;font-size:62px;line-height:1.05;color:#1a3fa8;transform:rotate(-2deg)}
.np .dom{position:absolute;left:0;right:0;bottom:30px;text-align:center;display:block;font-size:44px;color:#1a1a1a}
.s{top:1640px;color:#fff;font-size:42px;font-weight:800}
''','''
<div class="abs np">
<div class="hd"><b>THE HOTEL</b><span>DUBAI · ROOM 1204</span></div>
<div class="tt">THINGS TO DO TODAY</div>
<div class="ls">'''+it('Museum')+it('The mall (again)')+it('Beach')+it('Brunch')+it('Aquarium')+'''</div>
<div class="big">Drive.<svg width="480" height="210" viewBox="0 0 520 230"><path d="M40 120 C30 40 180 8 300 14 C430 20 505 70 490 130 C475 200 330 222 210 214 C100 206 30 180 44 108" fill="none" stroke="#D4261C" stroke-width="8" stroke-linecap="round"/></svg></div>
<div class="nt">(to all of the above.<br>the long way.)</div>
{DOM}
</div>
<div class="abs c s">Plans change. Good.</div>
''')
