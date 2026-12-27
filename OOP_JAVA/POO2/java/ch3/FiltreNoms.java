import java.io.File;                                     // la classe File
import java.io.FilenameFilter;                           // le contrat « garder ce nom ? »
import java.util.Arrays;                                 // pour trier et afficher

public class FiltreNoms {                                // le programme
    public static void main(String[] args) {             // départ
        File dossier = new File("photos");               // le dossier à regarder
        FilenameFilter images = new FilenameFilter() {   // une classe anonyme
            @Override                                    // je remplace la méthode héritée
            public boolean accept(File d, String nom) {  // appelée pour CHAQUE nom
                return nom.endsWith(".jpg");             // true : je garde
            }                                            // fin de accept
        };                                               // fin de la classe anonyme
        String[] a = dossier.list(images);               // seulement les images
        Arrays.sort(a);                                  // dans l'ordre
        System.out.println(Arrays.toString(a));          // j'affiche
        // le même travail, en lambda
        String[] b = dossier.list((d, nom) -> nom.endsWith(".txt"));
        System.out.println(Arrays.toString(b));          // j'affiche
    }                                                    // fin de main
}                                                        // fin de la classe FiltreNoms
