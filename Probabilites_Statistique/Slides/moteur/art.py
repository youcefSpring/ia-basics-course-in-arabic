"""Dessins réalistes des histoires : chaque élément est peint en SVG (ombres floues, textures)
puis rendu en PNG transparent dans ../art/ par Chromium (playwright).
Un PNG n'est refait que si son dessin change (le nom contient l'empreinte du SVG).
Personnages : repère local, tête centrée en (0,0), hauteur de tête = 100, y vers le bas."""
import hashlib
import math
import random
import re
from pathlib import Path

from logo import logo_svg

ART = Path(__file__).resolve().parent.parent / "art"
PXMM = 24                       # 24 px/mm = 610 dpi
QUEUE = {}
SK = dict(base="#d8a07a", dark="#8f5236", mid="#b87a58", light="#f3cdae", red="#b8523c")
CLOTH = {"soleil": "#2f6f9f", "rose": "#b5532f", "menthe": "#4f7a45", "prune": "#6d3560", "gris": "#5b6068",
         "corail": "#9c2f36", "blanc": "#eceae6", "noir": "#4a5160"}
HAIR = {"noir": "#1d1512", "brun": "#4b3020", "gris": "#8d8a87"}
TRIM = {"violet": "#8e5aa8", "bleu": "#3f8fc4", "orange": "#cf6a3c", "vert": "#6aa04a"}


