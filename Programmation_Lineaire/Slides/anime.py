"""Diapos propres à ce module : pont, définition, calcul ligne par ligne, graphique construit clic par clic, simplexe animé.
Les nombres viennent de ../outils (problemes.py, figures.py), déjà comparés avec scipy."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "outils"))
import figures as fg  # noqa: E402
from langue import LANG, gd, tr  # noqa: E402
from gen import T, WARN, esc, md, vis  # noqa: E402
from problemes import P  # noqa: E402
from simplexe import par, tex  # noqa: E402

RENDUS = {}
f_ = lambda s: md(s, LANG)
AR = LANG == "ar"
vg = tr(", ", ", ", "، ")
RET = tr("À retenir", "Remember", "تذكّر")


def para(s, w):
    """Un texte centré dans un dessin ; en arabe il va de droite à gauche."""
    return rf"\begin{{minipage}}{{{w}mm}}\centering\setRTL {s}\end{{minipage}}" if AR else s


def mot(s):
    return rf"\RTLt{{{s}}}"


def genre(k):
    def deco(f):
        RENDUS[k] = f
        return f
    return deco


def rendre(sl, L, titre):
    return RENDUS[sl["k"]](sl, titre)


def toile(s):
    s = "\\begin{tikzpicture}[remember picture, overlay, x=1mm, y=1mm, shift={([yshift=-42.75mm]current page.north)}]\n" + s + "\n\\end{tikzpicture}"
    return "\\LTRt{\\sensG " + s + "}" if AR else s


def note(k, n, t):
    if vis(t) > 165:
        WARN.append(f"note trop longue ({vis(t)}) : {t}")
    return rf"\noteetape{{{k}}}{{{n}}}{{{f_(t)}}}"


def cadre(titre, corps):
    return rf"\begin{{frame}}[t]{{{titre}}}" + "\n" + corps + "\n\\end{frame}\n"


def pages(titre, corps):
    return cadre(titre, "\n".join(f"\\only<{i}>{{%\n{p}}}" for i, p in enumerate(corps, 1)))


def boite(y, w, h, corps, font=r"\normalsize"):
    return rf"\node[inner sep=0pt] at (0,{y}) {{\adjustbox{{max width={w}mm, max totalheight={h}mm}}{{{font}{corps}}}}};"


def PART(n, titre, sous):
    return dict(k="PART", title=T(titre), n=n, sous=sous)


@genre("PART")
def _part(sl, titre):
    s = (rf"\node[text=lavande!60!prune, font=\fontsize{{60}}{{60}}\selectfont\bfseries] at (0,14) {{{sl['n']}}};\node[text=prune, font=\huge\bfseries] at (0,-8) {{{mot(titre)}}};"
         rf"\node[text=gris, font=\large] at (0,-20) {{{mot(f_(sl['sous']))}}};")
    return "\\begin{frame}[plain]\n" + toile(s) + "\n\\end{frame}\n"


def couleurs(l):
    """[c:x] en rouge, [m:x] en vert, [b:x] en bleu : même couleur à gauche et à droite = même chose."""
    out = ""
    for q in re.split(r"(\[[cmb]:[^\]]*\])", l):
        t = q[3:-1] if re.match(r"\[[cmb]:", q) else q
        t = t.replace("%", r"\%").replace("_", r"\_") if AR else esc(t).replace(" ", "~")
        out += rf"{{\color{{{dict(c='corail', m='menthe!70!black', b='bleu!85!black')[q[1]]}}}\bfseries {t}}}" if re.match(r"\[[cmb]:", q) else t
    return out


def PONT(titre, c, m, lien, gauche=tr("Je connais", "I know", "أعرف"), droite=tr("Le mot nouveau", "The new word", "الكلمة الجديدة")):
    """À gauche ce qui est connu, à droite la même chose en maths (clic 2), puis le lien (clic 3)."""
    return dict(k="PONT", title=T(titre), c=c, m=m, lien=lien, g=gauche, d=droite)


@genre("PONT")
def _pont(sl, titre):
    def bo(x, mot_, col, fond, corps):
        mot_ = mot(mot_)
        return (rf"\node[draw={col}!60, fill={fond}, line width=.9pt, rounded corners=2.5mm, minimum width=66mm, minimum height=42mm] at ({x},-1) {{\adjustbox{{max width=60mm, max totalheight=33mm}}{{{corps}}}}};"
                rf"\node[fill={col}, text=white, rounded corners=1.2mm, inner xsep=2.5mm, inner ysep=.8mm, font=\footnotesize\bfseries] at ({x},20) {{{mot_}}};")
    g = (r"\normalsize\begin{tabular}{@{}r@{}}" if AR else r"\ttfamily\normalsize\begin{tabular}{@{}l@{}}") + r"\\[1mm] ".join(mot(couleurs(l)) for l in sl["c"]) + r"\end{tabular}"
    d = r"\Large\renewcommand{\arraystretch}{1.35}\begin{tabular}{@{}c@{}}" + r"\\ ".join(f"$\\displaystyle {l}$" for l in sl["m"]) + r"\end{tabular}"
    u = -1 if AR else 1            # en arabe, on commence à droite
    s = bo(-39 * u, sl["g"], "gris", "white", g)
    s += rf"\visible<2->{{\draw[-{{Stealth[length=3.4mm]}}, line width=2pt, prune] ({-4.5 * u},-1) -- ({4.5 * u},-1);{bo(39 * u, sl['d'], 'prune', 'lavande!45', d)}}}"
    return cadre(titre, toile(s) + rf"\only<3->{{\retenir{{{tr('Le lien', 'The link', 'الرابط')}}}{{{f_(sl['lien'])}}}}}")


def DEF(titre, idee, formule, lire):
    """D'abord l'idée en mots, puis la règle (clic 2), puis comment la lire (clic 3)."""
    return dict(k="DEF", title=T(titre), i=idee, f=formule, r=lire)


@genre("DEF")
def _def(sl, titre):
    f = sl["f"] if isinstance(sl["f"], (list, tuple)) else [sl["f"]]
    b = r"\begin{tabular}{@{}l@{}}" + r"\\ ".join(f"$\\displaystyle {x}$" for x in f) + r"\end{tabular}"
    s = (rf"\node[font=\large, text width=138mm, align=flush center] at (0,17) {{{para(f_(sl['i']), 138)}}};"
         rf"\visible<2->{{\node[draw=prune!40, fill=lavande!45, rounded corners=2.5mm, minimum width=140mm, minimum height=28mm] at (0,-5) {{\adjustbox{{max width=132mm, max totalheight=23mm}}{{\LARGE\renewcommand{{\arraystretch}}{{1.25}}{b}}}}};}}"
         rf"\visible<3->{{\node[text=gris, font=\normalsize, text width=140mm, align=flush center] at (0,-28) {{{para(f_(sl['r']), 140)}}};}}")
    return cadre(titre, toile(s))


def SOL(titre, question, *L, note=None):
    """La question, puis une ligne de calcul par clic : (gauche, signe et droite, raison)."""
    if len(L) > 6:
        raise SystemExit(f"trop de lignes : {titre}")
    return dict(k="SOL", title=T(titre), q=question, L=L, note=note)


@genre("SOL")
def _sol(sl, titre):
    n = len(sl["L"])
    v = lambda i, t: rf"\visible<{i + 1}->{{{t}}}"
    c = r"\renewcommand{\arraystretch}{1.45}\begin{tabular}{@{}r@{\ }l@{\hspace{9mm}}l@{}}" + r"\\ ".join(
        v(i, rf"$\displaystyle {a}$") + " & " + v(i, rf"$\displaystyle {b}$") + " & " + v(i, r"\normalsize\color{gris}" + mot(f_(r))) for i, (a, b, r) in enumerate(sl["L"], 1)) + r"\end{tabular}"
    b = toile(rf"\node[font=\large, text width=142mm, align=flush center] at (0,22.5) {{{para(f_(sl['q']), 142)}}};" + boite(-6.5, 142, 43, c, r"\large"))
    if sl["note"]:
        b += rf"\only<{n + 1}->{{\retenir{{{RET}}}{{{f_(sl['note'])}}}}}"
    return cadre(titre, b)


def FIG(titre, nom, ret, h=50):
    """Une figure du cours, puis (clic 2) ce qu'il faut retenir."""
    return dict(k="FIG", title=T(titre), nom=nom, ret=ret, h=h)


