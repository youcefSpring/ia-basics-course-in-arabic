//! montre=journal.txt
import java.io.FileNotFoundException;                  // l'erreur possible
import java.io.PrintStream;                            // le type de System.out

public class Redirection {                             // le programme
    public static void main(String[] args) throws FileNotFoundException {  // je préviens
        PrintStream ecran = System.out;                // je garde l'écran dans une variable
        System.out.println("1. à l'écran");            // normal
        try (PrintStream f = new PrintStream("journal.txt")) {  // un fichier
            // System.out écrit maintenant dans le fichier
            System.setOut(f);
            System.out.println("2. dans le fichier");  // invisible à l'écran
        }                                              // fin du try
        System.setOut(ecran);                          // je remets l'écran
        System.out.println("3. à l'écran");            // normal
    }                                                  // fin de main
}                                                      // fin de la classe Redirection
