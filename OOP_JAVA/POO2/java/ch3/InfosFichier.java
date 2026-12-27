import java.io.File;                          // la classe File

public class InfosFichier {                   // le programme
    public static void main(String[] args) {  // départ
        File f = new File("prix.txt");        // un NOM de fichier ; rien n'est ouvert
        System.out.println(f.exists());       // existe-t-il sur le disque ?
        System.out.println(f.getName() + " : " + f.length() + " octets");  // nom et taille
        System.out.println(f.isFile() + " " + f.isDirectory());  // fichier ? dossier ?
        System.out.println(f.canRead());      // ai-je le droit de lire ?
        File absent = new File("rien.txt");   // on a le droit d'écrire un nom faux
        System.out.println(absent.exists() + " " + absent.length());  // absent : false et 0
    }                                         // fin de main
}                                             // fin de la classe InfosFichier
