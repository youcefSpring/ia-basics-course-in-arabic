#!/usr/bin/env python3
"""Génère slides_ar.tex, slides_fr.tex, slides_en.tex à partir de content_ch*.py.

Chaque diapo a au plus 3 lignes d'explication (vérifié ici).
Les diapos « run » montrent l'exécution pas à pas : ligne en cours,
mémoire (boîtes) et écran.
"""
import importlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
LANGS = ["fr", "en", "ar"]


# ------------------------------------------------------------------
# Constructeurs utilisés par les fichiers de contenu
# ------------------------------------------------------------------
def T(fr, en, ar):
    return {"fr": fr, "en": en, "ar": ar}


def text(title, lines, icon=None, pic=None):
    return dict(k="text", title=title, lines=lines, icon=icon, pic=pic)


def code(title, lines, src, out=""):
    return dict(k="code", title=title, lines=lines, src=src, out=out)


def run(title, src, steps, intro=None):
    """steps : liste de (ligne, {var: valeur ou None}, sortie ajoutée, note)."""
    return dict(k="run", title=title, src=src, steps=steps, intro=intro)


def comp(title, head, rows, lines=None, widths=None):
    """Tableau : head = en-têtes (T), rows = lignes de T (3 au plus). La 1re colonne est en gras."""
    return dict(k="comp", title=title, head=head, rows=rows, lines=lines or [], widths=widths)


def mindmap(title, center, branches, lines=None, note=None, layout="radial"):
    """Carte mentale animée. center : T ; branches : (titre T, détail T ou None, couleur) ;
    layout : radial (2 à 6 branches), tree (2 à 5), ptree (2 à 4 : titre = sur la flèche,
    détail = au bout). note : « À retenir », montrée à la fin. Chaque clic ajoute une branche."""
    return dict(k="mind", title=title, center=center, branches=branches, lines=lines or [], note=note, layout=layout)


def intro(title, defs, idea):
    """Diapo « Avant la carte » : 1 à 3 mots (mot T, sens T) + l'idée générale."""
    t = {"fr": "Avant la carte : " + title["fr"], "en": "Before the map: " + title["en"], "ar": "قبل الخريطة: " + title["ar"]}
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


def exercise(n, title, problem, inp, out, idea, steps, src, run_steps, intro=None):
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
        run(head(3), src, run_steps, intro=intro),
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
        its = [tx(i, L) for i in items]
        cols = colors or ["prune", "rose", "menthe", "soleil", "prune"]
        n = len(its)
        w = min(30, (148 - (n - 1) * 6) / n)
        order = list(range(n))
        s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
        for p in range(n):
            i = order[p] if L != "ar" else order[n - 1 - p]
            x = p * (w + 6)
            s.append(f"\\node[khatwa={cols[i % len(cols)]}, text width={w-4}mm] (n{i}) at ({x+w/2},0) {{\\RTLt{{{its[i]}}}}};")
        for i in range(n - 1):
            s.append(f"\\draw[sahm] (n{i}) -- (n{i+1});")
        s.append("\\end{tikzpicture}}\\end{center}")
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


def md(s, L):
    """`code` -> \\py{}, **gras** -> \\kalima{}."""
    out = []
    for i, part in enumerate(re.split(r"`([^`]*)`", s)):
        if i % 2:
            out.append("\\py{" + esc(part) + "}")
        else:
            part = re.sub(r"\*\*(.+?)\*\*", r"\\kalima{\1}", part)
            if L == "ar":
                # en arabe, un mot latin ou un nombre doit être dans une boîte LTR,
                # sinon la ponctuation qui le suit se place du mauvais côté
                part = re.sub(r"(?<![\\A-Za-z0-9_.{])(\d+\.\d+)(?![\w}])", r"\\textenglish{\1}", part)
                part = re.sub(r"(?<![\\A-Za-z0-9_.{/-])(\d+(?:/\d+)?)(?![\w}/]|\.\d)", r"\\LR{\1}", part)
                part = re.sub(r"(?<![\\A-Za-z])([A-Za-z][A-Za-z0-9-]*)", lambda m: m.group(1) if m.group(1) in ("LR", "RL") else "\\LR{" + m.group(1) + "}", part)
            part = part.replace("%", "\\%").replace("&", "\\&").replace("#", "\\#")
            out.append(part)
    return "".join(out)


