import java.io.*;                                      // tout java.io

public class E33 {                                     // additionner malgré les lignes fausses
    public static void main(String[] args) {           // départ
        int total = 0;                                 // la somme
        // j'ouvre
        try (BufferedReader f = new BufferedReader(new FileReader("prix_faux.txt"))) {
            String ligne = f.readLine();               // première ligne
            while (ligne != null) {                    // jusqu'à la fin
                try {                                  // un petit filet pour UNE ligne
                    total = total + Integer.parseInt(ligne.split(";")[1]);  // peut casser
                // ligne fausse
                } catch (NumberFormatException | ArrayIndexOutOfBoundsException e) {
                    System.out.println("Ligne ignorée : " + ligne);  // j'explique
                }                                      // fin du catch
                ligne = f.readLine();                  // je continue quand même
            }                                          // fin du while
        } catch (IOException e) {                      // le grand filet : le fichier
            System.out.println("Lecture impossible");  // j'explique
        }                                              // fin du catch
        System.out.println("Total : " + total);        // 1200 + 500
    }                                                  // fin de main
}                                                      // fin de la classe E33
