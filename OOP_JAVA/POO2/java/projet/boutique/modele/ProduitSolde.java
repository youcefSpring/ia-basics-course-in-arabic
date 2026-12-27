package boutique.modele;                     // les données

public class ProduitSolde extends Produit {  // un produit en solde
    public ProduitSolde(String nom, int prix, int quantite) {  // constructeur
        super(nom, prix, quantite);          // la mère remplit
    }                                        // fin de ProduitSolde

    @Override                                // je remplace la méthode héritée
    public int prixFinal() {                 // 20 % de remise
        return getPrix() * 80 / 100;         // il reste 80 %
    }                                        // fin de prixFinal

    @Override                                // je remplace la méthode héritée
    public String sorte() {                  // le mot du fichier
        return "solde";                      // en minuscules
    }                                        // fin de sorte
}                                            // fin de la classe ProduitSolde