# Mots-clés Java
KW = {"abstract", "boolean", "break", "char", "class", "double", "else", "extends", "final",
      "for", "if", "implements", "import", "instanceof", "int", "interface", "new", "null",
      "private", "protected", "public", "return", "static", "super", "this", "void", "while",
      "true", "false", "long", "float", "do", "switch", "case", "default", "var"}
BUILTIN = {"System", "out", "println", "print", "String", "Math", "Object", "toString",
           "equals", "length", "ArrayList", "add", "get", "size", "Integer", "Double"}
TOKEN = re.compile(r"""(?P<com>//.*)|(?P<str>("[^"]*"|'[^']*'))|(?P<num>\b\d+(\.\d+)?\b)|(?P<id>[A-Za-z_]\w*)|(?P<sp>\s+)|(?P<op>.)""")


def hl(line):
    out = []
    for m in TOKEN.finditer(line):
        t = m.group(0)
        if m.group("com"):
            out.append("{\\color{gris}\\itshape " + esc(t) + "}")
        elif m.group("str"):
            out.append("{\\color{menthe!80!black}" + esc(t) + "}")
        elif m.group("num"):
            out.append("{\\color{soleil!70!black}" + esc(t) + "}")
        elif m.group("id"):
            if t in KW:
                out.append("{\\color{prune}\\bfseries " + esc(t) + "}")
            elif t in BUILTIN:
                out.append("{\\color{rose!85!black}" + esc(t) + "}")
            else:
                out.append(esc(t))
        else:
            out.append(esc(t))
    return "".join(out) or "~"


# ------------------------------------------------------------------
# Dessins : code / mémoire / écran
# ------------------------------------------------------------------
def code_pic(lines, x, y, w, cur=None, done=()):
    """Panneau de code. (x, y) = coin haut gauche, en mm."""
    n = len(lines)
    longest = max(len(l) for l in lines)
    avail = w - 10
    size = ("\\small" if longest * 1.9 <= avail else
            "\\footnotesize" if longest * 1.6 <= avail else "\\scriptsize")
    lh = 5.4 if n <= 6 else (4.6 if n <= 8 else (4.0 if n <= 10 else 3.6))
    h = n * lh + (9 if n <= 10 else 7)
    s = [f"\\fill[lavande, rounded corners=4pt] ({x},{y}) rectangle ({x+w},{y-h});",
         f"\\node[anchor=north east, fill=prune!15, text=prune, rounded corners=2pt, inner sep=1.6pt, font=\\tiny\\latinsf\\bfseries] at ({x+w-1.5},{y-1.2}) {{Java}};"]
    for i, l in enumerate(lines, 1):
        yy = y - 5.5 - (i - 0.5) * lh
        if cur == i:
            s.append(f"\\fill[rose!25, rounded corners=2pt] ({x+1.5},{yy-lh/2+0.3}) rectangle ({x+w-1.2},{yy+lh/2-0.3});")
            s.append(f"\\node[text=rose, font=\\large] at ({x-2.8},{yy}) {{\\faArrowRight}};")
        col = "gris!70" if cur != i else "rose"
        s.append(f"\\node[anchor=base east, font=\\tiny\\ttfamily, text={col}] at ({x+6},{yy-1.3}) {{\\LTRv{{{i}}}}};")
        s.append(f"\\node[anchor=base west, font={size}\\ttfamily, text=encre, inner sep=0pt] at ({x+7.5},{yy-1.3}) {{\\LTRv{{\\strut {hl(l)}}}}};")
    return "\n".join(s), h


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
    lines = sl["src"].strip("\n").split("\n")
    mem, out, pics = {}, [], []
    steps = sl["steps"]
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
        cp, ch = code_pic(lines, x0, 0, cw, cur=ln)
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
MIND_CENTER = {3: 6, 5: 6}     # carte avec une branche en bas : le centre monte
PTREE_Y = {2: [12, -12], 3: [18, 0, -18], 4: [21.6, 7.2, -7.2, -21.6]}
RETENIR = T("À retenir", "Remember", "تذكّر")
AIR = "{\\renewcommand{\\baselinestretch}{1.3}\\selectfont"   # lignes aérées dans les cartes (fermé par « } »)


