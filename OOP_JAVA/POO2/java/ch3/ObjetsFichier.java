import java.io.*;                                // tout java.io

public class ObjetsFichier {                     // garder un modèle déjà entraîné
    // deux risques
    public static void main(String[] args) throws IOException, ClassNotFoundException {
        // écrire
        // le flux
        try (ObjectOutputStream f = new ObjectOutputStream(new FileOutputStream("m.dat"))) {
            f.writeObject(new Modele(3.5, 8));   // l'objet entier, en une fois
        }                                        // fin du try
        // relire, demain ou sur un autre PC
        // le flux
        try (ObjectInputStream f = new ObjectInputStream(new FileInputStream("m.dat"))) {
            Modele m = (Modele) f.readObject();  // je dis à Java que c'est un Modele
            System.out.println("Semaine 4 : " + m.predire(4) + " ventes");  // 8 + 3.5 x 4
        }                                        // fin du try
    }                                            // fin de main
}                                                // fin de la classe ObjetsFichier

// contrat vide : « on peut me ranger dans un fichier »
class Modele implements Serializable {           // une droite : ventes = base + pente x semaine
    private final double pente;                  // rangée
    private final double base;                   // rangée

    Modele(double pente, double base) {          // constructeur
        this.pente = pente;                      // remplit la pente
        this.base = base;                        // remplit la base
    }                                            // fin de Modele

    double predire(int semaine) {                // la prévision
        return base + pente * semaine;           // la formule
    }                                            // fin de predire
}                                                // fin de la classe Modele
