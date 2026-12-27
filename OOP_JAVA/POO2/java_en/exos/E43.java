//! capture=clic:+1,clic:+1,clic:+1
import javafx.application.Application;                  // the base
import javafx.geometry.*;                               // Insets, Pos
import javafx.scene.Scene;                              // the content
import javafx.scene.control.*;                          // the components
import javafx.scene.layout.*;                           // VBox, HBox
import javafx.stage.Stage;                              // the window

public class E43 extends Application {                  // a counter
    private int n = 0;                                  // the value

    @Override                                           // I replace the inherited method
    public void start(Stage window) {                   // the start
        Label text = new Label("0");                    // the displayed value
        Button plus = new Button("+1");                 // adds
        Button clear = new Button("Reset");             // back to zero
        plus.setOnAction(e -> text.setText("" + ++n));  // n grows, then is displayed
        clear.setOnAction(e -> {                        // two actions: braces are needed
            n = 0;                                      // the value
            text.setText("0");                          // the screen
        });                                             // end of the listener
        HBox buttons = new HBox(10, plus, clear);       // side by side
        buttons.setAlignment(Pos.CENTER);               // in the middle
        VBox root = new VBox(10, text, buttons);        // one under the other
        root.setAlignment(Pos.CENTER);                  // in the middle
        root.setPadding(new Insets(15));                // the margin
        window.setScene(new Scene(root, 260, 100));     // the scene
        window.setTitle("Cart");                        // the title
        window.show();                                  // I display
    }                                                   // end of start

    public static void main(String[] args) {            // start
        launch(args);                                   // starts JavaFX
    }                                                   // end of main
}                                                       // end of class E43
