//! capture=souris:Payer
import javafx.application.Application;                  // la base
import javafx.scene.Scene;                              // le contenu
import javafx.scene.control.Button;                     // le bouton
import javafx.scene.input.MouseEvent;                   // les événements de souris
import javafx.scene.layout.VBox;                        // une colonne
import javafx.stage.Stage;                              // la fenêtre

public class BloquerFX extends Application {            // arrêter le voyage
    private final boolean ouvert = false;               // la boutique est fermée

    @Override                                           // je remplace la méthode héritée
    public void start(Stage fenetre) {                  // le départ
        Button payer = new Button("Payer");             // la cible
        payer.setOnMouseClicked(e -> System.out.println("Paiement !"));  // ne doit pas arriver
        VBox boite = new VBox(payer);                   // la boîte autour
        boite.addEventFilter(MouseEvent.MOUSE_CLICKED, e -> {  // le gardien, à la descente
            if (!ouvert) {                              // boutique fermée ?
                System.out.println("Boutique fermée");  // j'explique
                e.consume();                            // l'événement s'arrête ici
            }                                           // fin du if
        });                                             // fin du filtre
        fenetre.setScene(new Scene(boite, 300, 60));    // la scène
        fenetre.setTitle("Filtrage");                   // le titre
        fenetre.show();                                 // j'affiche
    }                                                   // fin de start

    public static void main(String[] args) {            // départ
        launch(args);                                   // lance JavaFX
    }                                                   // fin de main
}                                                       // fin de la classe BloquerFX
