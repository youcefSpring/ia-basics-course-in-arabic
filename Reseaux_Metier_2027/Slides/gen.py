#!/usr/bin/env python3
"""Réseaux : prêt pour l'emploi en 2027 — un PDF par module et par langue (ar, en, fr).

Contenu : content_ch1.py ... content_ch11.py (textes trilingues T(fr, en, ar)).
Une diapo a au plus 3 lignes d'explication (vérifié ici). Usage : voir build.sh."""
import importlib
import re
import sys
import unicodedata
from pathlib import Path

from harakat import voyelles, nu

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
LANGS = ["ar", "en", "fr"]


# ------------------------------------------------------------------
# Constructeurs utilisés par les fichiers de contenu
# ------------------------------------------------------------------
def T(fr, en=None, ar=None):
    return {"fr": fr, "en": en or fr, "ar": ar or fr}


def text(title, lines, icon=None, pic=None, guide=None):
    """guide : une petite ligne grise « ? » qui dit quoi regarder d'abord dans l'image."""
    return dict(k="text", title=title, lines=lines, icon=icon, pic=pic, guide=guide)


def code(title, lines, src, out="", badge="8086"):
    """badge : 8086, x86-64, IA-32 ou C (choisit aussi la coloration)."""
    return dict(k="code", title=title, lines=lines, src=src, out=out, badge=badge)


def run(title, src, steps, intro=None, badge="8086"):
    """steps : liste de (ligne, {registre: valeur ou None}, sortie ajoutée, note).
    Le panneau de droite montre les registres (ou cases mémoire, indicateurs)."""
    return dict(k="run", title=title, src=src, steps=steps, intro=intro, badge=badge)


def comp(title, head, rows, lines=None, widths=None):
    """Tableau comparatif : head = en-têtes (T), rows = lignes de T (3 au plus).
    La première colonne (le critère) est en gras."""
    return dict(k="comp", title=title, head=head, rows=rows, lines=lines or [], widths=widths)


def mindmap(title, center, branches, lines=None, note=None, logo=None, layout="radial", guide=None):
    """Carte mentale animée. center : T ; branches : (titre T, détail T, couleur[, logo]) (2 à 6) ;
    lines : 0 ou 1 phrase au-dessus ; note : « à retenir », montrée à la fin. Chaque clic
    ajoute une branche (la nouvelle est mise en valeur).
    La carte prend toute la largeur de la diapo (144 mm)."""
    return dict(k="mind", title=title, center=center, branches=branches, lines=lines or [], note=note, logo=logo, layout=layout, guide=guide)


def steps(title, items, note=None):
    """Chaîne d'étapes animée : items = (couleur, titre T, détail T) (2 à 5) ; un clic par étape."""
    return dict(k="steps", title=title, items=items, note=note)


def cards(title, items, note=None):
    """Grille de cartes : items = (couleur, "\\\\faIcone", titre T, texte T) (2 à 6) ; un clic par carte."""
    return dict(k="cards", title=title, items=items, note=note)


def intro(title, defs, idea, before="map"):
    """Diapo « Avant la carte » (before="story" : « Avant l'histoire ») :
    1 à 3 mots (mot T, sens T) + l'idée générale (T sans préfixe)."""
    pre = {"map": T("Avant la carte : ", "Before the map: ", "قبل الخريطة: "),
           "story": T("Avant l'histoire : ", "Before the story: ", "قبل القصة: ")}[before]
    t = {L: pre[L] + title[L] for L in LANGS}
    i = {"fr": "**L'idée** : " + idea["fr"], "en": "**The idea**: " + idea["en"], "ar": "**الفكرة**: " + idea["ar"]}
    return comp(t, [T("Mot", "Word", "الكلمة"), T("Ça veut dire...", "It means...", "معناها...")], [list(d) for d in defs], lines=[i])


def quiz(title, lines, answer):
    return dict(k="quiz", title=title, lines=lines, answer=answer)


def _join(*parts):
    """Assemble des morceaux (str ou T) en un T."""
    return {L: "".join(tx(p, L) for p in parts) for L in LANGS}


EXO = T("Exercice", "Exercise", "تمرين")
STEP_NAMES = [T("Énoncé", "Problem", "نص المسألة"),
              T("Analyse", "Analysis", "التحليل"),
              T("Solution pas à pas", "Step-by-step solution", "الحل خطوة بخطوة"),
              T("Exécution", "Execution", "التنفيذ")]


def exercise(n, title, problem, inp, out, idea, steps, src, run_steps, intro=None, badge="8086"):
    """Un exercice complet en 4 diapos : énoncé, analyse, solution, exécution.
    problem : 1 à 3 lignes ; inp / out / idea : une ligne chacune ;
    steps : 1 à 3 lignes (l'algorithme en mots) ; run_steps : comme run()."""
    def head(k, with_title=False):
        num = T(f" {n} : ", f" {n}: ", f" {n}: ")
        return _join(EXO, num, STEP_NAMES[k], T(" — ", " — ", " - ") if with_title else "", title if with_title else "")
    lab = lambda fr, en, ar: T(f"**{fr}** : ", f"**{en}**: ", f"**{ar}**: ")
    return [
        text(head(0, True), problem),
        text(head(1), [_join(lab("Entrée", "Input", "المدخلات"), inp),
                       _join(lab("Sortie", "Output", "المخرجات"), out),
                       _join(lab("Idée", "Idea", "الفكرة"), idea)]),
        text(head(2), steps),
        run(head(3), src, run_steps, intro=intro, badge=badge),
    ]


DEV = T("Devoir", "Homework", "واجب منزلي")


def homework(n, title, lines):
    """Un devoir : 1 diapo, 3 lignes au plus (tâche + indice)."""
    return text(_join(DEV, T(f" {n} : ", f" {n}: ", f" {n}: "), title), lines)


def banner(title, sub):
    return dict(k="banner", title=title, sub=sub)


# Illustrations (fonctions qui reçoivent la langue)
def boxes(mem):
    return lambda L: "\\begin{center}" + mem_pic(list(mem.items()), set(), 0, 0, 148, standalone=True) + "\\end{center}"


def train(vals, name="L", neg=False):
    def f(L):
        n = len(vals)
        w = 15
        x0 = (148 - n * (w + 2)) / 2
        s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
        s.append(f"\\node[font=\\ttfamily\\bfseries\\large, text=prune] at ({x0-8},5) {{\\LTRv{{{esc(name)}}}}};")
        for i, v in enumerate(vals):
            x = x0 + i * (w + 2)
            col = ["prune", "rose", "menthe", "soleil"][i % 4]
            s.append(f"\\fill[{col}!15, draw={col}, thick, rounded corners=2pt] ({x},0) rectangle ++({w},10);")
            s.append(f"\\node[font=\\ttfamily\\large] at ({x+w/2},5) {{\\LTRv{{{esc(v)}}}}};")
            s.append(f"\\fill[gris] ({x+3.5},-1) circle (1.4); \\fill[gris] ({x+w-3.5},-1) circle (1.4);")
            s.append(f"\\node[font=\\ttfamily\\small, text=prune, fill=lavande, rounded corners=2pt, inner sep=2pt] at ({x+w/2},-5.5) {{\\LTRv{{{i}}}}};")
            if neg:
                s.append(f"\\node[font=\\ttfamily\\scriptsize, text=corail] at ({x+w/2},-10) {{\\LTRv{{{i-n}}}}};")
            if i < n - 1:
                s.append(f"\\draw[gris, very thick] ({x+w},5) -- ({x+w+2},5);")
        s.append("\\end{tikzpicture}}\\end{center}")
        return "\n".join(s)
    return f


def machine(inp, name, out):
    def f(L):
        return ("\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"
                f"\\node[draw=menthe, fill=brume, thick, rounded corners=3pt, minimum height=9mm, font=\\ttfamily] (i) at (0,0) {{{esc(inp)}}};"
                f"\\node[draw=prune, fill=lavande, very thick, rounded corners=5pt, minimum width=34mm, minimum height=15mm, font=\\ttfamily\\bfseries\\large, text=prune] (m) at (45,0) {{{esc(name)}}};"
                f"\\node[draw=rose, fill=blush, thick, rounded corners=3pt, minimum height=9mm, font=\\ttfamily] (o) at (90,0) {{{esc(out)}}};"
                "\\draw[sahm] (i) -- (m); \\draw[sahm] (m) -- (o);"
                "\\end{tikzpicture}}\\end{center}")
    return f


def chain(items, colors=None):
    """Suite d'étapes reliées par des flèches (sens de lecture de la langue)."""
    def f(L):
        its = [md(tx(i, L), L) for i in items]
        cols = colors or ["prune", "rose", "menthe", "soleil", "prune"]
        n = len(its)
        g = 8 if n < 5 else 6
        w = min(42, (144 - (n - 1) * g) / n)
        ft = "\\normalsize" if n < 5 else "\\small"
        order = list(range(n))
        s = ["\\vspace{5mm}\\begin{center}" + AIR + "\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
        for p in range(n):
            i = order[p] if L != "ar" else order[n - 1 - p]
            x = p * (w + g)
            s.append(f"\\node[khatwa={cols[i % len(cols)]}, minimum height=19mm, inner sep=1mm, font=\\bfseries{ft}, text width={w-2.4:.1f}mm] (n{i}) at ({x+w/2},0) {{\\RTLt{{{its[i]}}}}};")
        for i in range(n - 1):
            s.append(f"\\draw[sahm] (n{i}) -- (n{i+1});")
        s.append("\\end{tikzpicture}}}\\end{center}")
        return "\n".join(s)
    return f


def decision(cond, yes, no):
    def f(L):
        sg, wy, wn = (-1, "east", "west") if L == "ar" else (1, "west", "east")
        return ("\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"
                f"\\node[decision, minimum width=36mm] (d) at (0,0) {{\\RTLt{{{md(tx(cond, L), L)}}}}};"
                f"\\node[khatwa=menthe, text width=36mm] (y) at ({-48*sg},-17) {{\\RTLt{{{md(tx(yes, L), L)}}}}};"
                f"\\node[khatwa=corail, text width=36mm] (n) at ({48*sg},-17) {{\\RTLt{{{md(tx(no, L), L)}}}}};"
                f"\\draw[sahm] (d.{wy}) -| node[pos=0.25, above, text=menthe, font=\\bfseries\\small] {{\\RTLt{{\\Toui}}}} (y.north);"
                f"\\draw[sahm] (d.{wn}) -| node[pos=0.25, above, text=corail, font=\\bfseries\\small] {{\\RTLt{{\\Tnon}}}} (n.north);"
                "\\end{tikzpicture}}\\end{center}")
    return f



# ------------------------------------------------------------------
# Graphiques (TikZ pur, compatibles arabe) : barres, courbes, chronogramme
# ------------------------------------------------------------------
COLS = ["prune", "rose", "menthe", "soleil", "corail"]


def _lab(v, L):
    """Étiquette : T(...) traduit (passé par md()), ou chaîne latine affichée telle quelle."""
    if isinstance(v, str):
        return ("{\\XeTeXinterchartokenstate=0 " if L == "fr" and v.startswith(":") else "{") + "\\LTRv{" + esc(v) + "}}"
    return "\\RTLt{" + md(tx(v, L), L) + "}"


def bars(items, unit=None, log=False, height=30, width=144, caption=None):
    """Diagramme en barres verticales.
    items : liste de (étiquette T ou str, valeur numérique, texte affiché au-dessus).
    log=True : échelle logarithmique (pour des valeurs très différentes).
    En arabe, l'ordre des barres est inversé (lecture de droite à gauche)."""
    import math

    def f(L):
        its = list(items)[::-1] if L == "ar" else list(items)
        n = len(its)
        vals = [max(v, 1e-12) for _, v, _ in its]
        tr = (lambda v: math.log10(v)) if log else (lambda v: v)
        lo = min(0, min(tr(v) for v in vals) - (0.5 if log else 0))
        hi = max(tr(v) for v in vals)
        span = (hi - lo) or 1
        slot = width / n
        bw = min(30, slot * 0.6)
        s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]",
             f"\\draw[gris!60, thick] (0,0) -- ({width},0);"]
        for i, (lab, v, shown) in enumerate(its):
            cx = slot * (i + 0.5)
            h = max(1.5, (tr(max(v, 1e-12)) - lo) / span * height)
            c = COLS[i % len(COLS)]
            s.append(f"\\fill[{c}!35, draw={c}, thick, rounded corners=1.5pt] ({cx-bw/2},0) rectangle ({cx+bw/2},{h:.2f});")
            s.append(f"\\node[font=\\normalsize\\bfseries, text=encre] at ({cx},{h+3.6:.2f}) {{\\LTRv{{{esc(tx(shown, L))}}}}};")
            s.append(f"\\node[font=\\small, text=encre, align=flush center, text width={slot-1:.1f}mm] at ({cx},-4.8) {{{_lab(lab, L)}}};")
        if unit:
            s.append(f"\\node[font=\\scriptsize, text=gris, anchor=south {'east' if L == 'ar' else 'west'}] at ({width if L == 'ar' else 0},{height+5}) {{{_lab(unit, L)}}};")
        if log:
            s.append(f"\\node[font=\\tiny, text=gris, anchor=south {'west' if L == 'ar' else 'east'}] at ({0 if L == 'ar' else width},{height+5}) {{\\RTLt{{\\Techlog}}}};")
        s.append("\\end{tikzpicture}}\\end{center}")
        if caption:
            s.append("\\centerline{\\scriptsize\\color{gris}" + _lab(caption, L) + "}")
        return "\n".join(s)
    return f


