public class Toujours {                               // le programme
    public static void main(String[] args) {          // départ
        commander("5");                               // un bon client
        commander("cinq");                            // un client distrait
    }                                                 // fin de main

    static void commander(String texte) {             // traite une commande
        System.out.println("Connexion ouverte");      // au début
        try {                                         // j'essaie
            System.out.println("Quantité : " + Integer.parseInt(texte));  // peut casser
        } catch (NumberFormatException e) {           // si le texte est mauvais
            System.out.println("Quantité invalide");  // j'explique
        } finally {                                   // dans TOUS les cas
            System.out.println("Connexion fermée");   // je range
        }                                             // fin du finally
    }                                                 // fin de commander
}                                                     // fin de la classe Toujours
