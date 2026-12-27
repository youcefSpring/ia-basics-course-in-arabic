import java.util.List;                              // une liste

public class AgentPrudent {                         // le programme
    public static void main(String[] args) {        // départ
        // le plan de l'agent
        List<String> plan = List.of("stock", "meteo", "livraison", "rembourser", "stock");
        for (String outil : plan) {                 // étape par étape
            try {                                   // le filet est DANS la boucle
                System.out.println(outil + " : " + utiliser(outil));  // peut casser
            } catch (OutilInconnuException e) {     // petite erreur
                System.out.println(outil + " : ignoré, " + e.getMessage());  // on continue
            } catch (ActionInterditeException e) {  // erreur grave
                System.out.println(outil + " : STOP, " + e.getMessage());  // j'explique
                break;                              // l'agent s'arrête
            }                                       // fin du catch
        }                                           // fin du for
    }                                               // fin de main

    // je préviens : deux erreurs possibles
    static String utiliser(String nom) throws OutilInconnuException, ActionInterditeException {
        return switch (nom) {                       // quel outil ?
            case "stock" -> "il reste 4 sacs";      // sans danger
            case "livraison" -> "700 DA";           // sans danger
            // argent !
            case "rembourser" -> throw new ActionInterditeException("un humain doit valider");
            default -> throw new OutilInconnuException("cet outil n'existe pas");  // inventé
        };                                          // fin du return
    }                                               // fin de utiliser
}                                                   // fin de la classe AgentPrudent

class OutilInconnuException extends Exception {     // petite erreur
    OutilInconnuException(String message) {         // constructeur
        super(message);                             // rangé par la mère
    }                                               // fin de OutilInconnuException
}                                                   // fin de la classe 

class ActionInterditeException extends Exception {  // erreur grave
    ActionInterditeException(String message) {      // constructeur
        super(message);                             // rangé par la mère
    }                                               // fin de ActionInterditeException
}                                                   // fin de la classe 
