"""Generate the HyperFrames project for dars3 (child voice, fully vocalised text).
Run after tts.py: python3 build.py"""
import json, os
import hfbase
from hfbase import net_svg, assemble

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.join(HERE, "project")
T = json.load(open(os.path.join(PROJ, "assets/voice/timings.json")))
CHAP = 4.0

TITLES = {
 "s01": "التَّفَاعُلُ الْفَعَّالُ مَعَ الذَّكَاءِ الِاصْطِنَاعِيِّ",
 "s02": "أَهْدَافُ الدَّرْسِ",
 "s03": "وَضْعِيَّةٌ لِلتَّفْكِيرِ",
 "s04": "مَا هَنْدَسَةُ الْأَوَامِرِ؟",
 "s05": "الْعَنَاصِرُ الْخَمْسَةُ لِلْأَمْرِ الْجَيِّدِ",
 "s06": "الْعَنَاصِرُ الْخَمْسَةُ بِالتَّفْصِيلِ",
 "s07": "بِنَاءُ الْأَمْرِ خُطْوَةً بِخُطْوَةٍ",
 "s08": "الدَّرَجَاتُ الْأَرْبَعُ: دَرْسُ الْحَالِ",
 "s09": "كَيْفَ نَسْتَخْرِجُ عَنَاصِرَ الْأَمْرِ؟",
 "s10": "أَخْطَاءٌ شَائِعَةٌ",
 "s11": "حَلْقَةُ تَحْسِينِ الْأَمْرِ",
 "s12": "أَوَامِرُ مُفِيدَةٌ لِأُسْتَاذِ اللُّغَةِ الْعَرَبِيَّةِ",
 "s13": "اخْتَبِرْ فَهْمَكَ",
 "s14": "خُلَاصَةُ الدَّرْسِ",
}

# the five elements: key, label, colour, light background
EL = {"role": ("الدَّوْرُ", "#00788F", "#E3F6FA"), "task": ("الْمُهِمَّةُ", "#2E7D32", "#E6F4E7"),
      "ctx": ("السِّيَاقُ", "#B26A00", "#FFF1DC"), "cons": ("الْقُيُودُ", "#C94A24", "#FFEDE6"),
      "fmt": ("التَّنْسِيقُ", "#6A4C93", "#F0EAF7")}
ORDER = ["role", "task", "ctx", "cons", "fmt"]
EXTRA_CSS = "".join(f"#root .c-{k}{{color:{c};}} #root .bg-{k}{{background:{b};border-color:{c};color:{c};}} #root .hl-{k}{{border-radius:10px;padding:0 6px;}}" for k, (_, c, b) in EL.items()) + """
#root .prompt{background:#fff;border:2px solid var(--line);border-right:12px solid var(--muted);border-radius:18px;padding:26px 40px;font-size:46px;line-height:1.9;}
#root .chip{display:inline-flex;align-items:center;justify-content:center;padding:8px 30px;border-radius:999px;border:3px solid;font-weight:700;font-size:40px;}
#root .box{line-height:1.5;}
"""
hfbase.CSS += EXTRA_CSS
ARR = '<svg class="arrow" viewBox="0 0 110 40" style="width:{w}px;flex:none;"><path d="M105 20 H12 M30 4 L10 20 L30 36" stroke="#5F6B73" stroke-width="7" fill="none" stroke-linecap="round"/></svg>'
def chip(k, fs=40):
    return f'<span class="chip bg-{k}" style="font-size:{fs}px;">{EL[k][0]}</span>'

SCENES = {}

# ---------------------------------------------------------------- s01 title
SCENES["s01"] = (net_svg(41) + r"""
<div class="full center" style="gap:30px;">
  <div id="@inst" style="font-size:40px;color:var(--muted);">الْمَدْرَسَةُ الْعُلْيَا لِلْأَسَاتِذَةِ بِبُوزَرِيعَةَ — مُلْحَقَةُ بُومَرْدَاسَ</div>
  <div id="@prof" style="font-size:44px;font-weight:700;color:var(--ink);">الْأُسْتَاذُ: د. بِنْ عَبْدِ الرَّزَّاقِ يُوسُف</div>
  <div id="@mod" class="pill t" style="font-size:40px;">مِقْيَاسُ أَسَاسِيَّاتِ الذَّكَاءِ الِاصْطِنَاعِيِّ · دَرْسُ الْفَصْلِ الثَّالِثِ</div>
  <h1 id="@title" style="font-size:112px;font-weight:700;line-height:1.5;margin-top:10px;">
    <span class="w">التَّفَاعُلُ</span> <span class="w">الْفَعَّالُ</span> <span class="w">مَعَ</span> <span class="w">الذَّكَاءِ</span> <span class="w" style="color:var(--tealD)">الِاصْطِنَاعِيِّ</span></h1>
  <div id="@rule" style="width:520px;height:9px;border-radius:5px;background:var(--orange);"></div>
  <div id="@sub" style="display:flex;gap:24px;align-items:center;">
    <span style="font-size:54px;">مَبَادِئُ هَنْدَسَةِ الْأَوَامِرِ</span>
    <span class="pill g latin" style="font-size:38px;">Prompt Engineering</span>
  </div>
</div>
""", r"""
tl.fromTo($("net") + " .nd", { opacity: 0, scale: 0, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.6, stagger: 0.05, ease: "back.out(2)" }, 0);
tl.fromTo($("net") + " .nl", { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: 1.2, stagger: 0.04, ease: "power1.inOut" }, 0.5);
up("inst", A("hi")); up("prof", A("hi") + 0.6); up("mod", A("hi") + 1.2);
stag("title .w", A("wel") + 2.4, 0.22, 0.7);
grow("rule", A("wel") + 3.8, 0.8);
up("sub", A("sub") + 1.0);
""")

