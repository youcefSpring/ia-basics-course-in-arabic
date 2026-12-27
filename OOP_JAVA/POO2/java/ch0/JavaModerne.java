import java.util.List;                        // une liste

public class JavaModerne {                    // le programme
    public static void main(String[] args) {  // départ
        // List.of : une liste toute prête
        var produits = List.of(new Article("Casque", 3000), new Article("Souris", 1200));
        for (var a : produits) {              // var : Java devine le type
            // nom() et prix() sont offerts
            System.out.println(a.nom() + " : " + a.prix() + " DA");
        }                                     // fin du for
        System.out.println(produits.get(0));  // toString() est offert aussi
        System.out.println("Oran : " + livraison("Oran") + " DA");  // appelle le switch
        // trois guillemets : un texte sur plusieurs lignes
        String consigne = """
            Tu aides les clients de la boutique.
            Tu parles en phrases courtes.
            """;                              // fin du bloc de texte
        System.out.print(consigne);           // affiche les deux lignes
    }                                         // fin de main

    static int livraison(String ville) {      // une ville -> un prix
        return switch (ville) {               // le switch REND une valeur
            case "Alger", "Blida" -> 400;     // deux villes, une réponse
            case "Oran" -> 700;               // pas de break
            default -> 800;                   // toutes les autres
        };                                    // le ; finit le return
    }                                         // fin de livraison
}                                             // fin de la classe JavaModerne

record Article(String nom, int prix) { }      // une classe de données, en une ligne
