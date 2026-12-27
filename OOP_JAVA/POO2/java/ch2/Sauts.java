public class Sauts {                             // suivre le chemin d'une exception
    public static void main(String[] args) {     // départ
        try {                                    // le filet est ici
            rapport();                           // j'appelle rapport
        } catch (ArithmeticException e) {        // le premier filet trouvé
            System.out.println("main attrape");  // l'erreur finit ici
        }                                        // fin du catch
        System.out.println("suite");             // le programme continue
    }                                            // fin de main

    static void rapport() {                      // pas de filet
        moyenne();                               // j'appelle moyenne
        System.out.println("rapport finit");     // sautée
    }                                            // fin de rapport

    static void moyenne() {                      // pas de filet
        int clients = 0;                         // aucun client
        System.out.println(9000 / clients);      // 9000 / 0 : ça casse
        System.out.println("moyenne finit");     // sautée
    }                                            // fin de moyenne
}                                                // fin de la classe Sauts