def curve(series, xlabel, ylabel, xmax, ymax, xticks=(), yticks=(), height=28, width=96,
          marks=True, notes=()):
    """Courbe(s). series : liste de (légende T ou str, [(x, y), ...], couleur).
    notes : liste de (x, y, texte T/str) placés sur le graphique.
    Les axes restent de gauche à droite (convention mathématique), même en arabe."""
    def f(L):
        sx, sy = width / xmax, height / ymax
        s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]",
             f"\\draw[gris!25] (0,0) grid[xstep={width/ max(1, len(xticks) or 4):.2f}, ystep={height/ max(1, len(yticks) or 4):.2f}] ({width},{height});",
             f"\\draw[-{{Stealth[length=2mm]}}, gris, thick] (0,0) -- ({width+5},0);",
             f"\\draw[-{{Stealth[length=2mm]}}, gris, thick] (0,0) -- (0,{height+5});",
             f"\\node[font=\\scriptsize, text=gris, anchor=west] at ({width+6},0) {{{_lab(xlabel, L)}}};",
             f"\\node[font=\\scriptsize, text=gris, anchor=south west] at (1,{height+5}) {{{_lab(ylabel, L)}}};"]
        for t in xticks:
            s.append(f"\\draw[gris] ({t*sx:.2f},0) -- ++(0,-1); \\node[font=\\tiny, text=gris, anchor=north] at ({t*sx:.2f},-1) {{\\LTRv{{{t}}}}};")
        for t in yticks:
            s.append(f"\\draw[gris] (0,{t*sy:.2f}) -- ++(-1,0); \\node[font=\\tiny, text=gris, anchor=east] at (-1,{t*sy:.2f}) {{\\LTRv{{{t}}}}};")
        for k, (leg, pts, col) in enumerate(series):
            path = " -- ".join(f"({x*sx:.2f},{min(y, ymax*1.05)*sy:.2f})" for x, y in pts)
            s.append(f"\\draw[{col}, very thick, line join=round] {path};")
            if marks:
                for x, y in pts:
                    if y <= ymax * 1.05:
                        s.append(f"\\fill[{col}] ({x*sx:.2f},{y*sy:.2f}) circle (0.9);")
            s.append(f"\\fill[{col}] ({width+9},{height-4-k*6}) rectangle ++(4,2);")
            s.append(f"\\node[font=\\scriptsize, anchor=west, text=encre] at ({width+14},{height-3-k*6}) {{{_lab(leg, L)}}};")
        for x, y, t in notes:
            s.append(f"\\node[font=\\scriptsize\\bfseries, text=encre, fill=white, fill opacity=0.8, text opacity=1, inner sep=1pt] at ({x*sx:.2f},{y*sy:.2f}) {{{_lab(t, L)}}};")
        s.append("\\end{tikzpicture}}\\end{center}")
        return "\n".join(s)
    return f


def timeline(rows, ncycles, cell=11, labels_w=34, hl=None):
    """Chronogramme (pipeline). rows : liste de (étiquette str/T, début (1..), [étages]).
    Exemple : ("mov rax, [rdi]", 1, ["IF","ID","EX","MEM","WB"]). Un étage "--" = bulle.
    hl : numéro de cycle à surligner. Toujours de gauche à droite (le temps avance à droite)."""
    stc = {"IF": "prune", "ID": "rose", "EX": "menthe", "MEM": "corail", "WB": "soleil", "--": "gris"}

    def f(L):
        s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
        for c in range(1, ncycles + 1):
            x = labels_w + (c - 1) * cell
            if hl == c:
                s.append(f"\\fill[soleil!20] ({x},{3}) rectangle ({x+cell},{-len(rows)*7-1});")
            s.append(f"\\node[font=\\tiny, text=gris] at ({x+cell/2},5) {{\\LTRv{{c{c}}}}};")
        for r, (lab, start, stages) in enumerate(rows):
            y = -r * 7
            s.append(f"\\node[font=\\scriptsize\\ttfamily, anchor=east] at ({labels_w-1},{y-2.5}) {{\\LTRv{{{esc(tx(lab, L))}}}}};")
            for k, st in enumerate(stages):
                x = labels_w + (start - 1 + k) * cell
                c = stc.get(st, "prune")
                s.append(f"\\fill[{c}!25, draw={c}, rounded corners=1pt] ({x+0.4},{y}) rectangle ({x+cell-0.4},{y-5});")
                s.append(f"\\node[font=\\tiny\\bfseries] at ({x+cell/2},{y-2.5}) {{\\LTRv{{{esc(st)}}}}};")
        s.append("\\end{tikzpicture}}\\end{center}")
        return "\n".join(s)
    return f


def logos(items):
    """Rangée de logos : items = [(fichier, nom), ...]."""
    def f(L):
        n = len(items)
        sp = min(40, 147 / n)
        s = ["\\vspace{4mm}\\begin{center}\\begin{tikzpicture}[x=1mm,y=1mm]"]
        for i, (fic, nom) in enumerate(items):
            x = i * sp
            s.append(f"\\node[draw=prune!20, fill=white, rounded corners=3mm, minimum width={sp-3}mm, minimum height=30mm] at ({x},0) {{}};")
            s.append(f"\\node at ({x},4) {{\\includegraphics[height=16mm, width={sp-8}mm, keepaspectratio]{{{fic}}}}};")
            s.append(f"\\node[font=\\{'small' if n < 6 else 'footnotesize'}\\bfseries] at ({x},-10) {{\\LTRv{{{esc(tx(nom, L))}}}}};")
        s.append("\\end{tikzpicture}\\end{center}")
        return "\n".join(s)
    return f


def two_panels(left, right, note=None):
    """Deux panneaux côte à côte, montrés l'un après l'autre (clic 1 : gauche, clic 2 : droite,
    clic 3 : « à retenir »). Panneau = dict(title=T, col=couleur, screen=("dark"|"light", [lignes]),
    rows=[(question T, réponse T, couleur)], logos=[(clé, nom)]). En arabe, le panneau « left »
    est placé à droite (sens de lecture)."""
    def f(L):
        W, G, H = 69, 6, 38
        s = ["\\begin{center}" + AIR + "\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]",
             f"\\useasboundingbox (0,1) rectangle ({2 * W + G},{-H - 1});"]
        for k, pan in enumerate((left, right)):
            x0 = k * (W + G)
            if L == "ar":
                x0 = (1 - k) * (W + G)
            col, ov = pan["col"], f"visible on=<{k + 1}->"
            s.append(f"\\begin{{scope}}[{ov}]")
            s.append(f"\\draw[{col}, fill={col}!6, line width=1pt, rounded corners=2.5mm] ({x0},0) rectangle ({x0 + W},{-H});")
            s.append(f"\\fill[{col}, rounded corners=2.5mm] ({x0},0) rectangle ({x0 + W},-6.5);")
            s.append(f"\\fill[{col}] ({x0},-3.5) rectangle ({x0 + W},-6.5);")
            s.append(f"\\node[text=white, font=\\normalsize\\bfseries] at ({x0 + W / 2},-3.25) {{\\RTLt{{{md(tx(pan['title'], L), L)}}}}};")
            kind, lines = pan["screen"]
            lines = [tx(l, L) for l in lines]
            if kind == "dark":
                s.append(f"\\draw[encre, fill=encre, rounded corners=1.2mm] ({x0 + 8},-8.5) rectangle ({x0 + W - 8},-18);")
                s.append(f"\\node[text=white, font=\\normalsize\\ttfamily\\bfseries] at ({x0 + W / 2},-13.25) {{\\LTRt{{{esc(lines[0])}}}}};")
            else:
                s.append(f"\\draw[gris!60, fill=white, rounded corners=1.2mm] ({x0 + 8},-8.5) rectangle ({x0 + W - 8},-18);")
                body = "\\\\".join("\\LTRt{" + esc(l) + "}" for l in lines)
                s.append(f"\\node[text=encre, font=\\footnotesize\\ttfamily, align=left] at ({x0 + W / 2},-13.25) {{\\LTRt{{\\begin{{tabular}}{{@{{}}l@{{}}}}{body}\\end{{tabular}}}}}};")
            for r, (q, a, pc) in enumerate(pan["rows"]):
                y = -22.3 - r * 6.2
                qx, ax = (x0 + W - 4, x0 + 10) if L == "ar" else (x0 + 4, x0 + W - 10)
                anc = "east" if L == "ar" else "west"
                s.append(f"\\node[anchor={anc}, font=\\small, text=encre] at ({qx},{y}) {{\\RTLt{{{md(tx(q, L), L)}}}}};")
                s.append(f"\\node[fill={pc}, text=white, font=\\footnotesize\\bfseries, rounded corners=2mm, minimum width=13mm, minimum height=5mm, inner sep=0.8mm] at ({ax},{y}) {{\\RTLt{{{md(tx(a, L), L)}}}}};")
            lg = ",\\ ".join(f"\\lgo{{{key}}}\\,{md(nom, L)}" for key, nom in pan["logos"])
            s.append(f"\\node[font=\\small] at ({x0 + W / 2},{-H + 4.2}) {{\\LTRt{{{lg}}}}};")
            s.append("\\end{scope}")
        s.append("\\end{tikzpicture}}}\\end{center}")
        if note:
            s.append(retenir(note, L, 3))
        return "\n".join(s)
    return f


