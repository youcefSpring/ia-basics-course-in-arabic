//! montre=resultats.txt
import java.io.*;                                       // tout java.io
import java.util.Arrays;                                // pour trier

public class Avis {                                     // le programme
    public static void main(String[] args) {            // départ
        String[] csv = new File(".").list((d, nom) -> nom.endsWith(".csv"));  // le filtre
        Arrays.sort(csv);                               // ordre alphabétique
        System.out.println("Fichiers : " + Arrays.toString(csv));  // la liste
        int somme = 0;                                  // total des notes
        int nombre = 0;                                 // combien de notes
        try (BufferedReader in = new BufferedReader(new FileReader("avis.csv"));  // je lis ici
             // j'écris là
             PrintWriter out = new PrintWriter(new FileWriter("resultats.txt"))) {
            String ligne = in.readLine();               // première ligne
            while (ligne != null) {                     // jusqu'à la fin
                String[] m = ligne.split(";");          // coupe au point-virgule
                try {                                   // un petit filet
                    int note = Integer.parseInt(m[1]);  // peut casser
                    // aligné
                    out.printf("%-8s %d %s%n", m[0], note, note >= 3 ? "bon" : "faible");
                    somme = somme + note;               // j'ajoute
                    nombre++;                           // un de plus
                } catch (NumberFormatException e) {     // « absent »
                    out.printf("%-8s - %s%n", m[0], m[1]);  // on le note quand même
                }                                       // fin du catch
                ligne = in.readLine();                  // ligne suivante
            }                                           // fin du while
            // (double) : garde la virgule
            out.printf("Moyenne : %.2f%n", (double) somme / nombre);
        } catch (IOException e) {                       // fichier absent
            System.out.println("Erreur : " + e.getMessage());  // j'explique
        }                                               // fin du catch
        System.out.println(nombre + " avis lus");       // le bilan
    }                                                   // fin de main
}                                                       // fin de la classe Avis
