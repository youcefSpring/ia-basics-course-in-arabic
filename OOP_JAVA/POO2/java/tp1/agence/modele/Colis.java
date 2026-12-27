package agence.modele;                       // le dossier agence/modele

public class Colis {                         // public : visible partout
    private final String ville;              // caché
    private final int poids;                 // en kilos

    public Colis(String ville, int poids) {  // public : fabriqué ailleurs
        this.ville = ville;                  // remplit la ville
        this.poids = poids;                  // remplit le poids
    }                                        // fin de Colis

    public String getVille() {               // getter
        return ville;                        // rend la ville
    }                                        // fin de getVille

    public int getPoids() {                  // getter
        return poids;                        // rend le poids
    }                                        // fin de getPoids
}                                            // fin de la classe Colis
