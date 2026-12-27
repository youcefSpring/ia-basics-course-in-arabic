//! capture=
import javax.swing.*;                                   // JFrame, JLabel...

public class PremiereFenetre extends JFrame {           // ma classe EST une fenêtre
    PremiereFenetre() {                                 // le constructeur prépare la fenêtre
        setTitle("Ma boutique");                        // le texte de la barre
        setSize(340, 150);                              // largeur, hauteur en pixels
        setLocationRelativeTo(null);                    // au milieu de l'écran
        setDefaultCloseOperation(EXIT_ON_CLOSE);        // la croix arrête le programme
        add(new JLabel("Bienvenue !", JLabel.CENTER));  // un texte, centré
    }                                                   // fin de PremiereFenetre

    public static void main(String[] args) {            // départ
        SwingUtilities.invokeLater(() -> new PremiereFenetre().setVisible(true));  // j'affiche
    }                                                   // fin de main
}                                                       // fin de la classe PremiereFenetre
