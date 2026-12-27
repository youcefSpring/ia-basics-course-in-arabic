import java.io.BufferedReader;                         // lit ligne par ligne
import java.io.FileReader;                             // ouvre le fichier texte
import java.io.IOException;                            // l'erreur possible

public class LireLignes {                              // le programme
    public static void main(String[] args) {           // départ
        int total = 0;                                 // la somme des prix
        try (BufferedReader f = new BufferedReader(new FileReader("prix.txt"))) {  // j'ouvre
            String ligne = f.readLine();               // première ligne
            while (ligne != null) {                    // null : la fin du fichier
                String[] morceaux = ligne.split(";");  // "Souris;1200" -> "Souris" et "1200"
                total = total + Integer.parseInt(morceaux[1]);  // j'ajoute le prix
                System.out.println(morceaux[0] + " -> " + total);  // je montre la somme
                ligne = f.readLine();                  // ligne suivante
            }                                          // fin du while
        } catch (IOException e) {                      // fichier absent...
            System.out.println("Lecture impossible");  // j'explique
        }                                              // fin du catch
    }                                                  // fin de main
}                                                      // fin de la classe LireLignes
