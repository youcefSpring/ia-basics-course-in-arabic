"""Generate the HyperFrames project for dars2 (child voice, fully vocalised text).
Run after tts.py: python3 build.py"""
import json, os
from hfbase import CSS, JS_PRE, net_svg, books, assemble  # noqa: F401  (CSS/JS used by assemble)

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.join(HERE, "project")
T = json.load(open(os.path.join(PROJ, "assets/voice/timings.json")))
CHAP = 4.0

TITLES = {
 "s01": "كَيْفَ يَتَعَلَّمُ الذَّكَاءُ الِاصْطِنَاعِيُّ؟",
 "s02": "أَهْدَافُ الدَّرْسِ",
 "s03": "التِّلْمِيذُ وَالْآلَةُ: تَشْبِيهٌ بَسِيطٌ",
 "s04": "مَرَاحِلُ التَّعَلُّمِ",
 "s05": "مِثَالٌ عَبْرَ الْمَرَاحِلِ",
 "s06": "بَيَانَاتُ التَّدْرِيبِ وَبَيَانَاتُ الِاخْتِبَارِ",
 "s07": "لِمَاذَا لَا نَخْتَبِرُ بِالْأَمْثِلَةِ نَفْسِهَا؟",
 "s08": "تَنَوُّعُ الْبَيَانَاتِ",
 "s09": "الْبَيَانَاتُ الْجَيِّدَةُ",
 "s10": "الِانْحِيَازُ الْخَوَارِزْمِيُّ",
 "s11": "مِثَالٌ مِنْ قِسْمِ اللُّغَةِ الْعَرَبِيَّةِ",
 "s12": "كَيْفَ نُقَلِّلُ الِانْحِيَازَ؟",
 "s13": "اخْتَبِرْ فَهْمَكَ",
 "s14": "خُلَاصَةُ الدَّرْسِ",
}

ARR = '<svg class="arrow" viewBox="0 0 110 40" style="width:{w}px;flex:none;"><path d="M105 20 H12 M30 4 L10 20 L30 36" stroke="#5F6B73" stroke-width="7" fill="none" stroke-linecap="round"/></svg>'
DOWN = '<svg viewBox="0 0 40 60" style="width:30px;height:46px;"><path d="M20 4 V52 M6 38 L20 54 L34 38" stroke="#5F6B73" stroke-width="5" fill="none" stroke-linecap="round"/></svg>'
PHONE = '<svg viewBox="0 0 60 100" style="width:{w}px;"><rect x="4" y="2" width="52" height="96" rx="10" fill="#263238"/><rect x="9" y="12" width="42" height="72" rx="3" fill="#7FD3E6"/><circle cx="30" cy="91" r="3.5" fill="#9AA7AF"/></svg>'
LAPTOP = '<svg viewBox="0 0 120 80" style="width:{w}px;"><rect x="14" y="4" width="92" height="58" rx="6" fill="#263238"/><rect x="20" y="10" width="80" height="46" rx="2" fill="#7FD3E6"/><path d="M2 66 H118 L110 78 H10 Z" fill="#5F6B73"/><g fill="#C9D2D8"><rect x="22" y="68" width="10" height="3"/><rect x="36" y="68" width="10" height="3"/><rect x="50" y="68" width="10" height="3"/><rect x="64" y="68" width="10" height="3"/><rect x="78" y="68" width="10" height="3"/><rect x="92" y="68" width="6" height="3"/></g></svg>'
TABLET = '<svg viewBox="0 0 110 80" style="width:{w}px;"><rect x="2" y="2" width="106" height="76" rx="10" fill="#263238"/><rect x="10" y="9" width="90" height="62" rx="3" fill="#FFB199"/></svg>'
STAGES = [("k1", "الْبَيَانَاتُ"), ("k2", "التَّدْرِيبُ"), ("k3", "النَّمُوذَجُ"), ("k4", "الِاخْتِبَارُ"), ("k5", "النَّتِيجَةُ")]

def flow(prefix, w=250, h=130, fs=44, gap=14, aw=56):
    return (f'<div style="display:flex;justify-content:center;align-items:center;gap:{gap}px;">'
            + ARR.format(w=aw).join(f'<div id="@{prefix}{k}" class="box" style="width:{w}px;min-height:{h}px;font-size:{fs}px;font-family:Amiri,serif;font-weight:700;">{t}</div>' for k, t in STAGES)
            + '</div>')

SCENES = {}

# ---------------------------------------------------------------- s01 title
SCENES["s01"] = (net_svg(21) + r"""
<div class="full center" style="gap:30px;">
  <div id="@inst" style="font-size:40px;color:var(--muted);">الْمَدْرَسَةُ الْعُلْيَا لِلْأَسَاتِذَةِ بِبُوزَرِيعَةَ — مُلْحَقَةُ بُومَرْدَاسَ</div>
  <div id="@prof" style="font-size:44px;font-weight:700;color:var(--ink);">الْأُسْتَاذُ: د. بِنْ عَبْدِ الرَّزَّاقِ يُوسُف</div>
  <div id="@mod" class="pill t" style="font-size:40px;">مِقْيَاسُ أَسَاسِيَّاتِ الذَّكَاءِ الِاصْطِنَاعِيِّ · دَرْسُ الْفَصْلِ الثَّانِي</div>
  <h1 id="@title" style="font-size:120px;font-weight:700;line-height:1.5;margin-top:10px;">
    <span class="w">كَيْفَ</span> <span class="w">يَتَعَلَّمُ</span> <span class="w">الذَّكَاءُ</span> <span class="w" style="color:var(--tealD)">الِاصْطِنَاعِيُّ؟</span></h1>
  <div id="@rule" style="width:520px;height:9px;border-radius:5px;background:var(--orange);"></div>
  <div style="display:flex;gap:30px;margin-top:10px;">
    <span id="@w1" class="pill t">الْبَيَانَاتُ</span><span id="@w2" class="pill t">التَّدْرِيبُ</span><span id="@w3" class="pill t">الِاخْتِبَارُ</span>
  </div>
</div>
""", r"""
tl.fromTo($("net") + " .nd", { opacity: 0, scale: 0, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.6, stagger: 0.05, ease: "back.out(2)" }, 0);
tl.fromTo($("net") + " .nl", { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: 1.2, stagger: 0.04, ease: "power1.inOut" }, 0.5);
up("inst", A("hi")); up("prof", A("hi") + 0.6); up("mod", A("wel") + 0.3);
stag("title .w", A("title") + 1.2, 0.25, 0.7);
grow("rule", A("title") + 2.4, 0.8);
pop("w1", A("sub") + 3.0); pop("w2", A("sub") + 4.0); pop("w3", A("sub") + 5.0);
""")

