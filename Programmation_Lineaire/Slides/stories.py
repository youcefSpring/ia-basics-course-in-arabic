"""Histoires en bande dessinée (TikZ) pour les diapos : une case par clic.

story(titre, cases, note) ; case = (légende T, dessin(L) -> code TikZ).
Dessins : millimètres, sol à y = 0, centre de la case à x = 0, hauteur 38.
En arabe, les cases vont de droite à gauche et chaque dessin est retourné
(xscale=-1 : les formes se retournent, le texte des nœuds reste à l'endroit).
Texte : les retours à la ligne sont écrits à la main (« \\n »).
"""
import art
from gen import T, text, tx, md, esc, _mt, RETENIR, retenir

H = 38          # hauteur du dessin
GAP = 3
BRUN, NOIR = "brown!65!black", "encre"


# ---------------------------------------------------------------- bulles
def _txt(x, y, v, L, font="\\scriptsize", col="encre"):
    return f"\\node[align=center, inner sep=0pt, font={font}, text={col}] at ({x},{y}) {{{_mt(v, L, font + ' ')}}};"


def say(x, y, w, h, v, to, L):
    """Bulle de parole centrée en (x, y) ; to = (x, y) de la bouche."""
    h += 1.4 if L == "ar" and h >= 10 else 0      # l'arabe est plus haut
    b, tx_ = y - h / 2, max(x - w / 2 + 4, min(x + w / 2 - 4, to[0]))
    return (f"\\draw[gris, fill=white, line width=0.7pt, rounded corners=1.8mm] ({x - w / 2},{b}) rectangle ({x + w / 2},{y + h / 2});"
            f"\\fill[white] ({tx_ - 1.5},{b + .3}) -- ({to[0]},{to[1]}) -- ({tx_ + 1.5},{b + .3}) -- cycle;"
            f"\\draw[gris, line width=0.7pt] ({tx_ - 1.5},{b}) -- ({to[0]},{to[1]}) -- ({tx_ + 1.5},{b});" + _txt(x, y, v, L))


def think(x, y, w, h, v, to, L):
    """Bulle de pensée : bord bleu et petits ronds vers la tête."""
    h += 1.4 if L == "ar" and h >= 10 else 0
    b, bx = y - h / 2, max(x - w / 2 + 5, min(x + w / 2 - 5, to[0]))
    s = f"\\draw[soleil, fill=soleil!7, line width=0.7pt, rounded corners=3.4mm] ({x - w / 2},{b}) rectangle ({x + w / 2},{y + h / 2});"
    for f, r in ((.3, .95), (.75, .6)):
        s += f"\\draw[soleil, fill=soleil!7, line width=0.7pt] ({bx + (to[0] - bx) * f:.2f},{b + (to[1] - b) * f:.2f}) circle ({r});"
    return s + _txt(x, y, v, L)


# ---------------------------------------------------------------- personnages et objets (images de art.py)
TEINTE = {NOIR: "noir", BRUN: "brun", "gris!75": "gris", "prune!60": "violet", "prune!55": "violet", "soleil!70": "bleu",
          "rose!70": "orange", "rose!75": "orange", "menthe!70": "vert"}


def spr(name, x, y, w):
    """Image centrée en (x, y), largeur w en mm (retournée en arabe par \\spr, voir strip)."""
    return f"\\node[inner sep=0pt] at ({x:.2f},{y:.2f}) {{\\spr{{{name}}}{{{w}mm}}}};"


def person(x, shirt="soleil", hair="barbe", face="joie", arms=("bas", "bas"), hc=NOIR):
    """Hommes seulement, toujours barbus. hair : barbe | long | chef ; arms : bas | haut | avant ; hc : couleur des cheveux."""
    n, nar = (art.person_sprite(shirt, hair, face, arms, TEINTE[hc], ar) for ar in (False, True))   # ar : logo lisible après retournement
    return f"\\node[inner sep=0pt] at ({x:.2f},13) {{\\sprp{{{n}}}{{{nar}}}{{28mm}}}};"


def fa(x, y, name, col=None, size=None):
    n, w, h = art.small({"faLock": "cadenas", "faLockOpen": "cadenas-ouvert", "faCamera": "appareil", "faWrench": "cle", "faCloud": "nuage"}[name])
    return spr(n, x, y, w)


def img(x, y, name, h=6, w=12):
    return f"\\node[inner sep=0pt] at ({x},{y}) {{\\includegraphics[height={h}mm, width={w}mm, keepaspectratio]{{{name}}}}};"


