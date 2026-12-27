#include <stdio.h>                                         // printf
#define ETATS 5                                            // états 0 à 4

int suivant[ETATS][2] = {{1,2}, {1,3}, {1,2}, {1,4}, {1,2}}; // la table
int groupe[ETATS] = {0, 0, 0, 0, 1};                       // 1 = état final

int pareils(int un, int deux) {                            // restent-ils ensemble ?
    return groupe[un] == groupe[deux]                      // même groupe maintenant
        && groupe[suivant[un][0]] == groupe[suivant[deux][0]]  // même groupe après a
        && groupe[suivant[un][1]] == groupe[suivant[deux][1]]; // même groupe après b
}                                                          // fin de pareils

int main(void) {                                           // début du programme
    int avant = 0, nombre = 2;                             // nombre de groupes
    while (nombre != avant) {                              // tant que ça change
        int nouveau[ETATS];                                // les groupes suivants
        for (int e = 0; e < ETATS; e++)                    // affiche chaque état
            printf("%d:G%d  ", e, groupe[e]);              // état : son groupe
        printf("\n");                                      // fin de la ligne
        avant = nombre;                                    // garde l'ancien nombre
        nombre = 0;                                        // on recompte
        for (int e = 0; e < ETATS; e++) {                  // range chaque état
            int modele = 0;                                // cherche un état pareil
            while (!pareils(e, modele)) modele++;          // au pire : lui-même
            nouveau[e] = (modele < e) ? nouveau[modele] : nombre++; // son groupe
        }                                                  // fin du rangement
        for (int e = 0; e < ETATS; e++) groupe[e] = nouveau[e]; // copie
    }                                                      // fin de la boucle
    printf("%d états suffisent\n", nombre);                // le résultat
    return 0;                                              // fin normale
}                                                          // fin du programme