# ---------------------------------------------------------------- s02 goals
GOALS = ["تَشْرَحَ مَرَاحِلَ تَعَلُّمِ الْآلَةِ: مِنَ الْبَيَانَاتِ إِلَى النَّتِيجَةِ.",
         "تُفَرِّقَ بَيْنَ بَيَانَاتِ التَّدْرِيبِ وَبَيَانَاتِ الِاخْتِبَارِ.",
         "تَفْهَمَ لِمَاذَا يَجِبُ أَنْ تَكُونَ الْبَيَانَاتُ مُتَنَوِّعَةً.",
         "تَتَعَرَّفَ عَلَى الِانْحِيَازِ الْخَوَارِزْمِيِّ وَطُرُقِ التَّقْلِيلِ مِنْهُ."]
SCENES["s02"] = ("""
<div class="stage" style="display:flex;flex-direction:column;gap:30px;justify-content:center;">
  <div id="@intro" style="font-size:52px;color:var(--muted);">فِي نِهَايَةِ هَذَا الدَّرْسِ، تَسْتَطِيعُ أَنْ:</div>
""" + "".join(f"""
  <div id="@g{i}" class="card" style="display:flex;align-items:center;gap:36px;padding:22px 40px;">
    <div id="@n{i}" class="latin" style="flex:none;width:88px;height:88px;border-radius:50%;border:4px solid var(--teal);color:var(--tealD);font-weight:900;font-size:42px;display:flex;align-items:center;justify-content:center;background:#fff;">{i}</div>
    <div style="font-size:50px;line-height:1.6;">{g}</div>
  </div>""" for i, g in enumerate(GOALS, 1)) + "\n</div>", r"""
up("intro", A("intro"));
for (let i = 1; i <= 4; i++) {
  up("g" + i, A("g" + i));
  tl.fromTo($("n" + i), { backgroundColor: "#ffffff", color: "#00788F" }, { backgroundColor: "#00788F", color: "#ffffff", duration: 0.3 }, A("g" + i) + 0.2);
  if (i < 4) tl.to($("g" + i), { opacity: 0.55, duration: 0.3 }, A("g" + (i + 1)));
}
tl.to($("g1,g2,g3"), { opacity: 1, duration: 0.4 }, E("g4") + 0.2);
""")

# ---------------------------------------------------------------- s03 analogy
SENTS = [("كَتَبَ", "التِّلْمِيذُ", "الدَّرْسَ"), ("قَرَأَتِ", "الْبِنْتُ", "الْقِصَّةَ"), ("لَعِبَ", "الطِّفْلُ", "الْكُرَةَ")]
SROW = lambda i, v, f, o: (f'<div id="@s{i}" style="font-size:54px;line-height:1.9;">{v} <span class="fa" style="border-radius:10px;padding:0 8px;">{f}</span> {o}</div>')
COLS = [("التِّلْمِيذُ", "g", [("t1", "يَقْرَأُ أَمْثِلَةً مُعْرَبَةً"), ("t2", "يُلَاحِظُ الْقَاعِدَةَ"), ("t3", "يُعْرِبُ جُمَلًا جَدِيدَةً")]),
        ("الْآلَةُ", "t", [("a1", "تَأْخُذُ بَيَانَاتِ التَّدْرِيبِ"), ("a2", "تَكْتَشِفُ الْأَنْمَاطَ"), ("a3", "تُخْتَبَرُ بِبَيَانَاتٍ جَدِيدَةٍ")])]
def col(name, kind, rows, pre):
    color = "var(--muted)" if kind == "g" else "var(--tealD)"
    border = "var(--line)" if kind == "g" else "var(--teal)"
    bg = "#fff" if kind == "g" else "var(--tealL)"
    out = f'<div style="display:flex;flex-direction:column;align-items:center;gap:6px;"><div id="@{pre}h" style="font-size:60px;font-weight:700;color:{color};margin-bottom:8px;">{name}</div>'
    for j, (k, t) in enumerate(rows):
        if j: out += f'<div id="@{pre}d{j}">{DOWN}</div>'
        out += f'<div id="@{pre}{k}" class="card" style="width:560px;padding:20px;text-align:center;font-size:46px;font-weight:700;border:3px solid {border};background:{bg};">{t}</div>'
    return out + '</div>'
