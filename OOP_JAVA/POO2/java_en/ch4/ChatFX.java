//! capture=texte:0:Are_there_bags_left?,clic:Send,texte:0:Do_you_deliver_to_Oran?,clic:Send
import javafx.application.Application;                  // the base
import javafx.geometry.*;                               // Insets, Pos
import javafx.scene.Scene;                              // the content
import javafx.scene.control.*;                          // Label, Button, TextField
import javafx.scene.layout.*;                           // HBox, VBox, BorderPane, Priority
import javafx.stage.Stage;                              // the window

public class ChatFX extends Application {               // the program
    private final VBox discussion = new VBox(8);        // the bubbles, one under the other

    @Override                                           // I replace the inherited method
    public void start(Stage window) {                   // Java gives the window
        discussion.setPadding(new Insets(12));          // a margin
        bubble("Hello! What are you looking for?", false);  // the assistant speaks first
        TextField input = new TextField();              // the question
        input.setPromptText("Your question...");        // grey help text
        HBox.setHgrow(input, Priority.ALWAYS);          // the field takes the free space
        Button send = new Button("Send");               // the button
        // CSS: purple
        send.setStyle("-fx-background-color: #6b4a96; -fx-text-fill: white;");
        send.setDefaultButton(true);                    // the Enter key works too
        send.setOnAction(e -> {                         // on click
            bubble(input.getText(), true);              // the customer's bubble
            bubble(reply(input.getText()), false);      // the assistant's bubble
            input.clear();                              // the field is empty again
        });                                             // end of the lambda
        HBox bottom = new HBox(8, input, send);         // side by side
        bottom.setPadding(new Insets(12));              // a margin
        BorderPane root = new BorderPane(discussion);   // the chat in the centre
        root.setBottom(bottom);                         // the input at the bottom
        window.setScene(new Scene(root, 380, 300));     // the scene
        window.setTitle("Shop assistant");              // the title
        window.show();                                  // I display
    }                                                   // end of start

    private void bubble(String text, boolean client) {  // adds a bubble
        Label l = new Label(text);                      // the text
        // purple or light
        String colors = client ? "#6b4a96; -fx-text-fill: white;" : "#e9e4f2;";
        // margin and round corners
        String shape = "-fx-padding: 8 12; -fx-background-radius: 14; ";
        l.setStyle(shape + "-fx-background-color: " + colors);  // some CSS
        HBox line = new HBox(l);                        // a row for this bubble
        line.setAlignment(client ? Pos.CENTER_RIGHT : Pos.CENTER_LEFT);  // to the right
        discussion.getChildren().add(line);             // at the bottom of the chat
    }                                                   // end of bubble

    private String reply(String question) {             // the simulated brain
        if (question.contains("left")) {                // about the stock
            return "Yes, 4 left.";                      // answer 1
        }                                               // end of if
        if (question.contains("Oran")) {                // about delivery
            return "Yes, in 2 days, for 700 DA.";       // answer 2
        }                                               // end of if
        return "I will ask a colleague.";               // it does not know: it says so
    }                                                   // end of reply

    public static void main(String[] args) {            // start
        launch(args);                                   // starts JavaFX
    }                                                   // end of main
}                                                       // end of class ChatFX
