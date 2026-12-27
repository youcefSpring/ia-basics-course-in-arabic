public class RappelClasse {                         // le programme
    public static void main(String[] args) {        // départ
        Produit p = new Produit("Chargeur", 1500);  // new fabrique un objet
        p.baisser(200);                             // je demande à l'objet de changer son prix
        System.out.println(p);                      // Java appelle p.toString()
        p.baisser(5000);                            // demande refusée : le prix serait négatif
        System.out.println(p.getPrix());            // je lis le prix avec le getter
    }                                               // fin de main
}                                                   // fin de la classe RappelClasse

class Produit {                                     // le moule
    private String nom;                             // attribut caché
    private int prix;                               // attribut caché, en dinars

    Produit(String nom, int prix) {                 // constructeur : remplit l'objet
        // this.nom = l'attribut ; nom = le paramètre
        this.nom = nom;
        this.prix = prix;                           // pareil pour le prix
    }                                               // fin de Produit

    int getPrix() {                                 // getter : lire sans modifier
        return prix;                                // rend la valeur
    }                                               // fin de getPrix

    void baisser(int montant) {                     // une méthode : une action
        if (montant <= prix) {                      // je protège l'attribut
            prix = prix - montant;                  // nouveau prix
        }                                           // fin du if
    }                                               // fin de baisser

    @Override                                       // je remplace la méthode héritée
    public String toString() {                      // le texte de l'objet
        return nom + " : " + prix + " DA";          // exemple : Chargeur : 1300 DA
    }                                               // fin de toString
}                                                   // fin de la classe Produit
