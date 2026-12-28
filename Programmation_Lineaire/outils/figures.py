"""Figures : régions réalisables (sommets calculés en fractions), droites de niveau, etc. -> ../figures/<langue>/*.tex"""
import sys
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

import langue
from langue import rl, tr

ICI = Path(__file__).resolve().parent.parent
PC = ["prune", "menthe", "corail", "rose", "soleil"]
f2 = lambda v: f"{float(v):.4f}"


def sommets(C):
    """C : (a, b, sens, c) pour a x + b y (<= ou >=) c ; x, y >= 0 ajoutés. Sommets dans l'ordre du tour."""
    T = [(F(a), F(b), s, F(c)) for a, b, s, c in C] + [(F(1), F(0), ">=", F(0)), (F(0), F(1), ">=", F(0))]
    ok = lambda x, y: all((a * x + b * y <= c) if s == "<=" else (a * x + b * y >= c) for a, b, s, c in T)
    S = set()
    for (a, b, _, c), (d, e, _, f) in combinations(T, 2):
        D = a * e - b * d
        if D:
            x, y = (c * e - b * f) / D, (a * f - c * d) / D
            if ok(x, y):
                S.add((x, y))
    if not S:
        return []
    import math
    gx, gy = sum(x for x, _ in S) / len(S), sum(y for _, y in S) / len(S)
    return sorted(S, key=lambda p: math.atan2(p[1] - gy, p[0] - gx))


def coupe(a, b, c, X, Y):
    """Les deux bouts de la droite a x + b y = c dans la fenêtre [0,X] x [0,Y]."""
    P = []
    a, b, c = F(a), F(b), F(c)
    if b:
        P += [(F(x), (c - a * x) / b) for x in (0, X)]
    if a:
        P += [((c - b * y) / a, F(y)) for y in (0, Y)]
    P = sorted({p for p in P if 0 <= p[0] <= X and 0 <= p[1] <= Y})
    return (P[0], P[-1]) if len(P) > 1 else None


def region(C, noms, X, Y, larg=95, haut=75, pas=(2, 2), niveaux=(), z=None, points=True, best=None, chemin=None, coins=None, remplir=True, extra="", axes=("x_1", "x_2"), obj="Z"):
    ux, uy = larg / X, haut / Y
    o = [rf"\begin{{tikzpicture}}[x={ux:.4f}mm, y={uy:.4f}mm, font=\footnotesize, inner sep=.33em]"]
    bornes = [(1, 0, "<=", X), (0, 1, "<=", Y)]
    S = sommets(list(C) + bornes)
    if remplir and S:
        o.append(r"\fill[menthe!18] " + " -- ".join(f"({f2(x)},{f2(y)})" for x, y in S) + " -- cycle;")
    o.append(rf"\draw[gris!25, very thin, xstep={pas[0]}, ystep={pas[1]}] (0,0) grid ({X},{Y});")
    o.append(rf"\draw[-{{Stealth}}, thick, gris] (0,0) -- ({f2(X*1.06)},0) node[right, text=encre] {{${axes[0]}$}};\draw[-{{Stealth}}, thick, gris] (0,0) -- (0,{f2(Y*1.07)}) node[above, text=encre] {{${axes[1]}$}};")
    o += [rf"\node[below, text=gris, font=\scriptsize] at ({i},0) {{{i}}};" for i in range(0, X + 1, pas[0])]
    o += [rf"\node[left, text=gris, font=\scriptsize] at (0,{i}) {{{i}}};" for i in range(pas[1], Y + 1, pas[1])]
    leg = []
    for i, ((a, b, s, c), nom) in enumerate(zip(C, noms)):
        k = coupe(a, b, c, X, Y)
        if k:
            o.append(rf"\draw[{PC[i]}, line width=1.2pt] ({f2(k[0][0])},{f2(k[0][1])}) -- ({f2(k[1][0])},{f2(k[1][1])});")
            leg.append((PC[i], nom))
    for v, coul in niveaux:
        k = coupe(z[0], z[1], v, X, Y)
        if k:
            o.append(rf"\draw[{coul}, dashed, line width=1pt] ({f2(k[0][0])},{f2(k[0][1])}) -- ({f2(k[1][0])},{f2(k[1][1])});")
            leg.append((coul + ", dashed", f"${obj}={v}$"))
    if points:
        for x, y in S:
            if (F(x) == X or F(y) == Y) and not (coins and (x, y) in coins):
                continue
            g = best and (x, y) == tuple(best)
            t = (coins or {}).get((x, y), "")
            o.append(rf"\fill[{'soleil' if g else 'encre'}] ({f2(x)},{f2(y)}) circle[radius={'1.5mm' if g else '1mm'}];")
            o.append(rf"\node[anchor=south west, inner sep=.6mm, xshift=1mm, yshift=1mm, fill=white, fill opacity=.85, text opacity=1, rounded corners=.5mm, font=\scriptsize\bfseries, text=encre] at ({f2(x)},{f2(y)}) {{{gd_(t, x, y)}}};")
    for p, q in zip(chemin or [], (chemin or [])[1:]):
        o.append(rf"\draw[-{{Stealth[length=3mm]}}, soleil, line width=2.2pt] ({p[0]},{p[1]}) -- ({q[0]},{q[1]});")
    for i, (c, n) in enumerate(leg):
        o.append(rf"\draw[{c}, line width=1.2pt] ([yshift={-6*i}mm]{f2(X*1.13)},{f2(Y*.95)}) -- ++(7mm,0) node[right, text=encre] {{{n}}};")
    return "\n".join(o) + extra + "\n\\end{tikzpicture}%\n"


