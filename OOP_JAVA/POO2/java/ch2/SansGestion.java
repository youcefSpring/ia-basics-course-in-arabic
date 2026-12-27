//! plante
public class SansGestion {                             // le programme
    public static void main(String[] args) {           // départ
        System.out.println("Début");                   // s'affiche
        int moyen = panierMoyen(9000, 0);              // zéro client !
        System.out.println("Fin : " + moyen);          // jamais exécutée
    }                                                  // fin de main

    static int panierMoyen(int ventes, int clients) {  // ventes par client
        return ventes / clients;                       // division par zéro : ça casse ici
    }                                                  // fin de panierMoyen
}                                                      // fin de la classe SansGestion
