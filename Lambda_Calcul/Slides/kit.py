"""Raccourcis pour écrire les chapitres (français seulement)."""
from gen import T, cards, code, comp, mindmap, quiz, steps, text
from stories import (box, codelines, icon, key, pc, person, phone, printer, probleme, say, sheet, tag, terminal, think)  # noqa: F401
from anime import ARBRE, CALC, CHAINE, LIENS, MACHINE, PY, RED, toile  # noqa: F401
from calcul import affirme, alpha, church, ecrit, ens, evalue, forme_normale, lire, principal, redex, suite, tex, typ, vl, VL  # noqa: F401
import calcul  # noqa: F401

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
    return lambda L: terminal(x, list(l), w)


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


def Q(q, r, *verif, titre="Teste-toi"):
    """Question / réponse ; verif : ce que le programme vérifie (vrai ou faux)."""
    for v in verif:
        affirme(v, f"quiz : {q}")
    return quiz(tt(titre), [T(x) for x in ([q] if isinstance(q, str) else q)], T(r))


def nf(t, but, n=None, defs=None):
    """t a pour forme normale but (en n étapes, comptées par le réducteur du cours)."""
    r, k = forme_normale(t, defs)
    return r is not None and alpha(r, but, defs) and (n is None or n == k)
