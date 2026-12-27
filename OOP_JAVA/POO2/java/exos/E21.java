// la première valeur correcte d'une colonne
public class E21 {
    public static void main(String[] args) {           // départ
        String[] colonne = { "NA", "", "21" };         // NA = valeur absente
        int quantite = -1;                             // pas encore trouvée
        for (String s : colonne) {                     // chaque valeur
            try {                                      // peut casser
                quantite = Integer.parseInt(s);        // texte -> entier
                break;                                 // réussi : je sors de la boucle
            } catch (NumberFormatException e) {        // raté
                System.out.println("[" + s + "] ignoré");  // j'explique, et je recommence
            }                                          // fin du catch
        }                                              // fin du for
        System.out.println("Quantité : " + quantite);  // le résultat
    }                                                  // fin de main
}                                                      // fin de la classe E21
