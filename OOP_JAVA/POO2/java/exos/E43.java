//! capture=clic:+1,clic:+1,clic:+1
import javafx.application.Application;                   // la base
import javafx.geometry.*;                                // Insets, Pos
import javafx.scene.Scene;                               // le contenu
import javafx.scene.control.*;                           // les composants
import javafx.scene.layout.*;                            // VBox, HBox
import javafx.stage.Stage;                               // la fenêtre

public class E43 extends Application {                   // un compteur
    private int n = 0;                                   // la valeur

    @Override                                            // je remplace la méthode héritée
    public void start(Stage fenetre) {                   // le départ
        Label texte = new Label("0");                    // la valeur affichée
        Button plus = new Button("+1");                  // ajoute
        Button vider = new Button("Vider");              // remet à zéro
        plus.setOnAction(e -> texte.setText("" + ++n));  // n augmente, puis s'affiche
        vider.setOnAction(e -> {                         // deux actions : il faut des accolades
            n = 0;                                       // la valeur
            texte.setText("0");                          // l'écran
        });                                              // fin de l'écouteur
        HBox boutons = new HBox(10, plus, vider);        // côte à côte
        boutons.setAlignment(Pos.CENTER);                // au milieu
        VBox racine = new VBox(10, texte, boutons);      // l'un sous l'autre
        racine.setAlignment(Pos.CENTER);                 // au milieu
        racine.setPadding(new Insets(15));               // la marge
        fenetre.setScene(new Scene(racine, 260, 100));   // la scène
        fenetre.setTitle("Panier");                      // le titre
        fenetre.show();                                  // j'affiche
    }                                                    // fin de start

    public static void main(String[] args) {             // départ
        launch(args);                                    // lance JavaFX
    }                                                    // fin de main
}                                                        // fin de la classe E43