def _mt(v, L, pre=""):
    """Texte d'un nœud : « \\n » = retour à la ligne ; chaque ligne garde le sens de la langue."""
    return "\\\\".join("{" + pre + "\\RTLt{" + md(x, L) + "}}" for x in tx(v, L).split("\n"))


def _badge(i, k, name, L):
    return (f"\\node[circle, fill=white, draw=gris!60, text=encre, font=\\tiny\\bfseries, inner sep=0.8pt, visible on=<{k}->] "
            f"at ({name}.north {'east' if L == 'ar' else 'west'}) {{\\LTRt{{{i + 1}}}}};")


def mind_radial(sl, L):
    br = sl["branches"]
    n = len(br)
    sx = -1 if L == "ar" else 1                     # en arabe, la lecture commence à droite
    cy = MIND_CENTER.get(n, 0)
    lw = max(len(w) for w in re.split(r"[\s`]+", tx(sl["center"], L)) if w)
    fs = "\\small" if lw <= 10 else "\\footnotesize" if lw <= 12 else "\\scriptsize"
    s = [f"\\node[circle, fill=prune, text=white, font={fs}\\bfseries, minimum size=21mm, text width=19mm, align=center, "
         f"drop shadow={{opacity=0.25}}] (c) at (0,{cy}) {{{_mt(sl['center'], L)}}};"]
    for i, (head, det, col) in enumerate(br):
        x, y = MIND_POS[n][i]
        k = i + 2
        body = _mt(head, L, f"\\footnotesize\\bfseries\\color{{{col}}}") + (f"\\\\[1mm]{_mt(det, L, chr(92) + 'scriptsize ')}" if det else "")
        s.append(f"\\node[carte={col}, text width=33mm, alt=<{k}>{{cartenow={col}}}{{}}, visible on=<{k}->] (b{i}) at ({x * sx},{y}) {{{body}}};")
        s.append(f"\\draw[{col}, line width=1.5pt, line cap=round, visible on=<{k}->] (c) -- (b{i});")
        s.append(_badge(i, k, f"b{i}", L))
    return s


def mind_tree(sl, L):
    br = sl["branches"]
    n = len(br)
    sx = -1 if L == "ar" else 1
    w = min(34, (140 - 4 * (n - 1)) / n)
    s = [f"\\node[fill=prune, text=white, font=\\small\\bfseries, rounded corners=2.5mm, minimum width=46mm, minimum height=9mm, "
         f"text width=38mm, align=center, drop shadow={{opacity=0.25}}] (c) at (0,0) {{{_mt(sl['center'], L)}}};"]
    for i, (head, det, col) in enumerate(br):
        x = (i - (n - 1) / 2) * (w + 4) * sx
        k = i + 2
        s.append(f"\\node[carte={col}, text width={w - 4:.1f}mm, minimum height=6.5mm, font=\\footnotesize\\bfseries, text={col}, "
                 f"alt=<{k}>{{cartenow={col}}}{{}}, visible on=<{k}->] (b{i}) at ({x:.1f},-14.5) {{{_mt(head, L)}}};")
        s.append(f"\\draw[{col}, line width=1.3pt, visible on=<{k}->] (c.south) -- ++(0,-3) -| (b{i}.north);")
        s.append(_badge(i, k, f"b{i}", L))
        if det:
            s.append(f"\\node[draw={col}!70, fill=white, line width=0.8pt, rounded corners=2mm, text width={w - 6:.1f}mm, align=center, "
                     f"inner sep=1.3mm, font=\\scriptsize, text=encre, anchor=north, visible on=<{k}->] (d{i}) at ({x:.1f},-23) {{{_mt(det, L)}}};")
            s.append(f"\\draw[{col}, line width=1pt, visible on=<{k}->] (b{i}.south) -- (d{i}.north);")
    return s


