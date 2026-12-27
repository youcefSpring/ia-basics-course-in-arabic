public class InterneStatique {                     // le programme
    private static int numero = 0;                 // compteur partagé

    static class Ticket {                          // static : pas besoin d'objet externe
        int n;                                     // le numéro de cette demande d'aide

        Ticket() {                                 // constructeur
            // on voit seulement les membres static de la classe externe
            numero++;                              // un ticket de plus
            n = numero;                            // je garde mon numéro
        }                                          // fin de Ticket
    }                                              // fin de la classe Ticket

    public static void main(String[] args) {       // départ
        Ticket a = new InterneStatique.Ticket();   // nom complet : Externe.Interne
        Ticket b = new Ticket();                   // nom court : on est dans la classe
        System.out.println(a.n + " puis " + b.n);  // les deux numéros

        // record LOCAL : il existe seulement dans main
        record Avis(int etoiles, String texte) { }
        System.out.println(new Avis(5, "Réponse rapide"));  // affiche ses deux valeurs
    }                                              // fin de main
}                                                  // fin de la classe InterneStatique
