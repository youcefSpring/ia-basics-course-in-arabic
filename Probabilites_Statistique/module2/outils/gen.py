"""sources/*.tex (une seule source, trois langues) -> Courses/<langue>/module2 et Series/<langue>/module2_*.tex
⟦fr¦en¦ar⟧ texte    `code` code C dans le texte    0.25 : le point devient une virgule en français
⟪expr⟫ : valeur calculée par Python      %= expr ~ valeur ; ... : vérifie un résultat du cours (à la précision écrite)
@@C dossier/nom [muet] ... @@ : programme C, compilé et exécuté ; le vrai résultat suit (muet : sans le résultat)"""
import math
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
sys.dont_write_bytecode = True
import numpy as np  # noqa: E402
from scipy import stats, integrate, special  # noqa: E402

LANG = os.environ.get("PL_LANG", "fr")
RAC = Path(__file__).resolve().parents[2]
ENV = dict(np=np, st=stats, integ=integrate.quad, sp=special, C=math.comb, fact=math.factorial, sqrt=math.sqrt, exp=math.exp, log=math.log, pi=math.pi, abs=abs, sum=sum,
           cos=math.cos, sin=math.sin, Phi=stats.norm.cdf, z=stats.norm.ppf, inf=math.inf, range=range, round=round, len=len, max=max, min=min, zip=zip, enumerate=enumerate, math=math)
nb = [0, 0]


def pts(f, a, b, n=60):
    """Points d'une courbe pour pgfplots."""
    return " ".join(f"({x:.4f},{f(x):.5f})" for x in np.linspace(a, b, n))


def bat(k, p):
    return " ".join(f"({a},{b:.4f})" for a, b in zip(k, p))


ENV.update(pts=pts, bat=bat)


def choisir(s):
    def f(m):
        p = m[1].split("¦")
        if len(p) < 2:
            raise SystemExit("une seule langue : " + m[0][:80])
        p += [p[1]] * (3 - len(p))
        return p[{"fr": 0, "en": 1, "ar": 2}[LANG]]
    s = re.sub(r"(\\begin\{\w+\})\[(⟦[^⟦⟧]*⟧)\]", r"\1[{\2}]", s)      # un titre peut contenir un crochet
    s = re.sub(r"⟦([^⟦⟧]*)⟧", f, s)
    if "⟦" in s or "⟧" in s:
        raise SystemExit("⟦⟧ mal fermé : " + re.search(r".{0,80}[⟦⟧].{0,80}", s)[0])
    return s


def verifie(t, ou):
    for m in re.finditer(r"^%= (.*)$", t, re.M):
        for x in m[1].split(" ; "):
            e, v = x.rsplit(" ~ ", 1)
            v = v.strip()
            tol = 0.5000001 * 10 ** -len(v.partition(".")[2])
            r = float(eval(e, ENV))
            nb[0] += 1
            if abs(r - float(v)) > tol + 1e-12:
                nb[1] += 1
                print(f"FAUX {ou} : {e} = {r:.6f}, écrit {v}")
    return re.sub(r"^%= .*\n", "", t, flags=re.M)


# noms français des programmes -> anglais (versions anglaise et arabe)
MOTS = dict(w.split(":") for w in """achats:purchases uniforme:uniform ventes:sales ruptures:shortages delai:delay rejet:reject classe:bin som:sum som2:sum2 normale:normal
moyenne:mean ecart:dev couvre:covers visites:visits taux:rate borne:margin""".split())


def code(s):
    """Traduit les noms, puis aligne les commentaires // de lignes voisines."""
    if LANG != "fr":
        s = re.sub(r'"[^"\n]*"|//.*|[A-Za-z_]\w*', lambda m: MOTS.get(m[0], m[0]), s)
    L, i = s.split("\n"), 0
    while i < len(L):
        j = i
        G = []
        while j < len(L) and (m := re.match(r"(.*\S)(\s{2,})(//.*)$", L[j])):
            G.append(m)
            j += 1
        if G:
            w = max(len(m[1]) for m in G) + 3
            if max(w + len(m[3]) for m in G) <= 96:
                L[i:j] = [m[1].ljust(w) + m[3] for m in G]
            else:
                L[i:j] = [m[1] + "  " + m[3] for m in G]
        i = max(j, i + 1)
    return "\n".join(L)


def programme(m):
    nom, *opt = m[1].split()
    src = code(m[2].strip("\n") + "\n")
    d = RAC / ("c_examples" if LANG == "fr" else "c_examples_en") / "module2"
    f = d / (nom + ".c")
    f.parent.mkdir(parents=True, exist_ok=True)
    if LANG != "ar":
        f.write_text(src, encoding="utf-8")
    with tempfile.TemporaryDirectory(dir=os.environ.get("TMPDIR")) as t:
        g = Path(t) / "p.c"
        g.write_text(src, encoding="utf-8")
        subprocess.run(["gcc", "-Wall", "-Wextra", "-Werror", "-O2", str(g), "-o", t + "/p", "-lm"], check=True)
        r = subprocess.run([t + "/p"], capture_output=True, text=True, check=True, timeout=30).stdout
    if os.environ.get("VOIR"):
        print("==", nom, "\n" + r)
    return "\\begin{ccode}%PRET\n" + src + "\\end{ccode}\n" + ("" if "muet" in opt else "\\begin{sortie}\n" + r.rstrip("\n") + "\n\\end{sortie}\n")


