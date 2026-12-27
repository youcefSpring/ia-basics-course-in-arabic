//! capture=
import java.awt.GridLayout;                       // un tableau de cases égales
import javax.swing.*;                             // les composants

public class DispoGrid extends JFrame {           // une fenêtre
    DispoGrid() {                                 // je la prépare
        super("GridLayout");                      // le titre
        // 2 lignes, 3 colonnes, 5 pixels entre les cases
        setLayout(new GridLayout(2, 3, 5, 5));
        for (int i = 1; i <= 6; i++) {            // six cases
            add(new JButton("" + i));             // remplies de gauche à droite
        }                                         // fin du for
        setSize(320, 140);                        // la taille
        setDefaultCloseOperation(EXIT_ON_CLOSE);  // la croix arrête tout
    }                                             // fin de DispoGrid

    public static void main(String[] args) {      // départ
        SwingUtilities.invokeLater(() -> new DispoGrid().setVisible(true));  // j'affiche
    }                                             // fin de main
}                                                 // fin de la classe DispoGrid
