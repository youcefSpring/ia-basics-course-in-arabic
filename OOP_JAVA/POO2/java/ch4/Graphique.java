//! fenetre=FenetreGraphique capture=
import java.awt.*;                                      // Graphics, Color
import javax.swing.*;                                   // les composants

public class Graphique extends JPanel {                 // un panneau que je dessine moi-même
    private final String[] noms = { "Maison", "Mode", "Tech" };  // les catégories
    private final int[] totaux = { 800, 8000, 4200 };   // les totaux du chapitre 3

    @Override                                           // je remplace la méthode héritée
    protected void paintComponent(Graphics g) {         // Java l'appelle quand il faut dessiner
        super.paintComponent(g);                        // d'abord le fond
        for (int i = 0; i < totaux.length; i++) {       // une barre par catégorie
            int hauteur = totaux[i] / 80;               // 80 DA = 1 pixel
            int x = 30 + 90 * i;                        // une barre tous les 90 pixels
            g.setColor(new Color(0x6b4a96));            // violet
            g.fillRect(x, 125 - hauteur, 50, hauteur);  // x, haut, largeur, hauteur
            g.setColor(Color.BLACK);                    // noir
            g.drawString(noms[i], x, 142);              // le nom, dessous
            g.drawString("" + totaux[i], x, 120 - hauteur);  // la valeur, dessus
        }                                               // fin du for
    }                                                   // fin de paintComponent

    public static void main(String[] args) {            // départ
        SwingUtilities.invokeLater(() -> new FenetreGraphique().setVisible(true));  // j'affiche
    }                                                   // fin de main
}                                                       // fin de la classe Graphique

class FenetreGraphique extends JFrame {                 // la fenêtre qui montre le panneau
    FenetreGraphique() {                                // je la prépare
        super("Ventes par catégorie (DA)");             // le titre
        add(new Graphique());                           // au centre
        setSize(310, 190);                              // la taille
        setDefaultCloseOperation(EXIT_ON_CLOSE);        // la croix arrête tout
    }                                                   // fin de FenetreGraphique
}                                                       // fin de la classe FenetreGraphique
