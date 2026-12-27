"""Les diapos animées du lambda-calcul : un clic = une étape. Tout est calculé et vérifié par calcul.py.
RED (réduction pas à pas), CALC (calcul ligne par ligne), ARBRE, LIENS (libre ou liée), MACHINE, PY (vrai Python)."""
import contextlib
import io

import calcul as c
from calcul import affirme, ecrit, lire, tex, COMPTE, JOURNAL
from gen import T, code, md, text, vis, WARN

RENDUS = {}
tt = lambda v: v if isinstance(v, dict) else T(v)
NB = {1: "1 fois", **{k: f"{k} fois" for k in range(2, 9)}}


def rendre(sl, L, titre):
    return RENDUS[sl["k"]](sl, titre)


def genre(k):
    def deco(f):
        RENDUS[k] = f
        return f
    return deco


def note(k, n, t):
    if vis(t) > 165:
        WARN.append(f"note trop longue ({vis(t)}) : {t}")
    return rf"\noteetape{{{k}}}{{{n}}}{{{md(t, 'fr')}}}"


def pages(titre, corps):
    return rf"\begin{{frame}}[t]{{{titre}}}" + "\n" + "\n".join(f"\\only<{i}>{{%\n{p}}}" for i, p in enumerate(corps, 1)) + "\n\\end{frame}\n"


def toile(s):
    return ("\\begin{tikzpicture}[remember picture, overlay, x=1mm, y=1mm, shift={([yshift=-42.75mm]current page.north)}]\n" + s + "\n\\end{tikzpicture}")


# ------------------------------------------------------------------ réduction pas à pas
def RED(titre, depart, *pas, dep=None, clics=2, defs=None, strat=None, fin=None, bilan=True, boucle=False):
    """pas : (op, "terme après"[, note]). op : β α η δ (nom -> définition) = (définition -> nom) + (nombres).
    clics=2 : d'abord on regarde, puis on remplace. fin : note du bilan."""
    lignes, t = [], lire(depart)
    for p in pas:
        try:
            r = c.pas(p[0], t, p[1], defs, strat if p[0] == "β" else None)
        except c.Faux as e:
            raise c.Faux(f"[{titre}] {e}")
        r["note"] = p[2] if len(p) > 2 else None
        lignes.append(r)
        t = r["n"]
    COMPTE["reductions"] += 1
    JOURNAL.append((titre, [lire(depart)] + [r["n"] for r in lignes], [r["op"] for r in lignes], defs, boucle))
    return dict(k="RED", title=tt(titre), pas=lignes, dep=dep, clics=clics, fin=fin, bilan=bilan)


def cadre(y, h, mot, m, col, w=139):
    return (rf"\node[draw={col}!60, fill=white, line width=.9pt, rounded corners=2mm, minimum width=144mm, minimum height={h}mm] at (0,{y}) {{\adjustbox{{max width={w}mm}}{{\LARGE$\displaystyle {m}$}}}};"
            rf"\node[fill={col}, text=white, rounded corners=1.2mm, inner xsep=2.2mm, inner ysep=.7mm, font=\footnotesize\bfseries, anchor=west] at (-69,{y + h / 2}) {{{mot}}};")


def puces(it):
    """Les petites cartes du milieu : (étiquette, formule, couleur, largeur)."""
    s, x = "", -72
    tot = 144 - 4 * (len(it) - 1)
    for e, m, col, w in it:
        w = w * tot
        s += (rf"\node[draw={col}!50, fill={col}!8, line width=.7pt, rounded corners=1.8mm, minimum width={w:.1f}mm, minimum height=13mm, inner sep=0pt] at ({x + w / 2:.1f},1.6) "
              rf"{{\shortstack{{{{\scriptsize\color{{gris}}\strut {e}}}\\[.6mm]\adjustbox{{max width={w - 4:.1f}mm}}{{\large\strut {m}}}}}}};")
        x += w + 4
    return s


def d_(m):
    return f"$\\displaystyle {m}$"


def court(N, sinon):
    e = ecrit(N)
    return f"<{e}>" if len(e) <= 16 else sinon


