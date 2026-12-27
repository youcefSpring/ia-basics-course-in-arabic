//! capture=
import java.awt.BorderLayout;                             // cinq zones
import javax.swing.*;                                     // les composants

public class DispoBorder extends JFrame {                 // une fenêtre
    DispoBorder() {                                       // je la prépare
        // le titre ; cette disposition est déjà là par défaut
        super("BorderLayout");
        add(new JButton("NORTH"), BorderLayout.NORTH);    // en haut
        add(new JButton("SOUTH"), BorderLayout.SOUTH);    // en bas
        add(new JButton("WEST"), BorderLayout.WEST);      // à gauche
        add(new JButton("EAST"), BorderLayout.EAST);      // à droite
        add(new JButton("CENTER"), BorderLayout.CENTER);  // au milieu : prend la place libre
        setSize(320, 170);                                // la taille
        setDefaultCloseOperation(EXIT_ON_CLOSE);          // la croix arrête tout
    }                                                     // fin de DispoBorder

    public static void main(String[] args) {              // départ
        SwingUtilities.invokeLater(() -> new DispoBorder().setVisible(true));  // j'affiche
    }                                                     // fin de main
}                                                         // fin de la classe DispoBorder