# ---------------------------------------------------------------- s02 goals
GOALS = ["تُعَرِّفَ الْأَمْرَ وَهَنْدَسَةَ الْأَوَامِرِ.",
         "تَذْكُرَ الْعَنَاصِرَ الْخَمْسَةَ لِلْأَمْرِ الْجَيِّدِ.",
         "تُحَوِّلَ أَمْرًا عَامًّا إِلَى أَمْرٍ دَقِيقٍ خُطْوَةً بِخُطْوَةٍ.",
         "تَسْتَخْرِجَ عَنَاصِرَ أَيِّ أَمْرٍ مَكْتُوبٍ."]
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

# ---------------------------------------------------------------- s03 two students
SCENES["s03"] = (r"""
<div class="stage" style="display:flex;flex-direction:column;gap:30px;">
  <div id="@intro" class="center" style="font-size:46px;color:var(--muted);">طَالِبَانِ، وَالْمَوْضُوعُ نَفْسُهُ</div>
  <div style="display:flex;gap:50px;align-items:flex-start;">
    <div id="@c1" class="card" style="width:560px;padding:30px 40px;border-top:10px solid var(--orange);">
      <div style="font-size:38px;font-weight:700;color:var(--orangeD);">الطَّالِبُ الْأَوَّلُ</div>
      <div style="font-size:50px;line-height:1.9;">«أَعْطِنِي خُطَّةً لِلْمُرَاجَعَةِ.»</div>
    </div>
    <div id="@c2" class="card" style="flex:1;padding:30px 40px;border-top:10px solid var(--teal);">
      <div style="font-size:38px;font-weight:700;color:var(--tealD);">الطَّالِبُ الثَّانِي</div>
      <div style="font-size:42px;line-height:1.85;">
        «<span id="@l1">تَصَرَّفْ كَمُسَاعِدٍ أَكَادِيمِيٍّ.</span>
        <span id="@l2">أَنْشِئْ خُطَّةَ مُرَاجَعَةٍ لِمَادَّةِ النَّحْوِ مُدَّتُهَا <span class="latin">7</span> أَيَّامٍ، بِمُعَدَّلِ سَاعَتَيْنِ يَوْمِيًّا.</span>
        <span id="@l3">حَدِّدْ مَوْضُوعَ كُلِّ يَوْمٍ، وَأَضِفْ تَمْرِينًا قَصِيرًا، وَنَظِّمِ الْخُطَّةَ فِي جَدْوَلٍ.</span>»
      </div>
      <div id="@best" class="pill t" style="margin-top:12px;font-size:42px;background:var(--tealD);color:#fff;">إِجَابَةٌ أَفْضَلُ بِكَثِيرٍ</div>
    </div>
  </div>
  <div style="position:relative;height:110px;">
  <div id="@q" class="center" style="position:absolute;inset:0;"><div class="pill o" style="font-size:52px;">أَيُّهُمَا سَيَحْصُلُ عَلَى إِجَابَةٍ أَفْضَلَ؟</div></div>
  <div id="@why" class="card center" style="position:absolute;inset:0;font-size:46px;background:var(--tealL);border:3px solid var(--teal);"><span>لِأَنَّهُ أَعْطَى الْأَدَاةَ <b>كُلَّ مَا تَحْتَاجُهُ</b> لِتَفْهَمَ طَلَبَهُ.</span></div>
  </div>
</div>
""", r"""
up("intro", A("intro"));
up("c1", A("s1"));
up("c2", A("s2a")); fade("l1", A("s2a") + 0.4); fade("l2", A("s2b")); fade("l3", A("s2c"));
pop("q", A("q"));
out("q", A("why") - 0.3, 0.3);
pop("best", A("ans"));
tl.to($("c1"), { opacity: 0.5, duration: 0.4 }, A("ans"));
up("why", A("why"));
""")

