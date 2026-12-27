// aucun import : java.lang est toujours là
public class OutilsLang {
    public static void main(String[] args) {             // départ
        String question = "Où est mon colis ?";          // la classe String
        // longueur, majuscules
        System.out.println(question.length() + " " + question.toUpperCase());
        System.out.println(question.contains("colis"));  // le mot est-il dedans ?
        System.out.println(question.split(" ").length + " morceaux");  // coupe aux espaces
        int prix = Integer.parseInt("2500");             // texte -> entier
        System.out.println(Math.max(prix, 3000) + " " + Math.round(2.6));  // la classe Math
        StringBuilder contexte = new StringBuilder();    // un texte qu'on peut modifier
        for (int i = 1; i <= 3; i++) {                   // trois messages
            contexte.append("message").append(i).append(" ");  // ajoute au bout
        }                                                // fin du for
        System.out.println(contexte);                    // affiche le texte final
    }                                                    // fin de main
}                                                        // fin de la classe OutilsLang
