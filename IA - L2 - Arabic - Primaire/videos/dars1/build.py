"""Generate the HyperFrames project for dars1 from project/assets/voice/timings.json.
Writes project/index.html and project/compositions/sNN.html. Re-run after tts.py."""
import json, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.join(HERE, "project")
T = json.load(open(os.path.join(PROJ, "assets/voice/timings.json")))
CHAP = 3.0  # chapter card before each scene's voice (not on s01)

TITLES = {
 "s01": "اكتشاف الذكاء الاصطناعي التوليدي",
 "s02": "أهداف الدرس",
 "s03": "ما الذكاء الاصطناعي؟",
 "s04": "ما الذكاء الاصطناعي التوليدي؟",
 "s05": "تشبيه يقرّب الفكرة",
 "s06": "ماذا ينتج الذكاء الاصطناعي التوليدي؟",
 "s07": "أمثلة في قسم اللغة العربية",
 "s08": "أشهر الأدوات",
 "s09": "الطلب يغيّر الإجابة",
 "s10": "التحقق من إجابات الذكاء الاصطناعي",
 "s11": "كيف يستفيد أستاذ اللغة العربية؟",
 "s12": "اختبر فهمك",
 "s13": "خلاصة الدرس",
}

CSS = r"""
@font-face{font-family:"AlBattar";src:url("assets/fonts/ae_AlBattar.ttf");}
@font-face{font-family:"Amiri";src:url("assets/fonts/Amiri-Regular.ttf");font-weight:400;}
@font-face{font-family:"Amiri";src:url("assets/fonts/Amiri-Bold.ttf");font-weight:700;}
#root{position:absolute;inset:0;overflow:hidden;direction:rtl;
 --teal:#00B4D8;--tealD:#00788F;--tealL:#E3F6FA;--orange:#FF7043;--orangeD:#C94A24;--orangeL:#FFEDE6;
 --ink:#263238;--muted:#5F6B73;--line:#D9DFE3;--paper:#F8F9FA;--card:#FFFFFF;
 background:var(--paper);color:var(--ink);font-family:"Amiri",serif;}
#root *{box-sizing:border-box;margin:0;padding:0;}
#root .latin{font-family:"Inter",sans-serif;direction:ltr;unicode-bidi:isolate;}
#root .khatt{font-family:"AlBattar","Amiri",serif;}
#root .abs{position:absolute;}
#root .full{position:absolute;inset:0;}
#root .chap{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;background:var(--paper);}
#root .chap-n{font-family:"Inter",sans-serif;font-weight:900;font-size:150px;color:var(--tealD);line-height:1;}
#root .chap-t{font-family:"AlBattar","Amiri",serif;font-size:92px;color:var(--ink);}
#root .chap-bar{width:420px;height:8px;border-radius:4px;background:var(--orange);}
#root .hdr{position:absolute;top:66px;right:110px;display:flex;align-items:center;gap:22px;font-family:"AlBattar","Amiri",serif;font-size:52px;color:var(--ink);}
#root .hdr-n{font-family:"Inter",sans-serif;font-weight:900;font-size:34px;color:#fff;background:var(--tealD);width:64px;height:64px;border-radius:14px;display:flex;align-items:center;justify-content:center;}
#root .foot{position:absolute;bottom:62px;left:110px;font-size:28px;color:var(--muted);}
#root .prog{position:absolute;bottom:0;right:0;left:0;height:10px;background:#E8ECEF;}
#root .prog-fill{position:absolute;top:0;bottom:0;right:0;left:0;background:var(--teal);transform-origin:100% 50%;}
#root .main{position:absolute;inset:0;}
#root .stage{position:absolute;top:190px;right:110px;left:110px;bottom:130px;}
#root .center{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;}
#root .card{background:var(--card);border:2px solid var(--line);border-radius:22px;box-shadow:0 10px 30px rgba(38,50,56,.07);}
#root .def{border-right:12px solid var(--teal);padding:44px 56px;font-size:54px;line-height:1.7;}
#root .def-t{font-family:"AlBattar","Amiri",serif;font-size:46px;color:var(--tealD);margin-bottom:10px;}
#root b,#root .em{font-weight:700;color:var(--tealD);}
#root .warn{color:var(--orangeD);}
#root .pill{display:inline-flex;align-items:center;justify-content:center;padding:14px 38px;border-radius:999px;font-size:46px;font-weight:700;}
#root .pill.t{background:var(--tealL);color:var(--tealD);border:3px solid var(--teal);}
#root .pill.o{background:var(--orangeL);color:var(--orangeD);border:3px solid var(--orange);}
#root .pill.g{background:#fff;color:var(--muted);border:3px solid var(--line);}
#root .strike{position:absolute;right:-4%;left:-4%;top:50%;height:7px;margin-top:-3px;background:var(--orangeD);border-radius:4px;transform-origin:100% 50%;}
#root .box{width:330px;min-height:190px;padding:24px;border-radius:24px;border:4px solid var(--teal);background:var(--tealL);display:flex;align-items:center;justify-content:center;text-align:center;font-family:"AlBattar","Amiri",serif;font-size:48px;line-height:1.35;}
#root .hl{border-radius:10px;padding:0 6px;}
#root .arrow{width:110px;height:40px;}
#root .lines i{display:block;height:14px;border-radius:7px;background:#C9D2D8;margin:12px 0;transform-origin:100% 50%;}
"""

JS_PRE = r"""
const tl = gsap.timeline({ paused: true });
const A = (k) => C[k][0], E = (k) => C[k][1];
const $ = (s) => s.split(",").map((x) => "#" + P + x.trim()).join(",");
const q = (s) => $(s.split(" ")[0]) + (s.indexOf(" ") > 0 ? s.slice(s.indexOf(" ")) : "");
function up(s, t, d) { tl.fromTo(q(s), { opacity: 0, y: 34 }, { opacity: 1, y: 0, duration: d || 0.6, ease: "power3.out" }, t); }
function fade(s, t, d) { tl.fromTo(q(s), { opacity: 0 }, { opacity: 1, duration: d || 0.5, ease: "power1.out" }, t); }
function pop(s, t) { tl.fromTo(q(s), { opacity: 0, scale: 0.82 }, { opacity: 1, scale: 1, duration: 0.55, ease: "back.out(1.7)" }, t); }
function out(s, t, d) { tl.to(q(s), { opacity: 0, duration: d || 0.45, ease: "power1.in" }, t); }
function to(s, v, t) { tl.to(q(s), v, t); }
function stag(s, t, each, d) { tl.fromTo(q(s), { opacity: 0, y: 22 }, { opacity: 1, y: 0, duration: d || 0.45, ease: "power3.out", stagger: each || 0.08 }, t); }
function grow(s, t, d) { tl.fromTo(q(s), { scaleX: 0 }, { scaleX: 1, duration: d || 0.6, ease: "power2.inOut" }, t); }
function draw(s, t, d) { tl.fromTo(q(s), { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: d || 0.8, ease: "power2.inOut" }, t); }
"""

SCENES = {}