def gd_(t, x, y):
    s = f"{t}$({fr(x)},{fr(y)})$"
    return rf"\LR{{{s}}}" if langue.LANG == "ar" else s


def fr(v):
    v = F(v)
    return str(v.numerator) if v.denominator == 1 else rf"\frac{{{v.numerator}}}{{{v.denominator}}}"


BOUT = [(2, 1, "<=", 18), (2, 3, "<=", 42), (3, 1, "<=", 24)]
NB = [rl("impression : ", "printing: ", "الطباعة: ") + "$2x_1+x_2=18$", rl("emballage : ", "packing: ", "التغليف: ") + "$2x_1+3x_2=42$", rl("encre : ", "ink: ", "الحبر: ") + "$3x_1+x_2=24$"]
SERV = [(1, 1, ">=", 4), (1, 3, ">=", 6)]
NS = [rl("cœurs : ", "cores: ", "الأنوية: ") + "$x_1+x_2=4$", rl("mémoire : ", "memory: ", "الذاكرة: ") + "$x_1+3x_2=6$"]
Q = lambda *a: tuple(F(v) for v in a)
FIG = {
    "bout_1": lambda: region(BOUT[:1], NB[:1], 16, 18, points=False),
    "bout_3": lambda: region(BOUT, NB, 16, 18, coins={Q(0, 0): "A ", Q(8, 0): "B ", Q(6, 6): "C ", Q(3, 12): "D ", Q(0, 14): "E "}),
    "bout_z": lambda: region(BOUT, NB, 16, 18, z=(3, 2), niveaux=[(12, "rose"), (24, "rose"), (33, "soleil")], best=Q(3, 12)),
    "bout_chemin": lambda: region(BOUT, NB, 16, 18, chemin=[(0, 0), (8, 0), (6, 6), (3, 12)], best=Q(3, 12)),
    "serv": lambda: region(SERV, NS, 8, 6, obj="W", pas=(1, 1), z=(2, 3), niveaux=[(9, "soleil"), (15, "rose")], best=Q(3, 1)),
    "infini": lambda: region([(-1, 1, "<=", 2), (1, -2, "<=", 2)], ["$-x_1+x_2=2$", "$x_1-2x_2=2$"], 10, 8, z=(1, 1), niveaux=[(4, "rose"), (8, "rose"), (12, "rose")]),
    "vide": lambda: region([(1, 1, "<=", 2), (1, 1, ">=", 3)], ["$x_1+x_2=2$" + rl(" : rester dessous", ": stay below", "\\ (نبقى تحته)\\ "), "$x_1+x_2=3$" + rl(" : rester dessus", ": stay above", "\\ (نبقى فوقه)\\ ")], 5, 4, pas=(1, 1), larg=70, haut=52),
    "plusieurs": lambda: region([(1, 1, "<=", 6), (1, 0, "<=", 4)], ["$x_1+x_2=6$", "$x_1=4$"], 8, 7, pas=(1, 1), larg=75, haut=60, z=(1, 1), niveaux=[(3, "rose")]),
    "ex_graph": lambda: region([(1, 1, "<=", 6), (1, 3, "<=", 12)], ["$x_1+x_2=6$", "$x_1+3x_2=12$"], 13, 7, pas=(1, 1), larg=95, haut=55, z=(2, 4), niveaux=[(8, "rose"), (18, "soleil")], best=Q(3, 3)),
    "ex_dual": lambda: region([(2, 1, ">=", 6), (1, 2, ">=", 6)], ["$2x_1+x_2=6$", "$x_1+2x_2=6$"], 8, 8, obj="W", pas=(1, 1), larg=70, haut=65, z=(4, 3), niveaux=[(14, "soleil"), (24, "rose")], best=Q(2, 2)),
    "ex_moule": lambda: region([(1, 1, "<=", 5), (1, 0, ">=", 2)], ["$x_1+x_2=5$", "$x_1=2$"], 7, 6, pas=(1, 1), larg=70, haut=58, z=(1, 3), niveaux=[(5, "rose"), (11, "soleil")], best=Q(2, 3)),
}
FIG["s2a"] = lambda: region([(6, 4, "<=", 24), (1, 2, "<=", 6)], ["$6x_1+4x_2=24$", "$x_1+2x_2=6$"], 7, 7, pas=(1, 1), larg=80, haut=62, z=(5, 4), niveaux=[(10, "rose"), (21, "soleil")], best=(F(3), F(3, 2)))
FIG["s2b"] = lambda: region([(2, 1, ">=", 8), (1, 2, ">=", 10)], ["$2x_1+x_2=8$", "$x_1+2x_2=10$"], 12, 10, obj="W", larg=80, haut=62, z=(5, 4), niveaux=[(26, "soleil"), (40, "rose")], best=Q(2, 4))
FIG["exam"] = lambda: region([(2, 1, "<=", 10), (1, 1, "<=", 7)], ["$2x_1+x_2=10$", "$x_1+x_2=7$"], 8, 11, pas=(1, 1), larg=70, haut=66, z=(4, 3), niveaux=[(12, "rose"), (24, "soleil")], best=Q(3, 4))
FIG["droite"] = lambda: region([(2, 1, "<=", 18)], ["$2x_1+x_2=18$"], 10, 20, pas=(1, 2), larg=60, haut=62, points=False, extra=r"""
\node[fill=menthe!30, rounded corners, text=encre] at (3,6) {$2x_1+x_2\leq 18$};\node[fill=blush, rounded corners, text=encre] at (7.6,13) {$2x_1+x_2> 18$};""")
DICO = [      # (français, anglais, arabe) : les mots écrits dans les dessins ci-dessous
    ("non convexe", "not convex", "غير محدّبة"), (r"\ convexe}", r"\ convex}", r"\ محدّبة}"), (" : le milieu", ": the middle", "\\ (الوسط)\\ "),
    ("dimension 0 : 1 point", "dimension 0: 1 point", "البعد 0: نقطة واحدة"), ("dimension 1 : 2 points", "dimension 1: 2 points", "البعد 1: نقطتان"),
    ("dimension 2 : 3 points", "dimension 2: 3 points", "البعد 2: 3 نقاط"), ("dimension 3 : 4 points", "dimension 3: 4 points", "البعد 3: 4 نقاط"),
    ("un coin : aucun segment ne passe à travers lui", "a corner: no segment goes through it", "ركن: لا تمرّ عبره أيّ قطعة مستقيمة"),
    ("au milieu d'un segment : pas extrême", "in the middle of a segment: not extreme", "في وسط قطعة مستقيمة: ليست قصوى"), ("sur un bord : pas extrême", "on an edge: not extreme", "على ضلع: ليست قصوى"),
    ("vers 1827", "around 1827", "حوالي 1827"), ("Fourier : résoudre des inégalités", "Fourier: solving inequalities", "فورييه: حلّ المتراجحات"),
    ("Kantorovitch : organiser la production d'une usine", "Kantorovich: planning the production of a factory", "كانتوروفيتش: تنظيم إنتاج مصنع"),
    ("Dantzig : le simplexe ; von Neumann : la dualité", "Dantzig: the simplex; von Neumann: duality", "دانتزيغ: السمبلكس؛ فون نيومان: الثنائية"), ("Lemke : le simplexe dual", "Lemke: the dual simplex", "ليمكه: السمبلكس الثنائي"),
    ("Kantorovitch et Koopmans : prix Nobel d'économie", "Kantorovich and Koopmans: Nobel Prize in economics", "كانتوروفيتش وكوبمانز: جائزة نوبل في الاقتصاد"), ("Karmarkar : les points intérieurs", "Karmarkar: interior points", "كارماركار: النقاط الداخلية"),
]


