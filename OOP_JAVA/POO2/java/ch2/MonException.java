public class MonException {                              // le programme
    public static void main(String[] args) {             // départ
        Article cable = new Article("Câble", 5);         // 5 en stock
        try {                                            // j'essaie de vendre
            cable.vendre(3);                             // 5 - 3 = 2 : possible
            cable.vendre(4);                             // 4 > 2 : refusé
            System.out.println("Tout est vendu");        // sautée
        } catch (StockInsuffisantException e) {          // mon type d'erreur
            System.out.println(e.getMessage());          // mon message
            System.out.println("Il manque " + e.getManque());  // mon information
        }                                                // fin du catch
    }                                                    // fin de main
}                                                        // fin de la classe MonException

class StockInsuffisantException extends Exception {      // une exception est une classe
    private final int manque;                            // une information en plus

    StockInsuffisantException(String nom, int manque) {  // constructeur
        super("Stock insuffisant : " + nom);             // le message, rangé par la mère
        this.manque = manque;                            // garde le nombre
    }                                                    // fin de StockInsuffisantException

    int getManque() {                                    // getter
        return manque;                                   // rend le nombre
    }                                                    // fin de getManque
}                                                        // fin de la classe 

class Article {                                          // un article vendu
    private final String nom;                            // son nom
    private int stock;                                   // sa quantité

    Article(String nom, int stock) {                     // constructeur
        this.nom = nom;                                  // remplit le nom
        this.stock = stock;                              // remplit le stock
    }                                                    // fin de Article

    void vendre(int n) throws StockInsuffisantException {  // throws : prévient
        if (n > stock) {                                 // pas assez
            throw new StockInsuffisantException(nom, n - stock);  // throw : lance l'erreur
        }                                                // fin du if
        stock = stock - n;                               // sinon, je retire
        System.out.println("Vendu : " + n + ", reste " + stock);  // je confirme
    }                                                    // fin de vendre
}                                                        // fin de la classe Article
