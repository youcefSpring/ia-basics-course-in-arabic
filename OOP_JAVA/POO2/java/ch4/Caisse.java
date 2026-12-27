//! capture=texte:0:1200,texte:1:3,clic:Calculer
import java.awt.*;                                        // les dispositions, Color
import javax.swing.*;                                     // les composants

public class Caisse extends JFrame {                      // une petite application complète
    private final JTextField prix = new JTextField();     // à lire plus tard
    private final JTextField quantite = new JTextField();  // à lire plus tard
    private final JLabel resultat = new JLabel(" ", JLabel.CENTER);  // à écrire plus tard

    Caisse() {                                            // je la prépare
        super("Caisse");                                  // le titre
        JPanel champs = new JPanel(new GridLayout(2, 2, 5, 5));  // une grille
        champs.add(new JLabel("Prix (DA)"));              // ligne 1
        champs.add(prix);                                 // ligne 1
        champs.add(new JLabel("Quantité"));               // ligne 2
        champs.add(quantite);                             // ligne 2
        JButton calculer = new JButton("Calculer");       // le bouton
        calculer.addActionListener(e -> calculer());      // au clic : ma méthode
        add(champs, BorderLayout.NORTH);                  // en haut
        JPanel milieu = new JPanel();                     // garde au bouton sa taille normale
        milieu.add(calculer);                             // le bouton dedans
        add(milieu, BorderLayout.CENTER);                 // au milieu
        add(resultat, BorderLayout.SOUTH);                // en bas
        setSize(320, 170);                                // la taille
        setDefaultCloseOperation(EXIT_ON_CLOSE);          // la croix arrête tout
    }                                                     // fin de Caisse

    private void calculer() {                             // le travail, séparé de la fenêtre
        try {                                             // le client peut taper n'importe quoi
            int p = Integer.parseInt(prix.getText().trim());  // texte -> entier
            int q = Integer.parseInt(quantite.getText().trim());  // texte -> entier
            resultat.setForeground(new Color(0x2e7d32));  // vert
            resultat.setText("Total : " + p * q + " DA");  // le résultat
        } catch (NumberFormatException e) {               // chapitre 2 !
            resultat.setForeground(Color.RED);            // rouge
            resultat.setText("Tapez deux nombres");       // une aide claire
        }                                                 // fin du catch
    }                                                     // fin de calculer

    public static void main(String[] args) {              // départ
        SwingUtilities.invokeLater(() -> new Caisse().setVisible(true));  // j'affiche
    }                                                     // fin de main
}                                                         // fin de la classe Caisse
