"""Le diaporama court : 11 petites leçons (le C connu, le lambda, la règle, un exemple, à toi), puis un examen corrigé. Construire : ./build.sh court"""
import re

from kit import *
from anime import SIGNE, genre, raison, tableau, note  # noqa: F401
from gen import esc, md

NUM, BADGE = 0, "L'essentiel"
TITLE = "Le lambda-calcul"
SUB = "Du langage C au lambda, une petite leçon à la fois"
GOALS = None
OM = "(λx. x x) (λx. x x)"
f_ = lambda s: md(s, "fr")


# ------------------------------------------------------------------ trois sortes de diapos, très simples
def PART(n, titre, sous):
    return dict(k="PART", title=T(titre), n=n, sous=sous)


@genre("PART")
def _part(sl, titre):
    s = (rf"\node[text=lavande!60!prune, font=\fontsize{{60}}{{60}}\selectfont\bfseries] at (0,14) {{{sl['n']}}};\node[text=prune, font=\huge\bfseries] at (0,-8) {{{titre}}};"
         rf"\node[text=gris, font=\large] at (0,-20) {{{f_(sl['sous'])}}};")
    return "\\begin{frame}[plain]\n" + toile(s) + "\n\\end{frame}\n"


def couleurs(l):
    """Une ligne de C : [c:x] en rouge, [m:x] en vert, [b:x] en bleu. Même couleur à gauche et à droite = même chose."""
    out = ""
    for q in re.split(r"(\[[cmb]:[^\]]*\])", l):
        t = esc(q[3:-1] if re.match(r"\[[cmb]:", q) else q).replace(" ", "~")
        out += rf"{{\color{{{dict(c='corail', m='menthe!70!black', b='bleu!85!black')[q[1]]}}}\bfseries {t}}}" if re.match(r"\[[cmb]:", q) else t
    return out


def PONT(titre, c, lam, lien):
    """À gauche le C déjà connu, à droite la même chose en lambda (clic 2), puis le lien entre les deux (clic 3)."""
    return dict(k="PONT", title=T(titre), c=c, lam=lam, lien=lien)


@genre("PONT")
def _pont(sl, titre):
    def boite(x, mot, col, fond, corps):
        return (rf"\node[draw={col}!60, fill={fond}, line width=.9pt, rounded corners=2.5mm, minimum width=66mm, minimum height=42mm] at ({x},-1) {{\adjustbox{{max width=60mm, max totalheight=33mm}}{{{corps}}}}};"
                rf"\node[fill={col}, text=white, rounded corners=1.2mm, inner xsep=2.5mm, inner ysep=.8mm, font=\footnotesize\bfseries] at ({x},20) {{{mot}}};")
    g = r"\ttfamily\normalsize\begin{tabular}{@{}l@{}}" + r"\\[1mm] ".join(couleurs(l) for l in sl["c"]) + r"\end{tabular}"
    d = r"\LARGE\renewcommand{\arraystretch}{1.35}\begin{tabular}{@{}c@{}}" + r"\\ ".join(f"$\\displaystyle {l}$" for l in sl["lam"]) + r"\end{tabular}"
    s = boite(-39, "Je connais : le C", "gris", "white", g)
    droite = boite(39, 'La même chose en lambda', 'prune', 'lavande!45', d)
    s += rf"\visible<2->{{\draw[-{{Stealth[length=3.4mm]}}, line width=2pt, prune] (-4.5,-1) -- (4.5,-1);{droite}}}"
    return rf"\begin{{frame}}[t]{{{titre}}}" + "\n" + toile(s) + rf"\only<3->{{\retenir{{Le lien}}{{{f_(sl['lien'])}}}}}" + "\n\\end{frame}\n"


def DEF(titre, idee, formule, lire_):
    """D'abord l'idée en mots, puis la règle (clic 2), puis comment la lire (clic 3)."""
    return dict(k="DEF", title=T(titre), i=idee, f=formule, r=lire_)


@genre("DEF")
def _def(sl, titre):
    f = sl["f"] if isinstance(sl["f"], (list, tuple)) else [sl["f"]]
    b = r"\begin{tabular}{@{}l@{}}" + r"\\ ".join(f"$\\displaystyle {x}$" for x in f) + r"\end{tabular}"
    s = (rf"\node[font=\large, text width=138mm, align=flush center] at (0,17) {{{f_(sl['i'])}}};"
         rf"\visible<2->{{\node[draw=prune!40, fill=lavande!45, rounded corners=2.5mm, minimum width=140mm, minimum height=28mm] at (0,-5) {{\adjustbox{{max width=132mm, max totalheight=23mm}}{{\huge\renewcommand{{\arraystretch}}{{1.25}}{b}}}}};}}"
         rf"\visible<3->{{\node[text=gris, font=\normalsize, text width=140mm, align=flush center] at (0,-28) {{{f_(sl['r'])}}};}}")
    return rf"\begin{{frame}}[t]{{{titre}}}" + "\n" + toile(s) + "\n\\end{frame}\n"


