import java.util.ArrayList;                       // une liste
import java.util.HashMap;                         // un dictionnaire : clé -> valeur
import java.util.List;                            // le contrat des listes

public class OutilsUtil {                         // le programme
    public static void main(String[] args) {      // départ
        // une liste modifiable
        List<String> villes = new ArrayList<>(List.of("Oran", "Alger", "Batna"));
        villes.sort(null);                        // null : l'ordre normal, alphabétique
        System.out.println(villes + " " + villes.size());  // la liste, sa taille
        HashMap<String, Integer> stock = new HashMap<>();  // produit -> quantité
        stock.put("Souris", 12);                  // range 12 sous « Souris »
        stock.put("Souris", 11);                  // même clé : remplace
        System.out.println(stock.get("Souris"));  // lit la valeur
        System.out.println(stock.get("Écran"));   // clé absente : null
        System.out.println(stock.getOrDefault("Écran", 0));  // clé absente : 0
    }                                             // fin de main
}                                                 // fin de la classe OutilsUtil