# ---------------------------------------------------------------- s04 definitions
HEAD = '<svg viewBox="0 0 160 170" style="width:170px;"><path d="M40 160 V120 Q10 100 14 64 Q20 10 82 8 Q146 8 150 70 Q152 92 140 104 L148 128 L130 132 V160Z" fill="#263238"/></svg>'
SCENES["s04"] = (r"""
<div id="@pa" class="stage center" style="gap:40px;">
  <div id="@d1" class="card def" style="width:1550px;"><div class="def-t">الْأَمْرُ <span class="latin" style="font-size:36px;color:var(--muted);">(Prompt)</span></div>النَّصُّ الَّذِي نَكْتُبُهُ لِلْأَدَاةِ، لِنَطْلُبَ مِنْهَا شَيْئًا.</div>
  <div id="@d2" class="card def" style="width:1550px;"><div class="def-t">هَنْدَسَةُ الْأَوَامِرِ</div>مَهَارَةُ كِتَابَةِ أَوَامِرَ <b>وَاضِحَةٍ</b> وَ<b>مُنَظَّمَةٍ</b>، لِلْحُصُولِ عَلَى أَفْضَلِ إِجَابَةٍ مُمْكِنَةٍ.</div>
</div>
<div id="@pb" class="stage">
  <div style="display:flex;justify-content:center;align-items:center;gap:60px;">
    <div id="@head" style="display:flex;align-items:flex-start;gap:10px;">""" + HEAD + r"""
      <div class="card" style="padding:18px 30px;font-size:38px;color:var(--muted);border-style:dashed;position:relative;">مَا فِي ذِهْنِكَ<div id="@hstk" class="strike"></div></div>
    </div>
    <div id="@paper" class="card" style="padding:26px 40px;font-size:44px;border:4px solid var(--teal);background:var(--tealL);"><b>مَا تَكْتُبُهُ</b> لَهَا فَقَطْ</div>
  </div>
  <div id="@must" class="center" style="margin-top:26px;"><div class="pill t" style="font-size:46px;">الْأَمْرُ وَاضِحٌ وَكَامِلٌ</div></div>
  <div style="display:flex;gap:40px;margin-top:40px;">
    <div id="@e1" class="prompt" style="flex:1;border-right-color:var(--orange);">«اشْرَحِ الدَّرْسَ.»
      <div style="display:flex;gap:16px;margin-top:8px;"><span id="@b1" class="pill o" style="font-size:36px;">أَيُّ دَرْسٍ؟</span><span id="@b2" class="pill o" style="font-size:36px;">لِمَنْ؟</span></div></div>
    <div id="@e2" class="prompt" style="flex:1.4;border-right-color:var(--teal);">«اشْرَحْ <b>دَرْسَ الْحَالِ</b> <b>لِتَلَامِيذِ السَّنَةِ الثَّانِيَةِ مُتَوَسِّطْ</b>.»</div>
  </div>
</div>
""", r"""
up("d1", A("d1")); up("d2", A("d2"));
out("pa", A("mind") - 0.4);
tl.fromTo($("pb"), { opacity: 0 }, { opacity: 1, duration: 0.01 }, A("mind") - 0.05);
up("head", A("mind")); grow("hstk", E("mind") - 0.2, 0.4);
up("paper", A("know"));
pop("must", A("must") + 0.6);
up("e1", A("ex")); pop("b1", A("ex") + 3.2); pop("b2", A("ex") + 4.4);
up("e2", A("ex2") + 0.4);
""")

# ---------------------------------------------------------------- s05 five-element hub
import math
cx, cy, R = 850, 380, 270
POS = [(90, "role"), (18, "task"), (-54, "ctx"), (-126, "cons"), (162, "fmt")]
pts = {k: (cx + R * 1.18 * math.cos(math.radians(a)), cy - R * math.sin(math.radians(a))) for a, k in POS}
SCENES["s05"] = ('<div class="stage">'
 + '<svg class="full" viewBox="0 0 1700 760" style="width:1700px;height:760px;">' + "".join(
   f'<line id="@ln{i}" x1="{cx}" y1="{cy}" x2="{pts[k][0]:.0f}" y2="{pts[k][1]:.0f}" stroke="#9AA7AF" stroke-width="5" pathLength="1" stroke-dasharray="1"/>' for i, k in enumerate(ORDER, 1)) + '</svg>'
 + f'<div id="@hub" class="center" style="position:absolute;left:{cx-170}px;top:{cy-70}px;width:340px;height:140px;border-radius:24px;background:var(--ink);color:#fff;font-size:52px;font-weight:700;">الْأَمْرُ الْجَيِّدُ</div>'
 + "".join(f'<div id="@e{i}" class="center bg-{k}" style="position:absolute;left:{pts[k][0]-115:.0f}px;top:{pts[k][1]-115:.0f}px;width:230px;height:230px;border-radius:50%;border:6px solid;font-size:48px;font-weight:700;">{EL[k][0]}</div>' for i, k in enumerate(ORDER, 1))
 + '<div id="@ask" class="center" style="position:absolute;bottom:-110px;right:0;left:0;"><div class="pill g" style="font-size:40px;">أَسْئِلَةٌ يَطْرَحُهَا الْكَاتِبُ عَلَى نَفْسِهِ قَبْلَ أَنْ يَكْتُبَ</div></div>'
 + '</div>', r"""
pop("hub", A("intro"));
for (let i = 1; i <= 5; i++) { draw("ln" + i, A("e" + i) - 0.1, 0.4); pop("e" + i, A("e" + i) + 0.1); }
up("ask", A("ask"));
tl.to($("e1,e2,e3,e4,e5"), { scale: 1.06, duration: 0.3, stagger: 0.15, yoyo: true, repeat: 1 }, A("rem"));
""")

