public class E13 {                                    // le programme
    public static void main(String[] args) {          // départ
        int[] ventes = { 12, 14, 19 };                // trois semaines
        Modele[] modeles = { new ModeleFixe(), new ModeleMoyenne() };  // deux modèles
        for (Modele m : modeles) {                    // chacun
            if (m instanceof Entrainable e) {         // sait-il AUSSI apprendre ?
                e.entrainer(ventes);                  // alors je lui donne les données
            }                                         // fin du if
            System.out.println("Prévision : " + m.predire());  // le contrat commun
        }                                             // fin du for
    }                                                 // fin de main
}                                                     // fin de la classe E13

interface Modele {                                    // premier contrat
    double predire();                                 // donner une prévision
}                                                     // fin de l'interface Modele

interface Entrainable {                               // deuxième contrat
    void entrainer(int[] donnees);                    // apprendre avec des données
}                                                     // fin de l'interface Entrainable

class ModeleFixe implements Modele {                  // un seul contrat
    @Override                                         // je remplace la méthode héritée
    public double predire() {                         // tenu
        return 10;                                    // toujours 10, sans réfléchir
    }                                                 // fin de predire
}                                                     // fin de la classe ModeleFixe

class ModeleMoyenne implements Modele, Entrainable {  // deux contrats
    private double moyenne = 0;                       // ce qu'il a appris

    @Override                                         // je remplace la méthode héritée
    public void entrainer(int[] donnees) {            // contrat 2
        double somme = 0;                             // au départ
        for (int d : donnees) {                       // chaque semaine
            somme = somme + d;                        // j'ajoute
        }                                             // fin du for
        moyenne = somme / donnees.length;             // il retient la moyenne
    }                                                 // fin de entrainer

    @Override                                         // je remplace la méthode héritée
    public double predire() {                         // contrat 1
        return moyenne;                               // il répond ce qu'il a appris
    }                                                 // fin de predire
}                                                     // fin de la classe ModeleMoyenne
