//! capture=
import java.awt.FlowLayout;                       // à la suite
import javax.swing.*;                             // les composants

public class DispoFlow extends JFrame {           // une fenêtre
    DispoFlow() {                                 // je la prépare
        super("FlowLayout");                      // le titre
        setLayout(new FlowLayout());              // comme les mots d'une phrase
        for (int i = 1; i <= 5; i++) {            // cinq fois
            add(new JButton("Bouton " + i));      // un bouton à la suite
        }                                         // fin du for
        // trop étroit pour 5 : le reste passe à la ligne
        setSize(320, 140);
        setDefaultCloseOperation(EXIT_ON_CLOSE);  // la croix arrête tout
    }                                             // fin de DispoFlow

    public static void main(String[] args) {      // départ
        SwingUtilities.invokeLater(() -> new DispoFlow().setVisible(true));  // j'affiche
    }                                             // fin de main
}                                                 // fin de la classe DispoFlow
