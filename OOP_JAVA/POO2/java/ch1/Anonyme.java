public class Anonyme {                                    // le programme
    public static void main(String[] args) {              // départ
        // une classe sans nom, qui signe Remise
        Remise soldes = new Remise() {
            @Override                                     // je remplace la méthode héritée
            public int appliquer(int prix) {              // la méthode promise
                return prix / 2;                          // moitié prix
            }                                             // fin de appliquer
        // fin de la classe sans nom ; le « ; » finit l'instruction
        };
        // la même idée, en une ligne : une lambda
        Remise fidele = prix -> prix - 300;

        System.out.println(soldes.appliquer(4000));       // 4000 / 2
        System.out.println(fidele.appliquer(4000));       // 4000 - 300
        System.out.println(soldes.getClass().getName());  // le nom inventé par Java
    }                                                     // fin de main
}                                                         // fin de la classe Anonyme

interface Remise {                                        // un contrat avec UNE seule méthode
    int appliquer(int prix);                              // prix avant -> prix après
}                                                         // fin de l'interface Remise