E = {"_": r"\_", "%": r"\%", "&": r"\&", "#": r"\#", "$": r"\$", "{": r"\{", "}": r"\}", "\\": r"\textbackslash{}", "'": r"\textquotesingle{}", " ": "~", "^": r"\textasciicircum{}"}
FIX = re.compile(r"\\begin\{(ccode|sortie|commande)\}.*?\\end\{\1\}", re.S)
LONG = r"(?=\s*(?:cm|mm|em|ex|pt|\\linewidth|\\textwidth|\\baselineskip))"


def prose(t):
    t = re.sub(r"``(.+?)''", "“\\1”", t)
    if LANG == "fr":
        garde = []
        def g(m):
            garde.append(m[0])
            return f"\x00{len(garde) - 1}\x01"
        t = re.sub(r"\\begin\{(tikzpicture|axis)\}.*?\\end\{\1\}", g, t, flags=re.S)
        t = re.sub(r"\d*\.\d+" + LONG, g, t)
        t = re.sub(r"(?<=\d)\.(?=\d)", "{,}", t)
        t = re.sub(r" (?=[?;!»])| (?=: ?[\w`$«\\]|:$)|(?<=«) ", "~", t, flags=re.M)
        while "\x00" in t:
            t = re.sub("\x00(\\d+)\x01", lambda m: garde[int(m[1])], t)
        t = re.sub(r"\\nb\{([^}]*)\}", lambda m: r"\ensuremath{" + m[1].replace(".", "{,}") + "}", t)
    t = re.sub(r"\\nb\{([^}]*)\}", r"\\ensuremath{\1}", t)
    if LANG == "ar":
        t = re.sub(r"(?<![\d$\\,{])\d{1,3}(?:\\,\d{3})+", lambda m: r"\ensuremath{" + m[0] + "}", t)
    if LANG == "ar":        # virgule arabe entre deux formules ou après une formule
        t = re.sub(r"(?<=\$),(?=\s)", "،", t)
    return re.sub(r"`([^`\n]+)`", lambda m: r"\py{" + "".join(E.get(c, c) for c in m[1]) + "}", t)


def genere(f):
    t = choisir(f.read_text(encoding="utf-8"))
    t = verifie(t, f.name)
    t = re.sub(r"⟪(.+?)⟫", lambda m: str(eval(m[1], ENV)), t, flags=re.S)
    t = re.sub(r"^@@C ([^\n]*)\n(.*?)^@@$", programme, t, flags=re.S | re.M)
    out, i = [], 0
    for m in FIX.finditer(t):
        out += [prose(t[i:m.start()]), m[0].replace("%PRET", "") if "%PRET" in m[0] or m[1] != "ccode" else code(m[0])]
        i = m.end()
    return "% Fichier produit par module2/outils/gen.py : modifier module2/sources/\n" + "".join(out) + prose(t[i:])


if __name__ == "__main__":
    C, S = RAC / "Courses" / LANG / "module2", RAC / "Series" / LANG
    C.mkdir(parents=True, exist_ok=True)
    tete = "\\documentclass[a4paper,11pt]{article}\n\\newcommand{\\coursLang}{" + LANG + "}\n\\input{%s}\n"
    choix = sys.argv[1:]
    chap = sorted((RAC / "module2/sources").glob("ch*.tex")) + [RAC / "module2/sources/tables.tex"]
    for f in [x for x in chap if x.exists()]:
        if not choix or f.stem in choix:
            (C / f.name).write_text(genere(f), encoding="utf-8")
    for f in sorted((RAC / "module2/sources").glob("serie*.tex")):
        if not choix or f.stem in choix:
            (S / ("module2_" + f.name)).write_text(tete % "../../Courses/style2" + "\\begin{document}\n\\emergencystretch=2em\n" + genere(f) + "\n\\end{document}\n", encoding="utf-8")
    fin = "\\begin{document}\n\\relpenalty=9000\\binoppenalty=9999\\emergencystretch=2em\n"
    (RAC / "Courses" / LANG / "probabilites_statistique_2.tex").write_text(
        tete % "../style2" + fin + "\\couverture{\\Ttitre}{\\Tsoustitre}\n\\renewcommand{\\contentsname}{\\khatt\\Tsommaire}\n{\\ifarabe\\small\\setstretch{.9}\\else\\setstretch{1}\\fi\\small\\tableofcontents}\n\\clearpage\n"
        + "".join(f"\\input{{module2/{f.stem}}}\n" for f in chap if f.exists()) + "\\end{document}\n", encoding="utf-8")
    print(f"{LANG} : {nb[0]} résultats vérifiés, {nb[1]} faux")
    sys.exit(nb[1] > 0)
