//! capture=clic:Buy
import javafx.application.Application;                 // the base of a JavaFX program
import javafx.geometry.Insets;                         // the margins
import javafx.scene.Scene;                             // the scene: the content
import javafx.scene.control.*;                         // Button, Label...
import javafx.scene.layout.VBox;                       // a column
import javafx.stage.Stage;                             // the window

public class WindowFX extends Application {            // I am a JavaFX application
    @Override                                          // I replace the inherited method
    // JavaFX calls me and gives me the window
    public void start(Stage window) {
        Label message = new Label("Empty cart");       // a text
        Button button = new Button("Buy");             // a button
        button.setOnAction(e -> message.setText("1 item"));  // on click: the text changes
        VBox column = new VBox(10, message, button);   // one under the other
        column.setPadding(new Insets(15));             // 15 pixels of margin
        window.setScene(new Scene(column, 300, 100));  // the scene in the window
        window.setTitle("My shop");                    // the title
        window.show();                                 // I display
    }                                                  // end of start

    public static void main(String[] args) {           // start
        launch(args);                                  // starts JavaFX, which calls start
    }                                                  // end of main
}                                                      // end of class WindowFX
