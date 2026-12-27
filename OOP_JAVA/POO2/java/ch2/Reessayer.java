import java.io.IOException;                         // erreur de réseau ou de fichier

public class Reessayer {                            // le programme
    private static int appels = 0;                  // combien de fois on a appelé

    public static void main(String[] args) {        // départ
        for (int essai = 1; essai <= 3; essai++) {  // trois essais au plus
            try {                                   // j'essaie
                System.out.println("Réponse : " + demander());  // peut casser
                break;                              // réussi : j'arrête la boucle
            } catch (IOException e) {               // le réseau est coupé
                System.out.println("Essai " + essai + " : " + e.getMessage());  // on recommence
            }                                       // fin du catch
        }                                           // fin du for
    }                                               // fin de main

    // imite un modèle d'IA lointain : les deux premiers appels échouent
    static String demander() throws IOException {
        appels++;                                   // un appel de plus
        if (appels < 3) {                           // appels 1 et 2
            throw new IOException("réseau coupé");  // panne simulée
        }                                           // fin du if
        return "Votre colis arrive demain.";        // appel 3 : ça marche
    }                                               // fin de demander
}                                                   // fin de la classe Reessayer
