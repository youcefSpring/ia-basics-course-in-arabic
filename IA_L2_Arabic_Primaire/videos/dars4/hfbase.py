"""Shared HyperFrames generator pieces (from dars1). Vocalised text: Amiri everywhere (AlBattar drops harakat)."""
import json, os, random


CSS = r"""
@font-face{font-family:"Amiri";src:url("assets/fonts/Amiri-Regular.ttf");font-weight:400;}
@font-face{font-family:"Amiri";src:url("assets/fonts/Amiri-Bold.ttf");font-weight:700;}
#root{position:absolute;inset:0;overflow:hidden;direction:rtl;
 --teal:#00B4D8;--tealD:#00788F;--tealL:#E3F6FA;--orange:#FF7043;--orangeD:#C94A24;--orangeL:#FFEDE6;
 --ink:#263238;--muted:#5F6B73;--line:#D9DFE3;--paper:#F8F9FA;--card:#FFFFFF;
 background:var(--paper);color:var(--ink);font-family:"Amiri",serif;}
#root *{box-sizing:border-box;margin:0;padding:0;}
#root .latin{font-family:"Inter",sans-serif;direction:ltr;unicode-bidi:isolate;}
#root .khatt{font-family:"Amiri",serif;font-weight:700;}
#root .abs{position:absolute;}
#root .full{position:absolute;inset:0;}
#root .chap{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;background:var(--paper);}
#root .chap-n{font-family:"Inter",sans-serif;font-weight:900;font-size:150px;color:var(--tealD);line-height:1;}
#root .chap-t{font-family:"Amiri",serif;font-weight:700;font-size:92px;color:var(--ink);}
#root .chap-bar{width:420px;height:8px;border-radius:4px;background:var(--orange);}
#root .hdr{position:absolute;top:66px;right:110px;display:flex;align-items:center;gap:22px;font-family:"Amiri",serif;font-weight:700;font-size:52px;color:var(--ink);}
#root .hdr-n{font-family:"Inter",sans-serif;font-weight:900;font-size:34px;color:#fff;background:var(--tealD);width:64px;height:64px;border-radius:14px;display:flex;align-items:center;justify-content:center;}
#root .foot{position:absolute;bottom:62px;left:110px;font-size:28px;color:var(--muted);}
#root .prog{position:absolute;bottom:0;right:0;left:0;height:10px;background:#E8ECEF;}
#root .prog-fill{position:absolute;top:0;bottom:0;right:0;left:0;background:var(--teal);transform-origin:100% 50%;}
#root .main{position:absolute;inset:0;}
#root .stage{position:absolute;top:190px;right:110px;left:110px;bottom:130px;}
#root .center{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;}
#root .card{background:var(--card);border:2px solid var(--line);border-radius:22px;box-shadow:0 10px 30px rgba(38,50,56,.07);}
#root .def{border-right:12px solid var(--teal);padding:44px 56px;font-size:54px;line-height:1.7;}
#root .def-t{font-family:"Amiri",serif;font-weight:700;font-size:46px;color:var(--tealD);margin-bottom:10px;}
#root b,#root .em{font-weight:700;color:var(--tealD);}
#root .warn{color:var(--orangeD);}
#root .pill{display:inline-flex;align-items:center;justify-content:center;padding:14px 38px;border-radius:999px;font-size:46px;font-weight:700;}
#root .pill.t{background:var(--tealL);color:var(--tealD);border:3px solid var(--teal);}
#root .pill.o{background:var(--orangeL);color:var(--orangeD);border:3px solid var(--orange);}
#root .pill.g{background:#fff;color:var(--muted);border:3px solid var(--line);}
#root .strike{position:absolute;right:-4%;left:-4%;top:50%;height:7px;margin-top:-3px;background:var(--orangeD);border-radius:4px;transform-origin:100% 50%;}
#root .box{width:330px;min-height:190px;padding:24px;border-radius:24px;border:4px solid var(--teal);background:var(--tealL);display:flex;align-items:center;justify-content:center;text-align:center;font-family:"Amiri",serif;font-weight:700;font-size:48px;line-height:1.35;}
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


def books(n, cols, w, h, seed, cls):
    r = random.Random(seed); cs = ["#00B4D8", "#7FD3E6", "#FF7043", "#FFB199", "#263238", "#9AA7AF"]
    return "".join(f'<i class="{cls}" style="width:{w}px;height:{h}px;background:{r.choice(cs)};border-radius:3px;display:block;"></i>' for _ in range(n))

def assemble(SCENES, TITLES, T, PROJ, CHAP):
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
    
