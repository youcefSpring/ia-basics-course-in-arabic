"""Generate the HyperFrames project for dars4 (child voice, fully vocalised text).
Run after tts.py: python3 build.py"""
import json, os
import hfbase
from hfbase import net_svg, assemble

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.join(HERE, "project")
T = json.load(open(os.path.join(PROJ, "assets/voice/timings.json")))
CHAP = 4.5
SCHOOL = "الْمَدْرَسَةُ الْعُلْيَا لِلْأَسَاتِذَةِ بِبُوزَرِيعَةَ — مُلْحَقَةُ بُومَرْدَاسَ"
PROF = "الْأُسْتَاذُ: د. بِنْ عَبْدِ الرَّزَّاقِ يُوسُف"

TITLES = {
 "s01": "الْأَخْلَاقِيَّاتُ فِي الذَّكَاءِ الِاصْطِنَاعِيِّ",
 "s02": "أَهْدَافُ الدَّرْسِ",
 "s03": "لِمَاذَا نَتَحَدَّثُ عَنِ الْأَخْلَاقِيَّاتِ؟",
 "s04": "ثَلَاثَةُ مَبَادِئَ أَسَاسِيَّةٍ",
 "s05": "تَعْرِيفُ الْمَبَادِئِ",
 "s06": "الِانْتِحَالُ الْعِلْمِيُّ",
 "s07": "حَالَةٌ لِلتَّحْلِيلِ",
 "s08": "مِقْيَاسُ الِاسْتِعْمَالِ",
 "s09": "أَمْثِلَةٌ عَلَى الْمِقْيَاسِ",
 "s10": "كَيْفَ أَكْتُبُ جُمْلَةَ إِفْصَاحٍ؟",
 "s11": "قَاعِدَةٌ لِتَلَامِيذِكَ",
 "s12": "قَوَاعِدُ ذَهَبِيَّةٌ لِلِاسْتِعْمَالِ الْأَخْلَاقِيِّ",
 "s13": "اخْتَبِرْ فَهْمَكَ",
 "s14": "خُلَاصَةُ الدَّرْسِ",
}

# principles: colour, light
PR = {"res": ("الْمَسْؤُولِيَّةُ", "#00788F", "#E3F6FA"), "tra": ("الشَّفَافِيَّةُ", "#2E7D32", "#E6F4E7"), "dis": ("الْإِفْصَاحُ", "#B26A00", "#FFF1DC")}
GOOD, MID, BAD = "#2E7D32", "#B26A00", "#C94A24"
hfbase.CSS += """
#root .box{line-height:1.5;}
#root .seg{border-radius:10px;padding:0 6px;}
#root .verdict{display:inline-flex;align-items:center;justify-content:center;padding:6px 26px;border-radius:999px;font-weight:700;font-size:36px;border:3px solid;}
"""
ARR = '<svg class="arrow" viewBox="0 0 110 40" style="width:{w}px;flex:none;"><path d="M105 20 H12 M30 4 L10 20 L30 36" stroke="#5F6B73" stroke-width="7" fill="none" stroke-linecap="round"/></svg>'
PERSON = '<svg viewBox="0 0 120 150" style="width:{w}px;"><circle cx="60" cy="38" r="30" fill="{c}"/><path d="M10 150 Q10 80 60 80 Q110 80 110 150Z" fill="{c}"/></svg>'

def verdict(t, c):
    return f'<span class="verdict" style="color:{c};border-color:{c};background:#fff;">{t}</span>'

SCENES = {}

# ---------------------------------------------------------------- s01 title
SCENES["s01"] = (net_svg(61) + f"""
<div class="full center" style="gap:26px;">
  <div id="@inst" style="font-size:40px;color:var(--muted);">{SCHOOL}</div>
  <div id="@prof" style="font-size:44px;font-weight:700;color:var(--ink);">{PROF}</div>
  <div id="@mod" class="pill t" style="font-size:40px;">مِقْيَاسُ أَسَاسِيَّاتِ الذَّكَاءِ الِاصْطِنَاعِيِّ · دَرْسُ الْفَصْلِ الرَّابِعِ</div>
  <h1 id="@title" style="font-size:118px;font-weight:700;line-height:1.5;margin-top:6px;">
    <span class="w">الْأَخْلَاقِيَّاتُ</span> <span class="w">فِي</span> <span class="w">الذَّكَاءِ</span> <span class="w" style="color:var(--tealD)">الِاصْطِنَاعِيِّ</span></h1>
  <div id="@rule" style="width:520px;height:9px;border-radius:5px;background:var(--orange);"></div>
  <div style="display:flex;gap:22px;">
    <span id="@w1" class="pill t">الْمَسْؤُولِيَّةُ</span><span id="@w2" class="pill t">الشَّفَافِيَّةُ</span><span id="@w3" class="pill t">الْإِفْصَاحُ</span><span id="@w4" class="pill t">الْأَمَانَةُ الْعِلْمِيَّةُ</span>
  </div>
</div>
""", r"""
tl.fromTo($("net") + " .nd", { opacity: 0, scale: 0, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.6, stagger: 0.05, ease: "back.out(2)" }, 0);
tl.fromTo($("net") + " .nl", { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: 1.2, stagger: 0.04, ease: "power1.inOut" }, 0.5);
up("inst", A("hi")); up("prof", A("hi") + 0.6); up("mod", A("hi") + 1.2);
stag("title .w", A("wel") + 2.4, 0.25, 0.7);
grow("rule", A("wel") + 4.0, 0.8);
for (let i = 1; i <= 4; i++) pop("w" + i, A("sub") + 2.2 + (i - 1) * 1.2);
""")

