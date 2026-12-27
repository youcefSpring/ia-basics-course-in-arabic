import java.util.ArrayList;                             // une liste

public class Messages {                                 // le programme
    public static void main(String[] args) {            // départ
        ArrayList<Message> file = new ArrayList<>();    // la file d'attente
        file.add(new Sms("0550000001", "Colis prêt"));  // un SMS
        file.add(new Email("amine@exemple.dz", "Votre facture"));  // un e-mail
        for (Message m : file) {                        // chaque message
            m.envoyer();                                // chacun à sa façon
            if (m instanceof Urgent u) {                // a-t-il signé Urgent ?
                System.out.println("  niveau " + u.niveau());  // oui : son niveau
            }                                           // fin du if
        }                                               // fin du for
        Filtre court = new Filtre() {                   // une classe anonyme
            @Override                                   // je remplace la méthode héritée
            public boolean garder(Message m) {          // la méthode promise
                return m.texte.length() <= 10;          // 10 lettres au plus
            }                                           // fin de garder
        };                                              // fin de la classe sans nom
        for (Message m : file) {                        // deuxième passage
            System.out.println(m.texte + " -> " + court.garder(m));  // true ou false
        }                                               // fin du for
    }                                                   // fin de main
}                                                       // fin de la classe Messages

abstract class Message {                                // la base commune
    protected final String adresse;                     // à qui
    protected final String texte;                       // quoi

    Message(String adresse, String texte) {             // constructeur
        this.adresse = adresse;                         // remplit l'adresse
        this.texte = texte;                             // remplit le texte
    }                                                   // fin de Message

    abstract String moyen();                            // case vide : chaque fille répond

    void envoyer() {                                    // méthode commune
        System.out.println(moyen() + " à " + adresse + " : " + texte);  // utilise la case vide
    }                                                   // fin de envoyer
}                                                       // fin de la classe Message

interface Urgent {                                      // un contrat
    int niveau();                                       // 1 = très urgent
}                                                       // fin de l'interface Urgent

interface Filtre {                                      // un autre contrat
    boolean garder(Message m);                          // garde-t-on ce message ?
}                                                       // fin de l'interface Filtre

class Sms extends Message implements Urgent {           // une mère ET un contrat
    Sms(String adresse, String texte) {                 // constructeur
        super(adresse, texte);                          // la mère remplit
    }                                                   // fin de Sms

    @Override                                           // je remplace la méthode héritée
    String moyen() {                                    // remplit la case vide
        return "SMS";                                   // le mot affiché
    }                                                   // fin de moyen

    @Override                                           // je remplace la méthode héritée
    public int niveau() {                               // tient la promesse
        return 1;                                       // très urgent
    }                                                   // fin de niveau
}                                                       // fin de la classe Sms

class Email extends Message {                           // une mère seulement
    Email(String adresse, String texte) {               // constructeur
        super(adresse, texte);                          // la mère remplit
    }                                                   // fin de Email

    @Override                                           // je remplace la méthode héritée
    String moyen() {                                    // remplit la case vide
        return "E-mail";                                // le mot affiché
    }                                                   // fin de moyen
}                                                       // fin de la classe Email
