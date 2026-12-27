public class Paiements {                              // le programme
    public static void main(String[] args) {          // départ
        payer(new CarteEdahabia(), 2500);             // un objet qui sait payer
        payer(new Especes(), 2500);                   // un autre, très différent
    }                                                 // fin de main

    static void payer(Paiement moyen, int montant) {  // accepte TOUT objet Paiement
        // sans savoir lequel
        System.out.println(moyen.nom() + " : " + moyen.total(montant) + " DA");
    }                                                 // fin de payer
}                                                     // fin de la classe Paiements

// un contrat : la liste de ce qu'il faut savoir faire
interface Paiement {
    String nom();                                     // promesse 1 : donner son nom

    int frais(int montant);                           // promesse 2 : donner les frais

    default int total(int montant) {                  // default : méthode déjà écrite, offerte
        return montant + frais(montant);              // utilise la promesse 2
    }                                                 // fin de total
}                                                     // fin de l'interface Paiement

class CarteEdahabia implements Paiement {             // je signe le contrat
    @Override                                         // je remplace la méthode héritée
    public String nom() {                             // public est obligatoire ici
        return "Carte Edahabia";                      // promesse 1 tenue
    }                                                 // fin de nom

    @Override                                         // je remplace la méthode héritée
    public int frais(int montant) {                   // promesse 2
        return 0;                                     // pas de frais dans notre exemple
    }                                                 // fin de frais
}                                                     // fin de la classe CarteEdahabia

class Especes implements Paiement {                   // un autre signataire
    @Override                                         // je remplace la méthode héritée
    public String nom() {                             // promesse 1
        return "Espèces à la livraison";              // son nom
    }                                                 // fin de nom

    @Override                                         // je remplace la méthode héritée
    public int frais(int montant) {                   // promesse 2
        return montant * 2 / 100;                     // 2 % : le livreur transporte l'argent
    }                                                 // fin de frais
}                                                     // fin de la classe Especes