def mix(a, b, t):
    p = lambda c: [int(c[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(p(a), p(b)))


def _f(n):
    return f'filter="url(#b{n})"' if n else ""


def path(d, fill="none", stroke="none", w=0, o=1, f=None, extra=""):
    return (f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" opacity="{o}" stroke-linecap="round" '
            f'stroke-linejoin="round" {_f(f)} {extra}/>')


def ell(x, y, rx, ry, fill, o=1, f=None, rot=0):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" opacity="{o}" '
            f'{_f(f)} transform="rotate({rot} {x} {y})"/>')


def rect(x, y, w, h, fill, r=0, o=1, f=None, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" opacity="{o}" {_f(f)} {extra}/>'


_n = [0]


def clip(d, body):
    _n[0] += 1
    i = f"c{_n[0]}"
    return f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">{body}</g>'


def grad(stops, x1=0, y1=0, x2=0, y2=1):
    _n[0] += 1
    i = f"g{_n[0]}"
    st = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{st}</linearGradient>', f"url(#{i})"


FILT = "".join(f'<filter id="b{n}" x="-250%" y="-250%" width="600%" height="600%"><feGaussianBlur stdDeviation="{n}"/></filter>'
               for n in (1, 2, 3, 5, 8, 14)) + (
    '<filter id="tissu" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.55" numOctaves="3" seed="4"/>'
    '<feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0.9 0 0 0 -0.36"/></filter>'
    '<filter id="bois" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.012 0.35" numOctaves="4" seed="9"/>'
    '<feColorMatrix values="0 0 0 0 0.16  0 0 0 0 0.08  0 0 0 0 0.03  1.5 0 0 0 -0.55"/></filter>')


def sprite(kind, body, w, h, vb):
    """body : SVG ; (w, h) taille en mm ; vb : viewBox. Renvoie le nom du fichier."""
    ids = {}                    # identifiants renumérotés : même dessin = même empreinte
    body = re.sub(r'(?<=id=")[cg]\d+(?=")|(?<=url\(#)[cg]\d+(?=\))', lambda m: ids.setdefault(m[0], f"i{len(ids)}"), body)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w * PXMM}" height="{h * PXMM}" viewBox="{vb}"><defs>{FILT}</defs>{body}</svg>')
    name = f"{kind}-{hashlib.md5(svg.encode()).hexdigest()[:8]}"
    if not (ART / f"{name}.png").exists():
        QUEUE[name] = (svg, round(w * PXMM), round(h * PXMM))
    return name


def flush():
    if not QUEUE:
        return
    from playwright.sync_api import sync_playwright
    ART.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        for name, (svg, w, h) in QUEUE.items():
            pg.set_viewport_size({"width": w, "height": h})
            pg.set_content(f'<body style="margin:0;background:transparent">{svg}</body>')
            pg.screenshot(path=str(ART / f"{name}.png"), omit_background=True)
        b.close()
    QUEUE.clear()


# ------------------------------------------------------------------ visage
HEAD = "M-36,-12 C-38,-44 -20,-54 0,-54 C20,-54 38,-44 36,-12 C36,8 33,24 26,35 C18,46 8,51 0,51 C-8,51 -18,46 -26,35 C-33,24 -36,8 -36,-12Z"


def eye(x, face, fem=False):
    s = 1 if x > 0 else -1
    lid = 1.2 if face == "triste" else 0
    d = f"M{x - 8.6},{.8 + (lid if s < 0 else 0)} C{x - 5},{-5.4 + lid} {x + 4},{-5.8 + lid} {x + 8.6},{.2 + (lid if s > 0 else 0)} C{x + 4},4.8 {x - 4},5 {x - 8.6},{.8 + (lid if s < 0 else 0)}Z"
    o = ell(x, -1, 12.5, 8, SK["dark"], .3, 3)
    o += path(d, "#f1ebe4") + clip(d, ell(x + .8, -.5, 4.5, 4.5, "#2b170c") + ell(x + .8, .3, 3.7, 3.5, "#6b3f1f") + ell(x + .8, 1.4, 2.6, 1.9, "#9a6436", .7, 1)
                                   + ell(x + .8, -.5, 2, 2, "#080404") + rect(x - 10, -8, 20, 5.2, "#3a2015", 0, .5, 1) + ell(x - s * 8, .5, 2, 2, "#c98472", .6, 1))
    o += ell(x - .6, -2, .95, .95, "#fff")
    top = d.split(" C")[0] + " C" + d.split(" C")[1]
    o += path(top, stroke="#20110b", w=2 if fem else 1.6)
    if fem:
        o += path(f"M{x + s * 8},{0} l{s * 4.2},-1.6", stroke="#20110b", w=1.3)
    o += path(f"M{x - 8.5},-4.6 C{x - 4},-9 {x + 4},-9.2 {x + 9},-4.8", stroke=SK["dark"], w=1, o=.65)
    o += path(f"M{x - 6.5},5.6 C{x - 2},8 {x + 3},7.8 {x + 7},5", stroke=SK["dark"], w=.9, o=.35)
    return o


def brow(s, face, col, rnd, fem=False):
    inn, mid, out = {"joie": (-12, -18, -12.5), "neutre": (-11.5, -15.5, -12), "triste": (-17, -16, -9)}[face]
    th = 3 if fem else 4.6
    o = path(f"M{s * 6.5},{inn} C{s * 12},{mid} {s * 20},{mid - .5} {s * 28},{out} C{s * 20},{mid + th - 1} {s * 12},{mid + th} {s * 7},{inn + th}Z", col, o=.75, f=1)
    for k in range(34):
        t = k / 33
        x = 7 + 20 * t
        y = (1 - t) ** 2 * inn + 2 * t * (1 - t) * (mid - 1) + t * t * out + rnd.uniform(0, th * (1 - t * .7))
        o += path(f"M{s * x:.1f},{y:.1f} l{s * (2.2 + t * 2):.1f},{-2.4 + 3 * t:.1f}", stroke=col, w=.8, o=.85)
    return o


def mouth(face):
    if face == "joie":
        c, m = 30, 37.2
    elif face == "triste":
        c, m = 37.5, 34
    else:
        c, m = 34.3, 34.6
    w = 13 if face == "joie" else 11
    o = path(f"M{-w},{c} C-7,{m - 3.6} -3,{m - 5} 0,{m - 3.6} C3,{m - 5} 7,{m - 3.6} {w},{c} C6,{m} -6,{m} {-w},{c}Z", "#a5553f")
    o += path(f"M{-w},{c} C-6,{m} 6,{m} {w},{c} C7,{m + 6.4} -7,{m + 6.4} {-w},{c}Z", "#c0705a")
    o += ell(-1, m + 2.6, 5, 1.2, "#f0b8a4", .6, 1)
    o += path(f"M{-w - 1},{c} C-6,{m} 6,{m} {w + 1},{c}", stroke="#5a2318", w=1.3)
    o += ell(0, m + 8, 8, 2, SK["dark"], .35, 2)
    if face == "joie":
        o += path("M-15,20 C-19,24 -20,28 -18.5,33", stroke=SK["dark"], w=1.2, o=.35, f=1) + path("M15,20 C19,24 20,28 18.5,33", stroke=SK["dark"], w=1.2, o=.4, f=1)
    return o


def face_svg(face, hcol, rnd, fem=False):
    o = path(HEAD, SK["base"])
    i = ell(40, 8, 21, 62, SK["dark"], .55, 8) + ell(-40, 14, 10, 50, SK["dark"], .35, 5) + ell(0, 56, 32, 12, SK["dark"], .5, 5)
    i += ell(-9, -30, 20, 14, SK["light"], .75, 8) + ell(-19, 13, 9, 8, SK["light"], .65, 5) + ell(18, 14, 7, 7, SK["light"], .3, 5)
    i += ell(-21, 20, 9, 7, SK["red"], .22, 5) + ell(21, 20, 9, 7, SK["red"], .25, 5) + ell(0, 44, 7, 4, SK["light"], .4, 3)
    i += path("M4,-12 C4,2 6,12 10,19 C11,23 7,25 4,24 C5,14 3,4 4,-12Z", SK["dark"], o=.45, f=2)
    i += path("M-1.5,-8 L-1.5,14", stroke=SK["light"], w=3.4, o=.75, f=2) + ell(-1.5, 17.5, 3.6, 3, SK["light"], .8, 2)
    i += path("M-8.5,20 C-9,24 -5,25 -2.5,24.4 C-1,25.6 2,25.6 3,24.4 C6,25 9,24 8.5,20", stroke=SK["dark"], w=1.4, o=.75)
    i += ell(-4.6, 23, 2, 1.1, "#4a2114", .85) + ell(4.8, 23, 2, 1.1, "#4a2114", .85) + ell(0, 27, 8, 2.6, SK["dark"], .35, 2)
    o += clip(HEAD, i)
    for s in (-1, 1):
        o += eye(s * 16.2, face, fem) + brow(s, face, hcol, rnd, fem)
    return o


def strands(region, col, rnd, n, fn, w=.9):
    s = ""
    for _ in range(n):
        x, y, dx, dy, bx, by = fn()
        c = mix(col, rnd.choice(["#000000", "#c9a98c", "#6b5140"]), rnd.uniform(0, .38))
        s += path(f"M{x:.1f},{y:.1f} q{bx:.1f},{by:.1f} {dx:.1f},{dy:.1f}", stroke=c, w=round(w * rnd.uniform(.6, 1.3), 2), o=round(rnd.uniform(.45, .95), 2))
    return clip(region, s)


SHORT = "M-38,2 C-46,-40 -30,-67 2,-67 C33,-67 46,-42 38,2 L34.5,0 C35.5,-20 32,-31 25,-35 C10,-42 -9,-41 -24,-34 C-32,-29 -35,-18 -34.5,0Z"
BEARD = "M-36.5,-2 C-37,28 -29,60 0,63 C29,60 37,28 36.5,-2 C33,13 29,20 21,24 C13,25 7,24.5 0,27.5 C-7,24.5 -13,25 -21,24 C-29,20 -33,13 -36.5,-2Z"
LONGB = "M-36.5,-2 C-40,34 -36,84 -8,104 C-2,107 6,106 12,102 C36,84 40,34 36.5,-2 C33,13 29,20 21,24 C13,25 7,24.5 0,27.5 C-7,24.5 -13,25 -21,24 C-29,20 -33,13 -36.5,-2Z"


def hair_short(col, rnd):
    def fn():
        a = rnd.uniform(-1.25, 1.25)
        r = rnd.uniform(.72, 1)
        x, y = 43 * math.sin(a) * r, -8 - 58 * math.cos(a) * r
        return x, y, 9 * math.sin(a) + 5, 13 * (1 - math.cos(a)) - 3, 4, -5
    return (path(SHORT, col) + clip(SHORT, ell(-14, -56, 20, 7, "#a58a74", .45, 5) + ell(34, -20, 9, 34, "#000", .5, 5)) + strands(SHORT, col, rnd, 420, fn))


def beard(col, rnd, long=False):
    d = LONGB if long else BEARD

    def fn():
        x, y = rnd.uniform(-37, 37), rnd.uniform(0, 100 if long else 60)
        return x, y, -x * .08 + rnd.uniform(-3, 3), rnd.uniform(6, 14 if long else 9), rnd.uniform(-3, 3), 4
    return path(d, col, o=.9, f=1) + clip(d, ell(-12, 50, 12, 9, "#a58a74", .25, 5)) + strands(d, col, rnd, 900 if long else 620, fn, .8)


# ------------------------------------------------------------------ corps
def limb(pts, ws):
    """Contour d'un bras le long d'une courbe lissée ; renvoie (contour, bord éclairé, bord sombre)."""
    (x0, y0), (x1, y1), (x2, y2) = pts
    P = []
    for i in range(41):
        t = i / 40
        a = (1 - t) ** 2
        # courbe tirée vers le coude
        q = lambda p, c, r: a * p + 2 * t * (1 - t) * (c * 1.55 - (p + r) * .275) + t * t * r
        P.append((q(x0, x1, x2), q(y0, y1, y2), ws[0] + (ws[1] - ws[0]) * t))
    L, R = [], []
    for i, (x, y, w) in enumerate(P):
        a, b = P[max(0, i - 1)], P[min(40, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = math.hypot(dx, dy) or 1
        L.append((x - dy / n * w / 2, y + dx / n * w / 2))
        R.append((x + dy / n * w / 2, y - dx / n * w / 2))
    j = lambda q: " L".join(f"{x:.1f},{y:.1f}" for x, y in q)
    (x, y, w), a0 = P[0], math.atan2(R[0][1] - P[0][1], R[0][0] - P[0][0])
    cap = [(x + w / 2 * math.cos(a0 + sg * math.pi * k / 14), y + w / 2 * math.sin(a0 + sg * math.pi * k / 14)) for sg in (1, -1) for k in range(1, 14)]
    cap = cap[:13] if sum(q[1] for q in cap[:13]) < sum(q[1] for q in cap[13:]) else cap[13:]
    return "M" + j(L + R[::-1] + cap) + "Z", "M" + j(L), "M" + j(R), P


def hand(x, y, pose, s, glove=False):
    k = dict(base="#26262c", dark="#050507", light="#5b5b68", mid="#33333b") if glove else SK
    g = ""

    def fing(a, b, w, bend=(0, 0)):
        m = ((a[0] + b[0]) / 2 + bend[0], (a[1] + b[1]) / 2 + bend[1])
        d = f"M{a[0]},{a[1]} Q{m[0]},{m[1]} {b[0]},{b[1]}"
        r = path(d, stroke=k["dark"], w=w + 1.6, o=.75) + path(d, stroke=k["base"], w=w)
        r += path(d, stroke=k["light"], w=w * .35, o=.55, f=1, extra='transform="translate(-1,-1)"')
        if not glove:
            r += ell(b[0], b[1] - .6, w * .28, w * .34, "#f3d3c2", .75)
        return r
    if pose == "haut":
        g += fing((-9, 2), (-20, -11), 7)
        g += rect(-11, -10, 22, 27, k["base"], 8) + ell(5, 5, 7, 10, k["dark"], .28, 3) + ell(-4, 1, 6, 7, k["light"], .55, 3)
        for i, (a, l) in enumerate(((-8.2, 22), (-2.8, 26), (2.8, 24.5), (8, 19))):
            g += fing((a, -7), (a * 1.45, -9 - l), 5.9)
        g += path("M-7,2 C-2,6 4,4 9,-1 M-6,-3 C0,0 5,-2 9,-5", stroke=k["dark"], w=.8, o=.45)
    else:
        g += ell(-5, 2, 13, 12, k["base"], 1, None, -20) + ell(-4, 8, 11, 6, k["dark"], .35, 3)
        for i in range(4):
            g += fing((-1, 10 - i * 6), (15 - abs(i - 1.4) * 1.6, 8.5 - i * 6), 6.3, (2, -1.5))
        g += fing((-8, -6), (9, -16), 6.6, (0, -4))
    return f'<g transform="translate({x},{y}) scale({s * 1.12},1.12)">{g}</g>'


ARM = {"bas": ((71, 108), (93, 196), (88, 290), (46, 38)), "avant": ((72, 108), (98, 214), (136, 126), (46, 29)),
       "haut": ((72, 108), (116, 204), (155, 72), (46, 29))}
HAND = {"avant": (150, 104), "haut": (160, 38)}


def arm(s, pose, col, cuff=None, sleeve=1.0, glove=False):
    a, b, c, w = ARM[pose]
    w = (w[0] * sleeve, w[1] * sleeve)
    P = [(p[0] * s, p[1]) for p in (a, b, c)]
    d, l, r, mid = limb(P, w)
    lit, dim = (l, r) if s < 0 else (r, l)
    dk, lt = mix(col, "#000000", .62), mix(col, "#ffffff", .38)
    o = hand(HAND[pose][0] * s, HAND[pose][1], pose, s, glove) if pose in HAND else ""
    if pose in HAND:          # poignet
        hx, hy = HAND[pose][0] * s, HAND[pose][1] + (8 if pose == "haut" else 6)
        k = SK
        o = path(f"M{P[2][0]},{P[2][1]} L{hx - s * 3},{hy}", stroke=k["dark"], w=21, o=.8) + path(f"M{P[2][0]},{P[2][1]} L{hx - s * 3},{hy}", stroke=k["base"], w=19) + o
    if pose == "bas":
        o += path(d, "#000", o=.35, f=5)
    o += path(d, col)
    i = path(lit, stroke=lt, w=11, o=.55, f=5) + path(dim, stroke=dk, w=17, o=.8, f=5)
    q = mid[21]
    for k in range(5):        # plis du coude
        px, py, _ = mid[15 + k * 3]
        i += path(f"M{px - 19},{py - 5 + k} Q{px},{py + 6} {px + 17},{py - 7 + k * 2}", stroke=dk, w=3.2, o=.5, f=2)
        i += path(f"M{px - 17},{py - 9 + k} Q{px},{py + 2} {px + 14},{py - 11 + k * 2}", stroke=lt, w=2, o=.4, f=2)
    if pose in HAND:
        x, y, _ = mid[38]
        i += path(l.split(" L")[0] + "", stroke="none")
        a1, a2 = l[1:].split(" L")[-3], r[1:].split(" L")[-3]
        i += path(f"M{a1} L{a2}", stroke=cuff or dk, w=5 if cuff else 2.4, o=.95)
    i += '<rect x="-220" y="0" width="440" height="320" filter="url(#tissu)" opacity=".18"/>'
    return o + clip(d, i)


TORSO = "M-25,64 C-44,76 -74,78 -86,104 C-90,150 -78,200 -76,290 L76,290 C78,200 90,150 86,104 C74,78 44,76 25,64 C14,82 -14,82 -25,64Z"


def torso(col, style, logo=""):
    dk, lt = mix(col, "#000000", .6), mix(col, "#ffffff", .32)
    i = ell(78, 190, 38, 120, dk, .8, 14) + ell(-34, 130, 30, 46, lt, .5, 14) + ell(-92, 200, 14, 100, dk, .5, 8)
    for x, y, a, b in ((-70, 120, 34, 50), (62, 124, -36, 46), (-58, 200, 44, 24), (52, 214, -46, 18), (-20, 250, 52, 8), (-66, 160, 22, 60)):
        i += path(f"M{x},{y} q{a * .3},{b * .8} {a},{b}", stroke=dk, w=5, o=.5, f=3) + path(f"M{x - 4},{y - 4} q{a * .3},{b * .8} {a},{b}", stroke=lt, w=3, o=.4, f=3)
    i += logo + '<rect x="-120" y="50" width="240" height="250" filter="url(#tissu)" opacity=".2"/>'
    if style in ("chemise", "chef"):
        i += path("M2,84 C4,150 3,220 3,290", stroke=dk, w=1.8, o=.8) + path("M-3,84 C-1,150 -2,220 -2,290", stroke=lt, w=1.6, o=.6)
        for y in range(108, 290, 34):
            i += ell(-6 if style == "chef" else 0, y, 3, 3, mix(col, "#ffffff", .7), 1) + ell(-6 if style == "chef" else 0, y + .8, 3, 3, "#000", .25, 1)
            if style == "chef":
                i += ell(24, y, 3, 3, "#cfccc6") + ell(24, y + 1, 3, 3, "#000", .25, 1)
    o = path(TORSO, col) + clip(TORSO, i)
    if style == "chemise":
        for s in (-1, 1):
            c = f"M{s * 24},58 L{s * 33},76 L{s * 15},104 L{s * 1},82 C{s * 10},80 {s * 18},72 {s * 24},58Z"
            o += path(c, "#000", o=.4, f=3) + path(c, mix(col, "#ffffff", .1), dk, 1.2)
    elif style != "chef":
        o += path("M-26,64 C-16,86 16,86 26,64", stroke=dk, w=8, o=.9) + path("M-27,63 C-17,84 17,84 27,63", stroke=mix(col, "#ffffff", .12), w=5.4)
    return o


def neck():
    d = "M-21,26 C-20,46 -22,58 -30,68 C-14,90 14,90 30,68 C22,58 20,46 21,26Z"
    return path(d, SK["mid"]) + clip(d, ell(0, 44, 30, 16, SK["dark"], .85, 5) + ell(-9, 72, 9, 10, SK["light"], .4, 5) + path("M-10,52 L-3,80 M10,52 L4,80", stroke=SK["dark"], w=3, o=.35, f=2))


def ears():
    o = ""
    for s in (-1, 1):
        o += ell(s * 37.5, 3, 6, 12, SK["mid"], 1, None, s * 8) + ell(s * 38, 2, 3, 8, SK["dark"], .5, 1, s * 8) + ell(s * 39.6, -1, 1.4, 7, SK["light"], .6, 1)
    return o


def glasses():
    o = ""
    for s in (-1, 1):
        o += f'<rect x="{s * 16.5 - 12}" y="-9.5" width="24" height="19" rx="8.5" fill="#dfeaf2" fill-opacity=".16" stroke="#2a211c" stroke-width="2"/>'
        o += path(f"M{s * 28.5},-3 L{s * 36},-4", stroke="#2a211c", w=1.8)
    return o + path("M-4.5,-2 Q0,-5 4.5,-2", stroke="#2a211c", w=2) + path("M-22,-6 L-15,5 M12,-6 L18,4", stroke="#fff", w=1.8, o=.35)


def toque():
    d = "M-37,-30 L-37,-62 C-62,-74 -52,-108 -28,-104 C-20,-124 20,-124 28,-104 C52,-108 62,-74 37,-62 L37,-30 C20,-37 -20,-37 -37,-30Z"
    i = ell(44, -70, 20, 46, "#7f7c86", .6, 8) + ell(-16, -96, 20, 14, "#ffffff", .9, 8)
    for x in range(-30, 36, 10):
        i += path(f"M{x},-34 C{x},-48 {x * 1.1},-56 {x * 1.35},-88", stroke="#8d8a94", w=2.4, o=.55, f=1)
    i += path("M-38,-58 C-20,-65 20,-65 38,-58", stroke="#8d8a94", w=2.6, o=.7, f=1)
    return path(d, "#f4f2ee", "#a9a6ae", .8) + clip(d, i)


def man(shirt, hair, face, arms, hc, seed, ar=False):
    rnd = random.Random(seed)
    col, h = CLOTH[shirt], HAIR[hc]
    o = ""
    if hair == "long":
        d = "M0,-68 C-46,-68 -50,-20 -48,20 C-47,56 -60,84 -50,112 C-30,120 -16,100 0,96 C16,100 30,120 50,112 C60,84 47,56 48,20 C50,-20 46,-68 0,-68Z"
        fn = lambda: (lambda s: (s * rnd.uniform(26, 54), rnd.uniform(-50, 90), rnd.uniform(-6, 6), rnd.uniform(20, 40), rnd.uniform(-9, 9), 14))(rnd.choice((-1, 1)))
        o += path(d, mix(h, "#000000", .35)) + strands(d, h, rnd, 700, fn, 1.3)
    chef = hair == "chef"
    body = CLOTH["blanc"] if chef else col
    style = "chef" if chef else "pull"
    # logo « Dr Benabderrezak Youcef » sur le tee-shirt ; ar : dessiné à l'envers, car l'image sera retournée
    k, lx, ly = (.42, -46, 150) if chef else (.8, 0, 152)
    lg = f'<g transform="translate({lx},{ly}) scale({-k if ar else k},{k})" opacity=".95">' + (logo_svg("#5a2350") if chef else logo_svg()) + "</g>"
    if shirt == "noir":          # l'espion : sweat à capuche, sans le logo de l'enseignant
        lg = ""
        d = "M0,-80 C-44,-80 -58,-40 -54,8 C-53,34 -50,52 -40,72 L40,72 C50,52 53,34 54,8 C58,-40 44,-80 0,-80Z"
        g = "#4a5160"
        o += path(d, g, "#262a33", 1.4) + clip(d, ell(-36, -44, 14, 30, "#8b94a6", .6, 5) + ell(0, 6, 45, 66, "#14161b", .9, 5))
        cord = path("M-17,80 C-20,104 -16,120 -19,140 M17,80 C20,104 16,120 19,138", stroke="#d8dbe2", w=3.4) + path("M-19,140 l0,7 M19,138 l0,7", stroke="#8b919d", w=4.4)
    o += "".join(arm(s, a, body) for s, a in zip((-1, 1), arms) if a == "bas")
    o += neck() + torso(body, style, lg)
    if shirt == "noir":          # poche ventrale et cordons du sweat
        o += path("M-44,290 L-34,222 L34,222 L44,290", "#3d4350", "#22262e", 2) + cord
    if chef:
        c = "M-28,60 C-14,80 14,80 28,60 L30,72 C16,94 6,92 8,100 L0,112 L-8,100 C-6,92 -16,94 -30,72Z"
        o += path(c, "#000", o=.35, f=3) + path(c, col) + clip(c, ell(20, 84, 12, 22, "#000", .4, 5) + path("M-22,72 C-10,84 -4,88 0,100 M20,74 C10,84 4,90 1,102", stroke="#fff", w=1.6, o=.3, f=1))
    o += "".join(arm(s, a, body) for s, a in zip((-1, 1), arms) if a != "bas")
    o += ears() + face_svg(face, h, rnd)
    o += beard(h, rnd, hair == "long")          # tous les hommes ont une barbe
    o += mouth(face)
    if chef:
        o += clip("M-40,4 L-40,-40 L40,-40 L40,4 L34,2 L33,-24 L-33,-24 L-34,2Z", hair_short(h, rnd)) + ell(0, -28, 34, 6, SK["dark"], .4, 3) + toque()
    elif hair == "long":
        o += hair_short(h, rnd) + glasses()
    else:
        o += hair_short(h, rnd)
    return o


KHIMAR = "M0,-64 C36,-64 48,-36 46,-4 C46,26 54,50 72,76 C92,102 98,170 98,290 L-98,290 C-98,170 -92,102 -72,76 C-54,50 -46,26 -46,-4 C-48,-36 -36,-64 0,-64Z"
SLIT = "M-33,-10 C-18,-19 18,-19 33,-10 C36,-2 36,5 33,9.5 C16,15 -16,15 -33,9.5 C-36,5 -36,-2 -33,-10Z"
VEIL = "M-37,7 C-18,15 18,15 37,7 C40,34 48,62 50,98 C24,114 -24,114 -50,98 C-48,62 -40,34 -37,7Z"


def woman(face, arms, trim, seed):
    rnd = random.Random(seed)
    n, lt, tr = CLOTH["noir"], "#6a6a78", TRIM[trim]
    o = "".join(arm(s, a, "#1b1b20", tr, 1.12) for s, a in zip((-1, 1), arms) if a == "bas")
    o += path(KHIMAR, n)
    i = ell(-26, -40, 16, 22, lt, .5, 8) + ell(-66, 108, 22, 30, lt, .4, 14) + ell(60, 112, 14, 24, lt, .22, 14)
    for x0, y0, c, x1, y1 in ((-42, 10, -56, -70, 285), (-36, 40, -44, -40, 285), (40, 14, 60, 78, 285), (34, 46, 40, 46, 285), (-12, 110, -10, -14, 285), (14, 112, 16, 18, 285),
                              (-60, 62, -84, -92, 285), (62, 64, 84, 94, 285)):
        i += path(f"M{x0},{y0} C{c},{y0 + 60} {(c + x1) / 2},{y1 - 80} {x1},{y1}", stroke=lt, w=6, o=.42, f=3)
        i += path(f"M{x0 + 9},{y0 + 4} C{c + 9},{y0 + 60} {(c + x1) / 2 + 9},{y1 - 80} {x1 + 8},{y1}", stroke="#000", w=8, o=.85, f=3)
    # sac en bandoulière : la couleur du personnage
    i += path("M-74,70 C-20,150 40,210 96,262", stroke="#000", w=17, o=.6, f=3) + path("M-74,68 C-20,148 40,208 96,260", stroke=mix(tr, "#000000", .25), w=11)
    i += path("M-74,65.5 C-20,145.5 40,205.5 96,257.5", stroke=mix(tr, "#ffffff", .35), w=1.4, o=.8)
    i += '<rect x="-120" y="-70" width="240" height="370" filter="url(#tissu)" opacity=".25"/>'
    o += clip(KHIMAR, i) + path(KHIMAR, stroke="#4d4d59", w=1.2, o=.7)
    # regard
    o += path(SLIT, SK["base"])
    g = ell(38, 0, 12, 22, SK["dark"], .5, 5) + ell(0, -17, 40, 6, SK["dark"], .6, 3) + ell(0, 14, 40, 5, SK["dark"], .55, 3)
    g += path("M4,-12 C4,0 6,8 9,16", stroke=SK["dark"], w=4, o=.4, f=2) + path("M-1.5,-10 L-1.5,14", stroke=SK["light"], w=3.6, o=.75, f=2) + ell(-19, 9, 9, 4, SK["light"], .5, 3)
    for s in (-1, 1):
        g += brow(s, face, "#2a1a12", rnd, True) + eye(s * 16.2, face, True)
    o += clip(SLIT, g)
    o += path("M-34,-10 C-18,-20 18,-20 34,-10", stroke="#000", w=3) + path("M-37,-12.5 C-20,-23.5 20,-23.5 37,-12.5", stroke=tr, w=2.2)
    # voile du visage
    o += path(VEIL, "#000", o=.8, f=5) + path(VEIL, "#1f1f25")
    i = ell(-4, 21, 7, 9, lt, .7, 5) + ell(-24, 40, 9, 26, lt, .42, 8) + ell(34, 56, 12, 40, "#000", .6, 8)
    for x0, x1, k in ((-28, -40, .5), (-16, -24, .5), (-5, -7, .45), (8, 9, .4), (20, 26, .35), (30, 41, .3)):
        i += path(f"M{x0},16 C{x0 * 1.05},46 {x1},70 {x1},108", stroke=lt, w=3.6, o=k, f=2) + path(f"M{x0 + 5},16 C{x0 * 1.05 + 5},46 {x1 + 6},70 {x1 + 6},108", stroke="#000", w=4.6, o=.75, f=2)
    i += '<rect x="-60" y="0" width="120" height="120" filter="url(#tissu)" opacity=".25"/>'
    o += clip(VEIL, i) + path("M-37,7 C-18,15 18,15 37,7", stroke="#5c5c69", w=1.8) + path("M-50,98 C-24,114 24,114 50,98", stroke=tr, w=2.4)
    o += "".join(arm(s, a, "#1f1f25", tr, 1.15) for s, a in zip((-1, 1), arms) if a != "bas")
    return o


# personnage : 28 x 27 mm ; le milieu du corps en x, y de 0 (bas) à 27
S = .064


def person_sprite(shirt, hair, face, arms, hc, ar=False):
    seed = 7
    body = woman(face, arms, hc, seed) if hair == "niqab" else man(shirt, hair, face, arms, hc, seed, ar)
    x0, top = -14 / S, -(27 - 15.8) / S
    return sprite("p-" + "-".join((shirt, hair, face, *arms, hc) + (("ar",) if ar else ())), body, 28, 28, f"{x0} {top} {28 / S} {28 / S}")


# ------------------------------------------------------------------ objets (unité = 0,1 mm)
def obj(kind, w, h, body):
    """(w, h) en mm ; dessin en dixièmes de mm, origine en haut à gauche."""
    return sprite(kind, body, w, h, f"0 0 {w * 10} {h * 10}")


def desk_sprite(w):
    W = w * 10
    g1, f1 = grad(((0, "#c99a66"), (1, "#a97845")))
    g2, f2 = grad(((0, "#5f3d22"), (.25, "#8a5c34"), (1, "#6e4626")))
    return obj(f"bureau{w}", w, 7.6, g1 + g2 + rect(3, 14, W - 6, 62, f2) + rect(3, 14, W - 6, 62, "#fff", extra='filter="url(#bois)"')
               + rect(3, 14, W - 6, 9, "#000", 0, .5, 3) + rect(0, 4, W, 12, f1, 1.5) + rect(0, 4, W, 9, "#fff", extra='filter="url(#bois)"')
               + rect(0, 4, W, 1.6, "#f3d3a4", .6, .8) + rect(0, 14, W, 2, "#3c2412", 0, .7))


def monitor_sprite(w, h):
    W, H_ = w * 10, h * 10
    g1, f1 = grad(((0, "#3b3e45"), (.5, "#17181c"), (1, "#2a2c32")), 0, 0, 1, 1)
    g2, f2 = grad(((0, "#8b9097"), (.5, "#d4d7db"), (1, "#7d8288")), 0, 0, 1, 0)
    g3, f3 = grad(((0, "#ffffff"), (1, "#e6ebf1")))
    b = ell(W / 2, H_ + 25, W * .36, 4, "#000", .5, 3) + rect(W / 2 - 9, H_ - 4, 18, 22, f2) + rect(W / 2 - 9, H_ - 2, 18, 6, "#000", 0, .5, 2)
    b += rect(W / 2 - 30, H_ + 17, 60, 6, f2, 2.5) + rect(W / 2 - 30, H_ + 17, 60, 1.4, "#fff", 1, .7)
    b += rect(1, 1, W - 2, H_ - 2, f1, 4) + rect(5, 5, W - 10, H_ - 15, f3, 1) + rect(1.6, 1.6, W - 3.2, 1.2, "#8d929b", 1, .7) + ell(W / 2, H_ - 5, 1.2, 1.2, "#7fd6ff")
    return obj(f"ecran{w}", w, h + 2.8, g1 + g2 + g3 + b)


def editor_sprite():
    rnd = random.Random(3)
    b = rect(0, 0, 126, 77, "#1e2430") + rect(0, 0, 126, 8, "#303848") + "".join(ell(6 + 6 * i, 4, 1.7, 1.7, c) for i, c in enumerate(("#ff5f57", "#febc2e", "#28c840")))
    b += rect(0, 8, 12, 69, "#252c3a")
    y = 14
    for ind, words in ((0, 2), (0, 3), (1, 4), (1, 3), (2, 4), (2, 2), (1, 3), (0, 1), (0, 3), (1, 4)):
        b += rect(4, y, 4, 2, "#5b6579", 1)
        x = 17 + ind * 9
        for _ in range(words):
            w = rnd.uniform(7, 20)
            b += rect(round(x, 1), y - .4, round(w, 1), 2.7, rnd.choice(("#c792ea", "#82aaff", "#c3e88d", "#ffcb6b", "#f78c6c", "#dfe6f3")), 1)
            x += w + 3
        y += 6.1
    return obj("code", 12.6, 7.7, b + path("M70,0 L126,0 L126,50Z", "#fff", o=.06))


def sheet_sprite(w, h, tone, n):
    W, H_ = w * 10, h * 10
    g, f = grad(((0, "#ffffff"), (1, "#e9e5dc")), 0, 0, 1, 1)
    m = 5
    b = path(f"M{m},{m} L{W + m},{m} L{W + m},{H_ + m} L{m},{H_ + m}Z", "#000", o=.45, f=3, extra='transform="translate(2,3)"')
    b += path(f"M{m},{m} L{W + m},{m} C{W + m - 1},{H_ * .5} {W + m + 1},{H_ * .8} {W + m},{H_ + m} L{m},{H_ + m} C{m + 1},{H_ * .6} {m - 1},{H_ * .3} {m},{m}Z", f, "#b9b4a8", .5)
    k = max(4, int(H_ / 7))
    rnd = random.Random(5)
    b += rect(m + W * .22, m + 7, W * .56, 3, tone, 1)
    y = m + 16
    while y < H_ + m - 6:
        x = m + W * .1
        end = m + W * (.9 if rnd.random() > .25 else .6)
        while x < end - 2:
            l = min(rnd.uniform(3, 9), end - x)
            b += rect(round(x, 1), y, round(l, 1), 1.5, "#4b4a50", .7, .8)
            x += l + 1.7
        y += 4.6
    return obj(f"feuille{w}x{h}", w + 1.2, h + 1.2, g + b), k


def printer_sprite():
    g1, f1 = grad(((0, "#f2f3f4"), (.55, "#cfd2d6"), (1, "#9a9ea5")))
    g2, f2 = grad(((0, "#5a5e66"), (1, "#2b2d33")))
    g3, f3 = grad(((0, "#ffffff"), (1, "#d9d6cf")), 0, 0, 1, 1)
    b = ell(75, 128, 70, 6, "#000", .55, 5)
    b += path("M42,4 L108,2 L111,54 L39,54Z", f3, "#b9b4a8", .6) + "".join(rect(50, 12 + 6 * i, 50 - (i % 3) * 8, 1.6, "#77757c", .6, .6) for i in range(5))
    b += path("M30,34 L120,34 L126,54 L24,54Z", f2) + path("M42,4 L108,2 L109.5,40 L40.5,40Z", f3) + "".join(rect(50, 11 + 5 * i, 50 - (i % 3) * 8, 1.5, "#77757c", .6, .6) for i in range(5))
    b += rect(6, 48, 138, 78, f1, 7) + rect(6, 48, 138, 5, "#fff", 3, .8, 1) + rect(128, 52, 15, 70, "#6c7077", 5, .55, 3)
    b += rect(100, 55, 36, 14, "#24262b", 2) + rect(103, 57.5, 17, 9, "#7d2020", 1) + rect(105, 60, 13, 1.5, "#ffb4a8") + rect(105, 63, 8, 1.5, "#ffb4a8")
    b += ell(130, 62, 4, 4, "#ff2a1a", .55, 3) + ell(130, 62, 2.3, 2.3, "#ff5040") + ell(129.3, 61.3, .8, .8, "#fff")
    b += rect(22, 76, 106, 17, "#111215", 3) + rect(22, 88, 106, 5, "#3a3c42", 2)
    c = "M34,84 L42,78 L56,83 L66,77 L80,82 L94,77 L112,84 L116,100 L104,112 L93,103 L82,116 L70,104 L58,114 L48,103 L36,109 L30,97Z"
    b += path(c, "#000", o=.55, f=3) + path(c, "#f7f5f0", "#a8a49a", .7)
    b += clip(c, "".join(path(d, col, o=.6, f=1) for d, col in (("M42,78 L56,83 L48,103Z", "#c3beb2"), ("M66,77 L80,82 L70,104Z", "#c9c4b8"), ("M94,77 L112,84 L104,112Z", "#bcb7ab"), ("M56,83 L58,114 L70,104Z", "#dcd8ce"), ("M80,82 L82,116 L93,103Z", "#d6d2c7"), ("M34,84 L36,109 L48,103Z", "#e8e4da")))
              + path("M42,78 L48,103 L58,114 M56,83 L48,103 M66,77 L70,104 L82,116 M80,82 L93,103 L104,112 M94,77 L93,103 M112,84 L104,112", stroke="#8f8a7e", w=.8, o=.8))
    b += rect(16, 118, 118, 4, "#000", 2, .25, 1)
    return obj("imprimante", 15, 13.4, g1 + g2 + g3 + b)


def dish_sprite():
    rnd = random.Random(11)
    g1, f1 = grad(((0, "#c77b3a"), (.45, "#a3511f"), (1, "#5e2a10")))
    b = "".join(path(f"M{x},52 C{x + 12},38 {x - 12},28 {x + 2},8", stroke="#fff", w=6, o=.5, f=5) for x in (48, 66, 82))
    b += ell(65, 115, 56, 6, "#000", .55, 5)
    m = "M14,88 C22,58 48,50 65,50 C84,50 108,58 116,88Z"
    b += path(m, "#dfb45f")
    i = ell(92, 80, 26, 22, "#8a5a1e", .55, 8) + ell(48, 62, 18, 9, "#ffe9b0", .7, 5)
    for _ in range(950):
        i += ell(round(rnd.uniform(12, 118), 1), round(rnd.uniform(49, 90), 1), 1, .8, rnd.choice(("#f6dc9a", "#e9c274", "#c79640", "#fff0c4", "#b07f30")), .9)
    b += clip(m, i)
    for x, y, r, w, c in ((40, 68, -28, 25, "#d9691e"), (88, 66, 30, 25, "#d9691e"), (64, 57, 4, 24, "#5f8f36"), (56, 74, 12, 20, "#e8892f"), (78, 78, -12, 22, "#6d9b3f")):
        b += f'<g transform="rotate({r} {x} {y})">' + rect(x - w / 2, y - 3, w, 9, "#000", 4, .35, 2) + rect(x - w / 2, y - 5, w, 9, c, 4.4) + rect(x - w / 2 + 3, y - 4, w - 7, 2, "#fff", 1, .45, 1) + rect(x - w / 2 + 2, y + 1, w - 4, 3, "#000", 2, .22, 1) + "</g>"
    for x, y in ((30, 80), (50, 60), (74, 68), (98, 80), (66, 84), (90, 54), (44, 82), (82, 88)):
        b += ell(x, y + 1, 3.6, 3.2, "#6b4312", .6, 1) + ell(x, y, 3.3, 3, "#e3bd78") + ell(x - 1, y - 1, 1.1, .9, "#fff3cf")
    b += path("M4,86 C24,95 106,95 126,86 C122,106 98,114 65,114 C32,114 8,106 4,86Z", f1)
    b += path("M4,86 C24,95 106,95 126,86", stroke="#f0b27a", w=2) + path("M16,98 C40,107 90,107 114,98", stroke="#f3d9a8", w=2.4, o=.85, extra='stroke-dasharray="1 5"')
    b += path("M18,93 C28,102 40,107 52,109", stroke="#fff", w=4, o=.35, f=2)
    return obj("couscous", 13, 12.2, g1 + b)


def phone_sprite(w, h):
    W, H_ = w * 10, h * 10
    g1, f1 = grad(((0, "#5a5e67"), (.5, "#1b1c21"), (1, "#3a3d45")), 0, 0, 1, 1)
    g2, f2 = grad(((0, "#ffffff"), (1, "#e3ebf3")))
    r = W * .13
    b = rect(5, 6, W, H_, "#000", r, .45, 3) + rect(3, 3, W, H_, f1, r) + rect(3 + W * .06, 3 + W * .06, W * .88, H_ - W * .12, f2, r * .75)
    b += rect(3 + W * .38, 3 + W * .1, W * .24, W * .055, "#1b1c21", W * .03) + rect(3 + W * .34, H_ - W * .09, W * .32, W * .03, "#1b1c21", 1, .7)
    b += path(f"M{3 + W * .55},{3 + W * .06} L{3 + W * .94},{3 + W * .06} L{3 + W * .94},{H_ * .4}Z", "#fff", o=.35)
    return obj(f"telephone{w}", w + .8, h + .8, g1 + g2 + b)


def box_sprite():
    g1, f1 = grad(((0, "#b98a58"), (1, "#8a6034")))
    g2, f2 = grad(((0, "#dcb27c"), (1, "#b98a58")))
    b = ell(70, 104, 64, 5, "#000", .5, 5) + rect(8, 34, 124, 68, f1, 3) + rect(8, 34, 124, 68, "#fff", 3, extra='filter="url(#bois)" fill-opacity=".9"')
    b += path("M8,36 L18,10 L122,10 L132,36Z", f2, "#6b4522", 1) + rect(8, 34, 124, 5, "#5a3a1c", 0, .6, 1)
    for x in (24, 108):
        b += rect(x, 12, 9, 90, "#7d8288", 1) + rect(x, 12, 3, 90, "#dfe2e6", 1, .6) + ell(x + 4.5, 46, 1.8, 1.8, "#3b3e44") + ell(x + 4.5, 92, 1.8, 1.8, "#3b3e44")
    return obj("coffre", 14, 11, g1 + g2 + b)


def key_sprite():
    g1, f1 = grad(((0, "#ffe9a6"), (.5, "#d9a52f"), (1, "#8a5f0e")))
    b = ('<path d="M14,2 A12,12 0 1 0 14.1,2Z M11,8 A5,5 0 1 1 10.9,8Z" transform="translate(4 4)" fill="' + f1 + '" stroke="#6d4a08" stroke-width="1" fill-rule="evenodd"/>')
    b += rect(28, 15, 44, 6, f1, 1) + rect(58, 20, 5, 9, f1, 1) + rect(67, 20, 5, 7, f1, 1) + rect(30, 16, 40, 1.6, "#fff", 1, .6)
    return obj("cle-or", 8, 3.6, g1 + b)


def usb_sprite():
    g1, f1 = grad(((0, "#e2453d"), (.5, "#b01f24"), (1, "#6d0f15")))
    g2, f2 = grad(((0, "#f4f5f6"), (.5, "#b3b8bf"), (1, "#7c8189")))
    b = rect(6, 12, 60, 17, "#000", 4, .45, 3) + rect(43, 8.5, 23, 13, f2, 1) + rect(50, 11, 4.5, 3, "#3b3e44") + rect(57, 11, 4.5, 3, "#3b3e44") + rect(50, 16.4, 4.5, 3, "#3b3e44") + rect(57, 16.4, 4.5, 3, "#3b3e44")
    b += rect(4, 5, 41, 20, f1, 5) + rect(8, 7, 32, 3, "#fff", 1.5, .55, 1) + ell(11, 15, 3, 3, "#4d0a0e") + ell(11, 15, 1.6, 1.6, "#2a0507") + rect(19, 13, 18, 4, "#fff", 1, .8)
    return obj("usb", 7, 3.2, g1 + g2 + b)


def car_sprite(smoke):
    g1, f1 = grad(((0, "#7fb2dd"), (.35, "#2f74ad"), (.7, "#1d4f7d"), (1, "#102f4c")))
    g2, f2 = grad(((0, "#dcecf5"), (.5, "#7c97a8"), (1, "#33434e")), 0, 0, 1, 1)
    b = ell(108, 101, 92, 7, "#000", .6, 5)
    body = "M14,86 C10,72 12,62 26,58 C42,54 54,52 62,50 C74,34 84,26 104,25 C132,23 148,28 164,48 C184,50 198,55 200,66 C202,78 201,84 198,88 L14,90Z"
    b += path(body, f1)
    i = path("M12,68 C60,60 150,60 202,70", stroke="#d6ecff", w=3, o=.75, f=2) + path("M12,80 L202,82", stroke="#0a1f33", w=4, o=.5, f=2) + ell(110, 28, 34, 3, "#e8f5ff", .8, 2)
    i += path("M108,50 L110,88 M66,52 C64,66 66,80 70,88 M160,50 C162,66 158,80 152,88", stroke="#0c2338", w=1.1, o=.9)
    i += rect(94, 60, 9, 2.4, "#cfd8df", 1) + rect(146, 60, 9, 2.4, "#cfd8df", 1)
    b += clip(body, i)
    b += path("M68,50 C78,36 88,31 105,30.5 L106,50Z", f2, "#14212b", 1.6) + path("M111,30.4 C130,29.5 143,33 156,49 L112,50Z", f2, "#14212b", 1.6)
    b += path("M80,48 L92,34 M124,48 L132,33", stroke="#fff", w=4, o=.45, f=1)
    b += path("M14,64 C20,59 28,59 32,62 C29,69 20,72 13,71Z", "#fdf3cf", "#5b6670", .8) + ell(21, 65, 3, 2.6, "#fff", .9, 1) + path("M192,58 C198,60 200,65 200,69 L190,67Z", "#b4161c", "#4d080b", .6)
    b += rect(8, 80, 20, 7, "#27323b", 3) + rect(188, 80, 14, 7, "#27323b", 3)
    for x in (50, 164):
        b += path(f"M{x - 21},90 A21,21 0 0 1 {x + 21},90Z", "#07111a") + ell(x, 88, 16.5, 16.5, "#17181a") + ell(x, 88, 15, 15, "#2b2d30") + ell(x, 88, 10.5, 10.5, "#aeb4ba") + ell(x, 88, 9, 9, "#3b3f44")
        b += "".join(path(f"M{x},88 L{x + 9.5 * math.cos(a):.1f},{88 + 9.5 * math.sin(a):.1f}", stroke="#d3d8dc", w=2.6) for a in (k * math.tau / 5 - 1.57 for k in range(5))) + ell(x, 88, 2.6, 2.6, "#8f959b")
    if smoke:
        for x, y, r, op in ((30, 50, 9, .8), (24, 38, 12, .75), (34, 26, 14, .7), (22, 14, 13, .55), (42, 12, 11, .45)):
            b += ell(x, y, r, r * .9, "#a9a9ae", op, 5) + ell(x + 4, y + 3, r * .6, r * .5, "#5f5f66", op * .8, 5)
    return obj("voiture" + ("-fumee" if smoke else ""), 21, 10.8, g1 + g2 + b)


def robot_sprite(face="joie"):
    """Zed, la mascotte : un petit robot, une cloche de Gauss sur le ventre. face : joie, wow, pense, triste, fier."""
    g1, f1 = grad(((0, "#ffffff"), (.6, "#efeaf6"), (1, "#c9bedb")), 0, 0, .35, 1)
    g2, f2 = grad(((0, "#3d2f5c"), (1, "#1d1530")), 0, 0, 0, 1)
    g3, f3 = grad(((0, "#f6a9c0"), (1, "#d96c8f")))
    ec = "#7df3e1"
    b = ell(90, 226, 46, 6, "#3a2a50", .35, 5)
    # bras, corps
    haut = face in ("joie", "wow", "fier")
    b += path("M40,152 C22,150 14,166 18,182", stroke="#b7a9cf", w=13) + path("M40,152 C22,150 14,166 18,182", stroke="#ece6f5", w=8) + ell(18, 185, 9, 9, f3)
    d = "M140,152 C158,148 166,130 164,114" if haut else "M140,152 C158,152 160,136 138,128" if face == "pense" else "M140,152 C158,150 166,166 162,182"
    x, y = (164, 110) if haut else (134, 126) if face == "pense" else (162, 185)
    bras = path(d, stroke="#b7a9cf", w=13) + path(d, stroke="#ece6f5", w=8) + ell(x, y, 9, 9, f3)
    corps = "M90,120 C126,120 144,136 144,166 C144,198 122,214 90,214 C58,214 36,198 36,166 C36,136 54,120 90,120Z"
    b += path(corps, f1, "#a594c4", 1.6) + clip(corps, ell(90, 126, 48, 10, "#5a4680", .4, 5) + ell(138, 196, 20, 26, "#8f7db3", .35, 8))
    b += rect(60, 152, 60, 40, "#f8f3fd", 9, extra='stroke="#cfc3e2" stroke-width="1.5"') + path("M65,185 C80,184 80,160 90,160 C100,160 100,184 115,185", stroke="#d96c8f", w=4) + path("M65,186 L115,186", stroke="#6d4c8f", w=2)
    # antenne, oreilles, tête
    b += path("M90,34 L90,18", stroke="#a594c4", w=5) + ell(90, 13, 12, 12, "#f6a9c0", .55, 3) + ell(90, 13, 8, 8, f3) + ell(87, 10, 2.6, 2.6, "#fff", .9)
    b += rect(9, 64, 20, 34, f3, 9) + rect(151, 64, 20, 34, f3, 9)
    tete = "M90,30 C140,30 160,46 160,80 C160,114 140,130 90,130 C40,130 20,114 20,80 C20,46 40,30 90,30Z"
    b += path(tete, f1, "#a594c4", 1.6) + clip(tete, ell(150, 118, 26, 26, "#8f7db3", .3, 8) + ell(60, 38, 30, 6, "#fff", .95, 3))
    b += path("M90,44 C130,44 146,54 146,80 C146,106 130,116 90,116 C50,116 34,106 34,80 C34,54 50,44 90,44Z", f2, "#0f0a1c", 1.5)
    b += path("M46,62 C54,50 78,48 96,49 C76,54 58,62 50,78Z", "#fff", o=.16)
    g = lambda s: f'<g opacity=".7" filter="url(#b3)">{s}</g>' + s
    if face == "joie":
        e = path("M56,80 C60,66 74,66 78,80", stroke=ec, w=6.5) + path("M102,80 C106,66 120,66 124,80", stroke=ec, w=6.5) + path("M78,94 C84,103 96,103 102,94", stroke=ec, w=5)
    elif face == "wow":
        e = ell(67, 75, 11, 13, ec) + ell(113, 75, 11, 13, ec) + ell(90, 100, 6, 7, ec)
    elif face == "pense":
        e = ell(70, 72, 8, 9, ec) + ell(114, 72, 8, 9, ec) + path("M80,99 L100,95", stroke=ec, w=5) + path("M104,55 L122,58", stroke=ec, w=4)
    elif face == "triste":
        e = ell(67, 80, 8, 9, ec) + ell(113, 80, 8, 9, ec) + path("M80,102 C85,95 95,95 100,102", stroke=ec, w=5) + path("M56,66 L74,61 M106,61 L124,66", stroke=ec, w=4)
    else:
        st = lambda x: "M" + " L".join(f"{x + r * math.sin(k * math.pi / 5):.1f},{76 - r * math.cos(k * math.pi / 5):.1f}" for k, r in enumerate([15, 6.5] * 5)) + "Z"
        e = path(st(67), "#ffd76a") + path(st(113), "#ffd76a") + path("M76,95 C82,107 98,107 104,95Z", ec)
    b += g(e) + ell(50, 96, 8, 5, "#ff8fb0", .6, 2) + ell(130, 96, 8, 5, "#ff8fb0", .6, 2)
    return obj("zed-" + face, 18, 23.4, g1 + g2 + g3 + b + bras)


def small(name):
    if name == "cadenas" or name == "cadenas-ouvert":
        ouv = name.endswith("ouvert")
        a, c, d = ("#a8d27f", "#4f8a2a", "#28500f") if ouv else ("#f3cf6a", "#c98f1d", "#76500a")
        g1, f1 = grad(((0, a), (.5, c), (1, d)))
        g2, f2 = grad(((0, "#7d828a"), (.4, "#eef0f2"), (1, "#6a6f77")), 0, 0, 1, 0)
        sh = "M34,26 L34,14 C34,2 54,2 54,14 L54,17" if ouv else "M13,28 L13,16 C13,3 33,3 33,16 L33,28"
        b = rect(6, 25, 36, 30, "#000", 4, .5, 3) + path(sh, stroke="#4c5057", w=7) + path(sh, stroke=f2, w=5) + path(sh, stroke="#fff", w=1.2, o=.6)
        b += rect(5, 24, 36, 29, f1, 4) + rect(7, 25.5, 32, 3, "#fff", 1.5, .55, 1) + ell(23, 36, 3.6, 3.6, "#2a1c04") + path("M23,37 L20.5,46 L25.5,46Z", "#2a1c04")
        return obj(name, 6, 5.8, g1 + g2 + b), 6, 5.8
    if name == "appareil":
        g1, f1 = grad(((0, "#5b5e66"), (.3, "#2b2d33"), (1, "#101114")))
        b = rect(5, 14, 54, 32, "#000", 5, .5, 3) + rect(20, 4, 20, 12, f1, 3) + rect(4, 11, 54, 32, f1, 4) + rect(4, 20, 54, 14, "#17181b") + rect(8, 7.5, 9, 4, "#b9bdc4", 1) + rect(6, 12, 50, 1.4, "#a4a8b0", 1, .7)
        b += ell(32, 28, 14, 14, "#0b0c0e") + ell(32, 28, 12.4, 12.4, "#4a4d55") + ell(32, 28, 10.6, 10.6, "#0d0f14") + ell(32, 28, 7.6, 7.6, "#1f3560") + ell(33, 30, 4, 3.4, "#5b3b8a", .8, 1) + ell(29, 24.5, 2.4, 1.8, "#fff", .9) + ell(51, 16.4, 2.6, 2, "#fff4c8")
        return obj(name, 6.4, 5, g1 + b), 6.4, 5
    if name == "cle":
        g1, f1 = grad(((0, "#f6f7f8"), (.5, "#aab0b7"), (1, "#5f656d")), 0, 0, 1, 0)
        d = "M26,72 L26,34 C15,30 11,20 14,9 L22,17 L31,17 L39,9 C43,20 38,30 35,34 L35,72 C35,80 26,80 26,72Z"
        b = path(d, "#000", o=.5, f=3, extra='transform="translate(2,2)"') + path(d, f1, "#4c5158", .9) + path("M30.5,38 L30.5,70", stroke="#6d737b", w=3) + path("M28,36 L28,72", stroke="#fff", w=1.2, o=.8)
        return obj(name, 8.4, 8.6, g1 + f'<g transform="translate(15 1) rotate(38 27 42)">{b}</g>'), 8.4, 8.6
    b = "".join(ell(x, y + 3, r, r * .8, "#5f7f9c", .5, 5) for x, y, r in ((24, 34, 16), (46, 26, 20), (66, 34, 17)))
    b += "".join(ell(x, y, r, r * .82, "#ffffff", 1, 3) for x, y, r in ((22, 32, 15), (42, 22, 18), (62, 30, 17), (44, 36, 26)))
    b += ell(48, 42, 30, 6, "#9fbbd3", .7, 5) + ell(34, 18, 9, 6, "#fff", 1, 3)
    b += path("M44,40 L44,24 M37,30 L44,22.5 L51,30", stroke="#2f7fc0", w=4.4)
    return obj("nuage", 10, 7, f'<g transform="translate(6 7)">{b}</g>'), 10, 7


# ------------------------------------------------------------------ décors (46 x 38 mm, flous comme une photo)
def room(kind):
    rnd = random.Random(kind)
    if kind == "rue":
        g1, f1 = grad(((0, "#9cc7e8"), (1, "#f1ece0")))
        b = g1 + rect(0, 0, 460, 380, f1)
        x = -20
        while x < 460:
            w, h = rnd.randint(60, 95), rnd.randint(130, 215)
            c = rnd.choice(("#e9ddc9", "#d9c3a5", "#efe7da", "#cdb79b"))
            b += rect(x, 270 - h, w, h, c)
            for i in range(int(w / 24)):
                for j in range(int(h / 34)):
                    b += rect(x + 8 + i * 24, 280 - h + j * 34, 11, 17, "#6c8aa0", 1, .8)
            x += w + 3
        for x in (40, 230, 420):
            b += rect(x - 4, 200, 8, 80, "#6b4a30") + "".join(ell(x + rnd.randint(-26, 26), 185 + rnd.randint(-28, 24), 26, 23, rnd.choice(("#6f9a50", "#5b8641", "#84ad63"))) for _ in range(9))
        b += rect(0, 262, 460, 22, "#c9c3b8") + rect(0, 282, 460, 100, "#82848a") + "".join(rect(x, 335, 50, 5, "#f3f1ea") for x in range(-10, 460, 95))
        blur = 3
    else:
        base = {"bureau": ("#ece6dc", "#cdc2b2"), "cuisine": ("#f0eadf", "#d5cab7"), "classe": ("#e7ebe6", "#c5ccc4"), "labo": ("#e3e8ee", "#bdc7d2")}[kind]
        g1, f1 = grad(((0, base[0]), (1, base[1])))
        b = g1 + rect(0, 0, 460, 380, f1)
        g2, f2 = grad(((0, "#ffffff"), (1, "#d3e7f5")))
        b += g2
        if kind in ("bureau", "labo"):
            b += rect(28, 30, 150, 190, "#fbfaf7") + rect(38, 40, 60, 170, f2) + rect(107, 40, 60, 170, f2) + ell(80, 190, 40, 26, "#a9c79a", .7, 5) + ell(140, 196, 36, 22, "#9dbd8f", .7, 5)
            b += path("M10,20 C24,90 20,170 8,250 L50,250 C44,170 44,90 58,20Z", "#c9b79c" if kind == "bureau" else "#9fb2c6", o=.9) + path("M150,20 C164,90 168,170 160,250 L204,250 C196,170 196,90 200,20Z", "#c9b79c" if kind == "bureau" else "#9fb2c6", o=.9)
            b += path("M38,210 L170,210 L330,380 L60,380Z", "#fff6dc", o=.35, f=14)
            for yy in (96, 170, 244):
                x = 262
                while x < 440:
                    w, h = rnd.randint(8, 17), rnd.randint(42, 60)
                    b += rect(x, yy - h, w, h, rnd.choice(("#8c4a3c", "#46617c", "#6c7f55", "#b3925a", "#5a4a68", "#c9bba4", "#7d5a43")), 1)
                    x += w + (1 if rnd.random() < .85 else 26)
                b += rect(252, yy, 200, 9, "#9a7048")
        elif kind == "cuisine":
            for i in range(0, 460, 46):
                for j in range(150, 270, 40):
                    b += rect(i + 2, j + 2, 42, 36, rnd.choice(("#f7f3ea", "#efe8da", "#e6ddcb", "#d9e4e6")), 2)
            for x in (10, 160, 310):
                b += rect(x, 0, 140, 118, "#b98a58", 3) + rect(x + 10, 10, 120, 98, "#c89a68", 3) + rect(x + 118, 50, 5, 22, "#6b5a48", 2)
            b += path("M20,140 L440,140", stroke="#6a6a6e", w=4)
            for x, c in ((70, "#a9543a"), (150, "#8d9299"), (330, "#c17a3a"), (400, "#8d9299")):
                b += rect(x - 2, 140, 4, 26, "#55565a") + ell(x, 186, 25, 22, c) + ell(x - 7, 180, 9, 8, "#fff", .4, 5)
            b += rect(0, 268, 460, 16, "#8a6440") + rect(0, 284, 460, 100, "#a87c50")
        else:
            b += rect(70, 34, 320, 160, "#8b6238", 3) + rect(80, 44, 300, 140, "#31523f") + "".join(path(f"M{100 + 8 * i},{70 + 26 * i} l{rnd.randint(90, 190)},0", stroke="#dfe8df", w=3, o=.55) for i in range(4))
            b += rect(12, 60, 42, 58, "#e6c36a", 2) + rect(410, 60, 40, 58, "#7ba0bf", 2)
            for x in range(0, 460, 118):
                b += rect(x + 8, 250, 100, 12, "#b98a58", 2) + rect(x + 20, 262, 8, 110, "#6b6d72") + rect(x + 88, 262, 8, 110, "#6b6d72")
        blur = 5
    return sprite("decor-" + kind, f'<g filter="url(#b{blur})">{b}</g>' + rect(-20, -20, 500, 420, "#ffffff", 0, .34) + ell(230, 400, 300, 60, "#3a2a20", .22, 14), 46, 38, "14 8 432 357")
