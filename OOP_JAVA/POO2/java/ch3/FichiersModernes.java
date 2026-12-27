import java.io.IOException;                             // problème de disque
import java.nio.file.*;                                 // Path, Files, StandardOpenOption

public class FichiersModernes {                         // le programme
    public static void main(String[] args) throws IOException {  // je préviens
        Path f = Path.of("avis.txt");                   // le chemin
        Files.writeString(f, "Sac;5\n");                // crée ou remplace le fichier
        Files.writeString(f, "Casque;4\n", StandardOpenOption.APPEND);  // ajoute à la fin
        System.out.print(Files.readString(f));          // tout le texte, d'un coup
        for (String ligne : Files.readAllLines(f)) {    // ligne par ligne
            System.out.println(ligne.split(";")[0]);    // la première colonne
        }                                               // fin du for
        System.out.println(Files.size(f) + " octets");  // la taille
        Files.delete(f);                                // supprime
        System.out.println(Files.exists(f));            // il n'existe plus
    }                                                   // fin de main
}                                                       // fin de la classe FichiersModernes
