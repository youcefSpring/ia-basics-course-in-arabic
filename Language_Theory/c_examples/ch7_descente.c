#include <stdio.h>                         // printf

const char *lu;                            // pointe la prochaine lettre à lire

int A(void);                               // annonce : A est écrite plus bas

int X(void) {                              // règle X -> aX | mot vide
    if (*lu == 'a') {                      // la lettre est a : on prend X -> aX
        lu++;                              // avale le a
        return X();                        // puis lit encore un X
    }                                      // sinon
    return 1;                              // X -> mot vide : rien à lire
}                                          // fin de X

int A(void) {                              // règle A -> bX
    if (*lu != 'b') return 0;              // il faut un b au début
    lu++;                                  // avale le b
    return X();                            // puis lit un X
}                                          // fin de A

int main(void) {                           // début du programme
    const char *mots[] = {"baa", "b", "ab", "bab"};   // les mots à tester
    for (int i = 0; i < 4; i++) {          // pour chaque mot
        lu = mots[i];                      // on se place au début
        int bon = A() && *lu == '\0';      // A réussit ET tout est lu
        printf("%-4s %s\n", mots[i], bon ? "oui" : "non");   // affiche la réponse
    }                                      // fin des tests
    return 0;                              // fin normale
}                                          // fin du programme