SCENES["s03"] = (r"""
<div id="@pa" class="stage">
  <div id="@q" class="center" style="position:absolute;top:0;right:0;left:0;font-size:58px;font-weight:700;">كَيْفَ يَتَعَلَّمُ التِّلْمِيذُ الْإِعْرَابَ؟</div>
  <div style="position:absolute;top:130px;right:0;left:0;bottom:0;display:flex;gap:80px;justify-content:center;">
    <div id="@ex" class="card" style="width:760px;padding:30px 50px;">
      <div style="font-size:38px;color:var(--muted);">أَمْثِلَةٌ مُعْرَبَةٌ</div>
""" + "".join(SROW(i, *s) for i, s in enumerate(SENTS, 1)) + r"""
      <div id="@rule" class="pill t" style="margin-top:14px;font-size:42px;">الْفَاعِلُ يَأْتِي بَعْدَ الْفِعْلِ، وَيَكُونُ مَرْفُوعًا</div>
    </div>
    <div style="width:640px;display:flex;flex-direction:column;gap:26px;">
      <div id="@new" class="card" style="padding:30px 40px;border:4px dashed var(--orange);">
        <div style="font-size:38px;color:var(--orangeD);">جُمْلَةٌ جَدِيدَةٌ</div>
        <div style="font-size:54px;line-height:1.9;">سَافَرَ <span id="@nf" style="border-radius:10px;padding:0 8px;">الْأَبُ</span> إِلَى الْمَدِينَةِ</div>
        <div id="@nok" style="font-size:40px;color:var(--tealD);font-weight:700;">«الْأَبُ»: فَاعِلٌ مَرْفُوعٌ</div>
      </div>
    </div>
  </div>
</div>
<div id="@pb" class="stage" style="display:flex;justify-content:center;gap:200px;">
""" + col(*COLS[0], "x") + col(*COLS[1], "y") + r"""
  <svg class="full" viewBox="0 0 1700 760" style="pointer-events:none;">""" + "".join(
   f'<line id="@ln{i}" x1="720" y1="{y}" x2="980" y2="{y}" stroke="#9AA7AF" stroke-width="4" stroke-dasharray="14 10"/>' for i, y in ((1, 140), (2, 312), (3, 484))) + r"""</svg>
  <div id="@sum" class="center" style="position:absolute;bottom:0;right:0;left:0;"><div class="pill o" style="font-size:44px;">التِّلْمِيذُ يَتَعَلَّمُ مِنَ الْأَمْثِلَةِ، وَالْآلَةُ تَتَعَلَّمُ مِنَ الْبَيَانَاتِ</div></div>
</div>
""", r"""
up("q", A("q"));
up("ex", A("t1")); up("s1", A("ex") + 0.3); up("s2", A("ex") + 2.6); up("s3", A("ex") + 5.0);
tl.fromTo(q("ex .fa"), { backgroundColor: "rgba(0,180,216,0)" }, { backgroundColor: "rgba(0,180,216,0.25)", duration: 0.3, stagger: 0.3 }, A("t2") + 0.6);
pop("rule", A("t2") + 2.2);
up("new", A("t3") + 0.4);
tl.fromTo($("nf"), { backgroundColor: "rgba(255,112,67,0)" }, { backgroundColor: "rgba(255,112,67,0.25)", duration: 0.3 }, A("t3") + 1.8);
fade("nok", A("t3") + 2.6);
out("pa", A("m0") - 0.4);
tl.fromTo($("pb"), { opacity: 0 }, { opacity: 1, duration: 0.01 }, A("m0") - 0.05);
stag("xh,xt1,xd1,xt2,xd2,xt3", A("m0"), 0.12);
up("yh", A("m0") + 1.2);
up("ya1", A("a1")); fade("ln1", A("a1") + 0.6);
fade("yd1", A("a2") - 0.2); up("ya2", A("a2")); fade("ln2", A("a2") + 0.6);
fade("yd2", A("a3") - 0.2); up("ya3", A("a3")); fade("ln3", A("a3") + 0.6);
pop("sum", A("sum"));
""")

# ---------------------------------------------------------------- s04 stages
ROLES = [("k1", "الْبَيَانَاتُ", "أَمْثِلَةٌ كَثِيرَةٌ: نُصُوصٌ أَوْ صُوَرٌ أَوْ أَصْوَاتٌ."),
         ("k2", "التَّدْرِيبُ", "يَتَعَلَّمُ النِّظَامُ مِنَ الْبَيَانَاتِ، وَيَكْتَشِفُ الْعَلَاقَاتِ بَيْنَهَا."),
         ("k3", "النَّمُوذَجُ", "مَا يَنْتُجُ عَنِ التَّدْرِيبِ: بَرْنَامَجٌ «تَعَلَّمَ» الْقَاعِدَةَ."),
         ("k4", "الِاخْتِبَارُ", "نُجَرِّبُ النَّمُوذَجَ عَلَى أَمْثِلَةٍ جَدِيدَةٍ لَمْ يَرَهَا مِنْ قَبْلُ."),
         ("k5", "النَّتِيجَةُ", "تَوَقُّعٌ أَوْ تَصْنِيفٌ أَوْ إِجَابَةٌ يُقَدِّمُهَا النَّمُوذَجُ.")]
SCENES["s04"] = ('<div class="stage" style="display:flex;flex-direction:column;gap:34px;">'
 + '<div id="@intro" style="font-size:44px;color:var(--muted);text-align:center;">خَمْسُ مَرَاحِلَ مُتَتَابِعَةٍ</div>'
 + flow("f") + '<div class="card" style="overflow:hidden;">' + "".join(
   f'<div id="@r{k}" style="display:flex;align-items:center;border-top:{0 if i == 0 else 2}px solid var(--line);font-size:42px;"><div style="width:300px;padding:12px 30px;font-weight:700;color:var(--tealD);">{n}</div><div style="flex:1;padding:12px 30px;line-height:1.6;">{d}</div></div>'
   for i, (k, n, d) in enumerate(ROLES)) + '</div></div>', r"""
up("intro", A("intro"));
for (let i = 1; i <= 5; i++) {
  const k = "k" + i;
  pop("f" + k, A(k));
  up("r" + k, A(k) + 1.2);
  tl.to($("f" + k), { borderColor: "#FF7043", backgroundColor: "#FFEDE6", duration: 0.3 }, A(k));
  tl.to($("f" + k), { borderColor: "#00B4D8", backgroundColor: "#E3F6FA", duration: 0.3 }, E(k) + 0.2);
}
""")

