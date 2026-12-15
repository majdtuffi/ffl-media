# Language twins: take each generated story HTML and produce the other-language version
# (owner 16 Dec: every day one Arabic + one English story). Run after gen6.py.
def twin(src,dst,lang,reps,css):
    h=open(f'f/{src}.html').read()
    old='<html lang="ar" dir="rtl">' if lang=='en' else '<html lang="en" dir="ltr">'
    new='<html lang="en" dir="ltr">' if lang=='en' else '<html lang="ar" dir="rtl">'
    assert old in h; h=h.replace(old,new)
    for a,b in reps:
        assert a in h,(src,a); h=h.replace(a,b)
    h=h.replace('</style>',css+'\n</style>')
    open(f'f/{dst}.html','w').write(h)

# s1 -> EN wanted
twin('s1','s1e','en',[
('مطلوب','WANTED'),('راكب أمامي','Front-seat passenger'),('دوام كامل · المباشرة فوراً','FULL TIME · IMMEDIATE START'),
('الشروط:','Requirements:'),('يختار أغاني عدلة.. ومن أول مرة','Picks good songs. First try.'),('ما يرقد في الطريق','Stays awake the whole way.'),
('يصوّر زين.. ومن أول لقطة','Takes great photos. One take.'),('يعرف وين أحسن كرك','Knows where the best karak is.'),('ما يعلّق على السواقة','Zero comments on the driving.'),
('الراتب: كرك.. ومشاوير ما تنتسي','Salary: karak + unforgettable drives'),('طرّشها للمرشّح','Send it to your top candidate.')],'''
.fl{top:335px}
.w{font-size:176px;letter-spacing:3px;line-height:1.05;padding-top:18px}
.r{font-size:80px;line-height:1.25;margin-top:4px}
.k{font-size:28px;letter-spacing:3px;margin-top:12px}
.sh{text-align:left;font-size:42px}
.pp ul{text-align:left}
.pp li{padding:7px 0 7px 66px;font-size:41px;line-height:1.5}
.pp li:before{right:auto;left:4px;top:19px}
.sal{font-size:36px;white-space:nowrap}
''')

# s2 -> AR flowchart
twin('s2','s2a','ar',[
('Should I take<br>the <i>long way</i><br>home?','أرجع البيت<br>من <i>الطريق الطويل</i>؟'),
('Is the car nice?','السيارة حلوة؟'),('Take the<br>long way.','خذ الطريق<br>الطويل.'),('Is it one of ours?','السيارة من عندنا؟'),
('<div>Arrive late.<small>Smiling.</small></div>','<div>توصل متأخر.<small>ومبتسم.</small></div>'),
("<div>Then it's nice.<small>Start again.</small></div>",'<div>عيل حلوة.<small>ارجع من أول.</small></div>'),
('<div>We can<br>fix that.</div>','<div>نحلّها<br>لك.</div>'),
('>YES<','>إي<'),('>NO<','>لا<')],'''
.h{font-family:Lalezar;font-weight:400;font-size:124px;line-height:1.35;letter-spacing:0;top:250px}
.h i{font-style:normal;font-weight:400}
.n{line-height:1.5}
.q{font-size:46px;padding-bottom:6px}
.g{font-size:50px}
.b{font-size:40px}.b small{font-size:32px;margin-top:4px;line-height:1.5}
.y{font-size:34px;letter-spacing:0;line-height:1.4;padding:0 16px 4px}
''')