def fiche(r):
    """(cartes, note « je regarde », note « je remplace »)."""
    op, x, N = r["op"], r["x"], r["N"]
    if op == "β":
        k, q = r["k"], court(N, "l'argument vert")
        it = [("Le λ utilisé", d_(rf"\cle{{\lambda {x}}}"), "corail", .22),
              ("La variable à remplacer", d_(rf"\cle{{{x}}}") + (rf"\ \ ({NB[k]})" if k else r"\ \ (absente)"), "corail", .3),
              ("Je la remplace par (l'argument)", d_(rf"\argu{{{tex(N)}}}"), "menthe", .48)]
        a = f"$\\lambda {x}$"
        n0 = f"Le rédex est en jaune. {a} prend l'argument juste à droite, en vert."
        n1 = (f"<{x}> n'est pas dans le corps : rien à remplacer. L'argument et {a} disparaissent." if not k else
              f"Je mets {q} à la place de <{x}>. {a} a fini : il disparaît." if k == 1 else
              f"<{x}> est écrit {k} fois : je mets {q} {k} fois. {a} a fini : il disparaît.")
    elif op == "α":
        it = [("Le λ à renommer", d_(rf"\cle{{\lambda {x}}}"), "corail", .34), ("Ancien nom", d_(rf"\cle{{{x}}}"), "corail", .33), ("Nouveau nom (neuf)", d_(rf"\nv{{{N.n}}}"), "prune", .33)]
        n0 = f"Je change le nom de <{x}>. Le nouveau nom, <{N.n}>, n'est écrit nulle part."
        n1 = f"Je change $\\lambda {x}$ et tous ses <{x}> liés. C'est la même fonction."
    elif op in "δ=":
        it = [("Le nom", d_(rf"\nomme{{{c.nom_tex(x)}}}"), "bleu", .22), ("Sa définition", d_(rf"\nomme{{{tex(N)}}}"), "bleu", .78)]
        n0 = f"<{x}> est un nom, une abréviation." if op == "δ" else f"Je reconnais ce morceau : c'est <{x}>."
        n1 = f"Je remplace le nom <{x}> par sa définition. Aucun calcul." if op == "δ" else f"J'écris le nom <{x}> : c'est plus court. Aucun calcul."
    elif op == "η":
        it = [("La variable", d_(rf"\cle{{{x}}}"), "corail", .25), ("La fonction $M$", d_(rf"\argu{{{tex(N)}}}"), "menthe", .4),
              (f"${x}$ est-elle libre dans $M$ ?", "Non : c'est permis", "menthe", .35)]
        n0 = f"La fonction prend <{x}> et le donne tout de suite à $M$."
        n1 = f"Elle ne fait rien de plus que $M$ : je garde seulement $M$."
    else:
        it = [("Calcul de tous les jours", d_(rf"\nomme{{{tex(r['n'])}}}"), "bleu", 1)]
        n0 = n1 = "Il reste une addition ordinaire. Je la calcule."
    return it, n0, r["note"] or n1


SIGNE = {"β": r"\red", "α": r"\aeq", "η": r"\to_\eta", "δ": "=", "=": "=", "+": "="}


def raison(r):
    op, x, N = r["op"], r["x"], r["N"]
    if op == "β":
        e = tex(N) if len(ecrit(N)) <= 24 else r"\text{l'argument}"
        return rf"\cle{{{x}}} := \argu{{{e}}}"
    return {"α": rf"\text{{je renomme }} {x} \text{{ en }} \nv{{{ecrit(N)}}}", "δ": rf"\text{{définition de }} \nomme{{{c.nom_tex(x)}}}",
            "=": rf"\text{{je reconnais }} \nomme{{{c.nom_tex(x)}}}", "η": r"\text{règle } \eta", "+": r"\text{addition}"}[op]


@genre("RED")
def _red(sl, titre):
    P, corps = sl["pas"], []
    two = sl["clics"] == 2
    n = len(P) * (2 if two else 1) + bool(sl["dep"]) + bool(sl["bilan"])
    k = 0
    if sl["dep"]:
        k = 1
        corps.append(toile(cadre(18.6, 15, "Départ", tex(P[0]["t"]), "gris")) + note(1, n, sl["dep"]))
    fl = r"\draw[-{Stealth[length=2.6mm]}, line width=1.4pt, gris] (0,-5.2) -- (0,-8.6);"
    for r in P:
        it, n0, n1 = fiche(r)
        av = cadre(18.6, 15, "Avant", tex(r["t"], r["m0"]), "corail" if r["op"] != "δ" and r["op"] != "=" else "bleu") + puces(it)
        ap = fl + cadre(-16.6, 15, "Après", tex(r["n"], r["m1"]), "menthe")
        if two:
            k += 1
            corps.append(toile(av) + note(k, n, n0))
        k += 1
        corps.append(toile(av + ap) + note(k, n, n1))
    if sl["bilan"]:
        L = [rf"& ${tex(P[0]['t'])}$ & \normalsize\color{{gris}} départ"]
        L += [rf"${SIGNE[r['op']]}$ & ${tex(r['n'], r['m1'])}$ & \normalsize${raison(r)}$" for r in P]
        nb = sum(r["op"] == "β" for r in P)
        f = sl["fin"] or f"Le calcul complet : {nb} étape{'s' * (nb > 1)} de $\\beta$-réduction. Résultat : {court(P[-1]['n'], 'la dernière ligne')}."
        corps.append(toile(tableau(L)) + note(n, n, f))
    return pages(titre, corps)


