package agence.app;                           // le dossier du démarrage

import agence.modele.Colis;                   // vient de modele
import agence.service.Tarif;                  // vient de service

public class Depart {                         // la classe à lancer
    public static void main(String[] args) {  // départ
        Colis c = new Colis("Sétif", 3);      // un colis de 3 kg
        int prix = new Tarif().prix(c);       // 400 + 50 x 3
        System.out.println(c.getVille() + " : " + prix + " DA");  // le résultat
    }                                         // fin de main
}                                             // fin de la classe Depart
