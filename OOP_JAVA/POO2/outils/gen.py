"""sources/<langue>/chN.tex -> Courses/<langue>/chapitres/chN.tex : remplace les balises par du vrai code et de vraies sorties.
Les balises gardent les noms français dans les trois langues ; en anglais et en arabe, le programme anglais est pris (anglais.py).
@J ch1/Livraisons@        le programme   (@J ch1/Livraisons 3-9@ : quelques lignes)
@OUT ch1/Livraisons@      sa sortie      (@OUT ch3/EcrireTexte.commandes.txt@ : un fichier créé)
@IMG ch4/Caisse 6@        photo de la fenêtre, largeur en cm
@P boutique/app/Principal@  un fichier du projet en paquets"""
import re
import sys
from pathlib import Path
sys.dont_write_bytecode = True
import java  # noqa: E402

ICI = Path(__file__).resolve().parent.parent


def balise(m, L):
    k, n, *a = m.group(1).split(" ")
    if k in ("J", "P"):
        s = java.lire(n if k == "J" or (ICI / "java" / f"{n}.java").exists() else "paquets/" + n, L).rstrip().split("\n")
        i, j = map(int, a[0].split("-")) if a else (1, len(s))
        return f"\\begin{{javacode}}[{i}]\n" + "\n".join(s[i - 1:j]) + "\n\\end{javacode}"
    if k == "OUT":
        t = java.sortie(n, L)
        assert t, n
        return "\\begin{sortie}\n" + t + "\n\\end{sortie}"
    if k == "IMG":
        return f"\\capture{{{java.photo(n, L)}}}{{{a[0]}}}"
    raise ValueError(m.group(0))


LIT = r"(\\begin\{(javacode|sortie|commande|shell)\}.*?\\end\{\2\})"


def convertit(s, L):
    s = re.sub(r"(\\begin\{mithal\}[^\n]*\n\\fig)", r"\\Needspace*{16\\baselineskip}\n\1", s)
    s = re.sub(r"(\\qism\{(?:Exercices|Exercises|تمارين)\})", r"\\Needspace*{24\\baselineskip}\1", s)
    # solution : le programme sort de l'encadré, il peut alors passer d'une page à l'autre
    s = re.sub(r"\\begin\{hall\}(.*?)\\end\{hall\}", lambda m: (("\\begin{hall}" + m[1].split("@J")[0].rstrip() + "\n\\end{hall}\n") if m[1].split("@J")[0].strip() else "") + "@J" + m[1].split("@J", 1)[1] if "@J" in m[1] else m[0], s, flags=re.S)
    s = re.sub(r"(\\far\{[^\n]*\n(?:(?!@|\\far|\\begin)[^\n]*\n){0,4}(?:@[JP] |\\begin\{(?:center|tamrin)))", r"\\Needspace*{16\\baselineskip}\1", s)
    s = re.sub(r"@((?:J|P|OUT|IMG) [^@\n]*)@", lambda m: balise(m, L), s)
    s = re.sub(r"\\capturein\{(\w+?)_(\w+)\.png\}", lambda m: f"\\capturein{{{java.photo(m[1] + '/' + m[2], L)}}}", s)
    out = []
    for i, p in enumerate(re.split(LIT, s, flags=re.S)):      # texte, bloc, nom du bloc, texte...
        if i % 3 == 0 and L == "fr":
            p = re.sub(r"(?<=[^\s&{]) ([?!;:»])(?=[\s.,)}|]|$)", r"~\1", p).replace("« ", "«~")
        if i % 3 != 2:
            out.append(p)
    return "".join(out)


def tout(src, dst, L):
    dst.mkdir(parents=True, exist_ok=True)
    for f in sorted(src.glob("*.tex")):
        (dst / f.name).write_text(convertit(f.read_text(encoding="utf-8"), L), encoding="utf-8")


if __name__ == "__main__":
    for L in sys.argv[1:] or ["fr", "en", "ar"]:
        tout(ICI / "sources" / L, ICI / "Courses" / L / "chapitres", L)
        tout(ICI / "TP/sources" / L, ICI / "TP" / L / "tps", L)
