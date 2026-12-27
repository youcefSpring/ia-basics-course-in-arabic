//! capture=
import javafx.application.Application;                  // la base
import javafx.scene.Scene;                              // le contenu
import javafx.scene.chart.*;                            // les graphiques, déjà prêts
import javafx.stage.Stage;                              // la fenêtre

public class GraphiqueFX extends Application {          // le même graphique, sans rien dessiner
    @Override                                           // je remplace la méthode héritée
    public void start(Stage fenetre) {                  // le départ
        XYChart.Series<String, Number> serie = new XYChart.Series<>();  // une série de points
        serie.getData().add(new XYChart.Data<>("Maison", 800));  // une barre
        serie.getData().add(new XYChart.Data<>("Mode", 8000));  // une barre
        serie.getData().add(new XYChart.Data<>("Tech", 4200));  // une barre
        // axe x : noms, axe y : nombres
        BarChart<String, Number> barres = new BarChart<>(new CategoryAxis(), new NumberAxis());
        barres.getData().add(serie);                    // la série dans le graphique
        barres.setLegendVisible(false);                 // une seule série : pas de légende
        barres.setAnimated(false);                      // affiché tout de suite
        fenetre.setScene(new Scene(barres, 340, 240));  // la fenêtre
        fenetre.setTitle("Ventes par catégorie (DA)");  // le titre
        fenetre.show();                                 // j'affiche
    }                                                   // fin de start

    public static void main(String[] args) {            // départ
        launch(args);                                   // lance JavaFX
    }                                                   // fin de main
}                                                       // fin de la classe GraphiqueFX
