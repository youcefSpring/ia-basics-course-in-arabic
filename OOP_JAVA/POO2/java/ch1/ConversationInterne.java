import java.util.ArrayList;                             // une liste

public class ConversationInterne {                      // le programme
    public static void main(String[] args) {            // départ
        Conversation c = new Conversation("Amine");     // une discussion
        c.ajouter("client", "Le casque est là ?");      // un message
        c.ajouter("assistant", "Oui, il en reste 2.");  // un autre
        c.afficher();                                   // montre tout
    }                                                   // fin de main
}                                                       // fin de la classe 

class Conversation {                                    // la classe externe
    private String client;                              // privé, mais visible par Message
    private ArrayList<Message> messages = new ArrayList<>();  // la mémoire de la discussion

    Conversation(String client) {                       // constructeur
        this.client = client;                           // remplit le client
    }                                                   // fin de Conversation

    void ajouter(String auteur, String texte) {         // un message de plus
        messages.add(new Message(auteur, texte));       // crée un objet interne
    }                                                   // fin de ajouter

    void afficher() {                                   // montre la discussion
        for (Message m : messages) {                    // chaque message
            m.afficher();                               // s'affiche lui-même
        }                                               // fin du for
    }                                                   // fin de afficher

    // classe INTERNE : cachée dans Conversation
    private class Message {
        String auteur;                                  // client ou assistant
        String texte;                                   // ce qui est dit

        Message(String auteur, String texte) {          // constructeur
            this.auteur = auteur;                       // remplit l'auteur
            this.texte = texte;                         // remplit le texte
        }                                               // fin de Message

        // utilise client, privé, de la conversation autour
        void afficher() {
            System.out.println("[" + client + "] " + auteur + " : " + texte);  // une ligne
        }                                               // fin de afficher
    }                                                   // fin de la classe Message
}                                                       // fin de la classe Conversation
