"""Petits graphiques en TikZ (mm) calculés par Python, et vérification des résultats."""
import math
import numpy as np
from scipy import stats as st

exp, log, sqrt, pi, cos, sin, C, Phi, quantile = math.exp, math.log, math.sqrt, math.pi, math.cos, math.sin, math.comb, st.norm.cdf, st.norm.ppf
nb = [0, 0]


def verifie(t):
    for x in t.split(" ; "):
        e, v = x.rsplit(" ~ ", 1)
        v = v.strip()
        r = float(eval(e, globals()))
        nb[0] += 1
        if abs(r - float(v)) > .5000001 * 10 ** -len(v.partition(".")[2]) + 1e-12:
            nb[1] += 1
            print(f"FAUX : {e} = {r:.6f}, écrit {v}")


def barres(p, labs=None, w=110, h=36, cols="prune", vals=None, maxi=None, large=.62):
    """Diagramme en barres centré en x = 0. cols : une couleur, ou une par barre ; vals : textes au-dessus."""
    n, m = len(p), maxi or max(p)
    d = w / n
    s = f"\\draw[gris, line width=.8pt] ({-w / 2 - 3},0) -- ({w / 2 + 3},0);"
    for i, q in enumerate(p):
        x, c = -w / 2 + d * (i + .5), cols if isinstance(cols, str) else cols[i]
        if q > 0:
            s += f"\\fill[{c}!75, rounded corners={min(1, q / m * h / 2):.2f}mm] ({x - d * large / 2:.2f},0) rectangle ({x + d * large / 2:.2f},{q / m * h:.2f});"
        if labs and labs[i] != "":
            s += f"\\node[font=\\small, anchor=north] at ({x:.2f},-1) {{{labs[i]}}};"
        if vals and vals[i] != "":
            s += f"\\node[font=\\small\\bfseries, text={c}, anchor=south] at ({x:.2f},{q / m * h + .3:.2f}) {{{vals[i]}}};"
    return s


def courbe(fs, a, b, w=120, h=36, zones=(), ticks=(), maxi=None, axe=True):
    """fs : [(f, couleur)] ou f ; zones : (c, d, couleur) sous la première courbe ; ticks : (x, texte)."""
    fs = fs if isinstance(fs, list) else [(fs, "prune")]
    g = np.linspace(a, b, 160)
    m = maxi or max(f(x) for f, _ in fs for x in g)
    X, Y = lambda x: (x - (a + b) / 2) * w / (b - a), lambda y: y / m * h
    s = ""
    for c, d, col in zones:
        s += f"\\fill[{col}!45] ({X(c):.2f},0) -- " + " -- ".join(f"({X(x):.2f},{Y(fs[0][0](x)):.2f})" for x in np.linspace(c, d, 60)) + f" -- ({X(d):.2f},0) -- cycle;"
    for f, col in fs:
        s += f"\\draw[{col}, line width=1.7pt, line join=round] " + " -- ".join(f"({X(x):.2f},{Y(f(x)):.2f})" for x in g) + ";"
    if axe:
        s += f"\\draw[gris, line width=.8pt, -{{Stealth}}] ({-w / 2 - 3},0) -- ({w / 2 + 5},0);"
    for x, t in ticks:
        s += f"\\draw[gris] ({X(x):.2f},.8) -- ({X(x):.2f},-.8);\\node[font=\\small, anchor=north] at ({X(x):.2f},-1.2) {{{t}}};"
    return s


def ligne(ys, y0, y1, w=125, h=36, cible=None, col="prune", noms=("", "")):
    """Une suite de valeurs reliées, avec une ligne cible en pointillés."""
    n = len(ys)
    Y = lambda y: (min(max(y, y0), y1) - y0) / (y1 - y0) * h
    s = f"\\draw[gris, line width=.8pt, -{{Stealth}}] ({-w / 2},0) -- ({w / 2 + 4},0);\\draw[gris, line width=.8pt, -{{Stealth}}] ({-w / 2},0) -- ({-w / 2},{h + 3});"
    if cible is not None:
        s += f"\\draw[menthe, dashed, line width=1.2pt] ({-w / 2},{Y(cible):.2f}) -- ({w / 2 + 2},{Y(cible):.2f});\\node[text=menthe, anchor=east, font=\\small\\bfseries] at ({-w / 2 - 1},{Y(cible):.2f}) {{\\nb{{{cible}}}}};"
    s += f"\\draw[{col}, line width=1.4pt, line join=round] " + " -- ".join(f"({-w / 2 + w * i / (n - 1):.2f},{Y(y):.2f})" for i, y in enumerate(ys)) + ";"
    return s + f"\\node[font=\\small, text=gris, anchor=north east] at ({w / 2 + 2},-1) {{{noms[0]}}};"


def nuage(xs, ys, x, y, w=60, h=40, col="prune", r=.75):
    """Nuage de points dans un cadre ; x, y : (min, max)."""
    return f"\\draw[gris!60, line width=.7pt, rounded corners=1mm] ({-w / 2},0) rectangle ({w / 2},{h});" + "".join(
        f"\\fill[{col}!75] ({-w / 2 + (a - x[0]) / (x[1] - x[0]) * w:.2f},{(b - y[0]) / (y[1] - y[0]) * h:.2f}) circle ({r});" for a, b in zip(xs, ys) if x[0] < a < x[1] and y[0] < b < y[1])


def case(x, y, t, c="prune", w=34, h=11, f="\\small\\bfseries", n=""):
    return f"\\node[draw={c}, fill={c}!12, line width=.9pt, rounded corners=2mm, minimum width={w}mm, minimum height={h}mm, inner sep=1mm, align=center, font={f}, text=encre] ({n}) at ({x},{y}) {{{t}}};"
