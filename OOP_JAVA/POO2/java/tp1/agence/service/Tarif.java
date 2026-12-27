package agence.service;                  // un autre dossier

import agence.modele.Colis;              // je vais chercher Colis

public class Tarif {                     // le calcul du prix
    public int prix(Colis c) {           // 400 DA + 50 DA par kilo
        return 400 + 50 * c.getPoids();  // le getter est public : permis
    }                                    // fin de prix
}                                        // fin de la classe Tarif
