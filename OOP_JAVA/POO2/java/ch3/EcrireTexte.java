//! montre=commandes.txt
import java.io.FileWriter;                              // écrit des caractères dans un fichier
import java.io.IOException;                             // l'erreur possible
import java.io.PrintWriter;                             // ajoute println et printf

public class EcrireTexte {                              // le programme
    public static void main(String[] args) {            // départ
        try (PrintWriter f = new PrintWriter(new FileWriter("commandes.txt"))) {  // j'ouvre
            f.println("Amine;Casque");                  // une ligne, comme à l'écran
            f.println("Bilal;Souris");                  // une autre
        } catch (IOException e) {                       // disque plein, dossier absent...
            System.out.println("Écriture impossible");  // j'explique
        // fin du catch ; le fichier est déjà fermé
        }                                               // fin du catch
        // true : à la suite
        try (PrintWriter f = new PrintWriter(new FileWriter("commandes.txt", true))) {
            f.println("Karim;Câble");                   // ajoutée à la fin
        } catch (IOException e) {                       // même problème possible
            System.out.println("Écriture impossible");  // j'explique
        }                                               // fin du catch
        System.out.println("Terminé");                  // dernier message
    }                                                   // fin de main
}                                                       // fin de la classe EcrireTexte