def SOL(titre, question, d, note=None):
    """La question en haut, puis la solution, une ligne par clic. d : un RED ou un CALC, déjà vérifié."""
    if d["k"] == "RED":
        P = d["pas"]
        L = [("", tex(P[0]["t"], P[0]["m0"]), r"\text{départ}")]
        L += [(SIGNE[r["op"]], tex(r["n"], P[i + 1]["m0"] if i + 1 < len(P) else r["m1"]), raison(r)) for i, r in enumerate(P)]
        L = [(s, m, f"${r}$") for s, m, r in L]
    else:
        L = [((d["signe"] if i else "") if s is None else s, m, f_(r)) for i, (m, r, s) in enumerate(d["lignes"])]
    return dict(k="SOL", title=T(titre), q=question, L=L, note=note)


@genre("SOL")
def _sol(sl, titre):
    n = len(sl["L"])
    v = lambda i, t: rf"\visible<{i + 1}->{{{t}}}"
    L = []
    for i, (s, m, r) in enumerate(sl["L"], 1):
        L.append(v(i, f"${s}$") + " & " + v(i, rf"$\displaystyle {m}$") + " & " + v(i, r"\normalsize\color{gris}" + r))
    t = tableau(L).replace("at (0,1.2)", "at (0,-6.5)").replace("max totalheight=54mm", "max totalheight=43mm")
    b = toile(rf"\node[font=\large, text width=142mm, align=flush center] at (0,22.5) {{{f_(sl['q'])}}};" + t)
    if sl["note"]:
        b += rf"\only<{n + 1}->{{\retenir{{À retenir}}{{{f_(sl['note'])}}}}}"
    return rf"\begin{{frame}}[t]{{{titre}}}" + "\n" + b + "\n\\end{frame}\n"


def QEX(n, pts, titre, *l):
    return TXT(f"Question {n} ({pts} points) : {titre}", *l)


X = lambda s: ("tex", s)
IMP = "λp q. p q TRUE"
D = {"IMP": IMP}
VF = ("TRUE", "FALSE")
for p in VF:
    for q in VF:
        r = "FALSE" if (p, q) == ("TRUE", "FALSE") else "TRUE"
        affirme(nf(f"IMP {p} {q}", r, defs=D), f"IMP {p} {q}")
affirme(alpha("λx y. x y", "λy x. y x"), "Q3 a"), affirme(not alpha("λx. y x", "λy. y y"), "Q3 b"), affirme(not alpha("λx y. x", "λx y. y"), "Q3 c")
affirme(alpha("λx y. x y", "λz x. z x") and alpha("λz x. z x", "λz y. z y"), "Q3")

def TOI(n, q, r, *verif):
    return Q(q, r, *verif, titre=f"Leçon {n} : à toi !")


