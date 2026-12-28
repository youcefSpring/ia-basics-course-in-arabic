"""Simplexe exact (fractions, et M symbolique) qui écrit ses tableaux et TOUS ses calculs en LaTeX.
Convention du cours : max Z = c'x, Ax = b, x >= 0 ; E_j = c_B' a_j - c_j ; optimal si tous les E_j >= 0."""
from fractions import Fraction as F

from langue import gd, rl, tr


class N:
    """Un nombre a + k M, où M est « très grand »."""
    __slots__ = ("a", "k")

    def __init__(s, a=0, k=0):
        s.a, s.k = F(a), F(k)

    def __add__(s, o): o = n(o); return N(s.a + o.a, s.k + o.k)
    def __sub__(s, o): o = n(o); return N(s.a - o.a, s.k - o.k)
    def __neg__(s): return N(-s.a, -s.k)
    def __mul__(s, o):
        o = n(o)
        assert not (s.k and o.k), "M x M"
        return N(s.a * o.a, s.a * o.k + s.k * o.a)
    __radd__, __rmul__ = __add__, __mul__
    def __truediv__(s, o): o = n(o); assert not o.k; return N(s.a / o.a, s.k / o.a)
    def __lt__(s, o): o = n(o); return (s.k, s.a) < (o.k, o.a)
    def __le__(s, o): o = n(o); return (s.k, s.a) <= (o.k, o.a)
    def __gt__(s, o): return not s <= o
    def __ge__(s, o): return not s < o
    def __eq__(s, o): o = n(o); return (s.k, s.a) == (o.k, o.a)
    def __hash__(s): return hash((s.a, s.k))
    def __str__(s): return tex(s)


def n(x):
    return x if isinstance(x, N) else N(x)


def fr(x):
    x = F(x)
    return str(x.numerator) if x.denominator == 1 else ("-" if x < 0 else "") + rf"\tfrac{{{abs(x.numerator)}}}{{{x.denominator}}}"


def tex(x):
    x = n(x)
    if not x.k:
        return fr(x.a)
    m = {1: "M", -1: "-M"}.get(x.k, fr(x.k) + "M")
    return m if not x.a else (m + ("+" if x.a > 0 else "") + fr(x.a) if x.k > 0 or x.a < 0 else fr(x.a) + m)


def par(x):
    t = tex(x)
    return f"({t})" if t[0] == "-" or (n(x).k and n(x).a) else t


