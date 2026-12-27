//! capture=texte:0:abc,clic:Prévoir
import java.awt.FlowLayout;                         // à la suite
import javax.swing.*;                               // les composants

public class E42 extends JFrame {                   // prévoir les ventes d'une semaine
    E42() {                                         // je prépare la fenêtre
        super("Prévision");                         // le titre
        setLayout(new FlowLayout());                // à la suite
        JTextField semaine = new JTextField(6);     // la saisie
        JLabel reponse = new JLabel("? ventes");    // le résultat
        JButton b = new JButton("Prévoir");         // le bouton
        b.addActionListener(e -> {                  // au clic
            try {                                   // la saisie peut être fausse
                double d = Double.parseDouble(semaine.getText());  // texte -> réel
                reponse.setText((8 + 3.5 * d) + " ventes");  // la droite du chapitre 1
            } catch (NumberFormatException ex) {    // pas un nombre
                reponse.setText("Nombre attendu");  // j'aide
            }                                       // fin du catch
        });                                         // fin de l'écouteur
        add(new JLabel("Semaine :"));               // l'étiquette
        add(semaine);                               // la saisie
        add(b);                                     // le bouton
        add(reponse);                               // la réponse
        setSize(420, 90);                           // la taille
        setDefaultCloseOperation(EXIT_ON_CLOSE);    // la croix arrête tout
    }                                               // fin de E42

    public static void main(String[] args) {        // départ
        SwingUtilities.invokeLater(() -> new E42().setVisible(true));  // j'affiche
    }                                               // fin de main
}                                                   // fin de la classe E42
