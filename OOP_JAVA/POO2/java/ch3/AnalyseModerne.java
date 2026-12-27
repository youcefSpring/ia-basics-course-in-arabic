import java.io.IOException;                               // problème de disque
import java.nio.file.*;                                   // Path, Files
import java.util.*;                                       // List, Map, TreeMap
import java.util.stream.Collectors;                       // les façons de regrouper

public class AnalyseModerne {                             // le programme
    record Vente(String categorie, int montant) { }       // une ligne du fichier

    public static void main(String[] args) throws IOException {  // je préviens
        // les lignes défilent
        List<Vente> ventes = Files.readAllLines(Path.of("ventes.csv")).stream()
                .map(ligne -> ligne.split(";"))           // coupe au point-virgule
                .map(m -> new Vente(m[0], Integer.parseInt(m[1])))  // fabrique une vente
                .toList();                                // range tout dans une liste
        int total = ventes.stream().mapToInt(Vente::montant).sum();  // additionne les montants
        System.out.println("Total " + total);             // le chiffre d'affaires
        // garde, puis compte
        long grosses = ventes.stream().filter(v -> v.montant() >= 3000).count();
        System.out.println("Ventes de 3000 DA ou plus : " + grosses);  // combien ?
        Map<String, Integer> parCategorie = ventes.stream().collect(  // regroupe
                Collectors.groupingBy(Vente::categorie, TreeMap::new,  // par catégorie, triée
                Collectors.summingInt(Vente::montant)));  // et additionne
        System.out.println(parCategorie);                 // les totaux
    }                                                     // fin de main
}                                                         // fin de la classe AnalyseModerne