# ---------------------------------------------------------------- s02 goals
GOALS = ["تُعَرِّفَ الْمَسْؤُولِيَّةَ وَالشَّفَافِيَّةَ وَالْإِفْصَاحَ.",
         "تُمَيِّزَ بَيْنَ الِاسْتِعْمَالِ الْمَقْبُولِ وَالِاسْتِعْمَالِ الْمَرْفُوضِ.",
         "تُعَرِّفَ الِانْتِحَالَ الْعِلْمِيَّ وَالِانْتِحَالَ بِالذَّكَاءِ الِاصْطِنَاعِيِّ.",
         "تَكْتُبَ جُمْلَةَ إِفْصَاحٍ بَسِيطَةً فِي عَمَلِكَ."]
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

# ---------------------------------------------------------------- s03 why ethics
PEN = '<svg viewBox="0 0 200 40" style="width:220px;"><path d="M10 20 L40 8 H180 a12 12 0 0 1 0 24 H40 Z" fill="#263238"/><path d="M10 20 L40 8 V32 Z" fill="#FFB199"/><rect x="150" y="8" width="8" height="24" fill="#9AA7AF"/></svg>'
SCENES["s03"] = (r"""
<div id="@pa" class="stage">
  <div style="display:flex;justify-content:center;gap:40px;align-items:center;">
    <div id="@tool" class="card center" style="padding:22px 40px;gap:6px;border:3px solid var(--ink);">
      <svg viewBox="0 0 80 80" style="width:80px;"><circle cx="40" cy="40" r="16" fill="none" stroke="#263238" stroke-width="8"/><g stroke="#263238" stroke-width="10" stroke-linecap="round"><line x1="40" y1="6" x2="40" y2="16"/><line x1="40" y1="64" x2="40" y2="74"/><line x1="6" y1="40" x2="16" y2="40"/><line x1="64" y1="40" x2="74" y2="40"/><line x1="16" y1="16" x2="23" y2="23"/><line x1="57" y1="57" x2="64" y2="64"/><line x1="16" y1="64" x2="23" y2="57"/><line x1="57" y1="23" x2="64" y2="16"/></g></svg>
      <div style="font-size:40px;font-weight:700;">أَدَاةٌ قَوِيَّةٌ وَسَرِيعَةٌ</div></div>
    <div id="@dec" class="pill g" style="font-size:40px;">لَا تُقَرِّرُ وَحْدَهَا كَيْفَ نَسْتَعْمِلُهَا</div>
  </div>
  <div style="position:absolute;top:250px;right:0;left:0;display:flex;justify-content:center;align-items:center;gap:60px;">
    <div id="@c1" class="card" style="width:400px;padding:24px;text-align:center;font-size:46px;font-weight:700;color:var(--tealD);border:4px solid var(--teal);background:var(--tealL);">بِأَمَانَةٍ</div>
    <div id="@hum" class="center" style="gap:8px;">""" + PERSON.format(w=110, c="#263238") + r"""<div style="font-size:40px;font-weight:700;">الْإِنْسَانُ يَخْتَارُ</div></div>
    <div id="@c2" class="card" style="width:400px;padding:24px;text-align:center;font-size:46px;font-weight:700;color:var(--orangeD);border:4px solid var(--orange);background:var(--orangeL);">لِلْغِشِّ</div>
  </div>
  <div id="@pen" class="card" style="position:absolute;bottom:0;right:160px;left:160px;padding:22px 40px;display:flex;align-items:center;gap:40px;">""" + PEN + r"""
    <div style="font-size:42px;line-height:1.6;">مِثْلَ الْقَلَمِ: <b>دَرْسٌ مُفِيدٌ</b>، أَوْ <b class="warn">غِشٌّ فِي الِامْتِحَانِ</b></div>
  </div>
</div>
<div id="@pb" class="stage center" style="gap:40px;">
  <div id="@tch" style="display:flex;align-items:flex-end;gap:30px;">""" + PERSON.format(w=150, c="#00788F")
 + "".join(f'<span class="kid">{PERSON.format(w=80, c="#9AA7AF")}</span>' for _ in range(4)) + r"""</div>
  <div id="@m1" style="font-size:60px;font-weight:700;">أُسْتَاذُ الْمُسْتَقْبَلِ <span style="color:var(--tealD)">قُدْوَةٌ</span> لِتَلَامِيذِهِ</div>
  <div id="@m2" class="pill t" style="font-size:44px;">سُلُوكُهُ مَعَ الْأَدَوَاتِ دَرْسٌ فِي حَدِّ ذَاتِهِ</div>
  <div id="@m3" style="font-size:42px;color:var(--muted);">يَتَعَلَّمُ التِّلْمِيذُ مِمَّا يَرَاهُ، أَكْثَرَ مِمَّا يَسْمَعُهُ</div>
</div>
""", r"""
up("tool", A("tool")); pop("dec", A("dec") + 0.4);
up("hum", A("hum")); pop("c1", A("ch1")); pop("c2", A("ch2"));
up("pen", A("pen") + 0.4);
out("pa", A("m1") - 0.4);
tl.fromTo($("pb"), { opacity: 0 }, { opacity: 1, duration: 0.01 }, A("m1") - 0.05);
fade("tch", A("m1")); stag("tch .kid", A("m1") + 0.4, 0.15);
up("m1", A("m1") + 0.6); pop("m2", A("m2") + 0.4); up("m3", A("m3"));
""")