def tableau(L, vis_=None):
    a = 1.4 if len(L) <= 6 else 1.25 if len(L) <= 8 else 1.02
    return (rf"\node[anchor=center] at (0,1.2) {{\adjustbox{{max width=144mm, max totalheight=54mm}}{{\Large\renewcommand{{\arraystretch}}{{{a}}}"
            r"\begin{tabular}{@{}r@{\ \ }l@{\hspace{9mm}}l@{}}" + r"\\ ".join(L) + r"\\ \end{tabular}}};")


# ------------------------------------------------------------------ calcul ligne par ligne
def CALC(titre, *lignes, note=None, signe="="):
    """lignes : (expression, raison). expression : str = terme (tous α-égaux), Ens (tous égaux) ou ("tex", latex)."""
    COMPTE["lignes"] += len(lignes)
    vals = [x for x, *_ in lignes]
    for a, b in zip(vals, vals[1:]):
        if isinstance(a, c.Ens) and isinstance(b, c.Ens):
            affirme(a.v == b.v, f"[{titre}] {a.tex} = {b.tex}")
        elif isinstance(a, str) and isinstance(b, str):
            ok = c.alpha(a, b) if signe == "=" else c.alpha(c.forme_normale(a)[0], c.forme_normale(b)[0])   # =β : même forme normale
            affirme(ok, f"[{titre}] {a} {signe} {b}")
        elif not (isinstance(a, tuple) and isinstance(b, tuple)):
            raise c.Faux(f"[{titre}] lignes de genres différents")
    f = lambda v: v.tex if isinstance(v, c.Ens) else v[1] if isinstance(v, tuple) else tex(v)
    return dict(k="CALC", title=tt(titre), lignes=[(f(l[0]), l[1], l[2] if len(l) > 2 else None) for l in lignes], note=note, signe=signe)


@genre("CALC")
def _calc(sl, titre):
    L = []
    for i, (m, r, s) in enumerate(sl["lignes"], 1):
        s = (sl["signe"] if i > 1 else "") if s is None else s
        L.append(rf"\visible<{i}->{{${s}$}} & \visible<{i}->{{$\displaystyle {m}$}} & \visible<{i}->{{\normalsize\color{{gris}}{md(r, 'fr')}}}")
    n = len(L)
    b = toile(tableau(L)) + (rf"\only<{n + 1}->{{\retenir{{À retenir}}{{{md(sl['note'], 'fr')}}}}}" if sl["note"] else "")
    return rf"\begin{{frame}}[t]{{{titre}}}" + "\n" + b + "\n\\end{frame}\n"


# ------------------------------------------------------------------ arbre
def ARBRE(titre, t, fin):
    return dict(k="ARBRE", title=tt(titre), t=lire(t), fin=fin)


