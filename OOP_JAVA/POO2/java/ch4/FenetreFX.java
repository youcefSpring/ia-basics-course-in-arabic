//! capture=clic:Acheter
import javafx.application.Application;                   // la base d'un programme JavaFX
import javafx.geometry.Insets;                           // les marges
import javafx.scene.Scene;                               // la scène : le contenu
import javafx.scene.control.*;                           // Button, Label...
import javafx.scene.layout.VBox;                         // une colonne
import javafx.stage.Stage;                               // la fenêtre

public class FenetreFX extends Application {             // je suis une application JavaFX
    @Override                                            // je remplace la méthode héritée
    // JavaFX m'appelle et me donne la fenêtre
    public void start(Stage fenetre) {
        Label message = new Label("Panier vide");        // un texte
        Button bouton = new Button("Acheter");           // un bouton
        bouton.setOnAction(e -> message.setText("1 article"));  // au clic : le texte change
        VBox colonne = new VBox(10, message, bouton);    // l'un sous l'autre
        colonne.setPadding(new Insets(15));              // 15 pixels de marge
        fenetre.setScene(new Scene(colonne, 300, 100));  // la scène dans la fenêtre
        fenetre.setTitle("Ma boutique");                 // le titre
        fenetre.show();                                  // j'affiche
    }                                                    // fin de start

    public static void main(String[] args) {             // départ
        launch(args);                                    // lance JavaFX, qui appelle start
    }                                                    // fin de main
}                                                        // fin de la classe FenetreFX
