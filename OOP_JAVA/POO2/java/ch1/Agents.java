public class Agents {                           // le programme
    public static void main(String[] args) {    // départ
        // deux agents différents dans un même tableau
        Agent[] equipe = { new AgentStock("Stock"), new AgentLivraison("Livraison") };
        for (Agent a : equipe) {                // pour chaque agent
            a.discuter("Mon sac ?");            // la même question pour tous
        }                                       // fin du for
    }                                           // fin de main
}                                               // fin de la classe Agents

abstract class Agent {                          // abstract : on ne peut pas faire new Agent()
    protected String nom;                       // un attribut normal

    Agent(String nom) {                         // un constructeur, pour les filles
        this.nom = nom;                         // remplit le nom
    }                                           // fin de Agent

    abstract String repondre(String question);  // pas de corps : chaque fille DOIT l'écrire

    void discuter(String question) {            // méthode normale, avec un corps
        System.out.println(nom + " > " + repondre(question));  // utilise repondre() de la fille
    }                                           // fin de discuter
}                                               // fin de la classe Agent

class AgentStock extends Agent {                // une fille concrète
    AgentStock(String nom) {                    // son constructeur
        super(nom);                             // passe le nom à la mère
    }                                           // fin de AgentStock

    @Override                                   // je remplace la méthode héritée
    String repondre(String question) {          // la méthode promise
        return "il en reste 4";                 // il connaît le stock
    }                                           // fin de repondre
}                                               // fin de la classe AgentStock

class AgentLivraison extends Agent {            // une autre fille
    AgentLivraison(String nom) {                // son constructeur
        super(nom);                             // passe le nom à la mère
    }                                           // fin de AgentLivraison

    @Override                                   // je remplace la méthode héritée
    String repondre(String question) {          // la méthode promise
        return "en 2 jours";                    // il connaît les délais
    }                                           // fin de repondre
}                                               // fin de la classe AgentLivraison
