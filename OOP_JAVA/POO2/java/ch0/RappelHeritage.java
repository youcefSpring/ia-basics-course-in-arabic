import java.util.ArrayList;                               // une liste qui grandit

public class RappelHeritage {                             // le programme
    public static void main(String[] args) {              // départ
        ArrayList<Assistant> equipe = new ArrayList<>();  // une liste d'assistants
        equipe.add(new Assistant("Accueil"));             // un assistant simple
        equipe.add(new AssistantVendeur("Vendeur", "Sac"));  // un vendeur EST un assistant
        for (Assistant a : equipe) {                      // pour chaque assistant
            System.out.println(a.repondre());             // chacun répond à sa façon
        }                                                 // fin du for
    }                                                     // fin de main
}                                                         // fin de la classe RappelHeritage

class Assistant {                                         // la classe mère
    // protected : visible aussi par les filles
    protected String nom;

    Assistant(String nom) {                               // constructeur
        this.nom = nom;                                   // remplit le nom
    }                                                     // fin de Assistant

    String repondre() {                                   // la réponse de base
        return nom + " : bonjour !";                      // exemple : Accueil : bonjour !
    }                                                     // fin de repondre
}                                                         // fin de la classe Assistant

class AssistantVendeur extends Assistant {                // la classe fille
    private String conseil;                               // ce qu'elle ajoute

    AssistantVendeur(String nom, String conseil) {        // constructeur de la fille
        super(nom);                                       // appelle d'abord celui de la mère
        this.conseil = conseil;                           // puis remplit la suite
    }                                                     // fin de AssistantVendeur

    @Override                                             // je remplace la méthode héritée
    String repondre() {                                   // même nom, autre réponse
        return super.repondre() + " Je conseille : " + conseil;  // la mère + le conseil
    }                                                     // fin de repondre
}                                                         // fin de la classe AssistantVendeur
