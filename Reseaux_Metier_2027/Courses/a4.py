"""Outils communs au cours (gen_cours.py) et aux TP (../TP/gen_tp.py) : contenu des diapositives -> LaTeX A4."""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ICI = Path(__file__).resolve().parent
sys.path[:0] = [str(ICI), str(ICI.parent / "Slides")]
import gen  # noqa: E402
import stories  # noqa: E402
from gen import T, md, tx, hl  # noqa: E402
from commandes import commente  # noqa: E402

MODE = {"Cisco IOS": "ios", "Terminal": "sh", "PowerShell": "sh", "Python": "py", "YAML": "yaml"}
SCALE = 1.13      # les dessins ont 144 mm de large, la page 172 mm


def t(v, L):
    """Tuple (fr, en, ar), T(...) ou chaîne -> texte LaTeX de la langue."""
    return md(tx(T(*v) if isinstance(v, tuple) else v, L), L)


def titre(v, L):
    gen.BRAND_ON[0] = False
    s = t(v, L)
    gen.BRAND_ON[0] = True
    gen.VU.clear()
    return s


def boite(c, ico, tit, corps, L):
    return f"\\begin{{boite}}{{{c}}}{{\\{ico}}}{{{titre(tit, L)}}}\n{corps}\n\\end{{boite}}\n"


def puces(items, L, n=False):
    return "\n".join((f"\\par\\noindent{{\\color{{prune}}\\bfseries\\LTRv{{{i}.}}}}" if n else "\\par\\noindent{\\color{corail}\\textbullet}") + f"\\ \\ {t(x, L)}\\par"
                     for i, x in enumerate(items, 1)) + "\n"


def tableau(head, rows, L, widths=None, gras=True):
    n = len(head)
    ws = widths or [0.96 / n] * n
    k = min(1, (0.995 - 0.0247 * n) / sum(ws))
    spec = "|" + "|".join(f">{{\\raggedright\\arraybackslash}}m{{{w * k:.3f}\\textwidth}}" for w in ws) + "|"
    avant = gen.BRAND_ON[0]
    gen.BRAND_ON[0] = False
    h = " & ".join("\\cellcolor{prune}\\textcolor{white}{\\bfseries " + t(x, L) + "}" for x in head)
    gen.BRAND_ON[0] = avant
    body = []
    for i, r in enumerate(rows):
        c = [("\\textbf{%s}" if gras and not j else "%s") % t(x, L) for j, x in enumerate(r)]
        body.append(("\\rowcolor{lavande}" if i % 2 and L != "ar" else "") + " & ".join(c) + " \\\\ \\hline")
    return (f"\\par\\Needspace*{{{min(12, 3 + 2 * len(rows))}\\baselineskip}}\\begin{{center}}\\small\\linespread{{1}}\\selectfont\\renewcommand{{\\arraystretch}}{{1.6}}\\arrayrulecolor{{prune!45}}"
            f"\\begin{{tabular}}{{{spec}}}\\hline\n{h} \\\\ \\hline\n" + "\n".join(body) + "\n\\end{tabular}\\end{center}\n")


def ecran(out):
    return "\\begin{ecran}\\begin{lignes}\\color{white}\n" + "\n".join(f"\\lcode{{{gen.esc(l) or '~'}}}" for l in out.strip("\n").split("\n")) + "\n\\end{lignes}\\end{ecran}\n"


def bloc_code(src, L, badge="Cisco IOS", out=""):
    """Chaque ligne de code avec son commentaire dans la langue du livre, puis l'écran."""
    lignes, mode, sg, texte = [], MODE.get(badge, "sh"), "!" if badge == "Cisco IOS" else "\\#", False
    for l, c, seul in commente(tx(src, L), badge):
        gen.BRAND_ON[0] = False
        if L == "ar":      # noms de fichiers, ports : gardés de gauche à droite
            c = (*c[:2], re.sub(r"(?<![`\w])[A-Za-z0-9_*-]*(?:[./][A-Za-z0-9_*-]+)+", lambda m: "`" + m.group(0) + "`", c[2]))
        com = t(c, L)
        gen.BRAND_ON[0] = True
        if seul:
            lignes.append(f"\\lseul{{{sg}}}{{{com}}}")
            continue
        lignes.append(f"\\lcom{{{hl(l, mode)}}}{{{'' if texte else sg}}}{{{com}}}")      # dans un texte """...""", pas de #
        if badge == "Python" and l.count('"""') == 1:
            texte = not texte
    s = f"\\begin{{codebox}}{{{badge}}}\\begin{{lignes}}\n" + "\n".join(lignes) + "\n\\end{lignes}\\end{codebox}\n"
    return s + (ecran(tx(out, L)) if tx(out, L) else "")