def mots(s):
    if langue.LANG == "ar":
        s = s.replace(r"\vrai", r"\tcol{menthe}{\faCheck}").replace(r"\faux", r"\tcol{corail}{\faTimes}")
    for f, e, a in DICO:
        if f in s:
            if langue.LANG == "ar":
                s = s.replace(f, a if f[0] == "\\" else rf"\RL{{{a}}}")
            else:
                s = s.replace(f, tr(f, e, a))
    return s


FIG["convexes"] = lambda: mots(r"""\begin{tikzpicture}[x=1mm,y=1mm, font=\footnotesize]
\draw[fill=menthe!18, draw=menthe, thick] (15,13) circle[radius=13];\draw[soleil, line width=1.6pt] (7,8) -- (24,18);\fill (7,8) circle[radius=1] (24,18) circle[radius=1];
\draw[fill=menthe!18, draw=menthe, thick] (42,1) -- (66,4) -- (70,20) -- (52,26) -- (39,14) -- cycle;\draw[soleil, line width=1.6pt] (46,6) -- (64,19);\fill (46,6) circle[radius=1] (64,19) circle[radius=1];
\draw[fill=corail!15, draw=corail, thick] (82,0) -- (108,0) -- (108,8) -- (91,8) -- (91,18) -- (108,18) -- (108,26) -- (82,26) -- cycle;\draw[corail, line width=1.6pt] (104,4) -- (104,22);\fill (104,4) circle[radius=1] (104,22) circle[radius=1];
\draw[fill=corail!15, draw=corail, thick] (134,13) circle[radius=13];\draw[fill=white, draw=corail, thick] (134,13) circle[radius=6];\draw[corail, line width=1.6pt] (125,13) -- (143,13);\fill (125,13) circle[radius=1] (143,13) circle[radius=1];
\node at (15,-5) {\vrai\ convexe};\node at (55,-5) {\vrai\ convexe};\node at (95,-5) {\faux\ non convexe};\node at (134,-5) {\faux\ non convexe};
\end{tikzpicture}%
""")
FIG["segment"] = lambda: mots(r"""\begin{tikzpicture}[x=11mm,y=8mm, font=\footnotesize]
\draw[gris!25, very thin, step=1] (0,0) grid (9,7);\draw[-{Stealth}, thick, gris] (0,0) -- (9.5,0);\draw[-{Stealth}, thick, gris] (0,0) -- (0,7.5);
\foreach \i in {0,...,9} \node[below, text=gris, font=\scriptsize] at (\i,0) {\i};\foreach \i in {1,...,7} \node[left, text=gris, font=\scriptsize] at (0,\i) {\i};
\draw[prune, line width=1.6pt] (1,2) -- (9,6);
\foreach \x/\y/\t in {1/2/{$\lambda=0$ : $B$}, 3/3/{$\lambda=\frac14$}, 5/4/{$\lambda=\frac12$ : le milieu}, 7/5/{$\lambda=\frac34$}, 9/6/{$\lambda=1$ : $A$}}{\fill[rose] (\x,\y) circle[radius=1.1mm];\node[above, inner sep=2.2mm, fill=none] at (\x,\y) {\t};}
\end{tikzpicture}%
""")
FIG["simplexes"] = lambda: mots(r"""\begin{tikzpicture}[x=1mm,y=1mm, font=\footnotesize]
\fill[prune] (0,8) circle[radius=1.3];
\draw[prune, line width=1.6pt] (28,8) -- (52,8);\fill[prune] (28,8) circle[radius=1.3] (52,8) circle[radius=1.3];
\draw[prune, thick, fill=lavande] (74,0) -- (100,0) -- (87,20) -- cycle;\fill[prune] (74,0) circle[radius=1.3] (100,0) circle[radius=1.3] (87,20) circle[radius=1.3];
\draw[prune, thick, fill=lavande] (120,3) -- (136,-3) -- (148,6) -- (134,22) -- cycle;\draw[prune, thick] (136,-3) -- (134,22);\draw[prune, dashed] (120,3) -- (148,6);
\fill[prune] (120,3) circle[radius=1.3] (136,-3) circle[radius=1.3] (148,6) circle[radius=1.3] (134,22) circle[radius=1.3];
\node at (0,-10) {dimension 0 : 1 point};\node at (40,-10) {dimension 1 : 2 points};\node at (87,-10) {dimension 2 : 3 points};\node at (134,-10) {dimension 3 : 4 points};
\end{tikzpicture}%
""")
FIG["extremes"] = lambda: mots(r"""\begin{tikzpicture}[x=1mm,y=1mm, font=\footnotesize]
\draw[fill=menthe!18, draw=menthe, thick] (0,0) -- (46,0) -- (54,24) -- (22,38) -- (-6,22) -- cycle;
\foreach \x/\y in {0/0,46/0,54/24,22/38,-6/22} \fill[soleil] (\x,\y) circle[radius=1.5];
\draw[corail, line width=1.6pt] (12,0) -- (34,0);\fill[corail] (23,0) circle[radius=1.3];
\draw[corail, line width=1.6pt] (14,16) -- (34,24);\fill[corail] (24,20) circle[radius=1.3];
\node[anchor=west, align=left] at (64,30) {\textcolor{soleil}{\faCircle}\ un coin : aucun segment ne passe à travers lui};
\node[anchor=west, align=left] at (64,18) {\textcolor{corail}{\faCircle}\ au milieu d'un segment : pas extrême};
\node[anchor=north] at (23,-2) {sur un bord : pas extrême};
\end{tikzpicture}%
""")
FIG["combinaison"] = lambda: mots(r"""\begin{tikzpicture}[x=9mm,y=9mm, font=\footnotesize]
\draw[gris!25, very thin, step=1] (0,0) grid (9,6);\draw[-{Stealth}, thick, gris] (0,0) -- (9.4,0);\draw[-{Stealth}, thick, gris] (0,0) -- (0,6.4);
\foreach \i in {0,...,9} \node[below, text=gris, font=\scriptsize] at (\i,0) {\i};\foreach \i in {1,...,6} \node[left, text=gris, font=\scriptsize] at (0,\i) {\i};
\draw[-{Stealth[length=3mm]}, prune, line width=1.8pt] (0,0) -- (2,1) node[midway, below right, text=prune] {$u$};\draw[-{Stealth[length=3mm]}, prune!50, line width=1.8pt] (2,1) -- (4,2) node[midway, below right, text=prune] {$u$};\draw[-{Stealth[length=3mm]}, prune!50, line width=1.8pt] (4,2) -- (6,3) node[midway, below right, text=prune] {$u$};
\draw[-{Stealth[length=3mm]}, menthe, line width=1.8pt] (0,0) -- (1,2) node[midway, left, text=menthe] {$v$};\draw[-{Stealth[length=3mm]}, menthe!60, line width=1.8pt] (6,3) -- (7,5) node[midway, right, text=menthe] {$v$};
\draw[-{Stealth[length=3mm]}, soleil, line width=2pt] (0,0) -- (7,5) node[pos=.62, above left, text=soleil] {$3u+v$};
\end{tikzpicture}%
""")
FIG["frise"] = lambda: mots(r"""\begin{tikzpicture}[x=.94mm,y=1mm, font=\scriptsize]
\draw[-{Stealth[length=3mm]}, prune!60, line width=2pt] (-3,0) -- (165,0);
\foreach \x/\y/\c/\a/\t in {8/1/prune/{vers 1827}/{Fourier : résoudre des inégalités}, 34/-1/rose/1939/{Kantorovitch : organiser la production d'une usine}, 60/1/menthe/1947/{Dantzig : le simplexe ; von Neumann : la dualité}, 86/-1/corail/1954/{Lemke : le simplexe dual}, 112/1/soleil/1975/{Kantorovitch et Koopmans : prix Nobel d'économie}, 138/-1/prune/1984/{Karmarkar : les points intérieurs}}{
 \draw[\c, line width=1.2pt] (\x,0) -- (\x,\y*7);\fill[\c] (\x,0) circle[radius=1.7];
 \ifnum\y>0 \node[feuille=\c, text width=37mm, anchor=south] at (\x,7) {\nocoupe\ctit{\c}{\a}\\\t};\else \node[feuille=\c, text width=37mm, anchor=north] at (\x,-7) {\nocoupe\ctit{\c}{\a}\\\t};\fi}
\end{tikzpicture}%
""")
if __name__ == "__main__":
    for L in [langue.LANG]:          # la langue : PL_LANG=fr|en|ar
        d = ICI / "figures" / L
        d.mkdir(parents=True, exist_ok=True)
        for k, f in FIG.items():
            (d / f"{k}.tex").write_text(r"\LR{" + f().rstrip("%\n") + "}%\n" if L == "ar" and k != "frise" else f(), encoding="utf-8")
        print(L, len(FIG), "figures")
