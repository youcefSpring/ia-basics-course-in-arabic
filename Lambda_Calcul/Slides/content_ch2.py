"""Chapitre 2 : les réductions (β, forme normale, Ω, stratégies, Church-Rosser, η)."""
from kit import *

NUM, BADGE = 2, "Chapitre 2"
TITLE = "Calculer : les réductions"
SUB = "Donner un argument, remplacer, recommencer"
GOALS = ["trouver un **rédex** et faire une étape de $\\beta$-réduction ;", "calculer jusqu'à la **forme normale**, ou voir que ça ne finit pas ;",
         "comparer les stratégies **normale** et **applicative**."]

OM = "(λx. x x) (λx. x x)"
affirme(nf("(λx. x x) ((λy. y) z)", "z z", 3), "3 étapes en stratégie normale")
affirme(nf("(λx y. x) a (" + OM + ")", "a", 2), "K a Ω : 2 étapes")
affirme(forme_normale(OM)[0] is None, "Ω n'a pas de forme normale")


def deux_redex(L):
    """Les deux rédex du même terme : l'extérieur, puis l'intérieur."""
    return toile(r"\node[font=\Huge] (t) at (0,7) {$\only<1>{(\lambda x.\, x\ x)\ ((\lambda y.\, y)\ z)}\only<2>{\rdx{(\lambda x.\, x\ x)\ ((\lambda y.\, y)\ z)}}\only<3->{(\lambda x.\, x\ x)\ (\nomme{(\lambda y.\, y)\ z})}$};"
                 r"\node[visible on=<2->, draw=soleil, fill=soleil!10, rounded corners=2mm, text width=62mm, align=center, minimum height=15mm] at (-37,-14) {\textbf{Extérieur} (jaune)\\ $\lambda x$ prend tout ce qui suit};"
                 r"\node[visible on=<3->, draw=bleu, fill=bleu!8, rounded corners=2mm, text width=62mm, align=center, minimum height=15mm] at (37,-14) {\textbf{Intérieur} (bleu)\\ caché dans l'argument};")


def diamant(L):
    n = lambda i, x, y, t, k, c="prune": rf"\node[visible on=<{k}->, draw={c}, fill={c}!8, line width=1pt, rounded corners=2mm, inner sep=2.2mm, font=\large] ({i}) at ({x},{y}) {{${tex(t)}$}};"
    a = lambda p, q, k, t, c, w: rf"\draw[-{{Stealth[length=2.8mm]}}, line width=1.4pt, {c}, visible on=<{k}->] ({p}) -- node[{w}, font=\footnotesize, text={c}] {{{t}}} ({q});"
    return toile(n("m", 0, 21, "(λx. x x) ((λy. y) z)", 1) + n("g", -42, 3, "((λy. y) z) ((λy. y) z)", 2, "rose") + n("d", 42, 3, "(λx. x x) z", 4, "bleu") + n("h", -42, -12, "z ((λy. y) z)", 3, "rose")
                 + n("p", 0, -26, "z z", 5, "menthe") + a("m", "g", 2, "normale", "rose", "above left") + a("m", "d", 4, "applicative", "bleu", "above right") + a("g", "h", 3, "", "rose", "left")
                 + a("h", "p", 5, "", "rose", "left") + a("d", "p", 5, "", "bleu", "right"))


def boucle(L):
    return toile(r"\node[draw=prune, fill=lavande, line width=1pt, rounded corners=2mm, inner sep=3mm, font=\Large] (o) at (-12,4) {$(\lambda x.\, x\ x)\ (\lambda x.\, x\ x)$};"
                 r"\draw[-{Stealth[length=3.4mm]}, line width=2pt, corail] (o.east) .. controls +(30,20) and +(30,-20) .. node[right, font=\small, text=corail] {une étape $\beta$} ([yshift=-1.5mm]o.east);"
                 r"\node[font=\small, text=gris] at (0,-15) {Comme \texttt{while (1) \{ \}} en C : la boucle ne s'arrête jamais.};")