@genre("FIG")
def _fig(sl, titre):
    return cadre(titre, toile(boite(1, 142, sl["h"], fg.FIG[sl["nom"]]().rstrip("%\n"), "")) + rf"\only<2->{{\retenir{{{RET}}}{{{f_(sl['ret'])}}}}}")


def GRAPHE(titre, C, noms, X, Y, *etapes, **kw):
    """etapes : (nombre de contraintes tracées, options de figures.region, note)."""
    return dict(k="GRAPHE", title=T(titre), a=(C, noms, X, Y), e=etapes, kw=kw)


@genre("GRAPHE")
def _graphe(sl, titre):
    C, noms, X, Y = sl["a"]
    p = []
    for i, (n, o, t) in enumerate(sl["e"], 1):
        fig = fg.region(C[:n], noms[:n], X, Y, **{**dict(larg=74, haut=42, points=False), **sl["kw"], **o})
        # la fenêtre a toujours la même taille : le dessin ne bouge pas d'un clic à l'autre
        fig = fig.replace("\n\\end{tikzpicture}", rf"\path[use as bounding box] ([xshift=-7mm,yshift=-6mm]0,0) rectangle ([xshift=62mm,yshift=7mm]{X},{Y});" + "\n\\end{tikzpicture}").rstrip("%\n")
        p.append(toile(rf"\node[inner sep=0pt] at (0,0) {{{fig}}};") + note(i, len(sl["e"]), t))
    return pages(titre, p)