# ---------------------------------------------------------------- s01 title
def net_svg(seed, n=34, w=1920, h=1080):
    r = random.Random(seed)
    pts = [(r.uniform(60, w - 60), r.uniform(60, h - 60)) for _ in range(n)]
    lines = []
    for i, (x, y) in enumerate(pts):
        d = sorted(range(n), key=lambda j: (pts[j][0] - x) ** 2 + (pts[j][1] - y) ** 2)[1:3]
        for j in d:
            if i < j:
                lines.append(f'<line class="nl" x1="{x:.0f}" y1="{y:.0f}" x2="{pts[j][0]:.0f}" y2="{pts[j][1]:.0f}" pathLength="1" stroke-dasharray="1"/>')
    dots = "".join(f'<circle class="nd" cx="{x:.0f}" cy="{y:.0f}" r="{r.choice([5,7,9])}"/>' for x, y in pts)
    return (f'<svg id="@net" class="full" viewBox="0 0 {w} {h}" style="opacity:.55">'
            f'<g stroke="#9ADCEB" stroke-width="2.5" fill="none">{"".join(lines)}</g>'
            f'<g fill="#7FD3E6">{dots}</g></svg>')

SCENES["s01"] = (net_svg(7) + r"""
<div class="full center" style="gap:30px;">
  <div id="@inst" style="font-size:40px;color:var(--muted);">المدرسة العليا للأساتذة ببوزريعة — ملحقة بومرداس</div>
  <div id="@prof" style="font-size:44px;font-weight:700;color:var(--ink);">الأستاذ: د. بن عبد الرزاق يوسف</div>
  <div id="@mod" class="pill t" style="font-size:40px;">مقياس أساسيات الذكاء الاصطناعي · درس الفصل الأول</div>
  <h1 id="@title" class="khatt" style="font-size:132px;font-weight:400;line-height:1.25;margin-top:20px;">
    <span class="w">اكتشاف</span> <span class="w">الذكاء</span> <span class="w">الاصطناعي</span> <span class="w" style="color:var(--tealD)">التوليدي</span></h1>
  <div id="@rule" style="width:520px;height:9px;border-radius:5px;background:var(--orange);"></div>
  <div id="@sub" style="font-size:56px;">مدخل بسيط لطلبة قسم اللغة العربية</div>
  <div id="@none" class="pill g" style="font-size:36px;margin-top:10px;">لا يحتاج إلى معرفة سابقة بالحاسوب أو بالبرمجة</div>
</div>
""", r"""
tl.fromTo($("net") + " .nd", { opacity: 0, scale: 0, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.6, stagger: 0.05, ease: "back.out(2)" }, 0);
tl.fromTo($("net") + " .nl", { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: 1.2, stagger: 0.04, ease: "power1.inOut" }, 0.5);
up("inst", A("hi")); up("prof", A("hi") + 0.6); up("mod", A("wel") + 0.3);
stag("title .w", A("title") + 1.0, 0.18, 0.7);
grow("rule", A("title") + 1.8, 0.8);
up("sub", A("sub")); pop("none", A("none") + 0.4);
""")

# ---------------------------------------------------------------- s02 goals
GOALS = ["تعرّف الذكاء الاصطناعي التوليدي بكلمات بسيطة.",
         "تذكر أنواع المحتوى الذي ينتجه.",
         "تفهم لماذا تتغير الإجابة عندما نغيّر صياغة الطلب.",
         "تتحقق من المعلومة قبل استعمالها في درسك."]
SCENES["s02"] = ("""
<div class="stage" style="display:flex;flex-direction:column;gap:34px;justify-content:center;">
  <div id="@intro" style="font-size:54px;color:var(--muted);">في نهاية هذا الدرس، تستطيع أن:</div>
""" + "".join(f"""
  <div id="@g{i}" class="card" style="display:flex;align-items:center;gap:36px;padding:26px 40px;">
    <div id="@n{i}" class="latin" style="flex:none;width:92px;height:92px;border-radius:50%;border:4px solid var(--teal);color:var(--tealD);font-weight:900;font-size:44px;display:flex;align-items:center;justify-content:center;background:#fff;">{i}</div>
    <div style="font-size:52px;">{g}</div>
  </div>""" for i, g in enumerate(GOALS, 1)) + "\n</div>", r"""
up("intro", A("intro"));
for (let i = 1; i <= 4; i++) {
  up("g" + i, A("g" + i));
  tl.fromTo($("n" + i), { backgroundColor: "#ffffff", color: "#00788F" }, { backgroundColor: "#00788F", color: "#ffffff", duration: 0.3 }, A("g" + i) + 0.2);
  if (i < 4) tl.to($("g" + i), { opacity: 0.55, duration: 0.3 }, A("g" + (i + 1)));
}
tl.to($("g1,g2,g3"), { opacity: 1, duration: 0.4 }, E("g4") + 0.2);
""")

# ---------------------------------------------------------------- s03 what is AI
SCENES["s03"] = (r"""
<div id="@pa" class="stage">
  <div id="@day" class="center" style="position:absolute;top:0;right:0;left:0;font-size:54px;color:var(--muted);">لنبدأ من حياتنا اليومية</div>
  <div style="position:absolute;top:110px;right:0;left:0;bottom:120px;display:flex;justify-content:center;align-items:center;gap:120px;">
    <div id="@phone" class="card" style="width:380px;height:600px;border-radius:52px;border:10px solid var(--ink);padding:40px 28px;display:flex;flex-direction:column;gap:22px;">
      <div style="height:12px;width:120px;border-radius:6px;background:var(--line);align-self:center;"></div>
      <div style="align-self:flex-start;background:var(--tealL);border-radius:26px;padding:18px 26px;font-size:40px;">سأراك غدًا في <span id="@caret" style="color:var(--tealD);font-weight:700;">...</span></div>
      <div style="flex:1"></div>
      <div style="display:flex;gap:12px;justify-content:center;">
        <span id="@sg1" class="pill t" style="font-size:30px;padding:8px 18px;">المدرسة</span>
        <span id="@sg2" class="pill g" style="font-size:30px;padding:8px 18px;">المكتبة</span>
        <span id="@sg3" class="pill g" style="font-size:30px;padding:8px 18px;">السوق</span>
      </div>
      <div style="font-size:30px;color:var(--muted);text-align:center;">اقتراح الكلمة التالية</div>
    </div>
    <div id="@map" class="card" style="width:760px;height:520px;padding:0;overflow:hidden;position:relative;">
      <svg viewBox="0 0 760 520" style="position:absolute;inset:0;">
        <rect width="760" height="520" fill="#EEF3F5"/>
        <g stroke="#fff" stroke-width="26">
          <line x1="0" y1="120" x2="760" y2="120"/><line x1="0" y1="300" x2="760" y2="300"/><line x1="0" y1="440" x2="760" y2="440"/>
          <line x1="140" y1="0" x2="140" y2="520"/><line x1="380" y1="0" x2="380" y2="520"/><line x1="610" y1="0" x2="610" y2="520"/>
        </g>
        <path id="@route" d="M610 440 L610 300 L380 300 L380 120 L140 120" fill="none" stroke="#00B4D8" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1"/>
        <circle id="@pinA" cx="610" cy="440" r="22" fill="#263238"/>
        <circle id="@pinB" cx="140" cy="120" r="22" fill="#FF7043"/>
      </svg>
      <div style="position:absolute;bottom:22px;right:0;left:0;text-align:center;font-size:34px;color:var(--muted);">اقتراح أقصر طريق</div>
    </div>
  </div>
  <div id="@smart" class="center" style="position:absolute;bottom:0;right:0;left:0;">
    <div class="pill t" style="font-size:54px;">وراءها برامج نسميها: الذكاء الاصطناعي</div>
  </div>
</div>
<div id="@pb" class="stage center" style="gap:56px;">
  <div id="@qq" class="khatt" style="font-size:80px;">فما تعريفه؟</div>
  <div id="@def" class="card def" style="width:1500px;text-align:right;">
    <div class="def-t">تعريف</div>
    <div id="@d1"><b>الذكاء الاصطناعي</b> فرع من علوم الحاسوب،</div>
    <div id="@d2">يجعل الحاسوب يقوم بمهام تحتاج عادة إلى <b>ذكاء الإنسان</b>.</div>
  </div>
  <div id="@chips" style="display:flex;gap:40px;">
    <span class="pill t c">الفهم</span><span class="pill t c">التعلم</span><span class="pill t c">الإجابة عن الأسئلة</span>
  </div>
</div>
""", r"""
up("day", A("day"));
up("phone", A("phone")); fade("caret", A("phone") + 1.2);
stag("phone .pill", A("phone") + 2.0, 0.15);
up("map", A("map")); pop("pinA", A("map") + 0.4); draw("route", A("map") + 0.9, 1.6); pop("pinB", A("map") + 2.5);
pop("smart", A("smart") + 1.8);
out("pa", A("q") - 0.4, 0.4);
pop("qq", A("q")); up("def", A("def1")); fade("d1", A("def1")); fade("d2", A("def2"));
tl.fromTo($("pb"), { opacity: 0 }, { opacity: 1, duration: 0.01 }, A("q") - 0.05);
stag("chips .c", A("def3") + 0.3, 0.55, 0.5);
""")

