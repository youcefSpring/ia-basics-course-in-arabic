//! capture=clic:Bleu
import java.awt.*;                                   // Color, FlowLayout
import java.awt.event.*;                             // ActionListener
import javax.swing.*;                                // les composants

public class E41 extends JFrame {                    // changer la couleur du fond
    E41() {                                          // je prépare la fenêtre
        super("Thème de la boutique");               // le titre
        JPanel fond = new JPanel(new FlowLayout());  // la surface à colorer
        ActionListener commun = e -> {               // un seul écouteur pour trois boutons
            switch (e.getActionCommand()) {          // le texte du bouton cliqué
                case "Rose" -> fond.setBackground(Color.PINK);  // premier cas
                case "Bleu" -> fond.setBackground(new Color(0x9ec9f0));  // deuxième cas
                default -> fond.setBackground(Color.WHITE);  // tous les autres
            }                                        // fin du switch
        };                                           // fin de l'écouteur
        for (String nom : new String[] { "Rose", "Bleu", "Blanc" }) {  // trois noms
            JButton b = new JButton(nom);            // un bouton par nom
            b.addActionListener(commun);             // le même écouteur
            fond.add(b);                             // dans la surface
        }                                            // fin du for
        add(fond);                                   // au centre de la fenêtre
        setSize(320, 110);                           // la taille
        setDefaultCloseOperation(EXIT_ON_CLOSE);     // la croix arrête tout
    }                                                // fin de E41

    public static void main(String[] args) {         // départ
        SwingUtilities.invokeLater(() -> new E41().setVisible(true));  // j'affiche
    }                                                // fin de main
}                                                    // fin de la classe E41