# ---------------------------------------------------------------- s04 three pillars
PILL = [("p1", "res", "أَنَا مَسْؤُولٌ عَمَّا أُقَدِّمُهُ"), ("p2", "tra", "أُوَضِّحُ كَيْفَ اسْتَعْمَلْتُ الْأَدَاةَ"), ("p3", "dis", "أُصَرِّحُ بِاسْتِعْمَالِهَا")]
SCENES["s04"] = ('<div class="stage center">'
 + '<div id="@bld" style="position:relative;width:1300px;height:690px;">'
 + '<svg id="@roof" viewBox="0 0 1300 170" style="position:absolute;top:0;left:0;width:1300px;height:170px;"><path d="M0 170 L650 0 L1300 170Z" fill="#6A4C93"/></svg>'
 + '<div id="@rooft" class="center" style="position:absolute;top:80px;right:0;left:0;color:#fff;font-size:46px;font-weight:700;">الِاسْتِعْمَالُ الْأَخْلَاقِيُّ</div>'
 + '<div style="position:absolute;top:190px;right:40px;left:40px;display:flex;justify-content:space-between;">' + "".join(
   f'<div id="@{k}" class="center" style="width:340px;height:400px;border-radius:10px;border:6px solid {PR[p][1]};background:{PR[p][2]};gap:20px;padding:20px;"><div style="font-size:54px;font-weight:700;color:{PR[p][1]};">{PR[p][0]}</div><div style="font-size:38px;line-height:1.5;">{t}</div></div>' for k, p, t in PILL) + '</div>'
 + '<div id="@base" style="position:absolute;bottom:40px;right:0;left:0;height:40px;border-radius:8px;background:#9AA7AF;"></div>'
 + '</div></div>', r"""
grow("base", A("intro") + 0.3, 0.8);
for (let i = 1; i <= 3; i++) tl.fromTo($("p" + i), { opacity: 0, scaleY: 0, transformOrigin: "50% 100%" }, { opacity: 1, scaleY: 1, duration: 0.6, ease: "power3.out" }, A("p" + i));
tl.fromTo($("roof") + "," + $("rooft"), { opacity: 0, y: -60 }, { opacity: 1, y: 0, duration: 0.7, ease: "bounce.out" }, E("p3") + 0.2);
tl.to($("p3"), { rotation: -8, x: -40, opacity: 0.4, duration: 0.6, ease: "power2.in" }, A("roof") + 1.2);
tl.to($("roof") + "," + $("rooft"), { rotation: -4, y: 30, duration: 0.6, ease: "power2.in" }, A("roof") + 1.4);
tl.to($("p3"), { rotation: 0, x: 0, opacity: 1, duration: 0.5 }, E("roof") + 0.2);
tl.to($("roof") + "," + $("rooft"), { rotation: 0, y: 0, duration: 0.5 }, E("roof") + 0.3);
""")

# ---------------------------------------------------------------- s05 definitions
DEFS = [("res", "d1", "e1", "الْمُسْتَخْدِمُ مَسْؤُولٌ عَنِ اسْتِعْمَالِ الْأَدَاةِ، وَعَنْ كُلِّ مَعْلُومَةٍ يَعْتَمِدُ عَلَيْهَا.", "أَتَحَقَّقُ مِنْ قَائِلِ بَيْتٍ اقْتَرَحَتْهُ الْأَدَاةُ قَبْلَ وَضْعِهِ فِي دَرْسِي."),
        ("tra", "d2", "e2", "تَوْضِيحُ طَرِيقَةِ اسْتِعْمَالِ الذَّكَاءِ الِاصْطِنَاعِيِّ عِنْدَ الْحَاجَةِ.", "أَذْكُرُ أَنِّي اسْتَعْمَلْتُ الْأَدَاةَ لِاقْتِرَاحِ خُطَّةِ الْبَحْثِ فَقَطْ."),
        ("dis", "d3", "e3", "التَّصْرِيحُ بِاسْتِعْمَالِ الْأَدَاةِ عِنْدَمَا يَكُونُ ذَلِكَ مَطْلُوبًا أَوْ مُنَاسِبًا.", "جُمْلَةٌ فِي آخِرِ الْبَحْثِ أُصَرِّحُ فِيهَا بِاسْتِعْمَالِ الْأَدَاةِ.")]
