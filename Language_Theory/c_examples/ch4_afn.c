#include <stdio.h>                                    // printf

int fleche[3][2][3] = {                               // fleche[départ][lettre][arrivée]
    {{1, 1, 0}, {1, 0, 0}},                           // q0 : a -> q0,q1   b -> q0
    {{0, 0, 0}, {0, 0, 1}},                           // q1 : a -> rien    b -> q2
    {{0, 0, 0}, {0, 0, 0}}                            // q2 : aucune flèche
};                                                    // fin de la table

int accepte(const char *mot) {                        // 1 = accepté, 0 = refusé
    int actif[3] = {1, 0, 0};                         // au départ : seulement q0
    for (int i = 0; mot[i] != '\0'; i++) {            // lit une lettre à la fois
        int nouveau[3] = {0, 0, 0};                   // les états après la lettre
        for (int de = 0; de < 3; de++)                // chaque état de départ
            for (int vers = 0; vers < 3; vers++)      // chaque état d'arrivée
                if (actif[de] && fleche[de][mot[i] - 'a'][vers])  // flèche ?
                    nouveau[vers] = 1;                // cet état devient actif
        printf("après %c : {", mot[i]);               // montre l'ensemble
        for (int e = 0; e < 3; e++) {                 // recopie chaque état
            actif[e] = nouveau[e];                    // prépare la lettre suivante
            if (actif[e]) printf(" q%d", e);          // affiche les états actifs
        }                                             // fin de la recopie
        printf(" }\n");                               // ferme l'ensemble
    }                                                 // fin de la lecture
    return actif[2];                                  // q2 actif = accepté
}                                                     // fin de accepte

int main(void) {                                      // début du programme
    printf("%s\n", accepte("aab") ? "oui" : "non");   // teste aab
    return 0;                                         // fin normale
}                                                     // fin du programme