def desk(x, w):
    return spr(art.desk_sprite(w), x, 3.3, w)


def pc(x, inside="", w=14, h=9.5):
    """Écran sur un bureau ; inside : dessin (centre de l'écran : (x, 13.7))."""
    return desk(x, w + 1) + spr(art.monitor_sprite(w, h), x, 8.4 + h - (h + 2.8) / 2, w) + inside


def codelines(x, y):
    return spr(art.editor_sprite(), x, y + .1, 12.4)


def sheet(x, y, w=7, h=9, col="gris!60", n=4):
    tone = {"prune": "#77216F", "menthe": "#5A9E2F", "soleil": "#1793D1"}.get(col.split("!")[0], "#6E6470")
    return spr(art.sheet_sprite(w, h, tone, n)[0], x, y, w + 1.2)


def printer(x):
    return desk(x, 15) + spr(art.printer_sprite(), x, 12.6, 14)


def dish(x, y):
    return spr(art.dish_sprite(), x, y + 3.6, 12)


def usb(x, y):
    return spr(art.usb_sprite(), x, y, 7)


def phone(x, y, inside="", w=11, h=19):
    """Téléphone centré en (x, y) ; inside : dessin en coordonnées de la case."""
    return spr(art.phone_sprite(w, h), x, y, w + .8) + inside


def box(x, y=5):
    return spr(art.box_sprite(), x, y, 14)


def key(x, y):
    return spr(art.key_sprite(), x, y, 8)


def spy(x, face="joie", arms=("avant", "bas")):
    """L'espion : capuche noire, pas de logo."""
    return person(x, "noir", "barbe", face, arms=arms)


def icon(x, y, name, col="corail", size="\\Large"):
    return f"\\node[inner sep=0pt, text={col}, font={size}] at ({x},{y}) {{\\{name}}};"


def car(x, smoke=True):
    return spr(art.car_sprite(smoke), x, 7.4, 21)


def tag(x, y, v, L, col="prune"):
    """Petite étiquette de couleur (année, nom...)."""
    return f"\\node[fill={col}, text=white, rounded corners=1mm, inner sep=1mm, font=\\scriptsize\\bfseries] at ({x},{y}) {{\\RTLt{{{md(tx(v, L), L)}}}}};"


# ---------------------------------------------------------------- planche
COL = ["prune", "rose", "menthe", "soleil"]


PROB = [(T("Le problème", "The problem", "المُشكِلة"), "corail"), (T("La solution", "The solution", "الحَلّ"), "menthe")]


def strip(panels, note=None, cap_h=14, static=False, decor="bureau", pb=False):
    """static=True : toutes les cases visibles, sans commande beamer (pour le cours PDF)."""
    def f(L):
        n = len(panels)
        w = (144 - GAP * (n - 1)) / n
        bot = -cap_h - (9.5 if note and static else 0)
        s = ["\\noindent\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]", f"\\useasboundingbox (0,{bot}) rectangle (144,{H + 1});"]
        for i, (cap, draw) in enumerate(panels):
            p = n - 1 - i if L == "ar" else i
            x0, k, c = p * (w + GAP), i + 1, PROB[i][1] if pb else COL[i % 4]
            cx = x0 + w / 2
            s.append("{" if static else f"\\only<{k}->{{")
            dec = decor if isinstance(decor, str) else decor[i]
            s.append(f"\\fill[white, rounded corners=2.5mm] ({x0:.2f},{-cap_h}) rectangle ({x0 + w:.2f},{H});")
            s.append(f"\\begin{{scope}}\\clip[rounded corners=2.5mm] ({x0:.2f},{-cap_h}) rectangle ({x0 + w:.2f},{H});"
                     f"\\clip ({x0:.2f},-1) rectangle ({x0 + w:.2f},{H});" + spr(art.room(dec), cx, H / 2 - .5, max(47, w + 1)))
            s.append(f"\\begin{{scope}}[shift={{({cx:.2f},-.4)}}{', xscale=-1' if L == 'ar' else ''}]{draw(L)}\\end{{scope}}\\end{{scope}}")
            s.append(f"\\node[align=center, inner sep=0pt] at ({cx:.2f},{-cap_h / 2 - (1.6 if pb else .5)}) {{{_mt(cap, L, chr(92) + ('scriptsize ' if n > 3 else 'footnotesize '))}}};")
            s.append(f"\\draw[{c}, {'line width=0.9pt' if static else f'alt=<{k}>{{line width=1.8pt}}{{line width=0.8pt}}'}, rounded corners=2.5mm] ({x0:.2f},{-cap_h}) rectangle ({x0 + w:.2f},{H});")
            if pb:
                s.append(f"\\node[fill={c}, text=white, rounded corners=1.2mm, inner xsep=2.5mm, inner ysep={.2 if L == 'ar' else .8}mm, font=\\footnotesize\\bfseries] at ({cx:.2f},{1 if L == 'ar' else -.2}) {{\\RTLt{{{md(tx(PROB[i][0], L), L)}}}}};")
            bx = x0 + w - 1.5 if L == "ar" else x0 + 1.5
            s.append(f"\\node[circle, fill={c}, text=white, font=\\tiny\\bfseries, inner sep=1.1pt] at ({bx:.2f},{H - 1}) {{\\LTRv{{{k}}}}};")
            s.append("}")
        if note and static:
            s.append("{" + f"\\node[fill=soleil!10, draw=soleil!60, rounded corners=2mm, inner xsep=3mm, inner ysep=1.2mm, "
                     f"text width=112mm, align=center, font=\\footnotesize] at (72,{bot + 3.6}) "
                     f"{{\\RTLt{{\\textbf{{\\color{{soleil!80!black}}{md(tx(RETENIR, L), L)} :}} {md(tx(note, L), L)}}}}};}}")
        s.append("\\end{tikzpicture}}")
        if note and not static:
            s.append(retenir(note, L, n + 1))
        art.flush()
        return "\n".join(s)
    return f