# ---------------------------------------------------------------- s05 worked example
PHOTOS = [PHONE, LAPTOP, PHONE, LAPTOP, LAPTOP, PHONE]
LBL = ["هَاتِفٌ", "حَاسُوبٌ", "هَاتِفٌ", "حَاسُوبٌ", "حَاسُوبٌ", "هَاتِفٌ"]
SCENES["s05"] = ('<div class="stage">'
 + '<div id="@goal" class="center" style="position:absolute;top:-10px;right:0;left:0;"><div class="pill g" style="font-size:40px;">الْهَدَفُ: آلَةٌ تَعْرِفُ نَوْعَ الْجِهَازِ فِي الصُّورَةِ</div></div>'
 + '<div style="position:absolute;top:100px;right:0;left:0;">' + flow("f", w=230, h=100, fs=40) + '</div>'
 + '<div style="position:absolute;top:290px;right:0;left:0;bottom:0;display:flex;gap:40px;">'
 # data
 + '<div id="@data" class="card" style="width:560px;padding:20px;display:grid;grid-template-columns:repeat(3,1fr);gap:14px;align-content:start;">' + "".join(
   f'<div class="ph center" style="gap:4px;background:#F1F4F6;border-radius:14px;padding:10px;height:150px;">{p.format(w=80 if p is PHONE else 120).replace("width:80px", "width:44px")}<div style="font-size:30px;font-weight:700;">{l}</div></div>' for p, l in zip(PHOTOS, LBL)) + '</div>'
 # training + model
 + '<div style="flex:1;display:flex;flex-direction:column;gap:20px;align-items:center;">'
 + '<div id="@tr1" class="card" style="padding:16px 26px;font-size:36px;width:100%;"><b>الْهَاتِفُ:</b> صَغِيرٌ، وَلَهُ شَاشَةٌ فَقَطْ</div>'
 + '<div id="@tr2" class="card" style="padding:16px 26px;font-size:36px;width:100%;"><b>الْحَاسُوبُ:</b> لَهُ لَوْحَةُ مَفَاتِيحَ</div>'
 + '<div id="@md" class="center" style="width:300px;height:120px;border-radius:22px;background:var(--ink);color:#fff;font-size:46px;font-weight:700;">النَّمُوذَجُ</div>'
 + '</div>'
 # test + result
 + '<div style="width:420px;display:flex;flex-direction:column;gap:20px;align-items:center;">'
 + '<div id="@ts" class="card center" style="width:260px;height:200px;border:4px dashed var(--orange);gap:6px;">' + PHONE.format(w=60) + '<div style="font-size:30px;color:var(--orangeD);font-weight:700;">صُورَةٌ جَدِيدَةٌ</div></div>'
 + '<div id="@rs" class="pill t" style="font-size:50px;">هَذَا هَاتِفٌ</div>'
 + '</div></div>'
 + '<div id="@back" class="center" style="position:absolute;bottom:-100px;right:0;left:0;"><div class="pill o" style="font-size:40px;">إِذَا أَخْطَأَ: نَعُودُ إِلَى الْبَيَانَاتِ وَنُحَسِّنُهَا</div></div>'
 + '</div>', r"""
pop("goal", A("goal"));
stag("fk1,fk2,fk3,fk4,fk5", A("intro"), 0.15);
const hi = (k, t) => { tl.to($("fk1,fk2,fk3,fk4,fk5"), { borderColor: "#00B4D8", backgroundColor: "#E3F6FA", duration: 0.2 }, t);
  tl.to($(k), { borderColor: "#FF7043", backgroundColor: "#FFEDE6", duration: 0.3 }, t); };
hi("fk1", A("d")); fade("data", A("d")); stag("data .ph", A("d") + 1.2, 0.35);
hi("fk2", A("tr")); up("tr1", A("tr") + 1.6); up("tr2", A("tr") + 4.4);
hi("fk3", A("md")); pop("md", A("md") + 0.6);
hi("fk4", A("ts")); up("ts", A("ts") + 0.4);
hi("fk5", A("rs")); pop("rs", A("rs") + 0.6);
up("back", A("back") + 0.3);
tl.to($("fk1"), { borderColor: "#FF7043", backgroundColor: "#FFEDE6", duration: 0.3 }, A("back") + 2.4);
""")

# ---------------------------------------------------------------- s06 train/test
SCENES["s06"] = (r"""
<div class="stage" style="display:flex;flex-direction:column;gap:40px;">
  <div style="display:flex;gap:40px;">
    <div id="@d1" class="card def" style="flex:1;font-size:42px;padding:30px 40px;"><div class="def-t">بَيَانَاتُ التَّدْرِيبِ</div>الْبَيَانَاتُ الَّتِي يَتَعَلَّمُ مِنْهَا النَّمُوذَجُ، وَيَكْتَشِفُ فِيهَا الْأَنْمَاطَ.</div>
    <div id="@d2" class="card def" style="flex:1;font-size:42px;padding:30px 40px;border-right-color:var(--orange);"><div class="def-t" style="color:var(--orangeD);">بَيَانَاتُ الِاخْتِبَارِ</div>بَيَانَاتٌ جَدِيدَةٌ نَسْتَعْمِلُهَا لِتَقْيِيمِ النَّمُوذَجِ بَعْدَ تَدْرِيبِهِ.</div>
  </div>
  <div id="@bar" style="position:relative;">
    <div style="display:flex;gap:8px;">""" + "".join(f'<i id="@c{i}" class="cell" style="display:block;flex:1;height:110px;border-radius:8px;background:#C9D2D8;"></i>' for i in range(1, 21)) + r"""</div>
    <div style="display:flex;margin-top:16px;">
      <div id="@l80" style="flex:16;text-align:center;font-size:44px;font-weight:700;color:var(--tealD);">التَّدْرِيبُ <span class="latin">80%</span></div>
      <div id="@l20" style="flex:4;text-align:center;font-size:44px;font-weight:700;color:var(--orangeD);">الِاخْتِبَارُ <span class="latin">20%</span></div>
    </div>
  </div>
  <div style="display:flex;justify-content:center;gap:30px;align-items:center;">
    <div id="@e1" class="pill g"><span class="latin">1000</span>&nbsp;صُورَةٍ</div>
    <div id="@e2" class="pill t"><span class="latin">800</span>&nbsp;لِلتَّدْرِيبِ</div>
    <div id="@e3" class="pill o"><span class="latin">200</span>&nbsp;لِلِاخْتِبَارِ</div>
  </div>
  <div id="@nv" class="center" style="font-size:42px;font-weight:700;color:var(--orangeD);">صُوَرُ الِاخْتِبَارِ لَا يَرَاهَا النَّمُوذَجُ أَثْنَاءَ التَّدْرِيبِ</div>
</div>
""", r"""
up("d1", A("def1")); up("d2", A("def2"));
tl.fromTo(q("bar .cell"), { opacity: 0, scaleY: 0.2 }, { opacity: 1, scaleY: 1, duration: 0.3, stagger: 0.04 }, A("split"));
const cells = Array.from({ length: 16 }, (_, i) => $("c" + (i + 1))).join(",");
const tcells = [17, 18, 19, 20].map((i) => $("c" + i)).join(",");
tl.to(cells, { backgroundColor: "#00B4D8", duration: 0.25, stagger: 0.06 }, A("p80") + 0.4);
fade("l80", A("p80") + 1.2);
tl.to(tcells, { backgroundColor: "#FF7043", duration: 0.25, stagger: 0.1 }, A("p20") + 0.4);
fade("l20", A("p20") + 1.0);
pop("e1", A("ex") + 1.0); pop("e2", A("ex") + 3.2); pop("e3", A("ex") + 5.2);
up("nv", A("never"));
""")

