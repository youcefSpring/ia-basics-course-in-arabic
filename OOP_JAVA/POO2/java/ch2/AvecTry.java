public class AvecTry {                        // le programme
    public static void main(String[] args) {  // départ
        System.out.println("Début");          // étape 1
        try {                                 // j'essaie
            int clients = 0;                  // aucun client aujourd'hui
            int moyen = 9000 / clients;       // ça casse : on saute au catch
            System.out.println("Panier moyen : " + moyen);  // sautée
        } catch (ArithmeticException e) {     // j'attrape cette erreur
            System.out.println("Impossible : " + e.getMessage());  // j'explique
        }                                     // fin du catch
        System.out.println("Fin");            // le programme continue
    }                                         // fin de main
}                                             // fin de la classe AvecTry
