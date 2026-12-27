import java.io.FileReader;                             // lit des caractères
import java.io.IOException;                            // l'erreur possible

public class LireCaracteres {                          // le programme
    public static void main(String[] args) {           // départ
        int lettres = 0, lignes = 0;                   // deux compteurs
        try (FileReader f = new FileReader("prix.txt")) {  // j'ouvre
            // premier caractère, sous forme de nombre
            int c = f.read();
            while (c != -1) {                          // -1 : la fin du fichier
                lettres++;                             // un caractère de plus
                if (c == '\n') {                       // fin de ligne ?
                    lignes++;                          // une ligne de plus
                }                                      // fin du if
                c = f.read();                          // caractère suivant
            }                                          // fin du while
        } catch (IOException e) {                      // fichier absent...
            System.out.println("Lecture impossible");  // j'explique
        }                                              // fin du catch
        System.out.println(lettres + " caractères, " + lignes + " lignes");  // le résultat
    }                                                  // fin de main
}                                                      // fin de la classe LireCaracteres