# ---------------------------------------------------------------- s04 generative
SCENES["s04"] = (r"""
<div id="@pa" class="stage center" style="gap:46px;">
  <div id="@word" class="khatt" style="font-size:170px;color:var(--tealD);line-height:1.1;">التوليدي</div>
  <div id="@root" style="display:flex;align-items:center;gap:34px;font-size:64px;">
    <span class="khatt" style="font-size:84px;">وَلَّدَ</span>
    <svg class="arrow" viewBox="0 0 110 40"><path d="M105 20 H12 M30 4 L10 20 L30 36" stroke="#5F6B73" stroke-width="6" fill="none" stroke-linecap="round"/></svg>
    <span>أنشأ شيئًا <b>جديدًا</b></span>
  </div>
  <div style="display:flex;gap:70px;margin-top:30px;">
    <div id="@not" class="pill g" style="position:relative;font-size:48px;">يبحث عن إجابة جاهزة فقط<div id="@stk" class="strike"></div></div>
    <div id="@new" class="pill t" style="font-size:48px;">ينتج محتوى جديدًا</div>
  </div>
</div>
<div id="@pb" class="stage center">
  <div id="@def" class="card def" style="width:1560px;text-align:right;">
    <div class="def-t">تعريف</div>
    <b>الذكاء الاصطناعي التوليدي</b> نوع من الذكاء الاصطناعي، ينتج <b>نصوصًا</b> أو <b>صورًا</b> أو <b>أصواتًا</b> جديدة،
    انطلاقًا من <b>طلب</b> يكتبه المستخدم.
  </div>
</div>
<div id="@pc" class="stage">
  <div id="@flow" style="position:absolute;top:30px;right:0;left:0;display:flex;justify-content:center;align-items:center;gap:30px;">
    <div id="@f1" class="box">المستخدم<br>يكتب طلبًا</div>
    <svg id="@a1" class="arrow" viewBox="0 0 110 40"><path d="M105 20 H12 M30 4 L10 20 L30 36" stroke="#5F6B73" stroke-width="6" fill="none" stroke-linecap="round"/></svg>
    <div id="@f2" class="box" style="border-color:var(--ink);background:#fff;">الأداة<br>تحلل الطلب</div>
    <svg id="@a2" class="arrow" viewBox="0 0 110 40"><path d="M105 20 H12 M30 4 L10 20 L30 36" stroke="#5F6B73" stroke-width="6" fill="none" stroke-linecap="round"/></svg>
    <div id="@f3" class="box" style="border-color:var(--orange);background:var(--orangeL);">محتوى<br>جديد</div>
  </div>
  <div style="position:absolute;top:330px;right:0;left:0;display:flex;justify-content:center;gap:30px;">
    <div style="width:520px;"><div id="@ex" class="card" style="padding:28px 32px;font-size:40px;line-height:1.6;border-right:10px solid var(--teal);">
      «<span class="w">اكتب</span> <span class="w">قصة</span> <span class="w">قصيرة</span> <span class="w">عن</span> <span class="w">الأمانة</span> <span class="w">لتلاميذ</span> <span class="w">المتوسط.</span>»</div></div>
    <div style="width:330px;display:flex;justify-content:center;gap:18px;padding-top:60px;">
      <i id="@dt1" style="width:26px;height:26px;border-radius:50%;background:var(--ink);"></i>
      <i id="@dt2" style="width:26px;height:26px;border-radius:50%;background:var(--ink);"></i>
      <i id="@dt3" style="width:26px;height:26px;border-radius:50%;background:var(--ink);"></i></div>
    <div style="width:520px;"><div id="@exo" class="card" style="padding:26px 32px;border-right:10px solid var(--orange);">
      <div style="font-family:'AlBattar','Amiri',serif;font-size:40px;color:var(--orangeD);">قصة جديدة: الحقيبة الضائعة</div>
      <div class="lines" style="width:100%;"><i style="width:100%"></i><i style="width:92%"></i><i style="width:97%"></i><i style="width:60%"></i></div>
      <div style="font-size:28px;color:var(--muted);">(مثال توضيحي)</div>
    </div></div>
  </div>
</div>
""", r"""
pop("word", A("q") + 0.3);
up("root", A("root") + 0.6);
up("not", A("not")); grow("stk", E("not") + 0.1, 0.5);
pop("new", A("new") + 0.3);
out("pa", A("def") - 0.45);
tl.fromTo($("pb"), { opacity: 0 }, { opacity: 1, duration: 0.01 }, A("def") - 0.05);
up("def", A("def"));
out("pb", A("flow") - 0.45);
tl.fromTo($("pc"), { opacity: 0 }, { opacity: 1, duration: 0.01 }, A("flow") - 0.05);
pop("f1", A("f1")); fade("a1", A("f2") - 0.2); pop("f2", A("f2")); fade("a2", A("f3") - 0.2); pop("f3", A("f3"));
up("ex", A("ex")); stag("ex .w", A("ex") + 0.5, 0.22, 0.35);
for (let i = 1; i <= 3; i++) {
  tl.fromTo($("dt" + i), { opacity: 0.15, y: 0 }, { opacity: 1, y: -14, duration: 0.25, repeat: 3, yoyo: true, ease: "sine.inOut" }, E("ex") - 0.5 + i * 0.15);
}
up("exo", A("exo") + 1.0);
tl.fromTo(q("exo .lines i"), { scaleX: 0 }, { scaleX: 1, duration: 0.5, stagger: 0.25, ease: "power2.out" }, A("exo") + 1.4);
""")

# ---------------------------------------------------------------- s05 analogy
def books(n, cols, w, h, seed, cls):
    r = random.Random(seed); cs = ["#00B4D8", "#7FD3E6", "#FF7043", "#FFB199", "#263238", "#9AA7AF"]
    return "".join(f'<i class="{cls}" style="width:{w}px;height:{h}px;background:{r.choice(cs)};border-radius:3px;display:block;"></i>' for _ in range(n))
