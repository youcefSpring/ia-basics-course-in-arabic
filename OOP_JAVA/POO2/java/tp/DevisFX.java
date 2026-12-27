//! capture=texte:0:3,choix:1,clic:Express,clic:Calculer
import javafx.application.Application;                    // la base
import javafx.geometry.Insets;                            // les marges
import javafx.scene.Scene;                                // le contenu
import javafx.scene.control.*;                            // les composants
import javafx.scene.layout.GridPane;                      // lignes et colonnes
import javafx.stage.Stage;                                // la fenêtre

public class DevisFX extends Application {                // la même fenêtre, en JavaFX
    private final TextField poids = new TextField();      // à lire plus tard
    private final ComboBox<String> ville = new ComboBox<>();  // la liste
    private final CheckBox express = new CheckBox("Express");  // une option
    private final Label resultat = new Label();           // la réponse

    @Override                                             // je remplace la méthode héritée
    public void start(Stage fenetre) {                    // le départ
        ville.getItems().addAll("Alger", "Oran");         // les choix
        ville.setValue("Alger");                          // le choix de départ
        Button bouton = new Button("Calculer");           // le bouton
        bouton.setOnAction(e -> calculer());              // au clic : ma méthode
        GridPane g = new GridPane();                      // la grille
        g.setHgap(10);                                    // espace entre colonnes
        g.setVgap(8);                                     // espace entre lignes
        g.setPadding(new Insets(12));                     // la marge
        g.add(new Label("Poids (kg)"), 0, 0);             // colonne 0, ligne 0
        g.add(poids, 1, 0);                               // colonne 1, ligne 0
        g.add(new Label("Ville"), 0, 1);                  // colonne 0, ligne 1
        g.add(ville, 1, 1);                               // colonne 1, ligne 1
        g.add(express, 0, 2);                             // colonne 0, ligne 2
        g.add(bouton, 1, 2);                              // colonne 1, ligne 2
        g.add(resultat, 0, 3, 2, 1);                      // ligne 3, sur 2 colonnes
        fenetre.setScene(new Scene(g));                   // la taille se calcule seule
        fenetre.setTitle("Devis");                        // le titre
        fenetre.show();                                   // j'affiche
    }                                                     // fin de start

    private void calculer() {                             // le même travail qu'en Swing
        try {                                             // la saisie peut être fausse
            int p = Integer.parseInt(poids.getText().trim());  // texte -> entier
            // selon la ville
            int prix = 50 * p + (ville.getValue().equals("Alger") ? 400 : 600);
            if (express.isSelected()) {                   // case cochée ?
                prix = prix + 300;                        // supplément
            }                                             // fin du if
            resultat.setText("Prix : " + prix + " DA");   // la réponse
        } catch (NumberFormatException e) {               // pas un nombre
            resultat.setText("Poids : tapez un nombre");  // une aide
        }                                                 // fin du catch
    }                                                     // fin de calculer

    public static void main(String[] args) {              // départ
        launch(args);                                     // lance JavaFX
    }                                                     // fin de main
}                                                         // fin de la classe DevisFX
