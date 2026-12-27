//! capture=clic:Simple,clic:A,clic:B,clic:Auto,clic:Auto
import javafx.application.Application;                    // the base
import javafx.event.*;                                    // ActionEvent, EventHandler
import javafx.scene.Scene;                                // the content
import javafx.scene.control.Button;                       // the button
import javafx.scene.layout.HBox;                          // one line
import javafx.stage.Stage;                                // the window

public class ListenersFX extends Application {            // three ways to listen
    @Override                                             // I replace the inherited method
    public void start(Stage window) {                     // the start
        Button simple = new Button("Simple");             // 1. one listener for one button
        simple.setOnAction(e -> System.out.println("simple click"));  // only for it

        Button a = new Button("A"), b = new Button("B");  // 2. a SHARED listener
        EventHandler<ActionEvent> shared = e -> {         // one single listener object
            Button source = (Button) e.getSource();       // which one was clicked?
            System.out.println("click on " + source.getText());  // its text
        };                                                // end of the listener
        a.setOnAction(shared);                            // the same for A
        b.setOnAction(shared);                            // and for B

        HBox line = new HBox(8, simple, a, b, new CounterButton());  // 3. a SELF-listener
        window.setScene(new Scene(line, 330, 50));        // the scene
        window.setTitle("Three listeners");               // the title
        window.show();                                    // I display
    }                                                     // end of start

    public static void main(String[] args) {              // start
        launch(args);                                     // starts JavaFX
    }                                                     // end of main
}                                                         // end of class ListenersFX

// button AND listener
class CounterButton extends Button implements EventHandler<ActionEvent> {
    private int clicks = 0;                               // its memory

    CounterButton() {                                     // constructor
        super("Auto");                                    // its text
        setOnAction(this);                                // it listens to itself
    }                                                     // end of CounterButton

    @Override                                             // I replace the inherited method
    public void handle(ActionEvent e) {                   // the method of EventHandler
        clicks++;                                         // one more
        System.out.println("auto: " + clicks);            // it replies
    }                                                     // end of handle
}                                                         // end of class CounterButton