def mind_ptree(sl, L):
    br = sl["branches"]
    n = len(br)
    ar = L == "ar"
    sx = -1 if ar else 1
    s = [f"\\node[fill=prune, text=white, font=\\small\\bfseries, rounded corners=2.5mm, minimum height=12mm, text width=23mm, "
         f"align=center, drop shadow={{opacity=0.25}}] (c) at ({-50 * sx},0) {{{_mt(sl['center'], L)}}};"]
    out, inn = ("west", "east") if ar else ("east", "west")
    for i, (head, det, col) in enumerate(br):
        y = PTREE_Y[n][i]
        k = i + 2
        s.append(f"\\node[carte={col}, text width=40mm, minimum height=7mm, font=\\scriptsize, "
                 f"alt=<{k}>{{cartenow={col}}}{{}}, visible on=<{k}->] (b{i}) at ({40 * sx},{y}) {{{_mt(det, L)}}};")
        s.append(f"\\draw[{col}, line width=1.5pt, line cap=round, visible on=<{k}->] (c.{out}) -- "
                 f"node[pos=0.68, fill=white, draw={col}, line width=0.8pt, rounded corners=1.5mm, font=\\scriptsize\\bfseries, text={col}, "
                 f"text width=24mm, align=center, inner sep=1mm] {{{_mt(head, L)}}} (b{i}.{inn});")
        s.append(_badge(i, k, f"b{i}", L))
    return s


def mind_pic(sl, L):
    body = {"radial": mind_radial, "tree": mind_tree, "ptree": mind_ptree}[sl.get("layout", "radial")](sl, L)
    sc = 1.0 if not sl["lines"] else 0.9
    return ("\\begin{center}" + AIR + f"\\scalebox{{{sc}}}{{" + "\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]\n"
            + "\n".join(body) + "\n\\end{tikzpicture}}}}\\end{center}")


LEG_T = [T("Étoile", "Star", "النجمة"), T("Arbre", "Tree", "الشجرة"), T("Chemins", "Paths", "المسارات")]
LEG_C = [T("Au centre : l'idée.\nLes branches : ses parties.", "In the centre: the idea.\nThe branches: its parts.", "في الوسط: الفكرة.\nالفروع: أجزاؤها."),
         T("En haut : l'idée.\nEn bas : les sortes.", "At the top: the idea.\nBelow: the kinds.", "في الأعلى: الفكرة.\nفي الأسفل: الأنواع."),
         T("À gauche : le départ.\nSur la flèche : le choix.\nAu bout : le résultat.",
           "On the left: the start.\nOn the arrow: the choice.\nAt the end: the result.",
           "على اليمين: البداية.\nعلى السهم: الاختيار.\nفي النهاية: النتيجة.")]
LEG_K = [T("vert = correct, OK", "green = correct, OK", "الأخضر = صحيح"),
         T("rouge = erreur, attention", "red = error, careful", "الأحمر = خطأ، انتبه"),
         T("1, 2, 3 = l'ordre de lecture", "1, 2, 3 = the reading order", "ترتيب القراءة: 1 ثم 2 ثم 3")]