SCENES["s05"] = ('<div id="@pa" class="stage" style="display:flex;gap:34px;">' + "".join(
 f'<div id="@{d}" class="card" style="flex:1;padding:30px 34px;border-top:12px solid {PR[p][1]};display:flex;flex-direction:column;gap:20px;">'
 f'<div style="font-size:52px;font-weight:700;color:{PR[p][1]};">{PR[p][0]}</div>'
 f'<div style="font-size:40px;line-height:1.7;">{t}</div>'
 f'<div id="@{e}" style="margin-top:auto;padding:18px 22px;border-radius:14px;background:{PR[p][2]};font-size:36px;line-height:1.6;"><b style="color:{PR[p][1]};">مِثَالٌ:</b> {x}</div></div>'
 for p, d, e, t, x in DEFS) + '</div>'
 + r"""<div id="@pb" class="stage center" style="gap:50px;">
  <div id="@w1" class="card" style="width:1500px;padding:40px 60px;border:5px solid var(--orange);background:var(--orangeL);">
    <div style="font-size:48px;font-weight:700;color:var(--orangeD);">انْتَبِهْ!</div>
    <div style="font-size:52px;line-height:1.7;">الِاسْتِعَانَةُ بِالذَّكَاءِ الِاصْطِنَاعِيِّ <b class="warn">لَا تَنْقُلُ الْمَسْؤُولِيَّةَ</b> إِلَى الْأَدَاةِ.</div>
  </div>
  <div id="@w2" style="display:flex;align-items:center;gap:40px;font-size:50px;font-weight:700;">
    <span>مَعْلُومَةٌ خَاطِئَةٌ</span>""" + ARR.format(w=90) + r"""<span class="pill t" style="font-size:50px;">أَنْتَ الْمَسْؤُولُ</span><span class="pill g" style="font-size:44px;position:relative;">لَا الْأَدَاةُ<div id="@stk" class="strike"></div></span>
  </div>
</div>
""", r"""
for (let i = 1; i <= 3; i++) { up("d" + i, A("d" + i)); up("e" + i, A("e" + i)); }
out("pa", A("w1") - 0.4);
tl.fromTo($("pb"), { opacity: 0 }, { opacity: 1, duration: 0.01 }, A("w1") - 0.05);
up("w1", A("w1")); up("w2", A("w2")); grow("stk", E("w2") - 0.6, 0.4);
""")

# ---------------------------------------------------------------- s06 plagiarism
SCENES["s06"] = (r"""
<div id="@pa" class="stage center" style="gap:40px;">
  <div id="@q" style="font-size:70px;font-weight:700;">مَا الِانْتِحَالُ الْعِلْمِيُّ؟</div>
  <div id="@d1" class="card def" style="width:1550px;border-right-color:var(--orange);"><div class="def-t" style="color:var(--orangeD);">الِانْتِحَالُ الْعِلْمِيُّ</div>أَنْ يَنْسُبَ الشَّخْصُ إِلَى نَفْسِهِ عَمَلًا أَوْ أَفْكَارًا لَيْسَتْ لَهُ، <b class="warn">دُونَ ذِكْرِ مَصْدَرِهَا</b>.</div>
  <div id="@d2" class="card def" style="width:1550px;border-right-color:var(--orange);"><div class="def-t" style="color:var(--orangeD);">الِانْتِحَالُ بِالذَّكَاءِ الِاصْطِنَاعِيِّ <span class="latin" style="font-size:32px;color:var(--muted);">(AI-Plagiarism)</span></div>أَنْ يَنْسَخَ الطَّالِبُ نَصًّا أَنْتَجَتْهُ الْأَدَاةُ، وَيُقَدِّمَهُ عَلَى أَنَّهُ <b class="warn">عَمَلُهُ الشَّخْصِيُّ</b>.</div>
  <div id="@same" class="pill o" style="font-size:44px;">انْتِحَالٌ، حَتَّى لَوْ لَمْ يَكُنِ الْمَصْدَرُ إِنْسَانًا</div>
</div>
<div id="@pb" class="stage" style="display:flex;gap:50px;align-items:center;">
  <div id="@x1" class="card" style="flex:1;padding:34px 40px;display:flex;flex-direction:column;gap:22px;">
    <div style="display:flex;align-items:center;gap:20px;font-size:40px;"><svg viewBox="0 0 80 100" style="width:70px;"><path d="M6 4 H74 V96 H6Z" fill="#E3F6FA" stroke="#263238" stroke-width="5"/><g stroke="#263238" stroke-width="5"><line x1="18" y1="26" x2="62" y2="26"/><line x1="18" y1="44" x2="62" y2="44"/><line x1="18" y1="62" x2="50" y2="62"/></g></svg>فِقْرَةٌ مِنْ كِتَابٍ، دُونَ ذِكْرِ مُؤَلِّفِهِ</div>
    <span class="pill o" style="align-self:flex-start;font-size:42px;">انْتِحَالٌ عِلْمِيٌّ</span>
  </div>
  <div id="@x2" class="card" style="flex:1;padding:34px 40px;display:flex;flex-direction:column;gap:22px;">
    <div style="display:flex;align-items:center;gap:20px;font-size:40px;"><svg viewBox="0 0 80 80" style="width:70px;"><rect x="4" y="4" width="72" height="72" rx="16" fill="#263238"/><path d="M40 16 L46 34 L64 40 L46 46 L40 64 L34 46 L16 40 L34 34Z" fill="#7FD3E6"/></svg>مَقَالٌ كَتَبَتْهُ الْأَدَاةُ، يُقَدَّمُ بِاسْمِي</div>
    <span class="pill o" style="align-self:flex-start;font-size:42px;">انْتِحَالٌ بِالذَّكَاءِ الِاصْطِنَاعِيِّ</span>
  </div>
</div>
""", r"""
pop("q", A("q")); up("d1", A("d1")); up("d2", A("d2")); pop("same", A("same") + 0.6);
out("pa", A("x1") - 0.4);
tl.fromTo($("pb"), { opacity: 0 }, { opacity: 1, duration: 0.01 }, A("x1") - 0.05);
up("x1", A("x1")); up("x2", A("x2"));
""")

