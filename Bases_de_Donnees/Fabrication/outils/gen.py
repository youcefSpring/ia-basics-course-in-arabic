"""sources/*.tex (une seule source, trilingue) -> Courses/<langue>/chapitres et Series/<langue>.
⟦fr¦en¦ar⟧ texte   `nom` nom SQL   §σ[prix > 3000](produit)§ algèbre   §§...§§ algèbre encadrée
@@SQL [suite] [cache] [large]   code exécuté dans MySQL, suivi du vrai résultat ; suite : après le bloc précédent ; cache : sans le résultat
@@BARRES  une requête (nom, valeur) -> graphique      @@VUE   exécuté mais seul le résultat est montré      @@TABLES  tables côte à côte (voir base.scene)      @@ termine un bloc"""
import re
import sys
from pathlib import Path
sys.dont_write_bytecode = True
import langue  # noqa: E402
from langue import LANG, alg, choisir, gd, noms  # noqa: E402
import base  # noqa: E402

ICI = Path(__file__).resolve().parent.parent
E = {"_": r"\_", "%": r"\%", "&": r"\&", "#": r"\#", "$": r"\$", "{": r"\{", "}": r"\}", "\\": r"\textbackslash{}", "'": r"\textquotesingle{}", " ": "~"}
histoire = [""]


def math(m):
    s = "$" + alg(m[1]) + "$"
    return r"\LR{" + s + "}" if LANG == "ar" else s


def reponse(r):
    o = []
    for t in r["tables"]:
        o.append(r"\begin{center}\setstretch{1}\adjustbox{max width=\linewidth}{" + gd(base.tableau(t)) + r"}\end{center}")
    m = [x for x in r["msg"] if x]
    if r["err"]:
        m.append(r["err"])
    if m:
        o.append("\\begin{sortie}\n" + "\n".join(m) + "\n\\end{sortie}")
    return "\n".join(o)


def bloc(m):
    genre, *opt = m[1].split()
    corps = m[2].strip("\n")
    if genre == "BARRES":
        return barres(base.table(corps)[1:])
    if genre == "TABLES":
        t = r"\hspace{3mm}".join(rf"\begin{{tabular}}{{@{{}}c@{{}}}}{x}\end{{tabular}}" for x in base.scene(corps))
        return "\\par\\begin{center}\\setstretch{1}\\adjustbox{max width=\\linewidth}{" + gd(t) + "}\\end{center}\n"
    sql = noms(corps)
    r = base.executer(sql, histoire[0] if "suite" in opt else "")
    if r["err"] and "erreur" not in opt:
        raise SystemExit(f"{r['err']}\n{sql}")
    if "erreur" in opt and not r["err"]:
        raise SystemExit("erreur attendue, mais tout va bien :\n" + sql)
    if not r["err"]:
        histoire[0] = (histoire[0] if "suite" in opt else "") + "\n" + sql
    elif "suite" not in opt:
        histoire[0] = ""
    code = "" if genre == "VUE" else "\\begin{sqlc}\n" + base.aligne(sql) + "\n\\end{sqlc}\n"
    return code + ("" if "cache" in opt else reponse(r)) + "\n"


def barres(L):
    """Un petit graphique en barres : (nom, valeur) venus de la base."""
    m = max(float(v) for _, v in L)
    s = "".join(rf"\node[anchor=east,font=\small] at (-2,{-8 * i}) {{{base.tex(n)}}};\fill[{c}!65,rounded corners=1mm] (0,{-8 * i - 2.6}) rectangle ({85 * float(v) / m:.1f},{-8 * i + 2.6});\node[anchor=west,font=\small\bfseries] at ({85 * float(v) / m + 1:.1f},{-8 * i}) {{{v}}};"
                for i, ((n, v), c) in enumerate(zip(L, ["prune", "rose", "menthe", "soleil", "corail", "gris"])))
    return "\\begin{dessin}\\begin{tikzpicture}[x=1mm,y=1mm]" + s + "\\end{tikzpicture}\\end{dessin}\n"


def prose(t):
    t = re.sub(r"``(.+?)''", "“\\1”", t)          # guillemets anglais, avant les `codes`
    if LANG != "fr":
        t = t.replace("{,}", ".")
    if LANG == "ar":
        t = re.sub(r"§,(?=\s|\\)", "§،", t)
    if LANG == "fr":
        t = re.sub(r" (?=[?;!»])| (?=: ?[\w`§$«\\]|:$)|(?<=«) ", "~", t, flags=re.M)
    t = re.sub(r"§§([^§]+)§§", lambda m: "\\begin{formule}$" + alg(m[1]) + "$\\end{formule}", t)
    t = re.sub(r"§([^§]+)§", math, t)
    def code(m):
        s = noms(m[1])
        if len(s) > 45:          # long : sans cadre, pour pouvoir changer de ligne
            c = "".join(E.get(c, c) for c in s).replace("~", " ")
            return (r"\textenglish{\ttfamily\textcolor{prune}{" if LANG == "ar" else r"{\ttfamily\textcolor{prune}{") + c + "}}"
        return r"\py{" + "".join(E.get(c, c) for c in s) + "}"
    return re.sub(r"`([^`\n]+)`", code, t)


def genere(t):
    t = choisir(t)
    t = re.sub(r"@@INCLURE (\S+)\n", lambda m: choisir((ICI / "sources" / m[1]).read_text(encoding="utf-8")), t)
    out, i = [], 0
    for m in re.finditer(r"^@@([A-Z]+[^\n]*)\n(.*?)^@@$|\\begin\{(shell|commande|sortie|ccode|sqlc)\}.*?\\end\{\3\}", t, re.S | re.M):
        out += [prose(t[i:m.start()]), bloc(m) if m[1] else m[0] if m[3] == "shell" else base.aligne(noms(m[0]), "//") if m[3] == "ccode" else noms(m[0])]
        i = m.end()
    return "".join(out) + prose(t[i:])


if __name__ == "__main__":
    C, S = ICI / "Courses" / LANG / "chapitres", ICI / "Series" / LANG
    for d in (C, S):
        d.mkdir(parents=True, exist_ok=True)
    T = "% Fichier produit par outils/gen.py : modifier sources/\n"
    choix = sys.argv[1:]
    for f in sorted((ICI / "sources").glob("*.tex")):
        if f.stem == "installation" or choix and f.stem not in choix:
            continue
        histoire[0] = ""
        t = T + genere(f.read_text(encoding="utf-8"))
        if f.stem.startswith("ch"):
            (C / f.name).write_text(t, encoding="utf-8")
        else:
            (S / f.name).write_text("\\documentclass[a4paper,11pt]{article}\n\\newcommand{\\coursLang}{" + LANG + "}\n\\input{../../Courses/style}\n\\begin{document}\n\\relpenalty=10000\\binoppenalty=10000\\emergencystretch=2em\n" + t + "\n\\end{document}\n", encoding="utf-8")
    sql = ICI.parent / "SQL" / ("français" if LANG == "fr" else "english")
    if LANG != "ar":
        sql.mkdir(parents=True, exist_ok=True)
        (sql / (noms("boutique") + ".sql")).write_text(base.aligne(base.script(), large=200), encoding="utf-8")
