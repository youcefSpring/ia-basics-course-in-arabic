"""Raccourcis pour écrire les chapitres. Chaque fichier de contenu est écrit dans UNE langue ; les mots fixes sont ici."""
from langue import LANG, tr
from gen import T, cards, code, comp, mindmap, quiz, steps, text
from stories import (box, codelines, icon, key, pc, person, phone, printer, probleme, say, sheet, tag, terminal, think)  # noqa: F401
from anime import CALCULS, DEF, FIG, GRAPHE, PART, PONT, SIMPLEXE, SOL  # noqa: F401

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


def Q(q, r, titre=None):
    return quiz(tt(titre or tr("Teste-toi", "Test yourself", "اختبر نفسك")), [T(x) for x in ([q] if isinstance(q, str) else q)], T(r))


def TOI(n, q, r):
    return Q(q, r, titre=tr(f"Leçon {n} : à toi !", f"Lesson {n}: your turn!", f"الدرس {n}: دورك!"))


def VIG(c, l1, l2, bulle):
    """Une petite scène sous le texte : un personnage, son écran, ce qu'il dit."""
    def f(L):
        bul = "\\\\".join(f"\\RTLt{{{b}}}" for b in bulle.split("\n"))
        a, z = ("\\LTRt{", "}") if LANG == "ar" else ("", "")
        return (a + "\\begin{tikzpicture}[remember picture, overlay, x=1mm, y=1mm, shift={([yshift=-79mm]current page.north)}]\n"
                + person(-32, c, "barbe", "joie", arms=("bas", "avant")) + terminal(4, [l1, l2])
                + "\\node[draw=gris, fill=white, line width=.7pt, rounded corners=2mm, align=center, font=\\small, inner sep=2mm] at (44,17) {" + bul + "};\\draw[gris, dashed, line width=.7pt] (29,17) -- (21,17);\n\\end{tikzpicture}" + z)
    return f


def LIGNE(nom, i):
    """La dernière ligne du tableau i + 1, calculée case par case."""
    from problemes import P as Q
    p = Q[nom]
    t = p.H[i]
    from simplexe import par, tex
    L = [(f"E_{{{p.num(j)}}}", f"={p.somme(t, j)}={tex(t['E'][j])}", tr("colonne de ", "column of ", "عمود ") + f"${p.noms[j]}$") for j in range(len(p.c)) if j not in t["B"]]
    L.append((p.obj, "=" + " + ".join(rf"{par(p.c[u])}\cdot {par(v)}" for u, v in zip(t["B"], t["b"])) + f"={tex(t['Z'])}", tr("colonne $b$", "column $b$", "العمود $b$")))
    cb = ", ".join(f"${tex(p.c[j])}$" for j in t["B"])
    ba = ", ".join(f"${p.noms[j]}$" for j in t["B"])
    if LANG == "ar":        # une liste de nombres reste de gauche à droite
        ba, cb = (f"$({','.join(v)})$" for v in ([p.noms[j] for j in t["B"]], [tex(p.c[j]) for j in t["B"]]))
    return SOL(tr(f"La dernière ligne du tableau {i + 1}", f"The last row of table {i + 1}", f"السطر الأخير من الجدول {i + 1}"),
               tr(f"Base : {ba}, donc $c_B$ : {cb}. Règle : $c_B$ fois la colonne, moins $c_j$.", f"Basis: {ba}, so $c_B$: {cb}. Rule: $c_B$ times the column, minus $c_j$.", f"الأساس: {ba}، إذن $c_B$: {cb}. القاعدة: $c_B$ في العمود، ناقص $c_j$."),
               *L, note=tr("sous les variables de la base, $E_j=0$.", "under the basic variables, $E_j=0$.", "تحت متغيّرات الأساس، $E_j=0$."))


def TOUR(nom, i, titre=None):
    """La carte mentale d'un tour : qui entre, qui sort, le pivot, après. Ou bien la réponse."""
    from problemes import P as Q
    p = Q[nom]
    fin = p.H[i]["piv"] is None
    return MAP(titre or (tr("La réponse, en bref", "The answer, in short", "الجواب باختصار") if fin else tr(f"Le tableau {i + 1}, en bref", f"Table {i + 1}, in short", f"الجدول {i + 1} باختصار")),
               tr("La\nréponse", "The\nanswer", "الجواب") if fin else tr("Tableau", "Table", "الجدول") + f"\n{i + 1}", *p.carte(i, True))
