public class E11 {                            // le programme
    public static void main(String[] args) {  // départ
        int[] ventes = { 1200, 3000, 500 };   // les données
        Statistique[] liste = { new Moyenne(), new Maximum() };  // deux calculs
        for (Statistique s : liste) {         // chaque calcul
            s.afficher(ventes);               // la méthode de la mère
        }                                     // fin du for
    }                                         // fin de main
}                                             // fin de la classe E11

abstract class Statistique {                  // « une statistique » seule n'existe pas
    private final String nom;                 // son nom

    Statistique(String nom) {                 // constructeur
        this.nom = nom;                       // remplit le nom
    }                                         // fin de Statistique

    abstract double calculer(int[] t);        // chaque fille calcule

    void afficher(int[] t) {                  // commun à toutes
        System.out.printf("%s : %.2f%n", nom, calculer(t));  // 2 chiffres après la virgule
    }                                         // fin de afficher
}                                             // fin de la classe Statistique

class Moyenne extends Statistique {           // première fille
    Moyenne() {                               // constructeur
        super("Moyenne");                     // le nom, pour la mère
    }                                         // fin de Moyenne

    @Override                                 // je remplace la méthode héritée
    double calculer(int[] t) {                // sa formule
        double somme = 0;                     // au départ
        for (int v : t) {                     // chaque vente
            somme = somme + v;                // j'ajoute
        }                                     // fin du for
        return somme / t.length;              // somme / nombre
    }                                         // fin de calculer
}                                             // fin de la classe Moyenne

class Maximum extends Statistique {           // deuxième fille
    Maximum() {                               // constructeur
        super("Maximum");                     // le nom, pour la mère
    }                                         // fin de Maximum

    @Override                                 // je remplace la méthode héritée
    double calculer(int[] t) {                // sa formule
        int max = t[0];                       // je crois que c'est la première
        for (int v : t) {                     // chaque vente
            max = Math.max(max, v);           // je garde la plus grande
        }                                     // fin du for
        return max;                           // la plus grande
    }                                         // fin de calculer
}                                             // fin de la classe Maximum
