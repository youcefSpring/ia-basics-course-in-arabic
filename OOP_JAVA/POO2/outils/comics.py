"""Histoires « le problème / la solution » au début des chapitres : ../figures/<langue>/bd_chN.tex (images : ../art).
Les diapos (../Slides) reprennent les mêmes histoires : BD[n] = (problème, solution, note)."""
import sys
from pathlib import Path
sys.dont_write_bytecode = True
ICI = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ICI / "Slides"))
import stories as st  # noqa: E402

tt = lambda x: st.T(*x) if isinstance(x, tuple) else st.T(x)              # traductions : ../Slides/textes/bd.txt
large = lambda w, v, L: min(68, max(w, len(st.tx(tt(v), L)) * 1.36 + 6))      # la bulle s'élargit avec le texte
P = st.person


def sc(c, face, term, bulle, pense=False, extra=None):
    """Un personnage à gauche, un écran à droite, une bulle."""
    def f(L):
        o = P(-22, c, face=face, arms=("bas", "avant")) + (extra(L) if extra else st.terminal(16, [st.tx(st.T(t), L) for t in term]))
        return o + (st.think if pense else st.say)(0, 31.5, large(30, bulle, L), 8, tt(bulle), (-20, 21), L)
    return f


BD = {
 0: (("Un an après, il a **tout oublié**.", sc("soleil", "triste", ["class ? new ?", "extends ???"], "La POO 1, c'est loin...", True)),
     ("On révise l'essentiel en **un chapitre**.", sc("soleil", "joie", ["$ java Bonjour.java", "Bonjour la POO 2 !"], "Ah oui, je me souviens !")),
     "une **classe** est un moule, un **objet** est fabriqué avec **new**."),
 1: (("Chaque agent a un **code copié-collé**.", sc("menthe", "triste", ["AgentStock : 80 lignes", "AgentLivraison : 80"], "Une erreur, et je corrige partout !")),
     ("On écrit le commun **une seule fois**.", sc("menthe", "joie", ["abstract class", "Agent { }"], "Chacun ajoute sa petite part.")),
     "classe abstraite = **base commune** ; interface = **contrat** à respecter."),
 2: (("Le client tape « deux » : la caisse **s'arrête**.", sc("rose", "triste", ["Quantité : deux", "Exception ...!"], "Tout est perdu !")),
     ("On **attrape** l'erreur, et on continue.", sc("rose", "joie", ["Quantité : deux", "Tapez un nombre :"], "Le programme reste debout.")),
     "**try** : j'essaie. **catch** : si ça casse, je réponds."),
 3: (("On éteint le PC : les commandes **disparaissent**.", sc("prune", "triste", ["Commandes : 0"], "Hier, j'en avais 25 !")),
     ("On les écrit dans un **fichier**.", sc("prune", "joie", ["commandes.txt", "25 lignes"], "Elles sont encore là !")),
     "un **flux** transporte les données entre le programme et l'extérieur."),
 4: (("Le client a **peur** de l'écran noir.", sc("soleil", "neutre", ["> commande add 3 ?"], "Je clique où ?", True)),
     ("Une **fenêtre** avec des boutons.", sc("soleil", "joie", ["[ Acheter ]", "Panier : 1"], "Là, je comprends !")),
     "l'utilisateur clique, le programme **écoute** et répond."),
}
if __name__ == "__main__":
    for L in sys.argv[1:] or ["fr", "en", "ar"]:
        d = ICI / "figures" / L
        d.mkdir(parents=True, exist_ok=True)
        for n, (pb, sol, note) in BD.items():
            s = st.strip([(tt(pb[0]), pb[1]), (tt(sol[0]), sol[1])], tt(note), cap_h=15.5, static=True, decor=["bureau", "classe"][n % 2], pb=True)(L)
            (d / f"bd_ch{n}.tex").write_text(s.replace("\\noindent", "", 1) + "%\n", encoding="utf-8")
