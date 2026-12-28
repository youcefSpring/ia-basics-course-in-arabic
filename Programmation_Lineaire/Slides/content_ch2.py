"""Chapitre 2 : géométrie."""
from fractions import Fraction as F
from figures import BOUT, SERV
from kit import *

TITLE = "Géométrie de la programmation linéaire"
SUB = "Dessiner le problème pour voir la solution"
GOALS = [T("calculer un rang et résoudre un système ;"), T("reconnaître un convexe, un polyèdre, un point extrême ;"), T("résoudre un problème à deux variables avec un dessin.")]
NB = ["impression", "emballage", "encre"]
D = (F(3), F(12))
SLIDES = [
    BD("Pourquoi dessiner ?",
       "Il y a **trop de choix**.\nImpossible de tout essayer.", G(P(f="triste", c="menthe"), TERM(10, "(0,0) (1,0)", "(1,1) (2,5)"), R("Je teste tout ?\nÇa ne finit pas !")),
       "Un **dessin** montre\nque seuls les coins comptent.", G(P(c="menthe"), TERM(10, "5 coins", "le meilleur : D"), S("Cinq essais,\net c'est fini !")),
       note="le meilleur choix est sur un **coin** du dessin.", decor="classe"),
    PART(1, "Un peu de calcul", "vecteurs, rang, systèmes"),
    PONT("Leçon 1 : le vecteur", ["float u[2] = {[c:2], [c:1]};", "float v[2] = {[m:1], [m:2]};"], [r"u=({\color{corail}2,1})", r"v=({\color{menthe!70!black}1,2})"], "un tableau de nombres, dans un ordre : c'est un **vecteur**.", "Je connais : le C", "En mathématiques"),
    SOL("Leçon 1 : combinaison linéaire", "Calculer $3u+v$ avec $u=(2,1)$ et $v=(1,2)$.", ("3u", r"=(3\cdot 2,\ 3\cdot 1)=(6,3)", "chaque case fois 3"), ("3u+v", "=(6+1,\\ 3+2)=(7,5)", "case par case"), note="des vecteurs multipliés par des nombres, puis ajoutés."),
    FIG("Leçon 1 : le même calcul, dessiné", "combinaison", "trois pas $u$, puis un pas $v$ : j'arrive en $(7,5)$."),
    TOI(1, "Calcule $2u-v$.", "$(4,2)-(1,2)=(3,0)$"),
    DEF("Leçon 2 : vecteurs libres", "Des vecteurs sont **libres** si aucun n'est inutile : on ne peut pas le fabriquer avec les autres.", r"\alpha_1u_1+\dots+\alpha_ku_k=0\ \Rightarrow\ \alpha_1=\dots=\alpha_k=0", "$(2,1)$ et $(6,3)$ sont **liés** : le deuxième est 3 fois le premier."),
    TXT("Leçon 2 : la base", "Une **base** de $\\R^m$ : $m$ vecteurs libres.", "Tout vecteur s'écrit alors avec eux, d'une seule façon.", "Retiens ce mot : le simplexe change de base à chaque étape.", pic=VIG("menthe", "(1,0) (0,1)", "une base", "Deux vecteurs libres\ndans le plan.")),
    DEF("Leçon 3 : le rang", "Le **rang** compte les lignes vraiment utiles d'une matrice.", r"\operatorname{rang}(A)=\text{nombre maximum de lignes libres}", "Pour le trouver : faire des zéros (méthode de Gauss), puis compter les lignes non nulles."),
    STEPS("Leçon 3 : la méthode de Gauss", ("prune", "Je regarde", "le premier nombre\nde la ligne 1"), ("rose", "J'efface", "je fais 0\nau-dessous"), ("soleil", "J'avance", "ligne 2,\nje recommence"), ("menthe", "Je compte", "les lignes\nnon nulles"), note="combien enlever ? Le nombre à effacer, divisé par le pivot."),
    SOL("Leçon 3 : un exemple", r"$A=\left(\begin{smallmatrix}1&1&2\\2&3&5\\1&2&3\end{smallmatrix}\right)$ : quel est son rang ?", ("L_2-2L_1", "=(2-2,\\ 3-2,\\ 5-4)=(0,1,1)", "un 0 sous le premier 1"), ("L_3-L_1", "=(1-1,\\ 2-1,\\ 3-2)=(0,1,1)", "pareil"), ("L_3'-L_2'", "=(0,\\ 1-1,\\ 1-1)=(0,0,0)", "une ligne inutile"), (r"\operatorname{rang}(A)", "=2", "il reste 2 lignes")),
    TOI(3, r"Quel est le rang de $\left(\begin{smallmatrix}1&2\\3&6\end{smallmatrix}\right)$ ?", "$L_2-3L_1=(0,0)$ : le rang est 1."),
    SOL("Leçon 4 : résoudre un système", "6 colis de 1 kg ou 3 kg, 12 kg en tout : $x_1+x_2=6$ et $x_1+3x_2=12$", ("(x_1+3x_2)-(x_1+x_2)", "=12-6", "ligne 2 moins ligne 1"), ("2x_2", "=6", "$x_1$ disparaît"), ("x_2", "=3", "je divise par 2"), ("x_1", "=6-3=3", "je remplace dans la ligne 1"), note="je vérifie : $3+3\\cdot 3=12$."),
    TAB("Leçon 4 : combien de solutions ?", ["Si...", "alors", "Exemple avec $x_1+x_2=6$"], ["rang $A$ plus petit que rang $(A|b)$", "aucune", "et $2x_1+2x_2=20$"], ["les deux rangs valent $n$", "une seule", "et $x_1+3x_2=12$"], ["rangs égaux, plus petits que $n$", "une infinité", "et $2x_1+2x_2=12$"], widths=[.42, .18, .34]),
    SOL("Leçon 5 : trop d'inconnues ?", "$x_1+x_2+x_3=6$ et $x_1+3x_2+x_4=12$ : 4 inconnues, 2 équations.", ("x_1=x_2=0", r"\ \Rightarrow\ x_3=6,\ x_4=12", "deux variables à zéro"), ("x_3=x_4=0", r"\ \Rightarrow\ x_1=3,\ x_2=3", "deux autres à zéro"), note="une **solution de base** : le reste des variables vaut zéro."),
    # ---- 2
    PART(2, "Les formes", "demi-plan, convexe, polyèdre, coin"),
    FIG("Leçon 6 : une contrainte coupe la feuille", "droite", "je teste $(0,0)$ : $0\\leq 18$ est vrai, donc je garde son côté."),
    TAB("Leçon 6 : les mots", ["Mot", "Formule", "Sur une feuille"], ["Hyperplan", "$a_1x_1+\\dots+a_nx_n=\\beta$", "une droite"], ["Demi-espace", "$a_1x_1+\\dots+a_nx_n\\leq\\beta$", "un côté de la droite"], widths=[.24, .42, .28]),
    TOI(6, "Le point $(4,5)$ vérifie-t-il $2x_1+3x_2\\leq 20$ ?", "$8+15=23$, plus grand que 20 : non."),
    DEF("Leçon 7 : le segment", "Entre $B$ et $A$, chaque point est un **mélange** des deux.", r"x=\lambda A+(1-\lambda)B,\qquad 0\leq\lambda\leq 1", "$\\lambda=0$ : je suis en $B$. $\\lambda=1$ : je suis en $A$. $\\lambda=\\frac12$ : au milieu."),
    FIG("Leçon 7 : un exemple", "segment", "$\\lambda=\\frac14$ : je suis à un quart du chemin, en $(3,3)$.", 52),
    FIG("Leçon 7 : convexe ou pas ?", "convexes", "**convexe** : tout segment entre deux points reste dedans.", 42),
    TOI(7, "Un anneau est-il convexe ? Une balle pleine ?", "L'anneau : non, un segment traverse le trou. La balle : oui."),
    TXT("Leçon 8 : le polyèdre", "Chaque contrainte garde un côté : un demi-espace, convexe.", "On garde la partie commune : elle est convexe aussi.", "Un **polyèdre** = la partie commune d'un nombre fini de demi-espaces.", pic=VIG("menthe", "3 limites", "5 coins", "La zone verte\nde la boutique !")),
    FIG("Leçon 8 : le simplexe, la forme la plus simple", "simplexes", "$n+1$ coins en dimension $n$. L'**algorithme** du simplexe, c'est autre chose !", 36),
    FIG("Leçon 9 : le point extrême", "extremes", "un **coin** : jamais à l'intérieur d'un segment de l'ensemble.", 42),
    # ---- 3
    PART(3, "Résoudre avec un dessin", "la boutique, clic par clic"),
    MAP("Le plan de la méthode", "Résoudre\npar un dessin", ("Tracer", "une contrainte :\nune droite, 2 points", "prune"), ("Garder", "le bon côté :\nje teste $(0,0)$", "rose"), ("Calculer", "les coins :\n2 droites, 2 équations", "soleil"), ("Comparer", "$Z$ à chaque coin", "menthe")),
    GRAPHE("Dessiner la boutique", BOUT, NB, 16, 18,
           (1, {}, "$2x_1+x_2=18$ passe par $(0,18)$ et $(9,0)$. Je garde le côté de $(0,0)$."),
           (2, {}, "J'ajoute l'emballage : $2x_1+3x_2\\leq 42$. La zone devient plus petite."),
           (3, {}, "J'ajoute l'encre : $3x_1+x_2\\leq 24$. La zone verte : **tous les plans possibles**."),
           (3, dict(points=True), "Les coins : au croisement de deux droites, et dans la zone verte. Il y en a **5**.")),
    TAB("Quel coin, quelles droites ?", ["Coin", "Il est au croisement de", "Deux égalités"], ["$(8,0)$", "l'axe du bas et l'encre", "$x_2=0$, $3x_1+x_2=24$"], ["$(6,6)$", "l'encre et l'impression", "$3x_1+x_2=24$, $2x_1+x_2=18$"], ["$(3,12)$", "l'impression et l'emballage", "$2x_1+x_2=18$, $2x_1+3x_2=42$"], ["$(0,14)$", "l'axe de gauche et l'emballage", "$x_1=0$, $2x_1+3x_2=42$"], widths=[.14, .4, .4]),
    SOL("Les coins sur les axes", "Sur un axe, une variable vaut 0. Il reste une seule inconnue.", ("x_2=0", r":\ 3x_1=24", "l'encre, sur l'axe du bas"), ("x_1", r"=24\div 3=8", "le coin $(8,0)$"), ("x_1=0", r":\ 3x_2=42", "l'emballage, sur l'axe de gauche"), ("x_2", r"=42\div 3=14", "le coin $(0,14)$")),
    SOL("Le coin $(6,6)$", "Encre et impression : $3x_1+x_2=24$ et $2x_1+x_2=18$", ("(3x_1+x_2)-(2x_1+x_2)", "=24-18", "$x_2$ disparaît"), ("x_1", "=6", "je calcule"), ("x_2", r"=18-2\cdot 6=6", "je remplace dans l'impression")),
    SOL("Calculer un coin", "Impression et emballage : $2x_1+x_2=18$ et $2x_1+3x_2=42$", ("(2x_1+3x_2)-(2x_1+x_2)", "=42-18", "$x_1$ disparaît"), ("2x_2", "=24", "je calcule"), ("x_2", "=12", "je divise par 2"), ("x_1", r"=\frac{18-12}{2}=3", "je remplace dans la première"), note="ce coin est $D=(3,12)$."),
    GRAPHE("Pousser la droite du gain", BOUT, NB, 16, 18,
           (3, dict(z=(3, 2), niveaux=[(12, "rose")]), "Tous les points de la droite rose gagnent 12."),
           (3, dict(z=(3, 2), niveaux=[(12, "rose"), (24, "rose")]), "Gain 24 : une droite **parallèle**, plus haute."),
           (3, dict(z=(3, 2), niveaux=[(12, "rose"), (24, "rose"), (33, "soleil")], points=True, best=D), "Gain 33 : la droite touche un dernier point, le coin $(3,12)$. **C'est le maximum.**")),
    DEF("Le grand résultat", "Si un problème a une solution optimale et un coin, alors...", r"\text{au moins un \textbf{coin} est optimal}", "Il suffit d'essayer les coins !"),
    TAB("Essayer les coins", ["Coin", "$Z=3x_1+2x_2$", "Gain"], ["$(8,0)$", "$24+0$", "24"], ["$(6,6)$", "$18+12$", "30"], ["$(3,12)$", "$9+24$", "**33**"], ["$(0,14)$", "$0+28$", "28"], widths=[.25, .4, .25]),
    SOL("Un minimum : les coins des serveurs", "« Au moins » : $x_1+x_2\\geq 4$ et $x_1+3x_2\\geq 6$. Je garde le haut.", ("x_1=0", r":\ x_2\geq 4,\ x_2\geq 2", "la plus forte est 4 : $(0,4)$"), ("x_2=0", r":\ x_1\geq 4,\ x_1\geq 6", "la plus forte est 6 : $(6,0)$"), ("2x_2", r"=6-4=2\ \Rightarrow\ x_2=1", "croisement : ligne 2 moins ligne 1"), ("x_1", "=4-1=3", "le coin $(3,1)$")),
    GRAPHE("Un minimum : les serveurs", SERV, ["cœurs", "mémoire"], 8, 6,
           (2, dict(pas=(1, 1), points=True), "Contraintes $\\geq$ : on garde le côté du haut. Coins : $(0,4)$, $(3,1)$, $(6,0)$."),
           (2, dict(pas=(1, 1), points=True, z=(2, 3), obj="W", niveaux=[(15, "rose")]), "On pousse la droite $2x_1+3x_2$ vers le **bas**."),
           (2, dict(pas=(1, 1), points=True, z=(2, 3), obj="W", niveaux=[(15, "rose"), (9, "soleil")], best=(F(3), F(1))), "Le dernier point : $(3,1)$, pour 9 milliers de DA.")),
    # ---- 4
    PART(4, "Les quatre cas", "une, une infinité, sans fin, aucune"),
    CARDS("Quatre réponses possibles", ("menthe", "faMapMarker", "Une solution", "un seul coin\ngagne"), ("prune", "faGripLines", "Une infinité", "tout un bord\ngagne"), ("soleil", "faArrowUp", "Sans fin", "$Z$ grandit\ntoujours"), ("corail", "faBan", "Aucune", "les limites se\ncontredisent")),
    FIG("Une infinité de solutions", "plusieurs", "deux produits de même gain : la droite est **parallèle** à un bord."),
    FIG("Sans fin : non borné", "infini", "produits numériques, sans stock. Souvent, on a **oublié une contrainte**."),
    FIG("Aucune solution", "vide", "un camion de 2 tonnes, une commande de 3 tonnes : impossible."),
    TOI(10, "E-books ($x_1$, sans stock) et livres ($x_2\\leq 3$). $\\max Z=x_1$ : quel cas ?", "Rien ne limite $x_1$ : non borné, pas de solution optimale."),
    MAP("À retenir", "Le domaine\nd'un PL", ("Convexe", "un segment reste dedans", "prune"), ("Polyèdre", "partie commune\nde demi-espaces", "menthe"), ("Coins", "un coin est optimal,\ns'il y a un optimum", "soleil"), note="avec 50 variables, pas de dessin : il faut le **simplexe**."),
]