# ---------------------------------------------------------------- s06 element table
ROWS = [("role", "مَنْ تَكُونُ الْأَدَاةُ؟ أَيَّ خِبْرَةٍ تَعْتَمِدُ؟", "تَصَرَّفْ كَأُسْتَاذِ لُغَةٍ عَرَبِيَّةٍ."),
        ("task", "مَاذَا نُرِيدُ أَنْ تَفْعَلَ الْأَدَاةُ؟", "اشْرَحْ دَرْسَ الْحَالِ."),
        ("ctx", "مَا الْمَعْلُومَاتُ الَّتِي تُسَاعِدُهَا عَلَى الْفَهْمِ؟", "التَّلَامِيذُ فِي السَّنَةِ الثَّانِيَةِ مُتَوَسِّطْ."),
        ("cons", "مَا الشُّرُوطُ الَّتِي يَجِبُ احْتِرَامُهَا؟", "فِي <span class='latin'>150</span> كَلِمَةً، بِلُغَةٍ بَسِيطَةٍ."),
        ("fmt", "كَيْفَ نُرِيدُ شَكْلَ الْإِجَابَةِ؟", "تَعْرِيفٌ، ثُمَّ أَمْثِلَةٌ، ثُمَّ خُلَاصَةٌ.")]
SCENES["s06"] = ('<div class="stage" style="display:flex;flex-direction:column;justify-content:center;">'
 + '<div class="card" style="overflow:hidden;">'
 + '<div style="display:flex;background:#F1F4F6;font-size:36px;font-weight:700;color:var(--muted);"><div style="width:280px;padding:12px 26px;">الْعُنْصُرُ</div><div style="flex:1.2;padding:12px 26px;">السُّؤَالُ الَّذِي يُجِيبُ عَنْهُ</div><div style="flex:1;padding:12px 26px;">مِثَالٌ</div></div>'
 + "".join(f'<div id="@r{i}" style="display:flex;align-items:center;border-top:2px solid var(--line);font-size:38px;line-height:1.6;"><div style="width:280px;padding:16px 26px;">{chip(k)}</div><div style="flex:1.2;padding:16px 26px;">{q}</div><div style="flex:1;padding:16px 26px;" class="c-{k}"><b style="color:inherit;">«{e}»</b></div></div>' for i, (k, q, e) in enumerate(ROWS, 1))
 + '</div></div>', r"""
for (let i = 1; i <= 5; i++) up("r" + i, A("r" + i));
""")

# ---------------------------------------------------------------- s07 staircase
STEPS = [("cons", "أَمْرٌ عَامٌّ", "#5F6B73", "#F1F4F6"), ("ctx", "+ السِّيَاقُ", EL["ctx"][1], EL["ctx"][2]),
         ("task", "+ الْمُهِمَّةُ وَالْقُيُودُ", EL["task"][1], EL["task"][2]), ("fmt", "+ التَّنْسِيقُ", EL["fmt"][1], EL["fmt"][2])]
