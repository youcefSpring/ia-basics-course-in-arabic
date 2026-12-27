//! capture=
import javafx.application.Application;                  // the base
import javafx.geometry.Insets;                          // the margins
import javafx.scene.Scene;                              // the content
import javafx.scene.control.*;                          // the components
import javafx.scene.layout.*;                           // BorderPane, HBox, GridPane
import javafx.stage.Stage;                              // the window

public class LayoutFX extends Application {             // an application
    @Override                                           // I replace the inherited method
    public void start(Stage window) {                   // the start
        GridPane grid = new GridPane();                 // a table of boxes
        grid.setHgap(10);                               // space between the columns
        grid.setVgap(8);                                // space between the rows
        grid.setPadding(new Insets(12));                // the margin
        grid.add(new Label("Name"), 0, 0);              // column 0, row 0
        grid.add(new TextField("Bag"), 1, 0);           // column 1, row 0
        grid.add(new Label("Price"), 0, 1);             // column 0, row 1
        grid.add(new TextField("3500"), 1, 1);          // column 1, row 1
        // one line
        HBox buttons = new HBox(10, new Button("Cancel"), new Button("Save"));
        buttons.setPadding(new Insets(0, 12, 12, 12));  // top, right, bottom, left
        BorderPane root = new BorderPane();             // five areas, like BorderLayout
        root.setCenter(grid);                           // in the middle
        root.setBottom(buttons);                        // at the bottom
        window.setScene(new Scene(root));               // size computed alone
        window.setTitle("New product");                 // the title
        window.show();                                  // I display
    }                                                   // end of start

    public static void main(String[] args) {            // start
        launch(args);                                   // starts JavaFX
    }                                                   // end of main
}                                                       // end of class LayoutFX
