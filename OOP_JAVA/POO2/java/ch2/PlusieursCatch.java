public class PlusieursCatch {                             // le programme
    public static void main(String[] args) {              // départ
        String[] saisies = { "3", "zéro", "0", null };    // quatre clients tapent
        for (int i = 0; i <= saisies.length; i++) {       // <= : une case de trop, exprès
            tester(saisies, i);                           // un essai par tour
        }                                                 // fin du for
    }                                                     // fin de main

    static void tester(String[] saisies, int i) {         // peut casser de 4 façons
        try {                                             // j'essaie
            int n = Integer.parseInt(saisies[i].trim());  // texte -> entier
            System.out.println("Panier moyen : " + 9000 / n);  // division
        } catch (NumberFormatException e) {               // le texte n'est pas un nombre
            System.out.println("Tapez un nombre");        // réponse 1
        } catch (ArithmeticException e) {                 // division par zéro
            System.out.println("Pas de zéro");            // réponse 2
        // deux types, 1 réponse
        } catch (NullPointerException | ArrayIndexOutOfBoundsException e) {
            // réponse 3
            System.out.println("Rien à lire (" + e.getClass().getSimpleName() + ")");
        }                                                 // fin du catch
    }                                                     // fin de tester
}                                                         // fin de la classe PlusieursCatch
