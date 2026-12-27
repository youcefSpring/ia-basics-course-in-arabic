#include <stdio.h>                                    // printf

int verifie(const char *mot) {                        // 1 = bien fermé, 0 = erreur
    char pile[100];                                   // la pile (100 cases)
    int hauteur = 0;                                  // 0 = pile vide
    for (int i = 0; mot[i] != '\0'; i++) {            // lit chaque caractère
        char lu = mot[i];                             // le caractère lu
        if (lu == '(' || lu == '{') {                 // un symbole ouvrant
            if (hauteur == 100) return 0;             // pile pleine : on arrête
            pile[hauteur++] = lu;                     // EMPILER
        } else {                                      // un symbole fermant
            if (hauteur == 0) return 0;               // rien à fermer : erreur
            char ouvrant = pile[--hauteur];           // DÉPILER
            if (lu == ')' && ouvrant != '(') return 0; // mauvais couple
            if (lu == '}' && ouvrant != '{') return 0; // mauvais couple
        }                                             // fin du choix
    }                                                 // fin de la lecture
    return hauteur == 0;                              // accepté si pile vide
}                                                     // fin de verifie

int main(void) {                                      // début du programme
    const char *mots[] = {"{()}", "(()", "({)}", "())"}; // les mots à tester
    for (int i = 0; i < 4; i++)                       // pour chaque mot
        printf("%-5s %s\n", mots[i],                  // affiche le mot
               verifie(mots[i]) ? "oui" : "non");     // et la réponse
    return 0;                                         // fin normale
}                                                     // fin du programme
