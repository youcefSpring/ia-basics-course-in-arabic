"""Scènes réalistes pleine largeur des diapos (152 x 62 mm) : un décor flou comme une photo, des personnages
éclairés, un téléphone tenu en main. Peint en SVG, rendu par Chromium, puis étalonné (lumière, grain) avec PIL.
Unité : 0,1 mm. Une image n'est refaite que si son dessin change."""
import base64
import hashlib
import math
import random
from functools import lru_cache
from pathlib import Path

import art
from art import CLOTH, HAIR, SK, clip, ell, grad, mix, path, rect
from logo import logo_svg

RAC = Path(__file__).resolve().parent.parent
SORTIE = RAC / "art" / "scenes"
W, H = 1520, 620
PX = 1.3                       # pixels par unité (330 dpi)
FILE = {}
TEINTS = {"clair": dict(base="#dcaa86", dark="#8a5338", mid="#bd8262", light="#f5d5b9", red="#bd5f49"),
          "mat": dict(base="#c98f68", dark="#7a452a", mid="#a66d4b", light="#eabf9b", red="#a94f38"),
          "brun": dict(base="#a9714b", dark="#5a2f1b", mid="#875436", light="#d19f78", red="#8e402c")}


@lru_cache(None)
def b64(f):
    return base64.b64encode((RAC / f).read_bytes()).decode()


def image(n, x, y, h, w=None):
    """Logo officiel centré en (x, y)."""
    w = w or h
    return f'<image href="data:image/png;base64,{b64(f"logos/{n}.png")}" x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}"/>'


def ecrit(x, y, t, s=30, col="#22303c", w=700):
    return f'<text x="{x}" y="{y}" font-family="Plex" font-size="{s}" font-weight="{w}" fill="{col}" text-anchor="middle" direction="rtl">{t}</text>'


def g(body, x=0, y=0, k=1, r=0, kx=None):
    return f'<g transform="translate({x},{y}) rotate({r}) scale({kx or k},{k})">{body}</g>'


# ------------------------------------------------------------------ membres
def trait(P, w, col):
    return path(P, stroke=col, w=w)


