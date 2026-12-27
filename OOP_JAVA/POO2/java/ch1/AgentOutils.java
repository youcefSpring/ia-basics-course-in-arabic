import java.util.Map;                                    // nom -> outil

public class AgentOutils {                               // le programme
    public static void main(String[] args) {             // départ
        Outil stock = produit -> "il reste 4 " + produit;  // un outil, écrit en lambda
        Outil livraison = ville -> "700 DA pour " + ville;  // un autre outil
        // la boîte à outils
        Map<String, Outil> outils = Map.of("stock", stock, "livraison", livraison);
        Agent agent = new Agent(new CerveauSimule(), outils);  // un cerveau et des outils
        System.out.println(agent.repondre("Il reste des sacs ?"));  // question 1
        System.out.println(agent.repondre("Combien pour livrer à Oran ?"));  // question 2
        System.out.println(agent.repondre("Bonjour"));   // question 3
    }                                                    // fin de main
}                                                        // fin de la classe AgentOutils

// contrat : « je sais faire un travail »
interface Outil {
    String utiliser(String demande);                     // une seule méthode : lambda permise
}                                                        // fin de l'interface Outil

interface Cerveau {                                      // contrat : « je sais décider »
    Decision choisir(String question);                   // que faire ?
}                                                        // fin de l'interface Cerveau

// sealed : deux décisions, pas une de plus
sealed interface Decision permits Appeler, Dire { }

record Appeler(String outil, String demande) implements Decision { }  // « utilise cet outil »

record Dire(String texte) implements Decision { }        // « réponds directement »

// il imite un modèle d'IA avec des règles
class CerveauSimule implements Cerveau {
    @Override                                            // je remplace la méthode héritée
    public Decision choisir(String question) {           // la promesse
        if (question.contains("reste")) {                // on parle du stock
            return new Appeler("stock", "sacs");         // il choisit l'outil stock
        }                                                // fin du if
        if (question.contains("livrer")) {               // on parle de livraison
            return new Appeler("livraison", "Oran");     // il choisit l'outil livraison
        }                                                // fin du if
        return new Dire("Bonjour ! Que cherchez-vous ?");  // sinon, il parle
    }                                                    // fin de choisir
}                                                        // fin de la classe CerveauSimule

class Agent {                                            // cerveau + outils
    private final Cerveau cerveau;                       // qui décide
    private final Map<String, Outil> outils;             // qui travaille

    Agent(Cerveau cerveau, Map<String, Outil> outils) {  // constructeur
        this.cerveau = cerveau;                          // garde le cerveau
        this.outils = outils;                            // garde les outils
    }                                                    // fin de Agent

    String repondre(String question) {                   // une question -> une réponse
        return switch (cerveau.choisir(question)) {      // quelle sorte de décision ?
            case Dire d -> d.texte();                    // il parle : on rend son texte
            // il veut un outil : on le trouve par son nom, on l'utilise
            case Appeler a -> a.outil() + " : " + outils.get(a.outil()).utiliser(a.demande());
        // les deux cas suffisent : pas de default
        };
    }                                                    // fin de repondre
}                                                        // fin de la classe Agent