SCENES["s07"] = ('<div class="stage">'
 + '<div id="@st" class="center" style="position:absolute;top:0;right:0;left:0;"><div class="pill g" style="font-size:42px;">نَبْدَأُ بِأَمْرٍ بَسِيطٍ، ثُمَّ نُضِيفُ عُنْصُرًا فِي كُلِّ مَرَّةٍ</div></div>'
 + "".join(f'<div id="@l{i}" class="center" style="position:absolute;right:{60 + (i-1)*390}px;bottom:{40 + (i-1)*120}px;width:370px;height:{120 + (i-1)*0}px;border-radius:16px;border:5px solid {c};background:{b};color:{c};font-size:44px;font-weight:700;"><span class="latin" style="font-size:30px;opacity:.8;">{i}</span>{t}</div>'
           for i, (_, t, c, b) in enumerate(STEPS, 1))
 + '<svg class="full" viewBox="0 0 1700 760" style="width:1700px;height:760px;"><path id="@qa" d="M1500 560 L240 150" stroke="#00B4D8" stroke-width="10" fill="none" stroke-linecap="round" pathLength="1" stroke-dasharray="1"/><path id="@qh" d="M262 186 L236 150 L280 146" stroke="#00B4D8" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
 + '<div id="@ql" style="position:absolute;top:240px;left:640px;font-size:48px;font-weight:700;color:var(--tealD);">جَوْدَةٌ أَفْضَلُ</div>'
 + '<div id="@stair" class="center" style="position:absolute;bottom:-110px;right:0;left:0;"><div class="pill t" style="font-size:42px;">الْأَمْرُ الْجَيِّدُ يُبْنَى دَرَجَةً دَرَجَةً</div></div>'
 + '</div>', r"""
up("st", A("st"));
for (let i = 1; i <= 4; i++) up("l" + i, A("l" + i));
draw("qa", A("q"), 1.4); fade("qh", A("q") + 1.3, 0.3); up("ql", A("q") + 1.0);
up("stair", A("stair"));
""")

# ---------------------------------------------------------------- s08 four degrees
V = [
 '<span class="hl hl-x">اشْرَحِ الْحَالَ.</span>',
 '<span class="hl hl-ctx">أَنَا أُسْتَاذٌ مُتَرَبِّصٌ. تَلَامِيذِي فِي السَّنَةِ الثَّانِيَةِ مُتَوَسِّطْ.</span> اشْرَحْ لِي دَرْسَ الْحَالِ.',
 'أَنَا أُسْتَاذٌ مُتَرَبِّصٌ. تَلَامِيذِي فِي السَّنَةِ الثَّانِيَةِ مُتَوَسِّطْ. <span class="hl hl-task">اشْرَحْ دَرْسَ الْحَالِ</span> <span class="hl hl-cons">فِي <span class="latin">150</span> كَلِمَةً، بِلُغَةٍ بَسِيطَةٍ، مَعَ مِثَالَيْنِ مِنَ الْحَيَاةِ الْيَوْمِيَّةِ.</span>',
 'أَنَا أُسْتَاذٌ مُتَرَبِّصٌ. تَلَامِيذِي فِي السَّنَةِ الثَّانِيَةِ مُتَوَسِّطْ. اشْرَحْ دَرْسَ الْحَالِ فِي <span class="latin">150</span> كَلِمَةً، بِلُغَةٍ بَسِيطَةٍ، مَعَ مِثَالَيْنِ مِنَ الْحَيَاةِ الْيَوْمِيَّةِ. <span class="hl hl-fmt">نَظِّمِ الْإِجَابَةَ فِي ثَلَاثَةِ أَجْزَاءٍ: تَعْرِيفٍ، أَمْثِلَةٍ، خُلَاصَةٍ.</span>',
]
BADGE = [("#5F6B73", "أَمْرٌ عَامٌّ"), (EL["ctx"][1], "+ السِّيَاقُ"), (EL["task"][1], "+ الْمُهِمَّةُ وَالْقُيُودُ"), (EL["fmt"][1], "+ التَّنْسِيقُ")]
SCENES["s08"] = ('<div class="stage">'
 + '<div style="display:flex;gap:16px;justify-content:center;">' + "".join(f'<div id="@b{i}" class="pill" style="font-size:36px;border:3px solid {c};color:{c};background:#fff;">الدَّرَجَةُ <span class="latin">&nbsp;{i}&nbsp;</span> {t}</div>' for i, (c, t) in enumerate(BADGE, 1)) + '</div>'
 + '<div style="position:absolute;top:120px;right:0;left:0;height:440px;">' + "".join(f'<div id="@v{i}" class="prompt" style="position:absolute;inset:0;font-size:{56 if i == 1 else 44}px;display:flex;align-items:center;border-right-color:{BADGE[i-1][0]};"><div>«{v}»</div></div>' for i, v in enumerate(V, 1)) + '</div>'
 + '<div id="@cmp" style="position:absolute;bottom:0;right:0;left:0;display:flex;justify-content:center;gap:30px;align-items:center;">'
 + '<span class="pill o" style="font-size:40px;">قَبْلُ: «اشْرَحِ الْحَالَ.»</span>' + ARR.format(w=80) + '<span class="pill t" style="font-size:40px;">بَعْدُ: أَمْرٌ كَامِلٌ بِخَمْسَةِ عَنَاصِرَ</span></div>'
 + '</div>', r"""
for (let i = 1; i <= 4; i++) {
  const k = "d" + i;
  up("b" + i, A(k));
  if (i > 1) { out("v" + (i - 1), A(k) - 0.3, 0.3); tl.to($("b" + (i - 1)), { opacity: 0.45, duration: 0.3 }, A(k)); }
  up("v" + i, A(k) + 0.1);
}
tl.to($("b1,b2,b3"), { opacity: 1, duration: 0.3 }, A("cmp"));
up("cmp", A("cmp") + 0.3);
""")
# highlight colours for the hl spans in s08 / s09 / s12
for k, (_, c, b) in EL.items():
    hfbase.CSS += f"#root .hl-{k}{{background:{b};color:{c};}}"
