package boutique.service;                                // le paquet

import boutique.modele.Produit;                          // un produit
import java.io.IOException;                              // journal illisible

// l'agent de la boutique : il choisit un outil, puis il répond
public class Assistant {
    private final Magasin magasin;                       // ses données

    // les décisions possibles
    private sealed interface Decision permits VoirStock, VoirVentes, Aider { }

    private record VoirStock(String nom) implements Decision { }  // chercher un produit

    private record VoirVentes() implements Decision { }  // analyser le journal

    private record Aider() implements Decision { }       // expliquer

    public Assistant(Magasin magasin) {                  // constructeur
        this.magasin = magasin;                          // garde le magasin
    }                                                    // fin de Assistant

    private Decision choisir(String question) {          // le cerveau simulé
        for (Produit p : magasin.getProduits()) {        // un produit est-il cité ?
            // sans regarder la casse
            if (question.toLowerCase().contains(p.getNom().toLowerCase())) {
                return new VoirStock(p.getNom());        // outil : le stock
            }                                            // fin du if
        }                                                // fin du for
        return question.contains("vente") ? new VoirVentes() : new Aider();  // sinon
    }                                                    // fin de choisir

    public String repondre(String question) throws IOException {  // question -> réponse
        return switch (choisir(question)) {              // quelle décision ?
            case VoirStock v -> v.nom() + " : reste " + quantite(v.nom());  // le stock
            // les ventes
            case VoirVentes v -> "Total : " + magasin.analyser().getTotal() + " DA";
            case Aider a -> "Citez un produit, ou demandez les ventes.";  // de l'aide
        };                                               // fin du switch
    }                                                    // fin de repondre

    private int quantite(String nom) {                   // combien il en reste
        for (Produit p : magasin.getProduits()) {        // chaque produit
            if (p.getNom().equals(nom)) {                // le bon
                return p.getQuantite();                  // sa quantité
            }                                            // fin du if
        }                                                // fin du for
        return 0;                                        // absent
    }                                                    // fin de quantite
}                                                        // fin de la classe Assistant
