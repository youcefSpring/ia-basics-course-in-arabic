//! capture=
import javafx.application.Application;               // the base
import javafx.scene.Scene;                           // the content
import javafx.scene.chart.*;                         // the charts, ready to use
import javafx.stage.Stage;                           // the window

public class ChartFX extends Application {           // the same chart, without drawing anything
    @Override                                        // I replace the inherited method
    public void start(Stage window) {                // the start
        XYChart.Series<String, Number> series = new XYChart.Series<>();  // a series of points
        series.getData().add(new XYChart.Data<>("Home", 800));  // a bar
        series.getData().add(new XYChart.Data<>("Fashion", 8000));  // a bar
        series.getData().add(new XYChart.Data<>("Tech", 4200));  // a bar
        // x axis: names, y axis: numbers
        BarChart<String, Number> bars = new BarChart<>(new CategoryAxis(), new NumberAxis());
        bars.getData().add(series);                  // the series in the chart
        bars.setLegendVisible(false);                // only one series: no legend
        bars.setAnimated(false);                     // shown at once
        window.setScene(new Scene(bars, 340, 240));  // the window
        window.setTitle("Sales by category (DA)");   // the title
        window.show();                               // I display
    }                                                // end of start

    public static void main(String[] args) {         // start
        launch(args);                                // starts JavaFX
    }                                                // end of main
}                                                    // end of class ChartFX
