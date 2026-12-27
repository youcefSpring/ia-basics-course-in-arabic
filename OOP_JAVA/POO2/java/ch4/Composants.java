//! capture=texte:0:Amine,choix:1
import java.awt.FlowLayout;                       // disposition en ligne
import javax.swing.*;                             // les composants

public class Composants extends JFrame {          // une fenêtre
    Composants() {                                // je la prépare
        super("Composants");                      // le titre
        setLayout(new FlowLayout());              // les composants à la suite
        add(new JLabel("Nom :"));                 // texte fixe
        add(new JTextField(10));                  // une ligne à remplir, 10 colonnes
        add(new JComboBox<>(new String[] { "Alger", "Oran", "Batna" }));  // liste de choix
        add(new JCheckBox("Cadeau", true));       // case à cocher, cochée
        JRadioButton maison = new JRadioButton("Domicile", true);  // choix 1, actif
        JRadioButton relais = new JRadioButton("Point relais");  // choix 2
        ButtonGroup groupe = new ButtonGroup();   // un seul choix à la fois
        groupe.add(maison);                       // dans le groupe
        groupe.add(relais);                       // dans le groupe
        add(maison);                              // dans la fenêtre
        add(relais);                              // dans la fenêtre
        add(new JButton("Commander"));            // un bouton
        // zone de texte, avec ascenseur
        add(new JScrollPane(new JTextArea("Une note...", 3, 22)));
        setSize(430, 190);                        // la taille
        setDefaultCloseOperation(EXIT_ON_CLOSE);  // la croix arrête tout
    }                                             // fin de Composants

    public static void main(String[] args) {      // départ
        SwingUtilities.invokeLater(() -> new Composants().setVisible(true));  // j'affiche
    }                                             // fin de main
}                                                 // fin de la classe Composants
