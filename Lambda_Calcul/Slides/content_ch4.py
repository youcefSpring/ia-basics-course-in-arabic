"""Chapitre 4 : les 14 exercices du cours, un énoncé puis la solution étape par étape."""
from kit import *

NUM, BADGE = 4, "Chapitre 4"
TITLE = "Exercices corrigés"
SUB = "14 exercices : l'énoncé, puis toute la solution"
GOALS = ["les exercices 1 à 5 : lire, chercher les variables, remplacer ;", "les exercices 6 à 9 : réduire et choisir une stratégie ;", "les exercices 10 à 14 : booléens, entiers, récursion, types."]

OM = "(λx. x x) (λx. x x)"
X = lambda s: ("tex", s)
P_ = lambda t: ("tex", tex(t, toutes=True))
WG = {"W": "(λx. g (x x)) (λx. g (x x))"}


def E_(n, titre, *l):
    return TXT(f"Exercice {n} : {titre}", *l)


def dedans(t, cadre):
    """Les pas de t, faits à l'intérieur d'un cadre : NOT (•)."""
    return [(op, cadre.replace("•", x), *z) for op, x, *z in suite(t)]


affirme(nf("SUCC 1", "2"), "SUCC 1"), affirme(nf("EVEN 2", "TRUE"), "EVEN 2"), affirme(nf("EVEN 3", "FALSE"), "EVEN 3"), affirme(nf("S K K a", "a", 5), "SKK")
for p, q, r in [("TRUE", "TRUE", "FALSE"), ("TRUE", "FALSE", "TRUE"), ("FALSE", "TRUE", "TRUE"), ("FALSE", "FALSE", "FALSE")]:
    affirme(nf(f"XOR {p} {q}", r), f"XOR {p} {q}")

