package boutique.modele;                 // les données

public abstract class Produit {          // abstraite : il faut choisir une sorte
    private final String nom;            // ne change jamais
    private final int prix;              // en dinars
    private int quantite;                // change à chaque vente

    protected Produit(String nom, int prix, int quantite) {  // appelé par les filles
        if (prix < 0 || quantite < 0) {  // valeurs absurdes
            throw new IllegalArgumentException("valeur négative : " + nom);  // je refuse
        }                                // fin du if
        this.nom = nom;                  // remplit le nom
        this.prix = prix;                // remplit le prix
        this.quantite = quantite;        // remplit la quantité
    }                                    // fin de Produit

    public abstract int prixFinal();     // case vide : chaque sorte a son calcul

    public abstract String sorte();      // case vide : le mot écrit dans le fichier

    public String getNom() {             // getter
        return nom;                      // rend le nom
    }                                    // fin de getNom

    public int getPrix() {               // getter
        return prix;                     // rend le prix de base
    }                                    // fin de getPrix

    public int getQuantite() {           // getter
        return quantite;                 // rend la quantité
    }                                    // fin de getQuantite

    public void retirer(int n) {         // après une vente
        quantite = quantite - n;         // le magasin a déjà vérifié
    }                                    // fin de retirer

    public String versLigne() {          // l'objet -> une ligne du fichier
        // exemple : simple;Sac;3500;4
        return sorte() + ";" + nom + ";" + prix + ";" + quantite;
    }                                    // fin de versLigne
}                                        // fin de la classe Produit
