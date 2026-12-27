import java.util.Scanner;                           // lit des mots et des nombres

public class LireScanner {                          // le programme
    public static void main(String[] args) {        // départ
        Scanner clavier = new Scanner(System.in);   // branché sur le clavier
        System.out.print("Article : ");             // question 1
        String nom = clavier.nextLine();            // toute la ligne
        System.out.print("Quantité : ");            // question 2
        while (!clavier.hasNextInt()) {             // la suite n'est PAS un entier ?
            clavier.nextLine();                     // je jette la mauvaise ligne
            System.out.print("Un nombre, svp : ");  // je redemande
        }                                           // fin du while
        int n = clavier.nextInt();                  // je lis l'entier
        System.out.println(n + " x " + nom);        // réponse
    }                                               // fin de main
}                                                   // fin de la classe LireScanner
