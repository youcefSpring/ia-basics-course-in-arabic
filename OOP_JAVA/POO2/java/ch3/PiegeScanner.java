import java.util.Scanner;                          // lit des mots et des nombres

public class PiegeScanner {                        // le programme
    public static void main(String[] args) {       // départ
        Scanner clavier = new Scanner(System.in);  // branché sur le clavier
        System.out.print("Quantité : ");           // question 1
        int n = clavier.nextInt();                 // lit 3, mais laisse la touche Entrée
        // je jette cet Entrée : sans cette ligne, le nom serait vide
        clavier.nextLine();
        System.out.print("Nom complet : ");        // question 2
        String nom = clavier.nextLine();           // la vraie ligne
        System.out.println(nom + " prend " + n + " sacs");  // réponse
    }                                              // fin de main
}                                                  // fin de la classe PiegeScanner
