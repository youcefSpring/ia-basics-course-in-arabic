//! capture=
import javafx.application.Application;                  // la base
import javafx.geometry.Insets;                          // les marges
import javafx.scene.Scene;                              // le contenu
import javafx.scene.control.*;                          // les composants
import javafx.scene.layout.*;                           // BorderPane, HBox, GridPane
import javafx.stage.Stage;                              // la fenêtre

public class DispoFX extends Application {              // une application
    @Override                                           // je remplace la méthode héritée
    public void start(Stage fenetre) {                  // le départ
        GridPane grille = new GridPane();               // un tableau de cases
        grille.setHgap(10);                             // espace entre les colonnes
        grille.setVgap(8);                              // espace entre les lignes
        grille.setPadding(new Insets(12));              // la marge
        grille.add(new Label("Nom"), 0, 0);             // colonne 0, ligne 0
        grille.add(new TextField("Sac"), 1, 0);         // colonne 1, ligne 0
        grille.add(new Label("Prix"), 0, 1);            // colonne 0, ligne 1
        grille.add(new TextField("3500"), 1, 1);        // colonne 1, ligne 1
        // une ligne
        HBox boutons = new HBox(10, new Button("Annuler"), new Button("Enregistrer"));
        boutons.setPadding(new Insets(0, 12, 12, 12));  // haut, droite, bas, gauche
        BorderPane racine = new BorderPane();           // cinq zones, comme BorderLayout
        racine.setCenter(grille);                       // au milieu
        racine.setBottom(boutons);                      // en bas
        fenetre.setScene(new Scene(racine));            // taille calculée toute seule
        fenetre.setTitle("Nouveau produit");            // le titre
        fenetre.show();                                 // j'affiche
    }                                                   // fin de start

    public static void main(String[] args) {            // départ
        launch(args);                                   // lance JavaFX
    }                                                   // fin de main
}                                                       // fin de la classe DispoFX