# ================================================================== ÉTAPE 1
LIRE = [
    BD("Pourquoi le lambda-calcul ?",
       "Une grande machine calcule.\nMais **calculer**, c'est quoi ?", G(P(f="triste"), TERM(10, "int, if", "while, *p"), R("Tant de mots\npour calculer !")),
       "Avec **une seule idée** :\ndes fonctions que l'on appelle.", G(P(), TERM(10, "(λx. x) a", "a"), S("Une fonction ?\nÇa, je connais !")),
       note="tu connais déjà les fonctions du C. On part de là.", decor="classe"),
    STEPS("Le chemin", ("prune", "1. Lire", "fonction, appel,\nvariables"), ("rose", "2. Calculer", "remplacer,\nrenommer, finir"), ("menthe", "3. Programmer", "vrai, faux,\nnombres, types"), ("soleil", "4. S'entraîner", "un examen\net son corrigé"),
          note="chaque leçon : le C, le lambda, la règle, un exemple, puis à toi."),
    PART(1, "Lire", "quatre petites leçons, puis une pause"),
    # ---- 1
    PONT("Leçon 1 : la fonction", ["int id(int [c:x]) {", "    return [b:x];", "}"], [r"\cle{\lambda x}.\,\nomme{x}"], "en rouge, ce que la fonction **reçoit**. En bleu, ce qu'elle **rend**."),
    DEF("Leçon 1 : la règle", "Une fonction dit deux choses : ce qu'elle **reçoit** et ce qu'elle **rend**.", r"\cle{\lambda x}.\,\nomme{M}", "Je lis : « la fonction qui reçoit $x$ et qui rend $M$ ». Elle n'a pas de nom."),
    TAB("Leçon 1 : exemples", ["En C", "En lambda", "Je lis"], ["`int f(int x) { return x; }`", "<λx. x>", "reçoit $x$, rend $x$"], ["`int f(int x) { return y; }`", "<λx. y>", "reçoit $x$, rend $y$"], ["`int f(int z) { return z; }`", "<λz. z>", "reçoit $z$, rend $z$"], widths=[.42, .2, .3]),
    TOI(1, "Écris en lambda : `int f(int a) { return b; }`", "<λa. b>. Elle reçoit $a$ et elle rend $b$."),
    # ---- 2
    PONT("Leçon 2 : l'appel", ["[b:f]([m:a])", "", "[b:id]([m:a])"], [r"\nomme{f}\ \argu{a}", r"\nomme{(\lambda x.\, x)}\ \argu{a}"], "la fonction à gauche, l'argument à droite. Une espace remplace les parenthèses."),
    DEF("Leçon 2 : la règle", "Appeler une fonction : j'écris la fonction, puis l'argument.", r"\nomme{M}\ \argu{N}", "Je lis : « je donne $N$ à $M$ ». On dit aussi : **application**."),
    MACHINE("Leçon 2 : la fonction est une machine", "λx. x", ("a", "a", "Je donne $a$ à la machine <λx. x>.", "Elle rend ce qu'elle a reçu : $a$."), ("b", "b", "Je donne $b$ à la même machine.", "Elle rend $b$. On l'appelle l'**identité**.")),
    TOI(2, "Écris en lambda : `g(f(x))`", "<g (f x)>. D'abord l'appel du dedans, entre parenthèses."),
    # ---- 3
    PONT("Leçon 3 : deux arguments", ["int k(int [c:x], int [c:y]) {", "    return [b:x];", "}", "k([m:a], [m:b])"], [r"\cle{\lambda x}.\,\cle{\lambda y}.\,\nomme{x}", r"(\lambda x\,y.\,x)\ \argu{a}\ \argu{b}"], "deux paramètres, deux $\\lambda$. On écrit <λx y. x> pour aller plus vite."),
    DEF("Leçon 3 : la règle", "On donne **un argument à la fois**, de gauche à droite.", [r"\lambda x\,y.\,M \;=\; \lambda x.\,\lambda y.\,M", r"M\ N\ P \;=\; (M\ N)\ P"], "Comme en C : `9 - 4 - 2` veut dire `(9 - 4) - 2`. On groupe à gauche."),
    SOL("Leçon 3 : exemple", "Écris toutes les parenthèses de <λx y. y x z>.",
        CALC("ex1", (X(tex("λx y. y x z")), "départ"), (X("\\lambda x.\\,\\lambda y.\\, y\\ x\\ z"), "je sépare les $\\lambda$"), (X("\\lambda x.\\,\\lambda y.\\,((y\\ x)\\ z)"), "je groupe à gauche"), (X("\\lambda x.\\,(\\lambda y.\\,((y\\ x)\\ z))"), "chaque corps va jusqu'au bout"))),
    TOI(3, "<f a b> et <f (a b)> : est-ce pareil ?", "Non. À gauche, $f$ reçoit $a$, puis $b$. À droite, $f$ reçoit <a b>.", not alpha("f a b", "f (a b)")),
    # ---- 4
    PONT("Leçon 4 : liée ou libre", ["int [m:y] = 10;", "int f(int [c:x]) {", "    return [c:x] + [m:y];", "}"], [r"\lambda \cle{x}.\,\cle{x} + \argu{y}"], "$x$ est un paramètre : **liée**. $y$ vient du dehors : **libre**."),
    LIENS("Leçon 4 : je cherche les flèches", "(λx. x y) x"),
    DEF("Leçon 4 : la règle", "Je note les variables libres. Devant un $\\lambda x$, j'enlève $x$ de la liste.", [r"\VL(x) = \{x\} \qquad \VL(M\ N) = \VL(M) \cup \VL(N)", r"\VL(\lambda x.\,M) = \VL(M) \setminus \{x\}"], "$\\VL$ : variables libres. Aucune variable libre ? Le terme est **clos**."),
    SOL("Leçon 4 : exemple", "Calcule les variables libres de <(λx. x y) x>.",
        CALC("ex2", (vl("(λx. x y) x"), "départ"), (vl("λx. x y") | vl("x"), "application : je réunis"), ((vl("x y") - "x").p() | vl("x"), "fonction : j'enlève $x$"), ((ens("x", "y") - "x").p() | ens("x"), "les variables de <x y>, et $x$"), (ens("y") | ens("x"), "j'enlève"), (ens("x", "y"), "je réunis")),
        note="$x$ est liée à gauche, mais libre à droite."),
    TOI(4, "Quelles sont les variables libres de <λx y. x z> ? Est-il clos ?", "Seulement $z$. Il n'est donc pas clos.", VL("λx y. x z") == {"z"}),
    TAB("Pause : ce que je sais lire", ["En C", "En lambda", "Le mot"], ["`int f(int x) { return x; }`", "<λx. x>", "**fonction**"], ["`f(a)`", "<f a>", "**application**"], ["un paramètre", "$x$ dans <λx. x y>", "variable **liée**"], ["une variable globale", "$y$ dans <λx. x y>", "variable **libre**"], widths=[.42, .26, .26]),
]

