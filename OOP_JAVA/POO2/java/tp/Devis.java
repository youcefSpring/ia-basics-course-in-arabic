//! capture=texte:0:3,choix:1,clic:Express,clic:Calculer
import java.awt.*;                                        // les dispositions
import javax.swing.*;                                     // les composants

public class Devis extends JFrame {                       // une fenêtre
    private final JTextField poids = new JTextField();    // à lire plus tard
    // la liste
    private final JComboBox<String> ville = new JComboBox<>(new String[] { "Alger", "Oran" });
    private final JCheckBox express = new JCheckBox("Express");  // une option
    private final JLabel resultat = new JLabel(" ", JLabel.CENTER);  // la réponse

    Devis() {                                             // je la prépare
        super("Devis");                                   // le titre
        JPanel champs = new JPanel(new GridLayout(3, 2, 5, 5));  // 3 lignes, 2 colonnes
        champs.add(new JLabel("Poids (kg)"));             // ligne 1
        champs.add(poids);                                // ligne 1
        champs.add(new JLabel("Ville"));                  // ligne 2
        champs.add(ville);                                // ligne 2
        champs.add(express);                              // ligne 3
        JButton bouton = new JButton("Calculer");         // le bouton
        champs.add(bouton);                               // ligne 3
        bouton.addActionListener(e -> calculer());        // au clic : ma méthode
        add(champs, BorderLayout.CENTER);                 // au milieu
        add(resultat, BorderLayout.SOUTH);                // en bas
        setSize(320, 170);                                // la taille
        setDefaultCloseOperation(EXIT_ON_CLOSE);          // la croix arrête tout
    }                                                     // fin de Devis

    private void calculer() {                             // le travail
        try {                                             // la saisie peut être fausse
            int p = Integer.parseInt(poids.getText().trim());  // texte -> entier
            // selon la ville
            int prix = 50 * p + (ville.getSelectedItem().equals("Alger") ? 400 : 600);
            if (express.isSelected()) {                   // case cochée ?
                prix = prix + 300;                        // supplément
            }                                             // fin du if
            resultat.setText("Prix : " + prix + " DA");   // la réponse
        } catch (NumberFormatException e) {               // pas un nombre
            resultat.setText("Poids : tapez un nombre");  // une aide
        }                                                 // fin du catch
    }                                                     // fin de calculer

    public static void main(String[] args) {              // départ
        SwingUtilities.invokeLater(() -> new Devis().setVisible(true));  // j'affiche
    }                                                     // fin de main
}                                                         // fin de la classe Devis