@genre("ARBRE")
def _arbre(sl, titre):
    pos, suite, xs = {}, [], [0]

    def place(t, y, pere):
        suite.append((t, pere))
        if isinstance(t, c.V):
            pos[id(t)] = (xs[0], y)
            xs[0] += 1
        elif isinstance(t, c.L):
            place(t.b, y + 1, t)
            pos[id(t)] = (pos[id(t.b)][0], y)
        else:
            place(t.f, y + 1, t)
            place(t.a, y + 1, t)
            pos[id(t)] = ((pos[id(t.f)][0] + pos[id(t.a)][0]) / 2, y)
    place(sl["t"], 0, None)
    H = max(y for _, y in pos.values())
    dy = min(12, 40 / max(H, 1))
    dx = min(24, 88 / max(xs[0] - 1, 1))
    P = lambda t: ((pos[id(t)][0] - (xs[0] - 1) / 2) * dx + 30, 18.5 - pos[id(t)][1] * dy)
    corps, N = [], len(suite) + 1
    for k in range(1, N + 1):
        cur = suite[k - 1][0] if k < N else None
        s = rf"\node[draw=gris!50, fill=white, rounded corners=2mm, minimum width=54mm, minimum height=16mm, line width=.8pt] at (-44,8) {{\adjustbox{{max width=50mm}}{{\large${tex(sl['t'], {id(cur): 'nomme'} if cur is not None else None)}$}}}};"
        s += r"\node[text=gris, font=\scriptsize] at (-44,18.5) {le terme (en bleu : le morceau lu)};"
        for t, pere in suite[:k]:
            x, y = P(t)
            if pere is not None:
                X, Y = P(pere)
                s += rf"\draw[gris, thick] ({X:.1f},{Y:.1f}) -- ({x:.1f},{y:.1f});"
        for t, _ in suite[:k]:
            x, y = P(t)
            st, lab = (("feuillet", t.n) if isinstance(t, c.V) else ("noeud", rf"\lambda {t.v}") if isinstance(t, c.L) else ("noeud", "@"))
            s += rf"\node[{st}{', neuf' if t is cur else ''}, minimum size=8mm] at ({x:.1f},{y:.1f}) {{${lab}$}};"
        if cur is None:
            m = sl["fin"]
        elif isinstance(cur, c.V):
            m = f"<{cur.n}> est une variable : c'est une feuille, la branche s'arrête."
        elif isinstance(cur, c.L):
            m = f"$\\lambda {cur.v}$ est une fonction : un seul enfant dessous, son corps."
        else:
            m = "@ est une application : la fonction à gauche, l'argument à droite."
        corps.append(toile(s) + note(k, N, m))
    return pages(titre, corps)


# ------------------------------------------------------------------ libre ou liée ?
def LIENS(titre, t, dep=None):
    """Pour chaque variable, on cherche son λ : une flèche si elle est liée, « libre » sinon."""
    return dict(k="LIENS", title=tt(titre), t=lire(t), dep=dep)


@genre("LIENS")
def _liens(sl, titre):
    J, occ = [], []             # jetons : latex ; occurrences : (jeton, jeton du λ ou None, nom)

    def met(s):
        J.append(s)
        return len(J) - 1

    def e(t, env, par=False):
        if par:
            met("(")
        if isinstance(t, c.V):
            occ.append((met(t.n), env.get(t.n), t.n))
        elif isinstance(t, c.L):
            env = dict(env)
            met(r"\lambda")
            while True:
                env[t.v] = met(t.v)
                if not isinstance(t.b, c.L):
                    break
                t = t.b
                met(r"\,")
            met(r".\,")
            e(t.b, env)
        else:
            e(t.f, env, isinstance(t.f, c.L))
            met(r"\ ")
            e(t.a, env, not isinstance(t.a, c.V))
        if par:
            met(")")
    e(sl["t"], {})
    libres = [o for o in occ if o[1] is None]
    affirme({o[2] for o in libres} == c.VL(sl["t"]), f"[{titre}] variables libres")
    N, corps = len(occ) + 1, []
    for k in range(1, N + 1):
        s = r"\begin{scope}[every node/.style={inner xsep=0pt, inner ysep=2.5mm, outer sep=0pt, font=\Huge}]"
        s += "".join(rf"\node[anchor=base west] (j{i}) at ({f'j{i - 1}.base east' if i else '0,0'}) {{$\vphantom{{(}}{z}$}};" for i, z in enumerate(J)) + r"\end{scope}"
        for i, (a, b, x) in enumerate(occ[:k]):
            col = "menthe" if b is not None else "corail"
            g = ", line width=1.8pt" if i == k - 1 else ", line width=1pt"
            if b is not None:
                s += rf"\draw[-{{Stealth[length=2.6mm]}}, {col}{g}] (j{a}.north) to[out=90, in=90, looseness=.9] (j{b}.north);"
            s += rf"\node[text={col}!80!black, font=\footnotesize\bfseries, anchor=north, inner sep=.8mm] (e{i}) at ([yshift=-{3 + 5 * (i % 2)}mm]j{a}.south) {{{'liée' if b is not None else 'libre'}}};"
            s += rf"\draw[{col}!60{g}] (j{a}.south) -- (e{i}.north);"
        if k < N:
            _, b, x = occ[k - 1]
            m = (f"Je cherche un $\\lambda {x}$ qui couvre ce <{x}>. " + (f"Je le trouve : ce <{x}> est **lié**." if b is not None else f"Je n'en trouve pas : ce <{x}> est **libre**."))
        else:
            v = sorted(c.VL(sl["t"]))
            m = f"Variables libres : $\\{{{', '.join(v)}\\}}$. Le terme n'est pas clos." if v else "Aucune variable libre ($\\emptyset$) : le terme est **clos**."
        corps.append(toile(rf"\node[inner sep=0pt] at (0,1) {{\begin{{tikzpicture}}[x=1mm,y=1mm, baseline=0]{s}\path (0,26) (0,-17);\end{{tikzpicture}}}};") + note(k, N, m))
    return pages(titre, corps)