SCENES["s05"] = (f"""
<div class="stage" style="display:flex;gap:80px;">
  <div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:26px;">
    <div id="@sh" class="khatt" style="font-size:64px;">التلميذ</div>
    <svg id="@kid" viewBox="0 0 120 150" style="width:120px;height:150px;"><circle cx="60" cy="38" r="30" fill="#263238"/><path d="M10 150 Q10 80 60 80 Q110 80 110 150Z" fill="#00B4D8"/></svg>
    <div id="@bks" style="display:grid;grid-template-columns:repeat(16,24px);gap:8px;">{books(48,16,24,58,3,"bk")}</div>
    <div style="display:flex;gap:18px;"><span id="@k1" class="pill g">قصص</span><span id="@k2" class="pill g">قصائد</span><span id="@k3" class="pill g">مقالات</span></div>
    <div style="display:flex;gap:26px;align-items:center;">
      <div id="@page" class="card" style="width:400px;padding:22px 30px;border-right:10px solid var(--orange);">
        <div style="font-size:36px;color:var(--orangeD);font-weight:700;">نص جديد بأسلوبه</div>
        <div class="lines"><i style="width:100%"></i><i style="width:88%"></i><i style="width:95%"></i></div></div>
      <div id="@copy" class="pill o" style="position:relative;">نسخ<div id="@stk" class="strike"></div></div>
    </div>
  </div>
  <div id="@div" style="width:4px;background:var(--line);border-radius:2px;"></div>
  <div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:26px;">
    <div id="@th" class="khatt" style="font-size:64px;">الأداة التوليدية</div>
    <div id="@wall" style="display:grid;grid-template-columns:repeat(40,14px);gap:4px;">{books(640,40,14,22,9,"wl")}</div>
    <div id="@huge" class="pill t" style="font-size:44px;">كمية ضخمة جدًا من النصوص</div>
  </div>
</div>
""", r"""
up("sh", A("intro")); pop("kid", A("intro") + 0.4);
tl.fromTo(q("bks .bk"), { opacity: 0, y: -30 }, { opacity: 1, y: 0, duration: 0.3, stagger: 0.04, ease: "power2.out" }, A("read") + 0.3);
pop("k1", A("read") + 3.0); pop("k2", A("read") + 3.6); pop("k3", A("read") + 4.3);
up("page", A("write") + 1.0); tl.fromTo(q("page .lines i"), { scaleX: 0 }, { scaleX: 1, duration: 0.5, stagger: 0.3 }, A("write") + 1.5);
pop("copy", A("nocopy") + 0.6); grow("stk", A("nocopy") + 1.4, 0.4);
fade("div", A("tool")); up("th", A("tool") + 0.3);
tl.fromTo(q("wall .wl"), { opacity: 0 }, { opacity: 1, duration: 0.2, stagger: { each: 0.006, from: "random" } }, A("huge"));
pop("huge", A("huge") + 3.6);
""")

# ---------------------------------------------------------------- s06 hub
NODES = [("n1", "نصوص", 0, -285), ("n2", "صور", -560, -150), ("n3", "أصوات", -560, 150),
         ("n4", "فيديو", 0, 285), ("n5", "جداول ومخططات", 560, 150), ("n6", "برامج حاسوبية", 560, -150)]
GLY = {
 "n1": '<div class="lines" style="width:120px;"><i style="width:100%"></i><i style="width:80%"></i><i style="width:90%"></i></div>',
 "n2": '<svg viewBox="0 0 120 80" style="width:120px;height:80px;"><rect x="2" y="2" width="116" height="76" rx="8" fill="#E3F6FA" stroke="#00B4D8" stroke-width="4"/><path d="M10 70 L45 32 L70 58 L85 44 L112 70Z" fill="#00B4D8"/><circle cx="90" cy="22" r="9" fill="#FF7043"/></svg>',
 "n3": '<div style="display:flex;gap:7px;align-items:center;height:70px;">' + "".join(f'<i class="wv" style="width:10px;height:{h}px;background:#00B4D8;border-radius:5px;display:block;"></i>' for h in (20, 44, 66, 38, 56, 26, 48, 18)) + '</div>',
 "n4": '<svg viewBox="0 0 120 80" style="width:120px;height:80px;"><rect x="2" y="2" width="116" height="76" rx="8" fill="#263238"/><path d="M50 22 L82 40 L50 58Z" fill="#fff"/></svg>',
 "n5": '<svg viewBox="0 0 120 80" style="width:120px;height:80px;"><rect x="10" y="44" width="22" height="34" fill="#7FD3E6"/><rect x="44" y="24" width="22" height="54" fill="#00B4D8"/><rect x="78" y="8" width="22" height="70" fill="#FF7043"/></svg>',
 "n6": '<div class="latin" style="font-size:54px;font-weight:900;color:#00788F;">&lt;/&gt;</div>',
}
cx, cy = 850, 365
SCENES["s06"] = ('<div class="stage">'
 + '<svg class="full" viewBox="0 0 1700 760" style="width:1700px;height:760px;">' + "".join(
   f'<line id="@l{k}" x1="{cx}" y1="{cy}" x2="{cx+dx}" y2="{cy+dy}" stroke="#9AA7AF" stroke-width="5" pathLength="1" stroke-dasharray="1"/>' for k, _, dx, dy in NODES)
 + '</svg>'
 + f'<div id="@hub" class="center" style="position:absolute;left:{cx-170}px;top:{cy-170}px;width:340px;height:340px;border-radius:50%;background:var(--orangeL);border:6px solid var(--orange);font-family:AlBattar,Amiri,serif;font-size:42px;line-height:1.3;padding:30px;">الذكاء الاصطناعي التوليدي</div>'
 + f'<div id="@ring" style="position:absolute;left:{cx-170}px;top:{cy-170}px;width:340px;height:340px;border-radius:50%;border:5px solid var(--orange);"></div>'
 + "".join(f'<div id="@{k}" class="card center" style="position:absolute;left:{cx+dx-160}px;top:{cy+dy-85}px;width:320px;height:170px;gap:10px;border:3px solid var(--teal);">{GLY[k]}<div class="khatt" style="font-size:42px;">{t}</div></div>' for k, t, dx, dy in NODES)
 + '<div id="@all" class="center" style="position:absolute;bottom:-110px;right:0;left:0;"><div class="pill t" style="font-size:42px;">كل ذلك انطلاقًا من طلب نكتبه بكلماتنا</div></div>'
 + '</div>', r"""
pop("hub", A("q") + 0.2);
tl.fromTo($("ring"), { opacity: 0.9, scale: 1 }, { opacity: 0, scale: 1.45, duration: 1.2, ease: "power2.out" }, A("kinds") + 0.3);
for (let i = 1; i <= 6; i++) { draw("ln" + i, A("n" + i) - 0.1, 0.4); pop("n" + i, A("n" + i) + 0.15); }
tl.fromTo(q("n3 .wv"), { scaleY: 0.3 }, { scaleY: 1, duration: 0.3, stagger: 0.05, repeat: 3, yoyo: true, ease: "sine.inOut" }, A("n3") + 0.2);
up("all", A("all") + 0.2);
tl.to($("n1,n2,n3,n4,n5,n6"), { borderColor: "#FF7043", duration: 0.4, stagger: 0.08 }, A("all") + 0.6);
""")

