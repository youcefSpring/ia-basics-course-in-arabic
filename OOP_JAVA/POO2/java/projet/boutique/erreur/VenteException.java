package boutique.erreur;                         // les erreurs du métier

public class VenteException extends Exception {  // contrôlée : il faut s'en occuper
    public VenteException(String message) {      // constructeur
        super(message);                          // rangé par la mère
    }                                            // fin de VenteException
}                                                // fin de la classe VenteException
