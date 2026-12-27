//! montre=numerote.txt
import java.io.*;                               // tout java.io

public class E32 {                              // recopier en numérotant les lignes
    public static void main(String[] args) {    // départ
        try (BufferedReader in = new BufferedReader(new FileReader("prix.txt"));  // je lis ici
             PrintWriter out = new PrintWriter(new FileWriter("numerote.txt"))) {  // j'écris là
            int n = 1;                          // numéro de la ligne
            String ligne = in.readLine();       // première ligne
            while (ligne != null) {             // jusqu'à la fin
                out.println(n + ". " + ligne);  // le numéro devant
                n++;                            // numéro suivant
                ligne = in.readLine();          // ligne suivante
            }                                   // fin du while
            System.out.println((n - 1) + " lignes copiées");  // le bilan
        } catch (IOException e) {               // un problème de fichier
            System.out.println("Erreur : " + e.getMessage());  // j'explique
        }                                       // fin du catch
    }                                           // fin de main
}                                               // fin de la classe E32