def compat_flow(boxes, arrow, soft, strict, back, note=None):
    """Compatibilité des licences, annotée et animée. boxes = [(nom, sous-titre T, couleur)] (3) ;
    arrow : étiquette des flèches ; soft/strict : bouts de la flèche dégradée ; back : flèche
    inverse barrée. Clics : 1 boîtes, 2 flèches, 3 dégradé, 4 sens interdit, 5 à retenir.
    En arabe, le flux va de droite à gauche."""
    def f(L):
        X = (lambda x: 144 - x) if L == "ar" else (lambda x: x)
        cx, bw = [16, 72, 128], 30
        t = lambda v: md(tx(v, L), L)
        s = ["\\vspace{-5mm}\\begin{center}" + AIR + "\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]",
             "\\useasboundingbox (0,22) rectangle (144,-21);"]
        for (nom, sub, col), c in zip(boxes, cx):
            s.append(f"\\node[visible on=<1->, draw={col}, fill={col}!12, line width=1.1pt, rounded corners=2mm, minimum width={bw}mm, "
                     f"minimum height=10mm, font=\\normalsize\\bfseries, text=encre] at ({X(c)},0) {{\\LTRt{{{esc(tx(nom, L))}}}}};")
            s.append(f"\\node[visible on=<1->, font=\\footnotesize, text=gris, text width=40mm, align=flush center, anchor=north] at ({X(c)},-6) {{\\RTLt{{{t(sub)}}}}};")
        for a, b in ((0, 1), (1, 2)):
            x1, x2 = cx[a] + bw / 2 + 1.2, cx[b] - bw / 2 - 1.2
            s.append(f"\\draw[visible on=<2->, menthe!80!black, line width=1.6pt, -{{Stealth[length=2.6mm]}}] ({X(x1)},0) -- ({X(x2)},0);")
            s.append(f"\\node[visible on=<2->, font=\\footnotesize\\bfseries, text=menthe!70!black, text width=24mm, align=flush center, anchor=south] "
                     f"at ({X((x1 + x2) / 2)},0.8) {{\\RTLt{{{t(arrow)}}}}};")
        lc, rc = ("corail", "menthe") if L == "ar" else ("menthe", "corail")
        x0, x1, tip = X(34), X(106), X(111)
        s.append(f"\\shade[visible on=<3->, left color={lc}, right color={rc}] ({min(x0, x1)},-16.6) rectangle ({max(x0, x1)},-18.6);")
        s.append(f"\\fill[visible on=<3->, corail] ({x1},-14.8) -- ({tip},-17.6) -- ({x1},-20.4) -- cycle;")
        s.append(f"\\node[visible on=<3->, font=\\footnotesize\\bfseries, text=menthe!70!black, anchor={'west' if L == 'ar' else 'east'}] at ({X(32.5)},-17.6) {{\\RTLt{{{t(soft)}}}}};")
        s.append(f"\\node[visible on=<3->, font=\\footnotesize\\bfseries, text=corail, anchor={'east' if L == 'ar' else 'west'}] at ({X(112.5)},-17.6) {{\\RTLt{{{t(strict)}}}}};")
        s.append(f"\\draw[visible on=<4->, corail, line width=1.2pt, dashed, -{{Stealth[length=2.6mm]}}] ({X(128)},5.5) .. controls ({X(104)},17) and ({X(40)},17) .. ({X(16)},5.5);")
        s.append("\\begin{scope}[visible on=<4->]\\draw[corail, line width=2pt, line cap=round] (69,11) -- (75,17); \\draw[corail, line width=2pt, line cap=round] (69,17) -- (75,11);\\end{scope}")
        s.append(f"\\node[visible on=<4->, font=\\footnotesize\\bfseries, text=corail, anchor=south, fill=white, rounded corners=1mm, inner sep=0.8mm] at (72,17.8) {{\\RTLt{{{t(back)}}}}};")
        s.append("\\end{tikzpicture}}}\\end{center}")
        if note:
            s.append(retenir(note, L, 5))
        return "\n".join(s)
    return f


def raw(latex):
    return lambda L: latex


# ------------------------------------------------------------------
# Outils texte
# ------------------------------------------------------------------
def tx(v, L):
    return v[L] if isinstance(v, dict) else v


ESC = {"\\": r"\textbackslash{}", "{": r"\{", "}": r"\}", "$": r"\$", "&": r"\&",
       "#": r"\#", "^": r"\^{}", "_": r"\_", "%": r"\%", "~": r"\textasciitilde{}",
       " ": "~", "'": r"\textquotesingle{}", '"': r"\textquotedbl{}", "-": "-{}",
       "<": r"\textless{}", ">": r"\textgreater{}"}


def esc(s):
    return "".join(ESC.get(c, c) for c in str(s))


BRAND = {n: k for k, ns in {
    "firefox": ["Firefox"], "vlc": ["VLC"], "moodle": ["Moodle"], "libreoffice": ["LibreOffice"],
    "writer": ["Writer"], "calc": ["Calc"], "impress": ["Impress"], "gimp": ["GIMP"], "inkscape": ["Inkscape"],
    "ubuntu": ["Ubuntu", "Edubuntu"], "mint": ["Linux Mint"], "debian": ["Debian Edu", "Debian"],
    "arch": ["Arch Linux"], "lubuntu": ["Lubuntu"], "xubuntu": ["Xubuntu"], "git": ["Git"], "github": ["GitHub"],
    "wordpress": ["WordPress"], "joomla": ["Joomla"], "drupal": ["Drupal"], "mysql": ["MySQL"],
    "mariadb": ["MariaDB"], "postgresql": ["PostgreSQL"], "android": ["Android"], "gnu": ["GNU"],
    "krita": ["Krita"], "kdenlive": ["Kdenlive"], "obs": ["OBS Studio"], "vscodium": ["VSCodium"],
    "eclipse": ["Eclipse"], "chromium": ["Chromium"], "blender": ["Blender"], "react": ["React"],
    "signal": ["Signal"], "wikipedia": ["Wikipédia", "Wikipedia"], "linux": ["Linux"], "windows": ["Windows"],
    "office": ["Microsoft Office", "Office"], "word": ["Word"], "excel": ["Excel"], "powerpoint": ["PowerPoint"],
    "photoshop": ["Photoshop"], "facebook": ["Facebook"], "whatsapp": ["WhatsApp"], "telegram": ["Telegram"],
    "tiktok": ["TikTok"], "instagram": ["Instagram"], "chatgpt": ["ChatGPT"], "youtube": ["YouTube"], "discord": ["Discord"],
    "canva": ["Canva"], "steam": ["Steam Deck", "Steam"], "deepseek": ["DeepSeek R1", "DeepSeek"], "capcut": ["CapCut"],
    "redhat": ["Red Hat"], "gitlab": ["GitLab"]}.items() for n in ns}
BRAND = {n: k for n, k in BRAND.items() if k in {"windows", "linux", "ubuntu", "debian", "redhat", "git", "github",
                                                  "whatsapp", "android", "tiktok", "chatgpt", "gitlab"}}
BRAND.update({"Wireshark": "wireshark", "WireGuard": "wireguard"})
BRAND.update({"Cisco": "cisco", "Packet Tracer": "cisco", "Python": "python", "nginx": "nginx", "Ansible": "ansible",
              "PowerShell": "powershell", "Active Directory": "microsoft", "Zabbix": "zabbix", "VirtualBox": "virtualbox",
              "Docker": "docker", "Grafana": "grafana", "Azure": "azure", "AWS": "aws", "macOS": "apple"})
BRAND_ON = [True]
# Logos officiels (../logos) : collés au nom, à la première mention dans la diapositive
LOGO = {k: k for k in ("cisco", "python", "ansible", "powershell", "microsoft", "virtualbox", "grafana", "azure", "aws",
                       "apple", "windows", "git", "github", "tiktok", "wireshark", "wireguard", "ubuntu", "debian")} | {"linux": "tux"}
MOT_LOGO = {"wireguard", "nginx", "docker", "zabbix"}      # le logo est déjà le nom écrit : il remplace le mot
VU = {}                                       # marque -> texte où son logo est déjà posé


def marque(n, texte):
    k = BRAND[n]
    nom = f"\\sw{{{k}}}{{{n}}}"
    if VU.setdefault(k, texte) != texte:
        return nom
    if k in MOT_LOGO:
        return f"\\lgm{{{k}}}"
    return f"\\mbox{{\\lgo{{{LOGO[k]}}}\\hspace{{0.25em}}{nom}}}" if k in LOGO else nom