# ================================================================== ÉTAPE 2
CALCULER = [
    PART(2, "Calculer", "quatre petites leçons, puis une pause"),
    # ---- 5
    PONT("Leçon 5 : faire l'appel", ["int f(int [c:x]) {", "    return [c:x] + 1;", "}", "f([m:2])   devient   [m:2] + 1"], [r"(\lambda \cle{x}.\,\cle{x} + 1)\ \argu{2}", r"\red\ \argu{2} + 1"], "l'argument prend la place du paramètre. C'est le seul calcul du lambda-calcul !"),
    RED("Leçon 5 : je regarde, je remplace", "(λx. x b) a", ("β", "a b"), bilan=False),
    DEF("Leçon 5 : la règle β", "Je mets l'argument à la place de **tous** les $x$ liés. Puis j'efface $\\lambda x$.", r"(\lambda \cle{x}.\,M)\ \argu{N} \;\red\; M[\cle{x}:=\argu{N}]", "$M[x:=N]$ se lit : « $M$, où $x$ est remplacé par $N$ »."),
    SOL("Leçon 5 : exemple", "Réduis <(λx y. y x) a b>.", RED("ex5", "(λx y. y x) a b", *suite("(λx y. y x) a b")), note="un argument à la fois : d'abord $a$, puis $b$."),
    TOI(5, "Réduis <(λx. x x) a>.", "<a a>. Il y a deux $x$ : je mets $a$ deux fois.", nf("(λx. x x) a", "a a", 1)),
    # ---- 6
    PONT("Leçon 6 : changer un nom", ["int f(int [c:x]) { return [c:x]; }", "", "int f(int [c:z]) { return [c:z]; }"], [r"\lambda \cle{x}.\,\cle{x}", r"\aeq\ \lambda \cle{z}.\,\cle{z}"], "le nom du paramètre ne compte pas. C'est la même fonction."),
    TAB("Leçon 6 : pourquoi renommer ?", ["<(λx y. x y) y>", "Résultat", "Pourquoi"], ["je remplace trop vite", "<λy. y y> : **faux**", "le $y$ libre est attrapé par $\\lambda y$"], ["je renomme d'abord", "<λw. y w> : **juste**", "le $y$ libre reste libre"], widths=[.3, .28, .36]),
    DEF("Leçon 6 : la règle α", "Deux variables ont le même nom ? Je change le nom de la variable **liée**.", r"\lambda \cle{x}.\,M \;\aeq\; \lambda \cle{y}.\,M[\cle{x}:=\cle{y}]", "Le nouveau nom $y$ doit être **neuf** : il n'est écrit nulle part dans $M$."),
    SOL("Leçon 6 : exemple", "Réduis <(λx y. x y) y>.", RED("ex7", "(λx y. x y) y", ("α", "(λx w. x w) y"), ("β", "λw. y w")), note="avant de remplacer : l'argument contient-il un nom déjà pris par un $\\lambda$ ?"),
    SOL("Leçon 6 : remplacer, morceau par morceau", "Calcule <{λy. x y|x := y}>.",
        CALC("ex3", ("{λy. x y|x := y}", "danger : $y$ est libre dans ce que je mets"), ("{λw. x w|x := y}", "$\\alpha$ : je renomme $y$ en $w$", "\\aeq"), ("λw. {x w|x := y}", "plus de danger : j'entre dans la fonction"), ("λw. {x|x := y} {w|x := y}", "application : des deux côtés"), ("λw. y {w|x := y}", "$x$ devient $y$"), ("λw. y w", "$w$ reste")),
        note="je remplace seulement les $x$ **libres**. Un $x$ lié ne change pas."),
    TOI(6, "Réduis <(λx y. x) y>.", "<λw. y>. Je renomme $\\lambda y$ en $\\lambda w$, puis je remplace $x$ par $y$.", nf("(λx y. x) y", "λw. y", 1)),
    # ---- 7
    PONT("Leçon 7 : fini ou pas fini", ["[c:f(2)]   reste à faire", "", "[m:3]      c'est fini", "", "while (1) { }   sans fin"], [r"\cle{(\lambda x.\, x)\ a}", r"\argu{a}", r"(\lambda x.\, x\ x)\ (\lambda x.\, x\ x)"], "un calcul est à faire, ou fini, ou bien il ne finit jamais."),
    DEF("Leçon 7 : la règle", "Une fonction avec son argument : un calcul à faire, un **rédex**.", r"\text{rédex} \;=\; (\lambda x.\,M)\ N", "Plus aucun rédex ? C'est fini : le terme est en **forme normale**."),
    SOL("Leçon 7 : exemple qui finit", "Réduis <(λx. x x) (λy. y)>.", RED("ex6", "(λx. x x) (λy. y)", *suite("(λx. x x) (λy. y)")), note="<λy. y> n'a plus de rédex : c'est la forme normale."),
    SOL("Leçon 7 : exemple sans fin", "Réduis $\\Omega =$ <(λx. x x) (λx. x x)>.", RED("ex8", OM, ("β", OM), ("β", OM), boucle=True), note="je retrouve toujours le même terme : $\\Omega$ n'a pas de forme normale."),
    TOI(7, "<x (λy. y)> est-il en forme normale ?", "Oui. À gauche, $x$ est une variable, pas une fonction $\\lambda$. Aucun rédex.", nf("x (λy. y)", "x (λy. y)", 0)),
    # ---- 8
    PONT("Leçon 8 : par où commencer ?", ["int un(int x) { return 1; }", "", "un([c:sans_fin()])", "", "le C reste bloqué !"], [r"(\lambda x.\,b)\ \cle{\Omega}", rf"\red\ b"], "le C calcule l'argument d'abord. En lambda, je peux choisir."),
    TAB("Leçon 8 : la règle", ["Stratégie", "Je commence par", "À savoir"], ["**Normale**", "le rédex le plus à gauche, à l'extérieur", "trouve la forme normale, si elle existe"], ["**Applicative**", "l'argument, à l'intérieur, comme le C", "peut tourner sans fin"], widths=[.2, .38, .38]),
    SOL("Leçon 8 : exemple", "Réduis <(λx. b) ((λx. x x) (λx. x x))> avec la stratégie normale.", RED("ex9", f"(λx. b) ({OM})", ("β", "b"), strat="normale"), note="l'argument est jeté sans être calculé."),
    TOI(8, "Deux ordres de calcul finissent. Résultats différents ?", "Non : même forme normale, aux noms près. C'est le théorème de **Church-Rosser**."),
    TAB("Pause : ce que je sais calculer", ["En C", "En lambda", "Le mot"], ["changer le nom du paramètre", "<λx. x> $\\aeq$ <λz. z>", "**α-renommage**"], ["exécuter l'appel", "$(\\lambda x.\\, M)\\ N \\red M[x:=N]$", "**β-réduction**"], ["un appel à faire", "$(\\lambda x.\\, M)\\ N$", "**rédex**"], ["le résultat final", "plus de rédex", "**forme normale**"], widths=[.34, .36, .24]),
]