class PL:
    """noms : noms LaTeX des colonnes ; base : numéros des colonnes de départ."""

    def __init__(s, A, b, c, base, noms, methode="primal", force=None):
        s.obj = "Z"                     # le nom de l'objectif : Z, ou P en phase 1
        s.A = [[n(v) for v in l] for l in A]
        s.b, s.c, s.base, s.noms, s.met = [n(v) for v in b], [n(v) for v in c], list(base), list(noms), methode
        s.H, s.force = [], force        # force : premier pivot imposé (contrainte artificielle)
        s.fin = None
        for i, j in enumerate(s.base):
            assert [l[j].a for l in s.A] == [int(i == k) for k in range(len(s.A))], "la base n'est pas l'identité"
        s.go()

    def E(s, A, base):
        return [sum((s.c[j] * A[i][k] for i, j in enumerate(base)), N()) - s.c[k] for k in range(len(s.c))]

    def go(s):
        A, b, B = s.A, s.b, s.base
        for _ in range(30):
            E = s.E(A, B)
            Z = sum((s.c[j] * b[i] for i, j in enumerate(B)), N())
            t = dict(A=A, b=b, B=B, E=E, Z=Z, piv=None, th=None)
            s.H.append(t)
            if s.force and len(s.H) == 1:
                t["piv"] = s.force
                t["r"], t["k"] = s.force
                A, b, B = s.pivote(A, b, B, *s.force)
                continue
            if s.met == "primal":
                if all(e >= 0 for e in E):
                    s.fin = "optimal"
                    return
                k = min(range(len(E)), key=lambda j: (E[j].k, E[j].a, j))
                t["k"] = k
                th = [b[i] / A[i][k] if A[i][k] > 0 else None for i in range(len(b))]
                t["th"] = th
                if not any(v is not None for v in th):
                    s.fin = "non borné"
                    return
                r = min((i for i in range(len(b)) if th[i] is not None), key=lambda i: (th[i].k, th[i].a, B[i]))
            else:
                if all(v >= 0 for v in b):
                    s.fin = "optimal"
                    return
                r = min(range(len(b)), key=lambda i: (b[i].k, b[i].a, i))
                t["r"] = r
                sg = [E[j] / (-A[r][j]) if A[r][j] < 0 else None for j in range(len(E))]
                t["sg"] = sg
                if not any(v is not None for v in sg):
                    s.fin = "impossible"
                    return
                k = min((j for j in range(len(E)) if sg[j] is not None), key=lambda j: (sg[j].k, sg[j].a, j))
                t["k"] = k
            t["piv"] = (r, k)
            A, b, B = s.pivote(A, b, B, r, k)
        raise SystemExit("trop de tours")

    @staticmethod
    def pivote(A, b, B, r, k):
        p = A[r][k]
        A2 = [[v / p for v in A[r]] if i == r else [A[i][j] - A[i][k] * (A[r][j] / p) for j in range(len(A[i]))] for i in range(len(A))]
        b2 = [b[r] / p if i == r else b[i] - A[i][k] * (b[r] / p) for i in range(len(b))]
        B2 = list(B)
        B2[r] = k
        return A2, b2, B2

    def x(s, t=-1):
        t = s.H[t]
        v = [N()] * len(s.c)
        for i, j in enumerate(t["B"]):
            v[j] = t["b"][i]
        return v

    # ------------------------------------------------------------ LaTeX
    def tableau(s, i):
        return ("\\begin{center}\\adjustbox{max width=\\linewidth}{\\setstretch{1}\\renewcommand{\\arraystretch}{1.45}\n" + gd(s.tab(i)) + "}\\end{center}\n")

    def tab(s, i, stade=3):
        """Le tableau numéro i ; la colonne et la ligne du pivot sont colorées.
        stade (diapos) : 0 rien, 1 le premier choix, 2 les divisions, 3 le deuxième choix et le pivot."""
        t = s.H[i]
        r, k = t["piv"] or (None, None)
        prim = s.met == "primal" or (s.force and i == 0)      # on choisit d'abord la colonne
        if s.met == "primal":
            k = t.get("k") if k is None else k
        else:
            r = t.get("r") if r is None else r
        if stade == 0:
            r = k = None
        elif stade < 3:
            r, k = (None, k) if prim else (r, None)
        th = t["th"] if s.met == "primal" else None
        cache = stade < 2
        m = lambda v, q=None: ("" if q is None else rf"\cellcolor{{{q}}}") + f"${v if isinstance(v, str) else tex(v)}$"
        col = lambda li, j: "soleil!45" if (li, j) == (r, k) and t["piv"] else "soleil!13" if li == r or j == k else None
        n_ = len(s.c)
        L = [r"\begin{tabular}{|c|c|c|" + "c|" * n_ + ("c|" if th else "") + r"}\hline"]
        L.append(r" & & $c_j$ & " + " & ".join(m(v) for v in s.c) + (" &" if th else "") + r"\\ \hline")
        L.append(r"\ras{$c_B$} & \ras{" + rl("Base", "Basis", "الأساس") + r"} & \ras{$b$} & " + " & ".join(rf"\ras{{${v}$}}" for v in s.noms) + (r" & \ras{$\theta$}" if th else "") + r"\\ \hline")
        for a, j in enumerate(t["B"]):
            q = "soleil!13" if a == r else None
            L.append(" & ".join([m(s.c[j], q), m(s.noms[j], q), m(t["b"][a], q)] + [m(v, col(a, u)) for u, v in enumerate(t["A"][a])]
                                + ([("" if q is None else rf"\cellcolor{{{q}}}") + (r"\phantom{0}" if cache else "--" if th[a] is None else f"${tex(th[a])}$")] if th else [])) + r"\\ \hline")
        L.append(r"\multicolumn{2}{|c|}{\cellcolor{lavande}\textbf{$" + s.obj + "$ " + rl("et", "and", "و") + r" $E_j$}} & " + m(t["Z"], "lavande") + " & " + " & ".join(m(v, "soleil!25" if u == k else "lavande") for u, v in enumerate(t["E"])) + (r" & \cellcolor{lavande}" if th else "") + r"\\ \hline")
        if s.met != "primal" and t.get("sg"):
            L.append(r"\multicolumn{3}{|c|}{$\sigma_j$} & " + " & ".join(r"\phantom{0}" if cache else "--" if v is None else f"${tex(v)}$" for v in t["sg"]) + r"\\ \hline")
        return "\n".join(L) + "\n\\end{tabular}"

    def nom(s, j):
        return f"${s.noms[j]}$"

    def calculs(s, i, brut=False):
        """Toutes les cases du tableau i+1, ligne par ligne."""
        t = s.H[i]
        r, k = t["piv"]
        p, A, b = t["A"][r][k], t["A"], t["b"]
        lig = lambda a: [b[a]] + A[a]
        neuve = [v / p for v in lig(r)]
        T = [rf"$L_{r+1}' = L_{r+1} \div {par(p)}$"]
        K = [[rf"${tex(v)}$" if p == 1 else rf"${par(v) if n(v).k and n(v).a else tex(v)}\div {par(p)}=\mathbf{{{tex(w)}}}$" for v, w in zip(lig(r), neuve)]]
        fixes = []
        for a in range(len(b)):
            if a == r:
                continue
            q = A[a][k]
            if q == 0:
                fixes.append(f"$L_{a+1}$")
                continue
            sg, z = ("-", q) if q > 0 else ("+", -q)
            T.append(rf"$L_{a+1}' = L_{a+1} {sg} {'' if z == 1 else par(z)}\,L_{r+1}'$")
            K.append([rf"${tex(v)}{sg}{'' if z == 1 else par(z) + chr(92) + 'cdot '}{par(w)}=\mathbf{{{tex(v - q * w)}}}$" for v, w in zip(lig(a), neuve)])
        o = [r"\begin{tabular}{|c|" + "c|" * len(T) + r"}\hline",
             r"\ras{" + rl("Colonne", "Column", "العمود") + "} & " + " & ".join(rf"\ras{{{t}}}" for t in T) + r"\\ \hline"]
        for c, nom in enumerate(["b"] + s.noms):
            o.append(rf"\cellcolor{{lavande}}$\mathbf{{{nom}}}$ & " + " & ".join(l[c] for l in K) + r"\\ \hline")
        o.append(r"\end{tabular}")
        if brut:
            return "\n".join(o), fixes
        o = [r"\begin{center}\adjustbox{max width=\linewidth}{\setstretch{1}\small\renewcommand{\arraystretch}{1.5}" + gd("\n".join(o)) + r"}\end{center}"]
        return "\n".join(o) + "\n"

    def somme(s, t, j):
        """E_j écrit en entier : c_B . a_j - c_j."""
        A = [t["A"][i][j] for i in range(len(t["b"]))]
        return " + ".join(rf"{par(s.c[u])}\cdot {par(v)}" for u, v in zip(t["B"], A)) + f" - {par(s.c[j])}"

    def estim(s, i):
        """Le calcul de chaque E_j hors base du tableau i."""
        t = s.H[i]
        o = [rf"E_{{{s.noms[j][2:]}}} &= {s.somme(t, j)} = {tex(t['E'][j])}" for j in range(len(s.c)) if j not in t["B"]]
        z = " + ".join(rf"{par(s.c[u])}\cdot {par(v)}" for u, v in zip(t["B"], t["b"]))
        return "\\[\\begin{aligned}\n" + "\\\\\n".join(o + [rf"{s.obj} &= {z} = {tex(t['Z'])}"]) + "\n\\end{aligned}\\]\n"

    def point(s, i, k=None):
        v = s.x(i)
        k = k or len(v)
        return "(" + ",\\ ".join(tex(a) for a in v[:k]) + ")"

    # ---------------------------------------------------------- les étapes, sans rien laisser deviner
    def num(s, j):
        return s.noms[j][2:]

    def E_(s, t, j):
        return rf"$E_{{{s.num(j)}}}={tex(t['E'][j])}$"

    def base_(s, t):
        return "$(" + ",".join(s.noms[j] for j in t["B"]) + ")$"

    @staticmethod
    def liste(l):
        return l[0] if len(l) == 1 else tr(", ", ", ", "، ").join(l[:-1]) + tr(" et ", " and ", " و ") + l[-1]

    @staticmethod
    def mille(vals):
        """Comparer des nombres avec M : on les calcule avec M = 1000."""
        vals = list(dict.fromkeys(n(v) for v in vals))
        if len(vals) < 2 or not any(v.k for v in vals):
            return ""
        def un(v):
            if not v.k:
                return tr(f"${tex(v)}$ reste ${tex(v)}$", f"${tex(v)}$ stays ${tex(v)}$", f"${tex(v)}$ يبقى ${tex(v)}$")
            q = v.a + 1000 * v.k
            c = f"${q}$" if q.denominator == 1 else tr("environ ", "about ", "حوالي ") + f"${round(q)}$"
            return tr(f"${tex(v)}$ vaut {c}", f"${tex(v)}$ is {c}", f"${tex(v)}$ يساوي {c}")
        return tr(" Pour comparer, je prends $M=1000$ : ", " To compare, I take $M=1000$: ", " للمقارنة، آخذ $M=1000$: ") + tr(", ", ", ", "، ").join(map(un, vals)) + "."

    @staticmethod
    def range_(vals):
        """8 < 9 < 21 : la comparaison, écrite."""
        o = sorted(vals, key=lambda v: (n(v).k, n(v).a))
        return "$" + tex(o[0]) + "".join(("=" if u == v else "<") + tex(v) for u, v in zip(o, o[1:])) + "$"

    @staticmethod
    def pas(it, debut=1):
        return f"\\begin{{pasapas}}[start={debut}]\n" + "\n".join("\\item " + z for z in it) + "\n\\end{pasapas}\n"

    def carte(s, i, court=False):
        """Le résumé du tour en quatre idées : (titre, détail, couleur). court : pour les diapos, une idée par ligne."""
        t, x = s.H[i], s.nom
        vg = tr(", ", ", ", "، ")
        car = "\n" if court else tr(", car ", ", because ", "، لأنّ ")
        if t["piv"] is None and s.fin == "optimal":
            hors = [x(j) for j in range(len(s.c)) if j not in t["B"]]
            tE = tr("tous les $E_j\\geq 0$", "all $E_j\\geq 0$", "كلّ $E_j\\geq 0$")
            tb = tr("tous les $b\\geq 0$", "all $b\\geq 0$", "كلّ $b\\geq 0$") + (tr("\net ", "\nand ", "\nو") if court else tr(", et ", ", and ", "، و")) + tE
            return [(tr("Pourquoi stop ?", "Why stop?", "لماذا نتوقّف؟"), tE if s.met == "primal" else tb, "menthe"),
                    (tr("Dans la base", "In the basis", "في الأساس"), vg.join(f"${s.noms[j]}={tex(t['b'][a])}$" for a, j in enumerate(t["B"])), "prune"),
                    (tr("Hors base", "Outside the basis", "خارج الأساس"), vg.join(hors) + (tr(" valent 0", " are 0", " تساوي 0") if len(hors) > 1 else tr(" vaut 0", " is 0", " يساوي 0")), "rose"),
                    (tr("La valeur", "The value", "القيمة"), f"${s.obj}={tex(t['Z'])}$", "soleil")]
        if t["piv"] is None:
            return None
        r, k = t["piv"]
        u = s.H[i + 1]
        ptE = lambda: f"{x(k)}{car}" + tr(f"${tex(t['E'][k])}$ est le plus petit $E_j$", f"${tex(t['E'][k])}$ is the smallest $E_j$", f"${tex(t['E'][k])}$ هو أصغر $E_j$")
        ptd = lambda v: tr(f"${tex(v)}$ est la plus petite division", f"${tex(v)}$ is the smallest division", f"${tex(v)}$ هو أصغر قسمة")
        if s.force and i == 0:
            e, o = ptE(), f"{x(t['B'][r])}{chr(10) if court else vg}" + tr("la ligne ajoutée exprès", "the row added on purpose", "السطر المضاف عمدًا")
        elif s.met == "primal":
            e, o = ptE(), f"{x(t['B'][r])}{car}{ptd(t['th'][r])}"
        else:
            e, o = f"{x(k)}{car}{ptd(t['sg'][k])}", f"{x(t['B'][r])}{car}" + tr(f"${tex(t['b'][r])}$ est le plus petit $b$", f"${tex(t['b'][r])}$ is the smallest $b$", f"${tex(t['b'][r])}$ هو أصغر $b$")
        entre, sort = (tr("Qui entre ?", "Who enters?", "من يدخل؟"), e, "menthe"), (tr("Qui sort ?", "Who leaves?", "من يخرج؟"), o, "corail")
        dp, et = ("\n", "\n") if court else (tr(" : ", ": ", ": "), tr(", et ", ", and ", "، و"))
        return ([entre, sort] if s.met == "primal" or (s.force and i == 0) else [sort, entre]) + [
            (tr("Le pivot", "The pivot", "المحور"), f"${tex(t['A'][r][k])}${dp}" + tr(f"ligne $L_{r+1}$, colonne de {x(k)}", f"row $L_{r+1}$, column of {x(k)}", f"السطر $L_{r+1}$، عمود {x(k)}"), "soleil"),
            (tr("Après", "After", "بعد ذلك"), tr("base ", "basis ", "الأساس ") + s.base_(u) + et
             + tr(f"${s.obj}$ passe de ${tex(t['Z'])}$ à ${tex(u['Z'])}$", f"${s.obj}$ goes from ${tex(t['Z'])}$ to ${tex(u['Z'])}$", f"${s.obj}$ ينتقل من ${tex(t['Z'])}$ إلى ${tex(u['Z'])}$"), "prune")]

    def dessin(s, i):
        c = s.carte(i)
        if not c:
            return ""
        titre = tr("La réponse", "The answer", "الجواب") if s.H[i]["piv"] is None else tr(rf"Tableau {i+1} \\ en bref", rf"Table {i+1} \\ in short", rf"الجدول {i+1} \\ باختصار")
        return "\\carteetoile{" + titre + "}{" + ", ".join(f"{q}/{{{a}}}/{{{b}}}" for a, b, q in c) + "}\n"

    def ligneE(s, i, court=False):
        """D'où vient la dernière ligne du tableau i."""
        t = s.H[i]
        cb = ",\\ ".join(tex(s.c[j]) for j in t["B"])
        ba = s.base_(t)
        if court:
            return tr(f"La base est {ba}, donc $c_B=({cb})$. Même règle : $c_B$ fois la colonne, moins $c_j$ ; et 0 sous la base.",
                      f"The basis is {ba}, so $c_B=({cb})$. Same rule: $c_B$ times the column, minus $c_j$; and 0 under the basis.",
                      f"الأساس هو {ba}، إذن $c_B=({cb})$. نفس القاعدة: $c_B$ في العمود، ناقص $c_j$؛ و0 تحت الأساس.") + "\n" + s.estim(i)
        return (tr(f"La base est {ba}. Je recopie leurs nombres $c_j$ : $c_B=({cb})$. ", f"The basis is {ba}. I copy their numbers $c_j$: $c_B=({cb})$. ", f"الأساس هو {ba}. أنقل أعداد $c_j$ الخاصّة بها: $c_B=({cb})$. ")
                + tr(f"Pour chaque colonne : je multiplie case par case avec $c_B$, j'ajoute, puis j'enlève $c_j$. Pour ${s.obj}$, je fais pareil avec la colonne $b$. Sous les variables de la base, $E_j=0$.",
                     f"For each column: I multiply cell by cell with $c_B$, I add, then I subtract $c_j$. For ${s.obj}$, I do the same with column $b$. Under the basic variables, $E_j=0$.",
                     f"لكلّ عمود: أضرب خانة بخانة في $c_B$، أجمع، ثمّ أطرح $c_j$. من أجل ${s.obj}$، أفعل نفس الشيء مع العمود $b$. تحت متغيّرات الأساس، $E_j=0$.") + "\n" + s.estim(i))

    def pivoter(s, i):
        """Du choix du pivot au tableau suivant : chaque ligne est annoncée, puis tout est calculé."""
        t = s.H[i]
        r, k = t["piv"]
        p, x = t["A"][r][k], s.nom
        b2 = s.H[i + 1]["b"]
        xo = x(t["B"][r])
        L = [tr(f"\\textbf{{Le pivot.}} Je croise la colonne de {x(k)} et la ligne de {xo}, c'est-à-dire $L_{r+1}$. La case vaut ${tex(p)}$. Je veux un 1 à cette place, et des 0 dans le reste de la colonne.",
                f"\\textbf{{The pivot.}} I cross the column of {x(k)} and the row of {xo}, that is $L_{r+1}$. The cell is ${tex(p)}$. I want a 1 in this place, and 0 in the rest of the column.",
                f"\\textbf{{المحور.}} أقاطع عمود {x(k)} مع سطر {xo}، أي $L_{r+1}$. الخانة تساوي ${tex(p)}$. أريد 1 في هذا المكان، و0 في بقيّة العمود.")]
        cb = rf"${par(t['b'][r])}\div {par(p)}={tex(b2[r])}$"
        eg = f"$L_{r+1}'=L_{r+1}$"
        l = [tr("\\textbf{Les nouvelles lignes.} Je commence par la ligne du pivot. ", "\\textbf{The new rows.} I start with the pivot row. ", "\\textbf{الأسطر الجديدة.} أبدأ بسطر المحور. ")
             + (tr(f"Le pivot vaut déjà 1 : {eg}, je recopie.", f"The pivot is already 1: {eg}, I copy.", f"المحور يساوي 1 من قبل: {eg}، أنقله كما هو.") if p == 1
                else tr(f"Je divise tout par ${tex(p)}$. Pour la case $b$ : {cb}.", f"I divide everything by ${tex(p)}$. For cell $b$: {cb}.", f"أقسم الكلّ على ${tex(p)}$. من أجل الخانة $b$: {cb}."))]
        for a in range(len(t["b"])):
            q = t["A"][a][k]
            if a == r:
                continue
            if q == 0:
                l.append(tr(f"$L_{a+1}$ a déjà 0 dans la colonne de {x(k)} : je la recopie.", f"$L_{a+1}$ already has 0 in the column of {x(k)}: I copy it.", f"في $L_{a+1}$ يوجد 0 من قبل في عمود {x(k)}: أنقله كما هو."))
                continue
            sg, z = ("-", q) if q > 0 else ("+", -q)
            cal = rf"${tex(t['b'][a])}{sg}{'' if z == 1 else par(z) + chr(92) + 'cdot '}{par(b2[r])}={tex(b2[a])}$"
            L2, un = f"$L_{r+1}'$", z == 1
            l.append(tr(f"$L_{a+1}$ a ${tex(q)}$ dans cette colonne. Pour avoir 0, {'j’enlève' if q > 0 else 'j’ajoute'} {'' if un else f'${tex(z)}$ fois '}la nouvelle ligne {L2}. Pour la case $b$ : {cal}.".replace("’", "'"),
                        f"$L_{a+1}$ has ${tex(q)}$ in this column. To get 0, I {'subtract' if q > 0 else 'add'} {'' if un else f'${tex(z)}$ times '}the new row {L2}. For cell $b$: {cal}.",
                        f"في $L_{a+1}$ يوجد ${tex(q)}$ في هذا العمود. لأحصل على 0، {'أطرح' if q > 0 else 'أضيف'} السطر الجديد {L2}{'' if un else f' مضروبًا في ${tex(z)}$'}. من أجل الخانة $b$: {cal}."))
        return L + [" \\par ".join(l) + " \\par " + tr("Je fais la même chose pour chaque colonne :", "I do the same for each column:", "أفعل نفس الشيء لكلّ عمود:")]

    def etape(s, i):
        """Le tableau i ; chaque choix avec ce qu'on lit, ce qu'on compare, et ce que ça veut dire ; puis la carte."""
        t, x = s.H[i], s.nom
        o = [s.ligneE(0)] if i == 0 else []
        o += [rf"\par\Needspace*{{12\baselineskip}}\medskip\noindent\begin{{minipage}}{{\linewidth}}\titretab{{{i+1}}}", s.tableau(i) + r"\end{minipage}\par\bigskip"]
        E, b, B = t["E"], t["b"], t["B"]
        hors = [j for j in range(len(s.c)) if j not in B]
        neg = [j for j in range(len(s.c)) if E[j] < 0]
        lireE = tr("Je lis la dernière ligne, sous les variables hors base : ", "I read the last row, under the variables outside the basis: ", "أقرأ السطر الأخير، تحت المتغيّرات خارج الأساس: ") + s.liste([s.E_(t, j) for j in hors]) + "."
        vals = s.liste([f"${s.noms[j]}={tex(b[a])}$" for a, j in enumerate(B)])
        lireb = tr("Je lis la colonne $b$ : ", "I read column $b$: ", "أقرأ العمود $b$: ") + vals + "."
        unseul = tr("Il y a un seul résultat", "There is only one result", "توجد نتيجة واحدة فقط")
        compare = lambda v: tr(f"Je compare : {s.range_(v)}. Le plus petit est", f"I compare: {s.range_(v)}. The smallest is", f"أقارن: {s.range_(v)}. الأصغر هو")
        dp = tr(" : ", ": ", ": ")
        egal = tr(" (il y a égalité : je prends le premier)", " (there is a tie: I take the first one)", " (يوجد تساوٍ: آخذ الأوّل)")
        if t["piv"] is None and s.fin == "optimal":
            h = s.liste([x(j) for j in hors])
            fini = (lireE + s.mille([E[j] for j in hors if E[j].k]) + tr(" Aucun n'est négatif", " None is negative", " لا يوجد أيّ عدد سالب") if s.met == "primal"
                    else lireb + s.mille([v for v in b if v.k]) + tr(" Aucun n'est négatif, et les $E_j$ non plus", " None is negative, and no $E_j$ is negative either", " لا يوجد أيّ عدد سالب، ولا في $E_j$ أيضًا"))
            it = [tr("\\textbf{Je m'arrête ?} ", "\\textbf{Do I stop?} ", "\\textbf{هل أتوقّف؟} ") + fini + tr(" : \\textbf{c'est fini}, ce point est optimal.", ": \\textbf{it is finished}, this point is optimal.", ": \\textbf{انتهينا}، هذه النقطة مثلى."),
                  tr("\\textbf{Je lis la réponse.} À gauche, la colonne « Base » dit \\textbf{qui} ; la colonne $b$ dit \\textbf{combien} : ", "\\textbf{I read the answer.} On the left, the column “Basis” says \\textbf{who}; column $b$ says \\textbf{how much}: ", "\\textbf{أقرأ الجواب.} على اليسار، عمود «الأساس» يقول \\textbf{من}؛ والعمود $b$ يقول \\textbf{كم}: ") + vals + ". " + h
                  + (tr(" ne sont pas dans la base : ils valent 0.", " are not in the basis: they are 0.", " ليست في الأساس: قيمتها 0.") if len(hors) > 1 else tr(" n'est pas dans la base : il vaut 0.", " is not in the basis: it is 0.", " ليس في الأساس: قيمته 0."))
                  + tr(" En bas de la colonne $b$ : ", " At the bottom of column $b$: ", " في أسفل العمود $b$: ") + f"${s.obj}={tex(t['Z'])}$."]
            return "\n".join(o) + s.pas(it) + s.dessin(i)

        def entrer():
            k = t["k"]
            if len(neg) == 1:
                z = tr("Un seul est négatif : ", "Only one is negative: ", "واحد فقط سالب: ")
            else:
                z = (tr("Les négatifs sont ", "The negative ones are ", "الأعداد السالبة هي ") + s.liste([f"${tex(E[j])}$" for j in neg]) + "." + s.mille([E[j] for j in neg])
                     + tr(" Le plus petit est ", " The smallest is ", " الأصغر هو "))
            z += f"${tex(E[k])}$" + (egal if sum(E[j] == E[k] for j in neg) > 1 else "")
            return (tr("\\textbf{Qui entre ?} ", "\\textbf{Who enters?} ", "\\textbf{من يدخل؟} ") + f"{lireE} {z}. "
                    + tr(f"C'est la colonne de {x(k)} : {x(k)} \\textbf{{entre}} dans la base. En mots : si {x(k)} augmente de 1, ${s.obj}$ gagne ${tex(-E[k])}$.",
                         f"It is the column of {x(k)}: {x(k)} \\textbf{{enters}} the basis. In words: if {x(k)} goes up by 1, ${s.obj}$ gains ${tex(-E[k])}$.",
                         f"هذا عمود {x(k)}: {x(k)} \\textbf{{يدخل}} إلى الأساس. بالكلمات: إذا زاد {x(k)} بمقدار 1، يربح ${s.obj}$ مقدار ${tex(-E[k])}$."))
        qsort = tr("\\textbf{Qui sort ?} ", "\\textbf{Who leaves?} ", "\\textbf{من يخرج؟} ")
        qentre = tr("\\textbf{Qui entre ?} ", "\\textbf{Who enters?} ", "\\textbf{من يدخل؟} ")
        chemin = lambda dep, ok, non: f"\\cartechemins{{{dep}}}{{menthe/{{{ok}}}/{{" + tr("je divise, je continue", "I divide, I go on", "أقسم وأواصل") + "}, corail/{" + tr("aucune : c'est ici", "none: we are here", "لا توجد: نحن هنا") + f"}}/{{{non}}}}}\n"
        if s.met == "primal":
            k = t["k"]
            it = [entrer()]
            if t["piv"] is None:
                cs = s.liste([f"${tex(l[k])}$" for l in t["A"]])
                it.append(qsort + tr(f"Je lis la colonne de {x(k)} : {cs}. Aucune case n'est positive, donc je ne peux faire aucune division. Rien n'arrête {x(k)} : \\textbf{{${s.obj}$ grandit sans fin}}, le problème est non borné.",
                                     f"I read the column of {x(k)}: {cs}. No cell is positive, so I cannot do any division. Nothing stops {x(k)}: \\textbf{{${s.obj}$ grows without end}}, the problem is unbounded.",
                                     f"أقرأ عمود {x(k)}: {cs}. لا توجد أيّ خانة موجبة، إذن لا أستطيع أيّ قسمة. لا شيء يوقف {x(k)}: \\textbf{{${s.obj}$ يكبر بلا نهاية}}، المسألة غير محدودة."))
                return "\n".join(o) + s.pas(it) + chemin(tr("La colonne de ", "The column of ", "عمود ") + x(k), tr("une case $>0$", "a cell $>0$", "خانة موجبة"), tr(f"stop : ${s.obj}$ grandit sans fin", f"stop: ${s.obj}$ grows without end", f"توقّف: ${s.obj}$ يكبر بلا نهاية"))
            r = t["piv"][0]
            d = [tr("ligne de ", "row of ", "سطر ") + x(j) + dp + (rf"${tex(b[a])}\div {par(t['A'][a][k])}={tex(t['th'][a])}$" if t["th"][a] is not None else
                 tr(f"la case vaut ${tex(t['A'][a][k])}$, elle n'est pas positive : pas de division, je mets un tiret", f"the cell is ${tex(t['A'][a][k])}$, it is not positive: no division, I write a dash", f"الخانة تساوي ${tex(t['A'][a][k])}$، وهي ليست موجبة: لا قسمة، أكتب مطّة")) for a, j in enumerate(B)]
            it.append(tr(f"\\textbf{{Jusqu'où ?}} Sur chaque ligne, je divise la case de $b$ par la case de la colonne de {x(k)}, seulement si elle est positive.",
                         f"\\textbf{{How far?}} In each row, I divide the cell of $b$ by the cell of the column of {x(k)}, only if it is positive.",
                         f"\\textbf{{إلى أين؟}} في كلّ سطر، أقسم خانة $b$ على خانة عمود {x(k)}، فقط إذا كانت موجبة.") + "\\newline " + "\\newline ".join(d) + ".")
            v = [q for q in t["th"] if q is not None]
            it.append(qsort + (unseul + dp if len(v) == 1 else compare(v) + " ") + f"${tex(t['th'][r])}$"
                      + (tr(" (il est là deux fois : je prends la variable qui a le plus petit numéro)", " (it is there twice: I take the variable with the smallest number)", " (يوجد مرّتين: آخذ المتغيّر ذا الرقم الأصغر)") if sum(q == t["th"][r] for q in v) > 1 else "")
                      + tr(f", sur la ligne de {x(B[r])}. Donc {x(B[r])} \\textbf{{sort}} : c'est la première variable qui tombe à 0.",
                           f", in the row of {x(B[r])}. So {x(B[r])} \\textbf{{leaves}}: it is the first variable that falls to 0.",
                           f"، في سطر {x(B[r])}. إذن {x(B[r])} \\textbf{{يخرج}}: هو أوّل متغيّر يصل إلى 0."))
        elif s.force and i == 0:
            r, k = s.force
            it = [entrer(), qsort + tr(f"Au premier tour, je ne divise pas. Je choisis \\textbf{{exprès}} la ligne ajoutée, celle de {x(B[r])} : {x(B[r])} \\textbf{{sort}}. Après ce tour, tous les $E_j$ seront $\\geq 0$.",
                                       f"In the first round, I do not divide. I choose \\textbf{{on purpose}} the added row, the one of {x(B[r])}: {x(B[r])} \\textbf{{leaves}}. After this round, all $E_j$ will be $\\geq 0$.",
                                       f"في الدورة الأولى، لا أقسم. أختار \\textbf{{عمدًا}} السطر المضاف، سطر {x(B[r])}: {x(B[r])} \\textbf{{يخرج}}. بعد هذه الدورة، كلّ $E_j$ ستكون $\\geq 0$.")]
        else:
            r = t["r"]
            nb = [v for v in b if v < 0]
            it = [qsort + lireb + " " + (tr("Un seul est négatif : ", "Only one is negative: ", "واحد فقط سالب: ") if len(nb) == 1 else tr("Les négatifs sont ", "The negative ones are ", "الأعداد السالبة هي ") + s.liste([f"${tex(v)}$" for v in nb]) + "." + s.mille(nb) + tr(" Le plus petit est ", " The smallest is ", " الأصغر هو ")) + f"${tex(b[r])}$"
                  + (tr(" (il y a égalité : je prends la première ligne)", " (there is a tie: I take the first row)", " (يوجد تساوٍ: آخذ السطر الأوّل)") if sum(v == b[r] for v in nb) > 1 else "")
                  + tr(f". C'est la ligne de {x(B[r])} : {x(B[r])} \\textbf{{sort}} de la base.", f". It is the row of {x(B[r])}: {x(B[r])} \\textbf{{leaves}} the basis.", f". هذا سطر {x(B[r])}: {x(B[r])} \\textbf{{يخرج}} من الأساس.")]
            if t["piv"] is None:
                cs = s.liste([f"${tex(v)}$" for v in t["A"][r]])
                it.append(qentre + tr(f"Je lis cette ligne : {cs}. Aucune case n'est négative, donc je ne peux faire aucune division. \\textbf{{Aucune solution réalisable}} : le problème est impossible.",
                                      f"I read this row: {cs}. No cell is negative, so I cannot do any division. \\textbf{{No feasible solution}}: the problem is infeasible.",
                                      f"أقرأ هذا السطر: {cs}. لا توجد أيّ خانة سالبة، إذن لا أستطيع أيّ قسمة. \\textbf{{لا يوجد حلّ مقبول}}: المسألة مستحيلة."))
                return "\n".join(o) + s.pas(it) + chemin(tr("La ligne de ", "The row of ", "سطر ") + x(B[r]), tr("une case $<0$", "a cell $<0$", "خانة سالبة"), tr("stop : aucune solution réalisable", "stop: no feasible solution", "توقّف: لا يوجد حلّ مقبول"))
            k = t["k"]
            d = [tr(f"colonne de {x(j)} : la case est ${tex(t['A'][r][j])}$, donc ", f"column of {x(j)}: the cell is ${tex(t['A'][r][j])}$, so ", f"عمود {x(j)}: الخانة هي ${tex(t['A'][r][j])}$، إذن ") + rf"${tex(E[j])}\div {tex(-t['A'][r][j])}={tex(v)}$" for j, v in enumerate(t["sg"]) if v is not None]
            it.append(tr("\\textbf{Les divisions.} Sur cette ligne, je garde seulement les cases \\textbf{négatives}. Je divise $E_j$ (en bas de la colonne) par la case, \\textbf{sans son signe moins}.",
                         "\\textbf{The divisions.} In this row, I keep only the \\textbf{negative} cells. I divide $E_j$ (at the bottom of the column) by the cell, \\textbf{without its minus sign}.",
                         "\\textbf{القسمات.} في هذا السطر، أحتفظ فقط بالخانات \\textbf{السالبة}. أقسم $E_j$ (في أسفل العمود) على الخانة، \\textbf{بدون إشارة الناقص}.") + "\\newline " + "\\newline ".join(d) + ".")
            v = [q for q in t["sg"] if q is not None]
            it.append(qentre + (unseul + dp if len(v) == 1 else compare(v) + " ") + f"${tex(t['sg'][k])}$" + (egal if sum(q == t["sg"][k] for q in v) > 1 else "")
                      + tr(f", dans la colonne de {x(k)}. Donc {x(k)} \\textbf{{entre}}.", f", in the column of {x(k)}. So {x(k)} \\textbf{{enters}}.", f"، في عمود {x(k)}. إذن {x(k)} \\textbf{{يدخل}}."))
        r, k = t["piv"]
        it += s.pivoter(i)
        return ("\n".join(o) + s.pas(it) + s.calculs(i)
                + s.pas([tr(f"\\textbf{{La nouvelle dernière ligne.}} {x(k)} prend la place de {x(B[r])}. ", f"\\textbf{{The new last row.}} {x(k)} takes the place of {x(B[r])}. ", f"\\textbf{{السطر الأخير الجديد.}} {x(k)} يأخذ مكان {x(B[r])}. ") + s.ligneE(i + 1, True)], len(it) + 1) + s.dessin(i))

    def tout(s, i=0, j=None):
        return "\n".join(s.etape(a) for a in range(i, j if j is not None else len(s.H)))
