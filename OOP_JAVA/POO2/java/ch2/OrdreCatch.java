//! nocompile
public class OrdreCatch {                            // ce programme est faux exprès
    public static void main(String[] args) {         // départ
        try {                                        // j'essaie
            System.out.println(9000 / args.length);  // peut diviser par zéro
        } catch (Exception e) {                      // le filet le plus LARGE en premier
            System.out.println("Une erreur");        // attrape tout
        } catch (ArithmeticException e) {            // plus rien n'arrive ici
            System.out.println("Pas de zéro");       // code inutile : refusé
        }                                            // fin du catch
    }                                                // fin de main
}                                                    // fin de la classe OrdreCatch
