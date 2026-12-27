import java.io.File;                                 // la classe File
import java.io.IOException;                          // l'erreur possible

public class CreerSupprimer {                        // le programme
    public static void main(String[] args) throws IOException {  // createNewFile peut échouer
        File dossier = new File("factures");         // un nom de dossier
        System.out.println(dossier.mkdir());         // crée le dossier : true si réussi
        File f = new File(dossier, "f1.txt");        // le fichier f1.txt DANS factures
        System.out.println(f.createNewFile());       // crée un fichier vide
        System.out.println(f.createNewFile());       // déjà là : false
        File n = new File(dossier, "facture1.txt");  // le nouveau nom
        System.out.println(f.renameTo(n));           // renomme
        System.out.println(dossier.delete());        // refusé : le dossier n'est pas vide
        System.out.println(n.delete() + " " + dossier.delete());  // le fichier d'abord
    }                                                // fin de main
}                                                    // fin de la classe CreerSupprimer
