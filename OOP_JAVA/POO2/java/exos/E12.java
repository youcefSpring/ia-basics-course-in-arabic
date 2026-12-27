import java.util.ArrayList;                              // la liste
import java.util.Collections;                            // sort : trier
import java.util.Comparator;                             // le contrat « qui passe avant ? »

public class E12 {                                       // le programme
    public static void main(String[] args) {             // départ
        ArrayList<Produit> l = new ArrayList<>();        // trois produits
        l.add(new Produit("Sac", 3500));                 // le premier
        l.add(new Produit("Câble", 500));                // le deuxième
        l.add(new Produit("Montre", 4200));              // le troisième
        Collections.sort(l, new Comparator<Produit>() {  // classe anonyme
            @Override                                    // je remplace la méthode héritée
            public int compare(Produit a, Produit b) {   // Java appelle pour chaque paire
                return a.prix - b.prix;                  // négatif : a passe avant b
            }                                            // fin de compare
        });                                              // fin de la classe anonyme
        for (Produit p : l) {                            // dans le nouvel ordre
            System.out.println(p.nom + " " + p.prix);    // j'affiche
        }                                                // fin du for
    }                                                    // fin de main
}                                                        // fin de la classe E12

class Produit {                                          // un produit simple
    String nom;                                          // son nom
    int prix;                                            // son prix

    Produit(String nom, int prix) {                      // constructeur
        this.nom = nom;                                  // remplit le nom
        this.prix = prix;                                // remplit le prix
    }                                                    // fin de Produit
}                                                        // fin de la classe Produit