# ------------------------------------------------------------------ la machine
def MACHINE(titre, regle, *essais, fin=None):
    """Une boîte : entrée -> règle -> sortie. essais : (entrée, sortie, note) en LaTeX ou en terme."""
    return dict(k="MACHINE", title=tt(titre), regle=regle, essais=essais, fin=fin)


@genre("MACHINE")
def _machine(sl, titre):
    m = lambda v: f"${v[1]}$" if isinstance(v, tuple) else f"${tex(v)}$"
    corps, N = [], 2 * len(sl["essais"])
    for i, (a, b, *n) in enumerate(sl["essais"]):
        for q in (0, 1):
            s = (r"\node[draw=prune, fill=lavande, line width=1.4pt, rounded corners=4mm, minimum width=46mm, minimum height=26mm] (b) at (0,2) {};"
                 r"\node[text=prune, font=\Huge] at (0,-4) {\faCogs};" rf"\node[font=\large] at (0,8) {{{m(sl['regle'])}}};"
                 r"\draw[-{Stealth[length=3.4mm]}, line width=2pt, gris] (-44,2) -- (-24,2);\draw[-{Stealth[length=3.4mm]}, line width=2pt, gris] (24,2) -- (44,2);"
                 r"\node[text=gris, font=\small] at (-56,14) {entrée};\node[text=gris, font=\small] at (56,14) {sortie};")
            s += rf"\node[draw=rose, fill=blush, line width=1.2pt, rounded corners=2mm, minimum width=22mm, minimum height=14mm, font=\Large] at (-56,2) {{{m(a)}}};"
            if q:
                s += rf"\node[draw=menthe, fill=brume, line width=1.2pt, rounded corners=2mm, minimum width=22mm, minimum height=14mm, font=\Large] at (56,2) {{{m(b)}}};"
            corps.append(toile(s) + note(2 * i + q + 1, N, n[q]))
    return pages(titre, corps)


# ------------------------------------------------------------------ chaîne de f (entiers de Church)
def CHAINE(titre, n, note_, f="f", x="x"):
    """x passe n fois dans la machine f : un clic par passage."""
    return dict(k="CHAINE", title=tt(titre), n=n, note=note_, f=f, x=x)


@genre("CHAINE")
def _chaine(sl, titre):
    corps, n = [], sl["n"]
    for k in range(n + 1):
        v = sl["x"]
        s, X = "", -58
        s += rf"\node[draw=rose, fill=blush, thick, rounded corners=2mm, minimum width=13mm, minimum height=10mm, font=\large] at ({X},8) {{${v}$}};"
        for i in range(1, k + 1):
            v = f"{sl['f']}\\ {v}" if i == 1 else f"{sl['f']}\\ ({v})"
            s += rf"\draw[sahm] ({X + 7},8) -- ({X + 15},8);\node[circle, draw=prune, fill=lavande, thick, minimum size=12mm, font=\large] at ({X + 21.5},8) {{${sl['f']}$}};"
            X += 21.5
        s += rf"\node[draw=menthe, fill=brume, line width=1.1pt, rounded corners=2mm, minimum width=80mm, minimum height=13mm, font=\Large] at (0,-12) {{${v}$}};\node[text=gris, font=\small] at (0,-2.5) {{ce qui sort}};"
        m = (f"Départ : <{sl['x']}>. Je n'ai encore rien fait." if not k else f"Passage {k} : je mets un <{sl['f']}> devant.") + (" " + sl["note"] if k == n else "")
        corps.append(toile(s) + note(k + 1, n + 1, m))
    return pages(titre, corps)


# ------------------------------------------------------------------ vrai Python
def PY(titre, ligne, src, out=None):
    """Le programme est exécuté pendant la construction : la sortie montrée est la vraie."""
    for z in src.split("\n"):
        affirme("#" in z, f"[{titre}] ligne sans commentaire : {z}")
    b = io.StringIO()
    with contextlib.redirect_stdout(b):
        exec(compile(src, titre, "exec"), {})
    vrai = b.getvalue().rstrip()
    affirme(out is None or out == vrai, f"[{titre}] sortie Python {vrai!r}")
    return code(tt(titre), [tt(ligne)] if ligne else [], src, vrai, badge="Python")