# ---------------------------------------------------------------- s07 case analysis
SCENES["s07"] = (r"""
<div class="stage" style="display:flex;gap:50px;">
  <div style="width:760px;display:flex;flex-direction:column;gap:24px;">
    <div id="@case" class="card" style="padding:30px 40px;">
      <div style="font-size:38px;color:var(--muted);">الْحَالَةُ</div>
      <div style="display:flex;align-items:center;gap:20px;margin:14px 0;">
        <div class="center" style="width:130px;height:130px;border-radius:24px;background:var(--ink);"><svg viewBox="0 0 80 80" style="width:70px;"><path d="M40 6 L48 32 L74 40 L48 48 L40 74 L32 48 L6 40 L32 32Z" fill="#7FD3E6"/></svg></div>
        """ + ARR.format(w=70) + r"""
        <div class="card" style="width:200px;height:150px;padding:14px;position:relative;"><div class="lines"><i style="width:100%"></i><i style="width:90%"></i><i style="width:95%"></i></div>
          <div id="@tag" class="pill o" style="position:absolute;bottom:-20px;left:-20px;font-size:30px;padding:6px 18px;">بِاسْمِ الطَّالِبِ</div></div>
      </div>
      <div style="font-size:40px;line-height:1.7;">نَسَخَ طَالِبٌ بَحْثًا كَامِلًا مِنْ أَدَاةٍ، وَكَتَبَ اسْمَهُ عَلَيْهِ، وَقَدَّمَهُ لِلْأُسْتَاذِ.</div>
    </div>
    <div id="@q" class="center"><div class="pill g" style="font-size:48px;">هَلْ هَذَا عَمَلٌ أَخْلَاقِيٌّ؟</div></div>
  </div>
  <div style="flex:1;display:flex;flex-direction:column;gap:22px;">
    <div id="@no" class="center" style="padding:16px;border-radius:20px;background:var(--orange);color:#fff;font-size:60px;font-weight:700;">انْتِحَالٌ</div>
""" + "".join(f'<div id="@r{i}" class="card" style="padding:18px 30px;font-size:42px;border-right:10px solid var(--orange);">{t}</div>' for i, t in enumerate(["الْعَمَلُ لَيْسَ عَمَلَهُ.", "لَمْ يَتَحَقَّقْ مِنْ صِحَّتِهِ.", "لَمْ يُصَرِّحْ بِمَصْدَرِهِ."], 1)) + r"""
    <div id="@fix" class="card" style="padding:22px 30px;font-size:38px;line-height:1.7;background:var(--tealL);border:3px solid var(--teal);"><b>الصَّوَابُ:</b> يَفْهَمُ وَيَجْمَعُ الْأَفْكَارَ بِالْأَدَاةِ، ثُمَّ يَكْتُبُ بِنَفْسِهِ، وَيُصَرِّحُ.</div>
    <div id="@ok" class="center" style="font-size:40px;font-weight:700;color:var(--tealD);">مِنَ الِانْتِحَالِ إِلَى الِاسْتِعْمَالِ الْأَمِينِ</div>
  </div>
</div>
""", r"""
up("case", A("case")); tl.fromTo(q("case .lines i"), { scaleX: 0 }, { scaleX: 1, duration: 0.4, stagger: 0.2 }, A("case") + 1.0);
pop("tag", A("case") + 4.0);
pop("q", A("q"));
pop("no", A("no"));
for (let i = 1; i <= 3; i++) up("r" + i, A("r" + i));
up("fix", A("fix")); fade("ok", A("ok"));
""")

# ---------------------------------------------------------------- s08 scale
SCENES["s08"] = (r"""
<div class="stage">
  <div id="@bar" style="position:absolute;top:150px;right:40px;left:40px;height:50px;border-radius:25px;background:linear-gradient(to left,#2E7D32,#B26A00 50%,#C94A24);"></div>
  <div style="position:absolute;top:60px;right:40px;left:40px;display:flex;justify-content:space-between;font-size:48px;font-weight:700;">
    <span id="@la" style="color:#2E7D32;">مَقْبُولٌ</span><span id="@lb" style="color:#B26A00;">مَقْبُولٌ بِشُرُوطٍ</span><span id="@lc" style="color:#C94A24;">مَرْفُوضٌ</span>
  </div>
  <div style="position:absolute;top:240px;right:0;left:0;display:flex;justify-content:space-between;gap:40px;">
    <div id="@a" class="card" style="flex:1;padding:26px 30px;font-size:42px;line-height:1.6;border-top:10px solid #2E7D32;">أَسْتَعْمِلُ الْأَدَاةَ لِأَفْهَمَ مَفْهُومًا صَعْبًا</div>
    <div id="@b" class="card" style="flex:1;padding:26px 30px;font-size:42px;line-height:1.6;border-top:10px solid #B26A00;">أُنْشِئُ مُسَوَّدَةً، ثُمَّ أُرَاجِعُهَا، وَأُصَرِّحُ بِذَلِكَ</div>
    <div id="@c" class="card" style="flex:1;padding:26px 30px;font-size:42px;line-height:1.6;border-top:10px solid #C94A24;">أَنْسَخُ إِجَابَةً كَامِلَةً، وَأُقَدِّمُهَا بِاسْمِي</div>
  </div>
  <div id="@rule" class="card center" style="position:absolute;bottom:0;right:120px;left:120px;padding:26px;font-size:44px;font-weight:700;background:var(--tealL);border:3px solid var(--teal);"><span>عَمَلٌ شَخْصِيٌّ + تَحَقُّقٌ + تَصْرِيحٌ ← أَقْرَبُ إِلَى الْمَقْبُولِ</span></div>
</div>
""", r"""
tl.fromTo($("bar"), { scaleX: 0, transformOrigin: "100% 50%" }, { scaleX: 1, duration: 1.2, ease: "power2.inOut" }, A("intro") + 2.0);
fade("la", A("a")); up("a", A("a") + 0.4);
fade("lb", A("b")); up("b", A("b") + 0.4);
fade("lc", A("c")); up("c", A("c") + 0.4);
up("rule", A("rule"));
""")

