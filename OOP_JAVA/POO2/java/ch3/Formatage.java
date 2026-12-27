public class Formatage {                             // le programme
    public static void main(String[] args) {         // départ
        System.out.printf("|%-10s|%8s|%n", "Article", "Prix");  // les titres
        System.out.printf("|%-10s|%8d|%n", "Souris", 1200);  // %d : un entier
        // mêmes largeurs : colonnes droites
        System.out.printf("|%-10s|%8d|%n", "Casque", 3000);
        // %.2f : 2 chiffres après la virgule
        System.out.printf("Moyenne : %.2f DA%n", 6400 / 3.0);
        System.out.printf("Remise : %d %%%n", 15);   // %% : le signe %
        String code = String.format("CMD-%04d", 7);  // même travail, dans un texte
        System.out.println(code);                    // 7 devient 0007
    }                                                // fin de main
}                                                    // fin de la classe Formatage
