"""Avant de commencer : le plan, essayer en Python."""
from kit import *

NUM, BADGE = 0, "Tout le cours"
TITLE = "Le lambda-calcul"
SUB = "Expliqué étape par étape, sans rien sauter"
GOALS = None

SLIDES = [
    BD("Une promesse",
       "Le mot **lambda** fait peur.\nOn croit que c'est très dur.", G(P(f="triste"), TERM(10, "(λx. x x)", "???"), R("Je ne vais rien\ncomprendre !")),
       "Une seule idée : **remplacer**\nune lettre par autre chose.", G(P(), TERM(10, "(λx. x) a", "a"), S("Remplacer ? Ça, je sais !")),
       note="chaque calcul est montré en entier. On ne saute aucune étape.", decor="classe"),
    STEPS("Le plan", ("prune", "1. Lire", "les termes,\nles parenthèses"), ("rose", "2. Calculer", "remplacer,\npas à pas"),
          ("menthe", "3. Programmer", "vrai, faux, 0, 1, 2\navec des fonctions"), ("soleil", "4. S'entraîner", "14 exercices\ncorrigés"),
          note="il faut savoir une seule chose : ce qu'est une fonction, comme en C."),
    PY("Python connaît aussi lambda", "Python écrit `lambda x:` là où nous écrivons <λx. x>, sans le dernier <x>.",
       "f = lambda x: x + 1   # la fonction qui ajoute 1\nprint(f(5))           # je donne 5 à la fonction", "6"),
    code(T("Essayer sous Linux"), [T("Python est déjà là. Ouvre le terminal (`Ctrl + Alt + T`), puis tape :")],
         "python3 --version   # vérifie : un numéro s'affiche\npython3             # ouvre Python ; quitter : Ctrl + D", badge="Terminal"),
    STEPS("Essayer sous Windows", ("prune", "Aller sur", "`python.org`\npage Downloads"), ("rose", "Installer", "cocher la case\n`Add to PATH`"),
          ("menthe", "Ouvrir", "le menu Démarrer,\npuis taper `IDLE`"), ("soleil", "Essayer", "taper les 2 lignes\nde la page 4"),
          note="Python n'est pas obligatoire. Une feuille et un stylo suffisent."),
]
