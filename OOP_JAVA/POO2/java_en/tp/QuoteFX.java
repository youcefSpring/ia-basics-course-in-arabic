//! capture=texte:0:3,choix:1,clic:Express,clic:Compute
import javafx.application.Application;                  // the base
import javafx.geometry.Insets;                          // the margins
import javafx.scene.Scene;                              // the content
import javafx.scene.control.*;                          // the components
import javafx.scene.layout.GridPane;                    // rows and columns
import javafx.stage.Stage;                              // the window

public class QuoteFX extends Application {              // the same window, in JavaFX
    private final TextField weight = new TextField();   // to read later
    private final ComboBox<String> city = new ComboBox<>();  // the list
    private final CheckBox express = new CheckBox("Express");  // an option
    private final Label result = new Label();           // the answer

    @Override                                           // I replace the inherited method
    public void start(Stage window) {                   // the start
        city.getItems().addAll("Alger", "Oran");        // the choices
        city.setValue("Alger");                         // the starting choice
        Button button = new Button("Compute");          // the button
        button.setOnAction(e -> compute());             // on click: my method
        GridPane g = new GridPane();                    // the grid
        g.setHgap(10);                                  // space between columns
        g.setVgap(8);                                   // space between rows
        g.setPadding(new Insets(12));                   // the margin
        g.add(new Label("Weight (kg)"), 0, 0);          // column 0, row 0
        g.add(weight, 1, 0);                            // column 1, row 0
        g.add(new Label("City"), 0, 1);                 // column 0, row 1
        g.add(city, 1, 1);                              // column 1, row 1
        g.add(express, 0, 2);                           // column 0, row 2
        g.add(button, 1, 2);                            // column 1, row 2
        g.add(result, 0, 3, 2, 1);                      // row 3, over 2 columns
        window.setScene(new Scene(g));                  // the size is computed alone
        window.setTitle("Quote");                       // the title
        window.show();                                  // I display
    }                                                   // end of start

    private void compute() {                            // the same work as in Swing
        try {                                           // the input may be wrong
            int p = Integer.parseInt(weight.getText().trim());  // text -> integer
            // depends on the city
            int price = 50 * p + (city.getValue().equals("Alger") ? 400 : 600);
            if (express.isSelected()) {                 // box checked?
                price = price + 300;                    // extra
            }                                           // end of if
            result.setText("Price: " + price + " DA");  // the answer
        } catch (NumberFormatException e) {             // not a number
            result.setText("Weight: type a number");    // some help
        }                                               // end of catch
    }                                                   // end of compute

    public static void main(String[] args) {            // start
        launch(args);                                   // starts JavaFX
    }                                                   // end of main
}                                                       // end of class QuoteFX