# ---------------------------------------------------------------- s07 arabic examples
EX = [
 ("e1", "نص", "قصة قصيرة لتلاميذ السنة الأولى متوسط",
  '<div class="card" style="padding:16px 22px;width:100%;"><div class="khatt" style="font-size:34px;color:var(--tealD);">قصة: الصديقان</div><div class="lines"><i style="width:100%"></i><i style="width:85%"></i><i style="width:93%"></i></div></div>'),
 ("e2", "صورة", "رسم يوضح مشهدًا من نص القراءة",
  '<svg viewBox="0 0 300 150" style="width:100%;height:150px;"><rect width="300" height="150" rx="14" fill="#E3F6FA"/><circle cx="240" cy="40" r="20" fill="#FF7043"/><path d="M0 150 L80 70 L140 120 L200 80 L300 150Z" fill="#00B4D8"/><rect x="40" y="100" width="50" height="40" fill="#263238"/><path d="M34 102 L65 76 L96 102Z" fill="#C94A24"/></svg>'),
 ("e3", "صوت", "قراءة مسجلة لقصيدة مع ضبط الحركات",
  '<div style="display:flex;flex-direction:column;align-items:center;gap:10px;width:100%;"><div style="font-size:40px;">قِفا نَبْكِ مِنْ ذِكْرى حَبيبٍ ومَنْزِلِ</div><div style="display:flex;gap:6px;align-items:center;height:60px;">' + "".join(f'<i class="wv" style="width:9px;height:{h}px;background:#00B4D8;border-radius:5px;display:block;"></i>' for h in (14,30,52,40,22,46,58,34,18,42,54,28,12,36,48,24)) + '</div></div>'),
 ("e4", "جدول", "جدول يلخص أنواع الخبر مع أمثلة",
  '<table style="width:100%;border-collapse:collapse;font-size:30px;text-align:center;"><tr style="background:var(--tealL);"><th style="padding:6px;border:2px solid var(--line);">نوع الخبر</th><th style="padding:6px;border:2px solid var(--line);">مثال</th></tr>'
  '<tr><td style="padding:4px;border:2px solid var(--line);">مفرد</td><td style="padding:4px;border:2px solid var(--line);">العلمُ نافعٌ</td></tr>'
  '<tr><td style="padding:4px;border:2px solid var(--line);">جملة</td><td style="padding:4px;border:2px solid var(--line);">العلمُ ينفعُ صاحبَه</td></tr>'
  '<tr><td style="padding:4px;border:2px solid var(--line);">شبه جملة</td><td style="padding:4px;border:2px solid var(--line);">العلمُ في الكتبِ</td></tr></table>'),
]
SCENES["s07"] = ('<div class="stage" style="display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:34px;">' + "".join(
 f'<div id="@{k}" class="card" style="padding:26px 34px;display:flex;gap:30px;align-items:center;">'
 f'<div style="flex:1;display:flex;flex-direction:column;gap:12px;"><span class="pill t" style="align-self:flex-start;font-size:40px;padding:6px 30px;">{t}</span><div style="font-size:44px;line-height:1.45;">{d}</div></div>'
 f'<div style="width:400px;display:flex;align-items:center;">{g}</div></div>' for k, t, d, g in EX) + '</div>', r"""
for (let i = 1; i <= 4; i++) up("e" + i, A("e" + i));
tl.fromTo(q("e1 .lines i"), { scaleX: 0 }, { scaleX: 1, duration: 0.5, stagger: 0.25 }, A("e1") + 0.8);
tl.fromTo(q("e3 .wv"), { scaleY: 0.25 }, { scaleY: 1, duration: 0.25, stagger: 0.04, repeat: 5, yoyo: true, ease: "sine.inOut" }, A("e3") + 0.6);
tl.fromTo(q("e4 tr"), { opacity: 0 }, { opacity: 1, duration: 0.3, stagger: 0.35 }, A("e4") + 0.8);
tl.to($("e1,e2,e3"), { opacity: 0.6, duration: 0.3 }, A("e4"));
tl.to($("e1,e2,e3"), { opacity: 1, duration: 0.4 }, E("e4") + 0.1);
""")

# ---------------------------------------------------------------- s08 tools
TOOLS = [("ChatGPT", "OpenAI"), ("Gemini", "Google"), ("Claude", "Anthropic"),
         ("DeepSeek", "DeepSeek"), ("Qwen", "Alibaba"), ("Perplexity", "Perplexity AI")]
SCENES["s08"] = (r"""
<div class="stage" style="display:flex;gap:90px;align-items:center;">
  <div style="width:760px;">
    <div id="@intro" style="font-size:40px;color:var(--muted);margin-bottom:22px;">أدوات كثيرة، وكلها تقبل الكتابة بالعربية</div>
    <div class="card" style="overflow:hidden;">
      <div style="display:flex;background:var(--tealL);font-weight:700;font-size:40px;color:var(--tealD);"><div style="flex:1;padding:14px 30px;">الأداة</div><div style="flex:1;padding:14px 30px;">الشركة المطوِّرة</div></div>
""" + "".join(f'<div id="@t{i}" style="display:flex;border-top:2px solid var(--line);font-size:40px;"><div class="latin" style="flex:1;padding:14px 30px;font-weight:700;text-align:right;">{a}</div><div class="latin" style="flex:1;padding:14px 30px;color:var(--muted);text-align:right;">{b}</div></div>' for i, (a, b) in enumerate(TOOLS, 1)) + r"""
    </div>
  </div>
  <div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:30px;">
    <div id="@req" class="pill o" style="font-size:44px;">الطلب نفسه</div>
    <div style="display:flex;gap:26px;">
      <div id="@r1" class="card" style="width:250px;padding:20px;"><div class="latin" style="font-weight:700;font-size:28px;">ChatGPT</div><div class="lines"><i style="width:100%"></i><i style="width:90%"></i><i style="width:100%"></i><i style="width:75%"></i><i style="width:95%"></i><i style="width:60%"></i></div></div>
      <div id="@r2" class="card" style="width:250px;padding:20px;"><div class="latin" style="font-weight:700;font-size:28px;">Gemini</div><div class="lines"><i style="width:100%"></i><i style="width:55%"></i></div></div>
      <div id="@r3" class="card" style="width:250px;padding:20px;"><div class="latin" style="font-weight:700;font-size:28px;">Claude</div><div class="lines"><i style="width:30%;background:#00B4D8"></i><i style="width:90%"></i><i style="width:30%;background:#00B4D8"></i><i style="width:80%"></i></div></div>
    </div>
    <div id="@ans" style="font-size:40px;color:var(--orangeD);font-weight:700;">إجابات مختلفة</div>
    <div style="display:flex;gap:16px;flex-wrap:wrap;justify-content:center;">
      <span id="@c1" class="pill g">الوضوح</span><span id="@c2" class="pill g">الطول</span><span id="@c3" class="pill g">التنظيم</span><span id="@c4" class="pill g">عدد الأمثلة</span>
    </div>
    <div id="@cmp" class="pill t" style="font-size:60px;padding:16px 60px;">لذلك: نقارن</div>
  </div>
</div>
""", r"""
up("intro", A("intro"));
for (let i = 1; i <= 6; i++) up("t" + i, A("t" + i), 0.45);
pop("req", A("same") + 1.2);
stag("r1,r2,r3", A("same") + 2.4, 0.3, 0.5);
up("ans", A("same") + 3.6);
for (let i = 1; i <= 4; i++) pop("c" + i, A("diff") + 1.3 + (i - 1) * 0.75);
pop("cmp", A("cmp") + 0.8);
""")

