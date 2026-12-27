"""Chapitre 3 : programmer (booléens, couples, entiers de Church, Y, S K I, types simples)."""
from kit import *

NUM, BADGE = 3, "Chapitre 3"
TITLE = "Programmer avec des fonctions"
SUB = "Vrai, faux, les nombres, la récursion, les types"
GOALS = ["coder vrai, faux, les **couples** et les **nombres** avec des fonctions ;", "calculer $+$ et $\\times$ sur les entiers de Church ;", "expliquer la **récursion** avec $\\comb{Y}$, et donner un **type** simple."]

for p, q in [(p, q) for p in ("TRUE", "FALSE") for q in ("TRUE", "FALSE")]:       # les tables de vérité
    b = {"TRUE": True, "FALSE": False}
    n = lambda v: "TRUE" if v else "FALSE"
    affirme(nf(f"AND {p} {q}", n(b[p] and b[q])), f"AND {p} {q}")
    affirme(nf(f"OR {p} {q}", n(b[p] or b[q])), f"OR {p} {q}")
    affirme(nf(f"NOT {p}", n(not b[p])), f"NOT {p}")
for t, r, k in [("IF TRUE a b", "a", 5), ("IF FALSE a b", "b", 5), ("PRED 3", "2", 11), ("PRED 0", "0", 4), ("PLUS 2 3", "5", 6), ("MULT 2 3", "6", 7), ("FACT 3", "6", 694)]:
    affirme(nf(t, r, k), f"{t} = {r} en {k} étapes")

W = {"W": "(λx. G (x x)) (λx. G (x x))"}
R_ = {**W, "R": "MULT 0 (W (PRED 0))"}
WF = {"W": "(λx. F (x x)) (λx. F (x x))"}


def paquets(L):
    """MULT 2 3 : 2 paquets de 3."""
    s = ""
    for i in range(2):
        s += rf"\node[draw=menthe, fill=brume, line width=1.2pt, rounded corners=3mm, minimum width=58mm, minimum height=20mm, visible on=<{i + 1}->] at ({-33 + 66 * i},7) {{}};"
        s += "".join(rf"\node[circle, draw=prune, fill=lavande, thick, minimum size=11mm, font=\large, visible on=<{i + 1}->] at ({-33 + 66 * i + 16 * (j - 1)},7) {{$f$}};" for j in range(3))
        s += rf"\node[text=menthe!80!black, font=\small\bfseries, visible on=<{i + 1}->] at ({-33 + 66 * i},-7) {{paquet {i + 1} : 3 fois $f$}};"
    return toile(s + r"\node[visible on=<3->, font=\large] at (0,-19) {$\comb{MULT}\ \cn{2}\ \cn{3} = \cn{6}$ : 2 paquets de 3, cela fait 6 fois $f$.};")


def entiers(L):
    """0, 1, 2, 3 : combien de f ?"""
    s = ""
    for i in range(4):
        y = 20 - 15 * i
        s += (rf"\node[visible on=<{i + 1}->, font=\large, anchor=west] at (-70,{y}) {{$\cn{{{i}}} = {tex(church(i))}$}};"
              rf"\node[visible on=<{i + 1}->, draw=rose, fill=blush, thick, rounded corners=1.5mm, minimum size=9mm] (x0) at (-2,{y}) {{$x$}};")
        for j in range(i):
            s += rf"\draw[sahm, visible on=<{i + 1}->] ({3 + 19 * j},{y}) -- ({11 + 19 * j},{y});\node[visible on=<{i + 1}->, circle, draw=prune, fill=lavande, thick, minimum size=10mm] at ({17 + 19 * j},{y}) {{$f$}};"
    return toile(s)


