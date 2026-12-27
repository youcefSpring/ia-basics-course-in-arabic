public class Ressource {                          // le programme
    public static void main(String[] args) {      // départ
        try (Session s = new Session()) {         // ouverte ici, fermée toute seule à la fin
            s.demander(500);                      // ça marche
            s.demander(9000);                     // ça casse
        } catch (IllegalStateException e) {       // après la fermeture
            System.out.println("Erreur : " + e.getMessage());  // j'explique
        }                                         // fin du catch
    }                                             // fin de main
}                                                 // fin de la classe Ressource

class Session implements AutoCloseable {          // contrat : « je sais me fermer »
    // tokens permis (un token = un morceau de mot)
    private int budget = 2000;

    Session() {                                   // constructeur
        System.out.println("Session ouverte");    // on commence
    }                                             // fin de Session

    void demander(int tokens) {                   // une question au modèle d'IA
        if (tokens > budget) {                    // trop cher
            throw new IllegalStateException("budget dépassé");  // refuse
        }                                         // fin du if
        budget = budget - tokens;                 // retire du budget
        System.out.println("Reste : " + budget);  // confirme
    }                                             // fin de demander

    @Override                                     // je remplace la méthode héritée
    public void close() {                         // appelée automatiquement
        System.out.println("Session fermée");     // on range
    }                                             // fin de close
}                                                 // fin de la classe Session
