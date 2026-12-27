//! montre=journal.txt
import java.io.IOException;                           // problème de disque
import java.nio.file.*;                               // Path, Files, StandardOpenOption
import java.util.*;                                   // List, Map

public class AgentBoutique {                          // le programme
    public static void main(String[] args) {          // départ
        Map<String, Integer> stock = Map.of("Sac", 4, "Casque", 0);  // les données
        Outil chercher = nom -> {                     // outil 1 : le stock
            if (!stock.containsKey(nom)) {            // produit absent du catalogue
                throw new OutilException("produit inconnu : " + nom);  // je refuse
            }                                         // fin du if
            return stock.get(nom) + " en stock";      // la réponse
        };                                            // fin de la lambda
        // outil 2 : le tarif
        Outil livrer = ville -> ville.equals("Alger") ? "400 DA" : "700 DA";
        // la boîte à outils
        Map<String, Outil> outils = Map.of("stock", chercher, "livraison", livrer);
        Agent agent = new Agent(outils, Path.of("journal.txt"));  // l'agent
        // cinq questions
        List<String> questions = List.of("stock Sac", "livraison Oran", "stock Vélo",
                "danser", "merci bien");              // un outil absent, une politesse
        for (String q : questions) {                  // une par une
            System.out.println(q + " -> " + agent.repondre(q));  // question et réponse
        }                                             // fin du for
    }                                                 // fin de main
}                                                     // fin de la classe AgentBoutique

interface Outil {                                     // contrat d'un outil
    String utiliser(String demande) throws OutilException;  // il peut refuser
}                                                     // fin de l'interface Outil

class OutilException extends Exception {              // l'erreur d'un outil
    OutilException(String message) {                  // constructeur
        super(message);                               // rangé par la mère
    }                                                 // fin de OutilException
}                                                     // fin de la classe OutilException

sealed interface Decision permits Appeler, Dire { }   // deux décisions possibles

record Appeler(String outil, String demande) implements Decision { }  // utiliser un outil

record Dire(String texte) implements Decision { }     // parler

class Agent {                                         // il décide, agit et se souvient
    private final Map<String, Outil> outils;          // sa boîte à outils
    private final Path journal;                       // sa mémoire

    Agent(Map<String, Outil> outils, Path journal) {  // constructeur
        this.outils = outils;                         // garde les outils
        this.journal = journal;                       // garde le chemin
    }                                                 // fin de Agent

    private Decision choisir(String question) {       // le cerveau simulé
        String[] mots = question.split(" ");          // coupe aux espaces
        if (question.startsWith("merci")) {           // politesse
            return new Dire("Avec plaisir !");        // il parle
        }                                             // fin du if
        return new Appeler(mots[0], mots.length > 1 ? mots[1] : "");  // premier mot : l'outil
    }                                                 // fin de choisir

    String repondre(String question) {                // une question -> une réponse
        String reponse;                               // remplie plus bas
        try {                                         // un outil peut casser
            reponse = switch (choisir(question)) {    // quelle décision ?
                case Dire d -> d.texte();             // il parle
                case Appeler a -> appeler(a);         // il agit
            };                                        // fin du switch
        } catch (OutilException e) {                  // l'outil a refusé
            reponse = "Désolé, " + e.getMessage();    // réponse polie, pas de plantage
        }                                             // fin du catch
        noter(question + ";" + reponse);              // il se souvient
        return reponse;                               // la réponse finale
    }                                                 // fin de repondre

    private String appeler(Appeler a) throws OutilException {  // utilise un outil
        Outil outil = outils.get(a.outil());          // cherche par le nom
        if (outil == null) {                          // pas dans la boîte
            throw new OutilException("je n'ai pas l'outil " + a.outil());  // je refuse
        }                                             // fin du if
        return outil.utiliser(a.demande());           // le travail
    }                                                 // fin de appeler

    private void noter(String ligne) {                // une ligne dans le journal
        try {                                         // le disque peut refuser
            Files.writeString(journal, ligne + "\n",  // une ligne
                    // crée ou ajoute à la fin
                    StandardOpenOption.CREATE, StandardOpenOption.APPEND);
        } catch (IOException e) {                     // journal impossible
            // on continue quand même
            System.out.println("Journal impossible : " + e.getMessage());
        }                                             // fin du catch
    }                                                 // fin de noter
}                                                     // fin de la classe Agent