def bras(ep, co, po, col, lum=-1):
    """Bras en deux segments (épaule, coude, poignet), manche avec plis et lumière d'un côté."""
    (ax, ay), (bx, by), (cx, cy) = ep, co, po
    u = lambda p, q, t: (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
    m, n = u(ep, co, .6), u(co, po, .4)
    d = f"M{ax},{ay} L{m[0]:.1f},{m[1]:.1f} Q{bx},{by} {n[0]:.1f},{n[1]:.1f} L{cx},{cy}"
    dk, lt = mix(col, "#000000", .55), mix(col, "#ffffff", .3)
    # contour effilé : cercles rapprochés du plus large (épaule) au plus fin (poignet)
    pts = [u(ep, m, i / 14) for i in range(15)] + [((1 - t) ** 2 * m[0] + 2 * t * (1 - t) * bx + t * t * n[0], (1 - t) ** 2 * m[1] + 2 * t * (1 - t) * by + t * t * n[1])
                                                 for t in (i / 12 for i in range(1, 13))] + [u(n, po, i / 14) for i in range(1, 15)]
    L, R, N = [], [], len(pts) - 1
    for i, (x, y) in enumerate(pts):
        a, b = pts[max(0, i - 1)], pts[min(N, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        q = math.hypot(dx, dy) or 1
        t = i / N
        e = (27 - 8 * t - 4 * t * t + 2.2 * math.exp(-((t - .5) / .12) ** 2))
        L.append((x - dy / q * e, y + dx / q * e))
        R.append((x + dy / q * e, y - dx / q * e))
    j = lambda l: " L".join(f"{x:.1f},{y:.1f}" for x, y in l)
    a0 = math.atan2(R[0][1] - ay, R[0][0] - ax)            # épaule arrondie, du côté opposé au coude
    sg = 1 if math.cos(a0 + math.pi / 2) * (pts[1][0] - ax) + math.sin(a0 + math.pi / 2) * (pts[1][1] - ay) < 0 else -1
    r0 = math.hypot(R[0][0] - ax, R[0][1] - ay)
    cap = [(ax + r0 * math.cos(a0 + sg * math.pi * i / 16), ay + r0 * .9 * math.sin(a0 + sg * math.pi * i / 16)) for i in range(1, 16)]
    T = L + R[::-1] + cap
    aire = sum(T[i - 1][0] * T[i][1] - T[i][0] * T[i - 1][1] for i in range(len(T)))
    c = "M" + j(T) + "Z"                                   # + ronds au coude : pas de pointe quand le bras est très plié
    for i in range(10, 32):
        x, y = pts[i]
        e = math.hypot(L[i][0] - x, L[i][1] - y)
        c += f" M{x - e:.1f},{y:.1f} a{e:.1f},{e:.1f} 0 1 {1 if aire > 0 else 0} {2 * e:.1f},0 a{e:.1f},{e:.1f} 0 1 {1 if aire > 0 else 0} {-2 * e:.1f},0Z"
    if math.hypot(cx - ax, cy - ay) < 60:                  # avant-bras replié : contour externe adouci
        k = 27 - 8 * .5 + 2
        c = "".join(f"M{x - w:.1f},{y:.1f} a{w:.1f},{w:.1f} 0 1 1 {2 * w:.1f},0 a{w:.1f},{w:.1f} 0 1 1 {-2 * w:.1f},0Z " for (x, y), w in ((p, 27 - 8 * i / N - 4 * (i / N) ** 2) for i, p in enumerate(
            [(pts[i][0] + (pts[i + 1][0] - pts[i][0]) * q, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * q) for i in range(N) for q in (0, .33, .66)][::1]) for i in [i / 3]))
    gl, dr = ("M" + j(L), "M" + j(R)) if sum(x for x, _ in L) * lum > sum(x for x, _ in R) * lum else ("M" + j(R), "M" + j(L))
    bas = "M" + j(L[9:] + R[9:][::-1]) + "Z"               # pas d'ombre portée à l'épaule : elle se fond dans le torse
    o = path(bas, "#000", o=.35, f=5, extra='transform="translate(2,5)"') + path(c, col)
    k7 = lambda q: "M" + " L".join(q[1:].split(" L")[7:])
    i = path(k7(gl), stroke=lt, w=13, o=.6, f=5) + path(k7(dr), stroke=dk, w=20, o=.8, f=5)
    rnd = random.Random(int(ax * 3 + bx + cy))
    for k in range(9):
        t = .3 + .5 * k / 8
        x, y = pts[int(t * N)]
        a, l = rnd.uniform(-.5, .5), rnd.uniform(12, 22)
        i += path(f"M{x - l:.1f},{y - 6 * a:.1f} Q{x:.1f},{y + 9:.1f} {x + l:.1f},{y + 7 * a:.1f}", stroke=dk, w=2.6, o=.5, f=2)
        i += path(f"M{x - l:.1f},{y - 4 - 6 * a:.1f} Q{x:.1f},{y + 5:.1f} {x + l:.1f},{y - 4 + 7 * a:.1f}", stroke=lt, w=1.6, o=.35, f=2)
    i += '<rect x="-260" y="-60" width="520" height="460" filter="url(#tissu)" opacity=".2"/>'
    return o + clip(c, i) + path(f"M{L[-1][0]:.1f},{L[-1][1]:.1f} L{R[-1][0]:.1f},{R[-1][1]:.1f}", stroke=dk, w=3, o=.8)


def doigt(a, b, w, c=(0, 0), ongle=True):
    m = ((a[0] + b[0]) / 2 + c[0], (a[1] + b[1]) / 2 + c[1])
    d = f"M{a[0]},{a[1]} Q{m[0]},{m[1]} {b[0]},{b[1]}"
    r = path(d, stroke=SK["dark"], w=w + 1.1, o=.6) + path(d, stroke=SK["base"], w=w)
    r += path(d, stroke=SK["dark"], w=w * .4, o=.35, f=1, extra=f'transform="translate(0,{w * .28})"') + path(d, stroke=SK["light"], w=w * .32, o=.6, f=1, extra=f'transform="translate(0,{-w * .22})"')
    if ongle:
        t = math.degrees(math.atan2(b[1] - m[1], b[0] - m[0]))
        r += ell(b[0], b[1], w * .34, w * .26, "#f0cdbb", .8, None, t)
    return r


def poignet(p, m):
    return path(f"M{p[0]},{p[1]} L{m[0]},{m[1]}", stroke=SK["dark"], w=21, o=.7) + path(f"M{p[0]},{p[1]} L{m[0]},{m[1]}", stroke=SK["mid"], w=19.5) \
        + path(f"M{p[0] - 3},{p[1]} L{m[0] - 3},{m[1]}", stroke=SK["light"], w=6, o=.5, f=2)


def petit_tel(x, y, r, dos=True):
    """Téléphone à l'échelle de la main (33 x 66)."""
    b = rect(-16, -33, 34, 67, "#000", 6, .4, 3) + rect(-17, -34, 34, 67, "#20232a", 6) + rect(-15.5, -32.5, 31, 64, "#343943", 5)
    b += (rect(-13, -30, 13, 16, "#171a20", 4) + ell(-8.5, -26, 2.8, 2.8, "#5a6472") + ell(-8.5, -19, 2.8, 2.8, "#5a6472") + path("M-14,28 L14,-30", stroke="#fff", w=5, o=.12, f=2)) if dos else \
        (rect(-14.5, -31, 29, 61.5, "#dbe9f5", 4) + ell(0, 0, 9, 9, "#5fa7d8", .8))
    return g(b, x, y, 1, r)


# ------------------------------------------------------------------ personnages
# Chaque personnage garde toujours la même apparence (voir ../personas/<nom>/persona.md) :
# tete = largeur, hauteur du visage ; corps = carrure, taille
GENS = {  # vêtement, teint, cheveux, options
    "karim": dict(col="soleil", teint="clair", hc="noir", tete=(1, 1), corps=(1, 1)),
    "samir": dict(col="menthe", teint="mat", hc="brun", col2="chemise", tete=(1.07, .98), corps=(1.08, 1.02)),
    "amine": dict(col="rose", teint="clair", hc="brun", tete=(.93, 1), corps=(.9, .97)),
    "bilal": dict(col="prune", teint="brun", hc="noir", col2="chemise", tete=(1.09, .95), corps=(1.04, .98)),
    "salah": dict(col="gris", teint="mat", hc="gris", calotte=True, lunettes=True, vieux=True, tete=(.94, 1.03), corps=(.93, .96)),
    "agent": dict(col="blanc", teint="clair", hc="noir", col2="chemise", badge="poste", tete=(.98, .98), corps=(.98, 1)),
    "police": dict(col="police", teint="mat", hc="noir", col2="chemise", casquette=True, tete=(1.05, 1.02), corps=(1.1, 1.05)),
    "voleur": dict(col="noir", teint="mat", hc="noir", capuche=True, tete=(.95, 1.02), corps=(.97, 1.02))}
CLOTH["police"] = "#24364f"
POSES = {"bas": ((78, 206), (72, 300)), "oreille": ((112, 196), (66, 74)), "tient": ((94, 206), (120, 128)),
         "stop": ((112, 196), (128, 96)), "donne": ((94, 196), (158, 168)), "tete": ((116, 150), (62, 10)), "ventre": ((98, 206), (40, 214))}


def tete(q, face, rnd):
    h = HAIR[q["hc"]]
    f = art.face_svg(face, h, rnd)
    o = art.ears() + f
    v = ell(26, 2, 20, 50, SK["dark"], .38, 8) + ell(-20, -6, 14, 22, SK["light"], .35, 8)            # lumière de côté
    v += "".join(ell(s * 16, -9, 14, 6, SK["dark"], .3, 3) for s in (-1, 1))                           # arcades
    v += '<rect x="-45" y="-60" width="90" height="120" filter="url(#tissu)" opacity=".07"/>'
    if q.get("vieux"):
        v += "".join(path(f"M-20,{y} Q0,{y - 3} 20,{y}", stroke=SK["dark"], w=1, o=.4, f=1) for y in (-34, -29, -24))
        v += "".join(path(f"M{s * 27},-3 l{s * 6},{d}", stroke=SK["dark"], w=.8, o=.5) for s in (-1, 1) for d in (-3, 0, 3)) + "".join(path(f"M{s * 11},20 Q{s * 17},25 {s * 18},31", stroke=SK["dark"], w=1.2, o=.45, f=1) for s in (-1, 1))
    o += clip(art.HEAD, v)
    o += art.beard(h, rnd) + f'<g opacity=".78">{art.mouth(face)}</g>'
    # moustache : cache la lèvre du haut
    M = "M-19,26 C-12,20 -5,21.5 0,24.5 C5,21.5 12,20 19,26 C16,31 9,31.5 0,30 C-9,31.5 -16,31 -19,26Z"
    o += path(M, h, o=.75, f=1)
    for _ in range(150):
        x = rnd.uniform(-18, 18)
        o += path(f"M{x:.1f},{rnd.uniform(22, 27):.1f} q{x * .06:.1f},2 {x * .16:.1f},{rnd.uniform(3, 5.5):.1f}", stroke=mix(h, rnd.choice(("#000000", "#b99a80")), rnd.uniform(0, .35)), w=.8, o=.85)
    if not q.get("calotte") and not q.get("casquette"):
        o += art.hair_short(h, rnd)
        for _ in range(90):          # naissance des cheveux irrégulière
            a = rnd.uniform(-.95, .95)
            x, y = 31 * math.sin(a), -9 - 29 * math.cos(a)
            o += path(f"M{x:.1f},{y - 4:.1f} q{2 * a:.1f},2 {4 * a:.1f},{rnd.uniform(3, 7):.1f}", stroke=mix(h, "#000000", .1), w=.9, o=.6)
    else:
        for s in (-1, 1):            # tempes
            T = f"M{s * 38},4 L{s * 39},-34 L{s * 30},-34 L{s * 34},-14 L{s * 34.5},4Z"
            o += path(T, h, o=.9, f=1)
    if q.get("calotte"):
        d = "M-40,-28 C-42,-58 -26,-72 0,-72 C26,-72 42,-58 40,-28 C24,-37 -24,-37 -40,-28Z"
        o += ell(0, -27, 36, 6, SK["dark"], .5, 3) + path(d, "#f1efe9", "#b9b4a8", .8) + clip(d, ell(30, -46, 16, 34, "#8f8b82", .55, 8) + "".join(path(f"M{x},-32 Q{x * .8},-52 {x * .5},-70", stroke="#cfcabf", w=1.4, o=.8) for x in range(-36, 40, 8)) + path("M-40,-36 C-24,-45 24,-45 40,-36", stroke="#c9c3b6", w=2))
    if q.get("casquette"):
        d = "M-42,-34 C-52,-66 -30,-74 0,-76 C30,-74 52,-66 42,-34 C24,-42 -24,-42 -42,-34Z"
        o += ell(0, -24, 38, 7, SK["dark"], .6, 3) + path(d, "#1d2b41") + clip(d, ell(-14, -64, 22, 10, "#5a7196", .5, 5) + ell(36, -52, 14, 26, "#000", .5, 5)) + path("M-42,-35 C-24,-44 24,-44 42,-35 L44,-27 C22,-36 -22,-36 -44,-27Z", "#111a29") + path("M-36,-31 C-18,-40 18,-40 36,-31 C24,-20 -24,-20 -36,-31Z", "#0c1320") + path("M-26,-30 C-12,-35 6,-35 14,-34", stroke="#7f93b5", w=2, o=.6, f=1)
        o += path("M0,-62 l3,6 6.5,.8 -4.8,4.6 1.2,6.6 -5.9,-3.2 -5.9,3.2 1.2,-6.6 -4.8,-4.6 6.5,-.8Z", "#e3c25a")
    if q.get("lunettes"):
        o += art.glasses()
    return o


def perso(x, qui, g_="bas", d_="bas", face="neutre", k=1.62, y=None, incl=0, objet=None, lum=-1):
    """qui : clé de GENS ; g_, d_ : pose du bras à gauche / à droite de l'image ; objet : dessin dans la main (repère de la main)."""
    q = GENS[qui]
    SK.update(TEINTS[q["teint"]])
    rnd = random.Random(sum(map(ord, qui)))
    col = CLOTH[q["col"]]
    vol = q.get("capuche")
    lg = "" if vol or q["col"] == "police" else g(logo_svg("#1d4e79") if q["col"] == "blanc" else logo_svg(), 38, 134, .36)
    o = ell(8, 200, 120, 150, "#000", .35, 14)
    if vol:
        d = "M0,-82 C-44,-82 -60,-40 -56,8 C-55,38 -56,56 -52,78 L52,78 C56,56 55,38 56,8 C60,-40 44,-82 0,-82Z"
        o += path(d, col) + clip(d, ell(-42, -40, 14, 40, "#8b94a6", .55, 5) + ell(2, 4, 44, 68, "#0e1014", .95, 5) + path("M-50,60 C-40,-60 -10,-78 0,-78", stroke="#1d2129", w=3, o=.6, f=2))
    bras_ = []
    for s, p in ((-1, g_), (1, d_)):
        co, po = POSES[p]
        ep = (68, 106)
        m = lambda t: (t[0] * s, t[1])
        b = bras(m(ep), m(co), m(po), col, lum)
        bras_.append((s, p, b, m(po)))
    o += "".join(b for _, p, b, _ in bras_ if p == "bas")
    o += art.neck() + art.torso(col, q.get("col2", "pull"), lg)
    # ombre douce de la tête sur le torse, lumière d'épaule
    o += clip(art.TORSO, ell(10, 78, 46, 20, "#000", .4, 8) + ell(-62, 98, 26, 12, "#fff", .22, 8) + ell(74, 190, 34, 120, "#000", .32, 14))
    if vol:
        o += path("M-46,290 L-36,226 L36,226 L46,290", mix(col, "#000000", .18), mix(col, "#000000", .5), 1.6)
        o += path("M-17,82 C-20,104 -16,120 -19,138 M17,82 C20,104 16,118 19,134", stroke="#cfd3da", w=2.8)
    if q["col"] == "police":
        o += "".join(rect(s * 48 - 20, 128, 40, 34, mix(col, "#000000", .15), 3) + rect(s * 48 - 20, 128, 40, 10, mix(col, "#000000", .3), 2) for s in (-1, 1)) + rect(28, 116, 40, 9, "#d9d3bd", 1)
        o += "".join(rect(s * 62 - 14, 80, 28, 9, "#111a29", 2, extra=f'transform="rotate({s * 16} {s * 62} 84)"') for s in (-1, 1))
    if q.get("badge"):
        o += path("M-26,70 L-34,150 M26,70 L-26,150", stroke="#1d4e79", w=3) + rect(-54, 148, 46, 56, "#fff", 4, extra='stroke="#b8c2cc"') + image(q["badge"], -31, 176, 40, 34)
    o += g(tete(q, face, rnd), 0, 0, q["tete"][1], incl, q["tete"][0] / q["corps"][0])
    if vol:          # bord de la capuche devant les cheveux
        o += path("M-40,58 C-52,20 -50,-62 0,-68 C50,-62 52,20 40,58", stroke=mix(col, "#ffffff", .08), w=9) + path("M-37,56 C-48,20 -46,-58 0,-63 C46,-58 48,20 37,56", stroke="#0b0d11", w=5, o=.75, f=2)
    for s, p, b, po in bras_:
        if p == "bas":
            continue
        t = ""
        if p == "oreille":
            hx, hy = 50, 34
            m = poignet((66, 72), (56, 50))
            m += ell(53, 38, 12, 17, SK["base"], 1, None, 15) + petit_tel(45, 14, 12)
            m += "".join(doigt((58, 34 - 11 * i), (37 - 1.2 * i, 27 - 11 * i), 8.6, (2, -3)) for i in range(4)) + ell(57, 40, 6, 11, SK["dark"], .3, 3)
        elif p == "tient":
            m = poignet((120, 124), (124, 106)) + ell(126, 94, 14, 17, SK["base"], 1, None, 10)
            m += g(objet, 128, 76, 1, 0, s) if objet else petit_tel(128, 72, 8)
            m += "".join(doigt((140, 100 - 9 * i), (118, 97 - 9.5 * i), 8, (-1, -3)) for i in range(3)) + doigt((112, 100), (113, 76), 8.4, (-5, 0))
        elif p == "stop":
            m = poignet((128, 92), (131, 70)) + rect(116, 36, 32, 36, SK["base"], 11) + ell(138, 58, 8, 13, SK["dark"], .3, 3) + ell(126, 50, 9, 11, SK["light"], .5, 3)
            m += "".join(doigt((120.5 + 8 * i, 40), (117 + 10 * i, 10 - (0, 6, 5, -3)[i]), 8, ongle=False) for i in range(4)) + doigt((118, 60), (100, 42), 8.6, (-3, 3), False)
            m += path("M120,50 C128,56 138,54 145,48 M119,44 C126,48 136,46 145,41", stroke=SK["dark"], w=1, o=.5)
        elif p == "donne":
            m = poignet((158, 166), (174, 156)) + (g(objet, 206, 128, 1, 0, s) if objet else "") + ell(182, 153, 17, 11, SK["base"], 1, None, -20)
            m += "".join(doigt((186, 158 - 3.5 * i), (212 - 2 * i, 150 - 7 * i), 7.6, (2, 2)) for i in range(4)) + doigt((176, 146), (198, 136), 8.6, (-1, -5))
        elif p == "tete":
            m = poignet((62, 12), (54, -8)) + ell(49, -18, 13, 12, SK["base"]) + "".join(doigt((50, -24 + 7 * i), (24, -38 + 7.5 * i), 8, (0, -4)) for i in range(4))
        else:
            m = poignet((42, 214), (24, 214)) + ell(12, 212, 16, 12, SK["base"]) + "".join(doigt((8, 204 + 6 * i), (-14, 206 + 6 * i), 7.6, (0, -2)) for i in range(4))
        t = m if s == 1 else g(m, 0, 0, 1, 0, -1)
        o += b + t
    kx, k = k * q["corps"][0], k * q["corps"][1]
    return g(o, x, H - 285 * k + (y or 0), k, 0, kx)


# ------------------------------------------------------------------ objets
def gros_tel(x, contenu, y=314, k=1.0, r=0, qui=None):
    """Gros plan : le téléphone seul, sans main (écran 250 x 520, centre 0,0)."""
    g1, f1 = grad(((0, "#6b7079"), (.5, "#15161a"), (1, "#42464f")), 0, 0, 1, 1)
    o = g1 + rect(-126, -262, 268, 548, "#000", 40, .45, 8) + rect(-136, -274, 272, 548, f1, 40) + rect(-129, -267, 258, 534, "#050608", 34)
    _i = "M-95,-260 L95,-260 A28,28 0 0 1 124,-232 L124,232 A28,28 0 0 1 95,260 L-95,260 A28,28 0 0 1 -124,232 L-124,-232 A28,28 0 0 1 -95,-260Z"
    o += clip(_i, rect(-126, -262, 252, 524, "#f5f8fb") + contenu + path("M20,-262 L126,-262 L126,40Z", "#fff", o=.12)) + rect(-34, -250, 68, 17, "#050608", 9)
    return g(o, x, y, k, r)


def gros_objet(x, y, objet, k=1.0, qui=None):
    """Gros plan : l'objet seul, sans main, un peu penché."""
    return g(objet, x, y, k, -5)


def carte_bleue(w=330):
    h = w * 520 / 832
    return rect(-w / 2 + 5, -h / 2 + 8, w, h, "#000", 14, .45, 8) + image("dahabia", 0, 0, h, w)


def papier(t, w=250, h=170, s=54):
    b = rect(-w / 2 + 5, -h / 2 + 8, w, h, "#000", 3, .4, 8) + rect(-w / 2, -h / 2, w, h, "#fdfcf8", 3, extra='stroke="#cfc9bb"')
    y = -h / 2 + 18 + s * .8
    return b + ecrit(0, y, t, s, "#1d4e79") + "".join(rect(-w * .38, y + 24 + 20 * i, w * (.76 if i < 2 else .5), 6, "#9aa3ad", 3, .8) for i in range(3))


def cle_or(k=1):
    g1, f1 = grad(((0, "#fff0b8"), (.45, "#dba834"), (1, "#8a5f0e")))
    b = f'<path fill-rule="evenodd" d="M-150,0 A62,62 0 1 1 -28,16 L110,16 L110,50 L88,50 L88,32 L74,32 L74,58 L50,58 L50,16 L150,16 L150,-12 L-28,-12 A62,62 0 0 1 -150,0Z M-116,0 A28,28 0 1 0 -60,0 A28,28 0 1 0 -116,0Z" fill="{f1}" stroke="#6d4a08" stroke-width="3"/>'
    return g(g1 + g(b, 5, 9) .replace(f1, "#000").replace("#6d4a08", "none").replace("<path", '<path opacity=".35" filter="url(#b8)"') + b + path("M-20,-7 L146,-7", stroke="#fff", w=3, o=.7, f=1), 0, 0, k)


def colis(k=1):
    g1, f1 = grad(((0, "#cfa06a"), (1, "#9c6f3f")), 0, 0, 1, 0)
    b = ell(0, 112, 170, 14, "#000", .5, 8) + rect(-140, -90, 280, 200, f1, 4) + rect(-140, -90, 280, 200, "#fff", 4, .18, extra='filter="url(#tissu)"') + rect(-26, -90, 52, 200, "#e4c79a", 0, .75) + path("M-140,-90 L-110,-122 L110,-122 L140,-90Z", "#dcb27c") + path("M-26,-90 L-20,-122 L20,-122 L26,-90Z", "#efd7b0")
    return g(g1 + b, 0, 0, k)


def billets(k=1, n=3):
    o = ""
    for i in range(n):
        b = rect(-74, -36, 150, 74, "#000", 4, .3, 3) + rect(-76, -38, 150, 74, "#b9c98f" if i % 2 else "#a8c4b0", 4, extra='stroke="#5f7a55" stroke-width="2"') + ell(-1, -1, 24, 26, "#7d9a74", .6) + ecrit(-50, -12, "2000", 20, "#3c5637") + ecrit(46, 28, "2000", 20, "#3c5637")
        o += g(b, 10 * i, -14 * i, 1, -14 + 12 * i)
    return g(o, 0, 0, k)


def portefeuille(k=1):
    g1, f1 = grad(((0, "#8a5a3a"), (1, "#4e2f1b")))
    c = clip("M-170,-150 L170,-150 L170,-6 L-170,-6Z", g(image("dahabia", 0, -14, 175, 280)))
    return g(g1 + ell(0, 112, 190, 14, "#000", .5, 8) + rect(-172, -44, 344, 152, "#3b2314", 16) + c + rect(-176, -16, 352, 126, f1, 16) + rect(-166, -6, 332, 106, "none", 12, extra='stroke="#d9b48c" stroke-width="2.4" stroke-dasharray="9 7" opacity=".7"') + rect(108, 24, 68, 42, "#6b4127", 10) + ell(132, 45, 8, 8, "#e1bd62"), 0, 0, k)


def table(y=500, c="#8a5c36"):
    g1, f1 = grad(((0, mix(c, "#ffffff", .25)), (.2, c), (1, mix(c, "#000000", .35))))
    return g1 + rect(-20, y - 8, W + 40, 20, "#000", 0, .4, 8) + rect(-20, y, W + 40, 200, f1) + f'<rect x="-20" y="{y}" width="{W + 40}" height="200" fill="#fff" filter="url(#bois)" opacity=".8"/>' + rect(-20, y, W + 40, 4, "#fff", 0, .35)


def moniteur(x, y, contenu, k=1.0):
    """Écran d'ordinateur allumé (440 x 260)."""
    o = ell(0, 0, 360, 260, "#7fb6ff", .22, 14) + rect(-26, 140, 52, 60, "#2a2d34") + rect(-90, 192, 180, 14, "#363a43", 6) + rect(-228, -142, 456, 288, "#15171c", 12) + rect(-228, -142, 456, 3, "#6b7280", 2)
    return g(o + clip("M-218,-132 L218,-132 L218,132 L-218,132Z", rect(-220, -134, 440, 268, "#f3f7fb") + contenu), x, y, k)


# ------------------------------------------------------------------ écrans du téléphone (centre 0,0 ; 250 x 520)
def bouton(y, t, c, w=190):
    return rect(-w / 2, y - 27, w, 54, c, 27) + ecrit(0, y + 11, t, 31, "#fff")


def e_sms(lignes, lien=None, app=None):
    h = 46 * len(lignes) + (52 if lien else 0) + 34
    o = rect(-126, -262, 252, 92, "#2f7fc0") + (image(app, 0, -200, 44) if app else ecrit(0, -190, "رسالة", 32, "#fff"))
    o += rect(-108, -140, 216, h, "#dfe9f2", 22) + "".join(ecrit(0, -92 + 46 * i, l, 32) for i, l in enumerate(lignes))
    return o + (ecrit(0, -92 + 46 * len(lignes) + 4, lien, 32, "#1a6fd0") + rect(-70, -78 + 46 * len(lignes), 140, 3, "#1a6fd0") if lien else "")


def e_code(code="4829"):
    return e_sms(["الكود:"]) .replace("height=\"80\"", "height=\"150\"") + ecrit(0, -30, code, 66, "#d9363e") + rect(-86, 60, 172, 120, "#fff", 18, 0)


def e_app(lignes=(), col="#22303c", bas=""):
    return rect(-126, -262, 252, 524, "#eef3f8") + image("baridimob", 0, -140, 140) + "".join(ecrit(0, -16 + 46 * i, l, 38, col) for i, l in enumerate(lignes)) + bas


def e_appel(nom, coupe=True):
    o = rect(-126, -262, 252, 524, "#22303c") + ell(0, -110, 58, 58, "#5b6b7a") + ell(0, -126, 21, 23, "#c9d3dc") + path("M-38,-74 C-30,-104 30,-104 38,-74Z", "#c9d3dc") + ecrit(0, 5, nom, 36, "#fff")
    c = lambda x, col, r: ell(x, 150, 42, 42, col) + g(path("M-20,8 C-20,-12 20,-12 20,8 L9,10 L7,0 C2,-2 -2,-2 -7,0 L-9,10Z", "#fff"), x, 150, 1.15, r)
    return o + (c(0, "#d9363e", 0) if coupe else c(-55, "#d9363e", 0) + c(55, "#35a853", -135))


def e_magasin(etape):
    if etape == 1:
        return rect(-126, -262, 252, 524, "#e9f1f8") + image("googleplay", 0, -110, 140) + ecrit(0, 10, "Google Play", 32)
    o = rect(-126, -262, 252, 524, "#fff") + rect(-108, -218, 216, 50, "#eef1f5", 25) + ecrit(0, -183, "BaridiMob", 28)
    o += image("baridimob", 0, -95, 124) + ecrit(0, -6, "BaridiMob", 30) + ecrit(0, 27, "ALGERIE POSTE", 23, "#1f7a4a")
    return o + (rect(-104, 2, 208, 36, "none", 8, extra='stroke="#d9363e" stroke-width="5"') if etape == 2 else "") + bouton(110, "تثبيت", "#1f8a50", 150)


def icone(t, c, y=0, s=130):
    """Grands pictogrammes simples dessinés à la main."""
    d = {"croix": f'<path d="M-40,-40 L40,40 M40,-40 L-40,40" stroke="{c}" stroke-width="22" stroke-linecap="round"/>',
         "ok": f'<path d="M-46,4 L-14,38 L48,-36" stroke="{c}" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
         "avion": f'<path d="M0,-60 C10,-60 11,-40 11,-18 L60,16 L60,30 L11,14 L8,44 L24,56 L24,64 L0,58 L-24,64 L-24,56 L-8,44 L-11,14 L-60,30 L-60,16 L-11,-18 C-11,-40 -10,-60 0,-60Z" fill="{c}"/>',
         "poubelle": f'<path d="M-40,-34 L40,-34 L33,58 L-33,58Z M-50,-50 L50,-50 L50,-38 L-50,-38Z M-16,-62 L16,-62 L16,-50 L-16,-50Z" fill="{c}"/><path d="M-14,-16 L-12,42 M0,-16 L0,42 M14,-16 L12,42" stroke="#fff" stroke-width="6"/>',
         "cadeau": f'<path d="M-52,-16 L52,-16 L52,58 L-52,58Z M-60,-42 L60,-42 L60,-16 L-60,-16Z" fill="{c}"/><path d="M0,-42 L0,58" stroke="#ffd76a" stroke-width="18"/><path d="M0,-44 C-50,-90 -60,-40 0,-44 C50,-90 60,-40 0,-44" stroke="#ffd76a" stroke-width="10" fill="none"/>',
         "micro": f'<rect x="-20" y="-60" width="40" height="76" rx="20" fill="{c}"/><path d="M-36,-10 C-36,46 36,46 36,-10 M0,34 L0,58 M-22,58 L22,58" stroke="{c}" stroke-width="9" fill="none"/>',
         "bug": f'<ellipse cx="0" cy="12" rx="32" ry="44" fill="{c}"/><circle cx="0" cy="-42" r="21" fill="{c}"/><path d="M-30,-6 L-60,-24 M30,-6 L60,-24 M-32,16 L-66,16 M32,16 L66,16 M-28,38 L-56,60 M28,38 L56,60" stroke="{c}" stroke-width="9" stroke-linecap="round"/><path d="M0,-20 L0,54" stroke="#fff" stroke-width="5" opacity=".7"/>',
         "ondes": "".join(f'<path d="M{16 + 20 * i},{-20 - 16 * i} Q{34 + 26 * i},0 {16 + 20 * i},{20 + 16 * i}" stroke="{c}" stroke-width="10" fill="none" stroke-linecap="round"/>' for i in range(3))}[t]
    return g(d, 0, y, s / 130)


# ------------------------------------------------------------------ décors
def flou(b, n=5):
    return f'<g filter="url(#b{n})">{b}</g>'


def plante(x, y, k=1):
    rnd = random.Random(int(x))
    o = path("M-34,0 L34,0 L26,70 L-26,70Z", "#b7683f") + rect(-38, -8, 76, 14, "#c97a4e", 3)
    for _ in range(26):
        a = rnd.uniform(-1.25, 1.25)
        l = rnd.uniform(80, 170)
        o += path(f"M0,-4 Q{l * .5 * math.sin(a):.0f},{-l * .8:.0f} {l * math.sin(a):.0f},{-l * math.cos(a):.0f}", stroke=rnd.choice(("#3f6f3a", "#5b8d4b", "#2f5a33", "#77a860")), w=rnd.uniform(7, 13))
    return g(o, x, y, k)


def decor(n):
    rnd = random.Random(n)
    if n == "salon":
        a, f = grad(((0, "#efe5d6"), (1, "#d8c6ae")))
        c, v = grad(((0, "#fdfefe"), (1, "#cfe6f5")))
        s, so = grad(((0, "#7f98a8"), (1, "#54707f")))
        b = a + c + s + rect(0, 0, W, H, f) + rect(90, 40, 330, 360, "#fbf8f2") + rect(106, 56, 142, 328, v) + rect(262, 56, 142, 328, v) + ell(180, 340, 90, 60, "#9fc58d", .8, 8) + ell(340, 350, 80, 50, "#86b277", .8, 8)
        b += "".join(path(f"M{x},16 C{x + 14},180 {x + 8},330 {x - 10},470 L{x + 90},470 C{x + 84},330 {x + 70},170 {x + 96},16Z", "#c98f62", o=.95) + path(f"M{x + 34},20 C{x + 44},190 {x + 36},330 {x + 26},466 M{x + 66},20 C{x + 62},190 {x + 64},330 {x + 58},466", stroke="#9c6640", w=8, o=.6, f=3) for x in (30, 392))
        b += rect(620, 70, 210, 150, "#6b4a30", 4) + rect(634, 84, 182, 122, "#e8dcc0") + path("M634,206 L690,130 L730,170 L770,118 L816,206Z", "#8fa68a") + ell(770, 112, 16, 16, "#e6b24c")
        b += rect(520, 360, 1100, 300, so, 40) + "".join(rect(x, 330, 260, 190, "#6d8898", 34) for x in (560, 830, 1100, 1370)) + rect(900, 390, 150, 130, "#c9773f", 22, .95) + rect(1190, 400, 140, 120, "#e3c48a", 22, .95)
        b += rect(1296, 60, 8, 300, "#5a4a3a") + path("M1240,140 L1360,140 L1330,50 L1270,50Z", "#f7e2b0") + ell(1300, 130, 190, 150, "#ffe7a8", .45, 14) + plante(480, 400, 1.1)
        return flou(b) + path("M100,60 L420,60 L980,620 L420,620Z", "#fff3d0", o=.22, f=14)
    if n == "rue":
        a, f = grad(((0, "#86bbe3"), (.7, "#e4eef2"), (1, "#f6ecd9")))
        b = a + rect(0, 0, W, H, f) + "".join(ell(rnd.randint(0, W), rnd.randint(20, 120), rnd.randint(70, 150), 22, "#fff", .8, 14) for _ in range(6))
        x = -30
        while x < W:
            w, h = rnd.randint(170, 250), rnd.randint(250, 430)
            c = rnd.choice(("#efe6d6", "#e2d2b8", "#f4efe6", "#d9c7aa"))
            b += rect(x, 470 - h, w, h, c) + rect(x + w - 24, 470 - h, 24, h, "#000", 0, .12)
            for i in range(int(w / 58)):
                for j in range(int(h / 84)):
                    X, Y = x + 18 + i * 58, 490 - h + j * 84
                    b += rect(X, Y, 28, 46, "#5b7a91") + rect(X - 5, Y, 6, 46, "#3f7f9a") + rect(X + 27, Y, 6, 46, "#3f7f9a") + rect(X - 6, Y + 44, 42, 6, "#8d8a84")
            x += w + 6
        for x in (150, 760, 1380):
            b += rect(x - 8, 330, 16, 170, "#6b4a30") + "".join(ell(x + rnd.randint(-70, 70), 300 + rnd.randint(-70, 60), rnd.randint(40, 64), rnd.randint(34, 52), rnd.choice(("#557f3c", "#6d9a4e", "#87b264", "#436c33"))) for _ in range(16))
        b += rect(0, 466, W, 50, "#cfc8ba") + rect(0, 512, W, 120, "#777a80") + "".join(rect(x, 570, 140, 10, "#f3f1ea") for x in range(-40, W, 260))
        return flou(b) + ell(300, 40, 420, 200, "#fff4cf", .4, 14)
    if n == "poste":
        a, f = grad(((0, "#f7f8fa"), (1, "#dfe4ea")))
        b = a + rect(0, 0, W, H, f) + rect(0, 0, W, 92, "#232b7c") + rect(0, 92, W, 10, "#ffcb0f") + "".join(rect(x, 14, 150, 16, "#fff", 6, .95) for x in range(60, W, 300))
        b += rect(980, 130, 460, 250, "#fff", 8) + rect(980, 130, 460, 250, "none", 8, extra='stroke="#cfd6de" stroke-width="4"')
        b += "".join(rect(x, 150, 90, 130, c, 4) for x, c in ((60, "#ffcb0f"), (170, "#2f7fc0"), (280, "#e9eef3")))
        return flou(b, 3) + image("poste", 1210, 252, 210, 176) + rect(0, 300, W, 330, "#fff", 0, .06)
    if n == "guichet":          # premier plan : comptoir de la poste
        a, f = grad(((0, "#2f3a97"), (1, "#1a2163")))
        return a + rect(-10, 470, W + 20, 170, f) + rect(-10, 452, W + 20, 26, "#e9edf2") + rect(-10, 474, W + 20, 6, "#000", 0, .35, 3) + rect(-10, 500, W + 20, 9, "#ffcb0f") + rect(-10, 90, W + 20, 364, "#cfe6f5", 0, .1)
    if n == "repaire":
        a, f = grad(((0, "#1b2230"), (1, "#0c1018")))
        b = a + rect(0, 0, W, H, f) + "".join(rect(x, 0, 6, H, "#232c3d") for x in range(40, W, 120))
        b += "".join(rect(x, y, 200, 12, "#2c3547") + "".join(rect(x + 14 + 34 * i, y - 46, 24, 46, rnd.choice(("#38445c", "#4b3a4d", "#2f4a52")), 2) for i in range(5)) for x, y in ((80, 180), (560, 140), (1180, 190)))
        b += "".join(ell(rnd.randint(0, W), rnd.randint(200, 480), 7, 7, c, .9) for c in ("#46d17a", "#e85b5b", "#46a7e8", "#46d17a", "#e8b84a", "#46a7e8")) + rect(860, 30, 170, 110, "#0b1524") + rect(870, 40, 150, 90, "#22406b") + ell(985, 62, 13, 13, "#e8edf5")
        return flou(b) + ell(760, 560, 700, 220, "#2f6fb8", .35, 14)
    if n == "porte":
        a, f = grad(((0, "#ead9bd"), (1, "#d3bc98")))
        c, d = grad(((0, "#8d5a34"), (.5, "#6f4426"), (1, "#57341c")), 0, 0, 1, 0)
        b = a + c + rect(0, 0, W, H, f) + '<rect width="1520" height="620" filter="url(#tissu)" opacity=".25"/>' + rect(0, 560, W, 80, "#b9ab96") + rect(70, 110, 240, 260, "#f3efe6", 4) + rect(86, 126, 100, 228, "#7fa3bd") + rect(194, 126, 100, 228, "#7fa3bd") + "".join(rect(86 + 26 * i, 122, 6, 236, "#2f3a42") for i in range(9))
        b += rect(580, 60, 360, 520, "#f1e8d8", 4) + rect(604, 84, 312, 496, d) + "".join(rect(x, y, 112, 180, "#5c3820", 4) + rect(x + 7, y + 7, 98, 166, "#7d4e2c", 3) for x in (634, 774) for y in (120, 340)) + ell(882, 336, 13, 13, "#e3bd5a") + rect(870, 360, 24, 40, "#c9a040", 5) + rect(560, 572, 400, 24, "#8f8371") + plante(1010, 500, 1.1) + rect(980, 150, 70, 46, "#1d4e79", 5) + ecrit(1015, 185, "12", 32, "#fff")
        return flou(b, 2)
    if n == "commissariat":
        a, f = grad(((0, "#dfe5ea"), (1, "#b9c4ce")))
        b = a + rect(0, 0, W, H, f) + rect(0, 330, W, 12, "#8898a6") + rect(100, 60, 260, 190, "#fff", 4) + "".join(rect(124, 86 + 28 * i, 200 - 30 * (i % 3), 9, "#9fb0bf", 3) for i in range(5)) + rect(1120, 40, 270, 330, "#7a8b9a", 4) + "".join(rect(1136, 58 + 78 * i, 238, 66, "#8fa0af", 3) + rect(1230, 84 + 78 * i, 50, 10, "#4d5b68", 3) for i in range(4))
        b += rect(690, 40, 8, 330, "#8a6a3a") + path("M698,50 C760,40 800,70 860,52 L860,190 C800,206 760,176 698,190Z", "#fff") + path("M698,50 C726,46 750,52 779,58 L779,188 C750,180 726,184 698,190Z", "#0b6b3a") + path("M800,100 A24,24 0 1 0 800,142 A19,19 0 1 1 800,100Z", "#d21034") + path("M808,110 l4,9 9,1 -7,6 2,9 -8,-5 -8,5 2,-9 -7,-6 9,-1Z", "#d21034")
        return flou(b, 3)
    if n == "dab":
        a, f = grad(((0, "#e7ebef"), (1, "#bcc6cf")))
        c, d = grad(((0, "#2f3a97"), (1, "#171d5a")))
        b = a + rect(0, 0, W, H, f) + "".join(rect(x, 0, 4, H, "#aab5bf") for x in range(0, W, 190))
        o = c + rect(560, 30, 440, 600, "#000", 20, .4, 14) + rect(560, 24, 430, 610, d, 18) + rect(560, 118, 430, 8, "#ffcb0f") + rect(700, 34, 150, 76, "#fff", 8) + image("poste", 775, 72, 66, 56) + rect(600, 150, 240, 170, "#0d1220", 8) + rect(610, 160, 220, 150, "#cfe6f7", 4) + ecrit(720, 225, "أهلًا", 44, "#1d4e79") + ecrit(720, 280, "أدخل البطاقة", 28, "#1d4e79")
        o += rect(866, 170, 96, 20, "#0a0d18", 5) + rect(872, 176, 84, 7, "#46d17a", 3) + rect(610, 350, 220, 150, "#8f98a5", 8) + "".join(rect(624 + 50 * (i % 4), 362 + 34 * (i // 4), 40, 26, ("#d9363e", "#e3b23a", "#3f8f3a", "#c9d0d8")[i // 4] if i % 4 == 3 else "#e9edf1", 4) for i in range(16)) + rect(600, 530, 360, 26, "#0a0d18", 6)
        return flou(b, 3) + o
    raise KeyError(n)


# ------------------------------------------------------------------ composition
def pastille(x, y, ok):
    c = "#3f8f3a" if ok else "#d9363e"
    return ell(x + 3, y + 5, 58, 58, "#000", .35, 5) + ell(x, y, 58, 58, "#fff") + ell(x, y, 50, 50, c) + g(icone("ok" if ok else "croix", "#fff", 0, 92), x, y)


def duo(gauche, droite, ok=None):
    """Deux situations côte à côte ; ok=True : droite interdite (rouge), gauche permise (vert)."""
    o = clip(f"M0,0 L752,0 L752,{H} L0,{H}Z", gauche) + g(clip(f"M0,0 L752,0 L752,{H} L0,{H}Z", droite), 768, 0) + rect(752, 0, 16, H, "#fff")
    if ok:
        o += pastille(80, 80, True) + pastille(1440, 80, False) + rect(5, 5, 742, H - 10, "none", 26, extra='stroke="#3f8f3a" stroke-width="10"') + rect(773, 5, 742, H - 10, "none", 26, extra='stroke="#d9363e" stroke-width="10"')
    return o


def demi(n, dx=0):
    """Décor recadré pour une moitié d'image."""
    return g(decor(n), -dx, 0)


def scene(corps):
    """Enregistre la scène et renvoie son nom (image ../art/scenes/<nom>.jpg)."""
    import re
    ids = {}
    corps = re.sub(r'(?<=id=")[cg]\d+(?=")|(?<=url\(#)[cg]\d+(?=\))', lambda m: ids.setdefault(m[0], f"i{len(ids)}"), corps)
    n = "s-" + hashlib.md5((corps + str(PX) + "v1").encode()).hexdigest()[:10]
    if not (SORTIE / f"{n}.jpg").exists():
        FILE[n] = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W * PX}" height="{H * PX}" viewBox="0 0 {W} {H}"><defs>{art.FILT}</defs>{corps}</svg>'
    return n


def etalonne(im):
    """Lumière douce, contraste et grain, comme une photo."""
    import numpy as np
    from PIL import Image, ImageFilter
    a = np.asarray(im.convert("RGB"), float) / 255
    halo = np.asarray(im.convert("RGB").filter(ImageFilter.GaussianBlur(26)), float) / 255
    a = 1 - (1 - a) * (1 - .10 * np.clip(halo - .45, 0, 1))
    a = np.clip(a + .07 * (a - .5) * (1 - np.abs(2 * a - 1)) * 2, 0, 1)
    h, w = a.shape[:2]
    y, x = np.mgrid[0:h, 0:w]
    a *= (1 - .13 * np.clip(((x / w - .5) ** 2 * 2.2 + (y / h - .5) ** 2 * 1.6) * 1.6, 0, 1))[..., None]
    a += np.random.default_rng(1).normal(0, .009, (h, w, 1))
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype("uint8"))


def _rend(lot):
    import io
    from PIL import Image
    from playwright.sync_api import sync_playwright
    css = "".join(f"@font-face{{font-family:Plex;font-weight:{w};src:url(data:font/ttf;base64,{b64(f'fonts/IBMPlexSansArabic-{n}.ttf')})}}" for w, n in ((700, "Bold"), (400, "Regular")))
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport=dict(width=round(W * PX), height=round(H * PX)))
        for n, svg in lot:
            pg.set_content(f"<style>{css}</style><body style='margin:0'>{svg}")
            pg.evaluate("document.fonts.ready.then(() => 1)")
            etalonne(Image.open(io.BytesIO(pg.screenshot()))).save(SORTIE / f"{n}.jpg", quality=90)
        b.close()


def flush():
    """Dessine les scènes manquantes, en 3 lots à la fois."""
    if not FILE:
        return
    from concurrent.futures import ProcessPoolExecutor
    SORTIE.mkdir(parents=True, exist_ok=True)
    L = list(FILE.items())
    with ProcessPoolExecutor(3) as ex:
        list(ex.map(_rend, [L[i::3] for i in range(min(3, len(L)))]))
    FILE.clear()