def md(s, L):
    """`code` -> \\py{}, **gras** -> \\kalima{}, [[logo]] -> \\lgo{logo},
    nom de logiciel -> sa couleur officielle (\\sw)."""
    out = []
    if L == "ar":   # « RDI = `1000h` » : tout dans la même boîte de code
        s = re.sub(r"([A-Za-z_][A-Za-z0-9_]*)\s*=\s*`([^`]*)`", r"`\1 = \2`", s)
    for i, part in enumerate(re.split(r"`([^`]*)`", s)):
        if i % 2:
            out.append("\\py{" + esc(part) + "}")
        else:
            if L == "ar":
                part = voyelles(part)
            if L == "fr":   # IPv6 : pas d'espace français devant « : »
                part = re.sub(r"(?<![\\\w:])(?:[0-9a-f]{0,4}:){2,}[0-9a-f]{0,4}(?:/\d+)?(?!\w)", lambda m: "{\\XeTeXinterchartokenstate=0 " + m.group(0) + "}", part)
            part = re.sub(r"\*\*(.+?)\*\*", r"\\kalima{\1}", part)
            keep = []

            def _keep(tex):   # morceau protégé : remis tel quel à la fin (pas de \\LR ajouté)
                keep.append(tex)
                return "\ue000" + chr(0xE100 + len(keep) - 1)
            # logo collé à son nom : le logo et le nom forment un seul bloc insécable
            part = re.sub(r"\[\[([a-z]+)\]\] ?", lambda m: _keep(f"\\lgo{{{m.group(1)}}}~"), part)
            if L == "ar":
                part = part.replace(", ", "، ")   # virgule arabe
                # IPv6, « /24 = 255.255.255.0 », « /26 », « 10.0.0.0 - 10.255.255.255 » : un seul bloc latin
                part = re.sub(r"(?<![\\A-Za-z0-9.:/])(?:Wi-Fi \d[A-Z]?|\d+(?:\.\d+)? (?:GHz|Gbit/s)|[A-Z][A-Za-z]*\d* \([A-Za-z]+\)|(?:[0-9a-f]{0,4}:){2,}[0-9a-f]{0,4}(?:/\d+)?|/\d+ = \d+(?:\.\d+){3}|/\d+|\d+(?:\.\d+){3} - \d+(?:\.\d+){3})(?![A-Za-z0-9])", lambda m: _keep("\\LTRv{" + m.group(0) + "}"), part)
                # « v2.0 », « 802.1Q », « Network+ » : un seul bloc latin
                part = re.sub(r"(?<![\\A-Za-z0-9.\-/])(?:[A-Za-z][A-Za-z0-9-]* )*(?:[A-Za-z]+\d+(?:\.\d+)+|\d+(?:\.\d+)+[A-Za-z]+|[A-Za-z]+\+(?![\w ]))(?![A-Za-z0-9])", lambda m: _keep("\\LTRv{" + m.group(0) + "}"), part)
                part = part.replace("←", _keep("\\ensuremath{\\leftarrow}"))   # flèche absente de la police arabe
                part = re.sub(r"(?<![\\A-Za-z0-9.\-])\d+[A-Za-z]+(?![A-Za-z0-9])", lambda m: _keep("\\LTRv{" + m.group(0) + "}"), part)   # « 2FA »
                part = re.sub(r"(?<![\\A-Za-z])Apache \d+\.\d+", lambda m: _keep("\\LTRv{" + m.group(0) + "}"), part)
                # « 18-07 », « 21/12/2026 », « 13,125 » : un seul bloc (sinon « 07-18 »)
                part = re.sub(r"(?<![\\A-Za-z0-9.\-])\d+(?:[-/.,:]\d+)+(?![A-Za-z0-9])",
                              lambda m: _keep("\\LTRv{" + m.group(0) + "}"), part)
                # une suite de mots latins (« GNU/Linux », « GPL v3 », « MIT / BSD ») : UNE seule boîte LTR,
                # sinon l'arabe inverse l'ordre des morceaux
                def _run(m):
                    t = m.group(0)
                    if BRAND_ON[0] and BRAND:
                        al = "|".join(re.escape(n) for n in sorted(BRAND, key=len, reverse=True))
                        t = re.sub(r"(?<![A-Za-z])(" + al + r")(?![A-Za-z])", lambda q: marque(q.group(1), s), t)
                    return _keep("\\LTRv{" + t + "}")
                tok = r"[A-Za-z0-9]+(?:[.\-][A-Za-z0-9]+)*"
                part = re.sub(r"(?<![\\A-Za-z0-9.\-])" + tok + r"(?:(?: *[/+=] *| +)" + tok + r")+(?![A-Za-z0-9])", _run, part)
            if BRAND_ON[0] and BRAND:
                alt = "|".join(re.escape(n) for n in sorted(BRAND, key=len, reverse=True))
                sw = lambda n: _keep(marque(n, s))
                part = re.sub(r"\\kalima\{(" + alt + r")\}", lambda m: sw(m.group(1)), part)
                part = re.sub(r"(?<![\\A-Za-z{/.\-])(" + alt + r")(?![A-Za-zéèà\-}])", lambda m: sw(m.group(1)), part)
            if L == "ar":
                # 1) une formule entière (« 300 - 256 = 44 ») va dans UNE seule boîte LTR,
                #    sinon ses morceaux s'affichent dans l'ordre inverse
                part = re.sub(r"\\(?:LR|textenglish)\{([^{}]*)\}", r"\1", part)
                def _f(m):
                    t, tail = m.group(0), ""
                    while t and t[-1] in ".:":      # le point final reste dans la phrase
                        t, tail = t[:-1], t[-1] + tail
                    head = ""
                    # une parenthèse ouvrante/fermante sans sa paire reste dans la phrase arabe :
                    # « (Wi-Fi الإقامة) » ne doit pas donner une boîte latine « (Wi-Fi »
                    while t.startswith("(") and t.count("(") > t.count(")"):
                        t, head = t[1:], head + "("
                    while t.endswith(")") and t.count(")") > t.count("("):
                        t, tail = t[:-1], ")" + tail
                    keep.append("\\LTRv{" + t.replace("%", "\\%").replace("&", "\\&").replace("#", "\\#") + "}")
                    return head + "\ue000" + chr(0xE100 + len(keep) - 1) + tail
                part = re.sub(r"[A-Za-z0-9_.()\[\]^]+(?:\s*[=+\-×*/<>≈:]\s*[A-Za-z0-9_.()\[\]^]+)*\s*[=+\-×*/<>≈]\s*[A-Za-z0-9_.()\[\]^]+(?:\s*[=+\-×*/<>≈]\s*[A-Za-z0-9_.()\[\]^]+)*(?:\s[A-Za-zµ]{1,3}\b)?", _f, part)
                part = re.sub(r"(?<![A-Za-z0-9\ue000-\ue1ff])[x×÷]\s?\d+(?:\.\d+)?", _f, part)   # « x 10 », « ÷ 2 »
                # en arabe, un mot latin ou un nombre doit être dans une boîte LTR,
                # sinon la ponctuation qui le suit se place du mauvais côté
                part = re.sub(r"(?<![\\A-Za-z0-9_.{])(\d+\.\d+)(?![\w}])", r"\\textenglish{\1}", part)
                part = re.sub(r"(?<![\\A-Za-z0-9_.{/-])(\d+(?:/\d+)?)(?![\w}/]|\.\d)", r"\\LR{\1}", part)
                part = re.sub(r"(?<![\\A-Za-z])([A-Za-z][A-Za-z0-9-]*)", lambda m: m.group(1) if m.group(1) in ("LR", "RL") else "\\LR{" + m.group(1) + "}", part)
            part = part.replace("%", "\\%").replace("&", "\\&").replace("#", "\\#")
            part = re.sub("\ue000(.)", lambda m: keep[ord(m.group(1)) - 0xE100], part)
            out.append(part)
    return "".join(out)


# Coloration : assembleur x86 (syntaxe Intel) et C
ASM_KW = {"mov", "movzx", "movsx", "lea", "xchg", "push", "pop", "pushf", "popf", "add", "adc",
          "sub", "sbb", "inc", "dec", "neg", "mul", "imul", "div", "idiv", "cmp", "and", "or",
          "xor", "not", "test", "shl", "shr", "sal", "sar", "rol", "ror", "jmp", "je", "jne",
          "jz", "jnz", "jg", "jge", "jl", "jle", "ja", "jae", "jb", "jbe", "jc", "jnc", "loop",
          "call", "ret", "int", "iret", "in", "out", "nop", "hlt", "cli", "sti", "cld", "std",
          "rep", "movsb", "stosb", "lodsb", "cbw", "cwd", "cqo", "movups", "movaps", "addps",
          "mulps", "vmovups", "vaddps", "vzeroupper", "syscall", "movabs"}
ASM_DIR = {"proc", "endp", "end", "db", "dw", "dd", "dq", "offset", "ptr", "byte", "word",
           "dword", "qword", "model", "stack", "data", "code", "small", "globl", "intel_syntax",
           "noprefix", "equ", "org"}
REGS = {r for b in ("a", "b", "c", "d") for r in (b + "x", b + "h", b + "l", "e" + b + "x", "r" + b + "x")}
REGS |= {"si", "di", "sp", "bp", "ip", "esi", "edi", "esp", "ebp", "eip", "rsi", "rdi", "rsp",
         "rbp", "rip", "cs", "ds", "ss", "es", "fs", "gs", "flags", "eflags", "rflags"}
REGS |= {f"r{i}{s}" for i in range(8, 16) for s in ("", "d", "w", "b")}
REGS |= {f"xmm{i}" for i in range(16)} | {f"ymm{i}" for i in range(16)}
C_KW = {"int", "long", "char", "float", "double", "void", "return", "if", "else", "for",
        "while", "static", "const", "unsigned", "struct", "sizeof", "include", "define"}
C_BUILTIN = {"printf", "main", "NULL", "pthread_create", "pthread_join", "pthread_t", "clock",
             "clock_t", "CLOCKS_PER_SEC", "stdio", "h", "pthread", "time"}
TOKEN_ASM = re.compile(r"""(?P<com>[;#].*)|(?P<str>('[^']*'|"[^"]*"))|(?P<num>\b(0x[0-9A-Fa-f]+|[0-9][0-9A-Fa-f]*h|\d+)\b)|(?P<id>\.?[A-Za-z_@]\w*)|(?P<sp>\s+)|(?P<op>.)""")
TOKEN_C = re.compile(r"""(?P<com>//.*|/\*.*?\*/)|(?P<str>("[^"]*"|'[^']*'))|(?P<num>\b\d+(\.\d+)?[fL]?\b)|(?P<id>[A-Za-z_]\w*)|(?P<pre>\#\w+)|(?P<sp>\s+)|(?P<op>.)""")


SH_CMD = {"sudo", "apt", "ls", "cd", "pwd", "mkdir", "cp", "mv", "rm", "cat", "man", "git", "soffice",
          "ip", "ping", "ss", "dig", "nmcli", "tracepath", "traceroute", "tcpdump", "ssh", "scp", "sftp", "systemctl", "journalctl", "docker", "ansible", "ipconfig", "nslookup", "tracert", "netsh", "chmod", "whoami", "uname", "df", "free", "nano", "echo", "touch", "flatpak", "snap"}
SQL_KW = {"CREATE", "TABLE", "INT", "PRIMARY", "KEY", "VARCHAR", "DECIMAL", "INSERT", "INTO", "VALUES",
          "SELECT", "FROM", "WHERE", "AND", "OR", "ORDER", "BY", "UPDATE", "SET", "DELETE"}
TOKEN_SH = re.compile(r"""(?P<com>\#.*)|(?P<str>("[^"]*"|'[^']*'))|(?P<opt>(?<!\S)--?[A-Za-z][\w-]*)|(?P<id>[A-Za-z_][\w.]*)|(?P<sp>\s+)|(?P<op>.)""")
TOKEN_SQL = re.compile(r"""(?P<com>--.*)|(?P<str>'[^']*')|(?P<num>\b\d+(\.\d+)?\b)|(?P<id>[A-Za-z_]\w*)|(?P<sp>\s+)|(?P<op>.)""")


def hl_sh(line, sql=False):
    out = []
    for m in (TOKEN_SQL if sql else TOKEN_SH).finditer(line):
        t, g = m.group(0), m.groupdict()
        if g.get("com"):
            out.append("{\\color{gris}\\itshape " + esc(t) + "}")
        elif g.get("str"):
            out.append("{\\color{menthe!80!black}" + esc(t) + "}")
        elif g.get("opt") or g.get("num"):
            out.append("{\\color{rose!85!black}" + esc(t) + "}")
        elif g.get("id") and ((t.upper() in SQL_KW) if sql else (t in SH_CMD)):
            out.append("{\\color{prune}\\bfseries " + esc(t) + "}")
        else:
            out.append(esc(t))
    return "".join(out) or "~"


