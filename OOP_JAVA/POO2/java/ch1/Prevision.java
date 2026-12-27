public class Prevision {                              // prévoir les ventes de la semaine 4
    public static void main(String[] args) {          // départ
        int[] semaines = { 1, 2, 3 };                 // x : le numéro de la semaine
        int[] ventes = { 12, 14, 19 };                // y : les ventes de cette semaine
        // deux modèles, un contrat
        Modele[] modeles = { new ModeleMoyenne(), new ModeleDroite() };
        for (Modele m : modeles) {                    // chacun
            m.entrainer(semaines, ventes);            // il apprend
            // il prévoit
            System.out.println(m.getClass().getSimpleName() + " : " + m.predire(4));
        }                                             // fin du for
    }                                                 // fin de main
}                                                     // fin de la classe Prevision

interface Modele {                                    // le contrat de tout modèle
    void entrainer(int[] x, int[] y);                 // apprendre avec les données

    double predire(int x);                            // prévoir une valeur

    static double moyenne(int[] t) {                  // un outil, partagé
        double somme = 0;                             // au départ
        for (int v : t) {                             // chaque valeur
            somme = somme + v;                        // j'ajoute
        }                                             // fin du for
        return somme / t.length;                      // somme / nombre
    }                                                 // fin de moyenne
}                                                     // fin de l'interface Modele

class ModeleMoyenne implements Modele {               // le modèle le plus simple
    private double moyenne;                           // ce qu'il retient

    @Override                                         // je remplace la méthode héritée
    public void entrainer(int[] x, int[] y) {         // promesse 1
        moyenne = Modele.moyenne(y);                  // la moyenne des ventes
    }                                                 // fin de entrainer

    @Override                                         // je remplace la méthode héritée
    public double predire(int x) {                    // promesse 2
        return moyenne;                               // toujours la même réponse
    }                                                 // fin de predire
}                                                     // fin de la classe ModeleMoyenne

class ModeleDroite implements Modele {                // une droite : y = base + pente * x
    private double pente;                             // ventes en plus par semaine
    private double base;                              // le départ de la droite

    @Override                                         // je remplace la méthode héritée
    public void entrainer(int[] x, int[] y) {         // promesse 1
        double mx = Modele.moyenne(x);                // moyenne des semaines
        double my = Modele.moyenne(y);                // moyenne des ventes
        double haut = 0;                              // le haut de la fraction
        double bas = 0;                               // le bas de la fraction
        for (int i = 0; i < x.length; i++) {          // chaque semaine
            haut = haut + (x[i] - mx) * (y[i] - my);  // écart de x fois écart de y
            bas = bas + (x[i] - mx) * (x[i] - mx);    // écart de x au carré
        }                                             // fin du for
        pente = haut / bas;                           // la pente
        base = my - pente * mx;                       // la base
    }                                                 // fin de entrainer

    @Override                                         // je remplace la méthode héritée
    public double predire(int x) {                    // promesse 2
        return base + pente * x;                      // la formule de la droite
    }                                                 // fin de predire
}                                                     // fin de la classe ModeleDroite
