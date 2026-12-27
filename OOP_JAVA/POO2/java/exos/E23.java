public class E23 {                                      // que va afficher ce programme ?
    public static void main(String[] args) {            // départ
        System.out.println(moyenne(2));                 // premier appel
        System.out.println(moyenne(0));                 // deuxième appel
    }                                                   // fin de main

    static String moyenne(int clients) {                // rend un texte
        try {                                           // j'essaie
            System.out.println("A " + 9000 / clients);  // casse si clients vaut 0
            return "retour normal";                     // fin normale
        } catch (ArithmeticException e) {               // clients valait 0
            System.out.println("B");                    // trace
            return "retour catch";                      // fin après erreur
        } finally {                                     // avant de rendre la main, toujours
            System.out.println("C");                    // trace
        }                                               // fin du finally
    }                                                   // fin de moyenne
}                                                       // fin de la classe E23