# ---------------------------------------------------------------- s07 same examples
SCENES["s07"] = (r"""
<div class="stage" style="display:flex;flex-direction:column;gap:40px;">
  <div id="@q" class="center" style="font-size:54px;font-weight:700;">لَوِ اخْتَبَرْنَا بِالْأَمْثِلَةِ نَفْسِهَا...</div>
  <div style="display:flex;gap:50px;">
    <div id="@sa" class="card" style="flex:1;padding:34px 44px;border-top:10px solid var(--orange);display:flex;flex-direction:column;gap:18px;">
      <div style="font-size:38px;color:var(--orangeD);font-weight:700;">الْجُمْلَةُ نَفْسُهَا الَّتِي شُرِحَتْ فِي الْقِسْمِ</div>
      <div style="font-size:56px;">كَتَبَ التِّلْمِيذُ الدَّرْسَ</div>
      <div id="@mem" class="pill o" style="align-self:flex-start;font-size:42px;">يُجِيبُ مِنَ الذَّاكِرَةِ</div>
    </div>
    <div id="@sb" class="card" style="flex:1;padding:34px 44px;border-top:10px solid var(--teal);display:flex;flex-direction:column;gap:18px;">
      <div style="font-size:38px;color:var(--tealD);font-weight:700;">جُمْلَةٌ جَدِيدَةٌ</div>
      <div style="font-size:56px;">رَسَمَ الْفَنَّانُ اللَّوْحَةَ</div>
      <div id="@und" class="pill t" style="align-self:flex-start;font-size:42px;">يُجِيبُ مِنَ الْفَهْمِ</div>
    </div>
  </div>
  <div id="@mod" class="card center" style="padding:28px;font-size:48px;background:var(--tealL);border:3px solid var(--teal);"><span>وَكَذَلِكَ النَّمُوذَجُ: نَخْتَبِرُهُ بِبَيَانَاتٍ جَدِيدَةٍ، لِنَعْرِفَ هَلْ <b>فَهِمَ</b> حَقًّا</span></div>
</div>
""", r"""
up("q", A("q"));
up("sa", A("t") + 1.0); pop("mem", A("mem") + 0.4);
up("sb", A("new") + 0.6); pop("und", E("new") - 1.2);
up("mod", A("mod"));
""")

# ---------------------------------------------------------------- s08 diversity
def chart(pre, vals):
    mx = 500; H = 380
    bars = ""
    for i, (lbl, v, c) in enumerate(vals, 1):
        bars += (f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:10px;width:200px;">'
                 f'<div id="@{pre}v{i}" class="latin" style="font-size:44px;font-weight:900;">{v}</div>'
                 f'<div id="@{pre}b{i}" style="width:150px;height:{H * v / mx:.0f}px;background:{c};border-radius:10px 10px 0 0;transform-origin:50% 100%;"></div>'
                 f'<div style="font-size:40px;font-weight:700;height:60px;">{lbl}</div></div>')
    return f'<div style="display:flex;gap:40px;align-items:flex-end;border-bottom:4px solid var(--muted);padding:0 20px;">{bars}</div>'
SCENES["s08"] = ('<div class="stage" style="display:flex;flex-direction:column;gap:30px;">'
 + '<div id="@lrn" style="font-size:48px;">يَتَعَلَّمُ النَّمُوذَجُ <b>مِمَّا يَرَاهُ فَقَطْ</b>.</div>'
 + '<div id="@inc" style="font-size:44px;color:var(--muted);">بَيَانَاتٌ نَاقِصَةٌ أَوْ غَيْرُ مُتَوَازِنَةٍ ← تَعَلُّمٌ نَاقِصٌ</div>'
 + '<div style="display:flex;gap:70px;align-items:flex-end;">'
 + '<div id="@ch">' + chart("c", [("هَوَاتِفُ", 500, "#00B4D8"), ("حَوَاسِيبُ", 500, "#00B4D8"), ("أَلْوَاحٌ رَقْمِيَّةٌ", 100, "#FF7043")]) + '</div>'
 + '<div style="flex:1;display:flex;flex-direction:column;gap:22px;align-items:center;">'
 + '<div id="@few" class="pill o" style="font-size:40px;">صُوَرُ الْأَلْوَاحِ قَلِيلَةٌ جِدًّا</div>'
 + '<div id="@err" class="card center" style="padding:24px 30px;gap:14px;flex-direction:row;">' + TABLET.format(w=150)
 + '<div style="display:flex;flex-direction:column;gap:6px;"><div style="font-size:34px;color:var(--muted);">النَّمُوذَجُ يَقُولُ:</div><div style="font-size:46px;font-weight:700;position:relative;display:inline-block;">هَاتِفٌ كَبِيرٌ<div id="@stk" class="strike"></div></div></div></div>'
 + '<div id="@rep" class="pill o" style="font-size:46px;padding:16px 44px;background:var(--orange);color:#fff;">بَيَانَاتٌ غَيْرُ مُمَثِّلَةٍ</div>'
 + '<div id="@rep2" style="font-size:36px;color:var(--muted);">لَا تُمَثِّلُ الْوَاقِعَ تَمْثِيلًا كَامِلًا</div>'
 + '</div></div></div>', r"""
up("lrn", A("lrn")); up("inc", A("inc") + 0.4);
fade("ch", A("ex"));
for (let i = 1; i <= 3; i++) {
  tl.fromTo($("cb" + i), { scaleY: 0 }, { scaleY: 1, duration: 0.8, ease: "power2.out" }, A("b" + i) + 0.2);
  fade("cv" + i, A("b" + i) + 0.8);
}
pop("few", A("few"));
up("err", A("err") + 0.6); grow("stk", A("err") + 5.0, 0.4);
pop("rep", A("rep") + 0.8); fade("rep2", A("rep2"));
""")

