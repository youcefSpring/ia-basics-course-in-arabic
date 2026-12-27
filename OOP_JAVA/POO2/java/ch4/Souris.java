//! capture=souris:120:40
import java.awt.event.*;                              // MouseAdapter, MouseEvent
import javax.swing.*;                                 // les composants

public class Souris extends JFrame {                  // une fenêtre
    Souris() {                                        // je la prépare
        super("Cliquez dans la zone");                // le titre
        JLabel texte = new JLabel("...");             // la réponse
        JPanel zone = new JPanel();                   // une surface vide
        zone.add(texte);                              // le texte dedans
        // adaptateur : j'écris seulement ce qui m'intéresse
        zone.addMouseListener(new MouseAdapter() {
            @Override                                 // je remplace la méthode héritée
            public void mouseClicked(MouseEvent e) {  // un clic de souris
                texte.setText("x = " + e.getX() + ", y = " + e.getY());  // l'endroit du clic
            }                                         // fin de mouseClicked
        });                                           // fin de l'écouteur
        add(zone);                                    // au centre
        setSize(300, 110);                            // la taille
        setDefaultCloseOperation(EXIT_ON_CLOSE);      // la croix arrête tout
    }                                                 // fin de Souris

    public static void main(String[] args) {          // départ
        SwingUtilities.invokeLater(() -> new Souris().setVisible(true));  // j'affiche
    }                                                 // fin de main
}                                                     // fin de la classe Souris