PY_KW = {"import", "from", "for", "in", "if", "else", "def", "return", "with", "as", "print", "open", "not", "and", "while"}
TOKEN_PY = re.compile(r"""(?P<com>\#.*)|(?P<str>f?("[^"]*"|'[^']*'))|(?P<id>[A-Za-z_]\w*)|(?P<sp>\s+)|(?P<op>.)""")
c_ = lambda col, t: "{\\color{" + col + "}" + esc(t) + "}"


def hl_net(line, mode):
    """Cisco IOS : invite grise, 1er mot en gras, « ! » = commentaire. Python, YAML : simple."""
    if mode == "ios":
        if line.lstrip().startswith("!"):
            return c_("gris", line)
        m = re.match(r"(\S*[#>]\s?)?(\s*)(\S*)(.*)", line)
        com = m.group(4).split("  ! ")
        return (c_("gris", m.group(1) or "") + esc(m.group(2)) + "{\\color{prune}\\bfseries " + esc(m.group(3)) + "}" + esc(com[0])
                + (c_("gris", "  ! " + com[1]) if len(com) > 1 else ""))
    if mode == "yaml":
        m = re.match(r"(\s*(?:- )?)([\w.]+:)?(.*)", line)
        return esc(m.group(1)) + (("{\\color{prune}\\bfseries " + esc(m.group(2)) + "}") if m.group(2) else "") + c_("menthe!80!black" if m.group(2) else "encre", m.group(3))
    out = []
    for m in TOKEN_PY.finditer(line):
        t, g = m.group(0), m.groupdict()
        out.append(c_("gris", t) if g["com"] else c_("menthe!80!black", t) if g["str"] else
                   "{\\color{prune}\\bfseries " + esc(t) + "}" if g["id"] and t in PY_KW else esc(t))
    return "".join(out)


def hl(line, mode="asm"):
    if mode in ("ios", "py", "yaml"):
        return hl_net(line, mode) or "~"
    if mode in ("sh", "sql"):
        return hl_sh(line, mode == "sql")
    out = []
    tok = TOKEN_C if mode == "c" else TOKEN_ASM
    for m in tok.finditer(line):
        t = m.group(0)
        g = m.groupdict()
        if g.get("com"):
            out.append("{\\color{gris}\\itshape " + esc(t) + "}")
        elif g.get("str"):
            out.append("{\\color{menthe!80!black}" + esc(t) + "}")
        elif g.get("num"):
            out.append("{\\color{soleil!70!black}" + esc(t) + "}")
        elif g.get("pre"):
            out.append("{\\color{rose!70!black}" + esc(t) + "}")
        elif g.get("id"):
            low = t.lower().lstrip(".")
            if mode == "c":
                if t in C_KW:
                    out.append("{\\color{prune}\\bfseries " + esc(t) + "}")
                elif t in C_BUILTIN:
                    out.append("{\\color{rose!85!black}" + esc(t) + "}")
                else:
                    out.append(esc(t))
            elif low in ASM_KW:
                out.append("{\\color{prune}\\bfseries " + esc(t) + "}")
            elif low in REGS:
                out.append("{\\color{rose!85!black}\\bfseries " + esc(t) + "}")
            elif low in ASM_DIR:
                out.append("{\\color{menthe!70!black}" + esc(t) + "}")
            else:
                out.append(esc(t))
        else:
            out.append(esc(t))
    return "".join(out) or "~"


# ------------------------------------------------------------------
# Dessins : code / mémoire / écran
# ------------------------------------------------------------------
def code_pic(lines, x, y, w, cur=None, done=(), badge="8086"):
    """Panneau de code. (x, y) = coin haut gauche, en mm."""
    n = len(lines)
    longest = max(len(l) for l in lines)
    avail = w - 10
    size = ("\\small" if longest * 1.9 <= avail else
            "\\footnotesize" if longest * 1.6 <= avail else "\\scriptsize")
    lh = 5.4 if n <= 6 else (4.6 if n <= 8 else (4.0 if n <= 10 else 3.6))
    h = n * lh + (9 if n <= 10 else 7)
    s = [f"\\fill[lavande, rounded corners=4pt] ({x},{y}) rectangle ({x+w},{y-h});",
         f"\\node[anchor=north east, fill=prune!15, text=prune, rounded corners=2pt, inner sep=1.6pt, font=\\tiny\\latinsf\\bfseries] at ({x+w-1.5},{y-1.2}) {{{BADGE.get(badge, badge)}}};"]
    for i, l in enumerate(lines, 1):
        yy = y - 5.5 - (i - 0.5) * lh
        if cur == i:
            s.append(f"\\fill[rose!25, rounded corners=2pt] ({x+1.5},{yy-lh/2+0.3}) rectangle ({x+w-1.2},{yy+lh/2-0.3});")
            s.append(f"\\node[text=rose, font=\\large] at ({x-2.8},{yy}) {{\\faArrowRight}};")
        col = "gris!70" if cur != i else "rose"
        s.append(f"\\node[anchor=base east, font=\\tiny\\ttfamily, text={col}] at ({x+6},{yy-1.3}) {{\\LTRv{{{i}}}}};")
        s.append(f"\\node[anchor=base west, font={size}\\ttfamily, text=encre, inner sep=0pt] at ({x+7.5},{yy-1.3}) {{\\LTRv{{\\strut {hl(l, {'C': 'c', 'Terminal': 'sh', 'PowerShell': 'sh', 'Cisco IOS': 'ios', 'Python': 'py', 'YAML': 'yaml'}.get(badge, 'asm'))}}}}};")
    return "\n".join(s), h


BADGE = {k: "\\RTLt{\\normalfont\\bfseries\\tiny\\Tcalc}" for k in ("calc", "CALC")}  # badges traduits

ROWH = 12  # hauteur d'une rangée de boîtes (mm)


def box_w(name, val):
    return max(11, len(str(val)) * 2.05 + 4, len(name) * 1.85 + 4)


def mem_layout(mem, x, w):
    """Positions (cx, rangée) des boîtes : on passe à la ligne si ça déborde."""
    pos, cx, row = [], x + 3, 0
    for name, val in mem:
        bw = box_w(name, val)
        if cx + bw > x + w - 2 and cx > x + 3:
            cx, row = x + 3, row + 1
        pos.append((cx, row, bw))
        cx += bw + 3
    return pos


def mem_rows(mem, x, w):
    pos = mem_layout(mem, x, w)
    return (pos[-1][1] + 1) if pos else 1


def mem_pic(mem, changed, x, y, w, standalone=False):
    """Boîtes-variables. mem : liste (nom, valeur)."""
    s = []
    if standalone:
        s.append("\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]")
    top = y - (3 if standalone else 8)
    cols = ["prune", "rose", "menthe", "soleil"]
    for j, ((name, val), (cx, row, bw)) in enumerate(zip(mem, mem_layout(mem, x, w))):
        cy = top - row * ROWH
        c = cols[j % 4]
        fill = "rose!22" if name in changed else "white"
        lw = "very thick" if name in changed else "thick"
        s.append(f"\\fill[{fill}, draw={c}, {lw}, rounded corners=3pt] ({cx},{cy}) rectangle ++({bw},-7.5);")
        s.append(f"\\node[font=\\ttfamily\\small] at ({cx+bw/2},{cy-3.9}) {{\\LTRv{{{esc(val)}}}}};")
        s.append(f"\\node[fill={c}!30, text=encre, rounded corners=2pt, inner sep=1.4pt, font=\\ttfamily\\scriptsize\\bfseries] at ({cx+bw/2},{cy}) {{\\LTRv{{{esc(name)}}}}};")
    if standalone:
        s.append("\\end{tikzpicture}}")
    return "\n".join(s)


CHW = 1.9  # largeur d'un caractère \\small\\ttfamily (mm)