# ---------------------------------------------------------------- s09 good data
SCENES["s09"] = ('<div class="stage" style="display:flex;gap:70px;align-items:center;">'
 + '<div style="flex:1;display:flex;flex-direction:column;gap:30px;">'
 + '<div id="@def" class="card def" style="font-size:50px;"><div class="def-t">الْبَيَانَاتُ الْجَيِّدَةُ</div><b>مُتَنَوِّعَةٌ</b> وَ<b>مُمَثِّلَةٌ</b></div>'
 + '<div id="@cov" style="font-size:44px;line-height:1.7;">تُغَطِّي مُخْتَلِفَ الْحَالَاتِ الَّتِي سَيُوَاجِهُهَا النِّظَامُ فِي الْوَاقِعِ.</div>'
 + '<div id="@ok" class="pill t" style="align-self:flex-start;">أَخْطَاءٌ أَقَلُّ</div>'
 + '<div id="@rem" class="card center" style="padding:24px;font-size:46px;font-weight:700;background:var(--tealL);border:3px solid var(--teal);">بَيَانَاتٌ جَيِّدَةٌ ← نَمُوذَجٌ جَيِّدٌ</div>'
 + '</div>'
 + '<div id="@ch">' + chart("c", [("هَوَاتِفُ", 500, "#00B4D8"), ("حَوَاسِيبُ", 500, "#00B4D8"), ("أَلْوَاحٌ رَقْمِيَّةٌ", 500, "#00B4D8")]) + '</div>'
 + '</div>', r"""
up("def", A("def")); up("cov", A("cov"));
fade("ch", A("def") + 0.6);
tl.fromTo($("cb3"), { scaleY: 0.2, backgroundColor: "#FF7043" }, { scaleY: 1, backgroundColor: "#00B4D8", duration: 1.6, ease: "power2.inOut" }, A("fix") + 2.0);
tl.fromTo($("cv3"), { opacity: 0 }, { opacity: 1, duration: 0.4 }, A("fix") + 3.6);
pop("ok", A("ok") + 2.0);
up("rem", A("rem"));
""")

# ---------------------------------------------------------------- s10 bias
CHAIN = [("c1", "بَيَانَاتٌ نَاقِصَةٌ<br>أَوْ مِنْ فِئَةٍ وَاحِدَةٍ"), ("c2", "نَمُوذَجٌ تَعَلَّمَ<br>صُورَةً نَاقِصَةً"), ("c3", "نَتَائِجُ مُنْحَازَةٌ<br>وَغَيْرُ عَادِلَةٍ")]
WAVE = lambda n, c, seed: '<div style="display:flex;gap:5px;align-items:center;height:60px;">' + "".join(f'<i style="display:block;width:8px;height:{h}px;background:{c};border-radius:4px;"></i>' for h in [((seed * 7 + i * 13) % 50) + 10 for i in range(n)]) + '</div>'
SCENES["s10"] = (r"""
<div id="@pa" class="stage center" style="gap:50px;">
  <div id="@q" style="font-size:90px;font-weight:700;color:var(--orangeD);">الِانْحِيَازُ الْخَوَارِزْمِيُّ</div>
  <div id="@def" class="card def" style="width:1550px;font-size:50px;border-right-color:var(--orange);"><div class="def-t" style="color:var(--orangeD);">تَعْرِيفٌ</div>
    نَتَائِجُ <b class="warn">غَيْرُ عَادِلَةٍ</b> أَوْ <b class="warn">غَيْرُ دَقِيقَةٍ</b>، سَبَبُهَا مُشْكِلَةٌ فِي <b>الْبَيَانَاتِ</b> أَوْ فِي <b>طَرِيقَةِ تَصْمِيمِ النِّظَامِ</b>.</div>
</div>
<div id="@pb" class="stage">
  <div style="display:flex;justify-content:center;align-items:center;gap:20px;">""" + ARR.format(w=80).join(
   f'<div id="@{k}" class="box" style="width:400px;min-height:150px;font-size:44px;font-family:Amiri,serif;font-weight:700;border-color:var(--orange);background:var(--orangeL);">{t}</div>' for k, t in CHAIN) + r"""</div>
  <div id="@ex" class="card" style="position:absolute;top:260px;right:120px;left:120px;padding:30px 50px;display:flex;flex-direction:column;gap:26px;">
    <div style="font-size:40px;color:var(--muted);">مِثَالٌ: نَمُوذَجٌ يَتَعَرَّفُ عَلَى الْكَلَامِ</div>
    <div style="display:flex;align-items:center;gap:30px;">
      <div style="width:420px;font-size:42px;font-weight:700;">تَدَرَّبَ عَلَى أَصْوَاتِ الْكِبَارِ فَقَطْ</div>
      <div style="display:flex;gap:30px;">""" + WAVE(16, "#00B4D8", 1) + WAVE(16, "#00B4D8", 2) + WAVE(16, "#00B4D8", 3) + r"""</div>
    </div>
    <div id="@kid" style="display:flex;align-items:center;gap:30px;">
      <div style="width:420px;font-size:42px;font-weight:700;color:var(--orangeD);">صَوْتُ طِفْلٍ</div>
      """ + WAVE(16, "#FF7043", 5) + r"""
      <div id="@kerr" class="pill o" style="font-size:40px;">يُخْطِئُ فِي الْفَهْمِ</div>
    </div>
  </div>
</div>
""", r"""
pop("q", A("q") + 1.6); up("def", A("def"));
out("pa", A("c1") - 0.4);
tl.fromTo($("pb"), { opacity: 0 }, { opacity: 1, duration: 0.01 }, A("c1") - 0.05);
pop("c1", A("c1")); pop("c2", A("c2")); pop("c3", A("c3"));
up("ex", A("ex1")); up("kid", A("ex2")); pop("kerr", A("ex2") + 2.2);
""")