SLIDES = [
    BD("Donner des noms",
       "<λx y. x>, <λx y. y> :\nje mélange tout !", G(P(f="triste"), TERM(10, "λx y. x", "λx y. y"), R("C'est lequel, déjà ?")),
       "On donne un **nom** à un terme.\nC'est juste plus court.", G(P(), TERM(10, "TRUE", "FALSE"), S("Là, je lis\ncomme un livre.")),
       note="un nom est une **abréviation** : on peut toujours remettre le terme."),
    CARDS("Une nouvelle couleur", ("bleu", "faTag", "Bleu", "un nom, ou sa définition.\nCe n'est pas un calcul"), ("soleil", "faHighlighter", "Jaune, rouge, vert", "une étape $\\beta$,\ncomme au chapitre 2")),
    # ------------------------------------------------ booléens
    BD("Vrai et faux, sans `bool`",
       "Le $\\lambda$-calcul n'a pas de\nvrai, pas de faux, pas de `if`.", G(P(c="prune", f="triste"), TERM(10, "if (vrai)", "erreur !"), R("Comment choisir ?")),
       "Un booléen, c'est un **choix** :\nil reçoit 2 choses, il en garde 1.", G(P(c="prune"), I(3, 13, "faHandPointLeft", "menthe"), I(16, 13, "faHandPointRight", "rose"), S("Vrai : la première.\nFaux : la deuxième.")),
       note="vrai et faux sont deux **fonctions** qui choisissent."),
    CARDS("Les booléens de Church", ("menthe", "faHandPointLeft", "Vrai", "<TRUE> $=$ <λx y. x>\ngarde le premier"), ("rose", "faHandPointRight", "Faux", "<FALSE> $=$ <λx y. y>\ngarde le deuxième"), ("prune", "faQuestion", "Si", "<IF> $=$ <λb t e. b t e>\nle booléen choisit"),
          note="<IF b t e> se lit : « si $b$, alors $t$, sinon $e$ ». En C : `b ? t : e`."),
    RED("<TRUE a b> garde $a$", "TRUE a b", *suite("TRUE a b"), dep="Deux choses : $a$ et $b$. <TRUE> doit garder la première.", fin="<TRUE> a gardé $a$ et jeté $b$."),
    RED("<FALSE a b> garde $b$", "FALSE a b", *suite("FALSE a b"), clics=1, dep="Mêmes choses, mais avec <FALSE>. Il doit garder la deuxième.", fin="<FALSE> a jeté $a$ et gardé $b$."),
    RED("Le « si » : <IF TRUE a b>", "IF TRUE a b", *suite("IF TRUE a b"), clics=1, dep="« Si vrai, alors $a$, sinon $b$. » On attend $a$.", fin="5 étapes $\\beta$. « Si vrai » donne bien $a$."),
    # ------------------------------------------------ opérateurs
    BD("Non, et, ou",
       "J'ai vrai et faux.\nMais comment faire `!`, `&&`, `||` ?", G(P(c="rose", f="triste"), TERM(10, "!p", "p && q"), R("Encore des signes\nqui manquent.")),
       "Ce sont des **« si »** cachés.\nLe booléen choisit pour nous.", G(P(c="rose"), TERM(10, "si p alors q", "sinon faux"), S("Et = un petit « si » !")),
       note="on n'a pas besoin d'un nouvel outil : choisir suffit."),
    TAB("Trois opérateurs", ["Nom", "Définition", "En mots"], ["<NOT>", "<λb. b FALSE TRUE>", "si $b$ alors faux, sinon vrai"], ["<AND>", "<λp q. p q FALSE>", "si $p$ alors $q$, sinon faux"], ["<OR>", "<λp q. p TRUE q>", "si $p$ alors vrai, sinon $q$"], widths=[.16, .4, .4]),
    RED("<NOT FALSE>", "NOT FALSE", *suite("NOT FALSE"), clics=1, dep="Non faux : on attend vrai.", fin="Non faux = vrai. 3 étapes $\\beta$."),
    RED("<AND TRUE FALSE>", "AND TRUE FALSE", *suite("AND TRUE FALSE"), clics=1, dep="Vrai **et** faux : on attend faux.", fin="Vrai et faux = faux. 4 étapes $\\beta$."),
    TAB("Les tables de vérité", ["$p$", "$q$", "<AND p q>", "<OR p q>", "<NOT p>"], ["<TRUE>", "<TRUE>", "<TRUE>", "<TRUE>", "<FALSE>"], ["<TRUE>", "<FALSE>", "<FALSE>", "<TRUE>", "<FALSE>"], ["<FALSE>", "<TRUE>", "<FALSE>", "<TRUE>", "<TRUE>"],
        ["<FALSE>", "<FALSE>", "<FALSE>", "<FALSE>", "<TRUE>"], widths=[.18] * 5),
    PY("Les booléens de Church en Python", "Le même code marche en vrai.",
       "TRUE = lambda x: lambda y: x          # garde le premier\nFALSE = lambda x: lambda y: y         # garde le deuxième\nNOT = lambda b: b(FALSE)(TRUE)        # si b : faux, sinon : vrai\nprint(TRUE('oui')('non'))             # vrai choisit 'oui'\nprint(NOT(TRUE)('oui')('non'))        # non vrai choisit 'non'", "oui\nnon"),
    # ------------------------------------------------ couples
    BD("Garder deux valeurs",
       "Je veux garder un nom **et** un âge.\nIl n'y a pas de `struct` !", G(P(c="menthe", f="triste"), TERM(10, "struct ?", "erreur !"), R("Où les ranger ?")),
       "Une **boîte** garde les deux.\nTu demandes : la première ou la deuxième.", G(P(c="menthe"), lambda L: box(10), S("Boîte, donne-moi\nla première !")),
       note="un **couple** est une boîte. <TRUE> et <FALSE> servent de clés."),
    CARDS("Les couples", ("prune", "faBox", "Ranger", "<PAIR> $=$ <λa b f. f a b>"), ("menthe", "faHandPointLeft", "Le premier", "<FST> $=$ <λp. p TRUE>"), ("rose", "faHandPointRight", "Le deuxième", "<SND> $=$ <λp. p FALSE>"),
          note="<PAIR a b> attend un sélecteur $f$ : <TRUE> ou <FALSE>."),
    RED("<FST (PAIR a b)> donne $a$", "FST (PAIR a b)", *suite("FST (PAIR a b)", notes={2: "<FST> donne la clé <TRUE> à la boîte."}), clics=1, dep="La boîte contient $a$ et $b$. Je demande la première valeur.", fin="6 étapes $\\beta$. La boîte rend $a$."),
    RED("<SND (PAIR a b)> donne $b$", "SND (PAIR a b)", *suite("SND (PAIR a b)", notes={2: "<SND> donne la clé <FALSE> à la boîte."}), clics=1, dep="Même boîte. Je demande la deuxième valeur.", fin="6 étapes $\\beta$. La boîte rend $b$."),
    # ------------------------------------------------ entiers
    BD("Compter sans nombres",
       "Pas de 0, pas de 1, pas de 2.\nComment compter ?", G(P(f="triste"), TERM(10, "0 1 2 3", "inconnu !"), R("Même pas zéro ?")),
       "Je **répète** une action.\n3, c'est « faire 3 fois ».", G(P(), I(3, 13, "faCogs"), I(12, 13, "faCogs"), I(21, 13, "faCogs"), S("Une fois, deux fois,\ntrois fois : 3 !")),
       note="l'entier $n$ applique $f$ à $x$, **exactement** $n$ fois."),
    TXT("Les entiers de Church", pic=entiers),
    CHAINE("Le nombre <3> au travail", 3, "J'ai appliqué $f$ trois fois : c'est <3>."),
    RED("<2 (λy. y) a>", "2 (λy. y) a", *suite("2 (λy. y) a"), clics=1, dep="Le nombre <2> répète deux fois l'identité sur $a$.", fin="Deux fois « ne rien faire » : il reste $a$."),
    PY("Voir un entier de Church en Python", "Je donne « ajouter 1 » et 0 : je vois le nombre.",
       "TROIS = lambda f: lambda x: f(f(f(x)))   # applique f trois fois\nplus1 = lambda n: n + 1                  # ajoute 1\nprint(TROIS(plus1)(0))                   # 0, puis 1, 2, 3", "3"),
    # ------------------------------------------------ arithmétique
    BD("Ajouter 1, additionner, multiplier",
       "J'ai des nombres.\nOù est le $+$ ?", G(P(c="prune", f="triste"), TERM(10, "2 + 3", "+ ???"), R("Il manque encore\nquelque chose.")),
       "Ajouter, c'est mettre\n**plus** de $f$. Voilà tout !", G(P(c="prune"), TERM(10, "f f  +  f f f", "f f f f f"), S("Je colle les f !")),
       note="$+$ colle des $f$, $\\times$ fait des paquets de $f$."),
    TAB("Les opérations", ["Nom", "Définition", "L'idée"], ["<SUCC>", "<λn f x. f (n f x)>", "encore **un** $f$ devant"], ["<PLUS>", "<λm n f x. m f (n f x)>", "$n$ fois $f$, puis $m$ fois $f$"], ["<MULT>", "<λm n f. m (n f)>", "$m$ paquets de $n$ fois $f$"], widths=[.16, .4, .4]),
    RED("<SUCC 2> : ajouter 1", "SUCC 2", *suite("SUCC 2", notes={3: "<2> est un nom. Je mets sa définition. Aucun calcul."}), ("=", "3", "J'ai trois $f$ : c'est la définition de <3>."), dep="On attend <3>. <SUCC> met un $f$ de plus.", fin="3 étapes $\\beta$ : <SUCC 2> $=$ <3>."),
    RED("<PLUS 2 3>", "PLUS 2 3", *suite("PLUS 2 3"), ("=", "5", "Je compte les $f$ : il y en a cinq."), clics=1, dep="On attend <5> : 3 fois $f$, puis encore 2 fois.", fin="6 étapes $\\beta$ : $2 + 3 = 5$, avec seulement des fonctions !"),
    TXT("<MULT 2 3> : des paquets", pic=paquets),
    # ------------------------------------------------ iszero, pred
    BD("Est-ce zéro ?",
       "En C, j'écris `n == 0`.\nEt ici ?", G(P(c="rose", f="triste"), TERM(10, "n == 0 ?", "???"), R("Il faut répondre\nvrai ou faux.")),
       "On part de **vrai**.\nUn seul $f$ suffit pour dire **faux**.", G(P(c="rose"), TERM(10, "0 : TRUE", "1 : FALSE"), S("Zéro f : ça reste vrai.")),
       note="<ISZERO> $=$ <λn. n (λz. FALSE) TRUE>."),
    RED("<ISZERO 0>", "ISZERO 0", *suite("ISZERO 0"), clics=1, dep="Zéro est-il zéro ? On attend <TRUE>.", fin="Zéro fois « dire faux » : la réponse reste <TRUE>."),
    RED("<ISZERO 1>", "ISZERO 1", *suite("ISZERO 1", notes={6: "<λz. FALSE> ne regarde pas son argument : il répond toujours <FALSE>."}), clics=1, dep="Un est-il zéro ? On attend <FALSE>.", fin="Une seule fois « dire faux » suffit : <FALSE>."),
    TXT("Enlever 1 : le prédécesseur", "Enlever un $f$ est plus difficile. Voici une solution connue :", "<PRED> $=$ <λn f x. n (λg h. h (g f)) (λu. x) (λu. u)>", "Tu n'as pas à l'inventer. Regarde-la seulement travailler."),
    RED("<PRED 1> donne <0>", "PRED 1", *suite("PRED 1"), ("=", "0", "Aucun $f$ : c'est la définition de <0>."), clics=1, dep="On attend <0>. Chaque pas est simple : je remplace.", fin="7 étapes $\\beta$. Et <PRED 3> donne <2>, en 11 étapes (compté par programme)."),
    Q("Combien vaut <PRED 0> ?", "<0>. Il n'y a pas de nombre négatif ici : on reste à zéro.", nf("PRED 0", "0")),
    # ------------------------------------------------ récursion
    BD("S'appeler soi-même",
       "En C, `fact` appelle `fact`.\nIci, une fonction n'a **pas de nom** !", G(P(f="triste"), TERM(10, "fact(n-1)", "qui est fact ?"), R("Comment m'appeler\nsans nom ?")),
       "On se donne **soi-même**\nen argument, comme $\\Omega$.", G(P(), I(4, 13, "faUser", "prune"), I(16, 13, "faUser", "menthe"), S("Je me photocopie !")),
       note="le combinateur $\\comb{Y}$ fait la photocopie pour n'importe quelle fonction."),
    TXT("Un point fixe", "Un **point fixe** de $F$ : un terme $X$ avec $F\\ X =_\\beta X$.", "$=_\\beta$ veut dire : « les deux donnent le même calcul ».", "En maths : 0 est un point fixe de $f(x) = 2x$, car $f(0) = 0$."),
    TXT("Le combinateur <Y>", "$\\comb{Y} =$ <λf. (λx. f (x x)) (λx. f (x x))>", "Il fabrique un point fixe pour **n'importe quel** $F$ : $\\comb{Y}\\ F =_\\beta F\\ (\\comb{Y}\\ F)$.", "On va le voir, étape par étape."),
    RED("<Y F> se copie", "Y F", ("δ", "(λf. (λx. f (x x)) (λx. f (x x))) F"), ("β", "(λx. F (x x)) (λx. F (x x))"), ("=", "W", "Ce terme est long. Je l'appelle $W$."), ("δ", "(λx. F (x x)) (λx. F (x x))", "Je remets la définition de $W$, pour calculer."),
        ("β", "F ((λx. F (x x)) (λx. F (x x)))", "Je mets l'argument vert deux fois. Un $F$ apparaît devant !"), ("=", "F W", "Je reconnais $W$. Il est revenu, avec un $F$ devant."),
        defs=WF, dep="$F$ est une fonction quelconque. On calcule.", fin="<Y F> donne $W$, et $W$ donne $F\\ W$. Donc $\\comb{Y}\\ F =_\\beta F\\ (\\comb{Y}\\ F)$."),
    # ------------------------------------------------ factorielle
    BD("La factorielle",
       "$3! = 3 \\times 2 \\times 1 = 6$.\nIl faut la récursion.", G(P(c="menthe", f="neutre"), TERM(10, "3! = 3 x 2!", "2! = 2 x 1!"), R("Elle s'appelle\nelle-même.")),
       "Un paramètre $r$ remplace\nl'appel. <Y> le remplit.", G(P(c="menthe"), TERM(10, "r = moi-même", "Y s'en occupe"), S("Merci Y !")),
       note="$r$ joue le rôle de « l'appel récursif »."),
    TAB("De C au $\\lambda$-calcul", ["En C", "En $\\lambda$-calcul"], ["`n == 0 ? 1 : reste`", "<IF (ISZERO n) 1> reste"], ["`n * fact(n - 1)`", "<MULT n (r (PRED n))>"], ["`fact`", "$\\comb{FACT} = \\comb{Y}\\ G$"], widths=[.38, .56],
        ligne="$G =$ <λr n. IF (ISZERO n) 1 (MULT n (r (PRED n)))>"),
    RED("<FACT 0>, partie 1 : <Y> au travail", "FACT 0", ("δ", "Y G 0"), ("δ", "(λf. (λx. f (x x)) (λx. f (x x))) G 0"), ("β", "(λx. G (x x)) (λx. G (x x)) 0"), ("β", "G ((λx. G (x x)) (λx. G (x x))) 0", "Le terme se copie. Un $G$ apparaît devant."),
        ("=", "G W 0", "J'appelle $W$ ce long terme. $W$, c'est « moi-même »."), ("δ", "(λr n. IF (ISZERO n) 1 (MULT n (r (PRED n)))) W 0"), ("β", "(λn. IF (ISZERO n) 1 (MULT n (W (PRED n)))) 0", "$r$ devient $W$ : la fonction se connaît elle-même."),
        ("β", "IF (ISZERO 0) 1 (MULT 0 (W (PRED 0)))"), defs=W, clics=1, dep="$0! = 1$. On attend <1>.", fin="Il reste un « si » : zéro est-il zéro ?"),
    RED("<FACT 0>, partie 2 : le « si »", "IF (ISZERO 0) 1 (MULT 0 (W (PRED 0)))", ("=", "IF (ISZERO 0) 1 R", "Le « sinon » est long. Je l'appelle $R$, comme « reste »."), *suite("IF (ISZERO 0) 1 R", R_, notes={12: "$R$ est jeté sans être calculé : la récursion s'arrête !"}),
        defs=R_, clics=1, dep="Je continue le même calcul.", fin="$0! = 1$. <FALSE> aurait choisi $R$, donc un nouvel appel."),
    CALC("<FACT 3>, ligne par ligne", ("FACT 3", "à calculer"), ("MULT 3 (FACT (PRED 3))", "3 n'est pas zéro : « sinon »"), ("MULT 3 (FACT 2)", "<PRED 3> donne <2>"), ("MULT 3 (MULT 2 (FACT (PRED 2)))", "2 n'est pas zéro : « sinon »"), ("MULT 3 (MULT 2 (FACT 1))", "<PRED 2> donne <1>"),
         ("MULT 3 (MULT 2 (MULT 1 (FACT (PRED 1))))", "1 n'est pas zéro : « sinon »"), ("MULT 3 (MULT 2 (MULT 1 (FACT 0)))", "<PRED 1> donne <0>"), ("MULT 3 (MULT 2 (MULT 1 1))", "<FACT 0> donne <1> : on l'a calculé"), ("MULT 3 (MULT 2 1)", "$1 \\times 1 = 1$"), ("MULT 3 2", "$2 \\times 1 = 2$"), ("6", "$3 \\times 2 = 6$"),
         note="**694** étapes $\\beta$ en tout. Un programme les a comptées pour nous.", signe="=_\\beta"),
    TXT("Pourquoi ça s'arrête ?", "<Y F>, avec $F$ une variable, se déplie sans fin : pas de forme normale.", "<FACT 3> s'arrête : <IF> jette l'appel récursif quand $n$ vaut zéro.", "Il faut la stratégie **normale** : elle ne calcule pas ce qu'on va jeter."),
    # ------------------------------------------------ S K I
    BD("Encore plus petit",
       "Trois sortes de briques.\nPeut-on faire plus simple ?", G(P(c="prune", f="neutre"), lambda L: box(10), R("Sans aucune variable ?")),
       "Oui : trois outils, **S**, **K**, **I**.\nIls suffisent pour tout.", G(P(c="prune"), I(3, 13, "faTools"), I(16, 13, "faCheck", "menthe"), S("Une toute petite\nboîte à outils !")),
       note="tout terme clos peut s'écrire avec S, K et I, sans variable."),
    CARDS("Les trois combinateurs", ("prune", "faEquals", "I = identité", "<I> $=$ <λx. x>\n<I a> donne $a$"), ("rose", "faHandPointLeft", "K = garder", "<K> $=$ <λx y. x>\n<K a b> donne $a$"), ("menthe", "faShare*", "S = distribuer", "<S> $=$ <λx y z. x z (y z)>\n$c$ va aux deux"),
          note="<K> et <TRUE> sont le même terme : garder le premier."),
    RED("<S a b c> distribue $c$", "S a b c", *suite("S a b c"), clics=1, dep="Trois arguments : $a$, $b$ et $c$.", fin="$c$ est donné à $a$ **et** à $b$."),
    TXT("<S K K> remplace <I>", "Pour tout $a$ : <S K K a> donne $a$. C'est ce que fait <I> !", "Donc <S> et <K> suffisent. <I> est juste pratique.", "Les 5 étapes du calcul sont dans l'exercice 13."),
    # ------------------------------------------------ types
    BD("Des étiquettes sur les fonctions",
       "En C, `int x = \"abc\";` :\nle compilateur proteste.", G(P(f="triste"), TERM(10, "TRUE TRUE", "ça veut dire ?"), R("On peut tout mélanger.\nC'est dangereux !")),
       "On colle un **type** sur chaque terme.\nLes mélanges absurdes sont refusés.", G(P(), I(4, 13, "faTag", "menthe"), I(16, 13, "faPlug", "prune"), S("Bonne prise,\nbon appareil.")),
       note="c'est le $\\lambda$-calcul **simplement typé**."),
    TAB("Lire un type", ["Type", "En mots", "Comme en C"], ["$\\alpha \\to \\beta$", "prend un $\\alpha$, rend un $\\beta$", "`float f(int x)`"], ["$\\alpha \\to \\beta \\to \\gamma$", "prend un $\\alpha$, puis un $\\beta$, rend un $\\gamma$", "`char g(int x, float y)`"], widths=[.17, .42, .37],
        ligne="La flèche se groupe à droite : $\\alpha \\to \\beta \\to \\gamma = \\alpha \\to (\\beta \\to \\gamma)$."),
    CARDS("Trois règles, une par brique", ("prune", "faTag", "Variable", "je lis son type\ndans la liste $\\Gamma$"), ("rose", "faCogs", "Fonction", "$x : \\sigma$ et $M : \\tau$ :\n$\\lambda x.\\, M : \\sigma \\to \\tau$"), ("menthe", "faHandPointRight", "Application", "$M : \\sigma \\to \\tau$ et $N : \\sigma$ :\n$M\\ N : \\tau$"),
          note="$\\Gamma \\vdash M : \\tau$ se lit : « avec la liste $\\Gamma$, le terme $M$ a le type $\\tau$ »."),
    CALC("Le type de l'identité", (("tex", typ("x : α", "x", "α")), "variable : je choisis $x : \\alpha$"), (("tex", typ("", "λx. x", "α→α")), "fonction : entrée $\\alpha$, sortie $\\alpha$"), note="elle prend un $\\alpha$ et rend le même $\\alpha$.", signe=""),
    CALC("Le type de <K>", (("tex", typ("x : α, y : β", "x", "α")), "variable : je lis $x : \\alpha$"), (("tex", typ("x : α", "λy. x", "β→α")), "fonction : entrée $y : \\beta$"), (("tex", typ("", "λx y. x", "α→β→α")), "fonction : entrée $x : \\alpha$"),
         note="<K> prend un $\\alpha$, puis un $\\beta$, et rend le $\\alpha$.", signe=""),
    CALC("Le type du nombre <2>", (("tex", typ("f : α→α, x : α", "f", "α→α")), "variable $f$"), (("tex", typ("f : α→α, x : α", "x", "α")), "variable $x$"), (("tex", typ("f : α→α, x : α", "f x", "α")), "application : $f$ prend un $\\alpha$"),
         (("tex", typ("f : α→α, x : α", "f (f x)", "α")), "application, encore une fois"), (("tex", typ("f : α→α", "λx. f (f x)", "α→α")), "fonction : entrée $x$"), (("tex", typ("", "λf x. f (f x)", "(α→α)→α→α")), "fonction : entrée $f$"), signe=""),
    CALC("<λx. x x> n'a pas de type", (("tex", r"x : \sigma"), "je donne un type à $x$ : $\\sigma$"), (("tex", r"x : \sigma \to \tau"), "à gauche, $x$ est une fonction : elle prend $x$, un $\\sigma$"), (("tex", r"\sigma = \sigma \to \tau"), "$x$ a un seul type : il faut l'égalité"),
         (("tex", r"\text{impossible}"), "un type ne peut pas se contenir lui-même"), note="donc $\\Omega$ et <Y> n'ont pas de type simple non plus.", signe=""),
    TXT("Le cadeau des types", "Un terme avec un type simple a **toujours** une forme normale.", "Et **toutes** les stratégies la trouvent. Jamais de boucle sans fin !", "Ce théorème s'appelle la **normalisation forte**."),
    MAP("Le chapitre 3 en une carte", "Tout avec\ndes fonctions", ("Booléens", "choisir : <TRUE>, <FALSE>, <IF>", "prune"), ("Entiers", "répéter $f$ :\n<SUCC>, <PLUS>, <MULT>", "rose"), ("Types", "$\\sigma \\to \\tau$ : plus de\nboucle sans fin", "menthe"), ("Récursion", "$\\comb{Y}\\ F =_\\beta F\\ (\\comb{Y}\\ F)$", "soleil"),
        note="les couples gardent deux valeurs, et <S>, <K> suffisent pour tout écrire."),
]
principal("λx. x", "α→α"), principal("K", "α→β→α"), principal("2", "(α→α)→α→α")
for t in ("λx. x x", "(λx. x x) (λx. x x)", "Y"):
    principal(t, None)
