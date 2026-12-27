#include <stdio.h>                                   // printf

int accepte(const char *mot) {                       // 1 = accepté, 0 = refusé
    int etat = 0;                                    // état initial q0
    for (int i = 0; mot[i] != '\0'; i++) {           // lit une lettre à la fois
        char lettre = mot[i];                        // la lettre lue
        switch (etat) {                              // où sommes-nous ?
        case 0:                                      // q0 : rien d'utile vu
            etat = (lettre == 'a') ? 1 : 0;          // a -> q1, b -> q0
            break;                                   // fin du cas q0
        case 1:                                      // q1 : on vient de lire a
            etat = (lettre == 'a') ? 1 : 2;          // a -> q1, b -> q2
            break;                                   // fin du cas q1
        case 2:                                      // q2 : on vient de lire ab
            etat = (lettre == 'a') ? 1 : 0;          // a -> q1, b -> q0
            break;                                   // fin du cas q2
        }                                            // fin du switch
    }                                                // fin de la lecture
    return etat == 2;                                // q2 est le seul état final
}                                                    // fin de accepte

int main(void) {                                     // début du programme
    const char *mots[] = {"ab", "aab", "aba", ""};   // les mots à tester
    for (int i = 0; i < 4; i++)                      // pour chaque mot
        printf("\"%s\" : %s\n", mots[i],             // affiche le mot
               accepte(mots[i]) ? "oui" : "non");    // et la réponse
    return 0;                                        // fin normale
}                                                    // fin du programme