def legend_pic(L):
    """Diapo « Comment lire une carte ? » : les 3 sortes de cartes en miniature + les couleurs."""
    ar = L == "ar"
    X = (lambda x: 132 - x) if ar else (lambda x: x)
    t = lambda v: md(tx(v, L), L)
    box = "draw={c}, fill={c}!10, line width=0.8pt, rounded corners=1.2mm, minimum width={w}mm, minimum height=4.5mm"
    s = ["\\begin{center}" + AIR + "\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]", "\\useasboundingbox (-2,23) rectangle (134,-27);"]
    for k, cx in enumerate((20, 66, 112)):
        s.append(f"\\begin{{scope}}[visible on=<{k + 1}->]")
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
        s.append(f"\\node[align=center, text=encre, text width=42mm] at ({X(cx)},-8.5) {{{cap}}};")
        s.append("\\end{scope}")
    s.append("\\begin{scope}[visible on=<4->]")
    for j, (cx, c) in enumerate(((20, "menthe"), (66, "corail"), (112, "gris"))):
        if c == "gris":
            s.append(f"\\node[circle, fill=white, draw=gris!60, font=\\tiny\\bfseries, inner sep=0.8pt] at ({X(cx - 18)},-23) {{\\LTRt{{1}}}};")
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



def render(sl, L):
    title = md(tx(sl["title"], L), L)
    k = sl["k"]
    if k == "text":
        check(sl["lines"], title)
        body = kid(sl["lines"], L, 80)
        if sl.get("pic"):
            body += "\\vspace{3mm}\n" + sl["pic"](L) + "\n"
        return f"\\begin{{frame}}[t]{{{title}}}\n{body}\\end{{frame}}\n"
    if k == "code":
        check(sl["lines"], title)
        lines = sl["src"].strip("\n").split("\n")
        out = [l for l in sl["out"].split("\n")] if sl["out"] else []
        sw = max(34, max((len(l) for l in out), default=0) * CHW + 12)   # largeur de l'écran
        cp, ch = code_pic(lines, 4, 0, 140 - sw - 4)
        h = max(ch, 12 + 3.9 * (len(out) + 1))
        budget = 64 - 7 * len(sl["lines"])
        k_scale = min(1.0, budget / (h + 2))
        pic = (f"\\scalebox{{{k_scale:.3f}}}{{\\LTRt{{\\begin{{tikzpicture}}[x=1mm,y=1mm]" + f"\\useasboundingbox (0,1) rectangle (144,{-h-1});" + cp
               + screen_pic(out, 144 - sw, 0, sw, h) + "\\end{tikzpicture}}}")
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
    if k == "mind":
        check(sl["lines"], title)
        if len(sl["lines"]) > 1:
            raise SystemExit(f"carte : 1 phrase au plus : {title}")
        n = len(sl["branches"])
        lay = sl.get("layout", "radial")
        if not 2 <= n <= {"radial": 6, "tree": 5, "ptree": 4}[lay]:
            raise SystemExit(f"carte : trop de branches : {title}")
        note = ""
        if sl.get("note"):
            note = (f"\\vspace{{-1mm}}\\onslide<{n + 2}->{{\\centering\\tikz\\node[fill=soleil!10, draw=soleil!60, rounded corners=2mm, "
                    f"inner xsep=3mm, inner ysep=1.2mm, text width=0.8\\textwidth, align=center, font=\\footnotesize]"
                    f"{{\\RTLt{{\\textbf{{\\color{{soleil!80!black}}{md(tx(RETENIR, L), L)} :}} {md(tx(sl['note'], L), L)}}}}};\\par}}")
        return (f"\\begin{{frame}}[t]{{{title}}}\n{kid(sl['lines'], L)}\\vspace{{-2mm}}\n{mind_pic(sl, L)}\n{note}\n\\end{{frame}}\n")
    if k == "comp":
        check(sl["lines"], title)
        check(sl["rows"], title)
        n = len(sl["head"])
        first = 0.26 if n == 3 else 0.30
        rest = (0.94 - first) / (n - 1)
        spec = "|" + "|".join(f">{{\\raggedright\\arraybackslash}}m{{{w:.3f}\\textwidth}}"
                              for w in (sl.get("widths") or [first] + [rest] * (n - 1))) + "|"
        head = " & ".join("\\cellcolor{prune}\\textcolor{white}{\\bfseries " + md(tx(h, L), L) + "}" for h in sl["head"])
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
                "\\tikz\\node[fill=blush, draw=rose!40, rounded corners=5mm, inner xsep=14mm, inner ysep=7mm, align=center]"
                "{\\LTRt{{\\Large\\bfseries\\color{prune}Ni9ab Store}}\\\\[2mm]\\RTLt{" + md(tx(sl["sub"], L), L) + "}};\n"
                "\\end{frame}\n")
    if k == "quiz":
        check(sl["lines"], title)
        return (f"\\begin{{frame}}[t]{{{title}}}\n{kid(sl['lines'], L)}"
                f"\\vspace{{4mm}}\\pause\n\\reponse{{{md(tx(sl['answer'], L), L)}}}\n\\end{{frame}}\n")
    raise ValueError(k)