def SIMPLEXE(titre, nom, i, fin=None):
    """Le tableau i : je regarde, je choisis, je divise, je trouve le pivot. fin : la note du dernier tableau."""
    return dict(k="SIMPLEXE", title=T(titre), p=P[nom], i=i, fin=fin)


@genre("SIMPLEXE")
def _simplexe(sl, titre):
    p, i = sl["p"], sl["i"]
    t, x = p.H[i], lambda j: f"$x_{p.noms[j][2:]}$"
    neg_ = tr(" Y a-t-il un négatif ?", " Is there a negative one?", " هل يوجد عدد سالب؟")
    lis = lambda l: vg.join(l) + "."
    if t["piv"] is None and p.fin == "optimal":
        N = [(0, tr("Je lis la dernière ligne.", "I read the last row.", "أقرأ السطر الأخير.") if p.met == "primal" else tr("Je lis la colonne $b$.", "I read column $b$.", "أقرأ العمود $b$.")),
             (0, sl["fin"] or (tr("Tous les $E_j$ sont positifs ou nuls : **c'est fini, c'est optimal**.", "All $E_j$ are positive or zero: **it is finished, it is optimal**.", "كلّ $E_j$ موجبة أو معدومة: **انتهينا، هذا هو الحلّ الأمثل**.") if p.met == "primal"
                               else tr("Tous les $b$ sont positifs ou nuls : **c'est fini, c'est optimal**.", "All $b$ are positive or zero: **it is finished, it is optimal**.", "كلّ $b$ موجبة أو معدومة: **انتهينا، هذا هو الحلّ الأمثل**.")))]
    elif p.met == "primal":
        k = t["k"]
        ek, g = f"${tex(t['E'][k])}$", f"${tex(-t['E'][k])}$"
        N = [(0, tr("Je lis la dernière ligne : ", "I read the last row: ", "أقرأ السطر الأخير: ") + lis(p.E_(t, j) for j in range(len(p.c)) if j not in t["B"]) + neg_),
             (1, tr(f"{ek} est le plus petit : {x(k)} **entre**. Si {x(k)} augmente de 1, ${p.obj}$ gagne {g}.", f"{ek} is the smallest: {x(k)} **enters**. If {x(k)} goes up by 1, ${p.obj}$ gains {g}.", f"{ek} هو الأصغر: {x(k)} **يدخل**. إذا زاد {x(k)} بمقدار 1، يربح ${p.obj}$ مقدار {g}."))]
        if t["piv"] is None:
            N.append((1, sl["fin"] or tr(f"Aucune case positive dans la colonne de {x(k)} : $Z$ **grandit sans fin**.", f"No positive cell in the column of {x(k)}: $Z$ **grows without end**.", f"لا توجد خانة موجبة في عمود {x(k)}: $Z$ **يكبر بلا نهاية**.")))
        else:
            r = t["piv"][0]
            q, xo, pv = f"${tex(t['th'][r])}$", x(t["B"][r]), f"${tex(t['A'][r][k])}$"
            N += [(2, tr("Je divise $b$ par les cases positives de la colonne : ", "I divide $b$ by the positive cells of the column: ", "أقسم $b$ على الخانات الموجبة في العمود: ") + lis(rf"${tex(t['b'][a])}\div{par(t['A'][a][k])}={tex(v)}$" for a, v in enumerate(t["th"]) if v is not None)),
                  (3, tr(f"Le plus petit est {q} : {xo} **sort**. Le pivot est {pv}.", f"The smallest is {q}: {xo} **leaves**. The pivot is {pv}.", f"الأصغر هو {q}: {xo} **يخرج**. المحور هو {pv}."))]
    elif p.force and i == 0:
        r, k = p.force
        ek, xo, pv = f"${tex(t['E'][k])}$", x(t["B"][r]), f"${tex(t['A'][r][k])}$"
        N = [(0, tr("Ni $b$ ni les $E_j$ ne sont bons. J'utilise la ligne ajoutée.", "Neither $b$ nor the $E_j$ are good. I use the added row.", "لا $b$ جيّد ولا $E_j$. أستعمل السطر المضاف.")),
             (1, tr(f"{ek} est le plus négatif : {x(k)} **entre**.", f"{ek} is the most negative: {x(k)} **enters**.", f"{ek} هو الأصغر: {x(k)} **يدخل**.")),
             (3, tr(f"Je choisis exprès la ligne ajoutée : {xo} **sort**. Le pivot est {pv}.", f"I choose the added row on purpose: {xo} **leaves**. The pivot is {pv}.", f"أختار عمدًا السطر المضاف: {xo} **يخرج**. المحور هو {pv}."))]
    else:
        r = t["r"]
        br, xo = f"${tex(t['b'][r])}$", x(t["B"][r])
        N = [(0, tr("Les $E_j$ sont bons ($\\geq 0$). Je lis la colonne $b$ : ", "The $E_j$ are good ($\\geq 0$). I read column $b$: ", "كلّ $E_j\\geq 0$: جيّدة. أقرأ العمود $b$: ") + lis(f"${p.noms[j]}={tex(t['b'][a])}$" for a, j in enumerate(t["B"])) + neg_),
             (1, tr(f"{br} est le plus négatif : {xo} **sort** de la base.", f"{br} is the most negative: {xo} **leaves** the basis.", f"{br} هو الأصغر: {xo} **يخرج** من الأساس."))]
        if t["piv"] is None:
            N.append((1, sl["fin"] or tr("Aucune case négative dans cette ligne : **aucune solution réalisable**.", "No negative cell in this row: **no feasible solution**.", "لا توجد خانة سالبة في هذا السطر: **لا يوجد حلّ مقبول**.")))
        else:
            k = t["k"]
            q, pv = f"${tex(t['sg'][k])}$", f"${tex(t['A'][r][k])}$"
            N += [(2, tr("Je divise $E_j$ par la case, sans son signe moins : ", "I divide $E_j$ by the cell, without its minus sign: ", "أقسم $E_j$ على الخانة، بدون إشارة الناقص: ") + lis(rf"${tex(t['E'][j])}\div{tex(-t['A'][r][j])}={tex(v)}$" for j, v in enumerate(t["sg"]) if v is not None)),
                  (3, tr(f"Le plus petit est {q} : {x(k)} **entre**. Le pivot est {pv}.", f"The smallest is {q}: {x(k)} **enters**. The pivot is {pv}.", f"الأصغر هو {q}: {x(k)} **يدخل**. المحور هو {pv}."))]
    return pages(titre, [toile(boite(3, 142, 48, r"\renewcommand{\arraystretch}{1.5}" + p.tab(i, st), r"\large")) + note(q, len(N), m) for q, (st, m) in enumerate(N, 1)])