hfbase.CSS += "#root .hl-x{background:#F1F4F6;color:var(--muted);border-radius:10px;padding:0 6px;}"

# ---------------------------------------------------------------- s09 extract elements
PARTS = [("role", "تَصَرَّفْ كَأُسْتَاذٍ جَامِعِيٍّ فِي الْبَلَاغَةِ."), ("task", "اشْرَحْ مَفْهُومَ التَّشْبِيهِ"),
         ("ctx", "لِطَالِبٍ فِي السَّنَةِ الْأُولَى،"), ("cons", "فِي أَقَلَّ مِنْ <span class='latin'>200</span> كَلِمَةٍ،"),
         ("fmt", "مَعَ جَدْوَلٍ يُبَيِّنُ أَرْكَانَ التَّشْبِيهِ.")]
SCENES["s09"] = ('<div class="stage" style="display:flex;flex-direction:column;gap:20px;">'
 + '<div id="@how" class="center" style="font-size:42px;color:var(--muted);">نُقَسِّمُ الْأَمْرَ إِلَى أَجْزَاءٍ، وَنُحَدِّدُ عُنْصُرَ كُلِّ جُزْءٍ</div>'
 + '<div id="@pr" class="prompt" style="font-size:42px;padding:18px 36px;line-height:1.8;">«' + " ".join(f'<span id="@p{i}" class="seg" style="border-radius:10px;padding:0 6px;">{t}</span>' for i, (_, t) in enumerate(PARTS, 1)) + '»</div>'
 + '<div class="card" style="overflow:hidden;">' + "".join(
   f'<div id="@x{i}" style="display:flex;align-items:center;border-top:{0 if i == 1 else 2}px solid var(--line);font-size:34px;"><div style="flex:1;padding:5px 30px;line-height:1.5;">{t}</div><div style="width:300px;padding:5px 30px;">{chip(k, fs=30)}</div></div>'
   for i, (k, t) in enumerate(PARTS, 1)) + '</div></div>', r"""
up("how", A("how")); up("pr", A("read"));
const C5 = [["#E3F6FA", "#00788F"], ["#E6F4E7", "#2E7D32"], ["#FFF1DC", "#B26A00"], ["#FFEDE6", "#C94A24"], ["#F0EAF7", "#6A4C93"]];
for (let i = 1; i <= 5; i++) {
  tl.to($("p" + i), { backgroundColor: C5[i - 1][0], color: C5[i - 1][1], duration: 0.3 }, A("x" + i));
  up("x" + i, A("x" + i) + 0.2);
}
""")

# ---------------------------------------------------------------- s10 common mistakes
MIS = [("m1", "أَمْرٌ قَصِيرٌ جِدًّا", "«اشْرَحِ الْبَلَاغَةَ.»", "لَا يُحَدِّدُ الْمُسْتَوَى وَلَا الْهَدَفَ"),
       ("m2", "أَمْرٌ غَامِضٌ", "«اكْتُبْ شَيْئًا جَمِيلًا.»", "لَا يُحَدِّدُ مَا الْمَطْلُوبُ"),
       ("m3", "عِدَّةُ مَهَامَّ مُخْتَلِطَةٍ", "مَهَامُّ كَثِيرَةٌ فِي أَمْرٍ وَاحِدٍ", "نُقَسِّمُهَا إِلَى أَوَامِرَ مُتَتَابِعَةٍ"),
       ("m4", "قَبُولُ أَوَّلِ إِجَابَةٍ", "نَتَوَقَّفُ عِنْدَ الْمُحَاوَلَةِ الْأُولَى", "نُعَدِّلُ الْأَمْرَ وَنُعِيدُ الْمُحَاوَلَةَ")]
SCENES["s10"] = ('<div class="stage" style="display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:30px;">' + "".join(
 f'<div id="@{k}" class="card" style="padding:24px 36px;border-top:10px solid var(--orange);display:flex;flex-direction:column;gap:10px;">'
 f'<div style="font-size:44px;font-weight:700;color:var(--orangeD);"><span class="latin" style="font-size:34px;">{i}</span>&nbsp; {t}</div>'
 f'<div style="font-size:40px;color:var(--muted);">{e}</div>'
 f'<div class="fix" style="font-size:38px;color:var(--tealD);font-weight:700;">← {f}</div></div>' for i, (k, t, e, f) in enumerate(MIS, 1))
 + '<div id="@draft" class="center" style="position:absolute;bottom:-110px;right:0;left:0;"><div class="pill t" style="font-size:42px;">الْأَمْرُ الْأَوَّلُ مُسَوَّدَةٌ، وَلَيْسَ نِهَايَةَ الطَّرِيقِ</div></div>'
 + '</div>', r"""
for (let i = 1; i <= 4; i++) { up("m" + i, A("m" + i)); fade("m" + i + " .fix", E("m" + i) - 2.4); }
up("draft", A("draft"));
""")