# ---------------------------------------------------------------- s11 arabic example
SCENES["s11"] = (r"""
<div class="stage" style="display:flex;flex-direction:column;gap:34px;align-items:center;">
  <div id="@tr" class="card" style="display:flex;align-items:center;gap:30px;padding:22px 40px;">
    <svg viewBox="0 0 100 80" style="width:100px;"><rect x="4" y="4" width="92" height="72" rx="6" fill="#fff" stroke="#263238" stroke-width="4"/><rect x="14" y="14" width="34" height="24" fill="#9AA7AF"/><g stroke="#9AA7AF" stroke-width="4"><line x1="56" y1="18" x2="86" y2="18"/><line x1="56" y1="30" x2="86" y2="30"/><line x1="14" y1="50" x2="86" y2="50"/><line x1="14" y1="62" x2="86" y2="62"/></g></svg>
    <div style="font-size:44px;"><b>نَمُوذَجٌ لِتَصْحِيحِ الْأَخْطَاءِ</b> تَدَرَّبَ عَلَى نُصُوصٍ صَحَفِيَّةٍ حَدِيثَةٍ فَقَطْ</div>
  </div>
  <div id="@verse" class="card center" style="width:1500px;padding:40px 60px;gap:16px;border:4px solid var(--teal);">
    <div style="display:flex;justify-content:space-between;width:100%;font-size:64px;line-height:1.9;">
      <div><span id="@wa" class="flag">مِكَرٍّ</span> مِفَرٍّ مُقْبِلٍ مُدْبِرٍ مَعًا</div>
      <div>كَ<span id="@wb" class="flag">جُلْمُودِ</span> صَخْرٍ حَطَّهُ السَّيْلُ مِنْ عَلِ</div>
    </div>
    <div style="font-size:36px;color:var(--muted);">امْرُؤُ الْقَيْسِ — شِعْرٌ جَاهِلِيٌّ</div>
  </div>
  <div id="@flag" class="pill o" style="font-size:44px;">النَّمُوذَجُ يَعُدُّهَا أَخْطَاءً... وَهِيَ كَلِمَاتٌ فَصِيحَةٌ!</div>
  <div id="@why" class="card center" style="padding:24px 40px;font-size:46px;background:var(--tealL);border:3px solid var(--teal);"><span><b>السَّبَبُ:</b> لَمْ يَرَ هَذَا النَّوْعَ مِنَ النُّصُوصِ أَثْنَاءَ التَّدْرِيبِ.</span></div>
</div>
""", r"""
up("tr", A("tr"));
up("verse", A("give") + 1.0);
tl.fromTo($("wa,wb"), { textDecorationColor: "rgba(201,74,36,0)", backgroundColor: "rgba(255,112,67,0)" }, { textDecorationColor: "rgba(201,74,36,1)", backgroundColor: "rgba(255,112,67,0.22)", duration: 0.4, stagger: 0.8 }, A("flag") + 3.2);
pop("flag", A("flag") + 1.0);
up("why", A("why"));
""")

# ---------------------------------------------------------------- s12 reduce bias
RED = [("r1", "نَجْمَعُ بَيَانَاتٍ <b>مُتَنَوِّعَةً</b> تُمَثِّلُ جَمِيعَ الْفِئَاتِ وَالْحَالَاتِ."),
       ("r2", "نُوَازِنُ بَيْنَ <b>عَدَدِ الْأَمْثِلَةِ</b> فِي كُلِّ فِئَةٍ."),
       ("r3", "نَخْتَبِرُ النَّمُوذَجَ عَلَى <b>حَالَاتٍ مُخْتَلِفَةٍ</b>، وَنُرَاجِعُ أَخْطَاءَهُ.")]
SCENES["s12"] = ('<div class="stage" style="display:flex;flex-direction:column;gap:26px;">' + "".join(
 f'<div id="@{k}" class="card" style="display:flex;align-items:center;gap:30px;padding:22px 40px;font-size:46px;"><span class="latin" style="flex:none;width:70px;height:70px;border-radius:18px;background:var(--tealD);color:#fff;font-weight:900;font-size:36px;display:flex;align-items:center;justify-content:center;">{i}</span><span>{t}</span></div>'
 for i, (k, t) in enumerate(RED, 1))
 + '<div id="@warn" class="card" style="margin-top:20px;padding:26px 44px;border:4px solid var(--orange);background:var(--orangeL);">'
 + '<div style="font-size:40px;font-weight:700;color:var(--orangeD);">انْتَبِهْ!</div>'
 + '<div style="font-size:46px;">لَا يَكْفِي أَنْ نَقُولَ: <span style="position:relative;display:inline-block;">«النَّمُوذَجُ أَعْطَى النَّتِيجَةَ، إِذَنْ هِيَ صَحِيحَةٌ»<div id="@stk" class="strike"></div></span></div></div>'
 + '<div id="@refl" class="center" style="font-size:48px;font-weight:700;"><span>النَّمُوذَجُ <span style="color:var(--tealD)">يَعْكِسُ</span> بَيَانَاتِهِ، بِمَا فِيهَا مِنْ نَقْصٍ</span></div>'
 + '</div>', r"""
for (let i = 1; i <= 3; i++) up("r" + i, A("r" + i));
up("warn", A("warn")); grow("stk", E("warn") + 0.1, 0.5);
pop("refl", A("refl") + 0.4);
""")

