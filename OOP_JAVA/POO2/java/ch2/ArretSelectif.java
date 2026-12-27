public class ArretSelectif {                          // le programme
    public static void main(String[] args) {          // départ
        String[] lignes = { "1200", "gratuit", "800", "-50", "300" };  // des prix à additionner
        int total = 0;                                // la somme
        for (String l : lignes) {                     // chaque ligne
            try {                                     // le try est DANS la boucle
                int prix = Integer.parseInt(l);       // peut lancer NumberFormatException
                if (prix < 0) {                       // un prix négatif est grave
                    throw new IllegalArgumentException("prix négatif " + prix);  // je lance
                }                                     // fin du if
                total = total + prix;                 // j'ajoute
            } catch (NumberFormatException e) {       // petite erreur : j'ignore la ligne
                System.out.println("Ignoré : " + l);  // et la boucle continue
            } catch (IllegalArgumentException e) {    // erreur grave
                System.out.println("Arrêt : " + e.getMessage());  // j'explique
                break;                                // je sors de la boucle
            }                                         // fin du catch
        }                                             // fin du for
        System.out.println("Total : " + total);       // 1200 + 800
    }                                                 // fin de main
}                                                     // fin de la classe ArretSelectif
