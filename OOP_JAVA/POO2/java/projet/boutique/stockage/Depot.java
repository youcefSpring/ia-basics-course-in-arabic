package boutique.stockage;                       // garder les données

import boutique.modele.Produit;                  // vient de modele
import java.io.IOException;                      // l'erreur possible
import java.util.List;                           // une liste

// le contrat : fichier aujourd'hui, base de données demain
public interface Depot {
    List<Produit> charger() throws IOException;  // lire tout

    void enregistrer(List<Produit> produits) throws IOException;  // écrire tout
}                                                // fin de l'interface Depot
