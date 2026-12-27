public class RappelEgalite {                  // le programme
    static int nombre = 0;                    // static : une seule case pour toute la classe

    public static void main(String[] args) {  // départ
        String a = new String("sac");         // un premier objet
        String b = new String("sac");         // un deuxième objet, même texte
        System.out.println(a == b);           // le MÊME objet ? non
        System.out.println(a.equals(b));      // le même CONTENU ? oui
        compter();                            // premier appel
        compter();                            // deuxième appel
        System.out.println(nombre);           // la case partagée vaut 2
    }                                         // fin de main

    static void compter() {                   // s'appelle sans objet
        nombre++;                             // ajoute 1
    }                                         // fin de compter
}                                             // fin de la classe RappelEgalite
