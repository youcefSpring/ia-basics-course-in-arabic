public class Nettoyage {                              // nettoyer une colonne de données
    public static void main(String[] args) {          // départ
        // les étoiles données par les clients
        String[] avis = { "4", "NA", "5", "", "12", "3" };
        int somme = 0;                                // total des notes correctes
        int bonnes = 0;                               // combien de notes correctes
        int absentes = 0;                             // combien de cases vides
        int fausses = 0;                              // combien de notes impossibles
        for (String a : avis) {                       // chaque case
            try {                                     // un filet par case
                somme = somme + lire(a);              // peut casser de deux façons
                bonnes++;                             // seulement si tout va bien
            } catch (NumberFormatException e) {       // NA ou vide
                absentes++;                           // une valeur manquante
            } catch (IllegalArgumentException e) {    // 12 étoiles
                fausses++;                            // une valeur impossible
            }                                         // fin du catch
        }                                             // fin du for
        // le bilan
        System.out.println(bonnes + " bonnes, " + absentes + " absentes");  // le bilan
        System.out.println(fausses + " impossible");  // suite du bilan
        System.out.println("Moyenne : " + (double) somme / bonnes);  // sur les bonnes seulement
    }                                                 // fin de main

    static int lire(String texte) {                   // une case -> une note
        // NumberFormatException si ce n'est pas un nombre
        int note = Integer.parseInt(texte);
        if (note < 1 || note > 5) {                   // hors des étoiles
            throw new IllegalArgumentException("note impossible : " + note);  // je refuse
        }                                             // fin du if
        return note;                                  // une vraie note
    }                                                 // fin de lire
}                                                     // fin de la classe Nettoyage
