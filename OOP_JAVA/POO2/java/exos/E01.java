import java.util.ArrayList;                              // une liste

public class E01 {                                       // le programme
    public static void main(String[] args) {             // départ
        ArrayList<Livre> livres = new ArrayList<>();     // l'étagère
        livres.add(new Livre("Java facile", 1800));      // premier livre
        livres.add(new LivreNumerique("Java en PDF", 1800));  // deuxième : version numérique
        int total = 0;                                   // la somme
        for (Livre l : livres) {                         // chaque livre
            System.out.println(l.titre + " : " + l.prix() + " DA");  // son prix à lui
            total = total + l.prix();                    // j'ajoute
        }                                                // fin du for
        System.out.println("Total : " + total + " DA");  // 1800 + 900
    }                                                    // fin de main
}                                                        // fin de la classe E01

class Livre {                                            // la mère
    protected String titre;                              // le titre
    protected int prix;                                  // le prix de base

    Livre(String titre, int prix) {                      // constructeur
        this.titre = titre;                              // remplit le titre
        this.prix = prix;                                // remplit le prix
    }                                                    // fin de Livre

    int prix() {                                         // le prix à payer
        return prix;                                     // le prix de base
    }                                                    // fin de prix
}                                                        // fin de la classe Livre

class LivreNumerique extends Livre {                     // la fille
    LivreNumerique(String titre, int prix) {             // constructeur
        super(titre, prix);                              // la mère remplit
    }                                                    // fin de LivreNumerique

    @Override                                            // je remplace la méthode héritée
    int prix() {                                         // autre réponse
        return prix / 2;                                 // moitié prix : pas de papier
    }                                                    // fin de prix
}                                                        // fin de la classe LivreNumerique
