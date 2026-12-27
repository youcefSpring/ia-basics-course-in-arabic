//! capture=souris:Payer
import javafx.application.Application;            // la base
import javafx.scene.Scene;                        // le contenu
import javafx.scene.control.Label;                // un texte
import javafx.scene.input.MouseEvent;             // les événements de souris
import javafx.scene.layout.VBox;                  // une colonne
import javafx.stage.Stage;                        // la fenêtre

public class PropagationFX extends Application {  // suivre le voyage d'un clic
    @Override                                     // je remplace la méthode héritée
    public void start(Stage fenetre) {            // le départ
        Label payer = new Label("Payer");         // la cible du clic
        VBox boite = new VBox(payer);             // la boîte autour du texte
        Scene scene = new Scene(boite, 300, 60);  // la scène autour de la boîte

        var clic = MouseEvent.MOUSE_CLICKED;      // le type d'événement suivi
        scene.addEventFilter(clic, e -> System.out.println("1 filtre scène"));  // descente
        boite.addEventFilter(clic, e -> System.out.println("2 filtre boîte"));  // descente
        payer.addEventHandler(clic, e -> System.out.println("3 texte"));  // la cible
        boite.addEventHandler(clic, e -> System.out.println("4 boîte"));  // remontée
        scene.addEventHandler(clic, e -> System.out.println("5 scène"));  // remontée

        fenetre.setScene(scene);                  // la scène dans la fenêtre
        fenetre.setTitle("Propagation");          // le titre
        fenetre.show();                           // j'affiche
    }                                             // fin de start

    public static void main(String[] args) {      // départ
        launch(args);                             // lance JavaFX
    }                                             // fin de main
}                                                 // fin de la classe PropagationFX
