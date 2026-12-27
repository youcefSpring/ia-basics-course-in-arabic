//! capture=clic:+,clic:+,clic:+,clic:-
import java.awt.FlowLayout;                          // à la suite
import java.awt.event.*;                             // ActionListener, ActionEvent
import javax.swing.*;                                // les composants

// la fenêtre écoute elle-même
public class EcouteurPartage extends JFrame implements ActionListener {
    private final JButton plus = new JButton("+");   // attributs : comparés plus bas
    private final JButton moins = new JButton("-");  // second bouton
    private final JLabel texte = new JLabel("0");    // le nombre affiché
    private int n = 0;                               // la valeur

    EcouteurPartage() {                              // je la prépare
        super("Quantité");                           // le titre
        setLayout(new FlowLayout());                 // à la suite
        plus.addActionListener(this);                // this : l'écouteur, c'est moi
        moins.addActionListener(this);               // le MÊME écouteur pour les deux
        add(moins);                                  // à gauche
        add(texte);                                  // au milieu
        add(plus);                                   // à droite
        setSize(300, 90);                            // la taille
        setDefaultCloseOperation(EXIT_ON_CLOSE);     // la croix arrête tout
    }                                                // fin de EcouteurPartage

    @Override                                        // je remplace la méthode héritée
    public void actionPerformed(ActionEvent e) {     // un clic, mais sur quel bouton ?
        if (e.getSource() == plus) {                 // getSource : l'objet cliqué
            n++;                                     // +1
        } else if (n > 0) {                          // c'est moins, et on ne descend pas sous 0
            n--;                                     // -1
        }                                            // fin du else
        texte.setText("" + n);                       // je mets l'écran à jour
    }                                                // fin de actionPerformed

    public static void main(String[] args) {         // départ
        SwingUtilities.invokeLater(() -> new EcouteurPartage().setVisible(true));  // j'affiche
    }                                                // fin de main
}                                                    // fin de la classe EcouteurPartage
