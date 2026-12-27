package boutique.stockage;                           // garder les données

import java.io.*;                                    // les flux
import java.util.ArrayList;                          // une liste
import java.util.List;                               // son contrat

// une ligne par vente : les données à analyser
public class JournalVentes {
    private final String fichier;                    // où écrire

    public JournalVentes(String fichier) {           // constructeur
        this.fichier = fichier;                      // le nom du fichier
    }                                                // fin de JournalVentes

    public void noter(String nom, int montant) throws IOException {  // après chaque vente
        // true : à la suite
        try (PrintWriter out = new PrintWriter(new FileWriter(fichier, true))) {
            out.println(nom + ";" + montant);        // exemple : Sac;10500
        }                                            // fin du try
    }                                                // fin de noter

    public List<String> lire() throws IOException {  // toutes les lignes
        List<String> lignes = new ArrayList<>();     // vide au départ
        if (new File(fichier).exists()) {            // absent au premier lancement
            // se ferme seul
            try (BufferedReader in = new BufferedReader(new FileReader(fichier))) {
                String ligne = in.readLine();        // première ligne
                while (ligne != null) {              // jusqu'à la fin
                    lignes.add(ligne);               // je garde
                    ligne = in.readLine();           // ligne suivante
                }                                    // fin du while
            }                                        // fin du try
        }                                            // fin du if
        return lignes;                               // la liste
    }                                                // fin de lire
}                                                    // fin de la classe JournalVentes
