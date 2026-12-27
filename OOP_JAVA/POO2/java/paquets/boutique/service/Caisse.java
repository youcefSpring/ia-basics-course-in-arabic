package boutique.service;                     // un autre dossier

import boutique.modele.Produit;               // je vais chercher Produit dans son paquet
import java.util.List;                        // et List dans java.util

public class Caisse {                         // public : utilisée par app
    public int total(List<Produit> panier) {  // additionne les prix
        int somme = 0;                        // au départ
        for (Produit p : panier) {            // chaque produit
            somme = somme + p.getPrix();      // getPrix est public : permis
        }                                     // fin du for
        return somme;                         // le résultat
    }                                         // fin de total
}                                             // fin de la classe Caisse
