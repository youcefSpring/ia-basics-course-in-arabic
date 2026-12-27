//! capture=texte:0:Bag,souris:Target,touche:ENTER
import javafx.application.Application;                   // the base
import javafx.scene.Scene;                               // the content
import javafx.scene.control.*;                           // the components
import javafx.scene.input.*;                             // KeyEvent, MouseEvent
import javafx.scene.layout.VBox;                         // a column
import javafx.stage.Stage;                               // the window

public class TypesFX extends Application {               // several types of events
    @Override                                            // I replace the inherited method
    public void start(Stage window) {                    // the start
        TextField field = new TextField();               // a line to fill
        field.textProperty().addListener((obs, before, after) ->  // a watched value has changed
            // before and after
            System.out.println("text: [" + before + "] -> [" + after + "]"));
        Button target = new Button("Target");            // a button
        target.setOnMouseClicked(e ->                    // the mouse
            // details
            System.out.println("mouse: " + e.getButton() + ", " + e.getClickCount()));
        VBox root = new VBox(8, field, target);          // a column
        Scene scene = new Scene(root, 300, 80);          // the scene
        scene.setOnKeyPressed(e ->                       // the scene listens to the keyboard
            System.out.println("key: " + e.getCode()));  // the name of the key
        window.setScene(scene);                          // the scene in the window
        window.setTitle("Types of events");              // the title
        window.show();                                   // I display
    }                                                    // end of start

    public static void main(String[] args) {             // start
        launch(args);                                    // starts JavaFX
    }                                                    // end of main
}                                                        // end of class TypesFX
