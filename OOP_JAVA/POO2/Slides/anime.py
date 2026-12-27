"""Diapos propres à Java : vrais programmes, vraies sorties, photos de vraies fenêtres (../outils/java.py)."""
import importlib.util
import sys
from pathlib import Path

from gen import code, md, run, text, tx, T, LANGS

ICI = Path(__file__).resolve().parent.parent
_s = importlib.util.spec_from_file_location("java_outil", ICI / "outils" / "java.py")
java = importlib.util.module_from_spec(_s)
sys.modules["java_outil"] = java
_s.loader.exec_module(java)
sys.path.append(str(ICI / "outils"))
import anglais  # noqa: E402
import gen  # noqa: E402
tt = lambda v: v if isinstance(v, dict) else T(v)


def _serre(s):
    """Enlève la marge et rapproche les commentaires du code."""
    marge = min((len(z) - len(z.lstrip()) for z in s if z.strip()), default=0)
    s = [z[marge:].rstrip() for z in s]
    P = [java.coupe(z) for z in s]
    n = sorted(len(c.rstrip()) for c, m in P if m and c.strip())
    k = max([x for x in n if x <= 46] or n or [0]) + 2          # une ligne très longue ne pousse pas les autres
    out = []
    for c, m in P:
        c = c.rstrip() if c.strip() else c
        t = (c.ljust(k) if len(c) < k else c + "  ") + "// " + m if m and c.strip() else c + "// " + m if m else c
        if len(t) > 91 and m and c.strip():                     # sinon le commentaire passe au-dessus
            out.append(c[:len(c) - len(c.lstrip())] + "// " + m)
            t = c
        out.append(t)
    return "\n".join(out)


def PROG(titre, nom, a, b, ligne=None, sortie=None):
    """Lignes a à b d'un vrai programme (../java) ; sortie=True : sa vraie sortie ; (i, j) : une partie."""
    S, O = {}, {}
    for L in LANGS:
        S[L] = _serre(java.lire(nom, L).rstrip().split("\n")[a - 1:b])
        o = java.sortie(nom, L).split("\n") if sortie else []
        if isinstance(sortie, str):          # message long, coupé à la main
            o = [tx(T(z), L) for z in sortie.split("\n")]
        if isinstance(sortie, tuple):
            o = o[sortie[0] - 1:sortie[1]]
        O[L] = "\n".join(o)
    return code(tt(titre), [tt(ligne)] if ligne else [], S, O if sortie else "", badge="Java")


def SORT(nom):
    return (java.SORTIES / f"{nom}.txt").read_text(encoding="utf-8").rstrip().replace("\t", "    ")


def TERMI(titre, ligne, src, out=""):
    """Des commandes à taper."""
    f = lambda s: {L: "\n".join(tx(T(z), L) for z in s.split("\n")) for L in LANGS} if s else ""
    return code(tt(titre), [tt(ligne)] if ligne else [], f(src), f(out), badge="Terminal")


def _image(nom, w, L):
    return f"\\includegraphics[width={w}mm, height=44mm, keepaspectratio]{{../{java.photo(nom.replace('_', '/', 1), L)}}}"


def IMG(titre, nom, *lignes, w=88):
    """Photo d'une vraie fenêtre."""
    return text(tt(titre), [tt(l) for l in lignes], pic=lambda L: f"\\vspace{{2mm}}\\begin{{center}}{_image(nom, w, L)}\\end{{center}}")


def IMGS(titre, *paires, ligne=None):
    """Plusieurs photos côte à côte : (nom, légende)."""
    w = 140 / len(paires) - 4
    return text(tt(titre), [tt(ligne)] if ligne else [], pic=lambda L: "\\vspace{3mm}\\begin{center}" + "\\hfill".join(
        f"\\begin{{minipage}}{{{w}mm}}\\centering {_image(n, w, L)}\\\\[2mm]{{\\small {md(tx(tt(l), L), L)}}}\\end{{minipage}}" for n, l in paires) + "\\end{center}")


def _an(x):
    """Un nom ou une valeur d'une exécution pas à pas, en anglais."""
    if x in anglais.TX or x in anglais.ID:
        return anglais.TX.get(x) or anglais.ID[x]
    y = anglais.code(x)
    if y == x:
        T(x)                             # signalé par gen.py --manque
    return y


def TRACE(titre, src, *pas, intro=None):
    """Exécution pas à pas : (ligne, {variable: valeur}, sortie ou None, note)."""
    def f(L):                            # noms, valeurs et sorties dans la langue
        v = lambda x: x if L == "fr" or not isinstance(x, str) else tx(T(x), L) if x in gen.TR else _an(x)
        o_ = lambda o: [v(z) for z in o] if isinstance(o, list) else v(o)
        return [(l, {v(a): v(b) for a, b in m.items()}, o_(o), tt(n)) for l, m, o, n in pas]
    s = {L: src if L == "fr" else "\n".join(anglais.code(z) for z in src.split("\n")) for L in LANGS}
    return run(tt(titre), s, {L: f(L) for L in LANGS}, intro=tt(intro) if intro else None, badge="Java")


def CALC(titre, *etapes, ligne=None):
    """Un calcul, une ligne par clic : (formule LaTeX, raison)."""
    def f(L):
        r = " \\\\[2.2mm]\n".join(f"\\visible<{i}->{{$\\displaystyle {tx(tt(m) if 'text{' in m else (m if L == 'fr' else m.replace('{,}', '.')), L)}$}} & \\visible<{i}->{{\\color{{gris}}{md(tx(tt(p), L), L)}}}" for i, (m, p) in enumerate(etapes, 1))
        return "\\vspace{3mm}\\begin{center}\\renewcommand{\\arraystretch}{1.3}\\begin{tabular}{l@{\\hspace{10mm}}l}\n" + r + "\n\\end{tabular}\\end{center}"
    return text(tt(titre), [tt(ligne)] if ligne else [], pic=f)


RENDUS = {}


def rendre(sl, L, titre):
    return RENDUS[sl["k"]](sl, L, titre)
