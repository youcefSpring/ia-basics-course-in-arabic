"""Chapitre 1 : modéliser."""
from kit import *

TITLE = "Introduction générale"
SUB = "Transformer un problème de tous les jours en mathématiques"
GOALS = [T("dire ce qu'est un programme linéaire ;"), T("raconter son histoire en quatre dates ;"), T("passer d'un texte à des formules, en quatre étapes.")]
SLIDES = [
    BD("Pourquoi ce cours ?",
       "Une boutique produit **au hasard**.\nElle gagne peu.", G(P(f="triste"), TERM(10, "T-shirts : 5 ?", "Mugs : 5 ?"), R("Combien de chaque ?\nJe ne sais pas.")),
       "On écrit le problème **en maths**.\nLe calcul choisit.", G(P(), TERM(10, "max Z = 3x1+2x2", "x1=3  x2=12"), S("Le meilleur choix,\net c'est prouvé !")),
       note="un **programme linéaire** : un but et des limites."),
    # ---- 1
    PART(1, "Un problème, des formules", "la boutique en ligne"),
    TAB("La boutique : une semaine", ["", "1 lot de t-shirts", "1 lot de mugs", "Disponible"], ["Impression (h)", "2", "1", "18"], ["Emballage (h)", "2", "3", "42"], ["Encre (cartouches)", "3", "1", "24"], ["Gain (milliers de DA)", "3", "2", "le plus possible"]),
    SOL("Essai : 5 lots et 5 lots", "Est-ce possible ? Combien je gagne ?", (r"\text{impression}", r"2\cdot 5+1\cdot 5=15", r"$15\leq 18$ : oui"), (r"\text{emballage}", r"2\cdot 5+3\cdot 5=25", r"$25\leq 42$ : oui"), (r"\text{encre}", r"3\cdot 5+1\cdot 5=20", r"$20\leq 24$ : oui"), (r"\text{gain}", r"3\cdot 5+2\cdot 5=25", "25 milliers de DA"), note="possible ne veut pas dire **le meilleur**."),
    TOI(1, ["Essaie 3 lots de t-shirts et 12 lots de mugs.", "Est-ce possible ? Quel est le gain ?"], "Impression 18, emballage 42, encre 21 : possible. Gain $9+24=33$."),
    STEPS("Quatre étapes, toujours les mêmes", ("prune", "Variables", "qu'est-ce que\nje choisis ?"), ("rose", "Objectif", "le plus grand\nou le plus petit ?"), ("soleil", "Contraintes", "quelles sont\nles limites ?"), ("menthe", "Signes", "négatif,\nest-ce possible ?"), note="toujours dans cet ordre."),
    MAP("Où regarder dans le texte ?", "Je lis\nl'énoncé", ("Variables", "« combien de... ? »", "prune"), ("Objectif", "gagner : $\\max$\npayer : $\\min$", "rose"), ("Contraintes", "« au plus »,\n« au moins »", "soleil"), ("Signes", "une quantité :\njamais négative", "menthe"), note="chaque étape a ses **mots-indices** dans le texte."),
    PONT("Leçon 2 : tu sais déjà l'écrire en C", ["float [c:x1], [c:x2];", "", "Z = [m:3*x1 + 2*x2];", "", "if ([b:2*x1 + x2 <= 18])"], [r"{\color{corail}x_1,\ x_2}", r"{\color{menthe!70!black}Z=3x_1+2x_2}", r"{\color{bleu!85!black}2x_1+x_2\leq 18}"], "en rouge les **variables**, en vert l'**objectif**, en bleu une **contrainte**.", "Je connais : le C", "En mathématiques"),
    TXT("Étape 1 : les variables", "Je donne un nom **et une unité** à ce que je choisis.", "$x_1$ = nombre de lots de t-shirts", "$x_2$ = nombre de lots de mugs", pic=VIG("soleil", "x1 : lots", "x2 : lots", "Sans unité,\nje me trompe !")),
    TXT("Étape 2 : l'objectif", "Un lot de t-shirts rapporte 3, donc $x_1$ lots rapportent $3x_1$.", "$x_2$ lots de mugs rapportent $2x_2$.", "Je veux le total le plus grand : $\\max Z=3x_1+2x_2$.", pic=VIG("soleil", "max Z =", "3x1 + 2x2", "Je veux gagner\nle plus possible !")),
    TXT("Étape 3 : les contraintes", "Un lot de t-shirts : 2 h, un lot de mugs : 1 h, j'ai 18 h. $2x_1+x_2\\leq 18$", "Emballage : 2 h, puis 3 h, et j'ai 42 h. $2x_1+3x_2\\leq 42$", "Encre : 3 cartouches, puis 1, et j'en ai 24. $3x_1+x_2\\leq 24$", pic=VIG("soleil", "18 h, 42 h", "24 cartouches", "Une ligne du tableau,\nune contrainte.")),
    TXT("Étape 4 : les signes", "On ne fabrique pas $-3$ lots de mugs.", "Donc $x_1\\geq 0$ et $x_2\\geq 0$.", pic=VIG("soleil", "x1 >= 0", "x2 >= 0", "Moins 3 mugs ?\nImpossible !")),
    DEF("Le programme linéaire de la boutique", "Un **but** et des **limites**, avec seulement des additions.", [r"\max\ Z=3x_1+2x_2", r"2x_1+x_2\leq 18,\quad 2x_1+3x_2\leq 42,\quad 3x_1+x_2\leq 24", r"x_1\geq 0,\ x_2\geq 0"], "Ce problème nous suit dans tout le cours."),
    MAP("La boutique, en bref", "La\nboutique", ("Variables", "$x_1$ : t-shirts\n$x_2$ : mugs", "prune"), ("Objectif", "$\\max 3x_1+2x_2$", "rose"), ("Contraintes", "18 h, 42 h,\n24 cartouches", "soleil"), ("Signes", "$x_1\\geq 0$, $x_2\\geq 0$", "menthe")),
    # ---- 2
    PART(2, "Les mots", "réalisable, optimal, linéaire"),
    TAB("Trois mots à ne pas mélanger", ["Le mot", "Ça veut dire", "Dans la boutique"], ["Solution réalisable", "respecte **toutes** les limites", "$(5,5)$"], ["Domaine réalisable", "toutes ces solutions ensemble", "tous les plans possibles"], ["Solution optimale", "la **meilleure** des réalisables", "on la cherche"], widths=[.27, .4, .27]),
    TAB("Linéaire ou pas ?", ["Formule", "Linéaire ?", "Pourquoi"], ["$3x_1+2x_2\\leq 18$", "oui", "nombres fois variables, additions"], ["$x_1\\,x_2\\leq 10$", "non", "deux variables multipliées"], ["$x_1^2+x_2\\leq 5$", "non", "un carré"], widths=[.3, .2, .44]),
    TOI(2, "$5x_1-7x_2=0$ : linéaire ? Et $2x_1+\\sqrt{x_2}\\leq 4$ ?", "La première : oui. La deuxième : non, à cause de la racine."),
    STEPS("Un peu d'histoire", ("prune", "1939", "Kantorovitch :\nplanifier\nune usine"), ("rose", "1947", "Dantzig :\n**le simplexe**"), ("menthe", "1947", "von Neumann :\n**la dualité**"), ("soleil", "1975", "prix Nobel\nd'économie"), note="« programme » veut dire « plan », pas « code »."),
    # ---- 3
    PART(3, "Modéliser", "quatre exemples, quatre étapes"),
    CARDS("Et aujourd'hui, en e-commerce ?", ("prune", "faTruck", "Livraison", "quel dépôt sert\nquelle ville"), ("rose", "faServer", "Site web", "louer les serveurs\nles moins chers"), ("menthe", "faBullhorn", "Publicité", "partager\nun budget"), ("soleil", "faWarehouse", "Stock", "remplir l'entrepôt\navec les bons produits"), ("corail", "faBox", "Emballage", "les packs qui\nrapportent le plus"), ("prune", "faHeadset", "Service client", "placer les agents\naux bonnes heures")),
    TAB("Quel signe ?", ["Dans le texte", "Signe", "Exemple"], ["« au plus », « on dispose de »", "$\\leq$", "on dispose de 18 heures"], ["« au moins », « il faut »", "$\\geq$", "il faut 4 cœurs"], ["« exactement », « au total »", "$=$", "livrer exactement 15 colis"], widths=[.42, .14, .38]),
    TAB("Exemple : les serveurs de la boutique", ["", "Petite machine", "Grande machine", "Il faut"], ["Cœurs", "1", "1", "au moins 4"], ["Mémoire (Go)", "1", "3", "au moins 6"], ["Prix (milliers de DA)", "2", "3", "le plus bas"]),
    SOL("Les serveurs : la solution", "$x_1$ = petites machines, $x_2$ = grandes machines.", (r"\min W", "=2x_1+3x_2", "le prix total"), (r"x_1+x_2", r"\geq 4", "les cœurs"), (r"x_1+3x_2", r"\geq 6", "la mémoire"), (r"x_1,\ x_2", r"\geq 0", "les signes"), note="**minimum** et « au moins » vont souvent ensemble."),
    MAP("Les serveurs, en bref", "Les\nserveurs", ("Variables", "$x_1$ : petites\n$x_2$ : grandes", "prune"), ("Objectif", "$\\min 2x_1+3x_2$", "rose"), ("Contraintes", "au moins 4 cœurs,\nau moins 6 Go", "soleil"), ("Signes", "$x_1\\geq 0$, $x_2\\geq 0$", "menthe")),
    TOI(3, ["Budget publicité : 100. Instagram ($x_1$) : 5 visiteurs pour 1, au plus 60.", "Facebook ($x_2$) : 3 visiteurs pour 1, au moins 20."], "$\\max 5x_1+3x_2$ avec $x_1+x_2\\leq 100$, $x_1\\leq 60$, $x_2\\geq 20$, $x_1\\geq 0$."),
    TAB("Exemple : livrer des colis", ["Prix d'un colis", "Oran", "Constantine", "Béjaïa", "Colis"], ["Alger", "4", "5", "3", "30"], ["Sétif", "7", "2", "2", "20"], ["Demande", "15", "20", "15", "50"]),
    DEF("Les colis : une variable par chemin", "2 dépôts et 3 villes : $2\\times 3=6$ variables $x_{ij}$.", [r"\min\ 4x_{11}+5x_{12}+3x_{13}+7x_{21}+2x_{22}+2x_{23}", r"x_{11}+x_{12}+x_{13}=30,\quad x_{21}+x_{22}+x_{23}=20", r"x_{11}+x_{21}=15,\quad x_{12}+x_{22}=20,\quad x_{13}+x_{23}=15"], "$x_{12}$ : colis du dépôt 1 (Alger) vers la ville 2 (Constantine). Une ligne = un dépôt, une colonne = une ville."),
    SOL("Une division qui devient linéaire", "Classer 100 photos. Humain : 2 erreurs. IA : 10. Au plus 5 en moyenne.", (r"\frac{2x_1+10x_2}{x_1+x_2}", r"\leq 5", "la moyenne : pas linéaire"), (r"2x_1+10x_2", r"\leq 5(x_1+x_2)", "je multiplie par $x_1+x_2$, positif"), (r"2x_1+10x_2", r"\leq 5x_1+5x_2", "je développe"), (r"-3x_1+5x_2", r"\leq 0", "je passe à gauche : linéaire !")),
    TOI(4, ["$x_1$ produits neufs et $x_2$ d'occasion.", "Les neufs font au moins 40 % de la vente. Écris la contrainte."], "$x_1\\geq 0{,}4(x_1+x_2)$, donc $60x_1-40x_2\\geq 0$, donc $3x_1-2x_2\\geq 0$."),
    MAP("À retenir", "Un programme\nlinéaire", ("Variables", "avec leur unité", "prune"), ("Objectif", "max ou min", "rose"), ("Contraintes", "au plus, au moins,\négal", "soleil"), ("Signes", "$x_j\\geq 0$", "menthe"), note="prochain chapitre : on **dessine** la boutique."),
]
