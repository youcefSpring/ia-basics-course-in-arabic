"""Raccourcis pour écrire les chapitres. Chaque fichier de contenu est écrit dans UNE langue ; les mots fixes sont ici."""
from langue import LANG, tr
from gen import T, cards, code, comp, mindmap, quiz, steps, text
from stories import (box, codelines, icon, key, pc, person, phone, printer, probleme, say, sheet, tag, terminal, think)  # noqa: F401
from anime import BADGE, DEF, DEVINE, FIG, FILM, MISSION, PONT, SOL, TOI  # noqa: F401
from graph import *  # noqa: F401,F403
from graph import verifie, nb  # noqa: F401
from langue import noms  # noqa: F401
import art

XL = "\\fontsize{26}{26}\\selectfont"
tt = lambda v: v if isinstance(v, dict) else T(v)


def P(x=-14, c="soleil", f="joie", a=("bas", "avant")):
    return lambda L: person(x, c, "barbe", f, arms=a)


def I(x, y, n, c="prune", s=XL):
    return lambda L: icon(x, y, n, c, s)


def S(t, x=-12.5, w=50, m=say):
    """Bulle ; x : la bouche."""
    return lambda L: m(0, 30.5, w, 10 if "\n" in t else 8, T(t), (x, 20.8), L)


def R(t, x=-12.5, w=50):
    """Bulle de pensée."""
    return S(t, x, w, think)


def E(x, y, t, c="prune"):
    return lambda L: tag(x, y, T(t), L, c)


def G(*fs):
    return lambda L: "".join(f(L) for f in fs)


def TERM(x, *l, w=27):
    return lambda L: terminal(x, [noms(x) for x in l], w)


def BD(titre, prob, d1, sol, d2, note=None, decor="bureau"):
    """Chaque sujet commence ici : le problème, puis la solution."""
    return probleme(tt(titre), (T(prob), d1), (T(sol), d2), note=T(note) if note else None, decor=decor)


def TAB(titre, head, *rows, widths=None, ligne=None):
    return comp(tt(titre), [T(h) for h in head], [[T(x) for x in r] for r in rows], widths=widths, lines=[T(ligne)] if ligne else None)


def MAP(titre, centre, *br, note=None, layout="radial"):
    return mindmap(tt(titre), T(centre), [(T(b[0]), T(b[1]), b[2]) for b in br], note=T(note) if note else None, layout=layout)


def STEPS(titre, *it, note=None):
    return steps(tt(titre), [(a, T(h), T(d)) for a, h, d in it], note=T(note) if note else None)


def CARDS(titre, *it, note=None):
    return cards(tt(titre), [(a, "\\" + i, T(h), T(d)) for a, i, h, d in it], note=T(note) if note else None)


def TXT(titre, *l, pic=None):
    return text(tt(titre), [T(x) for x in l], pic=pic)


def Q(q, r, titre=None):
    return quiz(tt(titre or tr("Teste-toi", "Test yourself", "اختبر نفسك")), [T(x) for x in ([q] if isinstance(q, str) else q)], T(r))


def Z(x, y=9, f="joie", w=15):
    """Le robot Zed dans une histoire."""
    return lambda L: f"\\node[inner sep=0pt] at ({x},{y}) {{\\spr{{{art.robot_sprite(f)}}}{{{w}mm}}}};"


def V(s):
    """Vérifie des résultats : « calcul ~ valeur ; ... » à la précision écrite."""
    verifie(s)


def BOSS(question, *lignes, note=None):
    """Le défi final : un exercice d'examen, ligne par ligne."""
    return SOL(tr("Défi final", "Final challenge", "التحدّي الأخير"), question, *lignes, note=note)


def PROG(titre, src, *l, avant=""):
    """Un vrai programme C : compilé, exécuté, sa sortie est affichée. avant : lignes nécessaires mais cachées."""
    import subprocess
    import tempfile
    src = noms(src.strip("\n"))
    with tempfile.TemporaryDirectory() as d:
        open(d + "/a.c", "w").write("#include <stdio.h>\n#include <stdlib.h>\n#include <math.h>\n" + noms(avant) + "\n" + src + ("\nFIN" if "define FIN" in avant else "") + "\n")
        subprocess.run(["gcc", "-Wall", "-Wextra", "-Werror", "-O2", d + "/a.c", "-o", d + "/a", "-lm"], check=True)
        s = subprocess.run([d + "/a"], capture_output=True, text=True, check=True).stdout.rstrip("\n")
    return code(tt(titre), [T(x) for x in l], src, out=s, badge="C")
