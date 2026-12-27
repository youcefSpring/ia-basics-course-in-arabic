//! capture=souris:Pay
import javafx.application.Application;              // the base
import javafx.scene.Scene;                          // the content
import javafx.scene.control.Button;                 // the button
import javafx.scene.input.MouseEvent;               // the mouse events
import javafx.scene.layout.VBox;                    // a column
import javafx.stage.Stage;                          // the window

public class BlockFX extends Application {          // stop the trip
    private final boolean open = false;             // the shop is closed

    @Override                                       // I replace the inherited method
    public void start(Stage window) {               // the start
        Button pay = new Button("Pay");             // the target
        pay.setOnMouseClicked(e -> System.out.println("Payment!"));  // must not arrive
        VBox box = new VBox(pay);                   // the box around
        box.addEventFilter(MouseEvent.MOUSE_CLICKED, e -> {  // the guard, on the way down
            if (!open) {                            // shop closed?
                System.out.println("Shop closed");  // I explain
                e.consume();                        // the event stops here
            }                                       // end of if
        });                                         // end of the filter
        window.setScene(new Scene(box, 300, 60));   // the scene
        window.setTitle("Filtering");               // the title
        window.show();                              // I display
    }                                               // end of start

    public static void main(String[] args) {        // start
        launch(args);                               // starts JavaFX
    }                                               // end of main
}                                                   // end of class BlockFX
