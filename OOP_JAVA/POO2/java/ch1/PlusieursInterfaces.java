public class PlusieursInterfaces {                        // le programme
    public static void main(String[] args) {              // départ
        AssistantVocal a = new AssistantVocal("Vocal");   // un objet
        a.ecouter("Où est mon colis ?");                  // savoir-faire 1
        a.parler("Il arrive demain.");                    // savoir-faire 2
        // le même objet, vu seulement comme « sait parler »
        SaitParler p = a;
        p.parler("Autre chose ?");                        // permis
        System.out.println(a instanceof SaitEcouter);     // a-t-il signé ce contrat ?
    }                                                     // fin de main
}                                                         // fin de la classe 

interface SaitEcouter {                                   // premier contrat
    void ecouter(String phrase);                          // une seule promesse
}                                                         // fin de l'interface SaitEcouter

interface SaitParler {                                    // deuxième contrat
    void parler(String phrase);                           // une seule promesse
}                                                         // fin de l'interface SaitParler

class Assistant {                                         // la classe mère
    protected final String nom;                           // visible par les filles

    Assistant(String nom) {                               // constructeur
        this.nom = nom;                                   // remplit le nom
    }                                                     // fin de Assistant
}                                                         // fin de la classe Assistant

// 1 mère, 2 contrats
class AssistantVocal extends Assistant implements SaitEcouter, SaitParler {
    AssistantVocal(String nom) {                          // constructeur
        super(nom);                                       // passe le nom à la mère
    }                                                     // fin de AssistantVocal

    @Override                                             // je remplace la méthode héritée
    public void ecouter(String phrase) {                  // promesse du contrat 1
        System.out.println(nom + " entend : " + phrase);  // nom vient de la mère
    }                                                     // fin de ecouter

    @Override                                             // je remplace la méthode héritée
    public void parler(String phrase) {                   // promesse du contrat 2
        System.out.println(nom + " dit : " + phrase);     // affiche la réponse
    }                                                     // fin de parler
}                                                         // fin de la classe AssistantVocal