# ================================================================== ÉTAPE 3
PROGRAMMER = [
    BD("Et les nombres ?",
       "En lambda, il n'y a ni `int`,\nni `if`. Seulement des fonctions.", G(P(f="triste"), TERM(10, "0 ? 1 ?", "if ?"), R("Alors, comment\nje programme ?")),
       "On **fabrique** vrai, faux, 0, 1, 2\navec des fonctions.", G(P(), TERM(10, "TRUE", "0 1 2 3"), S("Je construis\ntout moi-même !")),
       note="tout programme peut s'écrire avec des fonctions.", decor="classe"),
    PART(3, "Programmer", "trois petites leçons, puis une pause"),
    # ---- 9
    PONT("Leçon 9 : vrai et faux", ["[b:1] ? [m:a] : b    donne  [m:a]", "", "[b:0] ? a : [m:b]    donne  [m:b]"], [r"\nomme{\comb{TRUE}}\ \argu{a}\ b \reds \argu{a}", r"\nomme{\comb{FALSE}}\ a\ \argu{b} \reds \argu{b}"], "un booléen **choisit** entre deux valeurs."),
    DEF("Leçon 9 : la règle", "Vrai garde le **premier**. Faux garde le **deuxième**.", [r"\comb{TRUE} = \lambda x\,y.\, x", r"\comb{FALSE} = \lambda x\,y.\, y"], "Ce sont deux fonctions qui reçoivent deux arguments."),
    SOL("Leçon 9 : exemple", "Calcule <TRUE a b>.", RED("ex9b", "TRUE a b", *suite("TRUE a b")), note="vrai garde le premier : $a$."),
    PONT("Leçon 9 : le « et »", ["int et(int p, int q) {", "    return [c:p] ? [m:q] : [b:0];", "}"], [r"\lambda p\,q.\,\cle{p}\ \argu{q}\ \nomme{\comb{FALSE}}"], "$p$ est vrai ? La réponse est $q$. Sinon, la réponse est faux."),
    SOL("Leçon 9 : exemple avec « et »", "Calcule <AND TRUE FALSE>.", RED("ex10", "AND TRUE FALSE", *suite("AND TRUE FALSE"))),
    TOI(9, "Écris « ou » en lambda. En C : `p ? 1 : q`", "<λp q. p TRUE q>. Si $p$ est vrai, la réponse est vrai. Sinon, c'est $q$.", *[nf(f"OR {p} {q}", "FALSE" if p == q == "FALSE" else "TRUE") for p in VF for q in VF]),
    # ---- 10
    PONT("Leçon 10 : les nombres", ["x           [b:0] fois f", "", "f(x)        [b:1] fois f", "", "f(f(x))     [b:2] fois f"], [r"\nomme{\cn{0}} = \lambda f\,x.\, x", r"\nomme{\cn{1}} = \lambda f\,x.\, f\ x", r"\nomme{\cn{2}} = \lambda f\,x.\, f\ (f\ x)"], "un nombre dit **combien de fois** on applique $f$, comme une boucle."),
    CHAINE("Leçon 10 : le nombre 3 en action", 3, "Trois passages : c'est le nombre 3."),
    DEF("Leçon 10 : la règle du suivant", "Pour ajouter 1, je mets **un $f$ de plus** devant.".replace("**un $f$ de plus**", "un $f$ **de plus**"), r"\comb{SUCC} = \lambda n\,f\,x.\, f\ (n\ f\ x)", "En C, c'est `n + 1`. <n f x> fait $n$ fois $f$, puis j'en ajoute un."),
    SOL("Leçon 10 : exemple", "Calcule <SUCC 0>.", RED("ex11", "SUCC 0", ("δ", "(λn f x. f (n f x)) 0"), ("β", "λf x. f (0 f x)"), ("δ", "λf x. f ((λf x. x) f x)"), ("β", "λf x. f ((λx. x) x)"), ("β", "λf x. f x"), ("=", "1"))),
    TOI(10, "Écris le nombre 4 en lambda.", "<λf x. f (f (f (f x)))>. Je compte : quatre fois $f$.", alpha("4", "λf x. f (f (f (f x)))")),
    # ---- 11
    PONT("Leçon 11 : les types", ["[b:double] f([c:int] x)", "", "f(3)   donne un [b:double]"], [r"f : \cle{\sigma} \to \nomme{\tau}", r"f\ x : \nomme{\tau}"], "le type dit ce qui **entre** et ce qui **sort**."),
    DEF("Leçon 11 : la règle", "L'argument doit avoir le bon type, comme en C.", [r"x : \sigma \text{ donne } M : \tau \;\Rightarrow\; \lambda x.\,M : \sigma \to \tau", r"M : \sigma \to \tau \text{ et } N : \sigma \;\Rightarrow\; M\ N : \tau"], "Première ligne : écrire une fonction. Deuxième ligne : l'appeler."),
    SOL("Leçon 11 : exemple", "Trouve le type de <λf x. f x>.",
        CALC("ex12", (X(typ("f : α→β, x : α", "f", "α→β")), "variable $f$"), (X(typ("f : α→β, x : α", "x", "α")), "variable $x$"), (X(typ("f : α→β, x : α", "f x", "β")), "j'appelle $f$"), (X(typ("f : α→β", "λx. f x", "α→β")), "fonction : entrée $x$"), (X(typ("", "λf x. f x", "(α→β)→α→β")), "fonction : entrée $f$"), signe=""),
        note="$\\vdash$ se lit « donc ». À gauche, ce que je sais déjà."),
    TOI(11, "Quel est le type de <λx. x> ?", "$\\alpha \\to \\alpha$. Elle reçoit un $\\alpha$ et elle rend le même $\\alpha$."),
    TAB("Pause : ce que je sais programmer", ["En C", "En lambda", "L'idée"], ["`1` et `0` (vrai, faux)", "<λx y. x> et <λx y. y>", "choisir"], ["`p ? q : 0`", "<λp q. p q FALSE>", "« et »"], ["`f(f(x))`", "<λf x. f (f x)>", "le nombre 2"], ["`double f(int x)`", "$f : \\sigma \\to \\tau$", "le type"], widths=[.34, .36, .24]),
]
principal("λx. x", "α→α")

