//! capture=texte:0:Il_reste_des_sacs_?,clic:Envoyer,texte:0:Livrez-vous_à_Oran_?,clic:Envoyer
import javafx.application.Application;                   // la base
import javafx.geometry.*;                                // Insets, Pos
import javafx.scene.Scene;                               // le contenu
import javafx.scene.control.*;                           // Label, Button, TextField
import javafx.scene.layout.*;                            // HBox, VBox, BorderPane, Priority
import javafx.stage.Stage;                               // la fenêtre

public class ChatFX extends Application {                // le programme
    private final VBox discussion = new VBox(8);         // les bulles, l'une sous l'autre

    @Override                                            // je remplace la méthode héritée
    public void start(Stage fenetre) {                   // Java donne la fenêtre
        discussion.setPadding(new Insets(12));           // une marge
        bulle("Bonjour ! Que cherchez-vous ?", false);   // l'assistant parle d'abord
        TextField saisie = new TextField();              // la question
        saisie.setPromptText("Votre question...");       // texte gris d'aide
        HBox.setHgrow(saisie, Priority.ALWAYS);          // le champ prend la place libre
        Button envoyer = new Button("Envoyer");          // le bouton
        // CSS : violet
        envoyer.setStyle("-fx-background-color: #6b4a96; -fx-text-fill: white;");
        envoyer.setDefaultButton(true);                  // la touche Entrée marche aussi
        envoyer.setOnAction(e -> {                       // au clic
            bulle(saisie.getText(), true);               // la bulle du client
            bulle(repondre(saisie.getText()), false);    // la bulle de l'assistant
            saisie.clear();                              // le champ redevient vide
        });                                              // fin de la lambda
        HBox bas = new HBox(8, saisie, envoyer);         // côte à côte
        bas.setPadding(new Insets(12));                  // une marge
        BorderPane racine = new BorderPane(discussion);  // la discussion au centre
        racine.setBottom(bas);                           // la saisie en bas
        fenetre.setScene(new Scene(racine, 380, 300));   // la scène
        fenetre.setTitle("Assistant de la boutique");    // le titre
        fenetre.show();                                  // j'affiche
    }                                                    // fin de start

    private void bulle(String texte, boolean client) {   // ajoute une bulle
        Label l = new Label(texte);                      // le texte
        // violet ou clair
        String couleurs = client ? "#6b4a96; -fx-text-fill: white;" : "#e9e4f2;";
        // marge et coins ronds
        String forme = "-fx-padding: 8 12; -fx-background-radius: 14; ";
        l.setStyle(forme + "-fx-background-color: " + couleurs);  // du CSS
        HBox ligne = new HBox(l);                        // une ligne pour cette bulle
        ligne.setAlignment(client ? Pos.CENTER_RIGHT : Pos.CENTER_LEFT);  // client à droite
        discussion.getChildren().add(ligne);             // en bas de la discussion
    }                                                    // fin de bulle

    private String repondre(String question) {           // le cerveau simulé
        if (question.contains("reste")) {                // on parle du stock
            return "Oui, il en reste 4.";                // réponse 1
        }                                                // fin du if
        if (question.contains("Oran")) {                 // on parle de livraison
            return "Oui, en 2 jours, pour 700 DA.";      // réponse 2
        }                                                // fin du if
        return "Je demande à un collègue.";              // il ne sait pas : il le dit
    }                                                    // fin de repondre

    public static void main(String[] args) {             // départ
        launch(args);                                    // démarre JavaFX
    }                                                    // fin de main
}                                                        // fin de la classe ChatFX