# ---------------------------------------------------------------- s09 prompt
SCENES["s09"] = (r"""
<div id="@pa" class="stage center" style="gap:50px;">
  <div id="@imp" class="pill o" style="font-size:44px;">فكرة مهمة جدًا</div>
  <div id="@name" style="display:flex;align-items:center;gap:36px;font-size:72px;">
    <span class="khatt">الطلب</span><span style="color:var(--muted)">=</span><span class="khatt">الأمر</span><span style="color:var(--muted)">=</span><span class="latin" style="font-weight:900;color:var(--tealD);">Prompt</span>
  </div>
  <div id="@rule" class="card" style="display:flex;align-items:center;gap:36px;padding:30px 54px;font-size:56px;">
    <span>طلب <b>واضح ودقيق</b></span>
    <svg class="arrow" viewBox="0 0 110 40"><path d="M105 20 H12 M30 4 L10 20 L30 36" stroke="#5F6B73" stroke-width="6" fill="none" stroke-linecap="round"/></svg>
    <span>إجابة <b>أفضل</b></span>
  </div>
</div>
<div id="@pb" class="stage" style="display:flex;gap:60px;">
  <div style="width:620px;display:flex;flex-direction:column;gap:22px;">
    <div id="@gh" style="font-size:42px;font-weight:700;color:var(--orangeD);">طلب عام</div>
    <div id="@gen" class="card" style="padding:30px 40px;font-size:52px;border-right:12px solid var(--orange);background:var(--orangeL);">اشرح النعت.</div>
    <div id="@a1" class="card" style="padding:24px 34px;margin-top:20px;">
      <div style="font-size:30px;color:var(--muted);margin-bottom:6px;">الإجابة المتوقعة</div>
      <div class="lines">""" + "".join(f'<i style="width:{w}%;height:11px;margin:9px 0;"></i>' for w in (100, 96, 100, 92, 100, 97, 88, 100, 70)) + r"""</div>
      <div style="font-size:34px;color:var(--orangeD);">تعريف طويل بمصطلحات صعبة</div>
    </div>
  </div>
  <div style="flex:1;display:flex;flex-direction:column;gap:22px;">
    <div id="@ph" style="font-size:42px;font-weight:700;color:var(--tealD);">طلب دقيق</div>
    <div id="@prec" class="card" style="padding:30px 40px;font-size:50px;line-height:1.7;border-right:12px solid var(--teal);background:var(--tealL);">
      اشرح النعت <span id="@h1" class="hl">لتلميذ في السنة الأولى متوسط</span>، <span id="@h2" class="hl">بلغة بسيطة</span>، مع <span id="@h3" class="hl">ثلاثة أمثلة</span> من الحياة اليومية.
    </div>
    <div style="display:flex;gap:20px;">
      <span id="@l1" class="pill t" style="font-size:38px;">المستوى</span><span id="@l2" class="pill t" style="font-size:38px;">اللغة</span><span id="@l3" class="pill t" style="font-size:38px;">عدد الأمثلة</span>
    </div>
    <div id="@a2" class="card" style="padding:24px 34px;">
      <div style="font-size:30px;color:var(--muted);margin-bottom:6px;">الإجابة المتوقعة</div>
      <div class="lines"><i style="width:80%;height:11px;"></i><i style="width:55%;height:11px;"></i></div>
      <div style="display:flex;gap:16px;margin:10px 0;"><span class="pill t ex" style="font-size:30px;padding:4px 18px;">مثال 1</span><span class="pill t ex" style="font-size:30px;padding:4px 18px;">مثال 2</span><span class="pill t ex" style="font-size:30px;padding:4px 18px;">مثال 3</span></div>
      <div style="font-size:34px;color:var(--tealD);">شرح قصير وواضح، مع ثلاثة أمثلة</div>
    </div>
    <div id="@close" style="font-size:42px;font-weight:700;">أقرب إلى حاجة الأستاذ</div>
  </div>
</div>
""", r"""
pop("imp", A("imp"));
up("name", A("name") + 1.6);
up("rule", A("rule") + 1.4);
out("pa", A("cmp") - 0.3);
tl.fromTo($("pb"), { opacity: 0 }, { opacity: 1, duration: 0.01 }, A("cmp"));
up("gh", A("gen")); up("gen", A("gen") + 1.6);
up("ph", A("prec")); up("prec", A("prec") + 1.6);
for (let i = 1; i <= 3; i++) {
  tl.fromTo($("h" + i), { backgroundColor: "rgba(255,112,67,0)" }, { backgroundColor: "rgba(255,112,67,0.28)", duration: 0.3 }, A("three") + 1.6 + (i - 1) * 1.0);
  pop("l" + i, A("three") + 1.6 + (i - 1) * 1.0);
}
fade("close", A("close"));
up("a1", A("ans1")); tl.fromTo(q("a1 .lines i"), { scaleX: 0 }, { scaleX: 1, duration: 0.3, stagger: 0.12 }, A("ans1") + 0.4);
up("a2", A("ans2")); tl.fromTo(q("a2 .lines i"), { scaleX: 0 }, { scaleX: 1, duration: 0.3, stagger: 0.2 }, A("ans2") + 0.4);
stag("a2 .ex", A("ans2") + 3.0, 0.4);
""")

