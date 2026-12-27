package boutique.modele;                      // les données

public class ProduitSimple extends Produit {  // le cas normal
    public ProduitSimple(String nom, int prix, int quantite) {  // constructeur
        super(nom, prix, quantite);           // la mère remplit
    }                                         // fin de ProduitSimple

    @Override                                 // je remplace la méthode héritée
    public int prixFinal() {                  // pas de remise
        return getPrix();                     // le prix de base
    }                                         // fin de prixFinal

    @Override                                 // je remplace la méthode héritée
    public String sorte() {                   // le mot du fichier
        return "simple";                      // en minuscules
    }                                         // fin de sorte
}                                             // fin de la classe ProduitSimple