def story(title, panels, note=None, decor="bureau"):
    d = text(title, [], pic=strip(panels, note, decor=decor))
    d["story"] = (panels, note, decor)          # repris par stories_course.py
    return d


def fiches(title, cards, note=None, decor="bureau", cap_h=None):
    """Mots ou comparaison illustrés : une scène par clic (2 ou 3), avec un personnage ou un logo.
    cards : [(légende T de 3 lignes au plus, 1re ligne = le mot en gras ; dessin(L))]."""
    return text(title, [], pic=strip(cards, note, cap_h=cap_h or (15 if note else 18), decor=decor))


def terminal(x, lines, w=27, h=14.5):
    """Écran avec un terminal : lines = lignes ; « $ » au début = commande (verte)."""
    s = pc(x, "", w, h)
    y0 = 8.4 + h - 1.1
    fs = min(7.2, (w - 4) / (max(len(l) for l in lines) * .19))          # aussi grand que possible (points)
    s += f"\\fill[termfond, rounded corners=.5mm] ({x - w / 2 + 1},{8.4 + 1.3}) rectangle ({x + w / 2 - 1},{y0});"
    for i, l in enumerate(lines):
        c = "menthe!55!white" if l.startswith("$") else "white"
        # l'ancre suit le retournement : à gauche de l'écran dans les deux sens
        s += (f"\\node[anchor=\\ifarabe east\\else west\\fi, inner sep=0pt, text={c}] at ({x}, {y0 - 2.2 - 3.3 * i:.2f}) "
              f"{{\\makebox[0pt][c]{{\\LTRv{{\\makebox[{w - 4}mm][l]{{\\fontsize{{{fs:.1f}}}{{8}}\\selectfont\\ttfamily\\strut {esc(l)}}}}}}}}};")
    return s


def commits(L, bad=False):
    """Frise de 3 versions v1 -> v2 -> v3 (bad : v3 est ratée)."""
    s = "\\draw[gris, line width=1pt] (0,11) -- (17,11);"
    for i, x in enumerate((0, 8.5, 17)):
        c = "corail" if bad and i == 2 else "menthe"
        s += f"\\node[draw={c}, fill={c}!15, line width=1pt, rounded corners=1mm, minimum width=6mm, minimum height=6mm, inner sep=0pt, font=\\scriptsize\\bfseries] at ({x},11) {{\\LTRv{{v{i + 1}}}}};"
    return s


def probleme(title, prob, sol, note=None, decor="bureau"):
    """Début d'un sujet : 1er clic le problème, 2e clic la solution. prob, sol = (légende T, dessin)."""
    d = text(title, [], pic=strip([prob, sol], note, cap_h=15.5, decor=decor, pb=True))
    d["pb"] = True
    return d
