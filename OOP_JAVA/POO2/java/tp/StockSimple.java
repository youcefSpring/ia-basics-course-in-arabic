import java.util.ArrayList;                               // une liste

public class StockSimple {                                // le programme
    public static void main(String[] args) {              // départ
        ArrayList<Article> stock = new ArrayList<>();     // le stock
        stock.add(new Article("Sac", 3500, 4));           // 4 sacs
        stock.add(new ArticleFragile("Vase", 2000, 3));   // 3 vases, fragiles
        int total = 0;                                    // la somme
        for (Article a : stock) {                         // chaque article
            System.out.println(a);                        // appelle toString()
            total = total + a.valeur();                   // chacun calcule à sa façon
        }                                                 // fin du for
        System.out.println("Valeur du stock : " + total + " DA");  // le bilan
    }                                                     // fin de main
}                                                         // fin de la classe StockSimple

class Article {                                           // la mère
    private String nom;                                   // caché
    private int prix;                                     // caché
    protected int quantite;                               // visible par les filles

    Article(String nom, int prix, int quantite) {         // constructeur
        this.nom = nom;                                   // remplit le nom
        this.prix = prix;                                 // remplit le prix
        this.quantite = quantite;                         // remplit la quantité
    }                                                     // fin de Article

    int valeur() {                                        // la valeur en stock
        return prix * quantite;                           // prix x quantité
    }                                                     // fin de valeur

    @Override                                             // je remplace la méthode héritée
    public String toString() {                            // le texte de l'objet
        return nom + " : " + valeur() + " DA";            // exemple : Sac : 14000 DA
    }                                                     // fin de toString
}                                                         // fin de la classe Article

class ArticleFragile extends Article {                    // un article fragile EST UN article
    ArticleFragile(String nom, int prix, int quantite) {  // constructeur
        super(nom, prix, quantite);                       // la mère remplit
    }                                                     // fin de ArticleFragile

    @Override                                             // je remplace la méthode héritée
    int valeur() {                                        // autre calcul
        return super.valeur() + 100 * quantite;           // + 100 DA d'emballage par pièce
    }                                                     // fin de valeur
}                                                         // fin de la classe ArticleFragile