# ---------------------------------------------------------------- s10 hallucination
STEPS = [("k1", "اقرأ<br>الإجابة"), ("k2", "حدد<br>المعلومة"), ("k3", "ابحث في<br>مصدر موثوق"), ("k4", "قارن"), ("k5", "قرّر")]
SRCS = ["المعاجم المعروفة", "كتب النحو المعتمدة", "الدواوين المحققة", "الكتاب المدرسي الرسمي"]
ARR = '<svg class="arrow" viewBox="0 0 110 40" style="width:60px;"><path d="M105 20 H12 M30 4 L10 20 L30 36" stroke="#5F6B73" stroke-width="7" fill="none" stroke-linecap="round"/></svg>'
SCENES["s10"] = (r"""
<div id="@pa" class="stage center" style="gap:40px;">
  <div id="@q" class="khatt" style="font-size:76px;">هل كل ما تكتبه الأداة صحيح؟</div>
  <div id="@no" class="khatt warn" style="font-size:150px;line-height:1;">لا</div>
  <div id="@warn" class="card" style="width:1400px;border:4px solid var(--orange);background:var(--orangeL);padding:30px 50px;text-align:right;">
    <div class="khatt warn" style="font-size:60px;">الهلوسة</div>
    <div id="@err" style="font-size:46px;">تكتب الأداة المعلومة الخاطئة <b class="warn">بثقة كبيرة</b>، مثلًا:</div>
    <div id="@x1" style="font-size:44px;">• تنسب بيتًا شعريًا إلى غير قائله.</div>
    <div id="@x2" style="font-size:44px;">• تعطي إعرابًا خاطئًا لكلمة.</div>
  </div>
  <div id="@rem" class="pill o" style="font-size:48px;">الإجابة الجميلة ليست بالضرورة إجابة صحيحة</div>
</div>
<div id="@pb" class="stage">
  <div style="position:absolute;top:0;right:0;left:0;display:flex;justify-content:center;align-items:center;gap:14px;">
""" + ARR.join(f'<div id="@{k}" class="box" style="width:250px;min-height:150px;font-size:42px;">{t}</div>' for k, t in STEPS) + r"""
  </div>
  <div id="@srcs" style="position:absolute;top:300px;right:0;left:0;display:flex;flex-direction:column;align-items:center;gap:30px;">
    <div style="font-size:44px;color:var(--muted);">أمثلة لمصادر موثوقة</div>
    <div style="display:flex;gap:24px;">""" + "".join(f'<div class="card sc" style="padding:26px 34px;font-size:42px;font-weight:700;">{s}</div>' for s in SRCS) + r"""</div>
  </div>
  <div id="@wex" style="position:absolute;top:250px;right:0;left:0;bottom:0;display:flex;gap:50px;">
    <div style="flex:1;display:flex;flex-direction:column;gap:22px;">
      <div id="@w1q" class="card" style="padding:22px 34px;font-size:40px;align-self:flex-start;background:var(--tealL);">من قائل البيت: <span style="font-weight:700;">«قِفا نَبْكِ مِنْ ذِكْرى حَبيبٍ ومَنْزِلِ»</span>؟</div>
      <div id="@w1a" class="card" style="padding:22px 34px;font-size:44px;align-self:flex-end;position:relative;">الأداة: <span style="position:relative;display:inline-block;">المتنبي<div id="@wstk" class="strike"></div></span></div>
      <div id="@w5" class="card" style="padding:26px 40px;font-size:52px;border:4px solid var(--teal);background:var(--tealL);align-self:center;margin-top:20px;">القرار: القائل هو <b>امرؤ القيس</b></div>
    </div>
    <div style="width:640px;display:flex;flex-direction:column;gap:22px;">
      <div id="@w2" class="card" style="padding:20px 30px;font-size:38px;"><b>المعلومة:</b> اسم الشاعر</div>
      <div id="@w3" class="card" style="padding:20px 30px;font-size:38px;"><b>المصدر:</b> ديوان امرئ القيس، وشروح المعلقات</div>
      <div id="@w4" class="card" style="padding:20px 30px;font-size:38px;"><b>المقارنة:</b> مطلع معلقة امرئ القيس</div>
    </div>
  </div>
</div>
""", r"""
up("q", A("q")); pop("no", A("no"));
up("warn", A("err")); fade("err", A("err")); fade("x1", A("ex1")); fade("x2", A("ex2"));
pop("rem", A("rem") + 0.6);
out("pa", A("how") - 0.4);
tl.fromTo($("pb"), { opacity: 0 }, { opacity: 1, duration: 0.01 }, A("how") - 0.05);
for (let i = 1; i <= 5; i++) pop("k" + i, A("k" + i));
up("srcs", A("src") + 1.8); stag("srcs .sc", A("src") + 2.6, 0.9, 0.5);
out("srcs", A("wx") - 0.3);
tl.fromTo($("wex"), { opacity: 0 }, { opacity: 1, duration: 0.01 }, A("wx"));
const hi = (k, t) => { tl.to($("k1,k2,k3,k4,k5"), { borderColor: "#00B4D8", backgroundColor: "#E3F6FA", duration: 0.2 }, t);
  tl.to($(k), { borderColor: "#FF7043", backgroundColor: "#FFEDE6", duration: 0.3 }, t); };
hi("k1", A("w1")); up("w1q", A("w1") + 0.3); up("w1a", A("w1") + 4.6);
hi("k2", A("w2")); up("w2", A("w2") + 0.3);
hi("k3", A("w3")); up("w3", A("w3") + 0.3);
hi("k4", A("w4")); up("w4", A("w4") + 0.3);
hi("k5", A("w5")); grow("wstk", A("w5") + 0.6, 0.4); pop("w5", A("w5") + 1.4);
""")

# ---------------------------------------------------------------- s11 teacher
USES = ["اقتراح أمثلة جديدة لقاعدة نحوية", "إعداد أسئلة لفهم نص القراءة", "تبسيط شرح درس في البلاغة", "اقتراح موضوعات للتعبير الكتابي"]
SENT = [("قرأتُ قصةً جميلةً", 1), ("جاءَ الطالبُ مجتهدًا", 0), ("هذا طالبٌ مجتهدٌ", 1), ("شربتُ ماءً باردًا", 1), ("هذه سيارةٌ سريعٌ", 0),
        ("رأيتُ شجرةً عاليةً", 1), ("زرنا مدينةً قديمةً", 1), ("الكتابُ مفيدٌ", 0), ("اشتريتُ كتابًا مفيدًا", 1), ("في الحديقةِ وردٌ أحمرُ", 1)]
SCENES["s11"] = ('<div id="@pa" class="stage" style="display:grid;grid-template-columns:1fr 1fr;gap:34px;align-content:center;">' + "".join(
 f'<div id="@u{i}" class="card" style="padding:40px 44px;font-size:50px;display:flex;align-items:center;gap:26px;"><span class="latin" style="flex:none;width:70px;height:70px;border-radius:18px;background:var(--tealL);color:var(--tealD);font-weight:900;font-size:36px;display:flex;align-items:center;justify-content:center;">{i}</span>{u}</div>'
 for i, u in enumerate(USES, 1)) + '</div>'
 + r"""<div id="@pb" class="stage" style="display:flex;flex-direction:column;align-items:center;gap:30px;">
  <div id="@resp" class="khatt" style="font-size:84px;">الأستاذ هو <span style="color:var(--orangeD)">المسؤول</span></div>
  <div style="display:flex;gap:26px;"><span id="@v1" class="pill t">يقرأ</span><span id="@v2" class="pill t">يصحح</span><span id="@v3" class="pill t">يختار</span></div>
  <div id="@exh" style="font-size:38px;color:var(--muted);margin-top:16px;">عشرة أمثلة للنعت اقترحتها الأداة:</div>
  <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:18px;width:100%;">""" + "".join(
 f'<div class="card sn {"ok" if ok else "bad"}" style="position:relative;padding:18px 10px;text-align:center;font-size:36px;">{s}' + ('' if ok else '<div class="strike"></div>') + '</div>' for s, ok in SENT)
 + '</div></div>', r"""
for (let i = 1; i <= 4; i++) up("u" + i, A("u" + i) + (i === 1 ? 1.2 : 0.3));
out("pa", A("resp") - 0.4);
tl.fromTo($("pb"), { opacity: 0 }, { opacity: 1, duration: 0.01 }, A("resp") - 0.05);
pop("resp", A("resp"));
pop("v1", A("acts")); pop("v2", A("acts") + 0.7); pop("v3", A("acts") + 1.5);
up("exh", A("ex")); stag("pb .sn", A("ex") + 0.6, 0.12);
tl.to(q("pb .sn.ok"), { borderColor: "#00B4D8", backgroundColor: "#E3F6FA", duration: 0.3, stagger: 0.12 }, A("ex") + 3.6);
tl.to(q("pb .sn.bad"), { borderColor: "#FF7043", backgroundColor: "#FFEDE6", opacity: 0.75, duration: 0.3, stagger: 0.25 }, A("ex") + 5.2);
tl.fromTo(q("pb .sn.bad .strike"), { scaleX: 0 }, { scaleX: 1, duration: 0.4, stagger: 0.25 }, A("ex") + 5.4);
""")

# ---------------------------------------------------------------- s12 quiz
QZ = [("كل ما يقدمه الذكاء الاصطناعي صحيح دائمًا.", 0, "الأداة قد تهلوس، ولهذا نتحقق."),
      ("يمكن للذكاء الاصطناعي التوليدي إنتاج الصور.", 1, ""),
      ("يمكن أن تتغير الإجابة حسب صياغة الطلب.", 1, ""),
      ("يجب التحقق من المعلومات المهمة قبل استعمالها.", 1, "")]
