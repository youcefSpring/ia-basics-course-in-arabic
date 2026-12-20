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


def code(title, lines, src, out="", badge="8086"):
    """badge : 8086, x86-64, IA-32 ou C (choisit aussi la coloration)."""
    return dict(k="code", title=title, lines=lines, src=src, out=out, badge=badge)


def run(title, src, steps, intro=None, badge="8086"):
    """steps : liste de (ligne, {registre: valeur ou None}, sortie ajoutée, note).
    Le panneau de droite montre les registres (ou cases mémoire, indicateurs)."""
    return dict(k="run", title=title, src=src, steps=steps, intro=intro, badge=badge)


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
        its = [tx(i, L) for i in items]
        cols = colors or ["prune", "rose", "menthe", "soleil", "prune"]
        n = len(its)
        w = min(30, (138 - (n - 1) * 6) / n)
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



# ------------------------------------------------------------------
# Graphiques (TikZ pur, compatibles arabe) : barres, courbes, chronogramme
# ------------------------------------------------------------------
COLS = ["prune", "rose", "menthe", "soleil", "corail"]


def _lab(v, L):
    """Étiquette : T(...) traduit (passé par md()), ou chaîne latine affichée telle quelle."""
    if isinstance(v, str):
        return "\\LTRv{" + esc(v) + "}"
    return "\\RTLt{" + md(tx(v, L), L) + "}"


def bars(items, unit=None, log=False, height=26, width=128, caption=None):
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
        bw = min(18, slot * 0.6)
        s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]",
             f"\\draw[gris!60, thick] (0,0) -- ({width},0);"]
        for i, (lab, v, shown) in enumerate(its):
            cx = slot * (i + 0.5)
            h = max(1.5, (tr(max(v, 1e-12)) - lo) / span * height)
            c = COLS[i % len(COLS)]
            s.append(f"\\fill[{c}!35, draw={c}, thick, rounded corners=1.5pt] ({cx-bw/2},0) rectangle ({cx+bw/2},{h:.2f});")
            s.append(f"\\node[font=\\small\\bfseries, text=encre] at ({cx},{h+3.2:.2f}) {{\\LTRv{{{esc(shown)}}}}};")
            s.append(f"\\node[font=\\scriptsize, text=encre, align=center, text width={slot-1:.1f}mm] at ({cx},-4.2) {{{_lab(lab, L)}}};")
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
    if L == "ar":   # « RDI = `1000h` » : tout dans la même boîte de code
        s = re.sub(r"([A-Za-z_][A-Za-z0-9_]*)\s*=\s*`([^`]*)`", r"`\1 = \2`", s)
    for i, part in enumerate(re.split(r"`([^`]*)`", s)):
        if i % 2:
            out.append("\\py{" + esc(part) + "}")
        else:
            part = re.sub(r"\*\*(.+?)\*\*", r"\\kalima{\1}", part)
            keep = []
            if L == "ar":
                # 1) une formule entière (« 300 - 256 = 44 ») va dans UNE seule boîte LTR,
                #    sinon ses morceaux s'affichent dans l'ordre inverse
                part = re.sub(r"\\(?:LR|textenglish)\{([^{}]*)\}", r"\1", part)
                def _f(m):
                    t, tail = m.group(0), ""
                    while t and t[-1] in ".:":      # le point final reste dans la phrase
                        t, tail = t[:-1], t[-1] + tail
                    keep.append("\\LTRv{" + t.replace("%", "\\%").replace("&", "\\&").replace("#", "\\#") + "}")
                    return "\ue000" + chr(0xE100 + len(keep) - 1) + tail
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


def hl(line, mode="asm"):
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
        s.append(f"\\node[anchor=base west, font={size}\\ttfamily, text=encre, inner sep=0pt] at ({x+7.5},{yy-1.3}) {{\\LTRv{{\\strut {hl(l, 'c' if badge == 'C' else 'asm')}}}}};")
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
        cp, ch = code_pic(lines, 4, 0, 140 - sw - 4, badge=sl.get("badge", "8086"))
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
    if k == "banner":
        return ("\\begin{frame}[c]{" + title + "}\n\\centering\n"
                "\\tikz\\node[fill=blush, draw=rose!40, rounded corners=5mm, inner xsep=14mm, inner ysep=7mm, align=center]"
                "{\\RTLt{{\\Large\\bfseries\\color{prune}\\Tmodule}}\\\\[2mm]\\RTLt{" + md(tx(sl["sub"], L), L) + "}};\n"
                "\\end{frame}\n")
    if k == "quiz":
        check(sl["lines"], title)
        return (f"\\begin{{frame}}[t]{{{title}}}\n{kid(sl['lines'], L)}"
                f"\\vspace{{4mm}}\\pause\n\\reponse{{{md(tx(sl['answer'], L), L)}}}\n\\end{{frame}}\n")
    raise ValueError(k)


DECK = {
    "title": T("Architecture des ordinateurs",
               "Computer Architecture",
               "بنية الحاسوب"),
    "sub": T("Le cours expliqué simplement, pas à pas",
             "The course explained simply, step by step",
             "الدرس مشروح ببساطة، خطوة بخطوة"),
    "year": T("Architecture", "Architecture", "بنية الحاسوب"),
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
