public class E22 {                                      // le programme
    public static void main(String[] args) {            // départ
        int[] notes = { 4, 9, 1 };                      // des avis de clients
        for (int n : notes) {                           // chacun
            try {                                       // un essai par note
                verifier(n);                            // peut lancer
                System.out.println(n + " : acceptée");  // seulement si pas d'erreur
            } catch (NoteInvalideException e) {         // mon erreur
                System.out.println(e.getMessage());     // mon message
            }                                           // fin du catch
        }                                               // fin du for
    }                                                   // fin de main

    static void verifier(int note) throws NoteInvalideException {  // je préviens
        if (note < 1 || note > 5) {                     // hors des étoiles
            throw new NoteInvalideException(note);      // je lance
        }                                               // fin du if
    }                                                   // fin de verifier
}                                                       // fin de la classe E22

class NoteInvalideException extends Exception {         // contrôlée : on doit la traiter
    NoteInvalideException(int note) {                   // constructeur
        super(note + " : une note va de 1 à 5");        // le message
    }                                                   // fin de NoteInvalideException
}                                                       // fin de la classe 