SLIDES = [
    BD("Calculer, c'est quoi ?",
       "J'ai une fonction et une valeur.\nElles attendent côte à côte.", G(P(f="triste"), TERM(10, "(λx. x) a", "??"), R("Et maintenant ?")),
       "On **donne** la valeur à la fonction.\nLa fonction rend son corps.", G(P(), TERM(10, "(λx. x) a", "a"), S("Donner, remplacer.\nC'est tout !")),
       note="cette étape s'appelle la $\\beta$-**réduction**. Le signe est $\\red$."),
    TXT("Le rédex", "Un **rédex** = une fonction **suivie** de son argument.", "Sa forme : $(\\lambda x.\\, M)\\ N$. Ici $M$ est le corps et $N$ est l'argument.", "La règle : $(\\lambda x.\\, M)\\ N \\red M[x := N]$.",
        pic=lambda L: r"\begin{center}\LARGE$\rdx{(\cle{\lambda x}.\, M)\ \argu{N}}$\ \ $\red$\ \ $M[\cle{x} := \argu{N}]$\end{center}"),
    CARDS("Les couleurs des calculs", ("soleil", "faHighlighter", "Jaune", "le rédex, là où\non travaille"), ("corail", "faMapMarker*", "Rouge", "le $\\lambda$ utilisé\net sa variable"), ("menthe", "faGift", "Vert", "l'argument, celui\nqu'on met à la place")),
    STEPS("La méthode", ("prune", "1. Chercher", "une fonction suivie\nd'un argument"), ("corail", "2. Marquer", "les variables libres\ndu corps à remplacer"), ("menthe", "3. Remplacer", "mettre l'argument,\nenlever le $\\lambda$"), ("soleil", "4. Refaire", "tant qu'il reste\nun rédex")),
    # ------------------------------------------------ premiers calculs
    RED("Calcul 1 : l'identité", "(λx. x) a", ("β", "a"), dep="L'identité reçoit $a$. Que va-t-elle rendre ?", fin="L'identité rend son argument, sans le changer."),
    RED("Calcul 2 : la variable est là deux fois", "(λx. x x) a", ("β", "a a"), dep="Dans le corps, $x$ est écrit deux fois.", fin="L'argument est **copié** deux fois."),
    RED("Calcul 3 : il reste une fonction", "(λx y. x) a", ("β", "λy. a"), dep="Rappel : <λx y. x> veut dire $\\lambda x.\\,\\lambda y.\\, x$. Un argument, une seule étape.", fin="Le résultat est encore une fonction : elle attend $y$."),
    RED("Calcul 4 : l'argument disparaît", "(λx. y) a", ("β", "y"), dep="Le corps est $y$. Il n'y a pas de $x$.", fin="$x$ n'est pas utilisé : l'argument est jeté."),
    RED("Un calcul en trois étapes", "(λx y. y x) a (λz. z)", ("β", "(λy. y a) (λz. z)"), ("β", "(λz. z) a"), ("β", "a"),
        dep="Deux arguments attendent : $a$, puis <λz. z>. Le premier est $a$.", fin="Trois étapes. À la fin, il n'y a plus de rédex : c'est fini."),
    TXT("Une étape ou plusieurs ?", "$M \\red N$ : **une** étape.", "$M \\reds N$ : zéro, une ou plusieurs étapes.", "Donc <(λx y. y x) a (λz. z)> $\\reds a$."),
    TAB("Y a-t-il un rédex ?", ["Terme", "Rédex ?", "Pourquoi"], ["<(λx. x) y>", "oui", "une fonction suivie de $y$"], ["<x (λy. y)>", "**non**", "$x$ est une variable, pas une fonction"], ["<λx. (λy. y) x>", "oui", "il est caché sous le $\\lambda x$"], widths=[.3, .16, .48],
        ligne="On cherche une fonction $\\lambda$, entre parenthèses, avec quelque chose à droite."),
    RED("Calculer sous un $\\lambda$", "λx. (λy. y) x", ("β", "λx. x"), dep="Le rédex est à l'intérieur du corps. On a le droit de le réduire.", fin="On trouve l'identité. Le $\\lambda x$ du dehors n'a pas bougé."),
    Q("Combien de rédex dans <x ((λy. y) z)> ?", "**Un seul** : <(λy. y) z>. Le premier $x$ est une variable : il ne prend rien.", len(redex("x ((λy. y) z)")) == 1),
    # ------------------------------------------------ forme normale
    BD("Quand s'arrêter ?",
       "J'ai fait trois étapes.\nEst-ce que j'ai fini ?", G(P(c="menthe", f="triste"), TERM(10, "étape 3", "a"), R("Je continue ou pas ?")),
       "Plus de rédex ?\nAlors c'est **fini**.", G(P(c="menthe"), TERM(10, "a", "OK"), S("Rien à réduire :\nj'ai le résultat.")),
       note="un terme sans aucun rédex est en **forme normale** : c'est le résultat."),
    CARDS("En forme normale ?", ("menthe", "faCheck", "<λx. x> : oui", "aucune application"), ("menthe", "faCheck", "<x (λy. y)> : oui", "$x$ n'est pas une fonction"),
          ("corail", "faTimes", "<(λx. x) y> : non", "c'est un rédex"), ("corail", "faTimes", "<λz. (λx. x) z> : non", "un rédex sous $\\lambda z$")),
    BD("Un calcul qui ne finit jamais",
       "Je calcule, je calcule.\nEt je retrouve le même terme !", G(P(c="rose", f="triste"), TERM(10, "while (1)", "{ }"), R("Mon PC est bloqué ?")),
       "Ce terme a un nom : $\\Omega$ (oméga).\nIl n'a **pas** de forme normale.", G(P(c="rose"), I(10, 13, "faSync*", "corail"), S("Il tourne en rond.\nJe peux arrêter.")),
       note="tous les termes n'ont pas un résultat."),
    RED("Une étape de $\\Omega$", OM, ("β", OM, "Je mets l'argument vert deux fois. Regarde : c'est le terme de départ !"), dep="$\\Omega$ : la fonction <λx. x x> reçoit une copie d'elle-même.",
        fin="Une étape, et rien n'a changé. L'étape suivante redonne encore $\\Omega$, sans fin.", boucle=True),
    TXT("$\\Omega$ tourne en rond", pic=boucle),
    # ------------------------------------------------ stratégies
    BD("Deux rédex : lequel d'abord ?",
       "Il y a deux calculs possibles.\nJe commence par lequel ?", G(P(c="prune", f="triste"), I(4, 13, "faArrowLeft", "rose"), I(16, 13, "faArrowRight", "menthe"), R("À gauche ? À droite ?")),
       "Une **stratégie** est une règle\nqui choisit pour toi.", G(P(c="prune"), I(10, 13, "faMapSigns", "menthe"), S("Je suis la règle.\nPlus de doute.")),
       note="deux stratégies à connaître : **normale** et **applicative**."),
    TAB("Les deux stratégies", ["Stratégie", "Je réduis d'abord", "Comme"], ["Normale", "le rédex le plus à gauche, le plus à l'**extérieur**", "donner l'argument sans le calculer"],
        ["Applicative", "le rédex le plus à gauche, le plus à l'**intérieur**", "calculer l'argument avant, comme en C"], widths=[.18, .44, .34]),
    TXT("Voir les deux rédex", pic=deux_redex),
    RED("Stratégie normale : l'extérieur d'abord", "(λx. x x) ((λy. y) z)", ("β", "((λy. y) z) ((λy. y) z)", "Je copie l'argument vert 2 fois, **sans le calculer**."), ("β", "z ((λy. y) z)"), ("β", "z z"),
        strat="normale", dep="Je prends le rédex extérieur : $\\lambda x$ reçoit tout l'argument.", fin="**3 étapes.** Le calcul <(λy. y) z> a été fait deux fois."),
    RED("Stratégie applicative : l'intérieur d'abord", "(λx. x x) ((λy. y) z)", ("β", "(λx. x x) z", "L'argument est calculé **avant** : il vaut $z$."), ("β", "z z"),
        strat="applicative", dep="Même terme. Cette fois, je calcule d'abord l'argument.", fin="**2 étapes.** L'argument est calculé une seule fois : c'est plus rapide."),
    BD("Quand la stratégie change tout",
       "Je garde $a$, je jette $\\Omega$.\nMais $\\Omega$ ne finit jamais !", G(P(f="triste"), I(10, 13, "faSync*", "corail"), R("Je calcule ce que\nje vais jeter ?")),
       "La stratégie **normale** jette $\\Omega$\nsans le calculer.", G(P(), I(10, 13, "faTrash*", "menthe"), S("À la poubelle, vite !")),
       note="$\\comb{K} = \\lambda x\\,y.\\, x$ garde le premier argument et jette le deuxième."),
    RED("<K> $a\\ \\Omega$ : stratégie normale", "(λx y. x) a (" + OM + ")", ("β", "(λy. a) (" + OM + ")"), ("β", "a", "$y$ n'est pas dans le corps : $\\Omega$ disparaît, sans être calculé."),
        strat="normale", dep="Deux arguments : $a$, puis $\\Omega$.", fin="**2 étapes**, et le résultat est $a$."),
    RED("<K> $a\\ \\Omega$ : stratégie applicative", "(λx y. x) a (" + OM + ")", ("β", "(λy. a) (" + OM + ")", "Même première étape."), ("β", "(λy. a) (" + OM + ")", "J'ai réduit $\\Omega$. Il redonne $\\Omega$ : je suis au même point !"),
        strat="applicative", dep="Même terme, mais on calcule d'abord l'argument $\\Omega$.", fin="Les deux dernières lignes sont les mêmes : ce calcul ne finit **jamais**.", boucle=True),
    TXT("Le théorème à retenir", "Un terme a une forme normale ? La stratégie **normale** la trouve **toujours**.", "La stratégie applicative est souvent plus rapide, mais elle peut boucler."),
    Q("Réduis $(\\lambda x.\\, z)\\ \\Omega$ avec la stratégie normale. Combien d'étapes ?", "**Une étape**, et on trouve $z$. La variable $x$ n'est pas dans le corps : $\\Omega$ est jeté.", nf("(λx. z) (" + OM + ")", "z", 1)),
    # ------------------------------------------------ Church-Rosser
    BD("Deux chemins, un seul résultat",
       "Amine va à gauche, Bilal à droite.\nVont-ils se retrouver ?", G(P(-15, "soleil", "triste"), P(2, "prune", "triste"), I(17, 13, "faMapSigns", "corail"), R("Et si on se perd ?")),
       "**Church-Rosser** : deux chemins\npeuvent toujours se rejoindre.", G(P(-15, "soleil"), P(2, "prune"), I(17, 13, "faFlagCheckered", "menthe"), S("Rendez-vous à l'arrivée !")),
       note="un terme a **au plus une** forme normale (aux noms des variables liées près)."),
    TXT("Le diamant", pic=diamant),
    TXT("Le théorème de Church-Rosser", "Si $M \\reds N_1$ et $M \\reds N_2$, alors il existe $P$ avec $N_1 \\reds P$ et $N_2 \\reds P$.", "Dans notre exemple : $M$ est le terme de départ, et $P$ est <z z>.", "L'ordre change le **temps**, ou l'arrêt. Il ne change jamais le **résultat**."),
    # ------------------------------------------------ êta
    BD("Un intermédiaire inutile",
       "Je donne $x$ à Bilal.\nIl le donne à $f$. C'est tout !", G(P(-15, "soleil", "neutre"), P(1, "prune", "neutre"), I(17, 13, "faCogs", "corail"), S("Pourquoi passer par lui ?")),
       "Je donne $x$ à $f$,\n**directement**.", G(P(), I(1, 13, "faArrowRight", "gris"), I(14, 13, "faCogs", "menthe"), S("Plus court, même résultat.")),
       note="règle $\\eta$ : $\\lambda x.\\, M\\ x \\to_\\eta M$, si $x \\notin \\VL(M)$."),
    RED("La règle $\\eta$ : exemple 1", "λx. f x", ("η", "f"), bilan=False),
    RED("La règle $\\eta$ : exemple 2", "λx. (λy. y) x", ("η", "λy. y"), bilan=False),
    Q("<λx. x x> : la règle $\\eta$ est-elle permise ?", "**Non.** Ici $M = x$, et $x$ est libre dans $M$. La condition $x \\notin \\VL(M)$ est fausse.", "x" in VL("x")),
    TXT("Pourquoi c'est vrai", "Je donne $a$ à <λx. f x> : j'obtiens <f a>.", "Je donne $a$ à $f$ : j'obtiens <f a>. C'est pareil !", "Même résultat pour tout argument = même fonction : c'est l'**extensionnalité**."),
    MAP("Le chapitre 2 en une carte", "Calculer", ("$\\beta$-réduction", "$(\\lambda x.\\, M)\\ N \\red M[x := N]$", "prune"), ("Forme normale", "plus aucun rédex ;\n$\\Omega$ n'en a pas", "rose"), ("Church-Rosser", "un seul résultat,\nquel que soit le chemin", "menthe"),
        ("Stratégies", "normale : trouve toujours\napplicative : peut boucler", "soleil"), note="et la règle $\\eta$ enlève un intermédiaire inutile."),
]
