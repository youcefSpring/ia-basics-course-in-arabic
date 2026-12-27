import java.io.FileNotFoundException;         // l'exception « fichier absent »
import java.io.FileReader;                    // pour lire un fichier

public class Propagation {                    // le programme
    public static void main(String[] args) {  // départ
        try {                                 // main s'occupe du problème
            ouvrir("prix.txt");               // peut lancer l'exception
            System.out.println("Ouvert");     // seulement si tout va bien
        } catch (FileNotFoundException e) {   // l'exception arrive jusqu'ici
            System.out.println("Fichier absent : prix.txt");  // réponse
        }                                     // fin du catch
    }                                         // fin de main

    // je préviens : ça peut casser
    static void ouvrir(String nom) throws FileNotFoundException {
        FileReader f = new FileReader(nom);   // casse ici : je laisse monter
        System.out.println("Lecture de " + nom + " " + (f != null));  // sautée
    }                                         // fin de ouvrir
}                                             // fin de la classe Propagation