SCENES["s12"] = (r"""
<div class="stage center" style="gap:40px;">
  <div id="@intro" style="font-size:52px;color:var(--muted);">قل: <b>صحيح</b> أو <b class="warn">خطأ</b></div>
  <div style="display:flex;gap:22px;">""" + "".join(f'<i id="@dot{i}" style="display:block;width:30px;height:30px;border-radius:50%;background:var(--line);"></i>' for i in range(1, 5)) + r"""</div>
  <div style="position:relative;width:1500px;height:480px;">""" + "".join(f"""
    <div id="@q{i}" class="card center" style="position:absolute;inset:0;padding:40px 70px;gap:34px;">
      <div style="font-size:38px;color:var(--muted);">العبارة {i}</div>
      <div style="font-size:64px;line-height:1.5;">{s}</div>
      <div style="width:900px;height:14px;border-radius:7px;background:#E8ECEF;overflow:hidden;position:relative;"><div id="@bar{i}" style="position:absolute;inset:0;background:var(--teal);transform-origin:100% 50%;"></div></div>
      <div id="@ans{i}" class="pill {'t' if ok else 'o'}" style="font-size:64px;padding:12px 70px;">{'صحيح' if ok else 'خطأ'}</div>
      {f'<div id="@why{i}" style="font-size:40px;color:var(--orangeD);">{why}</div>' if why else ''}
    </div>""" for i, (s, ok, why) in enumerate(QZ, 1)) + """
  </div>
</div>
""", r"""
up("intro", A("intro"));
for (let i = 1; i <= 4; i++) {
  const s = A("q" + i), e = E("q" + i), a = A("a" + i);
  if (i > 1) out("q" + (i - 1), s - 0.45, 0.35);
  up("q" + i, s);
  tl.to($("dot" + i), { backgroundColor: "#FF7043", duration: 0.3 }, s);
  tl.fromTo($("bar" + i), { scaleX: 1 }, { scaleX: 0, duration: a - e, ease: "none" }, e);
  tl.fromTo($("ans" + i), { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }, a);
  tl.to($("dot" + i), { backgroundColor: i === 1 ? "#C94A24" : "#00B4D8", duration: 0.3 }, a);
}
up("why1", A("a1") + 0.6);
""")

# ---------------------------------------------------------------- s13 summary
PTS = [("p1", "الذكاء الاصطناعي التوليدي <b>ينتج محتوى جديدًا</b>: نصوصًا وصورًا وأصواتًا."),
       ("p2", "جودة الإجابة مرتبطة بجودة <b>الطلب</b>."),
       ("p3", "الأداة قد تخطئ، لذلك <b>نتحقق</b> دائمًا من مصدر موثوق."),
       ("p4", "الذكاء الاصطناعي <b>مساعد</b> للأستاذ، وليس بديلًا عنه.")]
SCENES["s13"] = ('<div id="@pa" class="stage" style="display:flex;flex-direction:column;justify-content:center;gap:30px;">' + "".join(
 f'<div id="@{k}" class="card" style="padding:30px 44px;font-size:52px;border-right:12px solid var(--teal);">{t}</div>' for k, t in PTS) + '</div>'
 + net_svg(11).replace('id="@net"', 'id="@net2"') + r"""
<div id="@pb" class="full center" style="gap:34px;">
  <div style="font-size:48px;color:var(--muted);">شكرًا على المتابعة</div>
  <div class="pill t" style="font-size:40px;">نلتقي في الدرس الثاني</div>
  <div class="khatt" style="font-size:110px;">كيف يتعلم الذكاء الاصطناعي؟</div>
  <div style="width:460px;height:9px;border-radius:5px;background:var(--orange);"></div>
  <div style="font-size:44px;font-weight:700;">الأستاذ: د. بن عبد الرزاق يوسف</div>
  <div style="font-size:36px;color:var(--muted);">المدرسة العليا للأساتذة ببوزريعة — ملحقة بومرداس</div>
</div>
""", r"""
for (let i = 1; i <= 4; i++) up("p" + i, A("p" + i) + 0.2);
out("pa", A("bye") - 0.4);
tl.fromTo($("net2"), { opacity: 0 }, { opacity: 0.5, duration: 1.0 }, A("bye"));
tl.fromTo($("pb"), { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.8, ease: "power3.out" }, A("bye"));
""")

# ---------------------------------------------------------------- assemble
order = [s for s, _ in sorted(T.items())]
lens = {s: T[s]["duration"] + (0 if s == "s01" else CHAP) for s in order}
total = round(sum(lens.values()), 3)
starts, t = {}, 0.0
for s in order:
    starts[s] = round(t, 3); t += lens[s]

def scene_html(sid):
    body, js = SCENES[sid]
    off = 0 if sid == "s01" else CHAP
    cues = {k: [round(a + off, 3), round(b + off, 3)] for k, (a, b) in T[sid]["cues"].items()}
    D = round(lens[sid], 3)
    p0, p1 = starts[sid] / total, (starts[sid] + D) / total
    idx = order.index(sid)
    chap = "" if sid == "s01" else f"""
  <div id="@hdr" class="hdr"><span class="hdr-n">{idx}</span>{TITLES[sid]}</div>"""
    card = "" if sid == "s01" else f"""
  <div id="@chap" class="chap"><div class="chap-n">{idx}</div><div class="chap-t">{TITLES[sid]}</div><div id="@cbar" class="chap-bar"></div></div>"""
    ends = "" if sid == "s01" else r"""
tl.fromTo($("chap") + " > *", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.6, stagger: 0.12, ease: "power3.out" }, 0.1);
grow("cbar", 0.5, 0.8);
out("chap", 2.45, 0.45); fade("hdr", 2.7); fade("main", 2.6, 0.3);
"""
    html = f"""<template>
<style>{CSS}</style>
<div id="root" data-composition-id="{sid}" data-width="1920" data-height="1080">
  <div id="@main" class="main">{body}
  </div>{chap}
  <div class="prog"><div id="@pf" class="prog-fill"></div></div>{card}
</div>
<script>
(function () {{
const P = "{sid}-";
const C = {json.dumps(cues, ensure_ascii=False)};
{JS_PRE}
tl.fromTo($("pf"), {{ scaleX: {p0:.5f} }}, {{ scaleX: {p1:.5f}, duration: {D}, ease: "none" }}, 0);
{ends}{js}
tl.to($("main"){'+ "," + $("hdr")' if sid != "s01" else ''}, {{ opacity: 0, duration: 0.4 }}, {D - 0.5:.3f});
window.__timelines["{sid}"] = tl;
}})();
</script>
</template>
"""
    return html.replace('id="@', f'id="{sid}-')

for s in order:
    open(os.path.join(PROJ, "compositions", f"{s}.html"), "w").write(scene_html(s))

hosts = "\n".join(f'      <div id="{s}" data-composition-id="{s}" data-composition-src="compositions/{s}.html" data-start="{starts[s]}" data-duration="{lens[s]:.3f}" data-track-index="0" data-track-kind="graphics" data-width="1920" data-height="1080"></div>' for s in order)
audio = "\n".join(f'      <audio id="vo-{s}" class="clip" src="assets/voice/{s}.wav" data-start="{starts[s] + (0 if s == "s01" else CHAP):.3f}" data-duration="{T[s]["duration"]}" data-track-index="1" data-volume="1"></audio>' for s in order)
index = f"""<!doctype html>
<html lang="ar" dir="rtl">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1920px; height: 1080px; overflow: hidden; background: #F8F9FA; }}
      #root {{ width: 100%; height: 100%; position: relative; }}
      #bg {{ position: absolute; inset: 0; background: #F8F9FA; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1920" data-height="1080">
{hosts}
{audio}
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
open(os.path.join(PROJ, "index.html"), "w").write(index)
print("total", total, "s =", round(total / 60, 2), "min")
