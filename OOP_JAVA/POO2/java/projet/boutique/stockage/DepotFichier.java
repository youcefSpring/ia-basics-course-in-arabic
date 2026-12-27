package boutique.stockage;                               // garder les données

import boutique.modele.*;                                // les produits
import java.io.*;                                        // les flux
import java.util.ArrayList;                              // une liste
import java.util.List;                                   // son contrat

// signe le contrat, avec un fichier texte
public class DepotFichier implements Depot {
    private final File fichier;                          // où écrire

    public DepotFichier(String nom) {                    // constructeur
        this.fichier = new File(nom);                    // le nom du fichier
    }                                                    // fin de DepotFichier

    @Override                                            // je remplace la méthode héritée
    public List<Produit> charger() throws IOException {  // je préviens
        List<Produit> produits = new ArrayList<>();      // vide au départ
        if (!fichier.exists()) {                         // premier lancement
            return produits;                             // rien à lire
        }                                                // fin du if
        // se ferme seul
        try (BufferedReader in = new BufferedReader(new FileReader(fichier))) {
            String ligne = in.readLine();                // première ligne
            while (ligne != null) {                      // jusqu'à la fin
                // une ligne fausse ne bloque pas les autres
                try {
                    produits.add(versProduit(ligne));    // une ligne -> un objet
                // ligne fausse
                } catch (IllegalArgumentException | ArrayIndexOutOfBoundsException e) {
                    System.err.println("Ligne ignorée : " + ligne);  // on le dit
                }                                        // fin du catch
                ligne = in.readLine();                   // ligne suivante
            }                                            // fin du while
        }                                                // fin du try
        return produits;                                 // la liste complète
    }                                                    // fin de charger

    private Produit versProduit(String ligne) {          // simple;Sac;3500;4 -> objet
        String[] m = ligne.split(";");                   // quatre morceaux
        int prix = Integer.parseInt(m[2]);               // texte -> entier
        int quantite = Integer.parseInt(m[3]);           // texte -> entier
        if (m[0].equals("solde")) {                      // quelle sorte ?
            return new ProduitSolde(m[1], prix, quantite);  // en solde
        }                                                // fin du if
        return new ProduitSimple(m[1], prix, quantite);  // normal
    }                                                    // fin de versProduit

    @Override                                            // je remplace la méthode héritée
    public void enregistrer(List<Produit> produits) throws IOException {  // je préviens
        try (PrintWriter out = new PrintWriter(new FileWriter(fichier))) {  // efface et réécrit
            for (Produit p : produits) {                 // chaque produit
                out.println(p.versLigne());              // une ligne
            }                                            // fin du for
        }                                                // fin du try
    }                                                    // fin de enregistrer
}                                                        // fin de la classe DepotFichier