SLIDES = [
    BD("Avant de commencer",
       "Je lis la solution tout de suite.\nJe crois que j'ai compris !", G(P(c="rose"), lambda L: sheet(10, 12, 13, 16), S("Facile ! Je lis,\net c'est bon.")),
       "D'abord une feuille et un stylo.\n**Ensuite** la solution.", G(P(c="rose"), I(10, 13, "faPen", "menthe"), S("J'essaie, je me trompe,\nj'apprends.")),
       note="cherche 5 minutes **avant** de regarder la réponse.", decor="classe"),
    # ---------------------------------------------------------------- 1
    E_(1, "les parenthèses", "Écris **toutes** les parenthèses de chaque terme.", "1) <a b c d> \\quad 2) <λx y. x y z>", "3) <λx. x (λy. y x)> \\quad 4) <(λx. x) y z>"),
    CALC("Exercice 1 : solution 1 et 2", (X("a\\ b\\ c\\ d"), "1) on groupe à gauche", ""), (X("(((a\\ b)\\ c)\\ d)"), "$a$ avec $b$, puis $c$, puis $d$"), (X(tex("λx y. x y z")), "2) deux $\\lambda$ regroupés", ""), (X("\\lambda x.\\,\\lambda y.\\, x\\ y\\ z"), "je sépare les $\\lambda$"),
         (X("\\lambda x.\\,\\lambda y.\\,((x\\ y)\\ z)"), "à gauche d'abord"), (X("(\\lambda x.\\,(\\lambda y.\\,((x\\ y)\\ z)))"), "chaque corps va jusqu'au bout")),
    CALC("Exercice 1 : solution 3 et 4", (X(tex("λx. x (λy. y x)")), "3) le corps de $\\lambda y$ est <y x>", ""), (X("\\lambda x.\\, x\\ (\\lambda y.\\,(y\\ x))"), "parenthèses du corps de $\\lambda y$"), (X("(\\lambda x.\\,(x\\ (\\lambda y.\\,(y\\ x))))"), "parenthèses du corps de $\\lambda x$"),
         (X(tex("(λx. x) y z")), "4) deux arguments : $y$, puis $z$", ""), (X("((\\lambda x.\\, x)\\ y)\\ z"), "d'abord $y$"), (X("(((\\lambda x.\\, x)\\ y)\\ z)"), "puis $z$")),
    # ---------------------------------------------------------------- 2
    E_(2, "l'arbre d'un terme", "Dessine l'arbre de <λx. x (λy. y x)>.", "Dessine l'arbre de <(λx. x x) (λy. y)>.", "Rappel : $\\lambda$ a un enfant, @ a deux enfants."),
    ARBRE("Exercice 2 : solution 1", "λx. x (λy. y x)", "La racine est un $\\lambda$ : le terme entier est une **fonction**."),
    ARBRE("Exercice 2 : solution 2", "(λx. x x) (λy. y)", "La racine est @, avec un $\\lambda$ à gauche : c'est un **rédex**."),
    # ---------------------------------------------------------------- 3
    E_(3, "variables libres et liées", "Pour chaque terme : les variables libres, les liées. Est-il clos ?", "1) <(λx. x y) (λy. y z)> \\quad 2) <λx. (λy. x y z) y>", "3) <λf x. f (f x)>"),
    LIENS("Exercice 3 : solution 1, le dessin", "(λx. x y) (λy. y z)"),
    CALC("Exercice 3 : solution 1, le calcul", (vl("(λx. x y) (λy. y z)"), "le terme"), (vl("λx. x y") | vl("λy. y z"), "application : je réunis"), ((vl("x y") - "x").p() | (vl("y z") - "y").p(), "fonctions : j'enlève $x$, et j'enlève $y$"),
         ((ens("x", "y") - "x").p() | (ens("y", "z") - "y").p(), "les variables de <x y> et de <y z>"), (ens("y") | ens("z"), "j'enlève"), (ens("y", "z"), "je réunis : non clos"), note="liées : $x$ et $y$. Le nom $y$ est libre à gauche, lié à droite."),
    LIENS("Exercice 3 : solution 2, le dessin", "λx. (λy. x y z) y"),
    CALC("Exercice 3 : solution 2, le calcul", (vl("λx. (λy. x y z) y"), "le terme"), (vl("(λy. x y z) y") - "x", "fonction : j'enlève $x$"), ((vl("λy. x y z") | vl("y")).p() - "x", "application : je réunis"), (((vl("x y z") - "y").p() | vl("y")).p() - "x", "fonction : j'enlève $y$, à gauche"),
         (((ens("x", "y", "z") - "y").p() | ens("y")).p() - "x", "les variables de <x y z>, et $y$"), ((ens("x", "z") | ens("y")).p() - "x", "j'enlève $y$"), (ens("x", "y", "z") - "x", "je réunis"), (ens("y", "z"), "j'enlève $x$ : non clos"),
         note="liées : $x$ et $y$. Ici aussi, $y$ est libre **et** liée."),
    LIENS("Exercice 3 : solution 3, le dessin", "λf x. f (f x)"),
    CALC("Exercice 3 : solution 3, le calcul", (vl("λf x. f (f x)"), "le terme"), (vl("λx. f (f x)") - "f", "fonction : j'enlève $f$"), ((vl("f (f x)") - "x").p() - "f", "fonction : j'enlève $x$"), ((ens("f", "x") - "x").p() - "f", "les variables de <f (f x)>"),
         (ens("f") - "f", "j'enlève $x$"), (ens(), "j'enlève $f$ : plus rien, le terme est **clos**"), note="liées : $f$ et $x$."),
    # ---------------------------------------------------------------- 4
    E_(4, "alpha-équivalence", "Même fonction, ou pas ? Dis pourquoi.", "1) <λx. x y> et <λz. z y> \\quad 2) <λx. x y> et <λy. y y>", "3) <λx y. x> et <λy x. y> \\quad 4) <λx y. x> et <λx y. y>"),
    TAB("Exercice 4 : solution", ["Les deux termes", "Réponse", "Pourquoi"], ["1) <λx. x y>, <λz. z y>", "**oui**", "$x$ devient $z$, un nom neuf"], ["2) <λx. x y>, <λy. y y>", "**non**", "le $y$ libre est capturé"], ["3) <λx y. x>, <λy x. y>", "**oui**", "les deux rendent le premier argument"],
        ["4) <λx y. x>, <λx y. y>", "**non**", "le premier, puis le deuxième argument"], widths=[.36, .14, .44]),
    RED("Exercice 4 : le cas 3, pas à pas", "λx y. x", ("α", "λz y. z", "$y$ est déjà pris. Je passe par un nom neuf : $z$."), ("α", "λz x. z", "Maintenant $x$ n'est plus écrit nulle part : je peux renommer $y$ en $x$."), ("α", "λy x. y", "Et $y$ n'est plus écrit nulle part : je renomme $z$ en $y$."),
        clics=1, dep="Je veux arriver à <λy x. y>, sans jamais capturer.", fin="Trois renommages : les deux termes sont $\\alpha$-équivalents."),
    # ---------------------------------------------------------------- 5
    E_(5, "substitution", "Calcule, sans capture :", "1) <{x (λx. x) | x := a}> \\quad 2) <{λy. x y | x := y}>", "3) <{λy. x y | x := λz. z}> \\quad 4) <{λx. x z | z := x}>"),
    CALC("Exercice 5 : solution 1", ("{x (λx. x) | x := a}", "à calculer"), ("{x | x := a} {λx. x | x := a}", "application : j'entre des deux côtés"), ("a {λx. x | x := a}", "le premier $x$ est libre : il devient $a$"), ("a (λx. x)", "ce $x$ est lié : je m'arrête")),
    CALC("Exercice 5 : solution 2", ("{λy. x y | x := y}", "danger : $y$ est libre dans ce que je mets"), ("{λy'. x y' | x := y}", "$\\alpha$ : je renomme $y$ en $y'$", "\\aeq"), ("λy'. {x y' | x := y}", "plus de danger : j'entre"), ("λy'. {x | x := y} {y' | x := y}", "application : des deux côtés"),
         ("λy'. y {y' | x := y}", "$x$ devient $y$"), ("λy'. y y'", "$y'$ reste")),
    CALC("Exercice 5 : solution 3", ("{λy. x y | x := λz. z}", "<λz. z> est clos : pas de danger"), ("λy. {x y | x := λz. z}", "j'entre"), ("λy. {x | x := λz. z} {y | x := λz. z}", "application : des deux côtés"), ("λy. (λz. z) {y | x := λz. z}", "$x$ devient <λz. z>"), ("λy. (λz. z) y", "$y$ reste"),
         note="n'oublie pas les parenthèses autour de <λz. z>."),
    CALC("Exercice 5 : solution 4", ("{λx. x z | z := x}", "danger : $x$ est libre dans ce que je mets"), ("{λw. w z | z := x}", "$\\alpha$ : je renomme $x$ en $w$", "\\aeq"), ("λw. {w z | z := x}", "plus de danger : j'entre"), ("λw. {w | z := x} {z | z := x}", "application : des deux côtés"),
         ("λw. w {z | z := x}", "$w$ reste"), ("λw. w x", "$z$ devient $x$")),
    # ---------------------------------------------------------------- 6
    E_(6, "$\\beta$-réduction", "Réduis jusqu'à la forme normale. Montre chaque étape.", "1) <(λx. x x) (λy. y)> \\quad 2) <(λf x. f (f x)) (λy. y) a>", "3) <(λx y. x) y>. Attention au piège !"),
    RED("Exercice 6 : solution 1", "(λx. x x) (λy. y)", ("β", "(λy. y) (λy. y)"), ("β", "λy. y"), clics=1, dep="Un seul rédex : le terme entier.", fin="**2 étapes.** Le résultat est l'identité."),
    RED("Exercice 6 : solution 2", "(λf x. f (f x)) (λy. y) a", *suite("(λf x. f (f x)) (λy. y) a"), clics=1, dep="Deux arguments : <λy. y>, puis $a$.", fin="**4 étapes.** Le résultat est $a$."),
    RED("Exercice 6 : solution 3", "(λx y. x) y", ("α", "(λx y'. x) y", "Je renomme le $y$ lié en $y'$. Plus de danger."), ("β", "λy'. y", "Je mets $y$ à la place de $x$. Ce $y$ reste libre."), dep="Piège ! L'argument $y$ est libre, et il irait sous $\\lambda y$ : capture.",
        fin="Un renommage, puis **1 étape** $\\beta$. La fonction rend toujours $y$."),
    # ---------------------------------------------------------------- 7
    E_(7, "forme normale ou non ?", "Est-ce une forme normale ? Sinon, montre un rédex.", "1) <λx. x (λy. y)> \\quad 2) <x ((λy. y) z)>", "3) <(λx. x x) (λx. x x)> \\quad 4) <λf. f f>"),
    TAB("Exercice 7 : solution", ["Terme", "Normale ?", "Pourquoi"], ["1) <λx. x (λy. y)>", "**oui**", "$x$ est une variable, pas une fonction $\\lambda$"], ["2) <x ((λy. y) z)>", "**non**", "le rédex est <(λy. y) z>"], ["3) <(λx. x x) (λx. x x)>", "**non**", "c'est $\\Omega$ : il se réduit sans fin"],
        ["4) <λf. f f>", "**oui**", "$f$ est une variable : aucun rédex"], widths=[.36, .16, .42]),
    # ---------------------------------------------------------------- 8
    E_(8, "stratégies", "Réduis avec la stratégie normale, puis applicative :", "1) $(\\lambda x.\\, z)\\ \\Omega$, avec $\\Omega =$ <(λx. x x) (λx. x x)>", "2) <(λx. x x) ((λy. y) z)>. Le résultat est-il le même ?"),
    RED("Exercice 8 : solution 1, normale", "(λx. z) (" + OM + ")", ("β", "z", "$x$ n'est pas dans le corps : $\\Omega$ est jeté sans être calculé."), strat="normale", clics=1, dep="L'extérieur d'abord : $\\lambda x$ prend $\\Omega$ tout entier.", fin="**1 étape.** Le résultat est $z$."),
    RED("Exercice 8 : solution 1, applicative", "(λx. z) (" + OM + ")", ("β", "(λx. z) (" + OM + ")", "$\\Omega$ redonne $\\Omega$. Je suis revenu au départ."), strat="applicative", clics=1, dep="L'intérieur d'abord : je dois calculer $\\Omega$.", fin="Je tourne en rond : ce calcul **ne termine pas**.", boucle=True),
    RED("Exercice 8 : solution 2, normale", "(λx. x x) ((λy. y) z)", ("β", "((λy. y) z) ((λy. y) z)"), ("β", "z ((λy. y) z)"), ("β", "z z"), strat="normale", clics=1, dep="L'extérieur d'abord.", fin="**3 étapes.** Le résultat est <z z>."),
    RED("Exercice 8 : solution 2, applicative", "(λx. x x) ((λy. y) z)", ("β", "(λx. x x) z"), ("β", "z z"), strat="applicative", clics=1, dep="L'intérieur d'abord : l'argument <(λy. y) z>.", fin="**2 étapes.** Même résultat <z z> : c'est Church-Rosser."),
    # ---------------------------------------------------------------- 9
    E_(9, "$\\eta$-réduction", "Quelles réductions sont correctes ?", "1) <λx. g x> $\\to_\\eta g$ \\quad 2) <λx. x x> $\\to_\\eta x$", "3) <λx. (λy. y) x> $\\to_\\eta$ <λy. y> \\quad 4) <λx. f x x> $\\to_\\eta$ <f x>"),
    TAB("Exercice 9 : solution", ["Terme", "$M$", "$\\VL(M)$", "Correct ?"], ["1) <λx. g x>", "$g$", "$\\{g\\}$ : pas de $x$", "**oui**"], ["2) <λx. x x>", "$x$", "$\\{x\\}$ : $x$ est là !", "**non**"], ["3) <λx. (λy. y) x>", "<λy. y>", "$\\emptyset$ : pas de $x$", "**oui**"],
        ["4) <λx. f x x>", "<f x>", "$\\{f, x\\}$ : $x$ est là !", "**non**"], widths=[.28, .17, .33, .16], ligne="Je cherche $M$ dans $\\lambda x.\\, M\\ x$. Puis je teste : $x$ est-elle libre dans $M$ ?"),
    # ---------------------------------------------------------------- 10
    E_(10, "booléens", "1) Calcule <NOT TRUE> et <OR FALSE TRUE>, étape par étape.", "2) On pose <XOR> $=$ <λp q. p (NOT q) q>.", "Vérifie sa table de vérité (« ou exclusif »)."),
    RED("Exercice 10 : <NOT TRUE>", "NOT TRUE", *suite("NOT TRUE"), clics=1, dep="Non vrai : on attend faux.", fin="**3 étapes** $\\beta$. Non vrai = faux."),
    RED("Exercice 10 : <OR FALSE TRUE>", "OR FALSE TRUE", *suite("OR FALSE TRUE"), clics=1, dep="Faux **ou** vrai : on attend vrai.", fin="**4 étapes** $\\beta$. Faux ou vrai = vrai."),
    RED("Exercice 10 : <XOR p q>", "XOR p q", *suite("XOR p q"), clics=1, dep="Je garde $p$ et $q$ : un seul calcul pour les quatre cas.", fin="$p$ choisit : si $p$ est vrai, il garde <NOT q>. Sinon, il garde $q$."),
    TAB("Exercice 10 : la table de <XOR>", ["$p$", "$q$", "$p$ garde", "<XOR p q>"], ["<TRUE>", "<TRUE>", "<NOT TRUE>", "<FALSE>"], ["<TRUE>", "<FALSE>", "<NOT FALSE>", "<TRUE>"], ["<FALSE>", "<TRUE>", "$q$, donc <TRUE>", "<TRUE>"], ["<FALSE>", "<FALSE>", "$q$, donc <FALSE>", "<FALSE>"], widths=[.2, .2, .3, .24],
        ligne="Vrai quand **exactement un** des deux est vrai."),
    # ---------------------------------------------------------------- 11
    E_(11, "entiers de Church", "1) Calcule <SUCC 1> et <PLUS 1 2>.", "2) Que vaut <MULT 2 2> ? Pense à « $m$ paquets de $n$ ».", "3) Calcule <ISZERO 2>."),
    RED("Exercice 11 : <SUCC 1>", "SUCC 1", *suite("SUCC 1"), ("=", "2", "Je compte deux $f$ : c'est <2>."), clics=1, dep="On attend <2>.", fin="**3 étapes** $\\beta$ : $1 + 1 = 2$."),
    RED("Exercice 11 : <PLUS 1 2>", "PLUS 1 2", *suite("PLUS 1 2"), ("=", "3", "Je compte trois $f$ : c'est <3>."), clics=1, dep="On attend <3>.", fin="**6 étapes** $\\beta$ : $1 + 2 = 3$."),
    RED("Exercice 11 : <MULT 2 2>", "MULT 2 2", *suite("MULT 2 2"), ("=", "4", "Je compte quatre $f$ : c'est <4>."), clics=1, dep="2 paquets de 2 : on attend <4>.", fin="**7 étapes** $\\beta$ : $2 \\times 2 = 4$."),
    RED("Exercice 11 : <ISZERO 2>", "ISZERO 2", *suite("ISZERO 2", notes={6: "<λz. FALSE> ne regarde pas son argument : il répond <FALSE>."}), clics=1, dep="Deux est-il zéro ? On attend <FALSE>.", fin="**4 étapes** $\\beta$. 2 n'est pas zéro."),
    # ---------------------------------------------------------------- 12
    E_(12, "pair ou impair", "On pose <EVEN> $=$ <λn. n NOT TRUE>.", "Calcule <EVEN 2> et <EVEN 3>.", "Que fait <EVEN> ?"),
    RED("Exercice 12 : <EVEN 2>, début", "EVEN 2", *suite("EVEN 2")[:5], clics=1, dep="<EVEN> applique <NOT> deux fois à <TRUE>.", fin="Il reste deux <NOT>. Je commence par celui de l'intérieur."),
    RED("Exercice 12 : <EVEN 2>, fin", "NOT (NOT TRUE)", *dedans("NOT TRUE", "NOT (•)")[:-1], ("β", "NOT FALSE", "Le <NOT> de l'intérieur a donné <FALSE>."), *suite("NOT FALSE"), clics=1, dep="Je calcule d'abord <NOT TRUE>, dans les parenthèses.", fin="<EVEN 2> donne <TRUE> : 2 est **pair**."),
    RED("Exercice 12 : <EVEN 3>, début", "EVEN 3", *suite("EVEN 3")[:5], clics=1, dep="<EVEN> applique <NOT> trois fois à <TRUE>.", fin="Les deux <NOT> de l'intérieur : <NOT (NOT TRUE)>. On vient de le calculer !"),
    CALC("Exercice 12 : <EVEN 3>, fin", ("NOT (NOT (NOT TRUE))", "le terme"), ("NOT TRUE", "<NOT (NOT TRUE)> donne <TRUE> (deux diapos avant)"), ("FALSE", "<NOT TRUE> donne <FALSE> (exercice 10)"), signe="=_\\beta",
         note="<EVEN> dit si un nombre est **pair** : chaque <NOT> inverse la réponse."),
    # ---------------------------------------------------------------- 13
    E_(13, "combinateurs et point fixe", "1) Réduis <S K K a> : montre les 5 étapes.", "2) Montre que <K I a b> donne $b$. À quel booléen ressemble <K I> ?", "3) Montre que <Y g> donne $g\\ W$, avec $W =$ <(λx. g (x x)) (λx. g (x x))>."),
    RED("Exercice 13 : <S K K a>", "S K K a", *suite("S K K a"), clics=1, dep="Trois arguments : <K>, <K> et $a$.", fin="**5 étapes** $\\beta$. <S K K> rend son argument, comme <I>."),
    RED("Exercice 13 : <K I a b>", "K I a b", *suite("K I a b"), clics=1, dep="<K> garde <I> et jette $a$.", fin="Il rend le **deuxième** argument : <K I> ressemble à <FALSE>."),
    RED("Exercice 13 : <Y g>", "Y g", ("δ", "(λf. (λx. f (x x)) (λx. f (x x))) g"), ("β", "(λx. g (x x)) (λx. g (x x))", "Ce terme est exactement $W$."), ("β", "g ((λx. g (x x)) (λx. g (x x)))", "L'argument vert est mis deux fois. Un $g$ apparaît devant."), ("=", "g W"),
        defs=WG, clics=1, dep="Je remplace le nom <Y>, puis je réduis.", fin="<Y g> donne $W$, puis $g\\ W$ : c'est la propriété de **point fixe**."),
    # ---------------------------------------------------------------- 14
    E_(14, "types simples", "Donne le type le plus général, ou dis pourquoi il n'y en a pas.", "1) <λx y. y> \\quad 2) <λf x. f x>", "3) <λf g x. f (g x)> \\quad 4) <λx. x x>"),
    CALC("Exercice 14 : solution 1", (X(typ("x : α, y : β", "y", "β")), "variable : je lis $y : \\beta$"), (X(typ("x : α", "λy. y", "β→β")), "fonction : entrée $y : \\beta$"), (X(typ("", "λx y. y", "α→β→β")), "fonction : entrée $x : \\alpha$"), signe="", note="c'est <FALSE> : il rend le deuxième argument."),
    CALC("Exercice 14 : solution 2", (X(typ("f : α→β, x : α", "f", "α→β")), "variable $f$ : elle doit accepter $x$"), (X(typ("f : α→β, x : α", "x", "α")), "variable $x$"), (X(typ("f : α→β, x : α", "f x", "β")), "application : il sort un $\\beta$"), (X(typ("f : α→β", "λx. f x", "α→β")), "fonction : entrée $x$"),
         (X(typ("", "λf x. f x", "(α→β)→α→β")), "fonction : entrée $f$"), signe=""),
    CALC("Exercice 14 : solution 3", (X(r"\Gamma = f : \beta \to \gamma,\ g : \alpha \to \beta,\ x : \alpha"), "la liste des variables, notée $\\Gamma$"), (X(r"\Gamma \vdash g\ x : \beta"), "$g$ prend $x : \\alpha$, il sort un $\\beta$"), (X(r"\Gamma \vdash f\ (g\ x) : \gamma"), "$f$ prend ce $\\beta$, il sort un $\\gamma$"),
         (X(r"f : \beta \to \gamma,\ g : \alpha \to \beta \vdash \lambda x.\, f\ (g\ x) : \alpha \to \gamma"), "entrée $x$"), (X(r"f : \beta \to \gamma \vdash \lambda g\,x.\, f\ (g\ x) : (\alpha \to \beta) \to \alpha \to \gamma"), "entrée $g$"),
         (X(typ("", "λf g x. f (g x)", "(β→γ)→(α→β)→α→γ")), "entrée $f$"), signe="", note="c'est la **composition** : $g$ d'abord, puis $f$."),
    CALC("Exercice 14 : solution 4", (X(r"x : \sigma"), "je donne un type à $x$"), (X(r"x : \sigma \to \tau"), "dans <x x>, le premier $x$ reçoit un $\\sigma$"), (X(r"\sigma = \sigma \to \tau"), "$x$ a un seul type"), (X(r"\text{impossible}"), "$\\sigma$ serait plus long que lui-même"), signe="", note="<λx. x x> n'a pas de type simple."),
    # ---------------------------------------------------------------- fin
    Q("<λx. M N> ou <(λx. M) N> : lequel est un rédex ?", "**Le deuxième.** <(λx. M)> reçoit l'argument $N$.", len(redex("(λx. M) N")) == 1, not redex("λx. M N"), titre="Dernières questions (1)"),
    Q("Quelle stratégie trouve toujours la forme normale, si elle existe ?", "**La stratégie normale** : le rédex le plus à gauche, le plus à l'extérieur.", titre="Dernières questions (2)"),
    Q("<0> et <FALSE> : quel est le lien ?", "C'est **le même terme**, aux noms près : <λf x. x> $\\aeq$ <λx y. y>.", alpha("0", "FALSE"), titre="Dernières questions (3)"),
    CARDS("Les pièges à éviter", ("corail", "faExclamationTriangle", "Parenthèses", "<λx. M N> n'est pas\n<(λx. M) N>"), ("corail", "faExclamationTriangle", "Capture", "renommer avant\nde remplacer"), ("corail", "faExclamationTriangle", "Variables liées", "on remplace seulement\nles variables libres"),
          ("corail", "faExclamationTriangle", "Faux rédex", "<x a> n'est pas un rédex :\n$x$ n'est pas un $\\lambda$"), note="un doute ? Dessine l'arbre du terme."),
    MAP("Tout le cours en une carte", "Lambda-\ncalcul", ("1. Les termes", "$x$, $\\lambda x.\\, M$, $M\\ N$", "prune"), ("2. Variables", "libre ou liée ; $\\alpha$", "rose"), ("3. Calculer", "<(λx. M) N> $\\red$ <{M | x := N}>", "menthe"),
        ("4. Résultat", "forme normale, unique", "soleil"), ("5. Programmer", "booléens, entiers", "bleu"), ("6. Aller plus loin", "récursion <Y>, types", "corail"), note="une seule idée partout : donner un argument, c'est **remplacer**."),
]
for t, ty in [("λx y. y", "α→β→β"), ("λf x. f x", "(α→β)→α→β"), ("λf g x. f (g x)", "(β→γ)→(α→β)→α→γ"), ("λx. x x", None)]:
    principal(t, ty)
typ("f : β→γ, g : α→β, x : α", "g x", "β"), typ("f : β→γ, g : α→β, x : α", "f (g x)", "γ"), typ("f : β→γ, g : α→β", "λx. f (g x)", "α→γ"), typ("f : β→γ", "λg x. f (g x)", "(α→β)→α→γ")
for a, b, v in [("λx. x y", "λz. z y", True), ("λx. x y", "λy. y y", False), ("λx y. x", "λy x. y", True), ("λx y. x", "λx y. y", False)]:
    affirme(alpha(a, b) == v, f"exercice 4 : {a}, {b}")
for t, v in [("λx. x (λy. y)", True), ("x ((λy. y) z)", False), (OM, False), ("λf. f f", True)]:
    affirme((not redex(t)) == v, f"exercice 7 : {t}")
for m, v in [("g", True), ("x", False), ("λy. y", True), ("f x", False)]:
    affirme(("x" not in VL(m)) == v, f"exercice 9 : {m}")