def CALCULS(titre, nom, i):
    """Toutes les cases du tableau suivant, une colonne de calcul par clic."""
    return dict(k="CALCULS", title=T(titre), p=P[nom], i=i)


@genre("CALCULS")
def _calculs(sl, titre):
    corps, fixes = sl["p"].calculs(sl["i"], True)
    lignes = corps.split("\n")
    nb = lignes[0].count("c|") - 1
    out = [lignes[0]]
    for l in lignes[1:-1]:
        q = l[: l.rindex(r"\\")].split(" & ")
        out.append(" & ".join([q[0]] + [rf"\visible<{c}->{{{v}}}" if not v.startswith(r"\ras") else v for c, v in enumerate(q[1:], 1)]) + r"\\ \hline")
    out.append(lignes[-1])
    mots = [tr("Je divise la ligne du pivot par le pivot : la nouvelle ligne a un 1 sur le pivot.", "I divide the pivot row by the pivot: the new row has a 1 on the pivot.", "أقسم سطر المحور على المحور: في السطر الجديد يصبح المحور 1.")] + [tr("J'enlève un multiple de la nouvelle ligne du pivot, pour avoir un 0 dans la colonne.", "I subtract a multiple of the new pivot row, to get a 0 in the column.", "أطرح مضاعفًا لسطر المحور الجديد، لأحصل على 0 في العمود.")] * (nb - 1)
    if fixes:
        mots[-1] += " " + tr(" et ", " and ", " و").join(fixes) + tr(" ne change pas.", " does not change.", " لا يتغيّر.")
    return cadre(titre, toile(boite(3, 142, 49, r"\renewcommand{\arraystretch}{1.35}" + "\n".join(out))) + "".join(rf"\only<{c}>{{{note(c, nb, m)}}}" for c, m in enumerate(mots, 1)))