# ---------------------------------------------------------------- s09 examples table
USES = [("اسْتِعْمَالُ الْأَدَاةِ لِفَهْمِ قَاعِدَةٍ نَحْوِيَّةٍ صَعْبَةٍ.", "مَقْبُولٌ", GOOD),
        ("طَلَبُ أَفْكَارٍ مِنَ الْأَدَاةِ، ثُمَّ كِتَابَةُ الْإِجَابَةِ بِنَفْسِي.", "مَقْبُولٌ", GOOD),
        ("إِنْشَاءُ مُسَوَّدَةٍ بِالْأَدَاةِ، ثُمَّ مُرَاجَعَتُهَا وَالتَّحَقُّقُ مِنْهَا وَالْإِفْصَاحُ.", "مَقْبُولٌ بِشُرُوطٍ", MID),
        ("الِاعْتِمَادُ عَلَى مَعْلُومَاتِ الْأَدَاةِ دُونَ التَّحَقُّقِ مِنْهَا.", "غَيْرُ مَسْؤُولٍ", BAD),
        ("نَسْخُ إِجَابَةٍ كَامِلَةٍ وَتَقْدِيمُهَا بِاسْمِي.", "انْتِحَالٌ مَرْفُوضٌ", BAD)]
SCENES["s09"] = ('<div class="stage" style="display:flex;flex-direction:column;gap:18px;justify-content:center;">'
 + '<div class="card" style="overflow:hidden;">'
 + '<div style="display:flex;background:#F1F4F6;font-size:36px;font-weight:700;color:var(--muted);"><div style="flex:1;padding:12px 30px;">الِاسْتِعْمَالُ</div><div style="width:380px;padding:12px 30px;">الْمَوْقِفُ الْأَخْلَاقِيُّ</div></div>'
 + "".join(f'<div id="@u{i}" style="display:flex;align-items:center;border-top:2px solid var(--line);"><div style="flex:1;padding:9px 30px;font-size:37px;line-height:1.5;">{t}</div><div style="width:380px;padding:9px 30px;"><span id="@v{i}">{verdict(v, c)}</span></div></div>' for i, (t, v, c) in enumerate(USES, 1))
 + '</div>'
 + '<div id="@diff" class="center"><div class="pill t" style="font-size:44px;">الْفَرْقُ لَيْسَ فِي الْأَدَاةِ، بَلْ فِي طَرِيقَةِ اسْتِعْمَالِهَا</div></div>'
 + '</div>', r"""
for (let i = 1; i <= 5; i++) { up("u" + i, A("u" + i)); pop("v" + i, E("u" + i) - 1.0); }
pop("diff", A("diff"));
""")

# ---------------------------------------------------------------- s10 disclosure sentence
SCENES["s10"] = (r"""
<div id="@pa" class="stage" style="display:flex;flex-direction:column;gap:28px;">
  <div id="@what" style="display:flex;gap:20px;justify-content:center;">
    <span class="pill t" style="font-size:40px;">قَصِيرَةٌ</span><span class="pill t" style="font-size:40px;">صَادِقَةٌ</span><span class="pill g" style="font-size:40px;">فِي آخِرِ الْبَحْثِ أَوْ فِي مُقَدِّمَتِهِ</span>
  </div>
  <div id="@model" class="card" style="padding:34px 50px;border-right:12px solid #2E7D32;">
    <div style="font-size:38px;font-weight:700;color:#2E7D32;">نَمُوذَجٌ</div>
    <div style="font-size:48px;line-height:1.9;">
      <span id="@m1">اسْتَعْمَلْتُ <span id="@s1" class="seg">أَدَاةَ <span class="latin">ChatGPT</span></span> <span id="@s2" class="seg">لِتَنْظِيمِ أَفْكَارِ الْفَصْلِ الثَّانِي وَاقْتِرَاحِ خُطَّةٍ أَوَّلِيَّةٍ</span>.</span>
      <span id="@m2"><span id="@s3" class="seg">رَاجَعْتُ كُلَّ الْمَعْلُومَاتِ وَتَحَقَّقْتُ مِنْهَا فِي الْمَصَادِرِ الْمَذْكُورَةِ، وَالصِّيَاغَةُ النِّهَائِيَّةُ مِنْ عَمَلِي</span>.</span>
    </div>
  </div>
  <div style="display:flex;gap:24px;justify-content:center;">
    <span id="@k1" class="verdict" style="color:#00788F;border-color:#00788F;background:#E3F6FA;">أَيُّ أَدَاةٍ؟</span>
    <span id="@k2" class="verdict" style="color:#B26A00;border-color:#B26A00;background:#FFF1DC;">فِيمَ اسْتَعْمَلْتُهَا؟</span>
    <span id="@k3" class="verdict" style="color:#2E7D32;border-color:#2E7D32;background:#E6F4E7;">مَاذَا فَعَلْتُ أَنَا؟</span>
  </div>
</div>
<div id="@pb" class="stage center" style="gap:34px;">
  <div id="@try" class="card" style="width:1500px;padding:34px 50px;border:4px dashed var(--orange);">
    <div style="font-size:40px;font-weight:700;color:var(--orangeD);">حَاوِلْ أَنْتَ</div>
    <div style="font-size:46px;line-height:1.7;">اكْتُبْ جُمْلَةَ إِفْصَاحٍ لِبَحْثٍ اسْتَعْمَلْتَ فِيهِ الْأَدَاةَ لِتَلْخِيصِ مَصْدَرٍ وَاحِدٍ.</div>
    <div style="height:14px;border-radius:7px;background:#E8ECEF;overflow:hidden;position:relative;margin-top:18px;"><div id="@tbar" style="position:absolute;inset:0;background:var(--orange);transform-origin:100% 50%;"></div></div>
  </div>
  <div id="@sol" class="card" style="width:1500px;padding:30px 50px;border-right:12px solid #2E7D32;font-size:44px;line-height:1.8;"><b style="color:#2E7D32;">مَثَلًا:</b> اسْتَعْمَلْتُ أَدَاةَ ذَكَاءٍ اصْطِنَاعِيٍّ لِتَلْخِيصِ الْمَصْدَرِ الْأَوَّلِ، ثُمَّ رَاجَعْتُ الْمُلَخَّصَ عَلَى النَّصِّ الْأَصْلِيِّ.</div>
</div>
""", r"""
up("what", A("what"));
up("model", A("ex")); fade("m1", A("m1")); fade("m2", A("m2"));
tl.to($("s1"), { backgroundColor: "#E3F6FA", color: "#00788F", duration: 0.3 }, A("parts") + 3.4); pop("k1", A("parts") + 3.4);
tl.to($("s2"), { backgroundColor: "#FFF1DC", color: "#B26A00", duration: 0.3 }, A("parts") + 4.8); pop("k2", A("parts") + 4.8);
tl.to($("s3"), { backgroundColor: "#E6F4E7", color: "#2E7D32", duration: 0.3 }, A("parts") + 6.4); pop("k3", A("parts") + 6.4);
out("pa", A("try") - 0.4);
tl.fromTo($("pb"), { opacity: 0 }, { opacity: 1, duration: 0.01 }, A("try") - 0.05);
up("try", A("try"));
tl.fromTo($("tbar"), { scaleX: 1 }, { scaleX: 0, duration: A("sol") - E("try"), ease: "none" }, E("try"));
up("sol", A("sol"));
""")

