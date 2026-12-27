//! capture=texte:0:Sac,souris:Cible,touche:ENTER
import javafx.application.Application;             // la base
import javafx.scene.Scene;                         // le contenu
import javafx.scene.control.*;                     // les composants
import javafx.scene.input.*;                       // KeyEvent, MouseEvent
import javafx.scene.layout.VBox;                   // une colonne
import javafx.stage.Stage;                         // la fenêtre

public class TypesFX extends Application {         // plusieurs types d'événements
    @Override                                      // je remplace la méthode héritée
    public void start(Stage fenetre) {             // le départ
        TextField champ = new TextField();         // une ligne à remplir
        champ.textProperty().addListener((obs, avant, apres) ->  // une valeur observée a changé
            // avant et après
            System.out.println("texte : [" + avant + "] -> [" + apres + "]"));
        Button cible = new Button("Cible");        // un bouton
        cible.setOnMouseClicked(e ->               // la souris
            // détails
            System.out.println("souris : " + e.getButton() + ", " + e.getClickCount()));
        VBox racine = new VBox(8, champ, cible);   // une colonne
        Scene scene = new Scene(racine, 300, 80);  // la scène
        scene.setOnKeyPressed(e ->                 // le clavier, écouté par la scène
            System.out.println("touche : " + e.getCode()));  // le nom de la touche
        fenetre.setScene(scene);                   // la scène dans la fenêtre
        fenetre.setTitle("Types d'événements");    // le titre
        fenetre.show();                            // j'affiche
    }                                              // fin de start

    public static void main(String[] args) {       // départ
        launch(args);                              // lance JavaFX
    }                                              // fin de main
}                                                  // fin de la classe TypesFX
