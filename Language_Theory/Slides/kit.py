"""Raccourcis pour écrire les chapitres : scènes (P, I, S, E, G...), tableaux, diapos animées (anime.py)."""
from gen import run, T, text, code, comp, quiz, chain, mindmap, intro, steps, cards, homework
from stories import probleme, story, fiches, person, spy, say, think, phone, sheet, icon, img, tag, terminal, pc, fa, key, box, printer, usb

A, HT, AR_ = ("bas", "avant"), ("bas", "haut"), ("avant", "bas")
XL = "\\fontsize{30}{30}\\selectfont"
SAME = lambda s: T(s, s, s)


def P(x=-12, c="soleil", f="joie", a=A):
    return lambda L: person(x, c, "barbe", f, arms=a, **({"hc": "gris!75"} if c == "gris" else {}))


def I(x, y, n, c="prune", s=XL):
    return lambda L: icon(x, y, n, c, s)


def S(f, e, a, x=-10.5, w=38, h=None, m=say):
    """Bulle ; x : la bouche ; une ou deux lignes."""
    return lambda L: m(0, 30.5, w, h or (10 if "\n" in f else 8), T(f, e, a), (x, 20.8), L)


def E(x, y, f, e=None, a=None, c="prune"):
    return lambda L: tag(x, y, T(f, e, a), L, c)


def G(*fs):
    return lambda L: "".join(f(L) for f in fs)


TERM = lambda x, *l, w=26: (lambda L: terminal(x, list(l), w))
SPY = lambda x=-12: (lambda L: spy(x))
SRV = lambda x=9, c="menthe": I(x, 12, "faServer", c)
Q1 = T("Teste-toi", "Test yourself", "اختبر نفسك")


def Q(lines, answer):
    return quiz(Q1, [T(*l) for l in lines], T(*answer))


def LAB(n, title, *lines):
    return homework(n, T(*title), [T(*l) for l in lines])


def TAB(title, head, *rows, widths=None, lines=None):
    """Tableau : chaque cellule = str (latin, identique partout) ou tuple (fr, en, ar)."""
    t = lambda v: SAME(v) if isinstance(v, str) else T(*v)
    return comp(T(*title), [t(h) for h in head], [[t(c) for c in r] for r in rows], widths=widths,
                lines=[T(*l) for l in lines] if lines else None)


def MAP(title, center, *br, note=None, layout="radial"):
    t = lambda v: SAME(v) if isinstance(v, str) else T(*v)
    return mindmap(T(*title), t(center), [(t(b[0]), t(b[1]), *b[2:]) for b in br], note=T(*note) if note else None, layout=layout)


def STEPS(title, *it, note=None):
    t = lambda v: SAME(v) if isinstance(v, str) else T(*v)
    return steps(T(*title), [(c, t(h), t(d)) for c, h, d in it], note=T(*note) if note else None)


def CARDS(title, *it, note=None):
    t = lambda v: SAME(v) if isinstance(v, str) else T(*v)
    return cards(T(*title), [(c, "\\" + i, t(h), t(d)) for c, i, h, d in it], note=T(*note) if note else None)


def TXT(title, *lines, pic=None):
    return text(T(*title), [T(*l) for l in lines], pic=pic)


def IOS(title, line, src, out="", badge="Cisco IOS"):
    return code(T(*title), [T(*line)] if line else [], src, out, badge=badge)


def STORY(title, *cases, note=None, decor="bureau"):
    return story(T(*title), [(T(*c), d) for c, d in cases], note=T(*note) if note else None, decor=decor)


def PB(title, prob, d1, sol, d2, note=None, decor="bureau"):
    """Chaque sujet commence ici : une petite histoire, le problème puis la solution."""
    return probleme(T(*title), (T(*prob), d1), (T(*sol), d2), note=T(*note) if note else None, decor=decor)


def SB(*a, **k):
    """Bulle large, pour les histoires à deux cases."""
    return S(*a, **{"x": -12.5, "w": 48, **k})


from anime import LEC, AUTO, DER, ARBRES, PILE, TUR, DET, MOORE, CALC, GRAM, PROG  # noqa: E402,F401


def BD(n, titre):
    """La même histoire que dans le cours (../outils/comics.py)."""
    import comics
    p, s, note = comics.BD[n]
    return probleme(T(*titre), (comics.tt(p[0]), p[1]), (comics.tt(s[0]), s[1]), note=comics.tt(note), decor=["bureau", "classe"][n % 2])


def EXO(n, titre, *lines):
    return text(T(f"Exercice {n} : {titre[0]}", f"Exercise {n}: {titre[1]}", f"تمرين {n}: {titre[2]}"), [T(*l) for l in lines])


def SOL(n, *lines, titre=None):
    t = titre or ("solution", "solution", "الحل")
    return text(T(f"Exercice {n} : {t[0]}", f"Exercise {n}: {t[1]}", f"تمرين {n}: {t[2]}"), [T(*l) for l in lines])


def QQ(*paires):
    """Questions / réponses : une diapo par question."""
    return [Q([q], a) for q, a in paires]


def FIN(n, *br):
    """La carte du chapitre."""
    return MAP(("Le chapitre en une carte", "The chapter on one map", "الفصل في خريطة"), (f"Chapitre {n}", f"Chapter {n}", f"الفصل {n}"),
               *[(*b, c) for b, c in zip(br, ["prune", "rose", "menthe", "soleil"])])


def PONT(*lignes):
    """À quoi ça sert dans le cours de Compilation."""
    return TXT(("À quoi ça sert en Compilation ?", "What is it for in Compilation?", "فيمَ يفيد هذا في الترجمة؟"), *lignes)