# s3 -> AR excuse generator
L_en=['I urgently need','Someone must go get',"We've run out of",'The doctor prescribed',"I can't sleep without",'My cousin begged for','The group voted for',"It's a perfect night for",'I truly deserve','I woke up craving',"I'd drive two hours for",'Tonight calls for']
L_ar=['محتاج ضروري','لازم أحد يروح يجيب','خلص من عندنا','الدكتور وصف لي','ما يجيني نوم بدون','ولد عمي يبي','القروب صوّت على','الجو اليوم يبي له','والله أستاهل','قمت من النوم أشتهي','أسوق ساعتين عشان','الليلة يبي لها']
M_en=['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC']
M_ar=['١','٢','٣','٤','٥','٦','٧','٨','٩','١٠','١١','١٢']
R_en=['karak from the far place','one single lemon','shawarma at 1am','a charger from Abu Dhabi','ice cream across town','fresh air, windows down','the Marina lights','the fancy milk','a sunrise in Hatta','the long way to nowhere']
R_ar=['كرك من المحل البعيد','ليمونة وحدة بس','شاورما الساعة ١ الفجر','شاحن من بوظبي','آيس كريم من آخر الديرة','هوا والدرايش مفتوحة','أنوار المارينا','حليب.. من الغالي','شروق الشمس في حتّا','لفّة بدون وجهة']
D_ar='٠١٢٣٤٥٦٧٨٩'
reps=[("TONIGHT'S EXCUSE GENERATOR",'مولّد أعذار الليلة'),('Your reason to go<br>for a <i>drive tonight</i>','عذرك تطلع<br><i>مشوار الليلة</i>'),
('YOUR BIRTH MONTH','شهر ميلادك'),('LAST DIGIT OF YOUR BATTERY %','آخر رقم في نسبة شحن جوالك'),
('Screenshot it. <span>Send it to your driver.</span>','صوّرها. <span>وطرّشها للي بيسوق.</span>')]
for i in range(12): reps.append((f'<b>{M_en[i]}</b><span>{L_en[i]}…</span>',f'<b>{M_ar[i]}</b><span>{L_ar[i]}…</span>'))
for i in range(10): reps.append((f'<b>{i}</b><span>…{R_en[i]}</span>',f'<b>{D_ar[i]}</b><span>…{R_ar[i]}</span>'))
twin('s3','s3a','ar',reps,'''
.k{letter-spacing:0;font-size:36px;line-height:1.6;top:228px}
.h{letter-spacing:0;font-family:Lalezar;font-weight:400;font-size:112px;line-height:1.3;top:290px}
.col.l{left:552px}.col.r{left:50px}
.ct{letter-spacing:0;font-size:27px;line-height:1.5;padding:0 14px 4px}
.rw span{letter-spacing:0;font-size:29px;line-height:1.5;padding-bottom:4px}
.rw b{font-family:Kufi;letter-spacing:0;font-size:26px;width:60px;height:46px;padding-bottom:4px}
.r .rw b{font-size:28px}
.s{font-size:42px;line-height:1.6;top:1582px}
''')

# s4 -> EN missing
twin('s4','s4e','en',[
('مفقود','MISSING'),('آخر صورة له.. وهو مستانس','Last known photo. Note the smile.'),
('<b>الاسم:</b><span>ربيعنا سالم</span>','<b>Name:</b><span>Tom, from the group chat</span>'),
('<b>آخر مرة شفناه:</b><span>يوم استلم مفتاح الرنج</span>','<b>Last seen:</b><span>Collecting the Range Rover keys</span>'),
('<b>العلامات:</b><span>مبتسم.. وما يرد على القروب</span>','<b>Look for:</b><span>Huge grin. Ignores all messages.</span>'),
('<b>آخر كلامه:</b><span>"بلف لفة وبرجع"</span>','<b>Last words:</b><span>“Just one quick lap.”</span>'),
('اللي يشوفه.. يخلّيه.<br>الريّال مستانس.',"If found, leave him.<br>He's happy."),
('<span>السيارة من</span>','<span>Car by</span>')],'''
.hd{font-size:200px;letter-spacing:6px;padding:26px 0 10px;line-height:1.1}
.rw{font-size:35px;line-height:1.5;padding:16px 0 18px}
.ft{font-size:70px;line-height:1.2;margin-top:34px}
.d .dom{margin:0 0 0 14px}
''')

# s5 -> AR dictionary
twin('s5','s5a','ar',[
("THE DUBAI DRIVER'S DICTIONARY",'قاموس السوّاق في دبي'),('<div class="abs w">detour</div>','<div class="abs w">لفّة</div>'),
('/ˈdiː.tʊə/<i>noun</i>','( ل ف ف )<i>اسم</i>'),
('<b>1</b><div>The route you take when <mark>the car is nicer than the destination.</mark></div>','<b>١</b><div>المشوار اللي تاخذه لمّا <mark>تكون السيارة أحلى من الوجهة.</mark></div>'),
('<b>2</b><div>“A shortcut”, according to the person driving.</div>','<b>٢</b><div>"طريق مختصر".. على ذمّة السايق.</div>'),
("“We left for dinner at seven. Took a small detour. It's eleven now.”",'"طلعنا للعشا الساعة سبع. لفّينا لفّة صغيرة. والحين الساعة حدعش."'),
('SIMILAR<br><span>scenic route</span><span>“I know a way”</span><span>one more lap</span>','مرادفات<br><span>الطريق الطويل</span><span>"أعرف درب مختصر"</span><span>آخر لفّة</span>')],'''
.k{left:auto;right:90px;font-family:Kufi;font-weight:800;letter-spacing:0;font-size:34px;line-height:1.6;top:278px}
.w{left:auto;right:90px;font-family:Amiri;font-weight:700;font-size:250px;letter-spacing:0;line-height:1.3;top:400px}
.p{left:auto;right:92px;top:736px;font-family:Kufi;font-size:38px;font-weight:600;line-height:1.6}
.p i{font-family:Kufi;font-style:normal;font-weight:800;margin:0 26px 0 0}
.df{top:846px}
.it{margin-bottom:26px}
.it b{font-family:Kufi;font-size:52px;line-height:1.7}
.it div{font-family:Kufi;font-weight:600;font-size:46px;line-height:1.7}
.ex{top:1206px;border-left:0;border-right:8px solid #B8860B;padding:0 34px 0 0;font-family:Kufi;font-style:normal;font-weight:500;font-size:39px;line-height:1.75}
.sm{top:1424px;font-family:Kufi;font-weight:700;font-size:32px}
.sm span{font-family:Kufi;margin:10px 0 0 12px;line-height:1.6;padding:4px 26px 8px}
''')