def larg(ex):
    """Colonne des commandes plus large quand une commande est longue."""
    m = max(len(c) for c, _ in ex)
    return [0.64, 0.32] if m > 43 else [0.55, 0.41]


def place(sl):
    """Nombre de lignes à garder ensemble avec le titre."""
    k, n = sl["k"], len(sl.get("lines") or [])
    if k == "comp":
        return 6 + n + 2 * len(sl["rows"])
    if k == "code":
        src = tx(sl["src"], "fr").count("\n") + 1
        return min(26, 6 + n + src + (tx(sl["out"], "fr").count("\n") + 3 if sl["out"] else 0))
    return 15 + n


def statique(tex):
    """Dessin de diapositive -> dessin fixe, centré, un peu plus grand."""
    tex = re.sub(r"\[remember picture, overlay, x=1mm, y=1mm, shift=\{[^\]]*\]north\)\}\]", "[x=1mm,y=1mm]", tex)
    tex = re.sub(r"\[remember picture, overlay, x=1mm, y=1mm, shift=\{\(\[yshift=-[\d.]+mm\]current page\.north\)\}\]", "[x=1mm,y=1mm]", tex)
    tex = tex.replace(", overlay, visible on", ", visible on")
    m = re.search(r"\\mesure", tex)
    avant, dessin = "", tex
    if m:      # les mesures restent hors de la boîte agrandie
        i = tex.index("\\LTRt{\\begin{tikzpicture}")
        avant, dessin = tex[:i], tex[i:]
        dessin = dessin.rstrip()
        assert dessin.endswith("}"), dessin[-80:]
        return "\\par\\begin{center}\\linespread{1}\\selectfont " + avant.replace("\\noindent", "", 1) + f"\\scalebox{{{SCALE}}}{{" + dessin[:-1] + "}}\\end{center}\n"
    return dessin


def dessin(pic, L):
    s = pic(L)
    s = re.sub(r"\\vspace\{-?\d+mm\}", "", s)
    s = re.sub(r"\\only<\d->\{\\retenir\{.*?\}\}\s*$", "", s, flags=re.S)
    return s


def retenir(note, L):
    return "" if not note else ("\\begin{center}\\begin{tcolorbox}[enhanced, width=0.86\\textwidth, arc=2mm, colback=soleil!10, colframe=soleil!60, boxrule=.6pt, halign=flush center, top=3pt, bottom=3pt, before skip=2pt, after skip=2pt]"
                                "\\textbf{\\color{soleil!80!black}" + md(tx(gen.RETENIR, L), L) + ("~" if L == "fr" else "") + ":} " + t(note, L) + "\\end{tcolorbox}\\end{center}\n")


def agrandi(s):
    """Dessin \\noindent\\LTRt{tikz} ou center -> centré et agrandi."""
    a, b = s.index("\\LTRt{\\begin{tikzpicture}"), s.rindex("\\end{tikzpicture}}") + len("\\end{tikzpicture}}")
    return f"\\par\\begin{{center}}\\linespread{{1}}\\selectfont\\scalebox{{{SCALE}}}{{" + s[a:b] + "}\\end{center}\n"


def rendre(sl, L, vus):
    """Une diapositive -> un morceau du cours (sans son titre)."""
    k = sl["k"]
    gen.VU.clear()
    s = puces(sl["lines"], L) if sl.get("lines") else ""
    if k == "text" and sl.get("pic"):
        d = dessin(sl["pic"], L)
        s += agrandi(d) if "\\LTRt{\\begin{tikzpicture}" in d else d
    elif k == "code":
        s += bloc_code(sl["src"], L, sl.get("badge", "Cisco IOS"), sl["out"])
    elif k == "comp":
        s += tableau(sl["head"], sl["rows"], L, sl.get("widths"))
    elif k == "mind":
        s += statique(gen.mind_pic(sl, L)) + retenir(sl.get("note"), L)
    elif k in ("steps", "cards"):
        s += statique(gen._overlay(*(gen.steps_pic if k == "steps" else gen.cards_pic)(sl, L))) + retenir(sl.get("note"), L)
    return s


def document(L, tete, titre_pdf, corps, style="style"):
    return "\n".join(["% Fichier généré : ne pas modifier.", "\\documentclass[a4paper,11pt]{article}", f"\\newcommand{{\\slang}}{{{L}}}", f"\\input{{{style}}}",
                      f"\\hypersetup{{colorlinks=true, linkcolor=encre, urlcolor=rose, pdftitle={{{titre_pdf}}}, pdflang={{{L}}}}}",
                      f"\\renewcommand{{\\Ttete}}{{{tete}}}", "\\begin{document}", corps, "\\end{document}"])
