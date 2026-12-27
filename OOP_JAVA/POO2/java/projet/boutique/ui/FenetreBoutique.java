package boutique.ui;                                      // l'écran

import boutique.erreur.VenteException;                    // notre exception
import boutique.modele.*;                                 // les produits
import boutique.service.*;                                // les règles, l'analyse
import boutique.stockage.*;                               // les fichiers
import java.awt.*;                                        // les dispositions
import java.io.IOException;                               // l'erreur du disque
import javax.swing.*;                                     // les composants

public class FenetreBoutique extends JFrame {             // la fenêtre principale
    private final Magasin magasin;                        // elle ne calcule rien : elle demande
    private final JTextArea liste = new JTextArea();      // le stock affiché
    private final JComboBox<String> choix = new JComboBox<>();  // quel produit
    private final JTextField quantite = new JTextField("1", 4);  // combien
    private final JLabel message = new JLabel(" ", JLabel.CENTER);  // la réponse

    public FenetreBoutique() throws IOException {         // je la prépare
        super("Ma boutique");                             // le titre
        // lit le fichier
        magasin = new Magasin(new DepotFichier("stock.csv"), new JournalVentes("ventes.csv"));
        if (magasin.getProduits().isEmpty()) {            // premier lancement
            magasin.ajouter(new ProduitSimple("Sac", 3500, 4));  // un exemple
            magasin.ajouter(new ProduitSolde("Montre", 5000, 2));  // un autre
        }                                                 // fin du if
        for (Produit p : magasin.getProduits()) {         // remplit la liste
            choix.addItem(p.getNom());                    // un nom par ligne
        }                                                 // fin du for
        liste.setEditable(false);                         // lecture seule
        liste.setFont(new Font(Font.MONOSPACED, Font.PLAIN, 13));  // lettres de même largeur
        JButton vendre = new JButton("Vendre");           // le bouton
        vendre.addActionListener(e -> vendre());          // au clic : ma méthode
        JButton analyse = new JButton("Analyse");         // le deuxième bouton
        analyse.addActionListener(e -> analyser());       // au clic : les chiffres
        JPanel bas = new JPanel();                        // la ligne du bas
        bas.add(choix);                                   // le produit
        bas.add(quantite);                                // la quantité
        bas.add(vendre);                                  // l'action
        bas.add(analyse);                                 // les chiffres
        add(message, BorderLayout.NORTH);                 // en haut
        add(new JScrollPane(liste), BorderLayout.CENTER);  // au milieu
        add(bas, BorderLayout.SOUTH);                     // en bas
        afficher();                                       // le stock de départ
        setSize(460, 220);                                // la taille
        setDefaultCloseOperation(EXIT_ON_CLOSE);          // la croix arrête tout
    }                                                     // fin de FenetreBoutique

    private void afficher() {                             // redessine le stock
        // les titres
        liste.setText(String.format("%-10s %8s %6s%n", "Produit", "Prix", "Stock"));
        for (Produit p : magasin.getProduits()) {         // chaque produit
            // on prépare la ligne
            String nom = p.getNom();                      // le nom
            // une ligne
            liste.append(String.format("%-10s %8d %6d%n", nom, p.prixFinal(), p.getQuantite()));
        }                                                 // fin du for
    }                                                     // fin de afficher

    private void vendre() {                               // réponse au clic
        try {                                             // trois erreurs possibles
            int n = Integer.parseInt(quantite.getText().trim());  // texte -> entier
            // le magasin décide
            int total = magasin.vendre((String) choix.getSelectedItem(), n);
            message.setText("Vendu : " + total + " DA");  // succès
            afficher();                                   // le stock a changé
        } catch (NumberFormatException e) {               // pas un nombre
            message.setText("Quantité : tapez un nombre");  // aide 1
        } catch (VenteException e) {                      // refus du magasin
            message.setText(e.getMessage());              // aide 2
        } catch (IOException e) {                         // le disque
            message.setText("Le fichier ne s'enregistre pas");  // aide 3
        }                                                 // fin du catch
    }                                                     // fin de vendre

    private void analyser() {                             // réponse au deuxième clic
        try {                                             // le journal peut être illisible
            Analyse a = magasin.analyser();               // le magasin calcule
            // deux chiffres
            String chiffres = "Total " + a.getTotal() + " DA, moyen " + a.panierMoyen() + " DA";
            message.setText(chiffres + ", meilleur : " + a.meilleur());  // et le gagnant
        } catch (IOException e) {                         // le disque
            message.setText("Journal illisible");         // aide
        }                                                 // fin du catch
    }                                                     // fin de analyser

    public static void main(String[] args) {              // départ
        SwingUtilities.invokeLater(() -> {                // sur l'ouvrier de l'écran
            try {                                         // le fichier peut être illisible
                new FenetreBoutique().setVisible(true);   // j'affiche
            } catch (IOException e) {                     // on le dit dans une petite fenêtre
                // message
                JOptionPane.showMessageDialog(null, "Fichier illisible : " + e.getMessage());
            }                                             // fin du catch
        });                                               // fin de l'écouteur
    }                                                     // fin de main
}                                                         // fin de la classe FenetreBoutique