# ---------------------------------------------------------------- s11 improvement loop
LOOP = [("c1", "نَكْتُبُ الْأَمْرَ", 0, -230), ("c2", "نَقْرَأُ الْإِجَابَةَ", -300, 0), ("c3", "نُعَدِّلُ الْأَمْرَ", 0, 230), ("c4", "نُعِيدُ الْمُحَاوَلَةَ", 300, 0)]
lx, ly = 470, 370
ARCS = ["M370 160 Q190 180 180 300", "M180 440 Q190 560 370 590", "M570 590 Q750 560 760 440", "M760 300 Q750 180 570 160"]
SCENES["s11"] = ('<div class="stage">'
 + '<svg class="full" viewBox="0 0 1700 760" style="width:1700px;height:760px;"><defs><marker id="s11-mk" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#5F6B73"/></marker></defs>'
 + "".join(f'<path id="@a{i}" d="{d}" stroke="#5F6B73" stroke-width="6" fill="none" pathLength="1" stroke-dasharray="1" marker-end="url(#s11-mk)"/>' for i, d in enumerate(ARCS, 1)) + '</svg>'
 + f'<div id="@core" class="center" style="position:absolute;left:{lx-130}px;top:{ly-60}px;width:260px;height:120px;font-size:40px;font-weight:700;color:var(--tealD);">حَلْقَةُ<br>التَّحْسِينِ</div>'
 + "".join(f'<div id="@{k}" class="box" style="position:absolute;left:{lx+dx-140}px;top:{ly+dy-60}px;width:280px;min-height:120px;font-family:Amiri,serif;font-weight:700;font-size:40px;">{t}</div>' for k, t, dx, dy in LOOP)
 + '<div style="position:absolute;right:0;top:120px;width:720px;display:flex;flex-direction:column;gap:30px;">'
 + '<div id="@x1" class="card" style="padding:24px 34px;"><div style="font-size:38px;color:var(--muted);">الْإِجَابَةُ طَوِيلَةٌ جِدًّا</div><div style="font-size:42px;font-weight:700;" class="c-cons">+ قَيْدٌ: «فِي <span class="latin">100</span> كَلِمَةٍ فَقَطْ»</div></div>'
 + '<div id="@x2" class="card" style="padding:24px 34px;"><div style="font-size:38px;color:var(--muted);">الْإِجَابَةُ غَيْرُ مُنَظَّمَةٍ</div><div style="font-size:42px;font-weight:700;" class="c-fmt">+ تَنْسِيقٌ: «فِي جَدْوَلٍ»</div></div>'
 + '</div></div>', r"""
fade("core", A("intro") + 1.2);
for (let i = 1; i <= 4; i++) { pop("c" + i, A("c" + i)); draw("a" + i, A("c" + i) + 0.6, 0.6); }
up("x1", A("ex") + 0.3); up("x2", A("ex2") + 0.3);
tl.to($("c3"), { borderColor: "#FF7043", backgroundColor: "#FFEDE6", duration: 0.3 }, A("ex") + 3.0);
""")

# ---------------------------------------------------------------- s12 useful prompts
SCENES["s12"] = ('<div class="stage" style="display:flex;flex-direction:column;gap:26px;">'
 + '<div id="@p1" class="prompt" style="font-size:44px;border-right-color:var(--teal);">«<span id="@h1" class="seg">اقْتَرِحْ</span> <span id="@h2" class="seg">عَشْرَ جُمَلٍ</span> <span id="@h3" class="seg">فِيهَا مَفْعُولٌ لِأَجْلِهِ</span>، <span id="@h4" class="seg">لِتَلَامِيذِ السَّنَةِ الثَّالِثَةِ مُتَوَسِّطْ</span>.»</div>'
 + '<div id="@p2" class="prompt" style="font-size:44px;border-right-color:var(--teal);">«حَوِّلْ هَذِهِ الْأَبْيَاتَ إِلَى نَثْرٍ بَسِيطٍ، دُونَ تَغْيِيرِ الْمَعْنَى.»</div>'
 + '<div id="@p3" class="prompt" style="font-size:44px;border-right-color:var(--teal);">«أَنْشِئْ خَمْسَةَ أَسْئِلَةِ فَهْمٍ حَوْلَ النَّصِّ الْآتِي، مَعَ الْإِجَابَاتِ.»</div>'
 + '<div id="@try" style="display:flex;gap:20px;justify-content:center;align-items:center;font-size:42px;"><span>أَيْنَ</span>' + chip("task") + chip("ctx") + chip("cons") + '<span>؟</span></div>'
 + '</div>', r"""
up("p1", A("p1")); up("p2", A("p2")); up("p3", A("p3"));
up("try", A("try"));
tl.to($("p2,p3"), { opacity: 0.45, duration: 0.4 }, A("hint"));
const H = [["h1", "#E6F4E7", "#2E7D32"], ["h3", "#E6F4E7", "#2E7D32"], ["h4", "#FFF1DC", "#B26A00"], ["h2", "#FFEDE6", "#C94A24"]];
const ht = [0.4, 0.9, 4.2, 7.6];
H.forEach(([id, b, c], j) => tl.to($(id), { backgroundColor: b, color: c, duration: 0.3 }, A("hint") + ht[j]));
""")
hfbase.CSS += "#root .seg{border-radius:10px;padding:0 6px;}"

