import java.io.File;                                   // pour la taille
import java.io.FileInputStream;                        // lit des octets
import java.io.FileOutputStream;                       // écrit des octets
import java.io.IOException;                            // l'erreur possible

public class CopieBinaire {                            // copie une image, un son, un PDF...
    public static void main(String[] args) {           // départ
        try (FileInputStream in = new FileInputStream("photos/sac.jpg");  // la source
             FileOutputStream out = new FileOutputStream("copie.jpg")) {  // la copie
            byte[] seau = new byte[4096];              // un seau de 4096 octets
            int n = in.read(seau);                     // remplit le seau ; n = octets lus
            while (n != -1) {                          // -1 : la fin
                out.write(seau, 0, n);                 // vide seulement les n octets lus
                n = in.read(seau);                     // seau suivant
            }                                          // fin du while
        } catch (IOException e) {                      // fichier absent...
            System.out.println("Copie impossible");    // j'explique
        }                                              // fin du catch
        File a = new File("photos/sac.jpg"), b = new File("copie.jpg");  // les deux fichiers
        System.out.println(a.length() == b.length());  // même taille ?
    }                                                  // fin de main
}                                                      // fin de la classe CopieBinaire
