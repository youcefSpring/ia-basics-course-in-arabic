import java.io.*;                                         // tout java.io
import java.util.*;                                       // ArrayList, TreeMap

// un fichier de ventes -> des chiffres utiles
public class AnalyseVentes {
    public static void main(String[] args) throws IOException {  // je préviens
        ArrayList<Integer> montants = new ArrayList<>();  // toutes les ventes
        // catégorie -> total, trié par nom
        TreeMap<String, Integer> parCategorie = new TreeMap<>();
        try (BufferedReader f = new BufferedReader(new FileReader("ventes.csv"))) {  // j'ouvre
            String ligne = f.readLine();                  // première ligne
            while (ligne != null) {                       // jusqu'à la fin
                String[] m = ligne.split(";");            // "Mode;3500" -> "Mode" et "3500"
                int montant = Integer.parseInt(m[1]);     // texte -> entier
                montants.add(montant);                    // je garde la vente
                // ancien total + vente
                parCategorie.put(m[0], parCategorie.getOrDefault(m[0], 0) + montant);
                ligne = f.readLine();                     // ligne suivante
            }                                             // fin du while
        }                                                 // fin du try
        double somme = 0;                                 // le chiffre d'affaires
        for (int v : montants) {                          // chaque vente
            somme = somme + v;                            // j'ajoute
        }                                                 // fin du for
        double moyenne = somme / montants.size();         // le panier moyen
        double carres = 0;                                // somme des écarts au carré
        for (int v : montants) {                          // deuxième passage
            carres = carres + (v - moyenne) * (v - moyenne);  // l'écart, au carré
        }                                                 // fin du for
        // trois chiffres
        System.out.printf("Total %.0f, moyenne %.0f%n", somme, moyenne);  // deux chiffres
        System.out.println("Maximum " + Collections.max(montants));  // la plus grosse vente
        // la dispersion
        System.out.printf("Écart type : %.2f%n", Math.sqrt(carres / montants.size()));
        System.out.println(parCategorie);                 // les totaux
    }                                                     // fin de main
}                                                         // fin de la classe AnalyseVentes
