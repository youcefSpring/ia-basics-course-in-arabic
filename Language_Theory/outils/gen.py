"""sources/<langue>/chN.tex -> Courses/<langue>/chapitres/chN.tex : remplace les balises @...@ par du vrai code, de vraies sorties, de vrais calculs.
@C fichier@  @OUT fichier@  @LEC automate mot@  @AP automate mot@  @MT machine mot [pas,pas...]@  @ARBRE S(a,S(ε),b)@  @ARBREC TYPE(int)@  @DER g S>aSb@  @DERC g TYPE>int@
@DET automate@  @MOORE automate@  @COURT automate mot@"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path
sys.dont_write_bytecode = True
import detail  # noqa: E402
import figures  # noqa: E402
import langue  # noqa: E402

ICI = Path(__file__).resolve().parent.parent


def execute(f):
    CEX = ICI / langue.tr("c_examples", "c_examples_en", "c_examples_en")
    with tempfile.TemporaryDirectory() as d:
        r = subprocess.run(["gcc", "-Wall", "-Wextra", "-o", f"{d}/x", str(CEX / f"{f}.c")], capture_output=True, text=True)
        assert r.returncode == 0 and not r.stderr, r.stderr
        return subprocess.run([f"{d}/x"], capture_output=True, text=True, timeout=5).stdout.rstrip()


def code(f):
    CEX = ICI / langue.tr("c_examples", "c_examples_en", "c_examples_en")
    s = (CEX / f"{f}.c").read_text(encoding="utf-8").rstrip()
    for l in s.split("\n"):
        assert not l.strip() or "//" in l, f"{f} : ligne sans commentaire : {l}"
    return "\\begin{ccode}\n" + s + "\n\\end{ccode}"


def arbre(t, pas=.95, nom_long=False):
    """S(a,S(ε),b) -> dessin ; les feuilles sont espacées régulièrement."""
    jet = re.findall(r"[^\s(),]+|[(),]", t)
    pos, out, k = [0], [], [0]

    def lit(prof):
        nom = jet[pos[0]]
        pos[0] += 1
        fils = []
        if pos[0] < len(jet) and jet[pos[0]] == "(":
            while jet[pos[0]] != ")":
                pos[0] += 1
                fils.append(lit(prof + 1))
            pos[0] += 1
        k[0] += 1
        ident = f"n{k[0]}"
        if fils:
            x = sum(f[1] for f in fils) / len(fils)
        else:
            x = lit.x
            lit.x += 1
        st = "noeud" if fils else "feuillet"
        lab = "$\\eps$" if nom == "ε" else detail.symb(nom) if nom_long else nom
        st += ", rectangle, rounded corners=1mm, inner xsep=3pt" if nom_long and fils else ""
        out.append(f"\\node[{st}] ({ident}) at ({x * pas:.2f},{-prof * 1.05:.2f}) {{{lab}}};")
        out.extend(f"\\draw[gris, thick] ({ident}) -- ({f[0]});" for f in fils)
        return ident, x
    lit.x = 0
    lit(0)
    return "\\begin{tikzpicture}\n\\path (0,.5) (0," + f"{min(float(y) for y in re.findall(r',(-?[0-9.]+)[)]', ' '.join(out))) - .5:.2f});\n" + "\n".join(out) + "\n\\end{tikzpicture}"


def regles_du(s):
    """Toutes les règles écrites dans les encadrés grammaire d'un chapitre."""
    P = set()
    nom = {"$\\eps$": "ε"}
    for b in re.findall(r"\\begin\{grammaire\}(.*?)\\end\{grammaire\}", s, re.S):
        g = None
        for l in b.split("\n"):
            if "$\\fl$" in l:
                g, l = l.split("$\\fl$", 1)
                g = g.strip()
            elif not l.strip().startswith("|"):
                continue
            for d in l.strip().strip("|").split("|"):
                P.add((g, tuple(x for x in (nom.get(y, y) for y in d.split()) if x != "ε")))
    return P


def balise(m):
    k, *a = m.group(1).split(" ")
    if k == "C":
        return code(a[0])
    if k == "OUT":
        return "\\begin{sortie}\n" + execute(a[0]) + "\n\\end{sortie}"
    if k == "LEC":
        return detail.lecture(*a)
    if k == "COURT":
        return figures.lecture(a[0], a[1])
    if k == "DER":
        return detail.derive(a[0], a[1:])
    if k == "DET":
        return detail.determinise(a[0])
    if k == "MOORE":
        return detail.moore(a[0])
    if k == "AP":
        return detail.pile(a[0], a[1])
    if k == "MT":
        return detail.ruban(a[0], a[1])
    if k == "DERC":
        return detail.derive_c(a[0], a[1:], regles_du(m.string))
    if k == "ARBREC":
        return arbre(" ".join(a), 1.75, True)
    if k == "ARBRE":
        return arbre(" ".join(a))
    raise ValueError(m.group(0))


def chapitre(f, l):
    s = f.read_text(encoding="utf-8")
    # un titre reste avec le programme ou l'exercice qui le suit
    s = re.sub(r"(\\far\{[^\n]*\n(?:(?!@|\\far|\\begin)[^\n]*\n){0,5}@C )", r"\\Needspace*{22\\baselineskip}\1", s)
    s = re.sub(r"(\\begin\{mithal\}[^\n]*\n\\fig)", r"\\Needspace*{16\\baselineskip}\n\1", s)   # titre + dessin ensemble
    s = re.sub(r"(\\qism\{(?:Exercices|Exercises|تمارين)\})", r"\\Needspace*{24\\baselineskip}\1", s)
    s = re.sub(r"@([A-Z]+ [^@\n]*)@", balise, s)
    if l == "fr":
        s = re.sub(r"(?<=[^\s&{]) ([?!;:»])(?=[\s.,)}|]|$)", r"~\1", s)      # espace insécable, sauf dans le code
        s = re.sub(r"(\\begin\{(ccode|sortie|grammaire|commande)\}.*?\\end\{\2\})", lambda m: m.group(1).replace("~", " "), s, flags=re.S)
        s = s.replace("« ", "«~")
    d = ICI / "Courses" / l / "chapitres"
    d.mkdir(parents=True, exist_ok=True)
    (d / f.name).write_text(s, encoding="utf-8")


if __name__ == "__main__":
    # python3 gen.py [fr en ar] [ch3 ch7]   (sans chapitre : tout, avec les figures)
    chaps = [a for a in sys.argv[1:] if a.startswith("ch")]
    for l in [a for a in sys.argv[1:] if a not in chaps] or ["fr", "en", "ar"]:
        langue.fixe(l)
        if not chaps:
            figures.tout()
        for f in sorted((ICI / "sources" / l).glob("ch*.tex")):
            if not chaps or f.stem.split("_")[0] in chaps:
                chapitre(f, l)
