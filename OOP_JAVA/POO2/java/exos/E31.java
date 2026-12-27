import java.io.*;                                  // tout java.io

public class E31 {                                 // lister les gros fichiers d'un dossier
    public static void main(String[] args) {       // départ
        File dossier = new File("photos");         // le dossier
        // un filtre sur File
        File[] gros = dossier.listFiles(f -> f.isFile() && f.length() > 1);
        if (gros == null) {                        // le dossier n'existe pas
            System.out.println("Dossier absent");  // j'explique
            return;                                // je m'arrête
        }                                          // fin du if
        System.out.println(gros.length + " fichiers de plus de 1 octet");  // le nombre
    }                                              // fin de main
}                                                  // fin de la classe E31
