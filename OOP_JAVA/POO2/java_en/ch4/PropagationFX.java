//! capture=souris:Pay
import javafx.application.Application;            // the base
import javafx.scene.Scene;                        // the content
import javafx.scene.control.Label;                // a text
import javafx.scene.input.MouseEvent;             // the mouse events
import javafx.scene.layout.VBox;                  // a column
import javafx.stage.Stage;                        // the window

public class PropagationFX extends Application {  // follow the trip of a click
    @Override                                     // I replace the inherited method
    public void start(Stage window) {             // the start
        Label pay = new Label("Pay");             // the target of the click
        VBox box = new VBox(pay);                 // the box around the text
        Scene scene = new Scene(box, 300, 60);    // the scene around the box

        var click = MouseEvent.MOUSE_CLICKED;     // the type of event we follow
        scene.addEventFilter(click, e -> System.out.println("1 scene filter"));  // going down
        box.addEventFilter(click, e -> System.out.println("2 box filter"));  // going down
        pay.addEventHandler(click, e -> System.out.println("3 text"));  // the target
        box.addEventHandler(click, e -> System.out.println("4 box"));  // going up
        scene.addEventHandler(click, e -> System.out.println("5 scene"));  // going up

        window.setScene(scene);                   // the scene in the window
        window.setTitle("Propagation");           // the title
        window.show();                            // I display
    }                                             // end of start

    public static void main(String[] args) {      // start
        launch(args);                             // starts JavaFX
    }                                             // end of main
}                                                 // end of class PropagationFX
