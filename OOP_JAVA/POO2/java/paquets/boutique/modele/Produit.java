package boutique.modele;                    // 1re ligne : le dossier de cette classe

public class Produit {                      // public : visible dans tous les paquets
    private final String nom;               // caché
    private final int prix;                 // caché
    // rien devant : visible seulement dans boutique.modele
    int stock = 10;

    public Produit(String nom, int prix) {  // public : on peut le fabriquer ailleurs
        this.nom = nom;                     // remplit le nom
        this.prix = prix;                   // remplit le prix
    }                                       // fin de Produit

    public String getNom() {                // getter public
        return nom;                         // rend le nom
    }                                       // fin de getNom

    public int getPrix() {                  // getter public
        return prix;                        // rend le prix
    }                                       // fin de getPrix
}                                           // fin de la classe Produit
