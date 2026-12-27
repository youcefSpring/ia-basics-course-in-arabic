package boutique.service;                                // les règles du métier

import boutique.erreur.VenteException;                   // notre exception
import boutique.modele.Produit;                          // les données
import boutique.stockage.Depot;                          // le contrat, pas le fichier
import boutique.stockage.JournalVentes;                  // les ventes passées
import java.io.IOException;                              // l'erreur du disque
import java.util.List;                                   // une liste

public class Magasin {                                   // tout passe par lui
    private final JournalVentes journal;                 // les ventes
    private final Depot depot;                           // où garder
    private final List<Produit> produits;                // en mémoire

    // on lui donne un dépôt
    public Magasin(Depot depot, JournalVentes journal) throws IOException {
        this.journal = journal;                          // il le garde aussi
        this.depot = depot;                              // il le garde
        this.produits = depot.charger();                 // il lit le stock
    }                                                    // fin de Magasin

    public List<Produit> getProduits() {                 // pour l'affichage
        return produits;                                 // la liste
    }                                                    // fin de getProduits

    public Analyse analyser() throws IOException {       // les chiffres du moment
        return new Analyse(journal.lire());              // relit tout le journal
    }                                                    // fin de analyser

    public void ajouter(Produit p) throws IOException {  // un nouveau produit
        produits.add(p);                                 // en mémoire
        depot.enregistrer(produits);                     // sur le disque
    }                                                    // fin de ajouter

    // rend le montant
    public int vendre(String nom, int n) throws VenteException, IOException {
        if (n <= 0) {                                    // quantité absurde
            throw new VenteException("Quantité invalide : " + n);  // refus 1
        }                                                // fin du if
        for (Produit p : produits) {                     // je cherche
            if (p.getNom().equals(nom)) {                // trouvé
                if (n > p.getQuantite()) {               // pas assez
                    // refus 2
                    throw new VenteException("Stock insuffisant : reste " + p.getQuantite());
                }                                        // fin du if
                p.retirer(n);                            // en mémoire
                depot.enregistrer(produits);             // sur le disque
                int montant = n * p.prixFinal();         // le montant
                journal.noter(nom, montant);             // une ligne de plus dans le journal
                return montant;                          // pour l'affichage
            }                                            // fin du if
        }                                                // fin du for
        throw new VenteException("Produit inconnu : " + nom);  // refus 3
    }                                                    // fin de vendre
}                                                        // fin de la classe Magasin