# s6 -> EN exam
twin('s6','s6e','en',[
('اختبار نهاية الأسبوع','Weekend Final Exam'),('المادة: المشاوير · الزمن: الويكند كله','Subject: Road trips · Time allowed: all weekend'),
('الاسم: <u>اللي يسوق</u>','Name: <u>The driver</u>'),('الصف: <u>المقعد الأمامي</u>','Class: <u>Front seat</u>'),
('<b>١٠</b><span>١٠</span>','<b>10</b><span>10</span>'),
('<b>السؤال ١:</b> ربيعك: "خمس دقايق وأوصل". متى يوصل؟','<b>Question 1:</b> Your friend texts “5 minutes away”. When do they arrive?'),
('<span>بعد خمس دقايق</span>','<span>In 5 minutes</span>'),('<span>بعد ساعة</span>','<span>In an hour</span>'),('<span>توّه يتسبّح</span>','<span>Still in the shower</span>'),
('<b>السؤال ٢:</b> البيت عشر دقايق. كم ياخذ والسيارة حلوة؟','<b>Question 2:</b> Home is 10 minutes away. How long does it take in a nice car?'),
('<span>عشر دقايق</span>','<span>10 minutes</span>'),('<span>ربع ساعة</span>','<span>15 minutes</span>'),('<span>لين تخلص البلاي لست</span>','<span>Until the playlist ends</span>'),
('<b>السؤال ٣:</b> منو يسوق اليوم؟','<b>Question 3:</b> Who is driving today?'),
('<span>قلت أنا</span>','<span>I said me</span>'),('<span>أنا</span>','<span>Me</span>'),
('<i>أ</i>','<i>A</i>'),('<i>ب</i>','<i>B</i>'),('<i>ج</i>','<i>C</i>'),
('ممتاز! ناجح في اللفّ والدوران','Excellent!<br>Top marks for going in circles.'),
('طرّشها للي بيرسب في السؤال الأول',"Send to the friend who'd fail question 1.")],'''
.hd{text-align:left}
.hd b{font-size:62px;letter-spacing:-1.5px;line-height:1.3}
.hd span{font-size:29px;line-height:1.5;margin-top:8px}
.gr{left:auto;right:28px}
.nm u{font-family:Caveat;font-size:54px;line-height:1}
.qt{font-size:36px;line-height:1.4;margin-bottom:10px}
.op{padding:5px 0 7px 12px;margin:0 0 0 12px;font-size:37px;line-height:1.5}
.op i{padding-bottom:0;font-family:Inter}
.op.ok:after{right:-40px;left:-26px}
.op.ok:before{left:auto;right:-118px}
.nt{font-family:Caveat;font-size:60px;line-height:1.1;bottom:40px}
.s{font-size:40px}
''')

# s7 -> EN plan vs reality
twin('s7','s7e','en',[
('طلعة الويكند','THE WEEKEND DRIVE'),('الخطة <span style="color:#8fa0bd">و</span>الواقع','Plan <span style="color:#8fa0bd">vs</span> Reality'),
('<h3>الخطة</h3>','<h3>The plan</h3>'),('<h3>الواقع</h3>','<h3>The reality</h3>'),
('نطلع كلنا','Everyone leaves'),('نمر ناخذ كرك','Quick karak stop'),('واصلين','We arrive'),
('"وينكم؟"','“Where is everyone?”'),('"نازل نازل"','“Coming down now”'),('واحد توّه قام من النوم','Someone just woke up'),('طلعنا أخيراً','Finally moving'),('"نسيت الشاحن، ارجعوا"','“Forgot my charger. Go back.”'),
('إحنا نوصّل السيارة على الوقت. <i>الربع؟ الله يعين.</i>','We deliver the car on time.<br><i>Your friends? Good luck.</i>')],'''
.k{letter-spacing:6px;font-size:30px;top:246px}
.h{font-size:124px;top:300px;line-height:1.25}
.cd h3{font-size:70px;line-height:1.3;margin-bottom:6px}
.rw{line-height:1.45;padding:10px 0 12px;font-size:40px}
.s{line-height:1.3;top:1556px}
.d{top:1684px}
''')