T6 = f"(λx y. y) ({OM}) a"
EXAMEN = [
    PART(4, "Examen type", "1 h 30, 20 points, sans document"),
    QEX(1, 3, "le cours", "Qu'est-ce qu'un rédex ?", "Qu'est-ce qu'une forme normale ?", "Qu'est-ce qu'un terme clos ? Donne un exemple."),
    QEX(2, 2, "variables libres", "Calcule les variables libres de <(λx. x y) (λz. z x)>."),
    QEX(3, 2, "α-équivalence", "Même fonction ou non ? Dis pourquoi.", r"a) <λx y. x y> et <λy x. y x> \quad b) <λx. y x> et <λy. y y>"),
    QEX(4, 2, "substitution", "Calcule, sans capture : <{λy. x (y z)|z := y}>."),
    QEX(5, 3, "β-réduction", "Réduis jusqu'à la forme normale. Montre chaque étape.", r"a) <(λx y. x) a b> \quad b) <(λx. x y) (λz. z)>", "c) <(λx y. y x) y (λz. z)>"),
    QEX(6, 2, "stratégies", "Soit $\\Omega =$ <(λx. x x) (λx. x x)> et $M = (\\lambda x\\,y.\\, y)\\ \\Omega\\ a$.", "a) Réduis $M$ avec la stratégie normale.", "b) Que se passe-t-il avec la stratégie applicative ?"),
    QEX(7, 2, "booléens", "« $p$ implique $q$ » est faux seulement si $p$ est vrai et $q$ est faux.", "Écris un terme $\\comb{IMP}$ qui calcule « $p$ implique $q$ ».", "Vérifie les quatre cas."),
    QEX(8, 2, "entiers de Church", "Calcule <SUCC 2>, étape par étape.", "Quel nombre trouves-tu ?"),
    QEX(9, 2, "types", "Trouve le type de <λx y. y x>.", "Écris une ligne pour chaque règle."),
]

