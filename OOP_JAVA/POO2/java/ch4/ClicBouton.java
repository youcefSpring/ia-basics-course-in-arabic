//! capture=clic:Acheter,clic:Acheter,clic:Acheter
import java.awt.FlowLayout;                               // à la suite
import java.awt.event.*;                                  // ActionListener, ActionEvent
import javax.swing.*;                                     // les composants

public class ClicBouton extends JFrame {                  // une fenêtre
    private int nombre = 0;                               // articles dans le panier
    private final JLabel texte = new JLabel("Panier : 0");  // à modifier plus tard : attribut

    ClicBouton() {                                        // je la prépare
        super("Panier");                                  // le titre
        setLayout(new FlowLayout());                      // à la suite
        JButton b = new JButton("Acheter");               // la source de l'événement
        // j'inscris un écouteur : classe anonyme
        b.addActionListener(new ActionListener() {
            @Override                                     // je remplace la méthode héritée
            public void actionPerformed(ActionEvent e) {  // appelée par Java à CHAQUE clic
                nombre++;                                 // un de plus
                texte.setText("Panier : " + nombre);      // je mets l'écran à jour
            }                                             // fin de actionPerformed
        });                                               // fin de l'écouteur
        add(b);                                           // le bouton
        add(texte);                                       // le texte
        setSize(300, 100);                                // la taille
        setDefaultCloseOperation(EXIT_ON_CLOSE);          // la croix arrête tout
    }                                                     // fin de ClicBouton

    public static void main(String[] args) {              // départ
        SwingUtilities.invokeLater(() -> new ClicBouton().setVisible(true));  // j'affiche
    }                                                     // fin de main
}                                                         // fin de la classe ClicBouton