# ---------------------------------------------------------------- s11 rule for pupils
KW = [("k1", "أَفْهَمُ", "بِمُسَاعَدَةِ الْأَدَاةِ"), ("k2", "أَتَحَقَّقُ", "فِي مَصَادِرَ مَوْثُوقَةٍ"), ("k3", "أَكْتُبُ بِنَفْسِي", "بِأُسْلُوبِي"), ("k4", "أُصَرِّحُ", "بِاسْتِعْمَالِ الْأَدَاةِ")]
SCENES["s11"] = ('<div class="stage center" style="gap:50px;">'
 + '<div id="@rule" class="card center" style="width:1560px;padding:40px 50px;background:var(--tealL);border:4px solid var(--teal);gap:10px;"><div style="font-size:38px;color:var(--muted);">قَاعِدَةٌ لِتَلَامِيذِكَ</div><div style="font-size:64px;font-weight:700;line-height:1.6;">«الْأَدَاةُ تُسَاعِدُنِي عَلَى التَّفْكِيرِ، وَلَا تُفَكِّرُ بَدَلًا مِنِّي»</div></div>'
 + '<div id="@good" style="font-size:44px;color:var(--muted);">الِاسْتِعْمَالُ الْجَيِّدُ فِي أَرْبَعِ كَلِمَاتٍ</div>'
 + '<div style="display:flex;align-items:center;gap:16px;">' + ARR.format(w=50).join(
   f'<div id="@{k}" class="box" style="width:330px;min-height:150px;font-family:Amiri,serif;flex-direction:column;"><div style="font-size:48px;font-weight:700;">{t}</div><div style="font-size:32px;color:var(--muted);">{s}</div></div>' for k, t, s in KW) + '</div>'
 + '</div>', r"""
up("rule", A("rule")); up("good", A("good"));
for (let i = 1; i <= 4; i++) pop("k" + i, A("k" + i));
""")
hfbase.CSS += "#root .box{flex-direction:column;}"

# ---------------------------------------------------------------- s12 golden rules
RULES = [("أَتَحَقَّقُ مِنْ كُلِّ مَعْلُومَةٍ مُهِمَّةٍ قَبْلَ اسْتِعْمَالِهَا.", "لِأَنَّ الْأَدَاةَ قَدْ تُخْطِئُ"),
         ("أَكْتُبُ الْعَمَلَ النِّهَائِيَّ بِأُسْلُوبِي وَأَفْكَارِي.", "فَالْعَمَلُ عَمَلِي"),
         ("أُصَرِّحُ بِاسْتِعْمَالِ الْأَدَاةِ عِنْدَمَا يَكُونُ ذَلِكَ مَطْلُوبًا.", "فَالصِّدْقُ أَسَاسُ الْأَمَانَةِ"),
         ("أَحْتَرِمُ قَوَانِينَ الْمُؤَسَّسَةِ وَتَعْلِيمَاتِ الْأُسْتَاذِ.", "فَلِكُلِّ مُؤَسَّسَةٍ قَوَاعِدُهَا")]
