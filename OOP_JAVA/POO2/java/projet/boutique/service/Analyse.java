package boutique.service;                          // les calculs

import java.util.List;                             // une liste
import java.util.Map;                              // un dictionnaire
import java.util.TreeMap;                          // un dictionnaire trié

public class Analyse {                             // des ventes -> des chiffres utiles
    private int total = 0;                         // le chiffre d'affaires
    private int nombre = 0;                        // combien de ventes
    private final Map<String, Integer> parProduit = new TreeMap<>();  // produit -> total

    public Analyse(List<String> lignes) {          // les lignes du journal
        for (String l : lignes) {                  // chaque vente
            String[] m = l.split(";");             // nom et montant
            int montant = Integer.parseInt(m[1]);  // texte -> entier
            total = total + montant;               // j'ajoute
            nombre++;                              // une vente de plus
            // total du produit
            parProduit.put(m[0], parProduit.getOrDefault(m[0], 0) + montant);
        }                                          // fin du for
    }                                              // fin de Analyse

    public int getTotal() {                        // getter
        return total;                              // le chiffre d'affaires
    }                                              // fin de getTotal

    public double panierMoyen() {                  // total / nombre
        return nombre == 0 ? 0 : (double) total / nombre;  // jamais de division par zéro
    }                                              // fin de panierMoyen

    public String meilleur() {                     // le produit qui rapporte le plus
        String nom = "aucun";                      // rien au départ
        int max = 0;                               // rien au départ
        for (Map.Entry<String, Integer> e : parProduit.entrySet()) {  // chaque produit
            if (e.getValue() > max) {              // plus grand ?
                max = e.getValue();                // nouveau record
                nom = e.getKey();                  // et son nom
            }                                      // fin du if
        }                                          // fin du for
        return nom;                                // le gagnant
    }                                              // fin de meilleur
}                                                  // fin de la classe Analyse
