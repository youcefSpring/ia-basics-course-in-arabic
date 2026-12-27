import java.io.File;                               // la classe File
import java.util.Arrays;                           // pour trier un tableau

public class ListerDossier {                       // le programme
    public static void main(String[] args) {       // départ
        File dossier = new File("photos");         // un dossier
        // ses fichiers ; null si ce n'est pas un dossier
        File[] contenu = dossier.listFiles();
        if (contenu == null) {                     // je vérifie toujours
            System.out.println("Dossier absent");  // j'explique
            return;                                // je m'arrête
        }                                          // fin du if
        // l'ordre du disque n'est pas garanti : je trie
        Arrays.sort(contenu);
        for (File f : contenu) {                   // chaque fichier
            System.out.println(f.getName() + " " + f.length());  // nom et taille
        }                                          // fin du for
    }                                              // fin de main
}                                                  // fin de la classe ListerDossier