RC = ["#00788F", "#2E7D32", "#B26A00", "#6A4C93"]
SCENES["s12"] = ('<div class="stage" style="display:flex;flex-direction:column;gap:24px;justify-content:center;">' + "".join(
 f'<div id="@q{i}" class="card" style="display:flex;align-items:center;gap:30px;padding:20px 40px;border-right:12px solid {c};"><span class="latin" style="flex:none;width:72px;height:72px;border-radius:50%;background:{c};color:#fff;font-weight:900;font-size:36px;display:flex;align-items:center;justify-content:center;">{i}</span><div><div style="font-size:46px;line-height:1.6;">{t}</div><div id="@why{i}" style="font-size:36px;color:{c};font-weight:700;">{w}</div></div></div>'
 for i, ((t, w), c) in enumerate(zip(RULES, RC), 1)) + '</div>', r"""
for (let i = 1; i <= 4; i++) { up("q" + i, A("q" + i)); fade("why" + i, E("q" + i) - 1.8); }
""")

# ---------------------------------------------------------------- s13 quiz
QZ = [("إِذَا أَخْطَأَتِ الْأَدَاةُ، فَهِيَ الْمَسْؤُولَةُ عَنِ الْخَطَأِ، لَا أَنَا.", 0, "الْمُسْتَخْدِمُ هُوَ الْمَسْؤُولُ."),
      ("اسْتِعْمَالُ الْأَدَاةِ لِفَهْمِ قَاعِدَةٍ صَعْبَةٍ اسْتِعْمَالٌ مَقْبُولٌ.", 1, ""),
      ("نَسْخُ نَصٍّ أَنْتَجَتْهُ الْأَدَاةُ وَتَقْدِيمُهُ بِاسْمِي لَيْسَ انْتِحَالًا.", 0, "إِنَّهُ انْتِحَالٌ بِالذَّكَاءِ الِاصْطِنَاعِيِّ."),
      ("جُمْلَةُ الْإِفْصَاحِ قَصِيرَةٌ وَصَادِقَةٌ.", 1, "")]
SCENES["s13"] = (r"""
<div class="stage center" style="gap:36px;">
  <div id="@intro" style="font-size:52px;color:var(--muted);">قُلْ: <b>صَحِيحٌ</b> أَوْ <b class="warn">خَطَأٌ</b></div>
  <div style="display:flex;gap:22px;">""" + "".join(f'<i id="@dot{i}" style="display:block;width:30px;height:30px;border-radius:50%;background:var(--line);"></i>' for i in range(1, 5)) + r"""</div>
  <div style="position:relative;width:1500px;height:500px;">""" + "".join(f"""
    <div id="@q{i}" class="card center" style="position:absolute;inset:0;padding:40px 70px;gap:30px;">
      <div style="font-size:38px;color:var(--muted);">الْعِبَارَةُ <span class="latin">{i}</span></div>
      <div style="font-size:62px;line-height:1.7;"><span>{s}</span></div>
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
  tl.to($("dot" + i), { backgroundColor: [1, 3].includes(i) ? "#C94A24" : "#00788F", duration: 0.3 }, a);
}
up("why1", A("a1") + 0.8); up("why3", A("a3") + 0.8);
""")

# ---------------------------------------------------------------- s14 summary
PTS = [("p1", "الْمَبَادِئُ الثَّلَاثَةُ: <b>الْمَسْؤُولِيَّةُ</b>، <b>الشَّفَافِيَّةُ</b>، <b>الْإِفْصَاحُ</b>."),
       ("p2", "الْأَدَاةُ لَا تَتَحَمَّلُ الْمَسْؤُولِيَّةَ؛ <b>الْمُسْتَخْدِمُ</b> هُوَ الْمَسْؤُولُ."),
       ("p3", "نَسْخُ عَمَلِ الْأَدَاةِ وَتَقْدِيمُهُ بِاسْمِي <b class='warn'>انْتِحَالٌ</b>."),
       ("p4", "الِاسْتِعْمَالُ الْجَيِّدُ: أَفْهَمُ، أَتَحَقَّقُ، أَكْتُبُ بِنَفْسِي، وَأُصَرِّحُ.")]
SCENES["s14"] = ('<div id="@pa" class="stage" style="display:flex;flex-direction:column;justify-content:center;gap:28px;">' + "".join(
 f'<div id="@{k}" class="card" style="padding:26px 44px;font-size:48px;line-height:1.6;border-right:12px solid var(--teal);">{t}</div>' for k, t in PTS) + '</div>'
 + net_svg(71).replace('id="@net"', 'id="@net2"') + f"""
<div id="@pb" class="full center" style="gap:30px;">
  <div style="font-size:48px;color:var(--muted);">شُكْرًا عَلَى الْمُتَابَعَةِ!</div>
  <div class="pill t" style="font-size:40px;">نَلْتَقِي فِي الدَّرْسِ الْخَامِسِ</div>
  <div style="font-size:84px;font-weight:700;line-height:1.5;">الْبَحْثُ عَنِ الْمَعْلُومَاتِ، وَتَحْلِيلُهَا، وَتَلْخِيصُهَا</div>
  <div style="width:460px;height:9px;border-radius:5px;background:var(--orange);"></div>
  <div style="font-size:44px;font-weight:700;">{PROF}</div>
  <div style="font-size:36px;color:var(--muted);">{SCHOOL}</div>
</div>
""", r"""
for (let i = 1; i <= 4; i++) up("p" + i, A("p" + i) + 0.2);
out("pa", A("bye") - 0.4);
tl.fromTo($("net2"), { opacity: 0 }, { opacity: 0.5, duration: 1.0 }, A("bye"));
tl.fromTo($("pb"), { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.8, ease: "power3.out" }, A("bye"));
""")

assemble(SCENES, TITLES, T, PROJ, CHAP)
