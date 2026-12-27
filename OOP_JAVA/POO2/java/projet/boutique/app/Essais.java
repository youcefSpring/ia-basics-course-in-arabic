package boutique.app;                                    // le démarrage

import boutique.erreur.VenteException;                   // notre exception
import boutique.modele.*;                                // les produits
import boutique.service.*;                               // les règles, l'analyse
import boutique.stockage.*;                              // les fichiers
import java.io.File;                                     // pour effacer
import java.io.IOException;                              // l'erreur du disque

public class Essais {                                    // vérifie tout, sans fenêtre
    public static void main(String[] args) throws IOException {  // départ
        new File("essai.csv").delete();                  // on repart de zéro
        new File("essai_ventes.csv").delete();           // pareil pour le journal
        JournalVentes journal = new JournalVentes("essai_ventes.csv");  // les ventes
        Magasin m = new Magasin(new DepotFichier("essai.csv"), journal);  // un magasin vide
        m.ajouter(new ProduitSimple("Sac", 3500, 4));    // 4 sacs
        m.ajouter(new ProduitSolde("Montre", 5000, 2));  // 2 montres en solde
        essayer(m, "Sac", 3);                            // possible
        essayer(m, "Montre", 1);                         // possible, avec remise
        essayer(m, "Sac", 2);                            // il en reste 1
        essayer(m, "Vélo", 1);                           // n'existe pas
        essayer(m, "Sac", -1);                           // absurde
        Analyse a = m.analyser();                        // la partie data science
        // deux chiffres
        System.out.println("Total " + a.getTotal() + ", panier moyen " + a.panierMoyen());
        System.out.println("Meilleur produit : " + a.meilleur());  // le gagnant
        Assistant assistant = new Assistant(m);          // l'agent de la boutique
        // il cherche dans le stock
        System.out.println(assistant.repondre("Il reste un sac ?"));
        System.out.println(assistant.repondre("Combien de ventes ?"));  // il lit le journal
        System.out.println(assistant.repondre("Bonjour"));  // il explique
        // comme après un redémarrage
        Magasin relu = new Magasin(new DepotFichier("essai.csv"), journal);
        for (Produit p : relu.getProduits()) {           // le stock relu
            System.out.println("Relu : " + p.versLigne());  // doit être à jour
        }                                                // fin du for
    }                                                    // fin de main

    private static void essayer(Magasin m, String nom, int n) throws IOException {  // une vente
        try {                                            // peut être refusée
            System.out.println(n + " x " + nom + " = " + m.vendre(nom, n) + " DA");  // acceptée
        } catch (VenteException e) {                     // refusée
            System.out.println(n + " x " + nom + " : " + e.getMessage());  // pourquoi
        }                                                // fin du catch
    }                                                    // fin de essayer
}                                                        // fin de la classe Essais
