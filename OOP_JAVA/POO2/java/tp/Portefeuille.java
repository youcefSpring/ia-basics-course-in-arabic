public class Portefeuille {                          // le programme
    public static void main(String[] args) {         // départ
        Solde client = new Solde(10000);             // 10000 DA sur le site
        String[] achats = { "3000", "abc", "-5", "9000", "2000" };  // cinq achats
        for (String d : achats) {                    // chaque achat
            try {                                    // un filet par achat
                int montant = Integer.parseInt(d);   // texte -> entier
                client.payer(montant);               // peut lancer deux exceptions
                System.out.println(d + " : paiement accepté");  // tout va bien
            } catch (NumberFormatException e) {      // ce n'est pas un nombre
                System.out.println(d + " : tapez un nombre");  // réponse 1
            } catch (IllegalArgumentException e) {   // la mère : après la fille
                System.out.println(d + " : " + e.getMessage());  // réponse 2
            } catch (SoldeInsuffisantException e) {  // règle du site
                System.out.println(d + " : il manque " + e.getManque() + " DA");  // réponse 3
            } finally {                              // dans tous les cas
                System.out.println("  reçu envoyé, solde " + client.getSolde());  // toujours
            }                                        // fin du finally
        }                                            // fin du for
    }                                                // fin de main
}                                                    // fin de la classe Portefeuille

class SoldeInsuffisantException extends Exception {  // contrôlée
    private final int manque;                        // combien il manque

    SoldeInsuffisantException(int manque) {          // constructeur
        super("Solde insuffisant");                  // le message
        this.manque = manque;                        // garde le nombre
    }                                                // fin de SoldeInsuffisantException

    int getManque() {                                // getter
        return manque;                               // rend le nombre
    }                                                // fin de getManque
}                                                    // fin de la classe 

class Solde {                                        // le portefeuille
    private int solde;                               // caché

    Solde(int solde) {                               // constructeur
        this.solde = solde;                          // remplit le solde
    }                                                // fin de Solde

    int getSolde() {                                 // getter
        return solde;                                // rend le solde
    }                                                // fin de getSolde

    void payer(int montant) throws SoldeInsuffisantException {  // je préviens
        if (montant <= 0) {                          // montant absurde
            throw new IllegalArgumentException("montant refusé");  // faute de saisie
        }                                            // fin du if
        if (montant > solde) {                       // pas assez d'argent
            throw new SoldeInsuffisantException(montant - solde);  // règle du métier
        }                                            // fin du if
        solde = solde - montant;                     // le paiement
    }                                                // fin de payer
}                                                    // fin de la classe Solde