CORRIGE = [
    PART(5, "Le corrigé", "cherche d'abord, regarde ensuite"),
    TAB("Corrigé 1 : le cours", ["Mot", "Réponse", "Exemple"], ["**Rédex**", "un terme de la forme $(\\lambda x.\\, M)\\ N$", "<(λx. x) a>"], ["**Forme normale**", "un terme sans aucun rédex", "<λx. x>"], ["**Terme clos**", "un terme sans variable libre", "<λx y. x>"], widths=[.22, .46, .24]),
    SOL("Corrigé 2 : variables libres", "Les variables libres de <(λx. x y) (λz. z x)>.",
        CALC("co2", (vl("(λx. x y) (λz. z x)"), "départ"), (vl("λx. x y") | vl("λz. z x"), "application : je réunis"), ((vl("x y") - "x").p() | (vl("z x") - "z").p(), "fonctions : j'enlève $x$, et j'enlève $z$"), ((ens("x", "y") - "x").p() | (ens("x", "z") - "z").p(), "les variables de <x y> et de <z x>"), (ens("y") | ens("x"), "j'enlève"), (ens("x", "y"), "je réunis")),
        note="le $x$ de droite est libre : $\\lambda x$ ne couvre que la gauche."),
    TAB("Corrigé 3 : α-équivalence", ["Les deux termes", "Réponse", "Pourquoi"], ["a) <λx y. x y>, <λy x. y x>", "**oui**", "le premier argument reçoit le deuxième"], ["b) <λx. y x>, <λy. y y>", "**non**", "le $y$ libre est capturé"], widths=[.36, .14, .44]),
    SOL("Corrigé 4 : substitution", "Calcule <{λy. x (y z)|z := y}>.",
        CALC("co4", ("{λy. x (y z)|z := y}", "danger : $y$ est libre dans ce que je mets"), ("{λw. x (w z)|z := y}", "$\\alpha$ : je renomme $y$ en $w$", "\\aeq"), ("λw. {x (w z)|z := y}", "plus de danger : j'entre"), ("λw. {x|z := y} {w z|z := y}", "application : des deux côtés"), ("λw. x {w z|z := y}", "$x$ reste"),
             ("λw. x ({w|z := y} {z|z := y})", "application : des deux côtés"), ("λw. x (w y)", "$w$ reste, $z$ devient $y$"))),
    SOL("Corrigé 5 a", "Réduis <(λx y. x) a b>.", RED("co5a", "(λx y. x) a b", *suite("(λx y. x) a b")), note="$y$ n'est pas dans le corps : $b$ disparaît."),
    SOL("Corrigé 5 b", "Réduis <(λx. x y) (λz. z)>.", RED("co5b", "(λx. x y) (λz. z)", *suite("(λx. x y) (λz. z)"))),
    SOL("Corrigé 5 c", "Réduis <(λx y. y x) y (λz. z)>.", RED("co5c", "(λx y. y x) y (λz. z)", ("α", "(λx w. w x) y (λz. z)"), ("β", "(λw. w y) (λz. z)"), ("β", "(λz. z) y"), ("β", "y")), note="le piège : renommer $\\lambda y$ avant de donner le $y$ libre."),
    SOL("Corrigé 6 a : stratégie normale", "Je réduis d'abord le rédex le plus à gauche.", RED("co6a", T6, ("β", "(λy. y) a"), ("β", "a"), strat="normale"), note="$\\Omega$ est jeté sans être calculé. Le résultat est $a$."),
    SOL("Corrigé 6 b : stratégie applicative", "Je réduis d'abord l'argument $\\Omega$.", RED("co6b", T6, ("β", T6), ("β", T6), strat="applicative", boucle=True), note="$\\Omega$ redonne $\\Omega$ : ce calcul ne finit jamais."),
    PONT("Corrigé 7 : trouver le terme", ["int imp(int p, int q) {", "    return [c:p] ? [m:q] : [b:1];", "}"], [r"\comb{IMP} = \lambda p\,q.\,\cle{p}\ \argu{q}\ \nomme{\comb{TRUE}}"], "$p$ est vrai ? La réponse est $q$. Sinon, la réponse est vrai."),
    TAB("Corrigé 7 : les quatre cas", ["$p$", "$q$", "<p q TRUE>", "Résultat"], ["<TRUE>", "<TRUE>", "<TRUE TRUE TRUE>", "le premier : <TRUE>"], ["<TRUE>", "<FALSE>", "<TRUE FALSE TRUE>", "le premier : <FALSE>"], ["<FALSE>", "<TRUE>", "<FALSE TRUE TRUE>", "le deuxième : <TRUE>"], ["<FALSE>", "<FALSE>", "<FALSE FALSE TRUE>", "le deuxième : <TRUE>"], widths=[.14, .14, .32, .32]),
    SOL("Corrigé 8 : SUCC 2", "Calcule <SUCC 2>.", RED("co8", "SUCC 2", ("δ", "(λn f x. f (n f x)) 2"), ("β", "λf x. f (2 f x)"), ("δ", "λf x. f ((λf x. f (f x)) f x)"), ("β", "λf x. f ((λx. f (f x)) x)"), ("β", "λf x. f (f (f x))"), ("=", "3")), note="trois fois $f$ : le nombre est 3."),
    SOL("Corrigé 9 : le type", "Trouve le type de <λx y. y x>.",
        CALC("co9", (X(typ("x : α, y : α→β", "y", "α→β")), "variable $y$ : elle reçoit $x$"), (X(typ("x : α, y : α→β", "x", "α")), "variable $x$"), (X(typ("x : α, y : α→β", "y x", "β")), "application"), (X(typ("x : α", "λy. y x", "(α→β)→β")), "fonction : entrée $y$"), (X(typ("", "λx y. y x", "α→(α→β)→β")), "fonction : entrée $x$"), signe="")),
    TXT("Avant de rendre la copie", "Une étape par ligne, avec le rédex souligné.", "Un nom libre dans l'argument ? Je renomme **avant** de réduire.", "À la fin : reste-t-il un rédex ?"),
]
affirme(nf("(λx. x x) ((λy. y) z)", "z z"), "Church-Rosser")
principal("λx y. y x", "α→(α→β)→β"), principal("λf x. f x", "(α→β)→α→β")
affirme(sum((3, 2, 2, 2, 3, 2, 2, 2, 2)) == 20, "barème")

SLIDES = LIRE + CALCULER + PROGRAMMER + EXAMEN + CORRIGE
