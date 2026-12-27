"""Raccourcis pour écrire les chapitres : scènes (P, I, S, E, G...), tableaux, diapos animées (anime.py)."""
from gen import run, T, tx, text, code, comp, quiz, chain, mindmap, intro, steps, cards, homework
from stories import probleme, story, fiches, person, spy, say, think, phone, sheet, icon, img, tag, terminal, pc, fa, key, box, printer, usb

def tt(v):
    """Texte : une chaîne (français seul), un tuple (fr, en, ar) ou déjà un T."""
    return v if isinstance(v, dict) else T(v) if isinstance(v, str) else T(*v)


A, HT, AR_ = ("bas", "avant"), ("bas", "haut"), ("avant", "bas")
XL = "\\fontsize{30}{30}\\selectfont"
SAME = T


def P(x=-12, c="soleil", f="joie", a=A):
    return lambda L: person(x, c, "barbe", f, arms=a, **({"hc": "gris!75"} if c == "gris" else {}))


def I(x, y, n, c="prune", s=XL):
    return lambda L: icon(x, y, n, c, s)


def S(f, e=None, a=None, x=-10.5, w=38, h=None, m=say):
    """Bulle ; x : la bouche ; une ou deux lignes."""
    return lambda L: m(0, 30.5, w, h or (10 if "\n" in f else 8), T(f, e, a), (x, 20.8), L)


def E(x, y, f, e=None, a=None, c="prune"):
    return lambda L: tag(x, y, T(f, e, a), L, c)


def G(*fs):
    return lambda L: "".join(f(L) for f in fs)


TERM = lambda x, *l, w=26: (lambda L: terminal(x, [tx(T(v), L) for v in l], w))
SPY = lambda x=-12: (lambda L: spy(x))
SRV = lambda x=9, c="menthe": I(x, 12, "faServer", c)
Q1 = T("Teste-toi", "Test yourself", "اختبر نفسك")


def Q(lines, answer):
    return quiz(Q1, [tt(l) for l in lines], tt(answer))


def LAB(n, title, *lines):
    return homework(n, tt(title), [tt(l) for l in lines])


def TAB(title, head, *rows, widths=None, lines=None):
    """Tableau : chaque cellule = str (latin, identique partout) ou tuple (fr, en, ar)."""
    t = lambda v: SAME(v) if isinstance(v, str) else tt(v)
    return comp(tt(title), [t(h) for h in head], [[t(c) for c in r] for r in rows], widths=widths,
                lines=[tt(l) for l in lines] if lines else None)


def MAP(title, center, *br, note=None, layout="radial"):
    t = lambda v: SAME(v) if isinstance(v, str) else tt(v)
    return mindmap(tt(title), t(center), [(t(b[0]), t(b[1]), *b[2:]) for b in br], note=tt(note) if note else None, layout=layout)


def STEPS(title, *it, note=None):
    t = lambda v: SAME(v) if isinstance(v, str) else tt(v)
    return steps(tt(title), [(c, t(h), t(d)) for c, h, d in it], note=tt(note) if note else None)


def CARDS(title, *it, note=None):
    t = lambda v: SAME(v) if isinstance(v, str) else tt(v)
    return cards(tt(title), [(c, "\\" + i, t(h), t(d)) for c, i, h, d in it], note=tt(note) if note else None)


def TXT(title, *lines, pic=None):
    return text(tt(title), [tt(l) for l in lines], pic=pic)


def IOS(title, line, src, out="", badge="Cisco IOS"):
    return code(tt(title), [tt(line)] if line else [], src, out, badge=badge)


def STORY(title, *cases, note=None, decor="bureau"):
    return story(tt(title), [(tt(c), d) for c, d in cases], note=tt(note) if note else None, decor=decor)


def PB(title, prob, d1, sol, d2, note=None, decor="bureau"):
    """Chaque sujet commence ici : une petite histoire, le problème puis la solution."""
    return probleme(tt(title), (tt(prob), d1), (tt(sol), d2), note=tt(note) if note else None, decor=decor)


def SB(*a, **k):
    """Bulle large, pour les histoires à deux cases."""
    return S(*a, **{"x": -12.5, "w": 48, **k})


from anime import PROG, IMG, IMGS, TRACE, TERMI, CALC  # noqa: E402,F401


def HIST(titre, prob, sol, note=None):
    """Chaque sujet commence ici. prob, sol = (phrase, lignes de l'écran, bulle) : le problème, puis la solution."""
    c = ["soleil", "menthe", "rose", "prune"][len(titre) % 4]
    d = lambda t, f: G(P(-14, c, f), TERM(10, *t[1]), SB(t[2], m=think if f == "triste" else say))
    return PB(titre, prob[0], d(prob, "triste"), sol[0], d(sol, "joie"), note=note, decor=["bureau", "classe"][len(titre) % 2])


def BD(n, titre):
    """La même histoire que dans le cours (../outils/comics.py)."""
    import sys
    from anime import ICI
    sys.path.insert(0, str(ICI / "outils"))
    import comics
    p, s, note = comics.BD[n]
    return probleme(tt(titre), (comics.tt(p[0]), p[1]), (comics.tt(s[0]), s[1]), note=comics.tt(note), decor=["bureau", "classe"][n % 2])


def _ex(n, t):
    return T(f"Exercice {n} : {t['fr']}", f"Exercise {n}: {t['en']}", f"تمرين {n}: {t['ar']}")


def EXO(n, titre, *lines):
    return text(_ex(n, tt(titre)), [tt(l) for l in lines])


def SOL(n, *lines):
    return text(_ex(n, T("solution")), [tt(l) for l in lines])


def QQ(*paires):
    """Questions / réponses : une diapo par question."""
    return [Q([q], a) for q, a in paires]


def FIN(n, *br):
    """La carte du chapitre."""
    return MAP("Le chapitre en une carte", T(f"Chapitre {n}", f"Chapter {n}", f"الفصل {n}"),
               *[(b[0], b[1], c) for b, c in zip(br, ["prune", "rose", "menthe", "soleil"])])


def PONtt(lignes):
    """À quoi ça sert dans le métier."""
    return TXT("Dans une vraie application", *lignes)