DECK = {
    "title": T("Programmation orientée objet en Java",
               "Object-Oriented Programming in Java",
               "البرمجة الكائنية التوجه بلغة \\LR{Java}"),
    "sub": T("Le cours expliqué simplement, pas à pas",
             "The course explained simply, step by step",
             "الدرس مشروح ببساطة، خطوة بخطوة"),
    "year": T("POO", "OOP", "\\LR{POO}"),
    "badge": T("Diapositives", "Slides", "شرائح العرض"),
}


def build(L, chapters):
    out = ["% Fichier généré par gen.py : modifier content_ch*.py puis relancer ./build.sh",
           "\\documentclass[aspectratio=169,11pt]{beamer}",
           f"\\newcommand{{\\slang}}{{{L}}}",
           "\\input{slides_style}",
           "\\begin{document}",
           f"\\couverture{{{tx(DECK['year'], L)}}}{{{tx(DECK['badge'], L)}}}{{{tx(DECK['title'], L)}}}{{{tx(DECK['sub'], L)}}}"]
    # Sommaire
    out.append("\\begin{frame}[t]{\\Tsommaire}\n\\begin{kid}")
    for c in chapters:
        out.append(f"\\par\\noindent\\pastille{{lavande}}{{\\color{{prune}}\\bfseries\\LTRv{{{c.NUM}}}}}\\ \\ {md(tx(c.TITLE, L), L)}\\par\\smallskip")
    out.append("\\end{kid}\n\\end{frame}")
    out.append(render(LEGEND, L))
    for c in chapters:
        out.append(f"\\section{{{md(tx(c.TITLE, L), L)}}}")
        out.append(f"\\couverture{{\\Tmodule}}{{\\Tchapitre\\ \\LTRv{{{c.NUM}}}}}{{{md(tx(c.TITLE, L), L)}}}{{{md(tx(c.SUB, L), L)}}}")
        for sl in c.SLIDES:
            out.append(render(sl, L))
        exos = EXOS.get(c.NUM)
        if exos:
            for sl in exos.SLIDES:
                out.append(render(sl, L))
    out.append("\\end{document}")
    return "\n".join(out)


EXOS = {}


def main():
    args = sys.argv[1:]
    only_check = "--check" in args           # vérifie sans écrire les .tex
    only = None                              # --only N : un seul chapitre (avec --check)
    if "--only" in args:
        only = args[args.index("--only") + 1]
        args = [a for a in args if a not in ("--only", only)]
        only_check = True
    names = sorted(p.stem for p in HERE.glob("content_ch*.py"))
    if only:
        names = [f"content_ch{only}"]
    chapters = [importlib.import_module(n) for n in names]
    for p in sorted(HERE.glob("exos_ch*.py")):
        if only and p.stem != f"exos_ch{only}":
            continue
        m = importlib.import_module(p.stem)
        EXOS[int(p.stem[len("exos_ch"):])] = m
    langs = [a for a in args if a != "--check"] or LANGS
    for L in langs:
        tex = build(L, chapters)
        if not only_check:
            (HERE / f"slides_{L}.tex").write_text(tex, encoding="utf-8")
            print("écrit", f"slides_{L}.tex")
    for w in WARN:
        print("ATTENTION", w)


if __name__ == "__main__":
    main()
