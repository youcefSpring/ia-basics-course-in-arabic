package boutique.app;                         // le paquet du programme

import boutique.modele.Produit;               // vient de modele
import boutique.service.Caisse;               // vient de service
import java.util.List;                        // vient de Java

public class Principal {                      // la classe à lancer
    public static void main(String[] args) {  // départ
        // 2 produits
        List<Produit> panier = List.of(new Produit("Sac", 3500), new Produit("Montre", 4200));
        // le service calcule
        System.out.println("Total : " + new Caisse().total(panier) + " DA");
    }                                         // fin de main
}                                             // fin de la classe Principal
