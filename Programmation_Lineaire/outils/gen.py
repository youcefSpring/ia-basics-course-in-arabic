"""sources/<langue>/chN_*.tex -> Courses/<langue>/chapitres. Remplace les balises par les vrais calculs :
@TOUT nom@ tous les tableaux expliqués   @TOUT nom i j@ du tableau i au tableau j-1   @TAB nom i@ un tableau seul
@ESTIM nom i@ les E_j du tableau i   @CODE f.py@ un programme commenté   @OUT f.py@ sa vraie sortie"""
import re
import subprocess
import sys
from pathlib import Path
sys.dont_write_bytecode = True
import langue  # noqa: E402
from langue import rl  # noqa: E402
from problemes import P  # noqa: E402

ICI = Path(__file__).resolve().parent.parent


PY = lambda: "python" if langue.LANG == "fr" else "python_en"        # commentaires du programme


def balise(m):
    c, a = m[1], m[2].split()
    if c == "TOUT":
        return P[a[0]].tout(*map(int, a[1:]))
    if c == "TAB":
        return P[a[0]].tableau(int(a[1]))
    if c == "ESTIM":
        return P[a[0]].estim(int(a[1]))
    if c == "CODE":
        return "\\begin{pcode}\n" + (ICI / PY() / a[0]).read_text(encoding="utf-8").strip() + "\n\\end{pcode}"
    if c == "OUT":
        r = subprocess.run([sys.executable, str(ICI / PY() / a[0])], capture_output=True, text=True, check=True)
        return "\\begin{sortie}\n" + r.stdout.strip() + "\n\\end{sortie}"
    if c == "BASES":
        return bases()
    raise SystemExit("balise inconnue " + m[0])


def bases():
    """Les 10 choix de 3 colonnes sur 5, pour la boutique : une ligne par croisement."""
    from itertools import combinations
    from fractions import Fraction as F
    from sympy import Matrix, Rational
    from simplexe import tex, n
    p = P["boutique"]
    A = Matrix(3, 5, lambda i, j: Rational(p.A[i][j].a.numerator, p.A[i][j].a.denominator))
    b = Matrix([18, 42, 24])
    coin = {(0, 0): "A", (8, 0): "B", (6, 6): "C", (3, 12): "D", (0, 14): "E"}
    o = [r"\begin{center}\setstretch{1}\small" + (r"\LR{\setLTR " if langue.LANG == "ar" else "") + r"\begin{tabular}{|C{2.2cm}|" + "C{1.2cm}|" * 5 + r"C{2.1cm}|L{2.6cm}|}\hline",
         r"\ras{" + rl("Dans la base", "In the basis", "في الأساس") + "} & " + " & ".join(rf"\ras{{$x_{j}$}}" for j in range(1, 6)) + r" & \ras{" + rl("Réalisable ?", "Feasible?", "مقبول؟") + r"} & \ras{" + rl("Le point", "The point", "النقطة") + r"} \\ \hline"]
    vus = 0
    for B in combinations(range(5), 3):
        S = A[:, list(B)]
        assert S.det() != 0
        v = S.LUsolve(b)
        x = [F(0)] * 5
        for j, q in zip(B, v):
            x[j] = F(int(q.p), int(q.q))
        ok = all(q >= 0 for q in x)
        vus += ok
        nom = f"$\\mathbf{{{coin[(x[0], x[1])]}}}$, $Z={tex(n(3 * x[0] + 2 * x[1]))}$" if ok else rl("un croisement dehors", "a crossing outside", "تقاطع خارج المنطقة")
        o.append((r"\rowcolor{menthe!12}" if ok else "") + "$" + ",".join(f"x_{j+1}" for j in B) + "$ & "
                 + " & ".join((r"\textcolor{corail}{" if q < 0 else "{") + f"${tex(n(q))}$" + "}" for q in x) + " & " + (r"\vrai" if ok else r"\faux") + f" & {nom} " + r"\\ \hline")
    assert vus == 5
    return "\n".join(o) + "\n\\end{tabular}" + ("}" if langue.LANG == "ar" else "") + "\\end{center}"


def genere(txt):
    if "\\begin{commande}" in txt:                    # ne rien changer dans les blocs du terminal
        a, b = txt.split("\\begin{commande}", 1)
        b, c = b.split("\\end{commande}", 1)
        return genere(a) + "\\begin{commande}" + b + "\\end{commande}" + genere(c)
    if langue.LANG == "fr":
        txt = re.sub(r" (?=[?;!»])| (?=: ?\w|:$)|(?<=«) ", "~", txt, flags=re.M)      # espaces insécables du français
    return re.sub(r"@([A-Z]+) ([^@\n]+)@", balise, txt)


if __name__ == "__main__":
    for L in sys.argv[1:] or [langue.LANG]:
        langue.fixe(L)
        for src, dst in ((ICI / "sources" / L, ICI / "Courses" / L / "chapitres"), (ICI / "sources" / L / "series", ICI / "Series" / L)):
            for f in sorted(src.glob("*.tex")):
                dst.mkdir(parents=True, exist_ok=True)
                (dst / f.name).write_text("% Fichier produit par outils/gen.py : modifier sources/\n" + genere(f.read_text(encoding="utf-8")), encoding="utf-8")
