//! capture=texte:0:Sac,texte:1:3500
import java.awt.*;                                // les dispositions
import javax.swing.*;                             // les composants

public class PanneauxImbriques extends JFrame {   // une fenêtre
    PanneauxImbriques() {                         // je la prépare
        super("Nouveau produit");                 // le titre
        JPanel champs = new JPanel(new GridLayout(2, 2, 5, 5));  // panneau 1 : une grille
        champs.add(new JLabel("Nom"));            // ligne 1, colonne 1
        champs.add(new JTextField());             // ligne 1, colonne 2
        champs.add(new JLabel("Prix"));           // ligne 2, colonne 1
        champs.add(new JTextField());             // ligne 2, colonne 2
        JPanel boutons = new JPanel(new FlowLayout(FlowLayout.RIGHT));  // panneau 2 : à droite
        boutons.add(new JButton("Annuler"));      // premier bouton
        boutons.add(new JButton("Enregistrer"));  // second bouton
        add(champs, BorderLayout.CENTER);         // panneau 1 au milieu
        add(boutons, BorderLayout.SOUTH);         // panneau 2 en bas
        setSize(330, 150);                        // la taille
        setDefaultCloseOperation(EXIT_ON_CLOSE);  // la croix arrête tout
    }                                             // fin de PanneauxImbriques

    public static void main(String[] args) {      // départ
        // j'affiche
        SwingUtilities.invokeLater(() -> new PanneauxImbriques().setVisible(true));
    }                                             // fin de main
}                                                 // fin de la classe PanneauxImbriques