# ---------------------------------------------------------------- s13 quiz
QZ = [("الْأَدَاةُ تَعْرِفُ مَا فِي ذِهْنِكَ، حَتَّى لَوْ لَمْ تَكْتُبْهُ.", 0, "هِيَ تَعْرِفُ فَقَطْ مَا تَكْتُبُهُ لَهَا."),
      ("«فِي <span class='latin'>150</span> كَلِمَةً» مِنَ الْقُيُودِ.", 1, ""),
      ("«تَصَرَّفْ كَأُسْتَاذِ لُغَةٍ عَرَبِيَّةٍ» تُمَثِّلُ التَّنْسِيقَ.", 0, "إِنَّهَا تُمَثِّلُ الدَّوْرَ."),
      ("الْأَفْضَلُ أَنْ نُقَسِّمَ الْمَهَامَّ الْكَبِيرَةَ إِلَى أَوَامِرَ مُتَتَابِعَةٍ.", 1, "")]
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
SCENES["s14"] = ('<div id="@pa" class="stage" style="display:flex;flex-direction:column;justify-content:center;gap:30px;">'
 + '<div id="@p1" class="card" style="padding:26px 44px;font-size:48px;line-height:1.6;border-right:12px solid var(--teal);"><b>الْأَمْرُ الْجَيِّدُ</b> يُعْطِي الْأَدَاةَ كُلَّ مَا تَحْتَاجُهُ لِتَفْهَمَ الطَّلَبَ.</div>'
 + '<div id="@p2" class="card" style="padding:26px 44px;font-size:48px;border-right:12px solid var(--teal);display:flex;align-items:center;gap:18px;flex-wrap:wrap;"><span>عَنَاصِرُهُ الْخَمْسَةُ:</span>' + "".join(chip(k, fs=38) for k in ORDER) + '</div>'
 + '<div id="@p3" class="card" style="padding:26px 44px;font-size:48px;line-height:1.6;border-right:12px solid var(--teal);">نَبْنِي الْأَمْرَ <b>تَدْرِيجِيًّا</b>، وَنُحَسِّنُهُ بَعْدَ قِرَاءَةِ الْإِجَابَةِ.</div>'
 + '</div>' + net_svg(51).replace('id="@net"', 'id="@net2"') + r"""
<div id="@pb" class="full center" style="gap:34px;">
  <div style="font-size:48px;color:var(--muted);">شُكْرًا عَلَى الْمُتَابَعَةِ!</div>
  <div class="pill t" style="font-size:40px;">نَلْتَقِي فِي الدَّرْسِ الرَّابِعِ</div>
  <div style="font-size:100px;font-weight:700;line-height:1.5;">الْأَخْلَاقِيَّاتُ فِي الذَّكَاءِ الِاصْطِنَاعِيِّ</div>
  <div style="width:460px;height:9px;border-radius:5px;background:var(--orange);"></div>
  <div style="font-size:44px;font-weight:700;">الْأُسْتَاذُ: د. بِنْ عَبْدِ الرَّزَّاقِ يُوسُف</div>
  <div style="font-size:36px;color:var(--muted);">الْمَدْرَسَةُ الْعُلْيَا لِلْأَسَاتِذَةِ بِبُوزَرِيعَةَ — مُلْحَقَةُ بُومَرْدَاسَ</div>
</div>
""", r"""
for (let i = 1; i <= 3; i++) up("p" + i, A("p" + i) + 0.2);
stag("p2 .chip", A("p2") + 1.6, 0.6);
out("pa", A("bye") - 0.4);
tl.fromTo($("net2"), { opacity: 0 }, { opacity: 0.5, duration: 1.0 }, A("bye"));
tl.fromTo($("pb"), { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.8, ease: "power3.out" }, A("bye"));
""")

assemble(SCENES, TITLES, T, PROJ, CHAP)