def screen_pic(out, x, y, w, h):
    """Écran façon terminal Linux : barre de titre avec 3 pastilles, fond prune doux,
    texte crème et curseur menthe. Pas de nom d'utilisateur ni de $."""
    bar = 5.5
    s = [f"\\begin{{scope}}\\clip[rounded corners=4pt] ({x},{y}) rectangle ({x+w},{y-h});",
         f"\\fill[termfond] ({x},{y}) rectangle ({x+w},{y-h});",
         f"\\fill[termbarre] ({x},{y}) rectangle ({x+w},{y-bar});",
         "\\end{scope}",
         f"\\draw[prune!35, rounded corners=4pt] ({x},{y}) rectangle ({x+w},{y-h});"]
    for k, c in enumerate(["corail!75", "soleil", "menthe!80"]):
        s.append(f"\\fill[{c}] ({x+3+k*3.6},{y-bar/2}) circle (1.1);")
    s.append(f"\\node[text=prune!80, font=\\scriptsize\\bfseries] at ({x+w/2+4},{y-bar/2}) {{\\RTLt{{\\Tecran}}}};")
    maxl = max(1, int((h - bar - 2.5) // 3.9))
    shown = out[-maxl:]
    y0 = y - bar - 4.3
    for i, l in enumerate(shown):
        s.append(f"\\node[anchor=base west, text=creme, font=\\small\\ttfamily, inner sep=0pt] at ({x+3},{y0-i*3.9}) {{\\LTRv{{\\strut {esc(l)}}}}};")
    if len(shown) < maxl:          # curseur sur la ligne suivante
        cx, cy = x + 3, y0 - len(shown) * 3.9
    else:                          # plus de place : curseur au bout de la dernière ligne
        cx, cy = x + 3 + len(shown[-1]) * CHW + 0.8, y0 - (len(shown) - 1) * 3.9
    s.append(f"\\fill[menthe!70] ({cx},{cy-0.6}) rectangle ++(1.7,3.2);")
    return "\n".join(s)


def run_frame_pics(sl, L):
    lines = tx(sl["src"], L).strip("\n").split("\n")
    mem, out, pics = {}, [], []
    steps = tx(sl["steps"], L)
    # même taille de panneau pour toutes les étapes : toutes les variables visibles
    cw, W, x0 = 80, 144, 4
    rx = x0 + cw + 4
    sim, rows = {}, 1
    for _, upd, _, _ in steps:
        for v, b in (upd or {}).items():
            if b is None:
                sim.pop(v, None)
            else:
                sim[v] = b
        rows = max(rows, mem_rows(list(sim.items()), rx, W - rx))
    mh = 9 + rows * ROWH
    if rows > 2:
        WARN.append(f"[{L}] trop de variables (plus de 2 rangées) : {tx(sl['title'], L)}")
    if len(lines) > 12 or max(len(l) for l in lines) > 43:
        WARN.append(f"[{L}] code trop long (max 12 lignes de 43 caractères) : {tx(sl['title'], L)}")
    nout = sum(len(o) if isinstance(o, list) else 1 for _, _, o, _ in steps if o)
    for k, (ln, upd, o, note) in enumerate(steps, 1):
        changed = set()
        for a, b in (upd or {}).items():
            if b is None:
                mem.pop(a, None)
            else:
                mem[a] = b
                changed.add(a)
        if o:
            out.extend(o if isinstance(o, list) else [o])
        cp, ch = code_pic(lines, x0, 0, cw, cur=ln, badge=sl.get("badge", "8086"))
        tot = max(ch, 47, mh + 3 + 13 + 3.9 * min(nout, 2))
        if vis(tx(note, L)) > 80:
            WARN.append(f"[{L}] note trop longue : {tx(note, L)}")
        ny = -tot - 1
        # place disponible (mm) : on réduit l'image si elle ne tient pas
        nintro = 1 if sl.get("intro") else 0
        longnote = max(vis(tx(st[3], L)) for st in steps) > 58
        budget = 51 - 6.5 * nintro - (4.5 if longnote else 0)
        k_scale = min(1.0, budget / (tot + 2))
        s = [f"\\scalebox{{{k_scale:.3f}}}{{\\LTRt{{\\begin{{tikzpicture}}[x=1mm,y=1mm]",
             f"\\useasboundingbox (0,1) rectangle ({W},{ny});",
             cp,
             f"\\fill[peche, rounded corners=4pt] ({rx},0) rectangle ({W},{-mh});",
             f"\\node[anchor=north west, text=soleil!70!black, font=\\scriptsize\\bfseries] at ({rx+1},-0.8) {{\\RTLt{{\\Tmemoire}}}};",
             mem_pic(list(mem.items()), changed, rx, 0, W - rx),
             screen_pic(out, rx, -mh - 3, W - rx, tot - mh - 3),
             "\\end{tikzpicture}}}"]
        pics.append(("\n".join(s), md(tx(note, L), L)))
    return pics


# ------------------------------------------------------------------
# Rendu des diapos
# ------------------------------------------------------------------
def check(lines, where):
    if lines and len(lines) > 3:
        raise SystemExit(f"Plus de 3 lignes : {where}")


def vis(s):
    s = nu(s)
    s = re.sub(r"\\[A-Za-z]+\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\[A-Za-z]+", "", s)
    return len(s.replace("*", "").replace("`", ""))


WARN = []


def kid(lines, L, cap=80):
    """Choisit la taille pour que chaque ligne tienne sur une seule ligne."""
    if not lines:
        return ""
    texts = [tx(l, L) for l in lines]
    longest = max(vis(t) for t in texts)
    size = "\\normalsize" if longest <= cap * 0.86 else "\\small"
    if longest > cap:
        WARN.append(f"[{L}] trop long ({longest}>{cap}) : {max(texts, key=vis)}")
    return ("\\begin{kid}" + size + "\n" + "\n".join("\\kl{" + md(t, L) + "}" for t in texts)
            + "\n\\end{kid}\n")


MIND_POS = {2: [(-42, 0), (42, 0)],
            3: [(-42, 11), (42, 11), (0, -19.5)],
            4: [(-42, 12), (42, 12), (42, -12), (-42, -12)],
            5: [(-42, 14.5), (42, 14.5), (42, -9.5), (0, -18), (-42, -9.5)],
            6: [(-42, 17), (42, 17), (42, 0), (42, -17), (-42, -17), (-42, 0)]}
MIND_FULL = {2: [(-49, 0), (49, 0)], 3: [(-49, 12.5), (49, 12.5), (0, -14.5)],
             4: [(-49, 14.5), (49, 14.5), (49, -14.5), (-49, -14.5)]}
MIND_CENTER = {3: 12.5, 5: 6}     # carte avec une branche en bas : le centre monte
PTREE_Y = {2: [13, -13], 3: [18, 0, -18], 4: [21.6, 7.2, -7.2, -21.6]}
RETENIR = T("À retenir", "Remember", "تذكّر")
# Grille des cartes (mm, centre de la carte = 0) : mêmes places et mêmes tailles partout
MAP_Y = 42.75                   # centre de la carte, depuis le haut de la page


def retenir(note, L, k):
    """Bandeau « À retenir » : même taille et même place sur toutes les diapos."""
    if vis(tx(note, L)) > 82:
        WARN.append(f"[{L}] à retenir trop long ({vis(tx(note, L))}) : {tx(note, L)}")
    return f"\\only<{k}->{{\\retenir{{{md(tx(RETENIR, L), L)}}}{{{md(tx(note, L), L)}}}}}"


GUIDE = {"radial": T("Au centre : l'idée. Lis les branches 1, 2, 3…", "In the centre: the idea. Read the branches 1, 2, 3…",
                     "في الوسط: الفكرة. اقرأ الفروع 1، 2، 3…"),
         "tree": T("En haut : l'idée. En dessous : ses parties.", "At the top: the idea. Below: its parts.",
                   "في الأعلى: الفكرة. في الأسفل: أجزاؤها."),
         "ptree": T("À gauche : le départ. Sur chaque flèche : un choix. Au bout : le résultat.",
                    "On the left: the start. On each arrow: a choice. At the end: the result.",
                    "على اليمين: البداية. على كل سهم: اختيار. في النهاية: النتيجة.")}
GUIDE_CHAIN = T("Suis les flèches, de gauche à droite.", "Follow the arrows, from left to right.", "اتبع الأسهم من اليمين إلى اليسار.")


def guide(g, L):
    return "\\guide{" + md(tx(g, L), L) + "}\n" if g else ""


AIR = "{\\renewcommand{\\baselinestretch}{1.3}\\selectfont"   # lignes aérées dans les cartes (fermé par « } »)


def _mt(v, L, pre=""):
    """Texte d'un nœud : « \\n » = retour à la ligne ; chaque ligne garde le sens de la langue.
    pre : réglages de police répétés sur chaque ligne (ex. \\small\\bfseries\\color{rose})."""
    return "\\\\".join("{" + pre + "\\RTLt{" + md(x, L) + "}}" for x in tx(v, L).split("\n"))


def _br(b):
    return b[0], b[1], b[2], (b[3] if len(b) > 3 else None)


def _badge(i, k, name, L):
    return (f"\\node[circle, fill=white, draw=gris!60, text=encre, font=\\tiny\\bfseries, inner sep=0.8pt, overlay, visible on=<{k}->] "
            f"at ({name}.north {'east' if L == 'ar' else 'west'}) {{\\LTRt{{{i + 1}}}}};")


def _centre(sl, L):
    BRAND_ON[0] = False                             # texte blanc sur le violet : pas de couleur de marque
    c = _mt(sl["center"], L)
    BRAND_ON[0] = True
    lg = f"\\includegraphics[height=4.5mm]{{{sl['logo']}}}\\\\[0.5mm]" if sl.get("logo") else ""
    return lg + c


ST = "\\strut "      # toutes les lignes ont la même hauteur


def _mes(bodies, width, start, font):
    """Hauteur commune des cases : la plus grande, au moins `start` mm."""
    return [f"\\global\\caseh={start}mm"] + [f"\\mesure{{{width}mm}}{{{font}{b}}}" for b in bodies]


def mind_radial(sl, L):
    br = sl["branches"]
    n = len(br)
    sx = -1 if L == "ar" else 1                     # en arabe, la lecture commence à droite
    cy = MIND_CENTER.get(n, 0)
    full = n <= 4                                   # 5 ou 6 branches : texte plus petit
    tw, fh, fd, gap = (45, "\\normalsize", "\\small", 0.5) if full else (41, "\\small", "\\footnotesize", 0)
    cf, cs, ct = ("\\normalsize", 28, 24) if full else ("\\small", 21, 18)
    bodies = []
    for b in br:
        head, det, col, lg = _br(b)
        lgo = f"\\lgo{{{lg}}}\\ " if lg else ""
        bodies.append(lgo + _mt(head, L, f"{fh}\\bfseries\\color{{{col}}}{ST}") + (f"\\\\[{gap}mm]{_mt(det, L, fd + ST)}" if det else ""))
    pre = _mes(bodies, tw, 16 if full else 0, fd + " ")
    s = [f"\\node[circle, fill=prune, text=white, font={cf}\\bfseries, minimum size={cs}mm, text width={18 if sl.get('logo') else ct}mm, align=flush center, inner sep=0.5mm, "
         f"drop shadow={{opacity=0.25}}] (c) at (0,{cy}) {{{_centre(sl, L)}}};"]
    for i, b in enumerate(br):
        col = b[2]
        x, y = (MIND_FULL if full else MIND_POS)[n][i]
        x = x if full else (x > 0) * 50 - (x < 0) * 50      # 5 ou 6 branches : toute la largeur aussi
        k = i + 2
        s.append(f"\\node[carte={col}, text width={tw}mm, font={fd}, minimum height=\\caseh+3mm, inner xsep=0.8mm, inner ysep=1mm, alt=<{k}>{{cartenow={col}}}{{}}, visible on=<{k}->] (b{i}) at ({x * sx},{y}) {{{bodies[i]}}};")
        s.append(f"\\draw[{col}, line width=1.5pt, line cap=round, visible on=<{k}->] (c) -- (b{i});")
        s.append(_badge(i, k, f"b{i}", L))
    return pre, s


def mind_tree(sl, L):
    br = sl["branches"]
    n = len(br)
    sx = -1 if L == "ar" else 1
    w = min(56, (144 - 4 * (n - 1)) / n)
    fh, fd = ("\\normalsize", "\\small") if n <= 3 else ("\\small", "\\footnotesize") if n == 4 else ("\\footnotesize", "\\scriptsize")
    dets = [_mt(b[1], L, fd + ST) if b[1] else "" for b in br]
    pre = _mes([d for d in dets if d], round(w - 6, 1), 11, fd + " ")
    s = [f"\\node[fill=prune, text=white, font=\\normalsize\\bfseries, rounded corners=2.5mm, minimum width=60mm, minimum height=11mm, "
         f"text width=54mm, align=flush center, drop shadow={{opacity=0.25}}] (c) at (0,20.5) {{{_centre(sl, L)}}};"]
    for i, b in enumerate(br):
        head, det, col, lg = _br(b)
        x = (i - (n - 1) / 2) * (w + 4) * sx
        k = i + 2
        lgo = f"\\lgo{{{lg}}}\\ " if lg else ""
        s.append(f"\\node[carte={col}, text width={w - 4:.1f}mm, minimum height=9mm, inner ysep=0.5mm, font={fh}\\bfseries, text={col}, "
                 f"alt=<{k}>{{cartenow={col}}}{{}}, visible on=<{k}->] (b{i}) at ({x:.1f},4) {{{lgo}{_mt(head, L, ST)}}};")
        s.append(f"\\draw[{col}, line width=1.3pt, visible on=<{k}->] (c.south) -- ++(0,-3) -| (b{i}.north);")
        s.append(_badge(i, k, f"b{i}", L))
        if det:
            s.append(f"\\node[draw={col}!70, fill=white, line width=0.8pt, rounded corners=2mm, text width={w - 6:.1f}mm, align=flush center, minimum height=\\caseh+3mm, "
                     f"inner xsep=1.8mm, inner ysep=1mm, font={fd}, text=encre, anchor=north, visible on=<{k}->] (d{i}) at ({x:.1f},-5.5) {{{dets[i]}}};")
            s.append(f"\\draw[{col}, line width=1pt, visible on=<{k}->] (b{i}.south) -- (d{i}.north);")
    return pre, s


def mind_ptree(sl, L):
    br = sl["branches"]
    n = len(br)
    ar = L == "ar"
    sx = -1 if ar else 1
    dets = [_mt(b[1], L, "\\small" + ST) for b in br]
    heads = [(f"\\lgo{{{_br(b)[3]}}}\\ " if _br(b)[3] else "") + _mt(b[0], L, f"\\footnotesize\\bfseries\\color{{{b[2]}}}{ST}") for b in br]
    pre = _mes(dets, 48, 10 if n < 4 else 0, "\\small ")
    s = [f"\\node[fill=prune, text=white, font=\\normalsize\\bfseries, rounded corners=2.5mm, minimum height=16mm, text width=27mm, "
         f"align=flush center, drop shadow={{opacity=0.25}}] (c) at ({-56.5 * sx},0) {{{_centre(sl, L)}}};"]
    out, inn = ("west", "east") if ar else ("east", "west")
    for i, b in enumerate(br):
        col, y, k = b[2], PTREE_Y[n][i], i + 2
        s.append(f"\\node[carte={col}, text width=48mm, font=\\small, minimum height=\\caseh+3mm, inner ysep=1mm, "
                 f"alt=<{k}>{{cartenow={col}}}{{}}, visible on=<{k}->] (b{i}) at ({46 * sx},{y}) {{{dets[i]}}};")
        s.append(f"\\node[fill=white, draw={col}, line width=0.8pt, rounded corners=1.5mm, text width=30mm, font=\\footnotesize, align=flush center, minimum height=12mm, inner xsep=1mm, inner ysep=0.5mm, "
                 f"visible on=<{k}->] (h{i}) at ({-6 * sx},{y}) {{{heads[i]}}};")
        s.append(f"\\draw[{col}, line width=1.5pt, line cap=round, visible on=<{k}->] (c.{out}) -- (h{i}.{inn}) (h{i}.{out}) -- (b{i}.{inn});")
        s.append(_badge(i, k, f"b{i}", L))
    return pre, s


def mind_pic(sl, L):
    lay = sl.get("layout", "radial")
    pre, body = {"radial": mind_radial, "tree": mind_tree, "ptree": mind_ptree}[lay](sl, L)
    return ("\\noindent" + AIR + "%\n" + "%\n".join(pre) + "%\n"
            + f"\\LTRt{{\\begin{{tikzpicture}}[remember picture, overlay, x=1mm, y=1mm, shift={{([yshift=-{MAP_Y}mm]current page.north)}}]\n"
            + "\n".join(body) + "\n\\end{tikzpicture}}}\n")


def _overlay(pre, body):
    """Dessin posé sur la grille commune (centre à MAP_Y du haut de la page)."""
    return ("\\noindent" + AIR + "%\n" + "%\n".join(pre) + "%\n"
            + f"\\LTRt{{\\begin{{tikzpicture}}[remember picture, overlay, x=1mm, y=1mm, shift={{([yshift=-{MAP_Y}mm]current page.north)}}]\n"
            + "\n".join(body) + "\n\\end{tikzpicture}}}\n")


def steps_pic(sl, L):
    its, sx = sl["items"], -1 if L == "ar" else 1
    n, gap = len(its), 6
    w = (144 - (n - 1) * gap) / n
    big = n <= 3
    bodies = [_mt(h, L, f"{chr(92)}{'normalsize' if big else 'small'}\\bfseries\\color{{{c}}}") + f"\\\\[1.5mm]{_mt(d, L, chr(92) + ('small ' if big else 'footnotesize '))}"
              for c, h, d in its]
    pre = _mes(bodies, round(w - 4, 1), 26, "\\small ")
    s = []
    for i, (c, _, _) in enumerate(its):
        x, k = ((i - (n - 1) / 2) * (w + gap)) * sx, i + 1
        s.append(f"\\node[carte={c}, text width={w - 4:.1f}mm, minimum height=\\caseh+6mm, alt=<{k}>{{cartenow={c}}}{{}}, visible on=<{k}->] (e{i}) at ({x:.1f},0) {{{bodies[i]}}};")
        s.append(f"\\node[circle, fill={c}, text=white, font=\\footnotesize\\bfseries, inner sep=1.2pt, minimum size=5mm, visible on=<{k}->] at (e{i}.north) {{\\LTRt{{{k}}}}};")
        if i:
            a, b = ("west", "east") if L == "ar" else ("east", "west")
            s.append(f"\\draw[-{{Stealth[length=2.6mm]}}, line width=1.4pt, gris, visible on=<{k}->] (e{i - 1}.{a}) -- (e{i}.{b});")
    return pre, s


def cards_pic(sl, L):
    its, sx = sl["items"], -1 if L == "ar" else 1
    n = len(its)
    per = 2 if n in (2, 4) else 3
    rows, gap = (n + per - 1) // per, 5
    w = (144 - (per - 1) * gap) / per
    bodies = [f"{{\\color{{{c}}}\\{'Large' if rows > 1 else 'Huge'} {ic}}}\\\\[0.5mm]" + _mt(h, L, f"\\small\\bfseries\\color{{{c}}}")
              + f"\\\\{_mt(d, L, chr(92) + ('footnotesize ' if rows > 1 else 'small '))}" for c, ic, h, d in its]
    pre = _mes(bodies, round(w - 4, 1), 22 if rows > 1 else 32, "\\small ")
    s = []
    for i, (c, _, _, _) in enumerate(its):
        r, q = divmod(i, per)
        x = ((q - (min(per, n - r * per) - 1) / 2) * (w + gap)) * sx
        y = 0 if rows == 1 else (14.2 if r == 0 else -14.2)
        k = i + 1
        s.append(f"\\node[carte={c}, text width={w - 4:.1f}mm, inner ysep=0.8mm, minimum height=\\caseh+2mm, alt=<{k}>{{cartenow={c}}}{{}}, visible on=<{k}->] at ({x:.1f},{y}) {{{bodies[i]}}};")
    return pre, s


def render(sl, L):
    BRAND_ON[0] = False                       # titre : rouge, sans logo
    title = md(tx(sl["title"], L), L)
    BRAND_ON[0] = True
    VU.clear()
    k = sl["k"]
    if k == "text":
        check(sl["lines"], title)
        body = kid(sl["lines"], L, 80)
        if sl.get("pic"):
            body += guide(sl.get("guide"), L)
            one = len(sl["lines"]) == 1 and sl["pic"].__qualname__.split(".")[0] in ("chain", "logos")
            gap = 11 if one else -1 if sl.get("pb") else 0 if sl["pic"].__qualname__.startswith("two_panels") else 3 if sl["lines"] else 1
            body += f"\\vspace{{{gap}mm}}\n" + sl["pic"](L) + "\n"
        return f"\\begin{{frame}}[t]{{{title}}}\n{body}\\end{{frame}}\n"
    if k == "code":
        check(sl["lines"], title)
        lines = tx(sl["src"], L).strip("\n").split("\n")
        out = [l for l in tx(sl["out"], L).split("\n")] if sl["out"] else []
        sw = max(34, max((len(l) for l in out), default=0) * CHW + 12) if out else 0   # largeur de l'écran
        fits = lambda w: max(map(len, lines)) * 1.42 <= w - 10
        stack = bool(out) and not fits(140 - sw - 4)          # commande au-dessus, écran en dessous
        cw = 140 if stack or not out else 140 - sw - 4
        if out and max(map(len, out)) > 70:
            WARN.append(f"[{L}] sortie trop large (70 caractères) : {title}")
        if not fits(cw):
            WARN.append(f"[{L}] ligne de code trop longue : {title}")
        cp, ch = code_pic(lines, 4, 0, cw, badge=sl.get("badge", "8086"))
        hs = 12 + 3.9 * (len(out) + 1)
        h = ch + 3 + hs if stack else max(ch, hs) if out else ch
        budget = 64 - 7 * len(sl["lines"])
        k_scale = min(1.0, budget / (h + 2))
        scr = "" if not out else screen_pic(out, 4, -ch - 3, 140, hs) if stack else screen_pic(out, 144 - sw, 0, sw, h)
        pic = (f"\\scalebox{{{k_scale:.3f}}}{{\\LTRt{{\\begin{{tikzpicture}}[x=1mm,y=1mm]" + f"\\useasboundingbox (0,1) rectangle (144,{-h-1});" + cp
               + scr + "\\end{tikzpicture}}}")
        return f"\\begin{{frame}}[t]{{{title}}}\n{kid(sl['lines'], L)}\\vspace{{1mm}}\n\\noindent{pic}\n\\end{{frame}}\n"
    if k == "run":
        intro = [sl["intro"]] if sl.get("intro") else []
        check(intro + ["note"], title)
        pics = run_frame_pics(sl, L)
        n = len(pics)
        parts = [f"\\begin{{frame}}[t]{{{title}}}", kid(intro, L)]
        for i, (p, note) in enumerate(pics, 1):
            parts.append(f"\\only<{i}>{{%\n\\noindent{p}\n\\stepnote{{{i}}}{{{n}}}{{{note}}}}}")
        parts.append("\\end{frame}\n")
        return "\n".join(parts)
    if k in ("steps", "cards"):
        n = len(sl["items"])
        if not 2 <= n <= (5 if k == "steps" else 6):
            raise SystemExit(f"2 à 5/6 éléments : {title}")
        note = retenir(sl["note"], L, n + 1) if sl.get("note") else ""
        return f"\\begin{{frame}}[t]{{{title}}}\n{_overlay(*(steps_pic if k == 'steps' else cards_pic)(sl, L))}{note}\n\\end{{frame}}\n"
    if k == "mind":
        check(sl["lines"], title)
        if sl["lines"]:
            raise SystemExit(f"carte : pas de phrase au-dessus (la mettre dans intro) : {title}")
        n = len(sl["branches"])
        if not 2 <= n <= (6 if sl.get("layout", "radial") == "radial" else 5 if sl["layout"] == "tree" else 4):
            raise SystemExit(f"carte : 2 à 6 branches : {title}")
        note = retenir(sl["note"], L, n + 2) if sl.get("note") else ""
        return f"\\begin{{frame}}[t]{{{title}}}\n{mind_pic(sl, L)}{note}\n\\end{{frame}}\n"
    if k == "comp":
        check(sl["lines"], title)
        check(sl["rows"], title)
        n = len(sl["head"])
        first = 0.26 if n == 3 else 0.22
        rest = (0.94 - first) / (n - 1)
        ws = sl.get("widths") or [first] + [rest] * (n - 1)
        lim = 0.99 - 0.0297 * n   # marges des cellules comprises, le tableau tient dans la page
        ws = [w * min(1, lim / sum(ws)) for w in ws]
        spec = "|" + "|".join(f">{{\\raggedright\\arraybackslash}}m{{{w:.3f}\\textwidth}}"
                              for w in ws) + "|"
        BRAND_ON[0] = False
        head = " & ".join("\\cellcolor{prune}\\textcolor{white}{\\bfseries " + md(tx(h, L), L) + "}"
                          for h in sl["head"])
        BRAND_ON[0] = True
        body = []
        for i, r in enumerate(sl["rows"]):
            cells = ["\\textbf{" + md(tx(r[0], L), L) + "}"] + [md(tx(c, L), L) for c in r[1:]]
            col = "\\rowcolor{lavande}" if i % 2 else ""
            body.append(col + " & ".join(cells) + " \\\\ \\hline")
        tab = ("\\begin{center}\\small\\renewcommand{\\arraystretch}{1.7}\\arrayrulecolor{prune!45}"
               f"\\begin{{tabular}}{{{spec}}}\\hline\n{head} \\\\ \\hline\n" + "\n".join(body)
               + "\n\\end{tabular}\\end{center}")
        return f"\\begin{{frame}}[t]{{{title}}}\n{kid(sl['lines'], L)}{tab}\n\\end{{frame}}\n"
    if k == "banner":
        return ("\\begin{frame}[c]{" + title + "}\n\\centering\n"
                "\\tikz\\node[fill=blush, draw=rose!40, rounded corners=5mm, inner xsep=14mm, inner ysep=7mm, align=flush center]"
                "{\\RTLt{{\\Large\\bfseries\\color{prune}\\Tmodule}}\\\\[2mm]\\RTLt{" + md(tx(sl["sub"], L), L) + "}};\n"
                "\\end{frame}\n")
    if k == "quiz":
        check(sl["lines"], title)
        return (f"\\begin{{frame}}[t]{{{title}}}\n{kid(sl['lines'], L)}"
                f"\\vspace{{{12 if len(sl['lines']) == 1 else 4}mm}}\\pause\n\\reponse{{{md(tx(sl['answer'], L), L)}}}\n\\end{{frame}}\n")
    raise ValueError(k)


DECK = T("Réseaux : prêt pour l'emploi 2027", "Networks: job-ready 2027", "الشبكات: جاهز للعمل 2027")


LEG_T = [T("Étoile", "Star", "النجمة"), T("Arbre", "Tree", "الشجرة"), T("Chemins", "Paths", "المسارات")]
LEG_C = [T("Au centre : l'idée.\nLes branches : ses parties.", "In the centre: the idea.\nThe branches: its parts.", "في الوسط: الفكرة.\nالفروع: أجزاؤها."),
         T("En haut : l'idée.\nEn bas : les sortes.", "At the top: the idea.\nBelow: the kinds.", "في الأعلى: الفكرة.\nفي الأسفل: الأنواع."),
         T("À gauche : le départ.\nSur la flèche : le choix.\nAu bout : le résultat.",
           "On the left: the start.\nOn the arrow: the choice.\nAt the end: the result.",
           "على اليمين: البداية.\nعلى السهم: الاختيار.\nفي النهاية: النتيجة.")]
LEG_K = [T("vert = permis, bien", "green = allowed, good", "الأخضر = مسموح، جيد"),
         T("rouge = interdit, attention", "red = forbidden, careful", "الأحمر = ممنوع، انتبه"),
         T("1, 2, 3 = l'ordre de lecture", "1, 2, 3 = the reading order", "ترتيب القراءة: 1 ثم 2 ثم 3")]


def legend_pic(L):
    """Diapo « Comment lire une carte ? » : les 3 sortes de cartes en miniature + les couleurs."""
    ar = L == "ar"
    X = (lambda x: 132 - x) if ar else (lambda x: x)
    t = lambda v: md(tx(v, L), L)
    box = "draw={c}, fill={c}!10, line width=0.8pt, rounded corners=1.2mm, minimum width={w}mm, minimum height=4.5mm"
    s = ["\\begin{center}" + AIR + "\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]", "\\useasboundingbox (-2,22) rectangle (134,-25.2);"]
    for k, cx in enumerate((20, 66, 112)):
        ov = f"visible on=<{k + 1}->"
        s.append(f"\\begin{{scope}}[{ov}]")
        s.append(f"\\draw[prune!25, fill=white, rounded corners=2.5mm] ({X(cx - 22)},-18) rectangle ({X(cx + 22)},21.5);")
        s.append(f"\\node[font=\\small\\bfseries, text=prune] at ({X(cx)},18) {{\\RTLt{{{t(LEG_T[k])}}}}};")
        if k == 0:
            s.append(f"\\node[circle, fill=prune, minimum size=7mm] (o) at ({X(cx)},8) {{}};")
            for j, (dx, dy, c) in enumerate(((-13, 7, 'rose'), (13, 7, 'menthe'), (13, -3, 'soleil'), (-13, -3, 'corail'))):
                s.append(f"\\node[{box.format(c=c, w=10)}] (s{j}) at ({X(cx + dx)},{8 + dy * 0.8}) {{}};")
                s.append(f"\\draw[{c}, line width=1pt] (o) -- (s{j});")
        elif k == 1:
            s.append(f"\\node[fill=prune, rounded corners=1.2mm, minimum width=16mm, minimum height=5mm] (o) at ({X(cx)},12.5) {{}};")
            for j, (dx, c) in enumerate(((-12, 'rose'), (0, 'menthe'), (12, 'soleil'))):
                s.append(f"\\node[{box.format(c=c, w=9)}] (s{j}) at ({X(cx + dx)},3.5) {{}};")
                s.append(f"\\draw[{c}, line width=1pt] (o.south) -- ++(0,-2) -| (s{j}.north);")
        else:
            s.append(f"\\node[fill=prune, rounded corners=1.2mm, minimum width=8mm, minimum height=6mm] (o) at ({X(cx - 14)},8) {{}};")
            for j, (dy, c) in enumerate(((8, 'menthe'), (-3, 'corail'))):
                s.append(f"\\node[{box.format(c=c, w=12)}] (s{j}) at ({X(cx + 12)},{8 + dy * 0.7}) {{}};")
                s.append(f"\\draw[{c}, line width=1pt] (o) -- node[fill=white, draw={c}, rounded corners=0.8mm, minimum width=6mm, minimum height=2.5mm, inner sep=0pt] {{}} (s{j});")
        cap = "\\\\".join("{\\scriptsize\\RTLt{" + md(x, L) + "}}" for x in tx(LEG_C[k], L).split("\n"))
        s.append(f"\\node[align=flush center, text=encre, text width=42mm] at ({X(cx)},-8.5) {{{cap}}};")
        s.append("\\end{scope}")
    s.append("\\begin{scope}[visible on=<4->]")
    for j, (cx, c) in enumerate(((20, "menthe"), (66, "corail"), (112, "gris"))):
        if c == "gris":
            pill = "\\node[circle, fill=white, draw=gris!60, font=\\tiny\\bfseries, inner sep=0.8pt] at ({x},-23) {{\\LTRt{{1}}}};"
            s.append(pill.format(x=X(cx - 18)))
        else:
            s.append(f"\\fill[{c}, rounded corners=1mm] ({X(cx - 20)},-24.6) rectangle ({X(cx - 15)},-21.4);")
        s.append(f"\\node[font=\\footnotesize, anchor={'east' if ar else 'west'}] at ({X(cx - 13)},-23) {{\\RTLt{{{t(LEG_K[j])}}}}};")
    s.append("\\end{scope}")
    s.append("\\end{tikzpicture}}}\\end{center}")
    return "\n".join(s)


LEGEND = dict(k="text", title=T("Comment lire une carte ?", "How to read a map?", "كيف تقرأ خريطة؟"), icon=None,
              pic=legend_pic, lines=[T("Les diapos utilisent 3 sortes de cartes. Chaque clic ajoute une partie.",
                                      "The slides use 3 kinds of maps. Each click adds one part.",
                                      "الشرائح تستعمل 3 أنواع من الخرائط. كل نقرة تضيف جزءًا.")])


OBJ = T("À la fin de ce module, tu sais...", "At the end of this module, you can...", "في نهاية هذه الوحدة تستطيع...")


# Dessin de la première page : ce qu'Amine a dans la tête
COUV_ICONE = {1: "faNetworkWired", 2: "faPlug", 3: "faSitemap", 4: "faRoute", 5: "faAddressBook", 6: "faWifi",
              7: "faLock", 8: "faServer", 9: "faStethoscope", 10: "faRobot", 11: "faHandshake"}


def perso():
    import art
    return art.person_sprite("soleil", "barbe", "joie", ("bas", "haut"), art_noir(), False)


def art_noir():
    from stories import TEINTE, NOIR
    return TEINTE[NOIR]


def titre_pdf(L, c):
    """Titre du document (onglet du lecteur PDF), dans la langue de la version."""
    return f"{tx(T('Module', 'Module', 'الوحدة'), L)} {c.NUM} - {tx(c.TITLE, L)}".replace(" : ", " - ").replace(": ", " - ")


def nom_pdf(L, c):
    """Nom du fichier PDF, dans la langue de la version : 02_Câbles_et_adresses, 02_الكوابل_والعناوين..."""
    t = re.sub(r"[^\w\s-]", " ", unicodedata.normalize("NFC", tx(c.TITLE, L).replace("'", " ")).replace("\u0651", ""))
    return f"{c.NUM:02d}_" + "_".join(t.split())


def build(L, c):
    BRAND_ON[0] = False                       # couverture : sans logo
    titre, sous = (md(tx(v, L), L) for v in (c.TITLE, c.SUB))
    BRAND_ON[0] = True
    out = ["% Fichier généré par gen.py : modifier content_ch*.py puis relancer ./build.sh",
           "\\documentclass[aspectratio=169,11pt,usepdftitle=false]{beamer}",
           f"\\newcommand{{\\slang}}{{{L}}}",
           "\\input{slides_style}",
           f"\\hypersetup{{pdftitle={{{titre_pdf(L, c)}}}, pdflang={{{L}}}}}",
           "\\begin{document}",
           f"\\renewcommand{{\\couvicone}}{{\\{COUV_ICONE[c.NUM]}}}",
           f"\\renewcommand{{\\couvperso}}{{{perso()}}}",
           f"\\couverture{{\\Tmodule}}{{\\Tchapitre\\ \\LTRv{{{c.NUM}}}}}{{{titre}}}{{{sous}}}",
           render(text(OBJ, c.GOALS), L)]
    from pedagogie import parcours
    out += [render(sl, L) for sl in parcours(c.NUM, c.GOALS, c.SLIDES)] + ["\\end{document}"]
    return "\n".join(out).replace("\uf0aa", "\\faSquare[regular]")   # cases à cocher du bilan


def main():
    """gen.py [ar|en|fr ...] [--only N] : écrit <NN>_<nom>_<langue>.tex et affiche « fichier.tex|nom du PDF »."""
    args = sys.argv[1:]
    only = None
    if "--only" in args:
        i = args.index("--only")
        only = args[i + 1]
        del args[i:i + 2]
    nums = [only] if only else sorted((p.stem[len("content_ch"):] for p in HERE.glob("content_ch*.py")), key=int)
    for L in args or LANGS:
        for n in nums:
            c = importlib.import_module(f"content_ch{n}")
            f = f"{c.NUM:02d}_{c.SLUG}_{L}.tex"
            (HERE / f).write_text(build(L, c), encoding="utf-8")
            print(f"{f}|{nom_pdf(L, c)}.pdf")
    for w in dict.fromkeys(WARN):
        print("ATTENTION", w, file=sys.stderr)


if __name__ == "__main__":
    main()