# ---------------------------------------------------------------- s13 quiz
QZ = [("نَخْتَبِرُ النَّمُوذَجَ بِالْبَيَانَاتِ نَفْسِهَا الَّتِي تَدَرَّبَ عَلَيْهَا.", 0, "نَخْتَبِرُهُ بِبَيَانَاتٍ جَدِيدَةٍ لَمْ يَرَهَا."),
      ("نُخَصِّصُ الْجُزْءَ الْأَكْبَرَ مِنَ الْبَيَانَاتِ لِلتَّدْرِيبِ.", 1, ""),
      ("الْبَيَانَاتُ غَيْرُ الْمُتَوَازِنَةِ قَدْ تُؤَدِّي إِلَى الِانْحِيَازِ.", 1, ""),
      ("نَتِيجَةُ النَّمُوذَجِ صَحِيحَةٌ دَائِمًا، لِأَنَّهَا صَادِرَةٌ عَنْ آلَةٍ.", 0, "النَّمُوذَجُ يَعْكِسُ مَا فِي بَيَانَاتِهِ مِنْ نَقْصٍ.")]
SCENES["s13"] = (r"""
<div class="stage center" style="gap:36px;">
  <div id="@intro" style="font-size:52px;color:var(--muted);">قُلْ: <b>صَحِيحٌ</b> أَوْ <b class="warn">خَطَأٌ</b></div>
  <div style="display:flex;gap:22px;">""" + "".join(f'<i id="@dot{i}" style="display:block;width:30px;height:30px;border-radius:50%;background:var(--line);"></i>' for i in range(1, 5)) + r"""</div>
  <div style="position:relative;width:1500px;height:500px;">""" + "".join(f"""
    <div id="@q{i}" class="card center" style="position:absolute;inset:0;padding:40px 70px;gap:30px;">
      <div style="font-size:38px;color:var(--muted);">الْعِبَارَةُ <span class="latin">{i}</span></div>
      <div style="font-size:62px;line-height:1.7;">{s}</div>
      <div style="width:900px;height:14px;border-radius:7px;background:#E8ECEF;overflow:hidden;position:relative;"><div id="@bar{i}" style="position:absolute;inset:0;background:var(--teal);transform-origin:100% 50%;"></div></div>
      <div id="@ans{i}" class="pill {'t' if ok else 'o'}" style="font-size:64px;padding:12px 70px;">{'صَحِيحٌ' if ok else 'خَطَأٌ'}</div>
      {f'<div id="@why{i}" style="font-size:42px;color:var(--orangeD);">{why}</div>' if why else ''}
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
  tl.to($("dot" + i), { backgroundColor: [1, 4].includes(i) ? "#C94A24" : "#00788F", duration: 0.3 }, a);
}
up("why1", A("a1") + 0.8); up("why4", A("a4") + 0.8);
""")

# ---------------------------------------------------------------- s14 summary
PTS = [("p1", "تَتَعَلَّمُ الْآلَةُ مِنَ <b>الْبَيَانَاتِ</b>، كَمَا يَتَعَلَّمُ التِّلْمِيذُ مِنَ الْأَمْثِلَةِ."),
       ("p2", "الْبَيَانَاتُ ← التَّدْرِيبُ ← النَّمُوذَجُ ← الِاخْتِبَارُ ← النَّتِيجَةُ."),
       ("p3", "نَخْتَبِرُ النَّمُوذَجَ دَائِمًا بِبَيَانَاتٍ <b>جَدِيدَةٍ</b> لَمْ يَرَهَا."),
       ("p4", "الْبَيَانَاتُ النَّاقِصَةُ تُؤَدِّي إِلَى <b>الِانْحِيَازِ</b>، فَنَحْتَاجُ بَيَانَاتٍ مُتَنَوِّعَةً وَمُمَثِّلَةً.")]
SCENES["s14"] = ('<div id="@pa" class="stage" style="display:flex;flex-direction:column;justify-content:center;gap:28px;">' + "".join(
 f'<div id="@{k}" class="card" style="padding:26px 44px;font-size:48px;line-height:1.6;border-right:12px solid var(--teal);">{t}</div>' for k, t in PTS) + '</div>'
 + net_svg(31).replace('id="@net"', 'id="@net2"') + r"""
<div id="@pb" class="full center" style="gap:34px;">
  <div style="font-size:48px;color:var(--muted);">شُكْرًا عَلَى الْمُتَابَعَةِ!</div>
  <div class="pill t" style="font-size:40px;">نَلْتَقِي فِي الدَّرْسِ الثَّالِثِ</div>
  <div style="font-size:96px;font-weight:700;line-height:1.5;">التَّفَاعُلُ الْفَعَّالُ مَعَ الذَّكَاءِ الِاصْطِنَاعِيِّ</div>
  <div style="width:460px;height:9px;border-radius:5px;background:var(--orange);"></div>
  <div style="font-size:44px;font-weight:700;">الْأُسْتَاذُ: د. بِنْ عَبْدِ الرَّزَّاقِ يُوسُف</div>
  <div style="font-size:36px;color:var(--muted);">الْمَدْرَسَةُ الْعُلْيَا لِلْأَسَاتِذَةِ بِبُوزَرِيعَةَ — مُلْحَقَةُ بُومَرْدَاسَ</div>
</div>
""", r"""
for (let i = 1; i <= 4; i++) up("p" + i, A("p" + i) + 0.2);
out("pa", A("bye") - 0.4);
tl.fromTo($("net2"), { opacity: 0 }, { opacity: 0.5, duration: 1.0 }, A("bye"));
tl.fromTo($("pb"), { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.8, ease: "power3.out" }, A("bye"));
""")

EXTRA_CSS = """
#root .flag{border-radius:10px;padding:0 6px;text-decoration:underline wavy;text-decoration-thickness:4px;text-underline-offset:18px;}
#root .box{line-height:1.5;}
"""
import hfbase
hfbase.CSS += EXTRA_CSS
assemble(SCENES, TITLES, T, PROJ, CHAP)
