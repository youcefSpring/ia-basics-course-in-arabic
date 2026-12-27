//! capture=clic:Simple,clic:A,clic:B,clic:Auto,clic:Auto
import javafx.application.Application;                    // la base
import javafx.event.*;                                    // ActionEvent, EventHandler
import javafx.scene.Scene;                                // le contenu
import javafx.scene.control.Button;                       // le bouton
import javafx.scene.layout.HBox;                          // une ligne
import javafx.stage.Stage;                                // la fenêtre

public class EcouteursFX extends Application {            // trois façons d'écouter
    @Override                                             // je remplace la méthode héritée
    public void start(Stage fenetre) {                    // le départ
        Button simple = new Button("Simple");             // 1. un écouteur pour un bouton
        simple.setOnAction(e -> System.out.println("clic simple"));  // rien que pour lui

        Button a = new Button("A"), b = new Button("B");  // 2. un écouteur PARTAGÉ
        EventHandler<ActionEvent> commun = e -> {         // un seul objet écouteur
            Button source = (Button) e.getSource();       // qui a été cliqué ?
            System.out.println("clic sur " + source.getText());  // son texte
        };                                                // fin de l'écouteur
        a.setOnAction(commun);                            // le même pour A
        b.setOnAction(commun);                            // et pour B

        HBox ligne = new HBox(8, simple, a, b, new BoutonCompteur());  // 3. un AUTO-écouteur
        fenetre.setScene(new Scene(ligne, 330, 50));      // la scène
        fenetre.setTitle("Trois écouteurs");              // le titre
        fenetre.show();                                   // j'affiche
    }                                                     // fin de start

    public static void main(String[] args) {              // départ
        launch(args);                                     // lance JavaFX
    }                                                     // fin de main
}                                                         // fin de la classe EcouteursFX

// bouton ET écouteur
class BoutonCompteur extends Button implements EventHandler<ActionEvent> {
    private int clics = 0;                                // sa mémoire

    BoutonCompteur() {                                    // constructeur
        super("Auto");                                    // son texte
        setOnAction(this);                                // il s'écoute lui-même
    }                                                     // fin de BoutonCompteur

    @Override                                             // je remplace la méthode héritée
    public void handle(ActionEvent e) {                   // la méthode de EventHandler
        clics++;                                          // un de plus
        System.out.println("auto : " + clics);            // il répond
    }                                                     // fin de handle
}                                                         // fin de la classe BoutonCompteur
